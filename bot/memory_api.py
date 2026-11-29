#!/usr/bin/env python3
"""Servico de memoria semantica local (pgvector + fastembed, sem chave de API). Porta 3007.

Rotas:  GET /health   POST /embed {text|texts}   POST /search {query, limit, fonte}
fonte: "memoria" (arquivos indexados), "conversa" (historico) ou omitido (as duas).
Pergunta de REGRA deve usar fonte=memoria: frase de conversa ganha de texto de regra no ranking.
"""
import os
from pathlib import Path
from typing import Optional, List
from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
from fastembed import TextEmbedding


def _dsn():
    if os.environ.get('DATABASE_URL'):
        return os.environ['DATABASE_URL']
    home = Path(os.environ.get('BELLA_HOME') or Path(__file__).resolve().parent.parent)
    for line in (home / '.env').read_text().splitlines():
        if line.startswith('DATABASE_URL='):
            return line.split('=', 1)[1].strip().strip('"').strip("'")
    raise SystemExit('DATABASE_URL nao encontrada')


DSN = _dsn()
MODEL_NAME = os.environ.get('EMBED_MODEL', 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')
model = TextEmbedding(model_name=MODEL_NAME)
app = FastAPI(title='bella-memory')


def embed_one(text):
    return list(model.embed([text or '']))[0].tolist()


def vec_str(v):
    return '[' + ','.join(repr(float(x)) for x in v) + ']'


@app.get('/health')
def health():
    return {'ok': True, 'model': MODEL_NAME, 'dim': 384}


class EmbedReq(BaseModel):
    text: Optional[str] = None
    texts: Optional[List[str]] = None


@app.post('/embed')
def embed(req: EmbedReq):
    if req.texts is not None:
        return {'embeddings': [e.tolist() for e in model.embed(req.texts)]}
    return {'embedding': embed_one(req.text or '')}


class SearchReq(BaseModel):
    query: str
    limit: int = 10
    fonte: Optional[str] = None


CONVERSA = """(SELECT content AS text, 'conversa' AS source, created_at, 1-(embedding<=>%(q)s::vector) AS sim
   FROM conversation_history WHERE embedding IS NOT NULL ORDER BY embedding<=>%(q)s::vector LIMIT %(k)s)"""
MEMORIA = """(SELECT content AS text, 'memoria:'||coalesce(source_file,'') AS source, created_at, 1-(embedding<=>%(q)s::vector) AS sim
   FROM memory_chunks WHERE embedding IS NOT NULL ORDER BY embedding<=>%(q)s::vector LIMIT %(k)s)"""


@app.post('/search')
def search(req: SearchReq):
    fonte = (req.fonte or '').strip().lower() or None
    if fonte not in (None, 'memoria', 'conversa'):
        return {'erro': f'fonte invalida: {fonte}. use memoria, conversa, ou omita'}
    corpo = MEMORIA if fonte == 'memoria' else CONVERSA if fonte == 'conversa' else CONVERSA + ' UNION ALL ' + MEMORIA
    sql = corpo + ' ORDER BY sim DESC LIMIT %(k)s'
    conn = psycopg2.connect(DSN)
    try:
        cur = conn.cursor()
        cur.execute(sql, {'q': vec_str(embed_one(req.query)), 'k': int(req.limit)})
        rows = cur.fetchall()
    finally:
        conn.close()
    results = [{'text': r[0], 'source': r[1], 'created_at': str(r[2]), 'similarity': round(float(r[3]), 4)} for r in rows]
    return {'query': req.query, 'count': len(results), 'results': results}
