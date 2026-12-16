# NT_2008_002_errata_Manual_Integra_Contrib_v_2.02

> Conversão automática do PDF original `NT_2008_002_errata_Manual_Integra_Contrib_v_2.02.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.


<!-- página 1 -->

Nota Fiscal Eletrônica

Nota Técnica 2008/02

Projeto Nota Fiscal Eletrônica

Nota Técnica 2008-002

Divulga errata do Manual de Integração do

Contribuinte – versão 2.0.2

Janeiro-2008

Pág. 1 / 5


<!-- página 2 -->

Nota Fiscal Eletrônica

Nota Técnica 2008/02

1. Resumo  Divulga a errata de correção de texto do Manual de Integração do Contribuinte – versão 2.0.2 que torna a ordem dos campos pRedBC (N14) e vBC (N15) do grupo ICMS90 (N10) da NF-e  compatível com a ordem do Schema XML em uso (nfe_v1.10.xsd do PL_005a).

Pág. 2 / 5


<!-- página 3 -->

Pág. 3 / 5

0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno.

|  | 232 |  |  | N10 |  |  | ICMS90 |  |  | TAG de grupo do CST = 90 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | CST - 90 – Outros |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 233 |  |  | N11 |  |  | Orig |  |  | Origem da mercadoria |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| 234 |  |  | N12 |  |  | CST |  |  | Tributação do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 90 - Outros |  |  |
| 235 |  |  | N13 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
|  | 236 |  |  | N14 |  |  | pRedBC |  |  | Percentual da Redução de BC |  |  | E |  |  | N10 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |
|  | 237 |  |  | N15 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |
| 238 |  |  | N16 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 239 |  |  | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 240 |  |  | N18 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |
| 241 |  |  | N19 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 242 |  |  | N20 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |

238 N16 pICMS Alíquota do imposto E N10 N 1-1 5 2

239 N17 vICMS Valor do ICMS E N10 N 1-1 15 2

237 N15 vBC Valor da BC do ICMS E N10 N 1-1 15 2

2.1 Grupo de informações ICMS90 do leiaute da NF-e, página 106

240 N18 modBCST Modalidade de determinação da BC

242 N20 pRedBCST Percentual da Redução de BC do

2. Correção de texto

Nota Fiscal Eletrônica

Aonde se lê:


<!-- página 4 -->

Pág. 4 / 5

| 243 | N21 | vBCST | Valor da BC do ICMS ST | E | N10 | N | 1-1 | 15 | 2 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 244 | N22 | pICMSST | Alíquota do imposto do ICMS ST | E | N10 | N | 1-1 | 5 | 2 |  |
| 245 | N23 | vICMSST | Valor do ICMS ST | E | N10 | N | 1-1 | 15 | 2 | Valor do ICMS ST retido |

|  | 232 |  |  | N10 |  |  | ICMS90 |  |  | TAG de grupo do CST = 90 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | CST - 90 – Outros |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 233 |  |  | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |  |
| 234 |  |  | N12 |  |  | CST |  |  | Tributação do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 90 - Outros |  |  |  |
| 235 |  |  | N13 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |  |
|  | 236 |  |  | N15 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
|  | 237 |  |  | N14 |  |  | pRedBC |  |  | Percentual da Redução de BC |  |  | E |  |  | N10 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 238 |  |  | N16 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |  |
| 239 |  |  | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |  |
| 240 |  |  | N18 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |  |
| 241 |  |  | N19 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |  |
| 242 |  |  | N20 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |  |
| 243 |  |  | N21 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |  |

243 N21 vBCST Valor da BC do ICMS ST E N10 N 1-1 15 2

244 N22 pICMSST Alíquota do imposto do ICMS ST E N10 N 1-1 5 2

238 N16 pICMS Alíquota do imposto E N10 N 1-1 5 2

239 N17 vICMS Valor do ICMS E N10 N 1-1 15 2

243 N21 vBCST Valor da BC do ICMS ST E N10 N 1-1 15 2

237 N14 pRedBC Percentual da Redução de BC E N10 N 0-1 5 2

240 N18 modBCST Modalidade de determinação da BC

242 N20 pRedBCST Percentual da Redução de BC do

Nota Fiscal Eletrônica

leia-se:


<!-- página 5 -->

As dúvidas e sugestões devem ser encaminhadas através do Canal Fale Conosco da Secretaria da Fazenda de São Paulo

Pág. 5 / 5

| 244 | N22 | pICMSST | Alíquota do imposto do ICMS ST | E | N10 | N | 1-1 | 5 | 2 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 245 | N23 | vICMSST | Valor do ICMS ST | E | N10 | N | 1-1 | 15 | 2 | Valor do ICMS ST retido |

245 N23 vICMSST Valor do ICMS ST E N10 N 1-1 15 2 Valor do ICMS ST retido

244 N22 pICMSST Alíquota do imposto do ICMS ST E N10 N 1-1 5 2

Nota Técnica 2008/02

(http://www.fazenda.sp.gov.br/email/default2.asp) referente à “Portaria CAT 104/07”.

Nota Fiscal Eletrônica
