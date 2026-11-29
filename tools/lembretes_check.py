#!/usr/bin/env python3
"""Cron de 1 min: dispara lembretes vencidos injetando um aviso na sessao da assistente."""
import subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bella_common import connect, HOME, env

conn = connect(); conn.autocommit = True; cur = conn.cursor()
cur.execute("SELECT id, texto FROM lembretes WHERE NOT enviado AND quando <= now() ORDER BY quando")
for lid, texto in cur.fetchall():
    prompt = (f"[sistema] LEMBRETE agendado disparou: '{texto}'. Envie agora ao dono no Telegram "
              f"(outbox, chat {env('OWNER_TELEGRAM_ID')}), de forma natural, lembrando disso.")
    subprocess.run([str(HOME / 'tools' / 'inject.sh'), prompt], timeout=15)
    cur.execute('UPDATE lembretes SET enviado=true WHERE id=%s', (lid,))
conn.close()
