#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Maestro (OPCIONAL): divide um pedido entre motores de IA de empresas diferentes, roda em paralelo e junta.

  maestro.py "pedido autossuficiente" [--motores claude,codex,gemini] [--arquivo CAMINHO ...]
  maestro.py --status

Cada motor usa o login/chave do PROPRIO usuario, configurado no servidor dele:
  claude  -> CLI `claude` ja logado (sempre disponivel se a assistente roda)
  codex   -> CLI `codex` (OpenAI) logado com `codex login`        [opcional]
  gemini  -> CLI definido em GEMINI_CLI (ex.: `gemini`), logado    [opcional]
Nomes de modelo vem de MAESTRO_MODEL_CLAUDE / MAESTRO_MODEL_CODEX / MAESTRO_MODEL_GEMINI (vazio = padrao do CLI).
Quem divide e quem junta e o motor MAESTRO_PLANEJADOR (padrao: claude, ou o primeiro disponivel).
Tudo fica em $BELLA_HOME/maestro-runs/<id>/. Desligar: touch $BELLA_HOME/maestro-runs/DESLIGADO
"""
import argparse, concurrent.futures as cf, datetime, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

HOME = Path(os.environ.get('BELLA_HOME') or Path(__file__).resolve().parent.parent)
RUNS = HOME / 'maestro-runs'
LOG = RUNS / 'maestro.log'
TEMPO_PARTE = 20 * 60
NOME = {'claude': 'Claude', 'codex': 'Codex', 'gemini': 'Gemini'}


def envv(n, d=''):
    return os.environ.get(n, d)


def log(msg):
    RUNS.mkdir(parents=True, exist_ok=True)
    with LOG.open('a', encoding='utf-8') as f:
        f.write(f"{datetime.datetime.utcnow():%Y-%m-%d %H:%M:%S} {msg}\n")


def avisa(texto):
    """Aviso curto pelo outbox do bot. Falhar aqui nunca derruba o trabalho."""
    try:
        sys.path.insert(0, str(HOME / 'tools'))
        from bella_common import outbox_send
        outbox_send(texto)
    except Exception as e:
        log(f'aviso falhou: {type(e).__name__}')


def disponiveis():
    ok = []
    if shutil.which('claude'): ok.append('claude')
    if shutil.which('codex'): ok.append('codex')
    if envv('GEMINI_CLI') and shutil.which(envv('GEMINI_CLI')): ok.append('gemini')
    return ok


REGRA_PARTE = """

---
Voce e uma parte de um trabalho dividido entre varios motores de IA.
- Faca SO a sua parte. Outra IA cuida das demais.
- Sua pasta de trabalho e {pasta}. Nao altere nada fora dela, nao faca deploy, nao escreva em banco.
- Nao use nem copie senha, token ou chave, mesmo que ache em algum arquivo.
- Termine com o resultado completo em texto. Nao diga que vai continuar depois.
"""


def rodar(motor, prompt, pasta, rotulo):
    pasta = Path(pasta); pasta.mkdir(parents=True, exist_ok=True)
    saida = pasta / f'{rotulo}.saida.md'
    ini = time.time()
    modelo = envv(f'MAESTRO_MODEL_{motor.upper()}')
    if motor == 'claude':
        cmd = ['claude', '-p', prompt, '--output-format', 'json', '--dangerously-skip-permissions'] + (['--model', modelo] if modelo else [])
    elif motor == 'codex':
        cmd = ['codex', 'exec', '--skip-git-repo-check', '-C', str(pasta), '-o', str(saida)] + (['-m', modelo] if modelo else []) + [prompt]
    elif motor == 'gemini':
        cmd = [envv('GEMINI_CLI'), '-p', prompt] + (['--model', modelo] if modelo else [])
    else:
        return {'ok': False, 'texto': f'motor desconhecido: {motor}', 'seg': 0}
    try:
        r = subprocess.run(cmd, cwd=str(pasta), capture_output=True, text=True, timeout=TEMPO_PARTE, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return {'ok': False, 'texto': f'{motor} passou de {TEMPO_PARTE // 60} min', 'seg': int(time.time() - ini)}
    texto = r.stdout
    if motor == 'claude':
        try:
            d = json.loads(r.stdout); texto = d.get('result') or ''
            if d.get('is_error'):
                return {'ok': False, 'texto': texto or 'erro do claude', 'seg': int(time.time() - ini)}
        except Exception:
            pass
    elif motor == 'codex' and saida.exists():
        texto = saida.read_text(encoding='utf-8')
    texto = (texto or '').strip()
    ok = r.returncode == 0 and bool(texto)
    if not ok:
        texto = texto or (r.stderr or '')[-600:]
    saida.write_text(texto, encoding='utf-8')
    return {'ok': ok, 'texto': texto, 'seg': int(time.time() - ini)}


def extrair_json(t):
    m = re.search(r'\{.*\}', t or '', re.S)
    try:
        return json.loads(m.group(0)) if m else None
    except Exception:
        return None


PLANO = """Voce e o Maestro. Divida o pedido abaixo em partes INDEPENDENTES para motores de IA diferentes
trabalharem em paralelo. Motores disponiveis: {motores}.
Pontos fortes: codex = codigo, SQL, calculo, conferencia de logica; claude = analise, escrita, revisao critica;
gemini = pesquisa, resumo, levantamento de alternativas.
Regras: de 1 a 4 partes (se nao divide bem, UMA parte so); cada parte feita sem ver as outras; nunca duas
partes alterando o mesmo arquivo; instrucao autossuficiente (quem executa nao viu esta conversa).
Responda SO com JSON: {{"partes":[{{"id":1,"motor":"codex","titulo":"...","instrucao":"..."}}],"como_juntar":"..."}}

