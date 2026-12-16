---
titulo: "INDEX_AI: roteador do acervo de jurisprudência tributária administrativa"
produto: "Jurisprudência Tributária Administrativa (CARF e Receita Federal)"
versao: "2026.2.0"
gerado_em: "2026-11-28"
---

# INDEX_AI: roteador do acervo

Leia este arquivo antes de responder. Ele diz onde está cada coisa e como citar.

## O que há aqui

| Pasta | Conteúdo | Quantidade |
| --- | --- | ---: |
| `01_SUMULAS_CARF/` | Súmulas do CARF: `sumulas-carf-consolidadas.md` (todas, em ordem numérica) e `01_SUMULAS_INDIVIDUAIS/sumula-carf-NNN.md` | 254 súmulas (6 revogadas: 39, 47, 98, 119, 125, 147) |
| `02_EMENTAS_CARF_CONSOLIDADAS/<ano>/` | Ementas e decisões do CARF de 2012 a 2026 (até a sessão de 11/11/2026) em coleções por ano, seção e tributo (até 2 MB cada) | 279.676 acórdãos em 419 arquivos |
| `03_CSRF_ATOMIZADA/<ano>/<turma>/` | Acórdãos da Câmara Superior de Recursos Fiscais (CSRF), um arquivo por acórdão | 31.725 acórdãos |
| `04_ATOMIZADO_COMPLETO_PARA_RAG/ementas-carf-atomizadas-2012-2026.zip` | Todas as fichas do CARF, um arquivo por acórdão, dentro de um zip (para montar RAG) | 279.676 fichas (506 MB) |
| `05_SOLUCOES_DE_CONSULTA_RFB/02_POR_ORGAO/<órgão>/[<região>/]<ano>/` | Soluções de consulta, de divergência e de consulta interna da Receita Federal, um arquivo por ato | 7.458 atos |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/<assunto>/` | As mesmas soluções em coleções por assunto e ano (até 2 MB cada) | 272 arquivos |
| `LICENCA_E_ATRIBUICAO.md` | Fonte, licença e atribuição (CARF: CC BY-ND 4.0) | |

## Regras de citação (obrigatórias)

1. **Cite só o que está no arquivo.** Número do acórdão, data, colegiado, resultado, ementa, súmula e solução de consulta vêm do arquivo aberto, nunca da memória. Se o arquivo não traz a resposta, diga que não encontrou.
2. **Ementa não é o acórdão.** A ementa e a decisão são as da fonte oficial do CARF (CSV dos dados abertos ou, em 2026, a Pesquisa de Acórdãos do CARF). O voto, os fundamentos e as ressalvas estão só no inteiro teor. Antes de levar um acórdão à peça, confira no PDF oficial pelo link do bloco ou do cabeçalho (`PDF oficial` / `pdf_oficial`).
3. **Súmula revogada não se cita como vigente.** As revogadas (39, 47, 98, 119, 125, 147) estão marcadas em destaque no consolidado e no cabeçalho do arquivo individual (`situacao: revogada`).
4. **Súmula vinculante:** obriga a administração tributária federal conforme a nota oficial do arquivo (campo `efeito_vinculante` e seção "Notas oficiais"). Diga qual é a nota (portaria e data) ao afirmar o efeito vinculante. Súmula com `efeito vinculante REVOGADO` não tem mais esse efeito, mesmo que siga vigente.
5. **Solução de consulta:** cite órgão, número e data como estão no título (ex.: o padrão "Solução de Consulta Cosit nº N, de DD de mês de AAAA") e confira a situação no cabeçalho. Quando a situação for "não informada" (cópia só do DOU), confira a vigência no sistema de normas da Receita Federal antes de citar.
6. **Diga a data.** Para o CARF, a data da sessão; para a solução de consulta, a data do ato e a publicação.
7. **Atribuição do CARF:** ao reproduzir ementa ou súmula, mantenha a fonte (CARF, dados abertos, CC BY-ND 4.0).

## Lacunas conhecidas

- **Até onde vai:** a última sessão no acervo é de 11/11/2026. Acórdãos posteriores não estão aqui.
- **2025 e 2026: de onde vêm.** Em 2025 (16.633 acórdãos), a base é o CSV oficial dos dados abertos, somado aos acórdãos que só a Pesquisa de Acórdãos do CARF (acordaos.economia.gov.br) traz. Em 2026 (17.803 acórdãos), tudo vem da Pesquisa de Acórdãos, porque os dados abertos ainda não publicaram o arquivo do ano. Entraram só acórdãos com ementa; as resoluções (conversão em diligência e similares) ficaram de fora.
- **Campos que a Pesquisa de Acórdãos não traz:** nos acórdãos que vêm dela, tributo, resultado e votação aparecem como "não informado na fonte". O resultado está no texto da decisão; o relator vem na linha de metadados. Nessas fichas, a pasta de tributo da coleção vem do "Assunto" da ementa (ex.: `irpj`, `cofins`); assuntos como processo administrativo fiscal, normas gerais e obrigações acessórias ficam em `normas-gerais-e-processo`, e os aduaneiros em `aduaneiro`.
- **Inteiro teor:** ainda não incluído. Só ementa e decisão; o PDF do inteiro teor está no link de cada acórdão.
- **Linhas sem ementa:** julgados sem texto de ementa não entraram (42.041 nas planilhas de 2012 a 2024; em 2025 e 2026, os acórdãos sem ementa e todas as resoluções).
- **Antes de 2012:** fora deste acervo.
- **Receita Federal:** só soluções de consulta, de divergência e de consulta interna (não há pareceres normativos, atos declaratórios ou instruções normativas aqui). A cobertura segue o que a Legis guarda do sistema de normas da Receita; 416 atos vieram só da cópia do DOU, dos quais 404 sem situação registrada (marcados no cabeçalho). Ficaram fora 4 atos que a fonte não dá como vigentes.

## CARF: como achar o acórdão

- **Pelo ano e pela seção:** `02_EMENTAS_CARF_CONSOLIDADAS/<ano>/carf-<ano>-<secao>[-<tributo>][-parte-NN].md`. Seções: `1a-secao`, `2a-secao`, `3a-secao` e `csrf`.
- **Pelo tributo:** quando a seção do ano passa de 2 MB, ela é dividida por tributo (grupo do campo `tributo` do CSV ou, sem ele, do "Assunto" da ementa, ex.: `irpj`, `pis-pasep`, `contribuicoes-previdenciarias`); tributos com poucos acórdãos ficam em `demais-tributos`; grupo grande segue em partes por data.
- **Pelo número do acórdão:** os quatro primeiros dígitos indicam o colegiado (neste acervo, 9101, 9202 e 9303 são a 1ª, a 2ª e a 3ª Turma da CSRF, e 9900 é o Pleno). Procure o número no ano da sessão; na CSRF, abra direto `03_CSRF_ATOMIZADA/<ano>/<turma>/`.
- **Formato do bloco:** título (`### Acórdão CARF nº ...`), linha de metadados (processo, sessão, colegiado, tributo, resultado, votação, PDF oficial), **Ementa** e **Decisão**.

### Acórdãos por ano

| Ano | Acórdãos | CSRF 1ª Turma | CSRF 2ª Turma | CSRF 3ª Turma | CSRF Pleno |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2012 | 18.755 | 271 | 534 | 376 | 510 |
| 2013 | 16.391 | 309 | 530 | 568 | 15 |
| 2014 | 18.623 | 221 | 520 | 482 | 109 |
| 2015 | 5.554 | 84 | 156 | 139 | 0 |
| 2016 | 9.471 | 359 | 1.391 | 1.193 | 37 |
| 2017 | 14.095 | 774 | 1.107 | 1.633 | 19 |
| 2018 | 21.398 | 651 | 1.052 | 1.607 | 8 |
| 2019 | 25.541 | 648 | 952 | 2.042 | 2 |
| 2020 | 35.483 | 661 | 737 | 1.141 | 0 |
| 2021 | 29.441 | 647 | 913 | 1.629 | 2 |
| 2022 | 10.541 | 482 | 259 | 905 | 0 |
| 2023 | 18.089 | 350 | 378 | 732 | 0 |
| 2024 | 21.858 | 446 | 465 | 1.770 | 0 |
| 2025 | 16.633 | 245 | 235 | 647 | 0 |
| 2026 | 17.803 | 164 | 186 | 432 | 0 |
| **Total** | **279.676** | **6.312** | **9.415** | **15.296** | **702** |

### Coleções de ementas (419 arquivos)

