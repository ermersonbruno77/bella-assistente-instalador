#!/usr/bin/env python3
"""Hook Stop: marca no arquivo de progresso que o turno acabou.
Nao grava a ultima fala da assistente: arquivo de estado nao deve guardar conteudo."""
import json, os, sys, time
from pathlib import Path
HOME = Path(os.environ.get('BELLA_HOME') or Path(__file__).resolve().parent.parent.parent)
ARQ = HOME / 'memory' / 'estado' / 'progresso.json'
try:
    json.load(sys.stdin)
except Exception:
    pass
try:
    ARQ.parent.mkdir(parents=True, exist_ok=True)
    tmp = ARQ.with_suffix('.tmp')
    tmp.write_text(json.dumps({'status': 'ocioso', 'ferramenta': None, 'ts': time.time()}))
    os.replace(tmp, ARQ); os.chmod(ARQ, 0o600)
except Exception:
    pass
sys.exit(0)
