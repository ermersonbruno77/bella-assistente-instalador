#!/usr/bin/env python3
"""Registro de delegacao a subagentes (painel de quem faz o que).
  agente_log.py inicio <agente> "<tarefa>"              -> imprime o id
  agente_log.py passo  <id> "<o que aconteceu>"
  agente_log.py fim    <id> ok|falha "<resultado>" --tokens N
  agente_log.py lista [--rodando]
O numero de tokens e o do RETORNO da invocacao do subagente (o proprio agente nao tem contador).
"""
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bella_common import connect

p = argparse.ArgumentParser()
sp = p.add_subparsers(dest='c', required=True)
i = sp.add_parser('inicio'); i.add_argument('agente'); i.add_argument('tarefa'); i.add_argument('--frente')
ps = sp.add_parser('passo'); ps.add_argument('id', type=int); ps.add_argument('texto')
f = sp.add_parser('fim'); f.add_argument('id', type=int); f.add_argument('status', choices=['ok', 'falha', 'cancelado'])
f.add_argument('resultado'); f.add_argument('--tokens', type=int)
l = sp.add_parser('lista'); l.add_argument('--rodando', action='store_true')
a = p.parse_args()
conn = connect(); conn.autocommit = True; cur = conn.cursor()
if a.c == 'inicio':
    cur.execute("INSERT INTO agente_atividade(agente,tarefa,frente) VALUES(%s,%s,%s) RETURNING id", (a.agente, a.tarefa, a.frente))
    print(cur.fetchone()[0])
elif a.c == 'passo':
    cur.execute("INSERT INTO agente_atividade_passo(atividade_id,texto) VALUES(%s,%s)", (a.id, a.texto))
elif a.c == 'fim':
    cur.execute("UPDATE agente_atividade SET terminado_em=now(), status=%s, resultado=%s, tokens=%s WHERE id=%s",
                (a.status, a.resultado, a.tokens, a.id))
    if a.tokens is None:
        print('AVISO: sem --tokens; o consumo fica invisivel no painel', file=sys.stderr)
else:
    cond = "WHERE status='rodando'" if a.rodando else ''
    cur.execute(f"SELECT id,agente,status,tokens,left(tarefa,60),iniciado_em::timestamp(0) FROM agente_atividade {cond} ORDER BY id DESC LIMIT 30")
    for r in cur.fetchall():
        print(' | '.join(str(x) for x in r))
conn.close()
