#!/usr/bin/env python3
"""Baixa a documentação técnica oficial dos documentos fiscais eletrônicos.

Fontes:
  - Portal Nacional da NF-e (nfe.fazenda.gov.br): Manuais, Esquemas XML,
    Notas Técnicas, Informes Técnicos e Diversos (só a parte "vigentes").
  - Portal DF-e SVRS: CT-e e MDF-e (Manuais, Schemas e Notas Técnicas).
  - Portal da NFS-e (gov.br/nfse): documentação técnica RTC.

Os arquivos vão para
  Vade Mecum da Reforma Tributaria/05_DOCUMENTOS_FISCAIS_ELETRONICOS/04_PORTAIS_OFICIAIS/<DF-e>/<seção>/
e cada download é registrado em manifesto.tsv na mesma pasta raiz.

Usa só a biblioteca padrão do Python e o curl do sistema.
Uso:  python3 scripts/baixar_documentacao_dfe.py
"""
import hashlib
import html
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.parse

RAIZ_REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DESTINO = os.path.join(
    RAIZ_REPO,
    "Vade Mecum da Reforma Tributaria",
    "05_DOCUMENTOS_FISCAIS_ELETRONICOS",
    "04_PORTAIS_OFICIAIS",
)
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
COOKIES = tempfile.NamedTemporaryFile(prefix="dfe-cookies", delete=False).name

NFE_BASE = "https://www.nfe.fazenda.gov.br/portal/"
NFE_SECOES = [
    ("Manuais", "ndIjl+iEFdE="),
    ("Esquemas_XML", "BMPFMBoln3w="),
    ("Notas_Tecnicas", "04BIflQt1aY="),
    ("Informes_Tecnicos", "hXzemuyNHW4="),
    ("Diversos", "/NJarYc9nus="),
]
SVRS = "https://dfe-portal.svrs.rs.gov.br"
SVRS_TIPOS = {"1": "Manuais", "2": "Schemas", "3": "Notas_Tecnicas"}
NFSE_PAGINAS = [
    "https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/rtc",
]


def curl(url, saida=None, cabecalhos=None):
    cmd = ["curl", "-sSL", "--fail", "--retry", "4", "--retry-delay", "3",
           "--max-time", "600", "-A", UA, "-b", COOKIES, "-c", COOKIES]
    if cabecalhos:
        cmd += ["-D", cabecalhos]
    cmd += ["-o", saida if saida else "-", url]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"curl {r.returncode}: {r.stderr.decode(errors='replace').strip()}")
    return r.stdout


def pagina(url):
    b = curl(url)
    for enc in ("utf-8", "latin-1"):
        try:
            return b.decode(enc)
        except UnicodeDecodeError:
            pass
    return b.decode("utf-8", errors="replace")


def slug(txt, maxlen=110):
    txt = unicodedata.normalize("NFKD", txt).encode("ascii", "ignore").decode()
    txt = re.sub(r"[^A-Za-z0-9._-]+", "-", txt).strip("-.")
    return txt[:maxlen].rstrip("-.") or "arquivo"


def nome_do_cabecalho(arq_cab):
    try:
        bruto = open(arq_cab, "rb").read().decode("latin-1")
    except OSError:
        return None, None
    nome, tipo = None, None
    for linha in bruto.splitlines():
        l = linha.lower()
        if l.startswith("content-disposition"):
            m = re.search(r"filename\*=(?:utf-8'')?([^;]+)", linha, re.I)
            if m:
                nome = urllib.parse.unquote(m.group(1).strip().strip('"'))
            else:
                m = re.search(r'filename="?([^";]+)"?', linha, re.I)
                if m:
                    nome = m.group(1).strip()
                    try:
                        nome = nome.encode("latin-1").decode("utf-8")
                    except (UnicodeEncodeError, UnicodeDecodeError):
                        pass
        elif l.startswith("content-type"):
            tipo = l.split(":", 1)[1].strip()
    return nome, tipo


EXT_POR_TIPO = {
    "application/pdf": ".pdf", "application/zip": ".zip",
    "application/x-zip-compressed": ".zip",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": ".xlsx",
    "application/vnd.ms-excel": ".xls",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": ".docx",
    "application/msword": ".doc", "text/plain": ".txt", "text/csv": ".csv",
}


def sniff_ext(caminho):
    cab = open(caminho, "rb").read(8)
    if cab.startswith(b"%PDF"):
        return ".pdf"
    if cab.startswith(b"PK"):
        return ".zip"
    if cab.startswith(b"\xd0\xcf\x11\xe0"):
        return ".xls"
    return ""


