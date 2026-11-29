#!/usr/bin/env python3
"""Registro de promessas da assistente.

Regra: toda frase que descreve trabalho futuro ("vou fazer X", "o agente Y esta montando Z")
entra aqui ANTES de a mensagem sair. O cron `sweep` reescreve memory/promessas.md e cobra
a propria assistente quando algo passa do prazo sem entrega.

  promessas.py add "o que prometi" --dono <quem> --prazo 2h --evidencia "o que prova a entrega"
  promessas.py despachar <id> --nota "quem pegou e quando"
  promessas.py entregar  <id> --nota "prova conferida"
  promessas.py bloquear  <id> --nota "esperando decisao do dono"
  promessas.py cancelar  <id> --nota "motivo"
  promessas.py lista [--todas]
  promessas.py sweep
Prazo: 30m, 2h, 1d. Fechar exige nota; "entregar" exige evidencia registrada.
"""
import argparse, re, subprocess, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bella_common import connect, HOME


def prazo(s):
    m = re.fullmatch(r'(\d+)([mhd])', s or '2h')
    if not m:
        sys.exit('prazo invalido (use 30m, 2h, 1d)')
    n, u = int(m.group(1)), m.group(2)
    return datetime.now(timezone.utc) + timedelta(**{{'m': 'minutes', 'h': 'hours', 'd': 'days'}[u]: n})


def add(a):
    conn = connect(); cur = conn.cursor()
    cur.execute("INSERT INTO promessas(texto,dono,evidencia,prazo,msg_id) VALUES(%s,%s,%s,%s,%s) RETURNING id",
                (a.texto, a.dono, a.evidencia, prazo(a.prazo), a.msg_id))
    print(f'promessa {cur.fetchone()[0]} registrada'); conn.commit(); conn.close()


def mudar(a, status):
    if status in ('entregue', 'cancelada', 'bloqueada') and not a.nota:
        sys.exit('informe --nota')
    conn = connect(); cur = conn.cursor()
    if status == 'entregue':
        cur.execute('SELECT evidencia FROM promessas WHERE id=%s', (a.id,))
        r = cur.fetchone()
        if r and not (r[0] or '').strip():
            sys.exit('promessa sem evidencia registrada: nao da para fechar como entregue')
    fecha = 'now()' if status in ('entregue', 'cancelada') else 'NULL'
    cur.execute(f"UPDATE promessas SET status=%s, nota=%s, fechado_em={fecha} WHERE id=%s", (status, a.nota, a.id))
    print('ok' if cur.rowcount else 'id nao encontrado'); conn.commit(); conn.close()


def lista(a):
    conn = connect(); cur = conn.cursor()
    where = '' if a.todas else "WHERE status IN ('aberta','despachada','bloqueada')"
    cur.execute(f"SELECT id,status,dono,prazo::timestamp(0),left(texto,90) FROM promessas {where} ORDER BY prazo NULLS LAST LIMIT 50")
    for r in cur.fetchall():
        print(' | '.join(str(x) for x in r))
    conn.close()


def sweep(_):
    conn = connect(); cur = conn.cursor()
    cur.execute("SELECT id,status,dono,prazo,texto FROM promessas WHERE status IN ('aberta','despachada','bloqueada') ORDER BY prazo")
    rows = cur.fetchall()
    vencidas = [r for r in rows if r[1] != 'bloqueada' and r[3] and r[3] < datetime.now(timezone.utc)]
    out = ['# Promessas abertas', '', 'Gerado por tools/promessas.py sweep. Nao editar: feche pelo comando.', '']
    for r in rows:
        out.append(f"- #{r[0]} [{r[1]}] ({r[2]}) prazo {r[3]:%Y-%m-%d %H:%M} UTC: {r[4]}")
    d = HOME / 'memory'; d.mkdir(exist_ok=True)
    (d / 'promessas.md').write_text('\n'.join(out) + '\n')
    if vencidas:
        txt = '[sistema] PROMESSAS VENCIDAS sem entrega: ' + '; '.join(f'#{r[0]} {r[4][:70]}' for r in vencidas[:5]) + \
              '. Entregue, bloqueie (esperando o dono) ou cancele com nota. Nao deixe passar calada.'
        subprocess.run([str(HOME / 'tools' / 'inject.sh'), txt], timeout=20)
    conn.close()


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
sp = p.add_subparsers(dest='c', required=True)
x = sp.add_parser('add'); x.add_argument('texto'); x.add_argument('--dono', default='assistente')
x.add_argument('--prazo', default='2h'); x.add_argument('--evidencia', default=''); x.add_argument('--msg-id', default=None)
for nome in ('despachar', 'entregar', 'bloquear', 'cancelar'):
    y = sp.add_parser(nome); y.add_argument('id', type=int); y.add_argument('--nota', default='')
z = sp.add_parser('lista'); z.add_argument('--todas', action='store_true')
sp.add_parser('sweep')
a = p.parse_args()
{'add': add, 'lista': lista, 'sweep': sweep}.get(a.c, lambda a: mudar(a, {'despachar': 'despachada', 'entregar': 'entregue', 'bloquear': 'bloqueada', 'cancelar': 'cancelada'}[a.c]))(a)
