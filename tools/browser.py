#!/usr/bin/env python3
"""Navegador autonomo (Playwright, headless). Uso:
  browser.py text <url>                      texto renderizado
  browser.py screenshot <url> [saida.png]    captura a pagina inteira (a assistente le a imagem)
  browser.py pdf <url> [saida.pdf]
  browser.py run acoes.json                  automacao: lista de acoes
Acoes (JSON): {"goto":url} {"fill":[seletor,texto]} {"click":seletor} {"press":tecla}
              {"wait":segundos} {"waitfor":seletor} {"text":true} {"screenshot":"arquivo.png"} {"pdf":"arquivo.pdf"}
Saidas so dentro de $BELLA_HOME/workspace (ou /tmp). Nao guarde senha em arquivo de acoes."""
import json, os, sys
from pathlib import Path

HOME = Path(os.environ.get('BELLA_HOME') or Path(__file__).resolve().parent.parent)
WORK = HOME / 'workspace'
WORK.mkdir(parents=True, exist_ok=True)
ALLOWED = [WORK.resolve(), Path('/tmp').resolve()]
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'


def safe_out(p, default):
    path = Path(p or WORK / default).expanduser().resolve()
    if not any(str(path).startswith(str(a) + os.sep) or path == a for a in ALLOWED):
        sys.exit(f'saida fora de {WORK}: recusado')
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def with_page(fn):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, args=['--no-sandbox'])
        ctx = b.new_context(user_agent=UA, viewport={'width': 1366, 'height': 900})
        page = ctx.new_page()
        page.set_default_timeout(30000)
        try:
            return fn(page)
        finally:
            b.close()


def main(a):
    if len(a) < 2:
        return print(__doc__)
    cmd = a[0]
    if cmd == 'text':
        def f(p):
            p.goto(a[1], wait_until='networkidle'); return p.inner_text('body')
        print(with_page(f))
    elif cmd == 'screenshot':
        out = safe_out(a[2] if len(a) > 2 else None, 'screenshot.png')
        def f(p):
            p.goto(a[1], wait_until='networkidle'); p.screenshot(path=str(out), full_page=True)
        with_page(f); print(out)
    elif cmd == 'pdf':
        out = safe_out(a[2] if len(a) > 2 else None, 'pagina.pdf')
        def f(p):
            p.goto(a[1], wait_until='networkidle'); p.pdf(path=str(out))
        with_page(f); print(out)
    elif cmd == 'run':
        acoes = json.loads(Path(a[1]).read_text())
        def f(p):
            for ac in acoes:
                k, v = next(iter(ac.items()))
                if k == 'goto': p.goto(v, wait_until='networkidle')
                elif k == 'fill': p.fill(v[0], v[1])
                elif k == 'click': p.click(v)
                elif k == 'press': p.keyboard.press(v)
                elif k == 'wait': p.wait_for_timeout(float(v) * 1000)
                elif k == 'waitfor': p.wait_for_selector(v)
                elif k == 'text': print(p.inner_text('body'))
                elif k == 'screenshot': p.screenshot(path=str(safe_out(v, 'shot.png')), full_page=True)
                elif k == 'pdf': p.pdf(path=str(safe_out(v, 'pagina.pdf')))
        with_page(f)
    else:
        print(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
