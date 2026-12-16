# Atualizações e changelog

Os IDs das pastas no Google Drive não mudam entre versões. Para conferir se a sua cópia local recebeu esta versão, ou baixá-la inteira em um arquivo compactado, veja o `COMO_MANTER_A_COPIA_LOCAL_ATUALIZADA.md`.

## Ordem cronológica e originais baixados de novo (2026-12-16)

- Cada documento ganhou no início do nome a data do ato (`AAAA-MM-DD_`, ou `AAAA_` quando a fonte só dá o ano), no `.md` e nos originais de mesmo nome. A ordem alfabética da pasta passa a ser a cronológica, que dentro do mesmo tipo de ato é também a da numeração. O resto do nome não mudou. Ficaram sem prefixo os arquivos que já têm ordem própria (partes de regulamento `001-`, `00_INDICE.md`, capítulos da TIPI, NCM, NBS, pronunciamentos do CPC, espelho dos portais na pasta 05 e a jurisprudência, que já está por ano e turma) e 82 documentos sem data identificável (manuais, páginas e cartilhas do material de apoio e atos estaduais sem data na fonte).
- Material de apoio (pasta 12) também ganhou data: a de publicação declarada na página oficial, a de criação do PDF ou, quando o documento não traz data nenhuma, a da coleta. O campo `data_referencia` no cabeçalho de cada um diz de onde veio a data.
- Originais trocados: 14 PDFs do gov.br que tinham sido salvos como a página da biblioteca e 9 atos do DOU que eram a página do site sem o texto (agora o PDF da página do jornal, em `pesquisa.in.gov.br`). Os 45 atos da Receita cujo JSON só traz a ementa ganharam o anexo com o texto inteiro (`...-anexo.pdf`), listado na coluna nova `anexos` do `_ORIGINAIS.csv`.

## Reorganização das pastas (2026-12-16)

Nenhum texto de norma mudou: só caminhos. Os índices (`INDEX_AI.md`, `_catalog.json`, `_ORIGINAIS.csv`, `_MANIFESTO_DA_VERSAO.txt`) e as remissões entre arquivos já apontam para os caminhos novos. Os caminhos citados nas versões abaixo são os antigos.

- `08A_LEIS_ALTERADAS_PELA_REFORMA` passou a `14_LEIS_ALTERADAS_PELA_REFORMA` (`08A_` aparecia antes de `08_` na ordem alfabética), dividida em `01_LEIS_COMPLEMENTARES`, `02_LEIS_ORDINARIAS` e `03_MEDIDAS_PROVISORIAS`.
- Pastas sem arquivos soltos: `07_SIMPLES_NACIONAL` (`01_LEIS_COMPLEMENTARES`, `02_RESOLUCOES_E_ATOS_DO_CGSN`, que absorveu `resolucoes-e-atos-do-cgsn`), `09_PROCESSO_E_ADMINISTRACAO_TRIBUTARIA` (`01_LEIS_DECRETOS_E_REGIMENTOS`, `02_ATOS_INFRALEGAIS`, ex-`atos-infralegais`), `10_NORMAS_GERAIS_DE_ICMS_ISS_E_ITCMD` (`01_LEIS_COMPLEMENTARES_E_DECRETO_LEI`, `02_RESOLUCOES_DO_SENADO`) e `08_TRIBUTOS_FEDERAIS/08_CONTABILIDADE_E_OBRIGACOES_ACESSORIAS` (`00_LEIS_DECRETOS_E_ATOS_GERAIS`).
- `06_CONFAZ`: `01_AJUSTES_SINIEF`, `02_ATOS_COTEPE`, `03_ATOS_NORMATIVOS`, `04_CONVENIOS`.
- `04_RECEITA_FEDERAL_FAZENDA_E_TESOURO_NA_REFORMA/05_RESOLUCOES_NOTAS_E_OUTROS_ATOS` passou a `04_RESOLUCOES_NOTAS_E_OUTROS_ATOS` (não havia `04_`).
- `11_ESTADOS_E_MUNICIPIOS/<UF>`: `01_LEGISLACAO_ESTADUAL_DE_BASE` (os arquivos que ficavam soltos na pasta da UF e os regulamentos em partes, como `ricms-decreto-...`), `02_NORMAS_ESTADUAIS_DA_REFORMA` (ex-`estado`) e `03_CAPITAL_<NOME>` (ex-pasta da capital).
- A jurisprudência administrativa (antes `Acervo/Jurisprudencia Tributaria Administrativa`, fora desta pasta) passou a `15_JURISPRUDENCIA_ADMINISTRATIVA_CARF_E_RFB`, com as subpastas no mesmo padrão: `01_SUMULAS_CARF/01_SUMULAS_INDIVIDUAIS`, `03_CSRF_ATOMIZADA/<ano>/1A_TURMA` (2A_, 3A_, PLENO), `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/<ASSUNTO>` e `05_SOLUCOES_DE_CONSULTA_RFB/02_POR_ORGAO/<COSIT, COANA...>`. O número 04 continua reservado ao zip `04_ATOMIZADO_COMPLETO_PARA_RAG`, que fica fora do repositório.
- 158 originais da Receita Federal (`normasinternet2`) eram a página vazia do site (`<title>Admin</title>`), sem o texto do ato: o endereço com `#/` não traz conteúdo. Foram trocados pelo JSON da API (`/api/consulta-externa/ato/<id>/visao/original`), como os demais originais da Receita, e o `_ORIGINAIS.csv` foi atualizado (arquivo, bytes, sha256, endereço usado).
- Convenção: pasta de categoria tem número e maiúsculas (`01_NOME`); pasta em minúsculas é um único ato dividido em partes, com `00_INDICE.md`. A exceção é `05_DOCUMENTOS_FISCAIS_ELETRONICOS/04_PORTAIS_OFICIAIS`, que repete a organização dos portais de onde o script baixa os arquivos.