| Arquivo | Seção | Tributo | Acórdãos | Sessões |
| --- | --- | --- | ---: | --- |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 1.258 | 2012-01-16 a 2012-09-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 443 | 2012-09-11 a 2012-12-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-1a-secao-tributo-nao-informado.md` | 1ª Seção | Tributo não informado na fonte | 960 | 2012-01-16 a 2012-12-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-1a-secao-simples.md` | 1ª Seção | Simples | 466 | 2012-01-16 a 2012-12-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-1a-secao-csll.md` | 1ª Seção | CSLL | 358 | 2012-01-16 a 2012-12-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, IOF, IPI, IRPF, IRRF, Outros tributos e contribuições, PIS/Pasep) | 184 | 2012-01-16 a 2012-12-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-2a-secao-tributo-nao-informado-parte-01.md` | 2ª Seção | Tributo não informado na fonte | 1.070 | 2012-01-17 a 2012-03-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-2a-secao-tributo-nao-informado-parte-02.md` | 2ª Seção | Tributo não informado na fonte | 1.063 | 2012-03-13 a 2012-06-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-2a-secao-tributo-nao-informado-parte-03.md` | 2ª Seção | Tributo não informado na fonte | 1.112 | 2012-06-19 a 2012-08-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-2a-secao-tributo-nao-informado-parte-04.md` | 2ª Seção | Tributo não informado na fonte | 1.081 | 2012-08-16 a 2012-11-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.451 | 2012-01-18 a 2012-06-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 1.178 | 2012-06-20 a 2012-11-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-2a-secao-itr.md` | 2ª Seção | ITR | 495 | 2012-01-18 a 2012-11-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-2a-secao-irrf.md` | 2ª Seção | IRRF | 191 | 2012-01-18 a 2012-11-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (CSLL, IRPJ, Outros tributos e contribuições, Simples) | 35 | 2012-01-19 a 2012-11-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-3a-secao-tributo-nao-informado-parte-01.md` | 3ª Seção | Tributo não informado na fonte | 1.340 | 2012-01-24 a 2012-09-24 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-3a-secao-tributo-nao-informado-parte-02.md` | 3ª Seção | Tributo não informado na fonte | 832 | 2012-09-24 a 2012-11-29 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-3a-secao-cofins.md` | 3ª Seção | Cofins | 1.371 | 2012-01-24 a 2012-11-29 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-3a-secao-pis-pasep.md` | 3ª Seção | PIS/Pasep | 1.211 | 2012-01-24 a 2012-11-29 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-3a-secao-ipi.md` | 3ª Seção | IPI | 660 | 2012-01-24 a 2012-11-29 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, CSLL, Finsocial, IOF, IRPF, IRPJ, IRRF, Outros tributos e contribuições) | 305 | 2012-01-24 a 2012-11-29 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-csrf-tributo-nao-informado-parte-01.md` | Câmara Superior de Recursos Fiscais (CSRF) | Tributo não informado na fonte | 1.310 | 2012-01-24 a 2012-10-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-csrf-tributo-nao-informado-parte-02.md` | Câmara Superior de Recursos Fiscais (CSRF) | Tributo não informado na fonte | 130 | 2012-10-18 a 2012-11-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2012/carf-2012-csrf-demais-tributos.md` | Câmara Superior de Recursos Fiscais (CSRF) | demais tributos (CSLL, Cofins, IPI, IRPF, IRPJ, IRRF, ITR, Outros tributos e contribuições, PIS/Pasep, Simples) | 251 | 2012-01-24 a 2012-11-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-1a-secao-tributo-nao-informado-parte-01.md` | 1ª Seção | Tributo não informado na fonte | 1.315 | 2013-02-05 a 2013-12-03 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-1a-secao-tributo-nao-informado-parte-02.md` | 1ª Seção | Tributo não informado na fonte | 205 | 2013-12-03 a 2013-12-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-1a-secao-irpj.md` | 1ª Seção | IRPJ | 1.040 | 2013-02-05 a 2013-12-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-1a-secao-csll.md` | 1ª Seção | CSLL | 255 | 2013-02-05 a 2013-12-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, IPI, IRPF, IRRF, Outros tributos e contribuições, PIS/Pasep, Simples) | 267 | 2013-02-06 a 2013-12-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-2a-secao-tributo-nao-informado-parte-01.md` | 2ª Seção | Tributo não informado na fonte | 1.099 | 2013-01-22 a 2013-04-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-2a-secao-tributo-nao-informado-parte-02.md` | 2ª Seção | Tributo não informado na fonte | 1.073 | 2013-04-16 a 2013-07-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-2a-secao-tributo-nao-informado-parte-03.md` | 2ª Seção | Tributo não informado na fonte | 1.077 | 2013-07-17 a 2013-11-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-2a-secao-tributo-nao-informado-parte-04.md` | 2ª Seção | Tributo não informado na fonte | 275 | 2013-11-19 a 2013-11-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-2a-secao-irpf.md` | 2ª Seção | IRPF | 1.404 | 2013-01-22 a 2013-11-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-2a-secao-itr.md` | 2ª Seção | ITR | 318 | 2013-01-22 a 2013-11-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (CIDE, CSLL, Cofins, IRPJ, IRRF, Outros tributos e contribuições, Simples) | 146 | 2013-01-22 a 2013-11-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-3a-secao-tributo-nao-informado-parte-01.md` | 3ª Seção | Tributo não informado na fonte | 1.470 | 2013-01-29 a 2013-06-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-3a-secao-tributo-nao-informado-parte-02.md` | 3ª Seção | Tributo não informado na fonte | 1.575 | 2013-06-26 a 2013-10-23 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-3a-secao-tributo-nao-informado-parte-03.md` | 3ª Seção | Tributo não informado na fonte | 1.197 | 2013-10-23 a 2013-11-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-3a-secao-cofins.md` | 3ª Seção | Cofins | 914 | 2013-01-29 a 2013-11-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-3a-secao-pis-pasep.md` | 3ª Seção | PIS/Pasep | 731 | 2013-01-29 a 2013-11-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-3a-secao-ipi.md` | 3ª Seção | IPI | 387 | 2013-01-29 a 2013-11-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, CSLL, Finsocial, IOF, IRPF, IRPJ, IRRF, Outros tributos e contribuições) | 221 | 2013-01-29 a 2013-11-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2013/carf-2013-csrf.md` | Câmara Superior de Recursos Fiscais (CSRF) | todos | 1.422 | 2013-01-22 a 2013-12-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-1a-secao-tributo-nao-informado-parte-01.md` | 1ª Seção | Tributo não informado na fonte | 1.132 | 2014-02-11 a 2014-07-30 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-1a-secao-tributo-nao-informado-parte-02.md` | 1ª Seção | Tributo não informado na fonte | 865 | 2014-07-30 a 2014-12-03 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-1a-secao-irpj.md` | 1ª Seção | IRPJ | 999 | 2014-02-11 a 2014-12-04 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-1a-secao-csll.md` | 1ª Seção | CSLL | 203 | 2014-02-11 a 2014-11-27 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-1a-secao-simples.md` | 1ª Seção | Simples | 165 | 2014-02-11 a 2014-12-03 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, IOF, IPI, IRPF, IRRF, Outros tributos e contribuições, PIS/Pasep) | 115 | 2014-02-11 a 2014-11-27 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-2a-secao-tributo-nao-informado-parte-01.md` | 2ª Seção | Tributo não informado na fonte | 1.062 | 2014-01-21 a 2014-04-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-2a-secao-tributo-nao-informado-parte-02.md` | 2ª Seção | Tributo não informado na fonte | 968 | 2014-04-14 a 2014-08-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-2a-secao-tributo-nao-informado-parte-03.md` | 2ª Seção | Tributo não informado na fonte | 1.102 | 2014-08-12 a 2014-11-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-2a-secao-tributo-nao-informado-parte-04.md` | 2ª Seção | Tributo não informado na fonte | 645 | 2014-11-05 a 2014-12-04 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.020 | 2014-01-21 a 2014-09-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 318 | 2014-09-10 a 2014-12-04 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (IRPJ, IRRF, ITR, Outros tributos e contribuições, Simples) | 221 | 2014-01-21 a 2014-12-04 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-3a-secao-tributo-nao-informado-parte-01.md` | 3ª Seção | Tributo não informado na fonte | 1.496 | 2014-01-28 a 2014-03-25 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-3a-secao-tributo-nao-informado-parte-02.md` | 3ª Seção | Tributo não informado na fonte | 1.608 | 2014-03-25 a 2014-05-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-3a-secao-tributo-nao-informado-parte-03.md` | 3ª Seção | Tributo não informado na fonte | 1.549 | 2014-05-28 a 2014-08-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-3a-secao-tributo-nao-informado-parte-04.md` | 3ª Seção | Tributo não informado na fonte | 1.409 | 2014-08-21 a 2014-11-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-3a-secao-tributo-nao-informado-parte-05.md` | 3ª Seção | Tributo não informado na fonte | 439 | 2014-11-12 a 2014-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-3a-secao-cofins.md` | 3ª Seção | Cofins | 745 | 2014-01-28 a 2014-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-3a-secao-pis-pasep.md` | 3ª Seção | PIS/Pasep | 655 | 2014-01-28 a 2014-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-3a-secao-ipi.md` | 3ª Seção | IPI | 387 | 2014-01-28 a 2014-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, Finsocial, IOF, IRPF, IRPJ, IRRF, Outros tributos e contribuições, Simples) | 188 | 2014-01-28 a 2014-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2014/carf-2014-csrf.md` | Câmara Superior de Recursos Fiscais (CSRF) | todos | 1.332 | 2014-01-21 a 2014-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-1a-secao.md` | 1ª Seção | todos | 1.169 | 2015-02-03 a 2015-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-2a-secao-tributo-nao-informado.md` | 2ª Seção | Tributo não informado na fonte | 1.031 | 2015-01-20 a 2015-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-2a-secao-irpf.md` | 2ª Seção | IRPF | 348 | 2015-01-20 a 2015-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-2a-secao-contribuicoes-previdenciarias.md` | 2ª Seção | Contribuições previdenciárias | 158 | 2015-03-10 a 2015-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (IRPJ, IRRF, ITR, Outros tributos e contribuições) | 88 | 2015-01-20 a 2015-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-3a-secao-tributo-nao-informado.md` | 3ª Seção | Tributo não informado na fonte | 976 | 2015-01-27 a 2015-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-3a-secao-cofins.md` | 3ª Seção | Cofins | 488 | 2015-01-27 a 2015-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-3a-secao-pis-pasep.md` | 3ª Seção | PIS/Pasep | 418 | 2015-01-27 a 2015-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-3a-secao-ipi.md` | 3ª Seção | IPI | 250 | 2015-01-27 a 2015-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, Comércio exterior (outros tributos vinculados), Finsocial, IOF, IRPJ, IRRF, Imposto de Importação, Outros tributos e contribuições, Simples) | 249 | 2015-01-27 a 2015-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2015/carf-2015-csrf.md` | Câmara Superior de Recursos Fiscais (CSRF) | todos | 379 | 2015-01-20 a 2015-12-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 998 | 2016-01-18 a 2016-10-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 28 | 2016-10-05 a 2016-10-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (CSLL, Cofins, Comércio exterior (outros tributos vinculados), IPI, IRPF, IRRF, Outros tributos e contribuições, PIS/Pasep, Simples, Tributo não informado na fonte) | 336 | 2016-01-18 a 2016-10-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.424 | 2016-01-25 a 2016-08-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 206 | 2016-08-18 a 2016-09-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-2a-secao-contribuicoes-previdenciarias.md` | 2ª Seção | Contribuições previdenciárias | 452 | 2016-01-25 a 2016-10-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-2a-secao-tributo-nao-informado.md` | 2ª Seção | Tributo não informado na fonte | 345 | 2016-01-25 a 2016-09-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (IRPJ, IRRF, ITR, Outros tributos e contribuições) | 232 | 2016-01-25 a 2016-09-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-3a-secao-cofins.md` | 3ª Seção | Cofins | 794 | 2016-01-25 a 2016-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-3a-secao-pis-pasep.md` | 3ª Seção | PIS/Pasep | 517 | 2016-01-25 a 2016-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-3a-secao-ipi.md` | 3ª Seção | IPI | 424 | 2016-01-25 a 2016-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-3a-secao-comercio-exterior-outros.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 315 | 2016-01-26 a 2016-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-3a-secao-tributo-nao-informado.md` | 3ª Seção | Tributo não informado na fonte | 213 | 2016-01-25 a 2016-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, Finsocial, IOF, IRPJ, IRRF, Imposto de Importação, Outros tributos e contribuições) | 207 | 2016-01-25 a 2016-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-csrf-tributo-nao-informado.md` | Câmara Superior de Recursos Fiscais (CSRF) | Tributo não informado na fonte | 1.066 | 2016-01-18 a 2016-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-csrf-irpf.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPF | 406 | 2016-01-27 a 2016-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-csrf-cofins.md` | Câmara Superior de Recursos Fiscais (CSRF) | Cofins | 342 | 2016-01-18 a 2016-12-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-csrf-contribuicoes-previdenciarias.md` | Câmara Superior de Recursos Fiscais (CSRF) | Contribuições previdenciárias | 296 | 2016-01-27 a 2016-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-csrf-comercio-exterior-outros.md` | Câmara Superior de Recursos Fiscais (CSRF) | Comércio exterior (outros tributos vinculados) | 235 | 2016-03-16 a 2016-11-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-csrf-irpj.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPJ | 205 | 2016-01-18 a 2016-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2016/carf-2016-csrf-demais-tributos.md` | Câmara Superior de Recursos Fiscais (CSRF) | demais tributos (CIDE, CPMF/IPMF, CSLL, Finsocial, IOF, IPI, IRRF, ITR, Imposto de Importação, Outros tributos e contribuições, PIS/Pasep, Simples) | 430 | 2016-01-20 a 2016-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 1.000 | 2017-01-24 a 2017-07-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 575 | 2017-07-26 a 2017-10-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-1a-secao-csll.md` | 1ª Seção | CSLL | 451 | 2017-01-24 a 2017-10-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, IPI, IRRF, Outros tributos e contribuições, PIS/Pasep, Simples, Tributo não informado na fonte) | 406 | 2017-01-24 a 2017-12-07 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.307 | 2017-01-18 a 2017-10-27 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 211 | 2017-10-27 a 2017-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-2a-secao-contribuicoes-previdenciarias.md` | 2ª Seção | Contribuições previdenciárias | 812 | 2017-01-18 a 2017-12-07 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-2a-secao-tributo-nao-informado.md` | 2ª Seção | Tributo não informado na fonte | 313 | 2017-01-18 a 2017-12-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (IRPJ, IRRF, ITR, Outros tributos e contribuições) | 211 | 2017-01-18 a 2017-12-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-3a-secao-cofins-parte-01.md` | 3ª Seção | Cofins | 1.330 | 2017-01-24 a 2017-07-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-3a-secao-cofins-parte-02.md` | 3ª Seção | Cofins | 543 | 2017-07-26 a 2017-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-3a-secao-pis-pasep-parte-01.md` | 3ª Seção | PIS/Pasep | 1.486 | 2017-01-24 a 2017-10-31 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-3a-secao-pis-pasep-parte-02.md` | 3ª Seção | PIS/Pasep | 28 | 2017-10-31 a 2017-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-3a-secao-ipi.md` | 3ª Seção | IPI | 692 | 2017-01-24 a 2017-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-3a-secao-comercio-exterior-outros.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 522 | 2017-01-24 a 2017-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-3a-secao-tributo-nao-informado.md` | 3ª Seção | Tributo não informado na fonte | 210 | 2017-01-24 a 2017-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-3a-secao-ii-importacao.md` | 3ª Seção | Imposto de Importação | 191 | 2017-01-24 a 2017-10-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, Finsocial, IOF, IRPJ, Outros tributos e contribuições) | 274 | 2017-01-24 a 2017-10-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-csrf-tributo-nao-informado.md` | Câmara Superior de Recursos Fiscais (CSRF) | Tributo não informado na fonte | 1.167 | 2017-01-18 a 2017-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-csrf-pis-pasep.md` | Câmara Superior de Recursos Fiscais (CSRF) | PIS/Pasep | 484 | 2017-01-25 a 2017-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-csrf-cofins.md` | Câmara Superior de Recursos Fiscais (CSRF) | Cofins | 482 | 2017-01-24 a 2017-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-csrf-irpj.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPJ | 460 | 2017-01-18 a 2017-12-07 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-csrf-ipi.md` | Câmara Superior de Recursos Fiscais (CSRF) | IPI | 180 | 2017-01-24 a 2017-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-csrf-contribuicoes-previdenciarias.md` | Câmara Superior de Recursos Fiscais (CSRF) | Contribuições previdenciárias | 158 | 2017-01-24 a 2017-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2017/carf-2017-csrf-demais-tributos.md` | Câmara Superior de Recursos Fiscais (CSRF) | demais tributos (CIDE, CSLL, Comércio exterior (outros tributos vinculados), Finsocial, IOF, IRPF, IRRF, ITR, Imposto de Importação, Outros tributos e contribuições, Simples) | 602 | 2017-01-18 a 2017-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 1.096 | 2018-01-24 a 2018-05-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 1.170 | 2018-05-17 a 2018-10-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-1a-secao-irpj-parte-03.md` | 1ª Seção | IRPJ | 714 | 2018-10-16 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-1a-secao-simples.md` | 1ª Seção | Simples | 1.178 | 2018-01-17 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-1a-secao-csll.md` | 1ª Seção | CSLL | 823 | 2018-01-25 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-1a-secao-outros-tributos.md` | 1ª Seção | Outros tributos e contribuições | 409 | 2018-02-05 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, Contribuições previdenciárias, IPI, IRPF, IRRF, PIS/Pasep, Tributo não informado na fonte) | 227 | 2018-01-25 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.456 | 2018-01-17 a 2018-09-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 1.004 | 2018-09-12 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-2a-secao-contribuicoes-previdenciarias-parte-01.md` | 2ª Seção | Contribuições previdenciárias | 1.023 | 2018-01-17 a 2018-08-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-2a-secao-contribuicoes-previdenciarias-parte-02.md` | 2ª Seção | Contribuições previdenciárias | 391 | 2018-09-11 a 2018-12-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-2a-secao-tributo-nao-informado.md` | 2ª Seção | Tributo não informado na fonte | 257 | 2018-02-05 a 2018-12-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-2a-secao-irrf.md` | 2ª Seção | IRRF | 247 | 2018-02-07 a 2018-12-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-2a-secao-itr.md` | 2ª Seção | ITR | 148 | 2018-03-06 a 2018-12-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (IRPJ, Outros tributos e contribuições) | 4 | 2018-05-09 a 2018-09-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-3a-secao-cofins-parte-01.md` | 3ª Seção | Cofins | 1.179 | 2018-01-24 a 2018-05-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-3a-secao-cofins-parte-02.md` | 3ª Seção | Cofins | 1.136 | 2018-05-21 a 2018-10-24 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-3a-secao-cofins-parte-03.md` | 3ª Seção | Cofins | 767 | 2018-10-24 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-3a-secao-pis-pasep-parte-01.md` | 3ª Seção | PIS/Pasep | 1.269 | 2018-01-24 a 2018-08-27 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-3a-secao-pis-pasep-parte-02.md` | 3ª Seção | PIS/Pasep | 923 | 2018-08-27 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-3a-secao-ipi.md` | 3ª Seção | IPI | 1.110 | 2018-01-25 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-3a-secao-comercio-exterior-outros.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 621 | 2018-01-29 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-3a-secao-ii-importacao.md` | 3ª Seção | Imposto de Importação | 281 | 2018-01-29 a 2018-12-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-3a-secao-tributo-nao-informado.md` | 3ª Seção | Tributo não informado na fonte | 216 | 2018-01-29 a 2018-12-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, Finsocial, IOF, IRPJ, IRRF, Outros tributos e contribuições) | 431 | 2018-01-29 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-csrf-tributo-nao-informado.md` | Câmara Superior de Recursos Fiscais (CSRF) | Tributo não informado na fonte | 653 | 2018-01-17 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-csrf-cofins.md` | Câmara Superior de Recursos Fiscais (CSRF) | Cofins | 522 | 2018-01-24 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-csrf-pis-pasep.md` | Câmara Superior de Recursos Fiscais (CSRF) | PIS/Pasep | 468 | 2018-01-24 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-csrf-irpf.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPF | 413 | 2018-01-29 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-csrf-irpj.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPJ | 404 | 2018-01-17 a 2018-12-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-csrf-contribuicoes-previdenciarias.md` | Câmara Superior de Recursos Fiscais (CSRF) | Contribuições previdenciárias | 253 | 2018-01-30 a 2018-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-csrf-ipi.md` | Câmara Superior de Recursos Fiscais (CSRF) | IPI | 226 | 2018-01-24 a 2018-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2018/carf-2018-csrf-demais-tributos.md` | Câmara Superior de Recursos Fiscais (CSRF) | demais tributos (CIDE, CPMF/IPMF, CSLL, Comércio exterior (outros tributos vinculados), Finsocial, IRRF, ITR, Imposto de Importação, Outros tributos e contribuições, Simples) | 379 | 2018-01-17 a 2018-12-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 1.182 | 2019-01-16 a 2019-06-04 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 1.184 | 2019-06-04 a 2019-11-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-1a-secao-irpj-parte-03.md` | 1ª Seção | IRPJ | 528 | 2019-11-11 a 2019-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-1a-secao-csll.md` | 1ª Seção | CSLL | 1.212 | 2019-01-16 a 2019-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-1a-secao-irrf.md` | 1ª Seção | IRRF | 787 | 2019-01-22 a 2019-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-1a-secao-simples.md` | 1ª Seção | Simples | 276 | 2019-01-16 a 2019-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-1a-secao-outros-tributos.md` | 1ª Seção | Outros tributos e contribuições | 231 | 2019-01-16 a 2019-12-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, Finsocial, IPI, IRPF, PIS/Pasep, Tributo não informado na fonte) | 122 | 2019-01-16 a 2019-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.354 | 2019-01-16 a 2019-05-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 1.348 | 2019-05-08 a 2019-08-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-2a-secao-irpf-parte-03.md` | 2ª Seção | IRPF | 1.363 | 2019-08-22 a 2019-11-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-2a-secao-irpf-parte-04.md` | 2ª Seção | IRPF | 629 | 2019-11-21 a 2019-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-2a-secao-contribuicoes-previdenciarias-parte-01.md` | 2ª Seção | Contribuições previdenciárias | 1.021 | 2019-01-15 a 2019-11-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-2a-secao-contribuicoes-previdenciarias-parte-02.md` | 2ª Seção | Contribuições previdenciárias | 300 | 2019-11-05 a 2019-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-2a-secao-irrf.md` | 2ª Seção | IRRF | 679 | 2019-01-16 a 2019-12-04 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-2a-secao-itr.md` | 2ª Seção | ITR | 679 | 2019-01-18 a 2019-12-04 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (CSLL, Cofins, Finsocial, IRPJ, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 112 | 2019-01-15 a 2019-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-cofins-parte-01.md` | 3ª Seção | Cofins | 1.117 | 2019-01-22 a 2019-04-23 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-cofins-parte-02.md` | 3ª Seção | Cofins | 988 | 2019-04-23 a 2019-06-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-cofins-parte-03.md` | 3ª Seção | Cofins | 1.030 | 2019-06-18 a 2019-10-23 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-cofins-parte-04.md` | 3ª Seção | Cofins | 750 | 2019-10-23 a 2019-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-pis-pasep-parte-01.md` | 3ª Seção | PIS/Pasep | 1.101 | 2019-01-22 a 2019-05-23 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-pis-pasep-parte-02.md` | 3ª Seção | PIS/Pasep | 1.081 | 2019-05-23 a 2019-10-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-pis-pasep-parte-03.md` | 3ª Seção | PIS/Pasep | 594 | 2019-10-22 a 2019-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-ipi.md` | 3ª Seção | IPI | 1.103 | 2019-01-22 a 2019-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-comercio-exterior-outros.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 371 | 2019-01-14 a 2019-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-ii-importacao.md` | 3ª Seção | Imposto de Importação | 268 | 2019-01-22 a 2019-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-outros-tributos.md` | 3ª Seção | Outros tributos e contribuições | 229 | 2019-01-28 a 2019-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, Finsocial, IOF, IRPJ, IRRF, Simples, Tributo não informado na fonte) | 258 | 2019-01-29 a 2019-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-csrf-cofins.md` | Câmara Superior de Recursos Fiscais (CSRF) | Cofins | 763 | 2019-01-22 a 2019-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-csrf-pis-pasep.md` | Câmara Superior de Recursos Fiscais (CSRF) | PIS/Pasep | 736 | 2019-01-22 a 2019-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-csrf-contribuicoes-previdenciarias.md` | Câmara Superior de Recursos Fiscais (CSRF) | Contribuições previdenciárias | 587 | 2019-01-29 a 2019-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-csrf-irpj.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPJ | 438 | 2019-01-16 a 2019-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-csrf-ipi.md` | Câmara Superior de Recursos Fiscais (CSRF) | IPI | 300 | 2019-01-23 a 2019-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-csrf-irpf.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPF | 289 | 2019-01-30 a 2019-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2019/carf-2019-csrf-demais-tributos.md` | Câmara Superior de Recursos Fiscais (CSRF) | demais tributos (CIDE, CPMF/IPMF, CSLL, Comércio exterior (outros tributos vinculados), Finsocial, IOF, IRRF, ITR, Imposto de Importação, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 531 | 2019-01-16 a 2019-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 1.241 | 2020-01-15 a 2020-07-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 1.042 | 2020-07-15 a 2020-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-1a-secao-simples-parte-01.md` | 1ª Seção | Simples | 1.720 | 2020-01-21 a 2020-11-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-1a-secao-simples-parte-02.md` | 1ª Seção | Simples | 236 | 2020-11-12 a 2020-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-1a-secao-csll.md` | 1ª Seção | CSLL | 1.133 | 2020-01-15 a 2020-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-1a-secao-irrf.md` | 1ª Seção | IRRF | 753 | 2020-01-15 a 2020-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-1a-secao-outros-tributos.md` | 1ª Seção | Outros tributos e contribuições | 341 | 2020-01-16 a 2020-12-09 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, Comércio exterior (outros tributos vinculados), Contribuições previdenciárias, Finsocial, IOF, IPI, IRPF, PIS/Pasep, Tributo não informado na fonte) | 168 | 2020-01-21 a 2020-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-01.md` | 2ª Seção | Contribuições previdenciárias | 1.141 | 2020-01-14 a 2020-01-29 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-02.md` | 2ª Seção | Contribuições previdenciárias | 1.106 | 2020-01-29 a 2020-02-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-03.md` | 2ª Seção | Contribuições previdenciárias | 838 | 2020-02-18 a 2020-02-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-04.md` | 2ª Seção | Contribuições previdenciárias | 1.060 | 2020-02-19 a 2020-03-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-05.md` | 2ª Seção | Contribuições previdenciárias | 894 | 2020-03-19 a 2020-04-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-06.md` | 2ª Seção | Contribuições previdenciárias | 729 | 2020-04-14 a 2020-05-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-07.md` | 2ª Seção | Contribuições previdenciárias | 788 | 2020-05-20 a 2020-06-02 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-08.md` | 2ª Seção | Contribuições previdenciárias | 531 | 2020-06-02 a 2020-06-04 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-09.md` | 2ª Seção | Contribuições previdenciárias | 894 | 2020-06-04 a 2020-07-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-10.md` | 2ª Seção | Contribuições previdenciárias | 828 | 2020-07-08 a 2020-08-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-11.md` | 2ª Seção | Contribuições previdenciárias | 821 | 2020-08-06 a 2020-10-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-12.md` | 2ª Seção | Contribuições previdenciárias | 972 | 2020-10-06 a 2020-12-01 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-contribuicoes-previdenciarias-parte-13.md` | 2ª Seção | Contribuições previdenciárias | 231 | 2020-12-01 a 2020-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.335 | 2020-01-15 a 2020-05-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 1.450 | 2020-05-20 a 2020-09-01 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-irpf-parte-03.md` | 2ª Seção | IRPF | 1.389 | 2020-09-01 a 2020-12-02 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-irpf-parte-04.md` | 2ª Seção | IRPF | 326 | 2020-12-02 a 2020-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-itr-parte-01.md` | 2ª Seção | ITR | 1.035 | 2020-01-15 a 2020-10-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-itr-parte-02.md` | 2ª Seção | ITR | 322 | 2020-10-05 a 2020-12-03 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (CIDE, Cofins, IRPJ, IRRF, Outros tributos e contribuições, PIS/Pasep, Simples, Tributo não informado na fonte) | 98 | 2020-01-14 a 2020-12-03 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-cofins-parte-01.md` | 3ª Seção | Cofins | 1.229 | 2020-01-21 a 2020-06-25 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-cofins-parte-02.md` | 3ª Seção | Cofins | 1.138 | 2020-06-25 a 2020-09-23 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-cofins-parte-03.md` | 3ª Seção | Cofins | 1.151 | 2020-09-23 a 2020-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-cofins-parte-04.md` | 3ª Seção | Cofins | 43 | 2020-12-15 a 2020-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-pis-pasep-parte-01.md` | 3ª Seção | PIS/Pasep | 1.204 | 2020-01-21 a 2020-07-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-pis-pasep-parte-02.md` | 3ª Seção | PIS/Pasep | 1.041 | 2020-07-28 a 2020-11-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-pis-pasep-parte-03.md` | 3ª Seção | PIS/Pasep | 451 | 2020-11-11 a 2020-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-comercio-exterior-outros-parte-01.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 957 | 2020-01-23 a 2020-09-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-comercio-exterior-outros-parte-02.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 450 | 2020-09-21 a 2020-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-ipi.md` | 3ª Seção | IPI | 1.362 | 2020-01-21 a 2020-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, CSLL, Contribuições previdenciárias, Finsocial, IOF, IRPJ, IRRF, Imposto de Importação, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 496 | 2020-01-21 a 2020-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-csrf-irpj.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPJ | 486 | 2020-01-15 a 2020-12-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-csrf-cofins.md` | Câmara Superior de Recursos Fiscais (CSRF) | Cofins | 443 | 2020-01-17 a 2020-12-09 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-csrf-contribuicoes-previdenciarias.md` | Câmara Superior de Recursos Fiscais (CSRF) | Contribuições previdenciárias | 431 | 2020-01-28 a 2020-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-csrf-pis-pasep.md` | Câmara Superior de Recursos Fiscais (CSRF) | PIS/Pasep | 341 | 2020-01-21 a 2020-12-09 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2020/carf-2020-csrf-demais-tributos.md` | Câmara Superior de Recursos Fiscais (CSRF) | demais tributos (CIDE, CPMF/IPMF, CSLL, Comércio exterior (outros tributos vinculados), Finsocial, IOF, IPI, IRPF, IRRF, ITR, Imposto de Importação, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 838 | 2020-01-15 a 2020-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 1.278 | 2021-01-12 a 2021-07-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 1.167 | 2021-07-20 a 2021-11-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-1a-secao-irpj-parte-03.md` | 1ª Seção | IRPJ | 186 | 2021-11-19 a 2021-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-1a-secao-simples.md` | 1ª Seção | Simples | 1.134 | 2021-01-12 a 2021-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-1a-secao-csll.md` | 1ª Seção | CSLL | 1.017 | 2021-01-12 a 2021-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-1a-secao-irrf.md` | 1ª Seção | IRRF | 888 | 2021-01-12 a 2021-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-1a-secao-outros-tributos.md` | 1ª Seção | Outros tributos e contribuições | 233 | 2021-01-13 a 2021-12-07 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, Contribuições previdenciárias, Finsocial, IOF, IPI, IRPF, PIS/Pasep, Tributo não informado na fonte) | 101 | 2021-01-14 a 2021-12-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.311 | 2021-01-11 a 2021-04-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 1.307 | 2021-04-08 a 2021-07-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-2a-secao-irpf-parte-03.md` | 2ª Seção | IRPF | 1.238 | 2021-07-28 a 2021-11-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-2a-secao-irpf-parte-04.md` | 2ª Seção | IRPF | 716 | 2021-11-11 a 2021-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-2a-secao-contribuicoes-previdenciarias-parte-01.md` | 2ª Seção | Contribuições previdenciárias | 1.067 | 2021-01-12 a 2021-04-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-2a-secao-contribuicoes-previdenciarias-parte-02.md` | 2ª Seção | Contribuições previdenciárias | 1.084 | 2021-04-08 a 2021-08-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-2a-secao-contribuicoes-previdenciarias-parte-03.md` | 2ª Seção | Contribuições previdenciárias | 945 | 2021-08-13 a 2021-11-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-2a-secao-contribuicoes-previdenciarias-parte-04.md` | 2ª Seção | Contribuições previdenciárias | 280 | 2021-11-10 a 2021-12-03 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-2a-secao-itr.md` | 2ª Seção | ITR | 697 | 2021-01-11 a 2021-12-03 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (IRPJ, IRRF, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 201 | 2021-01-12 a 2021-12-03 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-cofins-parte-01.md` | 3ª Seção | Cofins | 984 | 2021-01-19 a 2021-04-27 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-cofins-parte-02.md` | 3ª Seção | Cofins | 939 | 2021-04-27 a 2021-07-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-cofins-parte-03.md` | 3ª Seção | Cofins | 863 | 2021-07-28 a 2021-09-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-cofins-parte-04.md` | 3ª Seção | Cofins | 867 | 2021-09-22 a 2021-11-24 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-cofins-parte-05.md` | 3ª Seção | Cofins | 457 | 2021-11-24 a 2021-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-pis-pasep-parte-01.md` | 3ª Seção | PIS/Pasep | 915 | 2021-01-19 a 2021-05-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-pis-pasep-parte-02.md` | 3ª Seção | PIS/Pasep | 897 | 2021-05-26 a 2021-08-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-pis-pasep-parte-03.md` | 3ª Seção | PIS/Pasep | 964 | 2021-08-26 a 2021-11-23 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-pis-pasep-parte-04.md` | 3ª Seção | PIS/Pasep | 396 | 2021-11-23 a 2021-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-comercio-exterior-outros-parte-01.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 983 | 2021-01-19 a 2021-06-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-comercio-exterior-outros-parte-02.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 917 | 2021-06-17 a 2021-10-25 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-comercio-exterior-outros-parte-03.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 485 | 2021-10-25 a 2021-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-ipi.md` | 3ª Seção | IPI | 1.144 | 2021-01-19 a 2021-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-ii-importacao.md` | 3ª Seção | Imposto de Importação | 277 | 2021-01-20 a 2021-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, CSLL, Finsocial, IOF, IRPJ, IRRF, Outros tributos e contribuições, Tributo não informado na fonte) | 312 | 2021-01-19 a 2021-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-csrf-cofins.md` | Câmara Superior de Recursos Fiscais (CSRF) | Cofins | 678 | 2021-01-12 a 2021-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-csrf-irpj.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPJ | 649 | 2021-01-12 a 2021-12-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-csrf-pis-pasep.md` | Câmara Superior de Recursos Fiscais (CSRF) | PIS/Pasep | 542 | 2021-01-20 a 2021-12-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-csrf-contribuicoes-previdenciarias.md` | Câmara Superior de Recursos Fiscais (CSRF) | Contribuições previdenciárias | 536 | 2021-01-26 a 2021-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2021/carf-2021-csrf-demais-tributos.md` | Câmara Superior de Recursos Fiscais (CSRF) | demais tributos (CIDE, CPMF/IPMF, CSLL, Comércio exterior (outros tributos vinculados), Finsocial, IOF, IPI, IRPF, IRRF, ITR, Imposto de Importação, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 786 | 2021-01-12 a 2021-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-1a-secao-irpj.md` | 1ª Seção | IRPJ | 1.132 | 2022-02-08 a 2022-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-1a-secao-csll.md` | 1ª Seção | CSLL | 439 | 2022-02-08 a 2022-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-1a-secao-irrf.md` | 1ª Seção | IRRF | 280 | 2022-03-10 a 2022-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-1a-secao-simples.md` | 1ª Seção | Simples | 241 | 2022-02-09 a 2022-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (CPMF/IPMF, Cofins, Contribuições previdenciárias, IPI, Outros tributos e contribuições, PIS/Pasep, Tributo não informado na fonte) | 86 | 2022-02-08 a 2022-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.244 | 2022-04-05 a 2022-11-23 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 1.050 | 2022-11-23 a 2022-12-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-2a-secao-contribuicoes-previdenciarias-parte-01.md` | 2ª Seção | Contribuições previdenciárias | 967 | 2022-04-04 a 2022-12-07 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-2a-secao-contribuicoes-previdenciarias-parte-02.md` | 2ª Seção | Contribuições previdenciárias | 52 | 2022-12-07 a 2022-12-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-2a-secao-itr.md` | 2ª Seção | ITR | 170 | 2022-07-11 a 2022-12-07 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (IRRF, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 96 | 2022-09-13 a 2022-12-07 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-3a-secao-cofins-parte-01.md` | 3ª Seção | Cofins | 744 | 2022-03-24 a 2022-11-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-3a-secao-cofins-parte-02.md` | 3ª Seção | Cofins | 321 | 2022-11-22 a 2022-12-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-3a-secao-pis-pasep-parte-01.md` | 3ª Seção | PIS/Pasep | 777 | 2022-06-13 a 2022-12-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-3a-secao-pis-pasep-parte-02.md` | 3ª Seção | PIS/Pasep | 78 | 2022-12-20 a 2022-12-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-3a-secao-comercio-exterior-outros.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 777 | 2022-06-13 a 2022-12-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-3a-secao-ipi.md` | 3ª Seção | IPI | 249 | 2022-03-22 a 2022-12-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, Finsocial, IOF, IRPJ, IRRF, Imposto de Importação, Outros tributos e contribuições, Tributo não informado na fonte) | 192 | 2022-06-13 a 2022-12-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-csrf-irpj.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPJ | 455 | 2022-02-07 a 2022-12-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-csrf-cofins.md` | Câmara Superior de Recursos Fiscais (CSRF) | Cofins | 339 | 2022-02-14 a 2022-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-csrf-pis-pasep.md` | Câmara Superior de Recursos Fiscais (CSRF) | PIS/Pasep | 276 | 2022-02-14 a 2022-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2022/carf-2022-csrf-demais-tributos.md` | Câmara Superior de Recursos Fiscais (CSRF) | demais tributos (CIDE, CPMF/IPMF, CSLL, Comércio exterior (outros tributos vinculados), Contribuições previdenciárias, Finsocial, IOF, IPI, IRPF, IRRF, ITR, Imposto de Importação, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 576 | 2022-02-07 a 2022-12-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 1.221 | 2023-02-01 a 2023-07-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 940 | 2023-07-13 a 2023-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-1a-secao-csll.md` | 1ª Seção | CSLL | 621 | 2023-02-01 a 2023-12-07 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-1a-secao-irrf.md` | 1ª Seção | IRRF | 428 | 2023-03-07 a 2023-11-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, Contribuições previdenciárias, Finsocial, IPI, IRPF, Outros tributos e contribuições, PIS/Pasep, Simples, Tributo não informado na fonte) | 355 | 2023-02-01 a 2023-12-07 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.338 | 2023-02-01 a 2023-05-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 1.361 | 2023-05-11 a 2023-07-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-2a-secao-irpf-parte-03.md` | 2ª Seção | IRPF | 1.367 | 2023-07-26 a 2023-09-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-2a-secao-irpf-parte-04.md` | 2ª Seção | IRPF | 1.332 | 2023-09-26 a 2023-12-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-2a-secao-contribuicoes-previdenciarias-parte-01.md` | 2ª Seção | Contribuições previdenciárias | 1.032 | 2023-01-03 a 2023-06-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-2a-secao-contribuicoes-previdenciarias-parte-02.md` | 2ª Seção | Contribuições previdenciárias | 1.104 | 2023-06-13 a 2023-10-23 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-2a-secao-contribuicoes-previdenciarias-parte-03.md` | 2ª Seção | Contribuições previdenciárias | 189 | 2023-10-30 a 2023-12-07 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-2a-secao-itr.md` | 2ª Seção | ITR | 331 | 2023-02-01 a 2023-11-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (Cofins, IRPJ, IRRF, Outros tributos e contribuições, Tributo não informado na fonte) | 68 | 2023-02-01 a 2023-11-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-3a-secao-cofins-parte-01.md` | 3ª Seção | Cofins | 842 | 2023-03-14 a 2023-07-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-3a-secao-cofins-parte-02.md` | 3ª Seção | Cofins | 768 | 2023-07-27 a 2023-12-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-3a-secao-pis-pasep-parte-01.md` | 3ª Seção | PIS/Pasep | 769 | 2023-03-14 a 2023-07-27 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-3a-secao-pis-pasep-parte-02.md` | 3ª Seção | PIS/Pasep | 525 | 2023-07-27 a 2023-12-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-3a-secao-comercio-exterior-outros-parte-01.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 933 | 2023-03-14 a 2023-09-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-3a-secao-comercio-exterior-outros-parte-02.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 70 | 2023-09-28 a 2023-12-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-3a-secao-ipi.md` | 3ª Seção | IPI | 651 | 2023-03-15 a 2023-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-3a-secao-ii-importacao.md` | 3ª Seção | Imposto de Importação | 224 | 2023-03-14 a 2023-12-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, CSLL, Finsocial, IOF, IRPF, IRRF, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 160 | 2023-03-14 a 2023-10-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-csrf-cofins.md` | Câmara Superior de Recursos Fiscais (CSRF) | Cofins | 324 | 2023-03-14 a 2023-10-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-csrf-irpj.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPJ | 314 | 2023-02-01 a 2023-11-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-csrf-pis-pasep.md` | Câmara Superior de Recursos Fiscais (CSRF) | PIS/Pasep | 231 | 2023-03-14 a 2023-10-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2023/carf-2023-csrf-demais-tributos.md` | Câmara Superior de Recursos Fiscais (CSRF) | demais tributos (CIDE, CPMF/IPMF, CSLL, Comércio exterior (outros tributos vinculados), Contribuições previdenciárias, Finsocial, IOF, IPI, IRPF, IRRF, ITR, Imposto de Importação, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 591 | 2023-02-02 a 2023-11-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 954 | 2024-01-16 a 2024-05-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 1.066 | 2024-05-13 a 2024-08-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-1a-secao-irpj-parte-03.md` | 1ª Seção | IRPJ | 1.004 | 2024-08-06 a 2024-11-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-1a-secao-irpj-parte-04.md` | 1ª Seção | IRPJ | 203 | 2024-11-21 a 2024-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-1a-secao-csll.md` | 1ª Seção | CSLL | 955 | 2024-01-16 a 2024-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-1a-secao-irrf.md` | 1ª Seção | IRRF | 489 | 2024-01-16 a 2024-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-1a-secao-irpf.md` | 1ª Seção | IRPF | 285 | 2024-01-16 a 2024-12-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, Contribuições previdenciárias, IOF, IPI, Outros tributos e contribuições, PIS/Pasep, Simples, Tributo não informado na fonte) | 207 | 2024-01-16 a 2024-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.362 | 2024-01-16 a 2024-04-04 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 1.281 | 2024-04-04 a 2024-08-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-2a-secao-irpf-parte-03.md` | 2ª Seção | IRPF | 855 | 2024-08-22 a 2024-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-2a-secao-contribuicoes-previdenciarias-parte-01.md` | 2ª Seção | Contribuições previdenciárias | 981 | 2024-01-16 a 2024-07-09 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-2a-secao-contribuicoes-previdenciarias-parte-02.md` | 2ª Seção | Contribuições previdenciárias | 1.041 | 2024-07-09 a 2024-12-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-2a-secao-contribuicoes-previdenciarias-parte-03.md` | 2ª Seção | Contribuições previdenciárias | 36 | 2024-12-05 a 2024-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (IRPJ, IRRF, ITR, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 140 | 2024-01-17 a 2024-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-cofins-parte-01.md` | 3ª Seção | Cofins | 777 | 2024-01-29 a 2024-04-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-cofins-parte-02.md` | 3ª Seção | Cofins | 906 | 2024-04-17 a 2024-07-23 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-cofins-parte-03.md` | 3ª Seção | Cofins | 1.031 | 2024-07-23 a 2024-09-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-cofins-parte-04.md` | 3ª Seção | Cofins | 588 | 2024-09-11 a 2024-12-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-pis-pasep-parte-01.md` | 3ª Seção | PIS/Pasep | 771 | 2024-01-29 a 2024-06-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-pis-pasep-parte-02.md` | 3ª Seção | PIS/Pasep | 875 | 2024-06-18 a 2024-09-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-pis-pasep-parte-03.md` | 3ª Seção | PIS/Pasep | 329 | 2024-09-17 a 2024-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-ipi-parte-01.md` | 3ª Seção | IPI | 1.174 | 2024-01-23 a 2024-10-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-ipi-parte-02.md` | 3ª Seção | IPI | 98 | 2024-10-17 a 2024-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-comercio-exterior-outros-parte-01.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 922 | 2024-01-23 a 2024-08-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-comercio-exterior-outros-parte-02.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 171 | 2024-08-14 a 2024-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-outros-tributos.md` | 3ª Seção | Outros tributos e contribuições | 247 | 2024-01-29 a 2024-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-ii-importacao.md` | 3ª Seção | Imposto de Importação | 229 | 2024-01-30 a 2024-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, CSLL, Contribuições previdenciárias, Finsocial, IOF, IRPJ, IRRF, Tributo não informado na fonte) | 200 | 2024-01-24 a 2024-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-csrf-cofins.md` | Câmara Superior de Recursos Fiscais (CSRF) | Cofins | 857 | 2024-01-23 a 2024-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-csrf-pis-pasep.md` | Câmara Superior de Recursos Fiscais (CSRF) | PIS/Pasep | 646 | 2024-01-16 a 2024-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-csrf-irpj.md` | Câmara Superior de Recursos Fiscais (CSRF) | IRPJ | 387 | 2024-01-17 a 2024-12-05 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-csrf-contribuicoes-previdenciarias.md` | Câmara Superior de Recursos Fiscais (CSRF) | Contribuições previdenciárias | 244 | 2024-01-29 a 2024-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2024/carf-2024-csrf-demais-tributos.md` | Câmara Superior de Recursos Fiscais (CSRF) | demais tributos (CIDE, CPMF/IPMF, CSLL, Comércio exterior (outros tributos vinculados), Finsocial, IOF, IPI, IRPF, IRRF, ITR, Imposto de Importação, Outros tributos e contribuições, Simples, Tributo não informado na fonte) | 547 | 2024-01-17 a 2024-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 992 | 2025-01-21 a 2025-07-29 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 830 | 2025-07-30 a 2025-09-24 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-1a-secao-irpj-parte-03.md` | 1ª Seção | IRPJ | 944 | 2025-09-24 a 2025-12-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-1a-secao-irpj-parte-04.md` | 1ª Seção | IRPJ | 184 | 2025-12-12 a 2025-12-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-1a-secao-csll.md` | 1ª Seção | CSLL | 631 | 2025-01-21 a 2025-12-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-1a-secao-irrf.md` | 1ª Seção | IRRF | 371 | 2025-01-21 a 2025-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, Contribuições previdenciárias, IPI, IRPF, Normas gerais, processo administrativo e obrigações acessórias, Outros tributos e contribuições, PIS/Pasep, Simples) | 329 | 2025-01-21 a 2025-12-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 1.073 | 2025-01-21 a 2025-07-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 1.109 | 2025-07-28 a 2025-10-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-2a-secao-irpf-parte-03.md` | 2ª Seção | IRPF | 511 | 2025-10-22 a 2025-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-2a-secao-contribuicoes-previdenciarias-parte-01.md` | 2ª Seção | Contribuições previdenciárias | 952 | 2025-01-21 a 2025-08-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-2a-secao-contribuicoes-previdenciarias-parte-02.md` | 2ª Seção | Contribuições previdenciárias | 861 | 2025-08-11 a 2025-10-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-2a-secao-contribuicoes-previdenciarias-parte-03.md` | 2ª Seção | Contribuições previdenciárias | 605 | 2025-10-08 a 2025-12-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (Cofins, IRRF, ITR, Normas gerais, processo administrativo e obrigações acessórias, Outros tributos e contribuições, Simples) | 201 | 2025-01-21 a 2025-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-3a-secao-cofins-parte-01.md` | 3ª Seção | Cofins | 906 | 2025-01-21 a 2025-07-28 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-3a-secao-cofins-parte-02.md` | 3ª Seção | Cofins | 893 | 2025-07-28 a 2025-11-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-3a-secao-cofins-parte-03.md` | 3ª Seção | Cofins | 664 | 2025-11-11 a 2025-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-3a-secao-pis-pasep-parte-01.md` | 3ª Seção | PIS/Pasep | 912 | 2025-01-21 a 2025-09-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-3a-secao-pis-pasep-parte-02.md` | 3ª Seção | PIS/Pasep | 819 | 2025-09-15 a 2025-12-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-3a-secao-ipi.md` | 3ª Seção | IPI | 804 | 2025-01-21 a 2025-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-3a-secao-comercio-exterior-outros.md` | 3ª Seção | Comércio exterior (outros tributos vinculados) | 300 | 2025-01-21 a 2025-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-3a-secao-ii-importacao.md` | 3ª Seção | Imposto de Importação | 218 | 2025-01-21 a 2025-12-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, CSLL, Finsocial, IOF, IRPF, IRPJ, IRRF, Normas gerais, processo administrativo e obrigações acessórias, Outros tributos e contribuições, Regimes aduaneiros, classificação de mercadorias e defesa comercial) | 397 | 2025-01-21 a 2025-12-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2025/carf-2025-csrf.md` | Câmara Superior de Recursos Fiscais (CSRF) | todos | 1.127 | 2025-01-21 a 2025-12-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-1a-secao-irpj-parte-01.md` | 1ª Seção | IRPJ | 820 | 2026-01-21 a 2026-04-13 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-1a-secao-irpj-parte-02.md` | 1ª Seção | IRPJ | 764 | 2026-04-14 a 2026-07-29 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-1a-secao-irpj-parte-03.md` | 1ª Seção | IRPJ | 498 | 2026-07-29 a 2026-10-30 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-1a-secao-normas-gerais-e-processo-parte-01.md` | 1ª Seção | Normas gerais, processo administrativo e obrigações acessórias | 728 | 2026-01-21 a 2026-07-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-1a-secao-normas-gerais-e-processo-parte-02.md` | 1ª Seção | Normas gerais, processo administrativo e obrigações acessórias | 314 | 2026-07-14 a 2026-10-29 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-1a-secao-csll.md` | 1ª Seção | CSLL | 337 | 2026-01-21 a 2026-10-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-1a-secao-irrf.md` | 1ª Seção | IRRF | 228 | 2026-01-21 a 2026-10-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-1a-secao-simples.md` | 1ª Seção | Simples | 140 | 2026-01-21 a 2026-10-27 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-1a-secao-demais-tributos.md` | 1ª Seção | demais tributos (Cofins, Contribuições previdenciárias, IPI, IRPF, Outros tributos e contribuições, PIS/Pasep) | 90 | 2026-01-22 a 2026-10-27 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-irpf-parte-01.md` | 2ª Seção | IRPF | 799 | 2026-01-21 a 2026-04-15 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-irpf-parte-02.md` | 2ª Seção | IRPF | 816 | 2026-04-15 a 2026-07-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-irpf-parte-03.md` | 2ª Seção | IRPF | 782 | 2026-07-08 a 2026-10-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-irpf-parte-04.md` | 2ª Seção | IRPF | 58 | 2026-10-14 a 2026-11-11 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-contribuicoes-previdenciarias-parte-01.md` | 2ª Seção | Contribuições previdenciárias | 669 | 2026-01-21 a 2026-03-02 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-contribuicoes-previdenciarias-parte-02.md` | 2ª Seção | Contribuições previdenciárias | 708 | 2026-03-02 a 2026-06-08 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-contribuicoes-previdenciarias-parte-03.md` | 2ª Seção | Contribuições previdenciárias | 674 | 2026-06-09 a 2026-10-16 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-contribuicoes-previdenciarias-parte-04.md` | 2ª Seção | Contribuições previdenciárias | 6 | 2026-10-16 a 2026-11-10 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-normas-gerais-e-processo.md` | 2ª Seção | Normas gerais, processo administrativo e obrigações acessórias | 279 | 2026-01-21 a 2026-10-09 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-itr.md` | 2ª Seção | ITR | 165 | 2026-01-21 a 2026-10-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-2a-secao-demais-tributos.md` | 2ª Seção | demais tributos (IRRF, Outros tributos e contribuições, Simples) | 47 | 2026-01-21 a 2026-10-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-normas-gerais-e-processo-parte-01.md` | 3ª Seção | Normas gerais, processo administrativo e obrigações acessórias | 668 | 2026-01-15 a 2026-02-12 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-normas-gerais-e-processo-parte-02.md` | 3ª Seção | Normas gerais, processo administrativo e obrigações acessórias | 640 | 2026-02-12 a 2026-04-14 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-normas-gerais-e-processo-parte-03.md` | 3ª Seção | Normas gerais, processo administrativo e obrigações acessórias | 703 | 2026-04-14 a 2026-05-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-normas-gerais-e-processo-parte-04.md` | 3ª Seção | Normas gerais, processo administrativo e obrigações acessórias | 696 | 2026-05-20 a 2026-06-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-normas-gerais-e-processo-parte-05.md` | 3ª Seção | Normas gerais, processo administrativo e obrigações acessórias | 729 | 2026-06-22 a 2026-08-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-normas-gerais-e-processo-parte-06.md` | 3ª Seção | Normas gerais, processo administrativo e obrigações acessórias | 289 | 2026-08-18 a 2026-10-26 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-cofins-parte-01.md` | 3ª Seção | Cofins | 698 | 2026-01-15 a 2026-04-17 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-cofins-parte-02.md` | 3ª Seção | Cofins | 703 | 2026-04-17 a 2026-06-22 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-cofins-parte-03.md` | 3ª Seção | Cofins | 380 | 2026-06-29 a 2026-10-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-pis-pasep-parte-01.md` | 3ª Seção | PIS/Pasep | 666 | 2026-01-15 a 2026-05-18 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-pis-pasep-parte-02.md` | 3ª Seção | PIS/Pasep | 511 | 2026-05-18 a 2026-10-29 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-ipi.md` | 3ª Seção | IPI | 576 | 2026-01-15 a 2026-10-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-aduaneiro.md` | 3ª Seção | Regimes aduaneiros, classificação de mercadorias e defesa comercial | 524 | 2026-01-21 a 2026-10-21 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-ii-importacao.md` | 3ª Seção | Imposto de Importação | 116 | 2026-01-21 a 2026-10-06 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-iof.md` | 3ª Seção | IOF | 108 | 2026-01-21 a 2026-10-20 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-3a-secao-demais-tributos.md` | 3ª Seção | demais tributos (CIDE, CPMF/IPMF, Outros tributos e contribuições) | 92 | 2026-01-26 a 2026-10-19 |
| `02_EMENTAS_CARF_CONSOLIDADAS/2026/carf-2026-csrf.md` | Câmara Superior de Recursos Fiscais (CSRF) | todos | 782 | 2026-01-21 a 2026-10-22 |

