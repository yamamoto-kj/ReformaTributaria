#!/usr/bin/env python3
"""Baixa leis e regulamentos estaduais de base para Acervo/11_ESTADOS_E_MUNICIPIOS.

Uso: python3 claude/scripts/baixar_legislacao_estadual.py lista.json

lista.json: lista de atos. Campos: uf, data (AAAA-MM-DD), slug, titulo, ementa, orgao,
fonte (URL oficial), palavras_chave (lista); opcional versao_texto (senão é lido do texto), min_texto (padrão 2000 caracteres)
e pasta (padrão 01_LEGISLACAO_ESTADUAL_DE_BASE; use 02_NORMAS_ESTADUAIS_DA_REFORMA para atos da reforma). Ato em várias partes (RICMS com anexos):
em vez de fonte, "partes": [{"nome": ..., "url": ...}], e o ato vira a pasta <slug>
com 00_INDICE.md e arquivos NNN-.
O acervo guarda só o .md: o original (.html ou .pdf) é baixado numa pasta temporária, convertido e descartado;
a URL e o sha256 do original ficam em Acervo/_ORIGINAIS.csv (coluna original vazia).
"""
import csv, hashlib, json, os, re, subprocess, sys, tempfile, datetime
from bs4 import BeautifulSoup

RAIZ_REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ACERVO = os.path.join(RAIZ_REPO, "Acervo")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
PADROES_VERSAO = [
    r"(atualizad[oa]s?\s+at[ée][^\n]{3,140})", r"(alterad[oa]s?\s+at[ée][^\n]{3,140})",
    r"(consolidad[oa]s?\s+at[ée][^\n]{3,140})", r"(última atualiza[çc][ãa]o[^\n]{3,80})",
]


def baixar(url, destino_sem_ext):
    tmp = destino_sem_ext + ".tmp"
    r = subprocess.run(["curl", "-sSL", "--max-time", "180", "-A", UA, "-o", tmp, "-w", "%{http_code} %{content_type}", url],
                       capture_output=True, text=True)
    codigo, _, ctype = r.stdout.partition(" ")
    if r.returncode or codigo != "200":
        raise RuntimeError(f"http {codigo}, curl {r.returncode}: {r.stderr.strip()[:120]}")
    with open(tmp, "rb") as f:
        inicio = f.read(5)
    ext = ".pdf" if inicio.startswith(b"%PDF") or "pdf" in ctype else ".html"
    os.replace(tmp, destino_sem_ext + ext)
    return destino_sem_ext + ext


def decodificar(dados):
    m = re.search(rb'charset=["\']?([\w-]+)', dados[:3000])
    for enc in ([m.group(1).decode()] if m else []) + ["utf-8", "cp1252"]:
        try:
            return dados.decode(enc)
        except (UnicodeDecodeError, LookupError):
            pass
    return dados.decode("utf-8", "replace")


def texto_de(arquivo):
    if arquivo.endswith(".pdf"):
        return subprocess.run(["pdftotext", "-enc", "UTF-8", arquivo, "-"], capture_output=True, text=True).stdout
    soup = BeautifulSoup(decodificar(open(arquivo, "rb").read()), "html.parser")
    for t in soup(["script", "style", "noscript", "head", "nav", "header", "footer"]):
        t.decompose()
    # menus do portal (ex.: Fazenda MG) vêm em divs/uls com id ou classe de navegação
    for t in soup.find_all(lambda e: e.name in ("div", "ul") and re.search(
            r"menu|navbar|nav-|breadcrumb|rodape|footer|header|topo", " ".join(e.get("class", [])) + " " + (e.get("id") or ""), re.I)):
        t.decompose()
    linhas = [re.sub(r"\s+", " ", l).strip() for l in soup.get_text("\n").splitlines()]
    texto = "\n\n".join(l for l in linhas if l)
    m = re.search(r"^(PROJETO DE LEI|LEI|DECRETO|LEI COMPLEMENTAR|RESOLU[ÇC][ÃA]O|PORTARIA|EMENDA CONSTITUCIONAL)( N|,| ESTADUAL| COMPLEMENTAR)", texto[:6000], re.M)
    return texto[m.start():] if m else texto


