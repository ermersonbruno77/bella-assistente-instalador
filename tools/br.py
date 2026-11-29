#!/usr/bin/env python3
"""Consultas publicas brasileiras (BrasilAPI), sem chave:
  br.py cnpj <numero>   br.py cep <cep>   br.py feriados <ano>"""
import re, sys
import requests

B = 'https://brasilapi.com.br/api'


def get(path):
    r = requests.get(B + path, timeout=25, headers={'User-Agent': 'bella-tools'})
    return r.json() if r.status_code == 200 else {'erro': r.status_code, 'detalhe': r.text[:200]}


def main(a):
    import json
    if len(a) < 2:
        return print(__doc__)
    cmd, arg = a[0], re.sub(r'\D', '', a[1])
    if cmd == 'cnpj':
        d = get(f'/cnpj/v1/{arg}')
    elif cmd == 'cep':
        d = get(f'/cep/v2/{arg}')
    elif cmd == 'feriados':
        d = get(f'/feriados/v1/{arg}')
    else:
        return print(__doc__)
    print(json.dumps(d, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main(sys.argv[1:])
