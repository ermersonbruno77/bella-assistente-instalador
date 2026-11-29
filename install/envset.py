#!/usr/bin/env python3
"""Grava/atualiza chaves em $BELLA_HOME/.env (permissao 600). Os VALORES vem do ambiente
(nunca da linha de comando, para nao aparecerem em `ps`). Uso: envset.py CHAVE1 CHAVE2 ...
So grava chave que ainda nao existe, a menos que FORCE=1."""
import os, sys
from pathlib import Path

arq = Path(os.environ['BELLA_HOME']) / '.env'
linhas = arq.read_text().splitlines() if arq.exists() else []
atual = {l.split('=', 1)[0]: i for i, l in enumerate(linhas) if '=' in l and not l.startswith('#')}
for k in sys.argv[1:]:
    v = os.environ.get(k, '')
    if ' ' in v:
        v = '"' + v.replace('"', '') + '"'
    nova = f'{k}={v}'
    if k in atual:
        if os.environ.get('FORCE') == '1':
            linhas[atual[k]] = nova
    else:
        linhas.append(nova)
old = os.umask(0o077)
arq.write_text('\n'.join(linhas) + '\n')
os.umask(old)
os.chmod(arq, 0o600)