## Versão 2026.1.10 (2026-12-11)

- **Ato novo (1)**: `08_TRIBUTOS_FEDERAIS/02_PIS_COFINS`: Instrução Normativa RFB 2.121/2022, que consolida as normas de apuração, cobrança, fiscalização e arrecadação da Contribuição para o PIS/Pasep e da Cofins (inclusive na importação). Até a versão anterior ela constava como faltante; agora entra no texto da publicação original da Receita Federal, com aviso no cabeçalho: foi alterada pelas INs RFB 2.125/2022, 2.152/2023, 2.162/2023, 2.194/2024 e 2.264/2025 (as três últimas estão na mesma pasta) e a IN RFB 2.352/2026 revogou os arts. 357, 467, 515, 612, 636, 654, 669 a 671 e 710. O texto não foi consolidado: leia junto os atos alteradores antes de aplicar um artigo. Como as demais normas de PIS/Cofins, está marcada como de extinção gradual pela reforma (a partir de 1º/1/2027).

Nenhum arquivo da versão anterior saiu, mudou de caminho ou teve o texto alterado.

## Versão 2026.1.9 (2026-12-11)

Entraram 11 atos publicados entre 30/11 e 11/12/2026, e quatro atos que já estavam no acervo ganharam aviso no cabeçalho porque foram alterados nesse período. O texto de cada norma continua sendo o que a Legis guarda, sem reescrita, conferido por sha256.

- **Atos novos (11)**:
  - `03_COMITE_GESTOR_DO_IBS/03_ATOS_CONJUNTOS_E_ATOS_TECNICOS_CONJUNTOS_RFB_CGIBS`: Atos Conjuntos RFB/CGIBS 9/2026, 10/2026 (postergação do pagamento da CBS e do IBS na importação por remessa internacional) e 11/2026 (valor de mercado do imóvel, art. 375, § 2º, do Regulamento da CBS e Regulamento do IBS); Atos Técnicos Conjuntos Sufis/CGIBS 13 e 14/2026 e RFB/CGIBS 15/2026 (documentação técnica dos documentos fiscais e da NFS-e).
  - `04_RECEITA_FEDERAL_FAZENDA_E_TESOURO_NA_REFORMA`: Portaria MF 3.543/2026, que substitui o Anexo da Portaria MF 3.074/2026 (alíquotas da CBS sobre combustíveis); Instrução Normativa RFB 2.353/2026, que substitui o Anexo Único da IN RFB 2.198/2024 (Dirbi); Ato Declaratório Executivo Cocad 96/2026 (natureza jurídica 413-8 no CNPJ).
  - `08_TRIBUTOS_FEDERAIS/07_ADUANEIRO`: Portaria Secex 555/2026, que altera e revoga dispositivos das Portarias Secex 249/2023, 44/2020 e 65/2020 (Novo Processo de Importação), e Resolução Gecex 998/2026, que altera o Anexo IX da Resolução Gecex 272/2021.
