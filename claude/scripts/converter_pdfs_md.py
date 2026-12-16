#!/usr/bin/env python3
"""Gera, ao lado de cada PDF, uma cópia em Markdown (mesmo nome, extensão .md).

Texto corrido vira parágrafos; tabelas detectadas pelo PyMuPDF viram tabelas
Markdown, na ordem em que aparecem na página. O PDF continua sendo o original.
Pula PDFs que já têm .md mais novo que eles.

Uso:  python3 claude/scripts/converter_pdfs_md.py [pasta ...]
      (padrão: .../05_DOCUMENTOS_FISCAIS_ELETRONICOS/04_PORTAIS_OFICIAIS)
"""
import html
import os
import re
import sys

import pymupdf

RAIZ_REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # claude/scripts/ -> raiz
PADRAO = os.path.join(RAIZ_REPO, "Acervo",
                      "05_DOCUMENTOS_FISCAIS_ELETRONICOS", "04_PORTAIS_OFICIAIS")
AVISO = ("> Conversão automática do PDF original `{nome}` para facilitar a busca. "
         "Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.\n")


def celula(c):
    return html.escape(re.sub(r"\s+", " ", c or ""), quote=False).replace("|", "\\|").strip()


def tabela_md(t):
    linhas = [[celula(c) for c in l] for l in t.extract() if any(c for c in l)]
    if not linhas:
        return ""
    n = max(len(l) for l in linhas)
    linhas = [l + [""] * (n - len(l)) for l in linhas]
    out = ["| " + " | ".join(linhas[0]) + " |", "|" + " --- |" * n]
    out += ["| " + " | ".join(l) + " |" for l in linhas[1:]]
    return "\n".join(out)


def dentro(b, r):
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    return r.x0 - 1 <= cx <= r.x1 + 1 and r.y0 - 1 <= cy <= r.y1 + 1


def pagina_md(pg):
    try:
        tabs = list(pg.find_tables().tables)
    except Exception:  # tabela malformada: fica só o texto
        tabs = []
    rects = [pymupdf.Rect(t.bbox) for t in tabs]
    itens = [(r.y0, tabela_md(t)) for r, t in zip(rects, tabs)]
    for b in pg.get_text("blocks", sort=True):
        if b[6] != 0 or any(dentro(b, r) for r in rects):
            continue
        # escapa <, > e &: tags XML dos manuais (<infNFe>) somem ao renderizar, e "-->" fecharia o comentário
        txt = html.escape(re.sub(r"[ \t]*\n[ \t]*", " ", b[4]), quote=False).strip()
        if txt:
            itens.append((b[1], txt))
    itens.sort(key=lambda x: x[0])
    return "\n\n".join(t for _, t in itens if t)


def converter(pdf):
    md = pdf[:-4] + ".md"
    if os.path.exists(md) and os.path.getmtime(md) >= os.path.getmtime(pdf):
        return "pulado"
    if os.path.exists(md) and "Conversão automática do PDF" not in open(md, encoding="utf-8", errors="replace").read(2000):
        return "pulado: já existe um .md que não foi gerado por este script"
    with pymupdf.open(pdf) as doc:
        partes = [f"# {os.path.basename(pdf)[:-4]}\n", AVISO.format(nome=os.path.basename(pdf))]
        for i, pg in enumerate(doc, 1):
            partes.append(f"\n<!-- página {i} -->\n\n{pagina_md(pg)}\n")
    texto = "\n".join(partes)
    with open(md, "w", encoding="utf-8") as f:
        f.write(texto)
    return "sem texto (PDF escaneado?)" if len(texto) < 300 + 40 * len(partes) else "ok"


def main():
    pastas = sys.argv[1:] or [PADRAO]
    for pasta in pastas:
        for dirpath, _, arqs in os.walk(pasta):
            for a in sorted(arqs):
                if a.lower().endswith(".pdf"):
                    p = os.path.join(dirpath, a)
                    try:
                        st = converter(p)
                    except Exception as e:
                        st = f"ERRO {e}"
                    print(f"{st}\t{os.path.relpath(p, pasta)}", flush=True)


if __name__ == "__main__":
    main()
