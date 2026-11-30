#!/usr/bin/env python3
"""Consolida inbox/ e sent/ no Postgres com embeddings locais (cron a cada 5 min).
Chave de sessao: telegram:<ID_DONO>.  Idempotente (tabela ingested_files)."""
import os, json, glob
from pathlib import Path
import requests, psycopg2

HOME = Path(os.environ.get('BELLA_HOME') or Path(__file__).resolve().parent.parent)


def _env(name):
    if os.environ.get(name):
        return os.environ[name]
    for line in (HOME / '.env').read_text().splitlines():
        if line.startswith(name + '='):
            return line.split('=', 1)[1].strip().strip('"').strip("'")
    return ''


BOT_DIR = HOME / 'bot'
API = f"http://127.0.0.1:{_env('MEM_PORT') or '3007'}/embed"
DSN = _env('DATABASE_URL')
SESSION = f"telegram:{_env('OWNER_TELEGRAM_ID')}"


def embed(text):
    try:
        return requests.post(API, json={'text': (text or '')[:4000]}, timeout=60).json().get('embedding')
    except Exception as e:
        print('embed erro:', type(e).__name__)
        return None


def vec(v):
    return ('[' + ','.join(repr(float(x)) for x in v) + ']') if v else None


def main():
    conn = psycopg2.connect(DSN)
    conn.autocommit = True
    cur = conn.cursor()
    cur.execute('SELECT fname FROM ingested_files')
    done = {r[0] for r in cur.fetchall()}
    inserted = 0

    def ingest(pattern, role, tsfield):
        nonlocal inserted
        for f in sorted(glob.glob(pattern)):
            key = ('inbox:' if role == 'user' else 'sent:') + os.path.basename(f)
            if key in done:
                continue
            try:
                d = json.load(open(f, encoding='utf-8'))
                text, ts = (d.get('text') or '').strip(), d.get(tsfield)
                if text:
                    cur.execute("INSERT INTO conversation_history(session_key,agent_id,role,content,embedding,created_at) "
                                "VALUES(%s,'main',%s,%s,%s::vector,COALESCE(%s::timestamptz,now()))",
                                (SESSION, role, text, vec(embed(text)), ts))
                    inserted += 1
                cur.execute('INSERT INTO ingested_files(fname) VALUES(%s) ON CONFLICT DO NOTHING', (key,))
            except Exception as e:
                print('erro', f, type(e).__name__)

    ingest(str(BOT_DIR / 'inbox' / '*.json'), 'user', 'timestamp')
    ingest(str(BOT_DIR / 'sent' / '*.json'), 'assistant', 'sent_at')

    cur.execute('SELECT id, content FROM conversation_history WHERE embedding IS NULL LIMIT 500')
    back = 0
    for cid, content in cur.fetchall():
        emb = vec(embed(content or ''))
        if emb:
            cur.execute('UPDATE conversation_history SET embedding=%s::vector WHERE id=%s', (emb, cid))
            back += 1
    cur.execute('SELECT count(*), count(embedding) FROM conversation_history')
    tot, withemb = cur.fetchone()
    print(f'inseridos={inserted} backfill={back} total={tot} com_embedding={withemb}')
    conn.close()


if __name__ == '__main__':
    main()