- **Avisos novos em atos alterados (4)**: Portaria Secex 249/2023 e Resolução Gecex 272/2021 (pasta `08_TRIBUTOS_FEDERAIS/07_ADUANEIRO`), Portaria MF 3.074/2026 (pasta 04: use o anexo da Portaria MF 3.543/2026) e Resolução CGSN 190/2026 (pasta `07_SIMPLES_NACIONAL`, alterada pela Resolução CGSN 196/2026, que já estava no acervo). Só o cabeçalho desses arquivos mudou.

Nenhum arquivo da versão anterior saiu nem mudou de caminho.

## Versão 2026.1.8 (2026-12-08)

Remontagem a partir da Legis de hoje. Os textos que vinham com restos da página de origem (moldura do Planalto, menu do portal gov.br) agora abrem pelo título do ato, os cabeçalhos deixaram de trazer campo vazio e entraram 21 atos que a Legis recebeu desde a versão anterior. O texto de cada norma continua sendo o que a Legis guarda, sem reescrita, conferido por sha256.

- **Leis federais com o título no topo e sem a moldura do Planalto (4)**: o texto agora começa pelo título da lei (`# Lei nº ...`), e saíram a linha de tabela e o bloco "Presidência da República / Casa Civil / Secretaria Especial para Assuntos Jurídicos" que vinham antes dele. São as Leis 14.148/2021 e 14.193/2021, em `08A_LEIS_ALTERADAS_PELA_REFORMA`, e as Leis 14.740/2023 e 15.103/2025, em `09_PROCESSO_E_ADMINISTRACAO_TRIBUTARIA`. O resto do texto não mudou.
- **Mais 7 normas federais sem a moldura do Planalto**: a Legis retirou as linhas "Presidência da República", "Casa Civil", "Subchefia para Assuntos Jurídicos" (ou "Secretaria Especial para Assuntos Jurídicos" e "Secretaria-Geral") que ficavam logo abaixo do título. Nada mais mudou no texto. São a LC 214/2025, em `01_CONSTITUICAO_CTN_E_REFORMA`; o Decreto 13.140/2026, em `02_REGULAMENTOS_DA_REFORMA`; a LC 238/2026, em `07_SIMPLES_NACIONAL`; a Lei 9.363/1996, em `08A_LEIS_ALTERADAS_PELA_REFORMA`; a LC 199/2023, em `08_TRIBUTOS_FEDERAIS/08_CONTABILIDADE_E_OBRIGACOES_ACESSORIAS`; e as LCs 192/2022 e 194/2022, em `10_NORMAS_GERAIS_DE_ICMS_ISS_E_ITCMD`.
- **Atos do CONFAZ sem o menu do portal gov.br (16)**: saíram do início do texto o menu e os atalhos da página do CONFAZ ("Acesso à informação", "Participe", "Serviços", "Ir para o conteúdo" e outros). O texto agora começa pelo título do ato. São os Convênios ICMS 129/2026, 130/2026, 132/2026 e 133/2026, os Ajustes SINIEF 24/2024, 25/2025, 38/2025, 16/2026 e 22/2026, os Atos COTEPE/ICMS 178, 184, 188 e 193/2023 e 126/2025 (pasta `06_CONFAZ`) e, em `08_TRIBUTOS_FEDERAIS/08_CONTABILIDADE_E_OBRIGACOES_ACESSORIAS/02_SPED_ESCRITURACAO_DIGITAL_E_DECLARACOES`, o Ajuste SINIEF 2/2009 e o Ato COTEPE/ICMS 44/2018.
- **Ato Conjunto RFB/CGIBS 8/2026 pela republicação**: a Legis trocou o texto da publicação de 18/11/2026 pelo da republicação no DOU de 19/11/2026, que a substituiu. A redação nova muda o art. 2º (a dispensa de inscrição no CNPJ vale até 31/12/2028 e alcança o produtor rural integrado) e o art. 3º (vigência na publicação no DOU). Fonte e data de publicação do cabeçalho acompanham a republicação. Arquivo em `03_COMITE_GESTOR_DO_IBS/03_ATOS_CONJUNTOS_E_ATOS_TECNICOS_CONJUNTOS_RFB_CGIBS`.
- **Cabeçalhos sem campo nulo (24)**: o campo `ementa` vinha com o valor "null" quando a fonte não dá ementa ao ato. Agora o campo só aparece quando há ementa. São notas técnicas, resoluções e anexos técnicos dos documentos fiscais eletrônicos (15), portarias e despachos da Receita e da Fazenda (5), normas do CFC (3) e o Convênio ICMS 130/2026.
- **Material de apoio da SEFAZ de Salvador sem o menu do site**: a página "Reforma Tributária: canal oficial da Secretaria Municipal da Fazenda de Salvador", em `12_MATERIAL_DE_APOIO_OFICIAL/04_CAPITAIS/BA-salvador`, vinha com o menu do portal, o rodapé e o atendimento por WhatsApp. Agora traz só o conteúdo da página, convertido do mesmo arquivo da coleta.
- **Constituição Federal**: só o cabeçalho mudou. A data da última atualização (`atualizado_em`, 3/12/2026) passou a vir entre aspas, como os demais campos, e `atualizado_por` traz a descrição completa que a Legis registra para a EC 142/2026. O texto é o mesmo da versão 2026.1.7.
- **Atos novos (21)**: entraram pelos mesmos critérios de seleção das versões anteriores.
  - `03_COMITE_GESTOR_DO_IBS`: Resoluções CGIBS 21 e 22/2026 (Regimento Interno e Comissão de Ética; alterações orçamentárias), 23/2026 (altera o Regulamento do IBS) e 24/2026 (licitações e contratações), e Portarias CGIBS 13/2026 (representantes no Comitê de Harmonização das Administrações Tributárias) e 14/2026 (SIGEF-CGIBS). O Regulamento do IBS em `02_REGULAMENTOS_DA_REFORMA` é a publicação original da Resolução CGIBS 6/2026 e ainda não traz as alterações da Resolução 23: leia as duas juntas.
  - `11_ESTADOS_E_MUNICIPIOS`: atos estaduais da reforma do AC (Resolução 8/2026), AL (Instrução Normativa SEF 83/2026), PE (Decreto 61.736/2026), RJ (Portaria SUPCIEF 27/2026), RN (Decreto 36.041/2026), RO (Decreto 32.314/2026), RS (Pareceres 26.320 e 26.355/2026), SE (Decreto 1.603/2026) e SP (Decreto 71.040/2026 e Respostas à Consulta 34.215, 34.236, 34.254, 34.292 e 40.117/2026).

