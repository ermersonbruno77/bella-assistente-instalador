#!/usr/bin/env python3
"""Hook PostToolUse: grava o passo atual da assistente em memory/estado/progresso.json.
Permite ao bot responder "/status" lendo o disco, mesmo com a assistente ocupada.
Minimo de proposito (roda a cada ferramenta); nunca falha em voz alta."""
import json, os, sys, time
from pathlib import Path
HOME = Path(os.environ.get('BELLA_HOME') or Path(__file__).resolve().parent.parent.parent)
ARQ = HOME / 'memory' / 'estado' / 'progresso.json'
try:
    d = json.load(sys.stdin)
except Exception:
    d = {}
try:
    ARQ.parent.mkdir(parents=True, exist_ok=True)
    tmp = ARQ.with_suffix('.tmp')
    tmp.write_text(json.dumps({'status': 'trabalhando', 'ferramenta': d.get('tool_name') or '?', 'ts': time.time(),
                               'session_id': d.get('session_id')}, ensure_ascii=False))
    os.replace(tmp, ARQ); os.chmod(ARQ, 0o600)
except Exception:
    pass
sys.exit(0)
