#!/usr/bin/env python3
"""Bot Telegram externo da assistente (daemon independente do Claude Code).

- Recebe mensagens do dono por long polling (resiliente a queda)
- Grava cada mensagem em inbox/ e injeta na sessao tmux do Claude Code
- Observa outbox/ e envia as respostas pela API do Telegram
- Voz: entrada transcrita por faster-whisper (local); saida por Piper (local),
  com Gemini/ElevenLabs/Edge como opcoes por variavel de ambiente.

Configuracao: so variaveis de ambiente / arquivo $BELLA_HOME/.env (permissao 600).
"""
import os, json, time, logging, signal, sys, subprocess, threading, base64, wave, shutil, re, html
from pathlib import Path
from datetime import datetime, timezone
import requests

HOME = Path(os.environ.get('BELLA_HOME') or Path(__file__).resolve().parent.parent)
ENV_FILE = HOME / '.env'
env = {}
if ENV_FILE.exists():
    for line in ENV_FILE.read_text().splitlines():
        if '=' in line and not line.lstrip().startswith('#'):
            k, v = line.split('=', 1)
            env[k.strip()] = v.strip().strip('"').strip("'")


def cfg(name, default=''):
    return os.environ.get(name) or env.get(name) or default


BOT_DIR = HOME / 'bot'
INBOX, OUTBOX, SENT = BOT_DIR / 'inbox', BOT_DIR / 'outbox', BOT_DIR / 'sent'
STATE, LOGS = BOT_DIR / 'state', BOT_DIR / 'logs'
AUDIO_IN, AUDIO_OUT = BOT_DIR / 'audio' / 'incoming', BOT_DIR / 'audio' / 'outgoing'
IMAGES_DIR, DOCS_DIR, VIDEOS_DIR = BOT_DIR / 'images', BOT_DIR / 'docs', BOT_DIR / 'videos'
for d in (INBOX, OUTBOX, SENT, STATE, LOGS, AUDIO_IN, AUDIO_OUT, IMAGES_DIR, DOCS_DIR, VIDEOS_DIR):
    d.mkdir(parents=True, exist_ok=True)

TOKEN = cfg('TELEGRAM_BOT_TOKEN')
if not TOKEN:
    sys.exit('TELEGRAM_BOT_TOKEN ausente (defina em $BELLA_HOME/.env)')
ALLOWED_USERS = {u.strip() for u in cfg('ALLOWED_USERS', cfg('OWNER_TELEGRAM_ID')).split(',') if u.strip()}
if not ALLOWED_USERS:
    sys.exit('ALLOWED_USERS/OWNER_TELEGRAM_ID ausente')
OWNER_CHAT = int(sorted(ALLOWED_USERS)[0])
TMUX_SESSION = cfg('TMUX_SESSION', 'bella')
ASSISTANT = cfg('ASSISTANT_NAME', 'a assistente')
OWNER = cfg('OWNER_NAME', 'o dono')
DEBOUNCE_SECONDS = float(cfg('DEBOUNCE_SECONDS', '8'))
WHISPER_MODEL = cfg('WHISPER_MODEL', 'small')
WHISPER_LANG = cfg('WHISPER_LANGUAGE', 'pt')
PIPER_VOICE = cfg('PIPER_VOICE', 'pt_BR-faber-medium')
PIPER_DIR = Path(cfg('PIPER_DIR', str(HOME / 'tts')))
OPENAI_KEY = cfg('OPENAI_API_KEY')
GEMINI_KEY = cfg('GEMINI_API_KEY')
GEMINI_TTS_VOICE = cfg('GEMINI_TTS_VOICE', 'Sulafat')
GEMINI_TTS_MODEL = cfg('GEMINI_TTS_MODEL', 'gemini-2.5-flash-preview-tts')
ELEVENLABS_KEY = cfg('ELEVENLABS_API_KEY')
ELEVENLABS_VOICE = cfg('ELEVENLABS_VOICE_ID')
TTS_ORDER = [t.strip() for t in cfg('TTS_ORDER', 'piper').split(',') if t.strip()]  # piper,gemini,elevenlabs,edge
PROGRESSO = HOME / 'memory' / 'estado' / 'progresso.json'
MAX_OUTBOX_RETRIES = 5