Nenhum arquivo da versão anterior saiu nem mudou de caminho.

## Versão 2026.1.7 (2026-12-03)

A Constituição foi atualizada com a Emenda Constitucional 142/2026 (segurança pública), promulgada e publicada em 3/12/2026.

- **Constituição Federal**: está em `01_CONSTITUICAO_CTN_E_REFORMA/constituicao-federal.md`. O texto compilado do Planalto ainda não trazia a emenda: ela foi aplicada a partir do texto oficial da EC 142, com a nota de cada dispositivo. A emenda não mexe no Sistema Tributário Nacional; no ADCT, altera o art. 76 (a desvinculação de receitas da União não alcança os fundos de segurança pública do § 11 do art. 144) e cria os arts. 139 e 140 (vedação de contingenciamento desses fundos e destinação de parte do superávit do Fundo Social).

Nenhum outro arquivo mudou, e nenhum arquivo da versão anterior saiu nem mudou de caminho.

## Versão 2026.1.6 (2026-12-02)

O Regulamento da CBS foi atualizado com o Decreto 13.194/2026, publicado hoje em edição extra do Diário Oficial.

- **Regulamento da CBS (Decreto 12.955/2026)**: está em `02_REGULAMENTOS_DA_REFORMA/decreto-12955-2026-regulamento-da-cbs.md`, agora com o texto compilado do Planalto, conferido em 02/12/2026. As alterações do Decreto 13.194 aparecem marcadas no próprio texto: 89 dispositivos com redação nova, 266 incluídos e 15 revogados. Os Anexos I a V vêm em tabelas.
- **Decreto 13.194/2026 (novo)**: é o ato que altera o Regulamento da CBS, em `02_REGULAMENTOS_DA_REFORMA/decreto-13194-2026-altera-regulamento-da-cbs.md`.