## Receita Federal: como achar a solução

- **Pelo órgão:** `05_SOLUCOES_DE_CONSULTA_RFB/02_POR_ORGAO/COSIT/<ano>/`, `.../Coana/<ano>/`, `.../Disit/SRRFnn/<ano>/` (Divisão de Tributação da região fiscal nn), `.../Diana/SRRFnn/<ano>/` (Divisão de Administração Aduaneira da região), `.../SRRF/SRRFnn/<ano>/` e `.../Outros/<ano>/`.
- **Nome do arquivo:** `<tipo>-<órgão>-<número>-<data>.md`; tipo `sc` (solução de consulta), `sd` (de divergência), `sci` (de consulta interna).
- **Pelo assunto:** `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/<assunto>/rfb-<assunto>-<ano>[-parte-NN].md`. O assunto vem do campo "Assunto" do texto; a solução que trata de mais de um assunto aparece em cada coleção.

### Atos por órgão

| Órgão | Atos |
| --- | ---: |
| Coana | 616 |
| Cosit | 2.499 |
| Diana/SRRF01 | 9 |
| Diana/SRRF02 | 6 |
| Diana/SRRF03 | 1 |
| Diana/SRRF04 | 8 |
| Diana/SRRF05 | 9 |
| Diana/SRRF06 | 80 |
| Diana/SRRF07 | 105 |
| Diana/SRRF08 | 92 |
| Diana/SRRF09 | 130 |
| Diana/SRRF10 | 139 |
| Disit/SRRF01 | 285 |
| Disit/SRRF02 | 154 |
| Disit/SRRF03 | 283 |
| Disit/SRRF04 | 483 |
| Disit/SRRF05 | 219 |
| Disit/SRRF06 | 528 |
| Disit/SRRF07 | 737 |
| Disit/SRRF08 | 472 |
| Disit/SRRF09 | 374 |
| Disit/SRRF10 | 211 |
| Outros | 7 |
| SRRF/SRRF03 | 3 |
| SRRF/SRRF06 | 1 |
| SRRF/SRRF08 | 5 |
| SRRF/SRRF09 | 1 |
| SRRF/SRRF10 | 1 |
| **Total** | **7.458** |

