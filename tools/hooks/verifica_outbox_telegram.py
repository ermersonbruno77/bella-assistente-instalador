#!/usr/bin/env python3
"""Hook Stop: bloqueia o fim do turno se a ultima mensagem do Telegram ainda nao tem
resposta em outbox/ ou sent/. Responder so no terminal NAO entrega nada ao dono."""
import json, os, re, subprocess, sys
from pathlib import Path
HOME = Path(os.environ.get('BELLA_HOME') or Path(__file__).resolve().parent.parent.parent)
OUTBOX, SENT = HOME / 'bot' / 'outbox', HOME / 'bot' / 'sent'


def ultimo_msg_id(transcript):
    ultimo = None
    with open(transcript, encoding='utf-8', errors='replace') as f:
        for linha in f:
            if 'msg_id=' not in linha:
                continue
            try:
                e = json.loads(linha)
            except Exception:
                continue
            if e.get('type') != 'user':
                continue
            c = (e.get('message') or {}).get('content')
            if isinstance(c, str):
                texto = c
            elif isinstance(c, list):
                if any(isinstance(b, dict) and b.get('type') == 'tool_result' for b in c):
                    continue
                texto = ' '.join(b.get('text', '') for b in c if isinstance(b, dict) and b.get('type') == 'text')
            else:
                continue
            if texto.lstrip().startswith('[telegram from'):
                m = re.search(r'msg_id=(\d+)', texto)
                if m:
                    ultimo = m.group(1)
    return ultimo


def ja_respondeu(msg_id):
    if (OUTBOX / f'{msg_id}.json').exists() or (SENT / f'{msg_id}.json').exists():
        return True
    padrao = r'"reply_to_message_id":[[:space:]]*' + msg_id + r'([^0-9]|$)'
    r = subprocess.run(['grep', '-rlE', padrao, str(OUTBOX), str(SENT)], capture_output=True, text=True)
    return r.returncode == 0 and bool(r.stdout.strip())


try:
    d = json.load(sys.stdin)
    tr = d.get('transcript_path')
    if tr and Path(tr).exists():
        mid = ultimo_msg_id(tr)
        if mid and not ja_respondeu(mid):
            print(json.dumps({'decision': 'block', 'reason': (
                f'A mensagem do Telegram msg_id={mid} ainda nao tem arquivo em outbox/ nem sent/. '
                'Responder em texto no terminal nao entrega nada: o dono so recebe o que passa pelo outbox. '
                'Escreva o JSON agora, com uma ferramenta de escrita (nao echo), antes de terminar o turno.')},
                ensure_ascii=False))
except Exception:
    pass
sys.exit(0)