Nenhum outro arquivo mudou, e nenhum arquivo da versão anterior saiu nem mudou de caminho.

## Versão 2026.1.5 (2026-12-01)

Entram as tabelas de classificação fiscal, na pasta nova `13_TABELAS_TIPI_NCM_E_NBS`. Com elas, o acervo serve para achar o código NCM ou NBS de um produto ou serviço e cruzá-lo com os anexos da LC 214/2025 e com a tabela de cClassTrib.

- **TIPI** (`01_TIPI`): o índice traz as regras gerais de interpretação (RGI, RGC e RGC/TIPI), as 21 seções e os atos de atualização. Vêm também os 96 capítulos, um arquivo por capítulo (o Capítulo 77 não existe na nomenclatura). Cada capítulo traz as notas de seção, de capítulo e de subposição, as Notas Complementares da TIPI e a tabela com código NCM, Ex, descrição e alíquota do IPI. São 10.521 códigos de 8 dígitos e 587 Ex. A tabela é a planilha vigente da Receita Federal, atualizada até o ADE RFB 1/2026; as notas e as regras gerais são do anexo do Decreto 11.158/2022 no Planalto.
- **NCM vigente** (`02_NCM_SISCOMEX`): a nomenclatura do Portal Único Siscomex em 01/12/2026 (Resolução Gecex 926/2026), com 15.157 códigos e o início de vigência e o ato de cada um. É mais nova que a planilha da TIPI. Tem o código 8518.10.20, criado pelo ADE RFB 5/2026, e não tem os códigos suprimidos pelo ADE RFB 3/2024 que a planilha ainda lista. Os capítulos da TIPI afetados trazem essas diferenças anotadas.
- **NBS e NEBS** (`03_NBS_E_NEBS`): a Nomenclatura Brasileira de Serviços 2.0, com o índice (formação do código e regras gerais), as 5 seções e 1.211 códigos, mais as Notas Explicativas (NEBS) em 6 arquivos.
- **Atos das tabelas** (`04_ATOS_DAS_TABELAS`): 26 atos. São o Decreto 7.708/2012 (NBS), as Portarias Conjuntas RFB/SCS 1.429/2018 e 2.000/2018, os seis decretos que alteraram a TIPI de 2022 a 2025 e os atos declaratórios executivos da Receita que adequam a TIPI à NCM, de 2022 a 2026, com as retificações. A Portaria Conjunta 1.429/2018 está revogada e entra só como ato de origem das tabelas da NBS, com aviso no cabeçalho. O Decreto 11.158/2022, que aprova a TIPI, continua em `08_TRIBUTOS_FEDERAIS/03_IPI`.
- **Roteador** (`INDEX_AI.md`): rota nova "Achar o código de um produto ou serviço (NCM, TIPI e NBS) e o tratamento dele na reforma". O changelog volta a trazer a entrada da versão 2026.1.3, que tinha ficado de fora na 2026.1.4.
- **Tabelas corrigidas em 22 textos que já estavam no acervo**: a Legis passou a gravar as tabelas em markdown válido, com a linha separadora do cabeçalho e sem linhas em branco entre as linhas da tabela. Assim a IA lê cada tabela como tabela. Os textos são portarias da Receita e da Secex, a Resolução Gecex 272/2021, a Resolução CGSN 196/2026, as tabelas e anexos técnicos dos documentos fiscais eletrônicos (cClassTrib, crédito presumido, alíquotas da CBS, NFAg, biocombustível, correlação) e manuais do SPED. Nas Instruções Normativas RFB 1.324/2013 e 2.053/2021, os anexos passaram a vir com as tabelas, que antes estavam faltando. O arquivo de cada um continua no mesmo caminho.

Nenhum arquivo da versão anterior saiu nem mudou de caminho.