### Atos por assunto (uma solução pode ter mais de um)

| Assunto | Atos |
| --- | ---: |
| Classificação de mercadorias | 2.395 |
| Contribuição para o PIS/Pasep | 1.229 |
| Cofins | 1.205 |
| Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 943 |
| Contribuição Social sobre o Lucro Líquido (CSLL) | 863 |
| Normas gerais de direito tributário | 791 |
| Contribuições sociais previdenciárias | 706 |
| Processo administrativo fiscal | 601 |
| Imposto sobre a Renda de Pessoa Física (IRPF) | 449 |
| Imposto sobre a Renda Retido na Fonte (IRRF) | 398 |
| Normas de administração tributária | 329 |
| Simples Nacional | 278 |
| Obrigações acessórias | 218 |
| Imposto sobre Produtos Industrializados (IPI) | 124 |
| Regimes aduaneiros, Imposto de Importação e comércio exterior | 67 |
| Assunto não indicado no texto | 46 |
| IOF | 37 |
| CIDE | 25 |
| Outros tributos ou contribuições | 20 |
| ITR | 3 |

### Coleções por assunto (272 arquivos)

| Arquivo | Assunto | Ano | Atos |
| --- | --- | --- | ---: |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ADUANEIRO_E_COMERCIO_EXTERIOR/rfb-aduaneiro-e-comercio-exterior-2009.md` | Regimes aduaneiros, Imposto de Importação e comércio exterior | 2009 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ADUANEIRO_E_COMERCIO_EXTERIOR/rfb-aduaneiro-e-comercio-exterior-2013.md` | Regimes aduaneiros, Imposto de Importação e comércio exterior | 2013 | 10 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ADUANEIRO_E_COMERCIO_EXTERIOR/rfb-aduaneiro-e-comercio-exterior-2017.md` | Regimes aduaneiros, Imposto de Importação e comércio exterior | 2017 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ADUANEIRO_E_COMERCIO_EXTERIOR/rfb-aduaneiro-e-comercio-exterior-2019.md` | Regimes aduaneiros, Imposto de Importação e comércio exterior | 2019 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ADUANEIRO_E_COMERCIO_EXTERIOR/rfb-aduaneiro-e-comercio-exterior-2020.md` | Regimes aduaneiros, Imposto de Importação e comércio exterior | 2020 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ADUANEIRO_E_COMERCIO_EXTERIOR/rfb-aduaneiro-e-comercio-exterior-2021.md` | Regimes aduaneiros, Imposto de Importação e comércio exterior | 2021 | 8 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ADUANEIRO_E_COMERCIO_EXTERIOR/rfb-aduaneiro-e-comercio-exterior-2022.md` | Regimes aduaneiros, Imposto de Importação e comércio exterior | 2022 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ADUANEIRO_E_COMERCIO_EXTERIOR/rfb-aduaneiro-e-comercio-exterior-2024.md` | Regimes aduaneiros, Imposto de Importação e comércio exterior | 2024 | 17 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ADUANEIRO_E_COMERCIO_EXTERIOR/rfb-aduaneiro-e-comercio-exterior-2025.md` | Regimes aduaneiros, Imposto de Importação e comércio exterior | 2025 | 11 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ADUANEIRO_E_COMERCIO_EXTERIOR/rfb-aduaneiro-e-comercio-exterior-2026.md` | Regimes aduaneiros, Imposto de Importação e comércio exterior | 2026 | 11 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-1987.md` | Assunto não indicado no texto | 1987 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-2013.md` | Assunto não indicado no texto | 2013 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-2014.md` | Assunto não indicado no texto | 2014 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-2015.md` | Assunto não indicado no texto | 2015 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-2017.md` | Assunto não indicado no texto | 2017 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-2019.md` | Assunto não indicado no texto | 2019 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-2020.md` | Assunto não indicado no texto | 2020 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-2021.md` | Assunto não indicado no texto | 2021 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-2022.md` | Assunto não indicado no texto | 2022 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-2024.md` | Assunto não indicado no texto | 2024 | 5 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ASSUNTO_NAO_IDENTIFICADO/rfb-assunto-nao-identificado-2026.md` | Assunto não indicado no texto | 2026 | 27 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2013.md` | CIDE | 2013 | 5 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2014.md` | CIDE | 2014 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2016.md` | CIDE | 2016 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2017.md` | CIDE | 2017 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2018.md` | CIDE | 2018 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2019.md` | CIDE | 2019 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2020.md` | CIDE | 2020 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2021.md` | CIDE | 2021 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2024.md` | CIDE | 2024 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2025.md` | CIDE | 2025 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CIDE/rfb-cide-2026.md` | CIDE | 2026 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2012.md` | Classificação de mercadorias | 2012 | 48 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2013.md` | Classificação de mercadorias | 2013 | 363 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2014.md` | Classificação de mercadorias | 2014 | 303 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2015.md` | Classificação de mercadorias | 2015 | 363 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2016.md` | Classificação de mercadorias | 2016 | 96 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2017.md` | Classificação de mercadorias | 2017 | 25 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2018.md` | Classificação de mercadorias | 2018 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2019.md` | Classificação de mercadorias | 2019 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2020.md` | Classificação de mercadorias | 2020 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2021.md` | Classificação de mercadorias | 2021 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2022.md` | Classificação de mercadorias | 2022 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2023.md` | Classificação de mercadorias | 2023 | 9 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2024-parte-01.md` | Classificação de mercadorias | 2024 | 137 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2024-parte-02.md` | Classificação de mercadorias | 2024 | 147 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2024-parte-03.md` | Classificação de mercadorias | 2024 | 155 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2024-parte-04.md` | Classificação de mercadorias | 2024 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2025-parte-01.md` | Classificação de mercadorias | 2025 | 144 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2025-parte-02.md` | Classificação de mercadorias | 2025 | 150 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2025-parte-03.md` | Classificação de mercadorias | 2025 | 121 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2026-parte-01.md` | Classificação de mercadorias | 2026 | 156 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CLASSIFICACAO_DE_MERCADORIAS/rfb-classificacao-de-mercadorias-2026-parte-02.md` | Classificação de mercadorias | 2026 | 162 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2010.md` | Cofins | 2010 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2012.md` | Cofins | 2012 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2013.md` | Cofins | 2013 | 189 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2014.md` | Cofins | 2014 | 29 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2015.md` | Cofins | 2015 | 58 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2016.md` | Cofins | 2016 | 13 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2017.md` | Cofins | 2017 | 135 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2018.md` | Cofins | 2018 | 107 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2019.md` | Cofins | 2019 | 87 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2020.md` | Cofins | 2020 | 43 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2021.md` | Cofins | 2021 | 61 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2022.md` | Cofins | 2022 | 44 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2023.md` | Cofins | 2023 | 67 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2024-parte-01.md` | Cofins | 2024 | 58 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2024-parte-02.md` | Cofins | 2024 | 58 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2024-parte-03.md` | Cofins | 2024 | 38 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2025-parte-01.md` | Cofins | 2025 | 79 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2025-parte-02.md` | Cofins | 2025 | 46 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2026-parte-01.md` | Cofins | 2026 | 84 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/COFINS/rfb-cofins-2026-parte-02.md` | Cofins | 2026 | 7 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2013.md` | Contribuições sociais previdenciárias | 2013 | 109 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2014.md` | Contribuições sociais previdenciárias | 2014 | 114 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2015.md` | Contribuições sociais previdenciárias | 2015 | 101 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2016.md` | Contribuições sociais previdenciárias | 2016 | 59 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2017.md` | Contribuições sociais previdenciárias | 2017 | 32 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2018.md` | Contribuições sociais previdenciárias | 2018 | 36 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2019.md` | Contribuições sociais previdenciárias | 2019 | 30 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2020.md` | Contribuições sociais previdenciárias | 2020 | 15 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2021.md` | Contribuições sociais previdenciárias | 2021 | 20 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2022.md` | Contribuições sociais previdenciárias | 2022 | 17 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2023.md` | Contribuições sociais previdenciárias | 2023 | 47 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2024.md` | Contribuições sociais previdenciárias | 2024 | 50 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2025.md` | Contribuições sociais previdenciárias | 2025 | 37 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CONTRIBUICOES_PREVIDENCIARIAS/rfb-contribuicoes-previdenciarias-2026.md` | Contribuições sociais previdenciárias | 2026 | 39 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2013.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2013 | 90 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2014.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2014 | 70 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2015.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2015 | 27 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2016.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2016 | 9 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2017.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2017 | 23 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2018.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2018 | 48 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2019.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2019 | 53 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2020.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2020 | 44 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2021.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2021 | 54 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2022.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2022 | 37 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2023.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2023 | 53 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2024-parte-01.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2024 | 73 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2024-parte-02.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2024 | 15 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2025-parte-01.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2025 | 109 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2025-parte-02.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2025 | 39 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/CSLL/rfb-csll-2026.md` | Contribuição Social sobre o Lucro Líquido (CSLL) | 2026 | 119 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2013.md` | IOF | 2013 | 5 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2014.md` | IOF | 2014 | 14 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2015.md` | IOF | 2015 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2016.md` | IOF | 2016 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2017.md` | IOF | 2017 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2019.md` | IOF | 2019 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2020.md` | IOF | 2020 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2023.md` | IOF | 2023 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2024.md` | IOF | 2024 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2025.md` | IOF | 2025 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IOF/rfb-iof-2026.md` | IOF | 2026 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2003.md` | Imposto sobre Produtos Industrializados (IPI) | 2003 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2013.md` | Imposto sobre Produtos Industrializados (IPI) | 2013 | 26 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2014.md` | Imposto sobre Produtos Industrializados (IPI) | 2014 | 8 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2015.md` | Imposto sobre Produtos Industrializados (IPI) | 2015 | 6 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2016.md` | Imposto sobre Produtos Industrializados (IPI) | 2016 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2017.md` | Imposto sobre Produtos Industrializados (IPI) | 2017 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2018.md` | Imposto sobre Produtos Industrializados (IPI) | 2018 | 5 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2019.md` | Imposto sobre Produtos Industrializados (IPI) | 2019 | 7 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2020.md` | Imposto sobre Produtos Industrializados (IPI) | 2020 | 7 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2021.md` | Imposto sobre Produtos Industrializados (IPI) | 2021 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2022.md` | Imposto sobre Produtos Industrializados (IPI) | 2022 | 7 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2023.md` | Imposto sobre Produtos Industrializados (IPI) | 2023 | 5 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2024.md` | Imposto sobre Produtos Industrializados (IPI) | 2024 | 19 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2025.md` | Imposto sobre Produtos Industrializados (IPI) | 2025 | 15 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IPI/rfb-ipi-2026.md` | Imposto sobre Produtos Industrializados (IPI) | 2026 | 6 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2013.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2013 | 55 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2014.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2014 | 8 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2015.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2015 | 14 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2016.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2016 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2017.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2017 | 9 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2018.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2018 | 34 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2019.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2019 | 69 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2020.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2020 | 14 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2021.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2021 | 26 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2022.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2022 | 14 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2023.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2023 | 26 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2024.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2024 | 50 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2025.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2025 | 82 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPF/rfb-irpf-2026.md` | Imposto sobre a Renda de Pessoa Física (IRPF) | 2026 | 44 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2013.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2013 | 115 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2014.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2014 | 74 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2015.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2015 | 33 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2016.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2016 | 10 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2017.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2017 | 28 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2018.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2018 | 53 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2019.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2019 | 52 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2020.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2020 | 43 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2021.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2021 | 55 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2022.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2022 | 38 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2023.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2023 | 60 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2024-parte-01.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2024 | 82 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2024-parte-02.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2024 | 26 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2025-parte-01.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2025 | 118 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2025-parte-02.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2025 | 29 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRPJ/rfb-irpj-2026.md` | Imposto sobre a Renda de Pessoa Jurídica (IRPJ) | 2026 | 127 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2013.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2013 | 67 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2014.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2014 | 23 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2015.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2015 | 14 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2016.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2016 | 7 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2017.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2017 | 17 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2018.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2018 | 31 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2019.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2019 | 20 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2020.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2020 | 17 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2021.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2021 | 17 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2022.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2022 | 13 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2023.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2023 | 13 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2024.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2024 | 56 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2025.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2025 | 65 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/IRRF/rfb-irrf-2026.md` | Imposto sobre a Renda Retido na Fonte (IRRF) | 2026 | 38 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ITR/rfb-itr-2013.md` | ITR | 2013 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ITR/rfb-itr-2018.md` | ITR | 2018 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/ITR/rfb-itr-2020.md` | ITR | 2020 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2013.md` | Normas de administração tributária | 2013 | 21 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2014.md` | Normas de administração tributária | 2014 | 5 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2015.md` | Normas de administração tributária | 2015 | 40 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2016.md` | Normas de administração tributária | 2016 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2017.md` | Normas de administração tributária | 2017 | 27 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2018.md` | Normas de administração tributária | 2018 | 22 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2019.md` | Normas de administração tributária | 2019 | 19 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2020.md` | Normas de administração tributária | 2020 | 2 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2021.md` | Normas de administração tributária | 2021 | 27 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2022.md` | Normas de administração tributária | 2022 | 15 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2023.md` | Normas de administração tributária | 2023 | 21 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2024.md` | Normas de administração tributária | 2024 | 45 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2025.md` | Normas de administração tributária | 2025 | 41 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_DE_ADMINISTRACAO_TRIBUTARIA/rfb-normas-de-administracao-tributaria-2026.md` | Normas de administração tributária | 2026 | 41 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2013.md` | Normas gerais de direito tributário | 2013 | 53 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2014.md` | Normas gerais de direito tributário | 2014 | 18 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2015.md` | Normas gerais de direito tributário | 2015 | 21 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2016.md` | Normas gerais de direito tributário | 2016 | 8 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2017.md` | Normas gerais de direito tributário | 2017 | 9 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2018.md` | Normas gerais de direito tributário | 2018 | 13 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2019.md` | Normas gerais de direito tributário | 2019 | 17 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2020.md` | Normas gerais de direito tributário | 2020 | 91 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2021.md` | Normas gerais de direito tributário | 2021 | 262 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2022.md` | Normas gerais de direito tributário | 2022 | 10 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2023.md` | Normas gerais de direito tributário | 2023 | 129 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2024.md` | Normas gerais de direito tributário | 2024 | 103 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2025.md` | Normas gerais de direito tributário | 2025 | 24 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/NORMAS_GERAIS_DE_DIREITO_TRIBUTARIO/rfb-normas-gerais-de-direito-tributario-2026.md` | Normas gerais de direito tributário | 2026 | 33 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2013.md` | Obrigações acessórias | 2013 | 22 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2014.md` | Obrigações acessórias | 2014 | 6 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2015.md` | Obrigações acessórias | 2015 | 27 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2016.md` | Obrigações acessórias | 2016 | 7 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2017.md` | Obrigações acessórias | 2017 | 73 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2018.md` | Obrigações acessórias | 2018 | 22 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2019.md` | Obrigações acessórias | 2019 | 5 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2020.md` | Obrigações acessórias | 2020 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2021.md` | Obrigações acessórias | 2021 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2022.md` | Obrigações acessórias | 2022 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2023.md` | Obrigações acessórias | 2023 | 6 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2024.md` | Obrigações acessórias | 2024 | 20 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2025.md` | Obrigações acessórias | 2025 | 11 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OBRIGACOES_ACESSORIAS/rfb-obrigacoes-acessorias-2026.md` | Obrigações acessórias | 2026 | 11 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OUTROS_TRIBUTOS/rfb-outros-tributos-2013.md` | Outros tributos ou contribuições | 2013 | 8 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OUTROS_TRIBUTOS/rfb-outros-tributos-2022.md` | Outros tributos ou contribuições | 2022 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OUTROS_TRIBUTOS/rfb-outros-tributos-2023.md` | Outros tributos ou contribuições | 2023 | 5 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OUTROS_TRIBUTOS/rfb-outros-tributos-2024.md` | Outros tributos ou contribuições | 2024 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/OUTROS_TRIBUTOS/rfb-outros-tributos-2025.md` | Outros tributos ou contribuições | 2025 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2010.md` | Contribuição para o PIS/Pasep | 2010 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2012.md` | Contribuição para o PIS/Pasep | 2012 | 1 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2013.md` | Contribuição para o PIS/Pasep | 2013 | 191 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2014.md` | Contribuição para o PIS/Pasep | 2014 | 28 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2015.md` | Contribuição para o PIS/Pasep | 2015 | 58 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2016.md` | Contribuição para o PIS/Pasep | 2016 | 13 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2017.md` | Contribuição para o PIS/Pasep | 2017 | 150 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2018.md` | Contribuição para o PIS/Pasep | 2018 | 111 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2019.md` | Contribuição para o PIS/Pasep | 2019 | 92 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2020.md` | Contribuição para o PIS/Pasep | 2020 | 47 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2021.md` | Contribuição para o PIS/Pasep | 2021 | 59 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2022.md` | Contribuição para o PIS/Pasep | 2022 | 45 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2023.md` | Contribuição para o PIS/Pasep | 2023 | 66 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2024-parte-01.md` | Contribuição para o PIS/Pasep | 2024 | 57 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2024-parte-02.md` | Contribuição para o PIS/Pasep | 2024 | 60 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2024-parte-03.md` | Contribuição para o PIS/Pasep | 2024 | 33 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2025-parte-01.md` | Contribuição para o PIS/Pasep | 2025 | 77 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2025-parte-02.md` | Contribuição para o PIS/Pasep | 2025 | 49 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2026-parte-01.md` | Contribuição para o PIS/Pasep | 2026 | 86 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PIS_PASEP/rfb-pis-pasep-2026-parte-02.md` | Contribuição para o PIS/Pasep | 2026 | 5 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2013.md` | Processo administrativo fiscal | 2013 | 28 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2014.md` | Processo administrativo fiscal | 2014 | 18 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2015.md` | Processo administrativo fiscal | 2015 | 19 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2016.md` | Processo administrativo fiscal | 2016 | 7 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2017.md` | Processo administrativo fiscal | 2017 | 23 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2018.md` | Processo administrativo fiscal | 2018 | 41 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2019.md` | Processo administrativo fiscal | 2019 | 39 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2020.md` | Processo administrativo fiscal | 2020 | 12 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2021.md` | Processo administrativo fiscal | 2021 | 38 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2022.md` | Processo administrativo fiscal | 2022 | 18 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2023.md` | Processo administrativo fiscal | 2023 | 91 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2024.md` | Processo administrativo fiscal | 2024 | 97 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2025-parte-01.md` | Processo administrativo fiscal | 2025 | 84 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2025-parte-02.md` | Processo administrativo fiscal | 2025 | 23 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/PROCESSO_ADMINISTRATIVO_FISCAL/rfb-processo-administrativo-fiscal-2026.md` | Processo administrativo fiscal | 2026 | 63 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2013.md` | Simples Nacional | 2013 | 53 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2014.md` | Simples Nacional | 2014 | 27 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2015.md` | Simples Nacional | 2015 | 20 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2016.md` | Simples Nacional | 2016 | 13 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2017.md` | Simples Nacional | 2017 | 5 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2018.md` | Simples Nacional | 2018 | 12 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2019.md` | Simples Nacional | 2019 | 10 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2020.md` | Simples Nacional | 2020 | 3 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2021.md` | Simples Nacional | 2021 | 10 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2022.md` | Simples Nacional | 2022 | 4 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2023.md` | Simples Nacional | 2023 | 10 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2024.md` | Simples Nacional | 2024 | 41 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2025.md` | Simples Nacional | 2025 | 43 |
| `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/SIMPLES_NACIONAL/rfb-simples-nacional-2026.md` | Simples Nacional | 2026 | 27 |