BIN_TMUX = shutil.which('tmux') or 'tmux'
BIN_FFMPEG = shutil.which('ffmpeg') or 'ffmpeg'
BIN_EDGE_TTS = shutil.which('edge-tts') or 'edge-tts'

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s',
                    handlers=[logging.FileHandler(LOGS / 'bot.log'), logging.StreamHandler()])
log = logging.getLogger('bella-bot')
API = f'https://api.telegram.org/bot{TOKEN}'

typing_until, typing_lock = {}, threading.Lock()
running = True
pending_buffer, debounce_timer, debounce_lock = [], None, threading.Lock()
_ultimo_aviso_ocupada = 0.0


# ---------------------------------------------------------------- injecao no tmux
def notify_assistant(msg_id, text, user):
    """Injeta a mensagem na sessao tmux do Claude Code (send-keys)."""
    try:
        safe = text.replace('\\', '\\\\').replace('"', '\\"').replace('\n', ' ')
        if len(safe) > 4000:
            faltam = len(safe) - 4000
            safe = safe[:4000] + f' [...MENSAGEM CORTADA AQUI, faltam {faltam} caracteres. Avise {OWNER} que precisa reenviar o resto]'
        prompt = f'[telegram from {user} msg_id={msg_id}] {safe}'
        quiet = dict(check=False, timeout=5, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run([BIN_TMUX, 'send-keys', '-t', TMUX_SESSION, 'C-u'], **quiet)
        time.sleep(0.25)
        subprocess.run([BIN_TMUX, 'send-keys', '-t', TMUX_SESSION, '-l', prompt], **quiet)
        time.sleep(1.0)  # deixa a interface registrar o texto antes do Enter
        for _ in range(2):  # Enter reforcado: o primeiro as vezes se perde
            subprocess.run([BIN_TMUX, 'send-keys', '-t', TMUX_SESSION, 'Enter'], **quiet)
            time.sleep(0.7)
        log.info(f'assistente notificada msg_id={msg_id}')
    except Exception as e:
        log.error(f'notify_assistant erro: {e}')


def flush_pending():
    global debounce_timer
    with debounce_lock:
        if not pending_buffer:
            debounce_timer = None
            return
        items = list(pending_buffer)
        pending_buffer.clear()
        debounce_timer = None
    user = items[0]['user']
    if len(items) == 1:
        msg_id, text = items[0]['msg_id'], items[0]['text']
    else:
        # separador visivel " | ": quebra de linha literal no tmux dispararia Enter no meio
        msg_id = items[-1]['msg_id']
        ids = ','.join(str(i['msg_id']) for i in items)
        text = f"[debounced {len(items)} msgs ids={ids}] " + ' | '.join(i['text'] for i in items)
        log.info(f'debounce: {len(items)} msgs combinadas, last_id={msg_id}')
    notify_assistant(msg_id, text, user)


def enqueue_message(msg_id, text, user, chat_id):
    global debounce_timer
    with debounce_lock:
        pending_buffer.append({'msg_id': msg_id, 'text': text, 'user': user, 'chat_id': chat_id})
        if debounce_timer is not None:
            try:
                debounce_timer.cancel()
            except Exception:
                pass
        debounce_timer = threading.Timer(DEBOUNCE_SECONDS, flush_pending)
        debounce_timer.daemon = True
        debounce_timer.start()


# ---------------------------------------------------------------- telegram util
def react(chat_id, msg_id, emoji='👀'):
    try:
        requests.post(f'{API}/setMessageReaction', json={
            'chat_id': chat_id, 'message_id': msg_id,
            'reaction': [{'type': 'emoji', 'emoji': emoji}]}, timeout=5)
    except Exception:
        pass


def start_typing(chat_id, duration=600):
    with typing_lock:
        typing_until[int(chat_id)] = time.time() + duration


def stop_typing(chat_id):
    with typing_lock:
        typing_until.pop(int(chat_id), None)


def typing_loop():
    while running:
        try:
            now = time.time()
            with typing_lock:
                active = [c for c, u in typing_until.items() if u > now]
                for c in [c for c, u in typing_until.items() if u <= now]:
                    del typing_until[c]
            for c in active:
                try:
                    requests.post(f'{API}/sendChatAction', json={'chat_id': c, 'action': 'typing'}, timeout=3)
                except Exception:
                    pass
        except Exception as e:
            log.debug(f'typing erro: {e}')
        time.sleep(4)


def download_telegram_file(file_id, dest_dir, msg_id, retries=2):
    for attempt in range(retries + 1):
        try:
            r = requests.get(f'{API}/getFile', params={'file_id': file_id}, timeout=20)
            if r.status_code != 200 or not r.json().get('ok'):
                log.error(f'getFile falhou: {r.text[:200]}')
                return None
            fp = r.json()['result']['file_path']
            ext = fp.split('.')[-1] if '.' in fp else 'ogg'
            dest = dest_dir / f'{msg_id}.{ext}'
            r2 = requests.get(f'https://api.telegram.org/file/bot{TOKEN}/{fp}', timeout=30)
            if r2.status_code != 200:
                log.error(f'download falhou: {r2.status_code}')
                return None
            dest.write_bytes(r2.content)
            return dest
        except Exception as e:
            log.error(f'download erro ({attempt + 1}/{retries + 1}): {type(e).__name__}')
            if attempt < retries:
                time.sleep(2)
    return None


def recuperar_audio_depois(file_id, kind, msg_id, user, chat_id, max_min=40):
    """Se o download do audio falhar, tenta de novo a cada minuto e entrega o texto depois."""
    def _run():
        fim = time.time() + max_min * 60
        while time.time() < fim:
            time.sleep(60)
            try:
                p = download_telegram_file(file_id, AUDIO_IN, msg_id, 0)
                if not p:
                    continue
                tr = transcribe_openai(p) or transcribe_local(p)
                txt = (f'[{kind}] (audio que chegou atrasado, msg {msg_id}) {tr}' if tr else
                       f'({kind} da msg {msg_id} chegou atrasado mas a transcricao falhou: peca para repetir)')
                enqueue_message(msg_id, txt, user, chat_id)
                return
            except Exception as e:
                log.error(f'recuperar audio {msg_id}: {type(e).__name__}')
        enqueue_message(msg_id, f'({kind} da msg {msg_id} nunca chegou em {max_min} min: peca para repetir)', user, chat_id)
    threading.Thread(target=_run, daemon=True).start()


# ---------------------------------------------------------------- video / audio de entrada
def extract_video_frames(video_path, dest_dir, msg_id, n=4):
    try:
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of',
                            'default=noprint_wrappers=1:nokey=1', str(video_path)],
                           capture_output=True, text=True, timeout=15)
        duration = float(r.stdout.strip())
    except Exception:
        duration = 10.0
    frames = []
    for i in range(n):
        dest = dest_dir / f'{msg_id}_f{i + 1}.jpg'
        try:
            subprocess.run(['ffmpeg', '-y', '-ss', str(duration * (i + 1) / (n + 1)), '-i', str(video_path),
                            '-frames:v', '1', '-q:v', '3', str(dest)], capture_output=True, timeout=20)
            if dest.exists() and dest.stat().st_size > 0:
                frames.append(dest)
        except Exception:
            pass
    return frames


