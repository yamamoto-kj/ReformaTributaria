#!/usr/bin/env python3
"""Baixa a documentação técnica oficial dos documentos fiscais eletrônicos.

Fontes:
  - Portal Nacional da NF-e (nfe.fazenda.gov.br), menu Documentos: Manuais
    (com o histórico de versões), Esquemas XML, Notas Técnicas, Informes
    Técnicos e Diversos, vigentes e não vigentes, na mesma organização do portal.
  - Portal DF-e SVRS: CT-e e MDF-e (Manuais, Schemas e Notas Técnicas).
  - Portal da NFS-e (gov.br/nfse): documentação técnica RTC, de produção e de produção
    restrita.

Os arquivos vão para
  Acervo/05_DOCUMENTOS_FISCAIS_ELETRONICOS/04_PORTAIS_OFICIAIS/<DF-e>/<seção>/
e cada download é registrado em manifesto.tsv na mesma pasta raiz.

Usa só a biblioteca padrão do Python e o curl do sistema.
Uso:  python3 claude/scripts/baixar_documentacao_dfe.py
"""
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.parse

RAIZ_REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # claude/scripts/ -> raiz
DESTINO = os.path.join(
    RAIZ_REPO,
    "Acervo",
    "05_DOCUMENTOS_FISCAIS_ELETRONICOS",
    "04_PORTAIS_OFICIAIS",
)
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
COOKIES = tempfile.NamedTemporaryFile(prefix="dfe-cookies", delete=False).name

NFE_BASE = "https://www.nfe.fazenda.gov.br/portal/"
# Mesma organização do menu Documentos do portal da NF-e.
NFE_SECOES = [
    ("Documentos/Manuais", "ndIjl+iEFdE="),
    ("Documentos/Esquemas XML", "BMPFMBoln3w="),
    ("Documentos/Notas Tecnicas", "04BIflQt1aY="),
    ("Documentos/Informes Tecnicos", "hXzemuyNHW4="),
    ("Documentos/Diversos", "/NJarYc9nus="),
]
SVRS = "https://dfe-portal.svrs.rs.gov.br"
SVRS_TIPOS = {"1": "Documentos/Manuais", "2": "Documentos/Schemas", "3": "Documentos/Notas Tecnicas",
              "12": "Documentos/Tabelas", "16": "Documentos/Informes Tecnicos"}
NFSE_PAGINAS = [
    ("https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/rtc", "Documentacao Tecnica/RTC"),
    ("https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/documentacao-atual", "Documentacao Tecnica/Producao"),
    ("https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/producao-restrita", "Documentacao Tecnica/Producao Restrita"),
]


def curl(url, saida=None, cabecalhos=None, corpo_post=None):
    cmd = ["curl", "-sSL", "--fail", "--retry", "4", "--retry-delay", "3",
           "--max-time", "600", "-A", UA, "-b", COOKIES, "-c", COOKIES]
    if cabecalhos:
        cmd += ["-D", cabecalhos]
    if corpo_post is not None:
        arq_corpo = COOKIES + ".post"
        with open(arq_corpo, "w", encoding="utf-8") as f:
            f.write(corpo_post)
        cmd += ["-H", "Content-Type: application/x-www-form-urlencoded",
                "--data-binary", "@" + arq_corpo]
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


HASHES = {}
ERROS = set()  # endereços com o erro já no manifesto: não repetir a linha a cada execução


def baixar(portal, secao, titulo, url, manifesto, ja_baixados, corpo_post=None):
    chave = url + ("#" + titulo if corpo_post is not None else "")
    if chave in ja_baixados:
        return
    pasta = os.path.join(DESTINO, portal, secao)
    os.makedirs(pasta, exist_ok=True)
    tmp = os.path.join(pasta, ".download.tmp")
    cab = tmp + ".hdr"
    try:
        curl(url, saida=tmp, cabecalhos=cab, corpo_post=corpo_post)
        if os.path.getsize(tmp) == 0:
            os.remove(tmp)
            raise RuntimeError("servidor devolve arquivo vazio (0 bytes)")
    except RuntimeError as e:
        if os.path.exists(cab):
            os.remove(cab)
        print(f"  ERRO {titulo[:70]}: {e}", file=sys.stderr)
        if chave not in ERROS:
            manifesto.write("\t".join([portal, secao, titulo, chave, "ERRO", "0", str(e)]) + "\n")
        return
    sha_tmp = hashlib.sha256(open(tmp, "rb").read()).hexdigest()
    if sha_tmp in HASHES:  # mesmo arquivo já baixado (ex.: histórico repete o vigente)
        os.remove(tmp)
        if os.path.exists(cab):
            os.remove(cab)
        manifesto.write("\t".join([portal, secao, titulo, chave, "DUPLICADO:" + HASHES[sha_tmp], "0", sha_tmp]) + "\n")
        print(f"  dup {titulo[:70]} = {HASHES[sha_tmp]}")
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
    HASHES[sha] = rel
    manifesto.write("\t".join([portal, secao, titulo, chave, rel, str(len(dados)), sha]) + "\n")
    manifesto.flush()
    print(f"  ok {rel} ({len(dados)//1024} KB)")
    time.sleep(0.4)


def _rotulo(txt):
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", txt))).strip()
    return t.lstrip("-> ").strip()


