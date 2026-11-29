"""Utilitarios comuns das ferramentas: caminhos, .env, banco e envio ao outbox."""
import json, os, secrets, time
from pathlib import Path

HOME = Path(os.environ.get('BELLA_HOME') or Path(__file__).resolve().parent.parent)


def env(name, default=''):
    """Le variavel do ambiente ou de $BELLA_HOME/.env (sem exportar nada)."""
    if os.environ.get(name):
        return os.environ[name]
    try:
        for line in (HOME / '.env').read_text().splitlines():
            if line.startswith(name + '='):
                return line.split('=', 1)[1].strip().strip('"').strip("'")
    except OSError:
        pass
    return default


def dsn():
    d = env('DATABASE_URL')
    if not d:
        raise SystemExit('DATABASE_URL nao definida em $BELLA_HOME/.env')
    return d


def connect():
    import psycopg2
    return psycopg2.connect(dsn())


def outbox_send(text, chat_id=None, voice=False, reply_to=None, document=None):
    """Escreve uma mensagem no outbox do bot. Nome unico: reescrever o mesmo nome em
    menos de 15 min faz o bot descartar a segunda mensagem como duplicada."""
    out = HOME / 'bot' / 'outbox'
    out.mkdir(parents=True, exist_ok=True)
    payload = {'chat_id': int(chat_id or env('OWNER_TELEGRAM_ID')), 'text': text}
    if voice:
        payload['voice'] = True
    if reply_to:
        payload['reply_to_message_id'] = reply_to
    if document:
        payload['document'] = document
    name = f"sys-{int(time.time())}-{secrets.token_hex(3)}.json"
    tmp = out / (name + '.tmp')
    tmp.write_text(json.dumps(payload, ensure_ascii=False))
    tmp.rename(out / name)
    return name
