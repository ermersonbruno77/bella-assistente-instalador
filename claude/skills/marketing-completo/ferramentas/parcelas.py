#!/usr/bin/env python3
"""Parcelamento no cartão (tabela Price).

parcela = P * i / (1 - (1 + i) ** -n)   (arredondada ao centavo)
total   = parcela * n

Taxa padrão: 3,49% ao mês (apenas exemplo: confira no painel da sua plataforma).
Também mostra o modo "sem juros para o cliente" (o produtor absorve).

Uso:
  python3 parcelas.py                      # tabela de valores de exemplo
  python3 parcelas.py 197 347 --n 12 --taxa 3.49
  python3 parcelas.py --md                 # saída em markdown
"""
import argparse
from decimal import Decimal, ROUND_HALF_UP

VALORES = [19, 37, 47, 67, 97, 197, 297, 497, 997]
Q = Decimal("0.01")


def cent(x):
    return Decimal(x).quantize(Q, rounding=ROUND_HALF_UP)


def price(preco, n=12, taxa_pct="3.49"):
    p, i = Decimal(str(preco)), Decimal(str(taxa_pct)) / 100
    parcela = cent(p * i / (1 - (1 + i) ** -n))
    return parcela, cent(parcela * n)


def sem_juros(preco, n=12, taxa_pct="3.49"):
    """Cliente paga preco/n; custo do produtor = preco menos valor presente das parcelas."""
    p, i = Decimal(str(preco)), Decimal(str(taxa_pct)) / 100
    parcela = cent(p / n)
    vp = parcela * (1 - (1 + i) ** -n) / i
    return parcela, cent(parcela * n), cent(p - vp)


def fmt(x):
    s = f"{x:,.2f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("valores", nargs="*", type=float)
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--taxa", default="3.49", help="% ao mês")
    ap.add_argument("--md", action="store_true")
    a = ap.parse_args()
    vals = a.valores or VALORES
    cab = ["À vista", f"{a.n}x com juros (parcela)", "Total com juros", "Juros pagos",
           f"{a.n}x sem juros (parcela)", "Custo do produtor (sem juros)"]
    if a.md:
        print("| " + " | ".join(cab) + " |")
        print("|" + "---|" * len(cab))
    else:
        print(f"Taxa {a.taxa}% a.m., {a.n}x, tabela Price")
        print("  ".join(f"{c:>16}" for c in cab))
    for v in vals:
        v = int(v) if float(v).is_integer() else v
        par, tot = price(v, a.n, a.taxa)
        sp, st, custo = sem_juros(v, a.n, a.taxa)
        linha = [f"R$ {fmt(Decimal(str(v)))}", f"R$ {fmt(par)}", f"R$ {fmt(tot)}",
                 f"R$ {fmt(tot - Decimal(str(v)))}", f"R$ {fmt(sp)}", f"R$ {fmt(custo)}"]
        print(("| " + " | ".join(linha) + " |") if a.md else "  ".join(f"{c:>16}" for c in linha))


if __name__ == "__main__":
    main()