def extract_video_audio(video_path, dest_dir, msg_id):
    dest = dest_dir / f'{msg_id}_audio.ogg'
    try:
        subprocess.run(['ffmpeg', '-y', '-i', str(video_path), '-vn', '-acodec', 'libopus', str(dest)],
                       capture_output=True, timeout=30)
        if dest.exists() and dest.stat().st_size > 0:
            return dest
    except Exception:
        pass
    return None


def transcribe_openai(audio_path):
    """Opcional: so se OPENAI_API_KEY existir. Sem chave, usa o Whisper local."""
    if not OPENAI_KEY:
        return None
    try:
        with open(audio_path, 'rb') as f:
            r = requests.post('https://api.openai.com/v1/audio/transcriptions',
                              headers={'Authorization': f'Bearer {OPENAI_KEY}'},
                              files={'file': (audio_path.name, f, 'audio/ogg')},
                              data={'model': 'whisper-1', 'language': WHISPER_LANG}, timeout=60)
        return r.json().get('text', '').strip() if r.status_code == 200 else None
    except Exception as e:
        log.error(f'whisper api erro: {type(e).__name__}')
        return None


_fw_model = None


def transcribe_local(audio_path):
    """Transcricao local com faster-whisper (gratis, sem enviar audio a terceiros)."""
    global _fw_model
    try:
        if _fw_model is None:
            from faster_whisper import WhisperModel
            _fw_model = WhisperModel(WHISPER_MODEL, device='cpu', compute_type='int8')
        segs, _ = _fw_model.transcribe(str(audio_path), language=WHISPER_LANG or None, beam_size=5)
        return ' '.join(s.text for s in segs).strip() or None
    except Exception as e:
        log.error(f'faster-whisper erro: {e}')
        return None


