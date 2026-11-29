#!/usr/bin/env python3
"""Ferramenta web gratuita, sem chave.
  web.py search "consulta"            resultados do DuckDuckGo
  web.py fetch "https://url" [--tudo] texto limpo da pagina (requests; cai no navegador se vier vazio por JS)
Aviso: 200 com texto plausivel nao prova que a pagina foi lida inteira. O fetch corta em 12000
caracteres por padrao e AVISA quando corta; use --tudo para ler sem corte."""
import re, subprocess, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, urlparse, parse_qs, unquote
import requests

UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
LIMITE = 12000
BROWSER = Path(__file__).with_name('browser.py')
PISO_PROSA = 300


class _Texto(HTMLParser):
    SKIP = {'script', 'style', 'noscript', 'svg', 'head', 'nav', 'footer'}
    BLOCO = {'p', 'div', 'br', 'li', 'h1', 'h2', 'h3', 'h4', 'tr', 'section', 'article'}

    def __init__(self):
        super().__init__()
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        elif tag in self.BLOCO:
            self.out.append('\n')

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.out.append(data.strip() + ' ')


def html_para_texto(html):
    p = _Texto()
    p.feed(html)
    return re.sub(r'\n\s*\n+', '\n\n', ''.join(p.out)).strip()


def publico(url):
    u = urlparse(url)
    if u.scheme not in ('http', 'https') or not u.hostname:
        return False
    h = u.hostname.lower()
    return not (h in ('localhost',) or h.startswith(('127.', '10.', '192.168.', '169.254.')) or h.endswith('.local'))


def fetch(url, tudo=False):
    if not publico(url):
        sys.exit('recusado: URL nao publica')
    texto = ''
    try:
        r = requests.get(url, headers={'User-Agent': UA}, timeout=25)
        texto = html_para_texto(r.text)
        via = 'requests'
    except Exception as e:
        via = f'requests falhou ({type(e).__name__})'
    if len(texto) < PISO_PROSA and BROWSER.exists():
        r2 = subprocess.run([sys.executable, str(BROWSER), 'text', url], capture_output=True, text=True, timeout=120)
        if len(r2.stdout.strip()) > len(texto):
            texto, via = r2.stdout.strip(), 'navegador'
    print(f'[web] {via}', file=sys.stderr)
    if not tudo and len(texto) > LIMITE:
        print(f'[web] AVISO: texto cortado em {LIMITE} de {len(texto)} caracteres (use --tudo)', file=sys.stderr)
        texto = texto[:LIMITE]
    print(texto)


def search(q, n=8):
    r = requests.post('https://html.duckduckgo.com/html/', data={'q': q}, headers={'User-Agent': UA}, timeout=25)
    achados = re.findall(r'class="result__a" href="([^"]+)"[^>]*>(.*?)</a>.*?class="result__snippet"[^>]*>(.*?)</a>', r.text, re.S)
    for href, titulo, trecho in achados[:n]:
        m = parse_qs(urlparse(href).query).get('uddg')
        link = unquote(m[0]) if m else href
        limpa = lambda s: re.sub(r'<[^>]+>', '', s).strip()
        print(f'- {limpa(titulo)}\n  {link}\n  {limpa(trecho)}')
    if not achados:
        print('(sem resultados; tente reformular)')


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == 'search':
        search(' '.join(a[1:]))
    elif len(a) >= 2 and a[0] == 'fetch':
        fetch(a[1], '--tudo' in a)
    else:
        print(__doc__)
