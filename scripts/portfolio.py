#!/usr/bin/env python3
"""Resumo do portefólio a partir de acoes/dados/posicoes.csv e config.json.

Uso: python3 scripts/portfolio.py [resumo|limites]
Não vai à rede: `preco_atual` tem de estar preenchido no CSV (moeda da posição).
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent / "acoes" / "dados"


def carregar():
    cfg = json.loads((RAIZ / "config.json").read_text())
    linhas = []
    with open(RAIZ / "posicoes.csv", newline="") as f:
        for r in csv.DictReader(f):
            if not r.get("ticker"):
                continue
            q = float(r["quantidade"])
            pm = float(r["preco_medio"])
            pa = float(r["preco_atual"]) if r.get("preco_atual") else None
            r.update(q=q, pm=pm, pa=pa)
            r["valor"] = q * pa if pa is not None else None
            r["custo"] = q * pm
            linhas.append(r)
    return cfg, linhas


def pct(x, tot):
    return 100 * x / tot if tot else 0.0


def agrupar(linhas, chave, tot):
    d = defaultdict(float)
    for r in linhas:
        d[r.get(chave) or "n/d"] += r["valor"]
    return sorted(((k, pct(v, tot)) for k, v in d.items()), key=lambda x: -x[1])


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "resumo"
    cfg, linhas = carregar()
    if not linhas:
        print("Sem posições em acoes/dados/posicoes.csv.")
        return
    sem = [r["ticker"] for r in linhas if r["pa"] is None]
    if sem:
        print("FALTA preco_atual em:", ", ".join(sem))
        sys.exit(1)
    tot = sum(r["valor"] for r in linhas)
    custo = sum(r["custo"] for r in linhas)
    print(f"Valor total: {tot:,.2f} · custo: {custo:,.2f} · P&L: {tot-custo:+,.2f} ({pct(tot-custo, custo):+.1f}%)")
    print("(valores somados na moeda das posições; converter antes se houver várias moedas)")
    pesos = sorted(((r["ticker"], pct(r["valor"], tot), pct(r["valor"] - r["custo"], r["custo"]), r.get("bolsa_bucket", "")) for r in linhas), key=lambda x: -x[1])
    print("\nPosições (peso · P&L · bucket):")
    for t, p, pl, b in pesos:
        print(f"  {t:8s} {p:5.1f}% · {pl:+6.1f}% · {b}")
    hhi = sum((p / 100) ** 2 for _, p, _, _ in pesos)
    print(f"\nHHI: {hhi:.3f} (posições efetivas ≈ {1/hhi:.1f})")
    for chave in ("sector", "moeda", "bolsa_bucket"):
        print(f"\nPor {chave}:")
        for k, p in agrupar(linhas, chave, tot):
            print(f"  {k:14s} {p:5.1f}%")
    # Limites
    avisos = []
    for r in linhas:
        p = pct(r["valor"], tot)
        lim = cfg["max_posicao_tatica_pct"] if r.get("bolsa_bucket") == "tatico" else cfg["max_posicao_pct"]
        if r.get("tipo") != "etf" and p > lim:
            avisos.append(f"{r['ticker']}: {p:.1f}% > limite {lim}%")
        pl = pct(r["valor"] - r["custo"], r["custo"])
        if r.get("bolsa_bucket") == "tatico" and pl <= -cfg["stop_tatico_pct"]:
            avisos.append(f"{r['ticker']}: tática com {pl:.1f}% (stop {cfg['stop_tatico_pct']}%)")
    for k, p in agrupar(linhas, "sector", tot):
        if p > cfg["max_sector_pct"] and k not in ("n/d", "diversificado"):
            avisos.append(f"sector {k}: {p:.1f}% > {cfg['max_sector_pct']}%")
    nuc = dict(agrupar(linhas, "bolsa_bucket", tot)).get("nucleo", 0.0)
    if abs(nuc - cfg["nucleo_pct_alvo"]) > 10:
        avisos.append(f"núcleo {nuc:.1f}% vs alvo {cfg['nucleo_pct_alvo']}%")
    print("\nAVISOS:" if avisos else "\nSem violações de limites.")
    for a in avisos:
        print(" -", a)


if __name__ == "__main__":
    main()
