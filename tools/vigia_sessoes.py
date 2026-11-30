#!/usr/bin/env python3
"""Vigia da sessao do Claude Code (servico bella-vigia).
1) Comando em primeiro plano ha mais de 75 s -> manda para segundo plano (ctrl+b ctrl+b), sem matar.
2) Contexto acima do limite -> reinicia a sessao, SO quando ela esta inteiramente livre
   (sem turno, sem tarefa em segundo plano, transcript parado e nenhuma mensagem sem resposta).
   No maximo 1 reinicio a cada 2 h.  Desligar so o item 2: touch $BELLA_HOME/memory/estado/VIGIA-CONTEXTO-DESLIGADO"""
import glob, json, os, re, subprocess, time
from pathlib import Path

HOME = Path(os.environ.get('BELLA_HOME') or Path(__file__).resolve().parent.parent)
SLUG = os.environ.get('BELLA_SLUG') or 'bella'
SESSION = os.environ.get('TMUX_SESSION', 'bella')
LIMITE_CTX = int(os.environ.get('VIGIA_LIMITE_CTX', '300000'))
BG_APOS_S, CHECA_CTX_S, INTERVALO_REINICIO_S = 75, 600, 2 * 3600
LOG = HOME / 'logs' / 'vigia-sessoes.log'
PROJ = Path.home() / '.claude' / 'projects'
st = {'hint_desde': None, 'ult_ctx': 0, 'ult_reinicio': 0}


def log(m):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open('a') as f:
        f.write(time.strftime('%F %T ') + m + '\n')


def sh(c, t=30):
    try:
        return subprocess.run(c, shell=True, capture_output=True, text=True, timeout=t).stdout
    except Exception:
        return ''


def tela():
    return sh(f'tmux capture-pane -t ={SESSION}: -p 2>/dev/null')


def transcript():
    for f in sorted(glob.glob(str(PROJ / '*' / '*.jsonl')), key=os.path.getmtime, reverse=True)[:15]:
        try:
            with open(f, 'rb') as fh:
                fh.seek(max(0, os.path.getsize(f) - 400_000))
                cauda = fh.read().decode('utf-8', 'ignore')
            if '"entrypoint":"cli"' in cauda.replace(' ', ''):
                return f, cauda
        except Exception:
            pass
    return None, ''


def contexto(cauda):
    for l in reversed(cauda.splitlines()):
        if '"usage"' not in l:
            continue
        try:
            u = (json.loads(l).get('message') or {}).get('usage') or {}
        except Exception:
            continue
        if u:
            return sum(u.get(k, 0) or 0 for k in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens'))
    return 0


def livre(arq):
    t = tela()
    if re.search(r'esc to interrupt|to run in background|running', t, re.I):
        return False
    if time.time() - os.path.getmtime(arq) < 300:
        return False
    inbox = sorted(glob.glob(str(HOME / 'bot' / 'inbox' / '*.json')), key=os.path.getmtime)
    sent = sorted(glob.glob(str(HOME / 'bot' / 'sent' / '*.json')), key=os.path.getmtime)
    if inbox and time.time() - os.path.getmtime(inbox[-1]) < 900:
        if not sent or os.path.getmtime(sent[-1]) < os.path.getmtime(inbox[-1]):
            return False
    return True


def passo():
    t = tela()
    if 'to run in background' in t:
        st['hint_desde'] = st['hint_desde'] or time.time()
        if time.time() - st['hint_desde'] > BG_APOS_S:
            sh(f'tmux send-keys -t ={SESSION}: C-b C-b')
            log('comando longo enviado ao segundo plano')
            st['hint_desde'] = None
    else:
        st['hint_desde'] = None
    if (HOME / 'memory/estado/VIGIA-CONTEXTO-DESLIGADO').exists() or time.time() - st['ult_ctx'] < CHECA_CTX_S:
        return
    st['ult_ctx'] = time.time()
    arq, cauda = transcript()
    if arq and contexto(cauda) > LIMITE_CTX and time.time() - st['ult_reinicio'] > INTERVALO_REINICIO_S and livre(arq):
        log(f'contexto {contexto(cauda)} acima do limite, reiniciando sessao')
        st['ult_reinicio'] = time.time()
        sh(f'sudo -n systemctl restart {SLUG}-agent')


if __name__ == '__main__':
    while True:
        try:
            passo()
        except Exception as e:
            log(f'erro: {type(e).__name__}')
        time.sleep(5)
