#!/usr/bin/env python3
"""Fila de tarefas longas, executadas fora da sessao principal.

Por que existe: subagente em segundo plano morre junto com a sessao quando ela reinicia.
Aqui a assistente so INSERE uma linha; quem executa e o servico `bella-tarefas`, num cgroup proprio.
Reiniciar a assistente nao alcanca a tarefa. Ao terminar, o worker escreve o resultado no outbox.

Uso (assistente):
  tarefa_longa.py criar "resumo curto" "prompt AUTOSSUFICIENTE"   # quem executa nao viu a conversa
  tarefa_longa.py listar | ver <id> | cancelar <id>
Worker (systemd): tarefa_longa.py trabalhar
"""
import os, signal, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bella_common import connect, HOME, outbox_send, env

TEMPO_MAX = int(env('TAREFA_TEMPO_MAX_S', str(2 * 3600)))
MAX_TENTATIVAS = 3
ESPERA_LIMITE_S = 15 * 60


def criar(desc, prompt):
    conn = connect(); cur = conn.cursor()
    cur.execute("INSERT INTO tarefa_longa(descricao,prompt,status) VALUES(%s,%s,'pendente') RETURNING id", (desc, prompt))
    i = cur.fetchone()[0]; conn.commit(); conn.close()
    print(f'tarefa {i} criada')


def listar():
    conn = connect(); cur = conn.cursor()
    cur.execute("SELECT id,status,left(descricao,60),criado_em::timestamp(0) FROM tarefa_longa ORDER BY id DESC LIMIT 20")
    for r in cur.fetchall():
        print(' | '.join(str(x) for x in r))
    conn.close()


def ver(i):
    conn = connect(); cur = conn.cursor()
    cur.execute("SELECT status,descricao,tentativas,coalesce(resultado,'') FROM tarefa_longa WHERE id=%s", (i,))
    r = cur.fetchone(); conn.close()
    print('nao existe' if not r else f'status={r[0]} tentativas={r[2]}\n{r[1]}\n---\n{r[3][:6000]}')


def cancelar(i):
    """Marca como cancelada e mata o processo, se houver. Nao usa UPDATE direto no banco
    porque o worker segura a transacao durante a execucao."""
    conn = connect(); conn.autocommit = True; cur = conn.cursor()
    cur.execute("SELECT pid FROM tarefa_longa WHERE id=%s AND status IN ('pendente','rodando')", (i,))
    r = cur.fetchone()
    if r and r[0]:
        try:
            os.killpg(os.getpgid(r[0]), signal.SIGTERM)
        except OSError:
            pass
    cur.execute("UPDATE tarefa_longa SET status='cancelada', terminado_em=now() WHERE id=%s AND status IN ('pendente','rodando')", (i,))
    print('cancelada' if cur.rowcount else 'nada a cancelar')
    conn.close()


def executar(tid, desc, prompt):
    conn = connect(); conn.autocommit = True; cur = conn.cursor()
    envp = dict(os.environ)
    envp['PATH'] = '/usr/local/bin:/usr/bin:/bin:' + envp.get('PATH', '')
    cmd = ['claude', '-p', prompt, '--dangerously-skip-permissions']
    p = subprocess.Popen(cmd, cwd=str(HOME), env=envp, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         stdin=subprocess.DEVNULL, text=True, start_new_session=True)
    cur.execute("UPDATE tarefa_longa SET pid=%s WHERE id=%s", (p.pid, tid))
    try:
        out, _ = p.communicate(timeout=TEMPO_MAX)
    except subprocess.TimeoutExpired:
        os.killpg(os.getpgid(p.pid), signal.SIGTERM)
        out = f'(passou de {TEMPO_MAX // 60} min e foi encerrada)'
    out = (out or '').strip()
    low = out.lower()
    if p.returncode and ('limit' in low and ('reset' in low or 'usage' in low)):
        # cota da conta acabou: espera e tenta de novo, nao falha de vez
        cur.execute("UPDATE tarefa_longa SET status='pendente', tentativas=tentativas+1 WHERE id=%s", (tid,))
        time.sleep(ESPERA_LIMITE_S)
        return
    status = 'concluida' if p.returncode == 0 else 'falhou'
    cur.execute("UPDATE tarefa_longa SET status=%s, terminado_em=now(), resultado=%s WHERE id=%s", (status, out[-20000:], tid))
    resumo = out[:3000] if out else '(sem saida)'
    outbox_send(f"Tarefa {tid} ({desc[:60]}) {'terminou' if status == 'concluida' else 'falhou'}:\n\n{resumo}")


def trabalhar():
    # worker unico: o que estava 'rodando' quando ele morreu volta para a fila
    c0 = connect(); c0.autocommit = True
    c0.cursor().execute("UPDATE tarefa_longa SET status='pendente' WHERE status='rodando'"); c0.close()
    while True:
        try:
            conn = connect(); conn.autocommit = True; cur = conn.cursor()
            cur.execute("""UPDATE tarefa_longa SET status='rodando', iniciado_em=now(), tentativas=tentativas+1
                           WHERE id=(SELECT id FROM tarefa_longa WHERE status='pendente' AND tentativas<%s
                                     ORDER BY id LIMIT 1 FOR UPDATE SKIP LOCKED)
                           RETURNING id, descricao, prompt""", (MAX_TENTATIVAS,))
            r = cur.fetchone(); conn.close()
            if r:
                executar(*r)
                continue
        except Exception as e:
            print('erro no worker:', type(e).__name__, file=sys.stderr)
        time.sleep(10)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['criar'] and len(a) == 3: criar(a[1], a[2])
    elif a[:1] == ['listar']: listar()
    elif a[:1] == ['ver'] and len(a) == 2: ver(int(a[1]))
    elif a[:1] == ['cancelar'] and len(a) == 2: cancelar(int(a[1]))
    elif a[:1] == ['trabalhar']: trabalhar()
    else: print(__doc__)