## Versão 2026.1.4 (2026-11-26)

Entram duas normas que tinham ficado de fora porque a base de origem as marcava como fora de vigor. As duas marcas estavam erradas e foram corrigidas na fonte desta coleção.

- **Decreto 70.235/1972**, que rege o processo administrativo fiscal federal (impugnação, recursos ao CARF, consulta). A página oficial do Planalto traz o texto compilado e em vigor, já com a redação da LC 227/2026. Os "revogado" que aparecem no texto são de dispositivos isolados, como os incisos do art. 6º, não do decreto.
- **Medida Provisória 2.158-35/2001**, atingida pela reforma. A Câmara dos Deputados a registra como em vigor por força do art. 2º da Emenda Constitucional 32/2001; a marca anterior vinha do Senado, que não registra essa regra.

### Arquivos novos

- `09_PROCESSO_E_ADMINISTRACAO_TRIBUTARIA/decreto-70235-1972-processo-administrativo-fiscal.md`
- `08A_LEIS_ALTERADAS_PELA_REFORMA/medida-provisoria-no-2-158-35-de-24-de-agosto-de-2001-2001.md`

Nenhum arquivo saiu nem mudou de caminho.

## Versão 2026.1.3 (2026-11-25)

Correção de 13 textos da legislação de base do Amazonas e de Curitiba, que vinham com a mesma norma repetida no mesmo arquivo (a página oficial traz mais de uma versão do ato, e todas tinham entrado). Agora cada arquivo tem uma versão só: a vigente, no Amazonas, e a compilada, em Curitiba. Nenhum arquivo entrou, saiu ou mudou de caminho.

### Textos corrigidos no mesmo arquivo

- `11_ESTADOS_E_MUNICIPIOS/AM/`: Código Tributário do Estado (LC 19/1997), RICMS (Decreto 20.686/1999), Regulamento do Processo Tributário Administrativo (Decreto 4.564/1979) e Regulamento do IPVA (Decreto 26.428/2006).
- `11_ESTADOS_E_MUNICIPIOS/AM/estado/`: Decretos 51.351/2025 e 54.380/2026.
- `11_ESTADOS_E_MUNICIPIOS/PR/curitiba/`: Leis Complementares 108/2017 (ITBI), 134/2022, 146/2025, 148/2025 e 149/2025, e Portarias SMF 05 e 06/2026.

Em Curitiba, a LC 108/2017 traz números como "2, 7%" e "100.000, 00", com espaço depois da vírgula: é assim que estão na fonte oficial do município.

## Versão 2026.1.2 (2026-11-25)

Atualização com os atos publicados no Diário Oficial de 16 a 24/11/2026. Seis documentos novos e dois textos compilados atualizados, todos com o texto que a Legis guarda (corpo conferido por sha256). Nenhum arquivo da versão anterior mudou de caminho nem saiu.

### O que entrou

- `01_CONSTITUICAO_CTN_E_REFORMA/lc-239-2026.md`: Lei Complementar 239/2026, que, entre outras alterações, limita o regime especial do art. 106 da LC 214/2025 ao valor do demonstrativo de gastos tributários.
- `07_SIMPLES_NACIONAL/`: Resolução CGSN 196/2026 (altera as Resoluções CGSN 140/2018 e 190/2026) e Resolução CGSN 197/2026 (Regimento Interno do CGSN).
- `08_TRIBUTOS_FEDERAIS/01_IMPOSTO_DE_RENDA_E_CSLL/`: IN RFB 2.350/2026 (IRRF sobre remessas ao exterior, altera a IN RFB 1.645/2016) e IN RFB 2.351/2026 (CSLL e as regras globais contra a erosão da base, altera a IN RFB 2.228/2024).
- `08_TRIBUTOS_FEDERAIS/07_ADUANEIRO/`: IN RFB 2.348/2026 (porto seco, altera a IN RFB 2.111/2022).

### Textos atualizados no mesmo arquivo

- `01_CONSTITUICAO_CTN_E_REFORMA/lc-235-2026.md`: agora o texto compilado do Planalto, com a remissão à LC 239/2026.
- `08A_LEIS_ALTERADAS_PELA_REFORMA/lei-complementar-no-224-2025.md`: texto compilado do Planalto, com a remissão à LC 239/2026.