MESES = {m: i for i, m in enumerate("janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split(), 1)}
ATO_DATADO = re.compile(r"((?:Lei Complementar|Lei|Decreto)\s*(?:n[º°o.]*\s*)?[\d.]+(?:-[A-Z])?\s*,?\s*de\s*"
                        r"(\d{1,2})(?:º)?\s*(?:[/.]\s*(\d{1,2})\s*[/.]|de\s+([a-zç]+)\s+de)\s*(\d{2,4}))", re.I)


ATO_ANO = re.compile(r"((?:Lei Complementar|Lei|Decreto|Dec\.|LC)\s*(?:n[º°o.]*\s*)?([\d.]+)(?:-[A-Z])?\s*/\s*(\d{2,4}))\b", re.I)


def ano4(a):
    a = int(a)
    return a + (1900 if 30 < a < 100 else 2000 if a < 100 else 0)


def ato_mais_recente(texto):
    """Ato alterador mais recente citado (com data completa ou na forma Lei 19.172/25); chave = (data, número)."""
    melhor = None
    for m in ATO_ANO.finditer(texto):
        ano = ano4(m.group(3))
        if ano <= datetime.date.today().year:
            chave = (datetime.date(ano, 1, 1), int(m.group(2).replace(".", "") or 0))
            if not melhor or chave > melhor[0]:
                melhor = (chave, re.sub(r"\s+", " ", m.group(1)))
    for m in ATO_DATADO.finditer(texto):
        mes = int(m.group(3)) if m.group(3) else MESES.get((m.group(4) or "").lower())
        try:
            d = datetime.date(ano4(m.group(5)), mes, int(m.group(2)))
        except (TypeError, ValueError):
            continue
        num = int(re.search(r"\d[\d.]*", m.group(1)).group(0).replace(".", ""))
        if d <= datetime.date.today() and (not melhor or (d.replace(month=1, day=1), num) > melhor[0]):
            melhor = ((d.replace(month=1, day=1), num), re.sub(r"\s+", " ", m.group(1)))
    return melhor


def versao(texto):
    for p in PADROES_VERSAO:
        m = re.search(p, texto[:20000], re.I)
        if m:
            return "texto consolidado da fonte oficial até " + m.group(1).strip().rstrip(".;,")
    rec = ato_mais_recente(texto)
    if rec:
        return f"fonte não informa data; ato mais recente citado no texto: {rec[1]}"
    return "texto consolidado da fonte oficial até fonte não informa data"


def yaml(campos):
    out = ["---"]
    for k, v in campos.items():
        if isinstance(v, list):
            out.append(f"{k}:")
            out += [f"  - {x}" for x in v]
        elif isinstance(v, bool):
            out.append(f"{k}: {'true' if v else 'false'}")
        else:
            out.append(f'{k}: "{str(v).replace(chr(34), chr(39))}"')
    return "\n".join(out + ["---", ""])


def cabecalho(ato, uf, titulo, fonte, texto):
    reforma = ato.get("pasta") == PASTA_REFORMA
    return yaml({
        "titulo": titulo, "norma": titulo,
        "area": f"Reforma Tributária do Consumo (IBS, CBS e IS): Estado {uf}" if reforma else f"Legislação tributária estadual: Estado {uf}",
        "aplicacao_pratica": "Advocacia tributária (contencioso e consultivo), contabilidade e departamento fiscal, planejamento tributário, fisco, procuradoria e julgadores administrativos",
        "otimizado_para_ia": True, "ementa": ato["ementa"], "orgao": ato["orgao"], "ente": f"Estado {uf}",
        "fonte": fonte, "versao_texto": ato.get("versao_texto") or versao(texto), "situacao": ato.get("situacao", "vigente"),
        "data_coleta": datetime.date.today().isoformat(), "palavras_chave": ato["palavras_chave"],
    })


def gravar_md(caminho_original, md, ato, uf, titulo, fonte):
    texto = texto_de(caminho_original)
    if len(texto.strip()) < ato.get("min_texto", 2000):  # ato curto de verdade: informar min_texto na lista
        raise RuntimeError(f"texto curto demais ({len(texto.strip())} caracteres): provável página-ponte ou bloqueio")
    with open(md, "w", encoding="utf-8") as f:
        f.write(cabecalho(ato, uf, titulo, fonte, texto) + f"\n# {titulo}\n\n" + texto.strip() + "\n")
    return md


def linha_csv(md, fonte, original):
    dados = open(original, "rb").read()
    return [os.path.relpath(md, ACERVO), fonte, "", "ok (original não guardado)", len(dados), hashlib.sha256(dados).hexdigest(), fonte, ""]


def converter(url, md, ato, uf, titulo):
    with tempfile.TemporaryDirectory() as tmp:
        orig = baixar(url, os.path.join(tmp, "original"))
        gravar_md(orig, md, ato, uf, titulo, url)
        return linha_csv(md, url, orig)


PASTA_BASE, PASTA_REFORMA = "01_LEGISLACAO_ESTADUAL_DE_BASE", "02_NORMAS_ESTADUAIS_DA_REFORMA"


def processar(ato):
    uf = ato["uf"]
    base = os.path.join(ACERVO, "11_ESTADOS_E_MUNICIPIOS", uf, ato.get("pasta", PASTA_BASE))
    os.makedirs(base, exist_ok=True)
    linhas = []
    if "partes" not in ato:
        return [converter(ato["fonte"], os.path.join(base, f"{ato['data']}_{ato['slug']}.md"), ato, uf, ato["titulo"])]
    pasta = os.path.join(base, ato["slug"])
    os.makedirs(pasta, exist_ok=True)
    itens = []
    for i, parte in enumerate(ato["partes"], 1):
        nome = re.sub(r"[^a-z0-9]+", "-", parte["nome"].lower()).strip("-")[:60]
        titulo = f"{ato['titulo']}, parte {i}: {parte['nome']}"
        md = os.path.join(pasta, f"{i:03d}-{nome}.md")
        linhas.append(converter(parte["url"], md, ato, uf, titulo))
        itens.append(f"{i}. `{os.path.basename(md)}`: {titulo}")
    with open(os.path.join(pasta, "00_INDICE.md"), "w", encoding="utf-8") as f:
        f.write(yaml({"titulo": f"Índice: {ato['titulo']}", "natureza": "índice gerado pelo produto (não é norma)",
                      "ente": f"Estado {uf}", "regulamento": ato["titulo"], "ementa": ato["ementa"],
                      "fonte": ato["partes"][0]["url"], "arquivos": len(itens)}))
        f.write(f"\n# Índice: {ato['titulo']}\n\nEstado {uf}. {len(itens)} arquivos, na ordem do regulamento "
                "(o número no início do nome do arquivo é a ordem). Cada arquivo traz no cabeçalho a fonte oficial e a data da coleta.\n\n"
                + "\n".join(itens) + "\n")
    return linhas


def main():
    atos = json.load(open(sys.argv[1], encoding="utf-8"))
    csv_path = os.path.join(ACERVO, "_ORIGINAIS.csv")
    falhas = []
    with open(csv_path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for ato in atos:
            try:
                for l in processar(ato):
                    w.writerow(l)
                print("ok   ", ato["uf"], ato["slug"])
            except Exception as e:
                falhas.append((ato["uf"], ato["slug"], str(e)))
                print("FALHA", ato["uf"], ato["slug"], e)
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