def baixar(portal, secao, titulo, url, manifesto, ja_baixados):
    if url in ja_baixados:
        return
    pasta = os.path.join(DESTINO, portal, secao)
    os.makedirs(pasta, exist_ok=True)
    tmp = os.path.join(pasta, ".download.tmp")
    cab = tmp + ".hdr"
    try:
        curl(url, saida=tmp, cabecalhos=cab)
    except RuntimeError as e:
        print(f"  ERRO {titulo[:70]}: {e}", file=sys.stderr)
        manifesto.write("\t".join([portal, secao, titulo, url, "ERRO", "0", str(e)]) + "\n")
        return
    nome, tipo = nome_do_cabecalho(cab)
    os.remove(cab)
    if nome:
        base, ext = os.path.splitext(os.path.basename(nome))
    else:
        base, ext = slug(titulo), ""
    if not ext:
        ext = EXT_POR_TIPO.get((tipo or "").split(";")[0], "") or sniff_ext(tmp) or ".bin"
    if (tipo or "").startswith("text/html") and sniff_ext(tmp) == "":
        print(f"  AVISO {titulo[:70]}: servidor devolveu HTML", file=sys.stderr)
    nome_final = slug(base) + ext.lower()
    destino = os.path.join(pasta, nome_final)
    n = 2
    while os.path.exists(destino):
        destino = os.path.join(pasta, f"{slug(base)}-{n}{ext.lower()}")
        n += 1
    os.rename(tmp, destino)
    dados = open(destino, "rb").read()
    sha = hashlib.sha256(dados).hexdigest()
    rel = os.path.relpath(destino, DESTINO)
    manifesto.write("\t".join([portal, secao, titulo, url, rel, str(len(dados)), sha]) + "\n")
    manifesto.flush()
    print(f"  ok {rel} ({len(dados)//1024} KB)")
    time.sleep(0.4)


def links_nfe(secao, codigo):
    url = NFE_BASE + "listaConteudo.aspx?tipoConteudo=" + urllib.parse.quote(codigo, safe="")
    h = pagina(url)
    if "exibirArquivo" not in h:  # primeira visita pode só gravar o cookie
        h = pagina(url)
    ini = max(h.find('id="conteudoDinamico"'), 0)
    m = re.search(r"n(ã|&atilde;)o vigentes|VERS(Õ|&Otilde;)ES ANTERIORES", h[ini:], re.I)
    seg = h[ini: ini + m.start()] if m else h[ini:]
    out = []
    for cod, rotulo in re.findall(r'href="exibirArquivo\.aspx\?conteudo=([^"]+)"[^>]*>(.*?)</a>', seg, re.S):
        titulo = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", rotulo))).strip()
        titulo = titulo.lstrip("-> ").strip()
        if not titulo or re.search(r"hist[óo]rico", titulo, re.I):
            continue
        cod = html.unescape(cod).replace(" ", "+")
        out.append((titulo, NFE_BASE + "exibirArquivo.aspx?conteudo=" + urllib.parse.quote(cod, safe="")))
    return out


def links_svrs(sistema_pagina):
    h = pagina(f"{SVRS}/{sistema_pagina}/Documentos")
    out = []
    for sist, tipo, nome in re.findall(r"download_arquivo_estatico\('(\w+)',\s*(\d+),\s*'([^']+)'\)", h):
        nome = html.unescape(nome)
        url = (f"{SVRS}/{sist}/DownloadArquivoEstatico/?sistema={sist}&tipoArquivo={tipo}"
               f"&nomeArquivo={urllib.parse.quote(nome)}")
        out.append((SVRS_TIPOS.get(tipo, "Outros"), nome, url))
    return out


def links_nfse(url_pagina):
    h = pagina(url_pagina)
    out = []
    for href, rotulo in re.findall(r'<a[^>]+href="([^"]+@@(?:display-file|download)/file)"[^>]*>(.*?)</a>', h, re.S):
        titulo = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", rotulo))).strip()
        out.append((titulo or href.split("/")[-3], html.unescape(href)))
    return out


def main():
    os.makedirs(DESTINO, exist_ok=True)
    arq_manifesto = os.path.join(DESTINO, "manifesto.tsv")
    ja = set()
    if os.path.exists(arq_manifesto):
        for linha in open(arq_manifesto, encoding="utf-8"):
            p = linha.rstrip("\n").split("\t")
            if len(p) > 4 and p[4] != "ERRO":
                ja.add(p[3])
    novo = not os.path.exists(arq_manifesto)
    with open(arq_manifesto, "a", encoding="utf-8") as man:
        if novo:
            man.write("portal\tsecao\ttitulo\turl\tarquivo\tbytes\tsha256\n")
        for secao, codigo in NFE_SECOES:
            itens = links_nfe(secao, codigo)
            print(f"NF-e / {secao}: {len(itens)} documentos")
            for titulo, url in itens:
                baixar("NF-e", secao, titulo, url, man, ja)
        for pag, portal in (("Cte", "CT-e"), ("Mdfe", "MDF-e")):
            itens = links_svrs(pag)
            print(f"{portal}: {len(itens)} documentos")
            for secao, titulo, url in itens:
                baixar(portal, secao, titulo, url, man, ja)
        for pag in NFSE_PAGINAS:
            itens = links_nfse(pag)
            print(f"NFS-e: {len(itens)} documentos")
            for titulo, url in itens:
                baixar("NFS-e", "RTC", titulo, url, man, ja)
    os.remove(COOKIES)
    print("Concluído. Manifesto em", arq_manifesto)


if __name__ == "__main__":
    main()