PEDIDO:
{pedido}
{arquivos}"""

JUNTAR = """Voce e o Maestro. Varias IAs fizeram partes de um pedido. Junte num resultado unico, direto, pronto
para entregar ao dono. Onde as partes discordarem, diga qual versao adotou e por que. Nao invente o que nenhuma
parte trouxe. Se alguma parte falhou, diga qual e o que ficou faltando.

PEDIDO ORIGINAL:
{pedido}

COMO JUNTAR:
{como}

RESULTADOS:
{partes}"""


def executar(pedido, motores, arquivos):
    rid = datetime.datetime.utcnow().strftime('%Y%m%d-%H%M%S')
    pasta = RUNS / rid; pasta.mkdir(parents=True, exist_ok=True)
    ref = '\n'.join(f'- arquivo de apoio: {a}' for a in arquivos)
    (pasta / 'pedido.md').write_text(pedido + ('\n\n' + ref if ref else ''), encoding='utf-8')
    planej = envv('MAESTRO_PLANEJADOR') or motores[0]
    if planej not in motores:
        planej = motores[0]
    p = rodar(planej, PLANO.format(motores=', '.join(motores), pedido=pedido, arquivos=('\nARQUIVOS DE APOIO:\n' + ref) if ref else ''), pasta, 'plano')
    plano = extrair_json(p['texto']) if p['ok'] else None
    if not plano or not plano.get('partes'):
        plano = {'partes': [{'id': 1, 'motor': motores[0], 'titulo': 'pedido inteiro', 'instrucao': pedido + '\n' + ref}], 'como_juntar': 'entregar a parte unica'}
    for parte in plano['partes']:
        if parte.get('motor') not in motores:
            parte['motor'] = motores[0]
    (pasta / 'plano.json').write_text(json.dumps(plano, ensure_ascii=False, indent=2), encoding='utf-8')
    avisa('[Maestro] Rodando ' + ', '.join(f"{NOME.get(x['motor'], x['motor'])}: {x['titulo']}" for x in plano['partes']))

    def faz(parte):
        instr = parte['instrucao'] + (('\n\nArquivos de apoio (so leitura):\n' + ref) if ref else '')
        res = rodar(parte['motor'], instr + REGRA_PARTE.format(pasta=pasta), pasta, f"parte{parte['id']}-{parte['motor']}")
        if not res['ok'] and parte['motor'] != 'claude' and 'claude' in motores:
            res = rodar('claude', instr + REGRA_PARTE.format(pasta=pasta), pasta, f"parte{parte['id']}-claude")
            parte['motor'] += ' (refeito no claude)'
        return parte, res

    with cf.ThreadPoolExecutor(max_workers=3) as ex:
        feitos = list(ex.map(faz, plano['partes']))
    blocos = [f"### Parte {p['id']} ({p['motor']}, {'OK' if r['ok'] else 'FALHOU'}, {r['seg']}s): {p['titulo']}\n{r['texto'][:15000]}" for p, r in feitos]
    if len(feitos) == 1 and feitos[0][1]['ok']:
        final = feitos[0][1]['texto']
    else:
        j = rodar(planej, JUNTAR.format(pedido=pedido, como=plano.get('como_juntar', ''), partes='\n\n'.join(blocos)), pasta, 'juntar')
        final = j['texto'] if j['ok'] else 'Nao consegui juntar automaticamente. Partes:\n\n' + '\n\n'.join(blocos)
    (pasta / 'final.md').write_text(final, encoding='utf-8')
    resumo = ' | '.join(f"parte {p['id']}: {p['motor']}{'' if r['ok'] else ' (falhou)'}" for p, r in feitos)
    log(f'{rid} fim {resumo}')
    return f'[Maestro {rid} | {resumo}]\n\n{final}'


def status():
    if not RUNS.exists():
        return 'nenhuma execucao ainda'
    out = []
    for d in sorted(x for x in RUNS.iterdir() if x.is_dir())[-8:]:
        out.append(f"{d.name} | {'pronto' if (d / 'final.md').exists() else 'em andamento ou falhou'}")
    return '\n'.join(out)


if __name__ == '__main__':
    if (RUNS / 'DESLIGADO').exists():
        print('Maestro desligado. Faca o trabalho sem ele.'); sys.exit(2)
    ap = argparse.ArgumentParser()
    ap.add_argument('pedido', nargs='?'); ap.add_argument('--motores', default='')
    ap.add_argument('--arquivo', action='append', default=[]); ap.add_argument('--status', action='store_true')
    a = ap.parse_args()
    if a.status:
        print(status()); sys.exit(0)
    if not a.pedido:
        print(__doc__); sys.exit(1)
    disp = disponiveis()
    motores = [m.strip() for m in a.motores.split(',') if m.strip() in disp] if a.motores else disp
    if not motores:
        sys.exit('nenhum motor disponivel (instale/loge o claude, codex ou gemini)')
    print(executar(a.pedido, motores, a.arquivo))