def transcribe(audio_path):
    return transcribe_local(audio_path) or transcribe_openai(audio_path)


# ---------------------------------------------------------------- voz de saida
def _to_ogg(src, msg_id, bitrate='32k', rate=None):
    ogg = AUDIO_OUT / f'{msg_id}.ogg'
    cmd = [BIN_FFMPEG, '-y', '-i', str(src), '-c:a', 'libopus', '-b:a', bitrate] + (['-ar', str(rate), '-ac', '1'] if rate else []) + [str(ogg)]
    r = subprocess.run(cmd, capture_output=True, timeout=30)
    return ogg if r.returncode == 0 and ogg.exists() else None


def synthesize_piper(text, msg_id):
    try:
        model = PIPER_DIR / f'{PIPER_VOICE}.onnx'
        if not model.exists():
            log.error(f'voz piper nao encontrada: {model}')
            return None
        wav = AUDIO_OUT / f'{msg_id}.wav'
        py = os.environ.get('PIPER_PYTHON') or sys.executable
        pp = subprocess.run([py, '-m', 'piper', '-m', str(model), '-f', str(wav)],
                            input=text.encode('utf-8'), capture_output=True, timeout=120)
        if pp.returncode != 0 or not wav.exists():
            log.error(f'piper falhou: {pp.stderr.decode()[:200]}')
            return None
        return _to_ogg(wav, msg_id)
    except Exception as e:
        log.error(f'piper erro: {e}')
        return None


def synthesize_gemini(text, msg_id):
    if not GEMINI_KEY:
        return None
    try:
        r = requests.post(
            f'https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_TTS_MODEL}:generateContent',
            headers={'x-goog-api-key': GEMINI_KEY, 'Content-Type': 'application/json'},
            json={'contents': [{'parts': [{'text': text}]}],
                  'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {
                      'prebuiltVoiceConfig': {'voiceName': GEMINI_TTS_VOICE}}}}}, timeout=60)
        if r.status_code != 200:
            log.error(f'gemini tts http {r.status_code}')
            return None
        pcm = base64.b64decode(r.json()['candidates'][0]['content']['parts'][0]['inlineData']['data'])
        wav = AUDIO_OUT / f'{msg_id}.wav'
        with wave.open(str(wav), 'wb') as o:
            o.setnchannels(1); o.setsampwidth(2); o.setframerate(24000); o.writeframes(pcm)
        return _to_ogg(wav, msg_id, rate=48000)
    except Exception as e:
        log.error(f'gemini tts erro: {type(e).__name__}')
        return None