def links_nfe(secao, codigo):
    """Devolve (subpasta, titulo, url, corpo_post) de tudo o que a seção lista:
    documentos vigentes, não vigentes e, nos Manuais, o histórico de versões."""
    url = NFE_BASE + "listaConteudo.aspx?tipoConteudo=" + urllib.parse.quote(codigo, safe="")
    h = pagina(url)
    if "exibirArquivo" not in h:  # primeira visita pode só gravar o cookie
        h = pagina(url)
    ini = max(h.find('id="conteudoDinamico"'), 0)
    corpo = h[ini:]
    m = re.search(r"n(ã|&atilde;)o vigentes|VERS(Õ|&Otilde;)ES ANTERIORES", corpo, re.I)
    corte = m.start() if m else len(corpo)
    out = []
    for mm in re.finditer(r'href="exibirArquivo\.aspx\?conteudo=([^"]+)"[^>]*>(.*?)</a>', corpo, re.S):
        titulo = _rotulo(mm.group(2))
        if not titulo:
            continue
        cod = html.unescape(mm.group(1)).replace(" ", "+")
        sub = secao + ("/Vigentes" if mm.start() < corte else "/Nao vigentes")
        out.append((sub, titulo, NFE_BASE + "exibirArquivo.aspx?conteudo=" + urllib.parse.quote(cod, safe=""), None))
    # Histórico de versões (só existe nos Manuais): links por postback ASP.NET
    vistos = set()
    for cod_hist in re.findall(r'href="listaHistorico\.aspx\?tipoConteudo=([^"]+)"', corpo):
        cod_hist = html.unescape(cod_hist).replace(" ", "+")
        if cod_hist in vistos:
            continue
        vistos.add(cod_hist)
        url_h = NFE_BASE + "listaHistorico.aspx?tipoConteudo=" + urllib.parse.quote(cod_hist, safe="")
        hh = pagina(url_h)
        ocultos = dict((html.unescape(n), html.unescape(v)) for n, v in re.findall(
            r'<input type="hidden" name="([^"]+)" id="[^"]*" value="([^"]*)"', hh))
        for alvo, rot in re.findall(r"__doPostBack\(&#39;(ctl00\$ContentPlaceHolder1\$gdvHistorico\$ctl\d+\$lbtConteudo)&#39;,&#39;&#39;\)\">(.*?)</a>", hh, re.S):
            campos = dict(ocultos)
            campos["__EVENTTARGET"] = alvo
            campos["__EVENTARGUMENT"] = ""
            out.append((secao + "/Historico de versoes", _rotulo(rot), url_h, urllib.parse.urlencode(campos)))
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
    """Os arquivos da pasta, pela API do portal: a página nem sempre traz os links no HTML."""
    api = url_pagina.replace("gov.br/nfse/pt-br/", "gov.br/nfse/++api++/pt-br/")
    out = []
    # b_size: sem ele a API devolve só a primeira página de itens
    for item in json.loads(pagina(api + "?b_size=500")).get("items", []):
        url = item.get("@id", "")
        # só arquivo da própria pasta: o endereço vem da resposta do portal
        if item.get("@type") == "File" and url.startswith(url_pagina + "/"):
            titulo = re.sub(r"\s+", " ", item.get("title") or url.split("/")[-1]).strip()
            out.append((titulo, url + "/@@download/file"))
    if not out:
        print(f"  ERRO {url_pagina}: nenhum documento; a página ou a API do portal mudou", file=sys.stderr)
    return out


def main():
    os.makedirs(DESTINO, exist_ok=True)
    arq_manifesto = os.path.join(DESTINO, "manifesto.tsv")
    ja = set()
    if os.path.exists(arq_manifesto):
        for linha in open(arq_manifesto, encoding="utf-8"):
            p = linha.rstrip("\n").split("\t")
            if len(p) > 4 and p[4] == "ERRO":
                ERROS.add(p[3])
            elif len(p) > 4:
                ja.add(p[3])
                if p[4].startswith("DUPLICADO") is False and len(p) > 6:
                    HASHES[p[6]] = p[4]
    novo = not os.path.exists(arq_manifesto)
    with open(arq_manifesto, "a", encoding="utf-8") as man:
        if novo:
            man.write("portal\tsecao\ttitulo\turl\tarquivo\tbytes\tsha256\n")
        for secao, codigo in NFE_SECOES:
            itens = links_nfe(secao, codigo)
            print(f"NF-e / {secao}: {len(itens)} documentos")
            for sub, titulo, url, post in itens:
                baixar("NF-e", sub, titulo, url, man, ja, corpo_post=post)
        for pag, portal in (("Cte", "CT-e"), ("Mdfe", "MDF-e"), ("DFe", "DF-e (SVRS)")):
            itens = links_svrs(pag)
            print(f"{portal}: {len(itens)} documentos")
            for secao, titulo, url in itens:
                baixar(portal, secao, titulo, url, man, ja)
        for pag, secao in NFSE_PAGINAS:
            itens = links_nfse(pag)
            print(f"NFS-e / {secao}: {len(itens)} documentos")
            for titulo, url in itens:
                baixar("NFS-e", secao, titulo, url, man, ja)
    for f in (COOKIES, COOKIES + ".post"):
        if os.path.exists(f):
            os.remove(f)
    print("Concluído. Manifesto em", arq_manifesto)


if __name__ == "__main__":
    main()
