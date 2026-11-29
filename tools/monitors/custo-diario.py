#!/usr/bin/env python3
"""Uma linha por dia: chamadas e tokens por agente (a partir de agente_atividade). Cron diario."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from bella_common import connect, HOME
conn = connect(); cur = conn.cursor()
cur.execute("""SELECT agente, count(*), coalesce(sum(tokens),0) FROM agente_atividade
               WHERE iniciado_em >= now() - interval '1 day' GROUP BY 1 ORDER BY 3 DESC""")
rows = cur.fetchall(); conn.close()
arq = HOME / 'memory' / 'custo-diario.tsv'
arq.parent.mkdir(exist_ok=True)
with arq.open('a') as f:
    import datetime
    f.write(f"{datetime.date.today()}\t" + '; '.join(f'{a}:{n}x:{t}' for a, n, t in rows) + '\n')