def synthesize_elevenlabs(text, msg_id):
    if not (ELEVENLABS_KEY and ELEVENLABS_VOICE):
        return None
    try:
        r = requests.post(f'https://api.elevenlabs.io/v1/text-to-speech/{ELEVENLABS_VOICE}',
                          headers={'xi-api-key': ELEVENLABS_KEY, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg'},
                          json={'text': text, 'model_id': 'eleven_multilingual_v2'}, timeout=60)
        if r.status_code != 200:
            log.error(f'elevenlabs http {r.status_code}')
            return None
        mp3 = AUDIO_OUT / f'{msg_id}.mp3'
        mp3.write_bytes(r.content)
        return _to_ogg(mp3, msg_id, '48k')
    except Exception as e:
        log.error(f'elevenlabs erro: {type(e).__name__}')
        return None


def synthesize_edge(text, msg_id):
    voice = cfg('EDGE_TTS_VOICE', 'pt-BR-FranciscaNeural')
    try:
        mp3 = AUDIO_OUT / f'{msg_id}.mp3'
        pe = subprocess.run([BIN_EDGE_TTS, '--voice', voice, '--text', text, '--write-media', str(mp3)],
                            capture_output=True, timeout=90)
        if pe.returncode != 0 or not mp3.exists():
            return None
        return _to_ogg(mp3, msg_id, '48k')
    except Exception:
        return None


SYNTH = {'piper': synthesize_piper, 'gemini': synthesize_gemini, 'elevenlabs': synthesize_elevenlabs, 'edge': synthesize_edge}


def synthesize(text, msg_id):
    for name in TTS_ORDER:
        fn = SYNTH.get(name)
        if fn:
            ogg = fn(text, msg_id)
            if ogg:
                return ogg
    return None


# ---------------------------------------------------------------- status sem acordar a assistente
def _ler_progresso():
    try:
        return json.loads(PROGRESSO.read_text())
    except Exception:
        return None


def _texto_status():
    p = _ler_progresso()
    if not p:
        return 'Sem registro de atividade ainda (os hooks gravam a partir da primeira sessao).'
    idade = int(time.time() - p.get('ts', 0))
    quando = f'ha {idade}s' if idade < 90 else (f'ha {idade // 60}min' if idade < 5400 else f'ha {idade // 3600}h')
    if p.get('status') == 'trabalhando':
        return f"Trabalhando. Ultimo passo: {p.get('ferramenta')} ({quando})."
    return f'Ociosa {quando}.'


# ---------------------------------------------------------------- entrada
def handle_update(update):
    global _ultimo_aviso_ocupada
    msg = update.get('message') or update.get('edited_message')
    if not msg:
        return
    user_id = str(msg.get('from', {}).get('id', ''))
    if user_id not in ALLOWED_USERS:
        log.info(f'descartado: usuario nao autorizado ({user_id})')
        return
    msg_id = msg.get('message_id')
    chat_id = msg.get('chat', {}).get('id')
    user_name = msg.get('from', {}).get('first_name', user_id)
    text = msg.get('text') or msg.get('caption') or ''

    if text.strip().lower().startswith('/status'):
        _post_texto(chat_id, _texto_status(), msg_id)
        return

    for _k in ('document', 'video', 'audio', 'voice', 'video_note', 'photo'):
        _obj = msg.get(_k)
        if isinstance(_obj, list):
            _obj = _obj[-1] if _obj else None
        if _obj and (_obj.get('file_size') or 0) > 20 * 1024 * 1024:
            text = (f'[arquivo NAO baixado: {_obj.get("file_name") or _k}, {_obj["file_size"] / 1048576:.0f} MB. '
                    f'O Telegram so deixa bot baixar ate 20 MB: peca um link ou o arquivo comprimido] ' + (text or '')).strip()
            msg = dict(msg)
            msg.pop(_k, None)
            break

    audio_file_id = audio_kind = audio_path = transcript = None
    for kind in ('voice', 'audio', 'video_note'):
        if kind in msg:
            audio_file_id, audio_kind = msg[kind].get('file_id'), kind
            break
    if audio_file_id:
        audio_path = download_telegram_file(audio_file_id, AUDIO_IN, msg_id)
        if audio_path:
            transcript = transcribe(audio_path)
        if transcript:
            text = f'[{audio_kind}] {transcript}'
        elif not text:
            if not audio_path:
                text = (f'({audio_kind} - o audio ainda nao chegou; o bot tenta de novo e manda o texto '
                        f'transcrito depois como mensagem nova. NAO peca para repetir agora)')
                recuperar_audio_depois(audio_file_id, audio_kind, msg_id, user_name, chat_id)
            else:
                text = f'({audio_kind} - transcricao falhou)'

    if msg.get('photo'):
        p = download_telegram_file(msg['photo'][-1].get('file_id'), IMAGES_DIR, msg_id)
        if p:
            text = (f'[imagem: {p}] ' + text).strip()
    elif 'document' in msg:
        p = download_telegram_file(msg['document'].get('file_id'), DOCS_DIR, msg_id)
        if p:
            text = (f'[arquivo: {p}] ' + text).strip()
    elif 'video' in msg:
        vp = download_telegram_file(msg['video'].get('file_id'), VIDEOS_DIR, msg_id)
        if vp:
            frames = extract_video_frames(vp, VIDEOS_DIR, msg_id)
            va = extract_video_audio(vp, VIDEOS_DIR, msg_id)
            vt = transcribe(va) if va else None
            tag = f'[video: {vp}'
            if frames:
                tag += ', quadros: ' + ' | '.join(str(f) for f in frames)
            if vt:
                tag += f', audio: "{vt}"'
            text = (tag + '] ' + text).strip()
    if not text:
        text = '(non-text)'

    inbox_data = {'msg_id': msg_id, 'chat_id': chat_id, 'user_id': user_id, 'user_name': user_name, 'text': text,
                  'timestamp': datetime.now(timezone.utc).isoformat(), 'raw': msg}
    if audio_path:
        inbox_data.update(audio_file=str(audio_path), audio_kind=audio_kind, transcript=transcript)
    (INBOX / f'{msg_id}.json').write_text(json.dumps(inbox_data, indent=2, ensure_ascii=False))
    log.info(f'msg recebida msg_id={msg_id}')
    react(chat_id, msg_id, '👀')
    start_typing(chat_id)

    p = _ler_progresso()
    if (p and p.get('status') == 'trabalhando' and 45 < time.time() - p.get('ts', 0) < 900
            and time.time() - _ultimo_aviso_ocupada > 120):
        _ultimo_aviso_ocupada = time.time()
        _post_texto(chat_id, f'(recebi, {ASSISTANT} esta ocupada agora: {_texto_status()})', msg_id)
    enqueue_message(msg_id, text, user_name, chat_id)


def get_offset():
    f = STATE / 'last-update-id.txt'
    return int(f.read_text().strip()) + 1 if f.exists() else 0


def poll_loop():
    backoff = 1
    while running:
        try:
            r = requests.get(f'{API}/getUpdates', params={'offset': get_offset(), 'timeout': 30, 'limit': 100}, timeout=35)
            data = r.json() if r.status_code == 200 else {}
            if not data.get('ok'):
                log.warning(f'getUpdates http {r.status_code}')
                time.sleep(backoff); backoff = min(backoff * 2, 60); continue
            backoff = 1
            for update in data.get('result', []):
                try:
                    handle_update(update)
                except Exception as e:
                    log.error(f'handle_update erro: {e}')
                (STATE / 'last-update-id.txt').write_text(str(update['update_id']))
        except requests.exceptions.Timeout:
            continue
        except Exception as e:
            log.error(f'poll erro: {type(e).__name__}')
            time.sleep(backoff); backoff = min(backoff * 2, 60)


# ---------------------------------------------------------------- saida
def _md_para_html(text):
    """Marcacao simples (*negrito*, `codigo`, ```bloco```) -> HTML do Telegram.
    HTML e mais robusto que Markdown: underscore de nome tecnico nao quebra o parse."""
    blocos, inline = [], []
    text = re.sub(r'```(.*?)```', lambda m: (blocos.append(m.group(1)), f'\x00B{len(blocos) - 1}\x00')[1], text, flags=re.S)
    text = re.sub(r'`([^`]+)`', lambda m: (inline.append(m.group(1)), f'\x00I{len(inline) - 1}\x00')[1], text)
    text = html.escape(text, quote=False)
    text = re.sub(r'\*([^*\n]+)\*', r'<b>\1</b>', text)
    for i, b in enumerate(blocos):
        text = text.replace(f'\x00B{i}\x00', f'<pre>{html.escape(b, quote=False)}</pre>')
    for i, c in enumerate(inline):
        text = text.replace(f'\x00I{i}\x00', f'<code>{html.escape(c, quote=False)}</code>')
    return text


def _post_texto(chat_id, text, reply_to=None):
    reply = {'reply_parameters': {'message_id': int(reply_to)}} if reply_to else {}
    r = requests.post(f'{API}/sendMessage', json={'chat_id': chat_id, 'text': _md_para_html(text)[:4096],
                                                   'parse_mode': 'HTML', **reply}, timeout=(10, 45))
    if r.status_code == 400:
        r = requests.post(f'{API}/sendMessage', json={'chat_id': chat_id, 'text': text[:4096], **reply}, timeout=(10, 45))
    return r


def _resgatar_json_truncado(raw):
    base = raw.rstrip()
    for corte in range(0, 600):
        t = base[:len(base) - corte] if corte else base
        if t.endswith('\\'):
            continue
        for suf in ('"}', '"}]}', '}'):
            try:
                d = json.loads(t + suf)
            except Exception:
                continue
            if isinstance(d, dict) and d.get('text'):
                return d
    return None


def _requeue_failed():
    now = time.time()
    for ff in sorted(OUTBOX.glob('*.failed')):
        try:
            if now - ff.stat().st_mtime < 30:
                continue
            raw = ff.read_text()
            try:
                d = json.loads(raw)
            except ValueError:
                d = _resgatar_json_truncado(raw)
                if d:
                    d['text'] = d['text'].rstrip() + '\n\n[entrega parcial: o arquivo original truncou aqui]'
                    d.pop('_retries', None)
                    ff.write_text(json.dumps(d, ensure_ascii=False))
                    ff.rename(ff.with_suffix('.json'))
                    continue
                ff.rename(ff.with_suffix('.brokenjson'))
                try:
                    _post_texto(OWNER_CHAT, f'Aviso do bot: uma resposta saiu corrompida demais para recuperar ({ff.name}). Nada foi entregue.')
                except Exception:
                    pass
                continue
            n = int(d.get('_retries', 0))
            if n >= MAX_OUTBOX_RETRIES:
                continue
            d['_retries'] = n + 1
            ff.write_text(json.dumps(d, ensure_ascii=False))
            ff.rename(ff.with_suffix('.json'))
        except Exception as e:
            log.error(f'requeue erro {ff.name}: {e}')


def _enviar_documento(f, data, chat_id, text, reply_to, doc_path):
    legenda = _md_para_html(text) if text else ''
    cabe = bool(text) and len(legenda) <= 1024
    form = {'chat_id': chat_id}
    if cabe:
        form.update(caption=legenda, parse_mode='HTML')
    if reply_to:
        form['reply_parameters'] = json.dumps({'message_id': int(reply_to)})
    with open(doc_path, 'rb') as df:
        rd = requests.post(f'{API}/sendDocument', data=form, files={'document': (os.path.basename(doc_path), df)}, timeout=120)
    if rd.status_code == 200 and rd.json().get('ok'):
        if text and not cabe:  # legenda longa vai inteira, em mensagem separada (nunca truncar calado)
            _post_texto(chat_id, text)
        f.rename(SENT / f.name)
    else:
        log.error(f'sendDocument falhou: {rd.text[:200]}')
        f.rename(f.with_suffix('.failed'))


def outbox_loop():
    while running:
        try:
            for f in sorted(OUTBOX.glob('*.json')):
                data = {}
                try:
                    ja = SENT / f.name
                    if ja.exists() and time.time() - ja.stat().st_mtime < 900:
                        log.warning(f'outbox {f.name} duplicado (enviado ha <15min), descartado')
                        f.unlink()
                        continue
                    data = json.loads(f.read_text())
                    chat_id = data.get('chat_id', OWNER_CHAT)
                    text, reply_to, doc = data.get('text', ''), data.get('reply_to_message_id'), data.get('document')
                    if doc and os.path.exists(doc):
                        _enviar_documento(f, data, chat_id, text, reply_to, doc)
                        continue
                    if not text:
                        f.rename(f.with_suffix('.empty'))
                        continue
                    if data.get('voice') is True or data.get('audio') is True:
                        ogg = synthesize(text, f.stem)
                        if ogg:
                            form = {'chat_id': chat_id}
                            if reply_to:
                                form['reply_parameters'] = json.dumps({'message_id': int(reply_to)})
                            with open(ogg, 'rb') as af:
                                r = requests.post(f'{API}/sendVoice', data=form, files={'voice': (ogg.name, af, 'audio/ogg')}, timeout=30)
                        else:
                            log.warning(f'sintese de voz falhou, enviando texto: {f.name}')
                            r = _post_texto(chat_id, text, reply_to)
                    else:
                        r = _post_texto(chat_id, text, reply_to)
                    if r.status_code == 200 and r.json().get('ok'):
                        stop_typing(chat_id)
                        (SENT / f.name).write_text(json.dumps({**data, 'sent_at': datetime.now(timezone.utc).isoformat(),
                                                               'response': r.json().get('result', {})}, indent=2, ensure_ascii=False))
                        f.unlink()
                        log.info(f'enviado {f.name}')
                    else:
                        log.warning(f'envio falhou {f.name}: {r.text[:200]}')
                        f.rename(f.with_suffix('.failed'))
                except requests.exceptions.ReadTimeout:
                    # o pedido saiu e provavelmente foi entregue; reenviar duplicaria
                    try:
                        (SENT / f.name).write_text(json.dumps({**data, 'status': 'entregue_sem_confirmacao'}, ensure_ascii=False))
                        f.unlink()
                    except Exception:
                        pass
                except Exception as e:
                    log.error(f'outbox erro {f.name}: {e}')
                    try:
                        f.rename(f.with_suffix('.failed'))
                    except Exception:
                        pass
            _requeue_failed()
        except Exception as e:
            log.error(f'outbox loop erro: {e}')
        time.sleep(2)


def _stop(sig, frame):
    global running
    running = False


signal.signal(signal.SIGTERM, _stop)
signal.signal(signal.SIGINT, _stop)

if __name__ == '__main__':
    try:
        info = requests.get(f'{API}/getMe', timeout=10).json().get('result', {})
        log.info(f'bot: @{info.get("username")}')
    except Exception as e:
        log.error(f'getMe falhou: {type(e).__name__}')
        sys.exit(1)
    threading.Thread(target=outbox_loop, daemon=True).start()
    threading.Thread(target=typing_loop, daemon=True).start()
    poll_loop()