Nos pronunciamentos do CPC (`12_MATERIAL_DE_APOIO_OFICIAL/05_COMITE_DE_PRONUNCIAMENTOS_CONTABEIS_CPC/`) mudou só o cabeçalho: a Legis passou a guardá-los em outra pasta. O texto é o mesmo.

## Versão 2026.1.1 (2026-11-23)

Atualização. Entraram 1610 documentos novos, com o texto que a Legis guarda (corpo conferido por sha256), e 2 texto(s) já existente(s) foram trocados pela versão compilada mais nova que a Legis recebeu. Nenhum arquivo da versão anterior mudou de caminho. Ato revogado não entra. 108 atos atingidos pela reforma continuam com o dispositivo da reforma e a data de efeito no cabeçalho. 37 atos ou conjuntos continuam fora, com o motivo no roteador.

### O que entrou

- `08_TRIBUTOS_FEDERAIS`: 221 documentos. Normas Brasileiras de Contabilidade do CFC (NBC TG, NBC para PMEs, ITG, CTG e revisões): 115; atos do SPED, da ECD, da ECF, da EFD, da EFD-Reinf e da DCTFWeb: 18; manuais e leiautes oficiais do SPED, do eSocial e da DCTFWeb: 12; atos da Receita, do MF e da Secex/Gecex de IR e CSLL (19), IOF (1), aduaneiro (41), contribuições previdenciárias (9) e ITR e CIDE (5).
- `07_SIMPLES_NACIONAL`: 52 resoluções e atos do CGSN, na subpasta `resolucoes-e-atos-do-cgsn/`.
- `09_PROCESSO_E_ADMINISTRACAO_TRIBUTARIA`: 24 atos da Receita, do MF e da PGFN sobre contencioso, julgamento nas DRJ, consulta, parcelamento, cobrança e dívida ativa, transação, conformidade e representação fiscal para fins penais.
- `11_ESTADOS_E_MUNICIPIOS`: 1227 documentos de legislação tributária de base de 22 estados e 22 capitais (lei do ICMS, RICMS e anexos, ITCMD, IPVA, processo administrativo; código tributário, ISS, IPTU, ITBI), ao lado das normas da reforma que já estavam lá. 12 regulamentos ou códigos em muitos arquivos ficam em subpasta própria, na ordem do regulamento, com `00_INDICE.md`: Decreto (RICMS) nº 13.780, de 2012-03-16 (4 arquivos); Lei nº 7.186, de 2006-12-27 (4 arquivos); Decreto (Regulamento) nº 1.090-R, de 2002-10-25 (396 arquivos); Lei ordinária (Código Tributário do Estado) nº 11.651, de 1991-12-26 (9 arquivos); Decreto (Regulamento do Código Tributário do Estado, RCTE) nº 4.852, de 1997-12-29 (23 arquivos); Decreto (Regulamento) nº 9.203, de 1998-09-18 (73 arquivos); Decreto (Regulamento) nº 2.212, de 2014-03-20 (322 arquivos); Decreto (Regulamento do ICMS) nº 18.930, de 1997-06-19 (119 arquivos); Lei Complementar (codigo tributario municipal: ISS, IPTU, taxas, processo administrativo tributario) nº 40, de 2001-12-18 (5 arquivos); Decreto (Regulamento do ICMS) nº 31.825, de 2022-08-18 (54 arquivos); Decreto (RICMS) e anexos nº 22.721, de 2018-04-05 (17 arquivos); Decreto (aprova o RICMS/SC-01) nº 2.870, de 2001-08-27 (14 arquivos).
- `12_MATERIAL_DE_APOIO_OFICIAL`: 86 pronunciamentos, interpretações e orientações do CPC, como apoio (comitê privado; a força normativa vem da NBC do CFC, aviso no cabeçalho de cada um).
- Roteador (`INDEX_AI.md`): temas novos de ICMS, ITCMD e IPVA no seu estado; ISS, IPTU e ITBI na sua capital; contabilidade (NBC do CFC); SPED e declarações; IRPJ e CSLL (atos da Receita); IOF; e os temas de contribuições previdenciárias, processo administrativo e CARF, transação e parcelamento, representação fiscal e aduaneiro com os atos novos. Seção nova "Legislação de base por estado e capital".

