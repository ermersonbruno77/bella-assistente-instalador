#!/usr/bin/env python3
"""Indexa um arquivo na memoria vetorial (memory_chunks).
  ingest.py <arquivo> "<rotulo>"
Rotulo = nome do arquivo sem extensao. Reingerir o MESMO rotulo substitui o anterior;
rotulo diferente cria duplicata. Texto: .md .txt .csv .json; PDF via pdftotext; .docx via python-docx."""
import hashlib, subprocess, sys
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bella_common import connect

from bella_common import env as _env
EMBED = f"http://127.0.0.1:{_env('MEM_PORT', '3007')}/embed"
TAM, SOBRA = 1200, 150


def ler(p):
    p = Path(p)
    if p.suffix.lower() == '.pdf':
        return subprocess.run(['pdftotext', str(p), '-'], capture_output=True, text=True).stdout
    if p.suffix.lower() == '.docx':
        import docx
        return '\n'.join(par.text for par in docx.Document(str(p)).paragraphs)
    return p.read_text(encoding='utf-8', errors='replace')


def trechos(texto):
    paras, atual, out = [x.strip() for x in texto.split('\n\n') if x.strip()], '', []
    for par in paras:
        while len(par) > TAM:
            out.append(par[:TAM]); par = par[TAM - SOBRA:]
        if len(atual) + len(par) + 2 > TAM and atual:
            out.append(atual); atual = ''
        atual = (atual + '\n\n' + par).strip()
    if atual:
        out.append(atual)
    return out


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    arq, rotulo = sys.argv[1], sys.argv[2]
    texto = ler(arq)
    partes = trechos(texto)
    h = hashlib.sha256(texto.encode()).hexdigest()
    conn = connect(); cur = conn.cursor()
    cur.execute('DELETE FROM memory_chunks WHERE source_file=%s', (rotulo,))
    for i, t in enumerate(partes):
        emb = requests.post(EMBED, json={'text': t[:4000]}, timeout=60).json()['embedding']
        v = '[' + ','.join(repr(float(x)) for x in emb) + ']'
        cur.execute('INSERT INTO memory_chunks(source_file,chunk_index,content,embedding,file_hash) VALUES(%s,%s,%s,%s::vector,%s)',
                    (rotulo, i, t, v, h))
    conn.commit(); conn.close()
    print(f'{rotulo}: {len(partes)} trechos indexados')


if __name__ == '__main__':
    main()