### Textos atualizados no mesmo arquivo

- `07_SIMPLES_NACIONAL/resolucao-cgsn-186-2026-opcao-pelo-regime-regular-do-ibs-e-da-cbs.md`
- `09_PROCESSO_E_ADMINISTRACAO_TRIBUTARIA/atos-infralegais/portaria-pgfn-no-6757-de-29-de-julho-de-2022-texto-consolidado-oficial.md`

### Pastas nesta versão

- `01_CONSTITUICAO_CTN_E_REFORMA`: 6
- `02_REGULAMENTOS_DA_REFORMA`: 8
- `03_COMITE_GESTOR_DO_IBS`: 52
- `04_RECEITA_FEDERAL_FAZENDA_E_TESOURO_NA_REFORMA`: 84
- `05_DOCUMENTOS_FISCAIS_ELETRONICOS`: 43
- `06_CONFAZ`: 18
- `07_SIMPLES_NACIONAL`: 60
- `08_TRIBUTOS_FEDERAIS`: 322
- `08A_LEIS_ALTERADAS_PELA_REFORMA`: 63
- `09_PROCESSO_E_ADMINISTRACAO_TRIBUTARIA`: 51
- `10_NORMAS_GERAIS_DE_ICMS_ISS_E_ITCMD`: 16
- `11_ESTADOS_E_MUNICIPIOS`: 1308
- `12_MATERIAL_DE_APOIO_OFICIAL`: 217

## Versão 2026.1.0 (2026-11-23)

Primeira versão. 507 normas com o texto que a Legis guarda e 131 documentos de material de apoio oficial, cada um com a fonte e a data no cabeçalho. 108 atos atingidos pela reforma (alterados, revogados ou em extinção gradual) trazem no cabeçalho o dispositivo da reforma, a data de efeito e se o texto já está compilado com ela. 57 atos ficaram fora, com o motivo no roteador (`INDEX_AI.md`).

- Constituição compilada, CTN, EC 132/2023, LC 214/2025, LC 227/2026 e LC 235/2026: 6
- Regulamento da CBS (Decreto 12.955/2026) e decretos alteradores, Regulamento do IBS (Resolução CGIBS 6/2026), demais decretos e a MP 1.399/2026 (Imposto Seletivo em 2027): 8
- Resoluções, portarias, atos conjuntos e atos técnicos conjuntos do Comitê Gestor do IBS (com a Receita Federal): 52
- Instruções normativas, portarias, soluções de consulta e outros atos da Receita Federal, do Ministério da Fazenda, do Tesouro e do CGSIM sobre a reforma: 84
- Notas técnicas, informes técnicos, tabelas (cClassTrib, alíquotas, crédito presumido) e resoluções dos documentos fiscais eletrônicos com IBS e CBS: 43
- Ajustes Sinief, atos Cotepe, atos normativos e convênios do CONFAZ ligados à reforma: 18
- LC 123/2006 compilada, Resolução CGSN 140/2018 (texto vigente), resoluções CGSN de 2025 e 2026 sobre IBS e CBS: 8
- IR e CSLL, PIS/Cofins, IPI, IOF, contribuições previdenciárias e a terceiros, ITR, CIDEs e taxas, aduaneiro, contabilidade e obrigações acessórias, regimes especiais: 101
- Leis federais alteradas ou revogadas pela reforma que não estão nas pastas 08 a 10, cada uma com o dispositivo da reforma e a data de efeito no cabeçalho: 63
- Regulamento do processo administrativo fiscal, CARF, consulta e compensação, execução fiscal, transação, parcelamento, crimes tributários, mandado de segurança, CPC, Código de Defesa do Contribuinte: 27
- Leis complementares do ICMS e do ISS, Decreto-Lei 406/1968 e resoluções do Senado sobre alíquotas de ICMS e ITCMD: 16
- Normas estaduais e das capitais sobre a reforma (IBS, transição do ICMS e do ISS, NFS-e), por UF e capital: 81
- Páginas, manuais, perguntas e respostas, cartilhas e comunicados oficiais (RFB, MF, CGIBS, secretarias de Fazenda e prefeituras). Não é norma: 131
