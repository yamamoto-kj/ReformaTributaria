# NT-004--SE-CGNFSe---Novo-Layout---RTC-v1.1

> Conversão automática do PDF original `NT-004--SE-CGNFSe---Novo-Layout---RTC-v1.1.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Na conversão, linhas de tabela se partiram ou células se juntaram (páginas 7 a 11 e 13): a linha com o código pode trazer só o começo da regra, e a exceção, a condição ou o valor fica nas linhas de baixo, sem o código. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

> **Texto riscado sem marca.** O que o PDF risca foi retirado e não vale. Na conversão, parte desse texto ficou sem a marca ~~assim~~ (páginas 2, 7, 8, 9 e 12) e parece vigente. Confira na linha "Riscado no original", no fim da página: ela traz o que o PDF risca ali. Na dúvida, vale o PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->

Projeto Reforma Tributária do Consumo –

Adequações NFS-e

Nota Técnica Nº 004 – Versão 1.1

19 de agosto de 2025

Secretaria-Executiva do Comitê Gestor da Nota Fiscal de Serviço Eletrônica

de Padrão Nacional (SE/CGNFS-e)


<!-- página 2 -->

Sumário

1. Introdução ................................................................................................................................................. 3

2. Layout NFS-e: Novos Grupos no Contexto da EC nº 132/2023 .................................................................. 4

2.1 Novos Grupos na DPS da NFS-e ........................................................................................................ 6

2.1.1 Grupo de Informações Relativas ao Destinatário ........................................................................ 7

2.1.2 (REMOVIDO)~~Grupo de Informações Relativas ao Adquirente~~ ................................................... 8

2.1.2 Grupo de Informações de Operações Relacionadas a Bens Imóveis, Exceto Obras .................... 9

2.1.3 Grupo de Informações Relativas ao Serviço Prestado para IBS e CBS ....................................... 10

2.2 Novos Grupos na NFS-e .................................................................................................................. 12

2.2.1 Grupo de Informações Comuns Relativas ao IBS e à CBS .......................................................... 12

2.2.2 Grupo de Informações de Valores Brutos Relativos ao IBS e à CBS ........................................... 12

2.2.3 Grupos Totalizadores ................................................................................................................. 13

2.2.3.1 Grupo de Informações Relativas às Totalizações do IBS ........................................................ 14

2.2.3.2 Grupo de Informações Relativas às Totalizações da CBS ....................................................... 15

2

> **Riscado no original (texto retirado nesta versão):** 2.1.2 · Grupo de Informações Relativas ao Adquirente

<!-- página 3 -->

1. Introdução

Este documento contempla a quarta versão dos novos agrupamentos e campos opcionais do

layout da Nota Fiscal de Serviço eletrônica – NFS-e padrão nacional relacionados à tributação do

Imposto sobre Bens e Serviços – IBS e da Contribuição sobre Bens e Serviços – CBS incidentes nas

operações de serviços, em atendimento às alterações previstas na Emenda Constitucional nº 132 de,

20 de dezembro de 2023, que deu ensejo à Reforma Tributária do Consumo – RTC. Importante

observar que esta nota técnica substitui as versões anteriores.

Os novos agrupamentos de campos foram inseridos a partir do layout atual da NFS-e, presente

no documento “AnexoIV-LeiautesRN_ADN-SNNFSe_V1.00.02-Produção.xlsx”, aba “LEIAUTE

NFS-e ADN” que consta na sessão de documentação técnica no Portal da NFS-e:

https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica.

Importante esclarecer que o conjunto de campos apresentados neste documento é uma quarta

versão, resultado de estudos técnicos realizados tomando como base o texto da Lei Complementar –

LC nº 214, de 16 de janeiro de 2025, e sua divulgação objetiva dar transparência aos Estados, aos

Municípios, às empresas prestadoras de serviço e de Tecnologia da Informação – TI e contribuintes

para que possam se familiarizar com o novo padrão que deverá vigorar a partir de janeiro de 2026.

Os estudos técnicos permanecem e novas versões deverão ser publicadas nas próximas semanas com

atualizações do layout proposto.

Para melhor compreensão dos agrupamentos que serão apresentados no próximo tópico desta

Nota Técnica, a seguir é apresentada a modelagem do processo de emissão da NFS-e. O emissor

(prestador de serviços) preenche a Declaração de Prestação de Serviço (DPS) que será enviada à

“Sefin Nacional”, responsável pela validação das informações, cálculo dos tributos e autorização da

NFS-e. Caso as informações atendam aos requisitos, será gerada a NFS-e em formato XML com o

destaque dos tributos devidos e que poderá ser acessada pelo emissor e demais envolvidos na

operação. É importante observar que a DPS é assinada e encapsulada no interior da nota gerada e que,

dessa forma, há dois grupos de informações apresentados neste documento: um relativo à DPS com

campos que serão informados pelo contribuinte e outro que, a partir dessas informações, terá campos

calculados pela plataforma.

3


<!-- página 4 -->

<!-- figura a5786323155c -->

> **[Figura, página 4, descrita em texto a partir da imagem]**
>
> Fluxo: Emissão da NFS-e a partir da DPS
>
> Participantes: Emissor e "Sefin Nacional".
>
> 1. Emissor: preenche e envia a DPS.
> 2. "Sefin Nacional": validação; emite a NFS-e.
> 3. Emissor: recebe a NFS-e.
>
> Composição (embaixo): Declaração de Prestação de Serviço (DPS) **+** Tributos devidos (ISS, IBS, CBS...), chave da nota etc **=** NFS-e, que contém os tributos devidos (ISS, IBS, CBS...), chave da nota etc e a DPS.

Junto a esta nota técnica, foram também publicados dois anexos na seção de documentação

técnica do portal da NFS-e (https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica):

• AnexoVI-LeiautesRN_RTC_IBSCBS-V1.01.01.xlsx Composto por três tabelas, este anexo possui o layout da NFS-e com os novos grupos referentes ao IBS e à CBS (“Leiaute DPS_NFS-e - RT”) e as primeiras regras de negócio do grupo “IBSCBS” da DPS (“RN DPS - RTC_IBSCBS”) e da NFS-e (“RN NFS-e - RTC_IBSCBS”); • AnexoVII-IndOp_IBSCBS_V1.00.00-.xlsx Composto por uma tabela com os códigos indicadores da operação que serão referenciados no campo “cIndOp” da DPS. A tabela foi baseada no art. 11 da Lei Complementar – LC Nº 214, de 16 de janeiro de 2025.

2. Layout NFS-e: Novos Grupos no Contexto da EC nº 132/2023

Para melhor compreensão das informações disponibilizadas nos layouts dispostos

neste tópico, segue um breve glossário.

• CAMINHO NO XML

O XML (Extensible Markup Language) é uma linguagem de marcação utilizada para

estruturar e armazenar dados em um formato legível por máquina que obedece aos

layouts dispostos neste documento e que possui regras a serem seguidas, em uma

sequência pré-definida e ordenada. Esta coluna informa o path, ou caminho, ordenado

em que as informações devem ser dispostas na formatação do XML.

• CAMPO

Nome do campo/informação que deve constar no XML.

4


<!-- página 5 -->

• ELE

Elemento ou valor do campo que deve ser informado. Pode ser dos tipos:

o ID: Campo identificador do documento;

o E: Element (Elemento), atributo deve ser informado no campo;

o G: Group (Grupo), tag que identifica um grupo de informações que será

formado por elements (E), choice elements (CE) ou outros grupos;

o CG: Choice Group (Grupo de Escolha), tag que identifica um grupo que deverá

ser informado a depender da escolha do emitente;

o CE: Choice Element (Elemento de Escolha), elemento de uma lista pré-

determinada, a ser preenchida pelo emitente.

• TIPO

Tipo do campo que deve ser informado para a tag específica. Pode ser dos tipos:

o N: Numérico;

o C: Caractere;

o D: Data.

Nas tags G ou CG (Group ou Choice Group), como são apenas informações de

agrupamento de campos, não há um tipo relacionado.

• OCOR.

Quantidade de ocorrências possíveis para o campo/tag.

Por exemplo:

o 0-1: A informação não é obrigatória e, caso seja informada, só será possível de

ser informada uma única vez no documento;

o 1-1: Informação obrigatória e que deverá ser informada apenas uma vez no

documento;

o 1-60: Informação obrigatória que deverá ser informada até, no máximo, 60

vezes no documento.

• TAM.

Tamanho da informação para o campo/tag.

5


<!-- página 6 -->

Por exemplo:

o 14: Campo de tamanho fixo com 14 caracteres ou números;

o 1-150: Campo de tamanho variável, podendo possuir de 1 a 150 caracteres ou

números;

o 1-3V2: Campo de tamanho variável, podendo possuir de 1 a 3 números mais duas

casas decimais.

Nas tags G ou CG (Group ou Choice Group), como são apenas informações de

agrupamento de campos, não há um tamanho relacionado.

• DESCRIÇÃO

Descrição sucinta do que representa cada campo e como deve ser preenchido.

2.1 Novos Grupos na DPS da NFS-e

Na DPS, foi criado o grupo IBSCBS (caminho NFSe/infNFSe/DPS/infDPS/). Neste grupo

serão dispostos todos os subgrupos e informações relativas aos novos tributos: IBS e CBS; e que

deverão ser informados pelo contribuinte na emissão. Importante observar que os campos/tags/células

listados abaixo em laranja se referem a campos que foram modificados em relação à versão anterior,

publicada na Nota Técnica SE/CGNFS-e nº 003, de 04 de julho de 2025.

| CAMPO | ELE | TIPO | OCOR. | TAM. |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| IBSCBS | G | - | 1-1 | - |  | Grupo de informações declaradas pelo emitente |
|  |  |  |  |  |  | referentes ao IBS e à CBS |
| finNFSe | E | N | 1-1 | 1 |  |  |
| indFinal | E | N | 1-1 | 1 |  |  |
| cIndOp | E | N | 1-1 | 6 |  |  |
| tpOper | E | N | 0-1 | 1 |  | Tipo de Operação com Entes Governanementais ou outros |
|  |  |  |  |  |  | serviços sobre bens imóveis: |
|  |  |  |  |  |  | 1 – Fornecimento com pagamento posterior; |
|  |  |  |  |  |  | 2 - Recebimento do pagamento com fornecimento já realizado; |
|  |  |  |  |  |  | 3 – Fornecimento com pagamento já realizado; |
|  |  |  |  |  |  | 4 – Recebimento do pagamento com fornecimento posterior; |
|  |  |  |  |  |  | 5 – Fornecimento e recebimento do pagamento concomitantes. |
| gRefNFSe | G | - | 0-1 | - |  |  |
| refNFSe | E | C | 1-99 | 50 |  |  |
| tpEnteGov | E | N | 0-1 | 1 |  | Tipo de ente governamental |
|  |  |  |  |  |  | Para administração pública direta e suas autarquias e |
|  |  |  |  |  |  | fundações: |

CAMINHO NO XML DESCRIÇÃO

NFSe/infNFSe/DPS/infDPS/

Indicador da finalidade da emissão de NFS-e

NFSe/infNFSe/DPS/infDPS/IBSCBS/

0 = NFS-e regular ~~1 = NFS-e de crédito~~ ~~2 = NFS-e de débito~~

Indica operação de uso ou consumo pessoal.

NFSe/infNFSe/DPS/infDPS/IBSCBS/

0=Não 1=Sim

NFSe/infNFSe/DPS/infDPS/IBSCBS/ Código indicador da operação de fornecimento, conforme tabela

“código indicador de operação”

NFSe/infNFSe/DPS/infDPS/IBSCBS/

NFSe/infNFSe/DPS/infDPS/IBSCBS/ Grupo de NFS-e referenciadas.

NFSe/infNFSe/DPS/infDPS/IBSCBS/gRefNFSe/ Chave da NFS-e referenciada.

NFSe/infNFSe/DPS/infDPS/IBSCBS/

6

> **Riscado no original (texto retirado nesta versão):** 1 = NFS-e de crédito · 2 = NFS-e de débito

<!-- página 7 -->

|  |  |  |  |  |  | 1 = União |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  | 2 = Estado |
|  |  |  |  |  |  | 3 = Distrito Federal |
|  |  |  |  |  |  | 4 = Município |
|  |  |  |  |  |  | ~~9 = Outro~~ |
| ~~xTpEnteGov~~ | E | C | 0-1 | 100 |  |  |
|  |  |  |  |  |  | ~~Se tpEnteGov informado for igual a 9 = outro, este campo deve~~ |
|  |  |  |  |  |  | ~~informar qual a descrição do ente. Exemplo: "Comitê Gestor do~~ |
|  |  |  |  |  |  | IBS". |
| ~~indPessoas~~ indDest | E | N | 1-1 | 1 |  | A respeito do Destinatário dos serviços: |
|  |  |  |  |  |  | 0 – o destinatário é o próprio tomador/adquirente identificado |
|  |  |  |  |  |  | na NFS-e (tomador=adquirente=destinatário); |
|  |  |  |  |  |  | 1 – o destinatário não é o próprio adquirente, podendo ser |
|  |  |  |  |  |  | outra pessoa, física ou jurídica (ou equiparada), ou um |
|  |  |  |  |  |  | estabelecimento diferente do indicado como tomador |
|  |  |  |  |  |  | (tomador=adquirente≠destinatário); |
|  |  |  |  |  |  | ~~2 - O adquirente e o destinatário são a mesma pessoa, mas~~ |
|  |  |  |  |  |  | ~~diferente do tomador de serviços; (tomador ≠ adquirente =~~ |
|  |  |  |  |  |  | ~~destinatário)~~ |
|  |  |  |  |  |  | ~~3 - O tomador e o destinatário são a mesma pessoa, diferente~~ |
|  |  |  |  |  |  | ~~do adquirente; (tomador = destinatário ≠ adquirente)~~ |
|  |  |  |  |  |  | ~~4 - O tomador, o adquirente e o destinatário são pessoas~~ |
|  |  |  |  |  |  | ~~distintas que devem ser identificadas. (tomador ≠ adquirente ≠~~ |
|  |  |  |  |  |  | ~~destinatário)~~ |

~~NFSe/infNFSe/DPS/infDPS/IBSCBS/~~

NFSe/infNFSe/DPS/infDPS/IBSCBS/

Algumas observações importantes acerca dos campos acima:

1. O campo “cIndOp” se refere à tabela de indicador da operação publicada no ANEXO

AnexoVII-IndOp_IBSCBS_V1.00.00-.xlsx;

2. As notas de ajuste, de crédito e de débito, estão em processo de estudos e atualizações

serão publicadas nas próximas notas técnicas. Portanto, a menção a essas notas de ajuste

na descrição do campo “finNFSe” tem, por enquanto, o único objetivo de esclarecer a

necessidade da criação desse campo.

2.1.1 Grupo de Informações Relativas ao Destinatário

| CAMINHO NO XML | CAMPO | ELE | TIPO | OCOR. | TAM. | DESCRIÇÃO |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/ | dest | G | - | 0-1 | - | Grupo de informações relativas ao Destinatário |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/ | CNPJ | CE | N | 1-1 | 14 | Número da inscrição no Cadastro Nacional de Pessoa Jurídica (CNPJ) do destinatário de serviço |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/ | CPF | CE | N | 1-1 | 11 | Número da inscrição no Cadastro Nacional de Pessoa Física (CPF) do destinatário do serviço |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/ | NIF | CE | C | 1-1 | 40 | Número de identificação fiscal fornecido por órgão de administração tributária no exterior |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/ | cNaoNIF | CE | N | 1-1 | 1 |  | Motivo para não informação do NIF: |  |
|  |  |  |  |  |  |  | 0 - Não informado na nota de origem; |  |
|  |  |  |  |  |  |  | 1 - Dispensado do NIF; |  |
|  |  |  |  |  |  |  | 2 - Não exigência do NIF; |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/ | xNome | E | C | 1-1 | 150 | Nome / Nome Empresarial do destinatário |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/ | end | G | - | 0-1 | - |  | Grupo de informações do endereço do destinatário |  |
|  |  |  |  |  |  |  | do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/ | endNac | CG | - | 1-1 | - | Grupo de informações do endereço nacional. |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/endNac/ | cMun | E | N | 1-1 | 7 |  | Código do município do endereço do destinatário do |  |
|  |  |  |  |  |  |  | serviço. |  |
|  |  |  |  |  |  |  | (Tabela do IBGE) |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/endNac/ | CEP | E | C | 1-1 | 8 |  | Código numérico do Endereçamento Postal nacional |  |
|  |  |  |  |  |  |  | (CEP) |  |
|  |  |  |  |  |  |  | do endereço do destinatário do serviço. |  |

7

> **Riscado no original (texto retirado nesta versão):** 9 = Outro · NFSe/infNFSe/DPS/infDPS/IBSCBS/ · xTpEnteGov · E · C · 0-1 · 100 · Se tpEnteGov informado for igual a 9 = outro, este campo deve · informar qual a descrição do ente. Exemplo: "Comitê Gestor do · IBS". · indPessoas · 2 - O adquirente e o destinatário são a mesma pessoa, mas · diferente do tomador de serviços; (tomador ≠ adquirente = · destinatário) · 3 - O tomador e o destinatário são a mesma pessoa, diferente · do adquirente; (tomador = destinatário ≠ adquirente) · 4 - O tomador, o adquirente e o destinatário são pessoas · distintas que devem ser identificadas. (tomador ≠ adquirente ≠ · destinatário)

<!-- página 8 -->

| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/ | endExt | CG | - | 1-1 | - | Grupo de informações do endereço no exterior. |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/endExt/ | cPais | E | C | 1-1 | 2 | Código do país do endereço do destinatário do serviço. (Tabela de Países ISO) |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/endExt/ | cEndPost | E | C | 1-1 | 1-11 | Código alfanumérico do Endereçamento Postal no exterior do destinatário do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/endExt/ | xCidade | E | C | 1-1 | 1-60 | Nome da cidade no exterior do destinatário do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/endExt/ | xEstProvReg | E | C | 1-1 | 1-60 | Estado, província ou região da cidade no exterior do destinatário do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/ | xLgr | E | C | 1-1 | 1- 255 | Tipo e nome do logradouro do endereço do destinatário do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/ | nro | E | C | 1-1 | 1-60 | Número no logradouro do endereço do destinatário do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/ | xCpl | E | C | 0-1 | 1- 156 | Complemento do endereço do destinatário do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/end/ | xBairro | E | C | 1-1 | 1-60 | Bairro do endereço do destinatário do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/ | fone | E | N | 0-1 | 6-20 | Número do telefone do destinatário. (Preencher com o Código DDD + número do telefone. Nas operações com exterior é permitido informar o código do país + código da localidade + número do telefone) |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/dest/ | email | E | C | 0-1 | 1-80 | E-mail do destinatário. |  |

2.1.2 (REMOVIDO) ~~Grupo de Informações Relativas ao Adquirente~~

Para o padrão da NFS-e nacional, o Tomador de Serviços (conceito da Lei Complementar nº 116, de 31 de julho de 2003) e o Adquirente (conceito da Lei Complementar nº 214, de 16 de janeiro de 2025) são identificados como a mesma pessoa, pois é quem:

a) se obriga ao pagamento ou outra forma de contraprestação pelo fornecimento; ou;

b) nos casos de pagamento ou de qualquer outra forma de contraprestação por conta e ordem ou em nome de terceiros, aquele por conta de quem ou em nome de quem decorre a obrigação de pagamento ou de qualquer outra forma de contraprestação pelo fornecimento do bem ou do serviço.

Dessa forma, o grupo “adq” em “NFSe/infNFSe/DPS/infDPS/IBSCBS/” foi suprimido do layout nesta Nota Técnica, uma vez que o Adquirente já está sendo identificado no grupo “toma” em “NFSe/infNFSe/DPS/infDPS/”.

O Tomador/Adquirente pode ser também o próprio destinatário. O Destinatário é a pessoa a quem é fornecido o bem ou o serviço.

| ~~CAMINHO NO XML~~ | CAMPO | ELE | TIPO | OCOR. | TAM. | ~~DESCRIÇÃO~~ |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/ | adq | G | - | 0-1 | - | ~~Grupo de informações relativas ao Adquirente~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/~~ | CNPJ | CE | N | 1-1 | 14 | ~~Número da inscrição no Cadastro Nacional de Pessoa~~ ~~Jurídica (CNPJ) do adquirente de serviço~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/~~ | CPF | CE | N | 1-1 | 11 | ~~Número da inscrição no Cadastro de Pessoa Física~~ ~~(CPF) do adquirente do serviço~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/~~ | NIF | CE | C | 1-1 | 40 | ~~Número de identificação fiscal fornecido por órgão de~~ ~~administração tributária no exterior~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/~~ | cNaoNIF | CE | N | 1-1 | 1 | ~~Motivo para não informação do NIF:~~ |  |
|  |  |  |  |  |  | ~~0 - Não informado na nota de origem;~~ |  |
|  |  |  |  |  |  | ~~1 - Dispensado do NIF;~~ |  |
|  |  |  |  |  |  | ~~2 - Não exigência do NIF;~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/~~ | CAEPF | E | N | 0-1 | 14 | ~~Número do Cadastro de Atividade Econômica da~~ ~~Pessoa Física (CAEPF) do adquirente do serviço.~~ |  |

8

> **Riscado no original (texto retirado nesta versão):** 2.1.2 · Grupo de Informações Relativas ao Adquirente · CAMINHO NO XML · CAMPO · ELE · TIPO · OCOR. · TAM. · DESCRIÇÃO · NFSe/infNFSe/DPS/infDPS/IBSCBS/ · adq · G · 0-1 · Grupo de informações relativas ao Adquirente · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ · CNPJ · CE · N · 1-1 · 14 · Número da inscrição no Cadastro Nacional de Pessoa · Jurídica (CNPJ) do adquirente de serviço · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ · CPF · CE · N · 1-1 · 11 · Número da inscrição no Cadastro de Pessoa Física · (CPF) do adquirente do serviço · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ · NIF · CE · C · 1-1 · 40 · Número de identificação fiscal fornecido por órgão de · administração tributária no exterior · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ · cNaoNIF · CE · N · 1-1 · 1 · Motivo para não informação do NIF: · 0 - Não informado na nota de origem; · 1 - Dispensado do NIF; · 2 - Não exigência do NIF; · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ · CAEPF · E · N · 0-1 · 14 · Número do Cadastro de Atividade Econômica da · Pessoa Física (CAEPF) do adquirente do serviço.

<!-- página 9 -->

| NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ | xNome | E | C | 1-1 | 150 |  | ~~Nome / Nome Empresarial do adquirente~~ |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ | end | G | - | 0-1 | - |  |  |  |
|  |  |  |  |  |  |  | ~~Grupo de informações do endereço do adquirente do~~ |  |
|  |  |  |  |  |  |  | ~~serviço.~~ |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ | endNac | CG | - | 1-1 | - |  | ~~Grupo de informações do endereço nacional.~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endNac/~~ | cMun | E | N | 1-1 | 7 |  | ~~Código do município do endereço do adquirente do~~ |  |
|  |  |  |  |  |  |  | ~~serviço.~~ |  |
|  |  |  |  |  |  |  | ~~(Tabela do IBGE)~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endNac/~~ | CEP | E | C | 1-1 | 8 |  | ~~Código numérico do Endereçamento Postal nacional~~ |  |
|  |  |  |  |  |  |  | (CEP) |  |
|  |  |  |  |  |  |  | do endereço do adquirente do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ | endExt | CG | - | 1-1 | - |  | ~~Grupo de informações do endereço no exterior.~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endExt/~~ | cPais | E | C | 1-1 | 2 |  | ~~Código do país do endereço do adquirente do~~ |  |
|  |  |  |  |  |  |  | ~~serviço.~~ |  |
|  |  |  |  |  |  |  | ~~(Tabela de Países ISO)~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endExt/~~ | ~~cEndPost~~ | E | C | 1-1 | 1-11 |  | ~~Código alfanumérico do Endereçamento Postal no~~ |  |
|  |  |  |  |  |  |  | ~~exterior do adquirente do serviço.~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endExt/~~ | xCidade | E | C | 1-1 | 1-60 |  | ~~Nome da cidade no exterior do adquirente do~~ |  |
|  |  |  |  |  |  |  | ~~serviço.~~ |  |
| ~~NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endExt/~~ | ~~xEstProvReg~~ | E | C | 1-1 | 1-60 |  |  |  |
|  |  |  |  |  |  |  | ~~Estado, província ou região da cidade no exterior do~~ |  |
|  |  |  |  |  |  |  | adquirente do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ | xLgr | E | C | 1-1 | 1- |  | ~~Tipo e nome do logradouro do endereço do~~ |  |
|  |  |  |  |  | 255 |  | adquirente do serviço. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ | nro | E | C | 1-1 | 1-60 |  |  |  |
|  |  |  |  |  |  |  | ~~Número no logradouro do endereço do adquirente do~~ |  |
|  |  |  |  |  |  |  | ~~serviço.~~ |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ | xCpl | E | C | 0-1 | 1- |  | ~~Complemento do endereço do adquirente do serviço.~~ |  |
|  |  |  |  |  | 156 |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ | xBairro | E | C | 1-1 | 1-60 |  | ~~Bairro do endereço do adquirente do serviço.~~ |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ | fone | E | N | 0-1 | 6-20 |  | ~~Número do telefone do adquirente do serviço.~~ |  |
|  |  |  |  |  |  |  | ~~(Preencher com o Código DDD + número do~~ |  |
|  |  |  |  |  |  |  | ~~telefone. Nas operações com exterior é permitido~~ |  |
|  |  |  |  |  |  |  | ~~informar o código do país + código da localidade +~~ |  |
|  |  |  |  |  |  |  | ~~número do telefone)~~ |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ | email | E | C | 0-1 | 1-80 |  | ~~E-mail do adquirente.~~ |  |

2.1.2 Grupo de Informações de Operações Relacionadas a Bens Imóveis, Exceto Obras

|  |  | CAMPO | ELE | TIPO | OCOR. | TAM. | DESCRIÇÃO |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | CAMINHO NO XML |  |  |  |  |  |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/ |  | imovel | G | - | 0-1 | - |  | Grupo de informações de operações |  |
|  |  |  |  |  |  |  |  | relacionadas a bens imóveis, exceto obras. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/ |  | inscImobFisc | E | C | 0-1 | 1-30 | Inscrição imobiliária fiscal (código fornecido pela prefeitura para a identificação da obra ou para fins de recolhimento do IPTU) |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/ |  | cCIB | CE | C | 1-1 | 8 | Código do Cadastro Imobiliário Brasileiro - CIB |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/ |  | end | CG | - | 1-1 | - | Grupo de informações do endereço do imóvel. |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/end/ |  | CEP | CE | C | 1-1 | 8 | Código de Endereçamento Postal numérico do endereço nacional do imóvel. |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/end/ |  | endExt | CG | - | 1-1 | - |  | Grupo de informações descritivas do endereço do |  |
|  |  |  |  |  |  |  |  | imóvel no exterior. |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/end/endExt/ |  | cEndPost | E | C | 1-1 | 1-11 | Código de Endereçamento Postal alfanumérico do endereço do imóvel no exterior. |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/end/endExt/ |  | xCidade | E | C | 1-1 | 1-60 | Nome da cidade no exterior, local do imóvel. |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/end/endExt/ |  | xEstProvReg | E | C | 1-1 | 1-60 | Estado, província ou região da cidade no exterior, local do imóvel. |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/end/ |  | xLgr | E | C | 1-1 | 1- 255 | Tipo e nome do logradouro do endereço do imóvel. |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/end/ |  | nro | E | C | 1-1 | 1-60 | Número no logradouro do endereço do imóvel. |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/end/ |  | xCpl | E | C | 0-1 | 1- 156 | Complemento do endereço do imóvel. |  |  |

9

> **Riscado no original (texto retirado nesta versão):** NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ · xNome · E · C · 1-1 · 150 · Nome / Nome Empresarial do adquirente · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ · end · G · 0-1 · Grupo de informações do endereço do adquirente do · serviço. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ · endNac · CG · 1-1 · Grupo de informações do endereço nacional. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endNac/ · cMun · E · N · 1-1 · 7 · Código do município do endereço do adquirente do · serviço. · (Tabela do IBGE) · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endNac/ · CEP · E · C · 1-1 · 8 · Código numérico do Endereçamento Postal nacional · (CEP) · do endereço do adquirente do serviço. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ · endExt · CG · 1-1 · Grupo de informações do endereço no exterior. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endExt/ · cPais · E · C · 1-1 · 2 · Código do país do endereço do adquirente do · serviço. · (Tabela de Países ISO) · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endExt/ · cEndPost · E · C · 1-1 · 1-11 · Código alfanumérico do Endereçamento Postal no · exterior do adquirente do serviço. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endExt/ · xCidade · E · C · 1-1 · 1-60 · Nome da cidade no exterior do adquirente do · serviço. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/endExt/ · xEstProvReg · E · C · 1-1 · 1-60 · Estado, província ou região da cidade no exterior do · adquirente do serviço. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ · xLgr · E · C · 1-1 · 1- · 255 · Tipo e nome do logradouro do endereço do · adquirente do serviço. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ · nro · E · C · 1-1 · 1-60 · Número no logradouro do endereço do adquirente do · serviço. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ · xCpl · E · C · 0-1 · 1- · 156 · Complemento do endereço do adquirente do serviço. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/end/ · xBairro · E · C · 1-1 · 1-60 · Bairro do endereço do adquirente do serviço. · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ · fone · E · N · 0-1 · 6-20 · Número do telefone do adquirente do serviço. · (Preencher com o Código DDD + número do · telefone. Nas operações com exterior é permitido · informar o código do país + código da localidade + · número do telefone) · NFSe/infNFSe/DPS/infDPS/IBSCBS/adq/ · email · E · C · 0-1 · 1-80 · E-mail do adquirente.

<!-- página 10 -->

| NFSe/infNFSe/DPS/infDPS/IBSCBS/imovel/end/ | xBairro | E | C | 1-1 | 1-60 | Bairro do endereço do imóvel. |
| --- | --- | --- | --- | --- | --- | --- |

Observação importante acerca dos campos acima:

1. O grupo “obra” em “NFSe/infNFSe/DPS/infDPS/serv” deverá ser utilizado quando se

tratar de um serviço de obra.

2.1.3 Grupo de Informações Relativas ao Serviço Prestado para IBS e CBS

|  |  |  | CAMPO | ELE | TIPO |  | OCO |  | TAM. | DESCRIÇÃO |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | CAMINHO NO XML |  |  |  |  |  | R. |  |  |  |  |
|  | NFSe/infNFSe/DPS/infDPS/ |  | valores | G | - | 1-1 |  |  | - |  | Grupo de informações relativas aos valores do |
|  | IBSCBS/ |  |  |  |  |  |  |  |  |  | serviço prestado para IBS e CBS |
| NFSe/infNFSe/DPS/infDPS/ IBSCBS/valores/ |  |  | gReeRepRes | G | - | 0-1 |  |  | - |  | Grupo de informações relativas a valores |
|  |  |  |  |  |  |  |  |  |  |  | incluídos neste documento e recebidos por |
|  |  |  |  |  |  |  |  |  |  |  | motivo de estarem relacionadas a operações de |
|  |  |  |  |  |  |  |  |  |  |  | terceiros, objeto de reembolso, repasse ou |
|  |  |  |  |  |  |  |  |  |  |  | ressarcimento pelo recebedor, já tributados e |
|  |  |  |  |  |  |  |  |  |  |  | aqui referenciados |
| NFSe/infNFSe/DPS/infDPS/ IBSCBS/valores/gReeRepRe s/ |  |  | documentos | G | - | 1- 100 0 |  |  | - |  | Grupo relativo aos documentos referenciados |
|  |  |  |  |  |  |  |  |  |  |  | nos casos de reembolso, repasse e |
|  |  |  |  |  |  |  |  |  |  |  | ressarcimento que serão considerados na base |
|  |  |  |  |  |  |  |  |  |  |  | de cálculo do ISSQN, do IBS e da CBS. |
|  | NFSe/infNFSe/DPS/infDPS/ |  | dFeNacional | CG | - | 1-1 |  |  | - |  | Grupo de informações de documentos fiscais |
|  | IBSCBS/valores/gReeRepRe |  |  |  |  |  |  |  |  |  | eletrônicos que se encontram no repositório |
|  | s/documentos/ |  |  |  |  |  |  |  |  |  | nacional. |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/dFeNacional/ |  |  | tipoChaveDFe | E | N | 1-1 |  |  | 1 |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/dFeNacional/ |  |  | xTipoChaveDFe | E | C | 0-1 |  |  | 255 |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/dFeNacional/ |  |  | chaveDFe | E | C | 1-1 |  |  | 1-50 |  |  |
|  | NFSe/infNFSe/DPS/infDPS/ |  | docFiscalOutro | CG | - | 1-1 |  |  | - |  | Grupo de informações de documento fiscais, |
|  | IBSCBS/valores/gReeRepRe |  |  |  |  |  |  |  |  |  | eletrônicos ou não, que não se encontram no |
|  | s/documentos/ |  |  |  |  |  |  |  |  |  | repositório nacional. |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/docFiscalOutro/ |  |  | cMunDocFiscal | E | N | 1-1 |  |  | 7 |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/docFiscalOutro/ |  |  | nDocFiscal | E | C | 1-1 |  |  | 1- 255 |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/docFiscalOutro/ |  |  | xDocFiscal | E | C | 1-1 |  |  | 1- 255 |  |  |
|  | NFSe/infNFSe/DPS/infDPS/ |  | docOutro | CG | - | 1-1 |  |  | - | Grupo de informações de documento não fiscal. |  |
|  | IBSCBS/valores/gReeRepRe |  |  |  |  |  |  |  |  |  |  |
|  | s/documentos/ |  |  |  |  |  |  |  |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/docOutro/ |  |  | nDoc | E | C | 1-1 |  |  | 1- 255 |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/docOutro/ |  |  | xDoc | E | C | 1-1 |  |  | 1- 255 |  |  |
|  | NFSe/infNFSe/DPS/infDPS/ |  | fornec | G | - | 0-1 |  |  | - | Grupo de informações do fornecedor do documento referenciado |  |
|  | IBSCBS/valores/gReeRepRe |  |  |  |  |  |  |  |  |  |  |
|  | s/documentos/ |  |  |  |  |  |  |  |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/fornec/ |  |  | CNPJ | CE | N | 1-1 |  |  | 14 |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/fornec/ |  |  | CPF | CE | N | 1-1 |  |  | 11 |  |  |

Documento fiscal a que se refere a chaveDfe que seja

um dos documentos do Repositório Nacional:

1 = NFS-e 2 = NF-e 3 = CT-e 9 = Outro

Descrição da DF-e a que se refere a chaveDfe que

seja um dos documentos do Repositório Nacional. Deve ser preenchido apenas quando tipoChaveDFe =

9 (Outro).

Chave do Documento Fiscal eletrônico do repositório

nacional referenciado para os casos de operações já

tributadas.

Código do município emissor do documento fiscal que

não se encontra no repositório nacional

Número do documento fiscal que não se encontra no

repositório nacional

Descrição do documento fiscal

Número do documento não fiscal.

Descrição do documento não fiscal.

Número da inscrição federal (CNPJ) do fornecedor.

Número da inscrição federal (CPF) do fornecedor.

10


<!-- página 11 -->

| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/fornec/ |  |  | NIF | CE | C | 1-1 | 40 |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/fornec/ |  |  | cNaoNIF | CE | N | 1-1 | 1 |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/fornec/ |  |  | xNome | E | C | 1-1 | 1- 150 |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/ |  |  | dtEmiDoc | E | D | 1-1 | - |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/ |  |  | dtCompDoc | E | D | 1-1 | - |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/ |  |  | tpReeRepRes | E | N | 1-1 | 2 |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/ |  |  | xTpReeRepRes | E | C | 0-1 | 0- 150 |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/gReeRepRes/docume ntos/ |  |  | vlrReeRepRes | E | N | 1-1 | 1- 15V2 |  |  |  |
|  | NFSe/infNFSe/DPS/infDPS/ |  | trib | G | - | 1-1 | - |  | Grupo de informações relacionados aos tributos |  |
|  | IBSCBS/valores/ |  |  |  |  |  |  |  | IBS e CBS |  |
|  | NFSe/infNFSe/DPS/infDPS/ |  | gIBSCBS | G | - | 1-1 | - |  | Grupo de informações relacionadas ao IBS e à |  |
|  | IBSCBS/valores/trib/ |  |  |  |  |  |  |  | CBS |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/trib/gIBSCBS/ |  |  | CST | E | N | 1-1 | 3 |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/trib/gIBSCBS/ |  |  | cClassTrib | E | N | 1-1 | 6 |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/trib/gIBSCBS/ |  |  | cCredPres | E | N | 0-1 | 2 |  |  |  |
|  | NFSe/infNFSe/DPS/infDPS/ |  | gTribRegular | G | - | 0-1 | - | Grupo de informações da Tributação Regular |  |  |
|  | IBSCBSSEL/valores/trib/gIB |  |  |  |  |  |  |  |  |  |
|  | SCBS/ |  |  |  |  |  |  |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BSSEL/valores/trib/gIBSCBS/gTr ibRegular/ |  |  | CSTReg | E | N | 1-1 | 3 |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BSSEL/valores/trib/gIBSCBS/gTr ibRegular/ |  |  | cClassTribReg | E | N | 1-1 | 6 |  |  |  |
|  | NFSe/infNFSe/DPS/infDPS/ |  | gDif | G | - | 0-1 | - | Grupo de informações relacionadas ao diferimento para IBS e CBS |  |  |
|  | IBSCBS/valores/trib/gIBSC |  |  |  |  |  |  |  |  |  |
|  | BS/ |  |  |  |  |  |  |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/trib/gIBSCBS/gDif/ |  |  | pDifUF | E | N | 1-1 | 1- 3V2 |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/trib/gIBSCBS/gDif/ |  |  | pDifMun | E | N | 1-1 | 1- 3V2 |  |  |  |
| NFSe/infNFSe/DPS/infDPS/IBSC BS/valores/trib/gIBSCBS/gDif/ |  |  | pDifCBS | E | N | 1-1 | 1- 3V2 |  |  |  |

Este elemento só deverá ser preenchido para

fornecedores não residentes no Brasil.

Motivo para não informação do NIF:

0 - Não informado na nota de origem; 1 - Dispensado do NIF; 2 - Não exigência do NIF;

Nome / Razão Social do fornecedor.

Data da emissão do documento dedutível.

Ano, mês e dia (AAAA-MM-DD)

Data da competência do documento dedutível.

Ano, mês e dia (AAAA-MM-DD)

Tipo de valor incluído neste documento, recebido por

motivo de estarem relacionadas a operações de

terceiros, objeto de reembolso, repasse ou ressarcimento pelo recebedor, já tributados e aqui

referenciados

01 = Repasse de remuneração por intermediação de

imóveis a demais corretores envolvidos na operação 02 = Repasse de valores a fornecedor relativo a

fornecimento intermediado por

agência de turismo 03 = Reembolso ou ressarcimento recebido por

agência de propaganda e publicidade por valores pagos relativos a

serviços de produção externa por conta

e ordem de terceiro 04 = Reembolso ou ressarcimento recebido por

agência de propaganda e publicidade por valores pagos relativos a

serviços de mídia por conta e ordem de terceiro 99 = Outros reembolsos ou ressarcimentos

recebidos por valores pagos relativos a operações por conta e ordem de terceiro

Descrição do reembolso ou ressarcimento quando a opção é "99 – Outros reembolsos ou ressarcimentos recebidos por valores pagos relativos a operações por

conta e ordem de terceiro".

Valor monetário (total ou parcial, conforme documento informado) utilizado para não inclusão na

base de cálculo do ISS e do IBS e da CBS da NFS-e

que está sendo emitida (R$).

Código de Situação Tributária do

IBS e da CBS Código de Classificação Tributária

do IBS e da CBS Código e classificação do crédito presumido: IBS e

CBS.

Código de Situação Tributária do IBS e da CBS de tributação regular

Código da Classificação Tributária do

IBS e da CBS de tributação regular

Percentual de diferimento para o IBS estadual.

Percentual de diferimento para o IBS municipal.

Percentual de diferimento para a CBS.

11


<!-- página 12 -->

2.2 Novos Grupos na NFS-e Nos novos grupos que constam na NFS-e, fora dos limites da DPS, os campos aqui

apresentados são os que deverão ser parametrizados pelos Estados, pelos Municípios e pela

União ou aqueles que a própria plataforma, dadas as suas regras e cálculos, fornecerá de forma

automatizada a partir dos dados emitidos pelos contribuintes na DPS, listados no tópico

anterior.

De forma análoga ao novo grupo criado na DPS, aqui também foi criado o grupo IBSCBS

(caminho NFSe/infNFSe/). Neste grupo serão dispostos todos os subgrupos e informações relativas

aos novos tributos: IBS e CBS. Importante observar que os campos/tags/células listados abaixo

em amarelo se referem a campos que foram modificados em relação à versão anterior,

publicada na Nota Técnica SE/CGNFS-e nº 002, de 28 de fevereiro de 2025.

| CAMPO | ELE | TIPO | OCOR. |  |  |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  | TAM. |  |
| IBSCBS | G | - | 1-1 |  | Grupo de informações geradas pelo sistema referentes ao IBS e à CBS |
|  |  |  |  | - |  |

CAMINHO NO XML DESCRIÇÃO

NFSe/infNFSe/

2.2.1 Grupo de Informações Comuns Relativas ao IBS e à CBS

|  | CAMPO |  |  | ELE | TIPO |  |  | OCOR. |  |  | TAM. |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IBSCBS |  |  | G |  | - |  | 1-1 |  |  | - |  |  |
| cLocalidadeIncid |  |  | E |  | N |  | 1-1 |  |  | 7 |  |  |
|  | xLocalidadeIncid |  | E |  | C |  | 1-1 |  |  |  | 600 |  |
| xIndOp |  |  | E |  | C |  | 1-1 |  |  | 500 |  |  |
| xCST |  |  | E |  | C |  | 1-1 |  |  | 600 |  |  |
| ~~xCClassTrib~~ |  |  | E |  | C |  | 1-1 |  |  | 600 |  |  |
| pRedutor |  |  | E |  | C |  | 1-1 |  |  | 1-2V2 |  |  |

CAMINHO NO XML DESCRIÇÃO

NFSe/infNFSe/ Grupo de informações geradas pelo sistema referentes ao IBS e à CBS

NFSe/infNFSe/IBSCBS/ Código IBGE da localidade de incidência do IBS/CBS (local da operação).

NFSe/infNFSe/IBSCBS/ Nome da localidade de incidência do IBS/CBS.

~~NFSe/infNFSe/IBSCBS/~~ ~~Descrição do código indicador da operação de fornecimento,~~ ~~conforme tabela “código indicador de operação”~~

~~NFSe/infNFSe/IBSCBS/~~ ~~Descrição do Código de Situação Tributária do IBS/CBS.~~

~~NFSe/infNFSe/IBSCBS/~~ ~~Descrição do Código de Classificação Tributária do IBS/CBS~~

NFSe/infNFSe/IBSCBS/ Percentual de redução de aliquota em compra governamental.

2.2.2 Grupo de Informações de Valores Brutos Relativos ao IBS e à CBS

|  | CAMPO |  |  | ELE | TIPO | OCOR. |  | TAM. | DESCRIÇÃO |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| valores |  |  | G |  | - | 1-1 |  | - | Grupo de valores brutos referentes ao IBS e à |
|  |  |  |  |  |  |  |  |  | CBS |
| vBC |  |  | E |  | N | 1-1 |  | 1-15V2 |  |

CAMINHO NO XML

NFSe/infNFSe/IBSCBS/

Valor da base de cálculo (BC) do IBS/CBS antes das

reduções para cálculo do tributo bruto.

vBC = vServ - descIncond – vCalcReeRepRes – vISSQN –

NFSe/infNFSe/IBSCBS/valores/

vPIS - vCOFINS (até 2026)

ou

12

> **Riscado no original (texto retirado nesta versão):** NFSe/infNFSe/IBSCBS/ · xIndOp · E · C · 1-1 · 500 · Descrição do código indicador da operação de fornecimento, · conforme tabela “código indicador de operação” · NFSe/infNFSe/IBSCBS/ · xCST · E · C · 1-1 · 600 · Descrição do Código de Situação Tributária do IBS/CBS. · NFSe/infNFSe/IBSCBS/ · xCClassTrib · E · C · 1-1 · 600 · Descrição do Código de Classificação Tributária do IBS/CBS

<!-- página 13 -->

| vCalcReeRepRes | E | N | 0-1 | 1-15V2 |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| uf |  |  |  |  |  | Grupo de Informações relativas aos valores do |  |
|  |  |  |  |  |  | IBS Estadual |  |
| pIBSUF | E |  | 1-1 | 1-2V2 |  | Alíquota da UF para IBS da localidade de incidência |  |
|  |  | N |  |  |  | parametrizada |  |
|  |  |  |  |  |  | no sistema. |  |
| pRedAliqUF | E | N | 1-1 | 1-3V2 | Percentual de redução de alíquota estadual. |  |  |
| pAliqEfetUF | E |  | 1-1 | 1-2V2 |  |  |  |
|  |  | N |  |  |  |  |  |
| mun |  |  |  |  |  | Grupo de Informações relativas aos valores do |  |
|  |  |  |  |  |  | IBS Municipal |  |
| pIBSMun | E |  | 1-1 | 1-2V2 |  | Alíquota da UF para IBS da localidade de incidência |  |
|  |  | N |  |  |  | parametrizada |  |
|  |  |  |  |  |  | no sistema. |  |
| pRedAliqMun | E | N | 1-1 | 1-3V2 | Percentual de redução de alíquota municipal. |  |  |
| pAliqEfetMun | E |  | 1-1 | 1-2V2 |  |  |  |
|  |  | N |  |  |  |  |  |
| fed |  |  |  |  |  | Grupo de Informações relativas aos valores da |  |
|  |  |  |  |  |  | CBS |  |
| pCBS | E |  | 1-1 | 1-2V2 |  | Alíquota da UF para IBS da localidade de incidência |  |
|  |  | N |  |  |  | parametrizada |  |
|  |  |  |  |  |  | no sistema. |  |
| pRedAliqCBS | E | N | 1-1 | 1-3V2 | Percentual da redução de alíquota. |  |  |
| pAliqEfetCBS | E |  | 1-1 | 1-2V2 |  |  |  |
|  |  | N |  |  |  |  |  |

vBC = vServ - descIncond – vCalcReeRepRes – vISSQN

(até 2032)

Valor monetário (R$) total relativo ao fornecimento próprio de bens materiais ou relacionados a operações

de terceiros, objeto de reembolso, repasse ou ressarcimento pelo recebedor, já tributados e aqui referenciados e que não integram da base de cálculo

NFSe/infNFSe/IBSCBS/valores/

(BC) do ISSQN, do IBS e da CBS.

NFSe/infNFSe/IBSCBS/valores/

NFSe/infNFSe/IBSCBS/valores/uf/

NFSe/infNFSe/IBSCBS/valores/uf/

pAliqEfetUF = pIBSUF x (1 - pRedAliqUF) x (1 - pRedutor)

NFSe/infNFSe/IBSCBS/valores/uf/

Se pRedAliqUF não for informado na DPS, então

pAliqEfetUF é a própria pIBSUF.

NFSe/infNFSe/IBSCBS/valores/

NFSe/infNFSe/IBSCBS/valores/mun/

NFSe/infNFSe/IBSCBS/valores/mun/

pAliqEfetMun = pIBSMun x (1 - pRedAliqMun) x (1 -

pRedutor)

NFSe/infNFSe/IBSCBS/valores/mun/

Se pRedAliqMun não for informado na DPS, então

pAliqEfetMun é a própria pIBSMun.

NFSe/infNFSe/IBSCBS/valores/

NFSe/infNFSe/IBSCBS/valores/fed/

NFSe/infNFSe/IBSCBS/valores/fed/

pAliqEfetCBS = pCBS x (1 - pRedAliqCBS) x (1 -

pRedutor)

NFSe/infNFSe/IBSCBS/valores/fed/

Se pRedAliqCBS não for informado na DPS, então

pAliqEfetCBS é a própria pCBS.

2.2.3 Grupos Totalizadores

| CAMPO | ELE | TIPO | OCOR. | TAM. |  |
| --- | --- | --- | --- | --- | --- |
| totCIBS | G | - | 1-1 | - |  |
| vTotNF | E | N | 1-1 | 1-15V2 |  |
| gTribRegular | G | - | 0-1 | - |  |

CAMINHO NO XML DESCRIÇÃO

NFSe/infNFSe/IBSCBS/ Grupo de Totalizadores

Valor Total da NF considerando os impostos

por fora: IBS e CBS. O IBS e a CBS são por fora, por isso seus

valores devem ser adicionados ao valor

total da NF.

NFSe/infNFSe/IBSCBS/totCIBS/

vTotNF = vLiq (em 2026)

vTotNF = vLiq + vCBS + vIBSTot (a partir

de 2027)

Grupo de informações de tributação

NFSe/infNFSe/IBSCBS/totCIBS/

regular

13


<!-- página 14 -->

| pAliqEfeRegIBSUF | E | N | 1-1 | 1-2V2 |  |
| --- | --- | --- | --- | --- | --- |
| vTribRegIBSUF | E | N | 1-1 | 1-15V2 |  |
| pAliqEfeRegIBSMun | E | N | 1-1 | 1-2V2 |  |
| vTribRegIBSMun | E | N | 1-1 | 1-15V2 |  |
| pAliqEfeRegCBS | E | N | 1-1 | 1-2V2 |  |
| vTribRegCBS | E | N | 1-1 | 1-15V2 |  |
| gTribCompraGov | G |  | 0-1 | - |  |
|  |  | - |  |  |  |
| pIBSUF | E | N | 1-1 | 1-2V2 |  |
| vIBSUF | E | N | 1-1 | 1-15V2 |  |
| pIBSMun | E | N | 1-1 | 1-2V2 |  |
| vIBSMun | E | N | 1-1 | 1-15V2 |  |
| pCBS | E | N | 1-1 | 1-2V2 |  |
| vCBS | E | N | 1-1 | 1-15V2 |  |

NFSe/infNFSe/IBSCBS/totCIBS/gTribRegular/ Alíquota efetiva de tributação regular do

IBS estadual

Valor da tributação regular do IBS estadual.

NFSe/infNFSe/IBSCBS/totCIBS/gTribRegular/

vTribRegIBSUF = vBC x pAliqEfeRegIBSUF

NFSe/infNFSe/IBSCBS/totCIBS/gTribRegular/ Alíquota efetiva de tributação regular do

IBS municipal

Valor da tributação regular do IBS

municipal.

NFSe/infNFSe/IBSCBS/totCIBS/gTribRegular/

vTribRegIBSMun = vBC x

pAliqEfeRegIBSMun

NFSe/infNFSe/IBSCBS/totCIBS/gTribRegular/ Alíquota efetiva de tributação regular da

CBS

Valor da tributação regular da CBS.

NFSe/infNFSe/IBSCBS/totCIBS/gTribRegular/

vTribRegCBS = vBC x pAliqEfeRegCBS

Grupo de informações da composição do valor do IBS e da CBS em compras

NFSe/infNFSe/IBSCBS/totCIBS/

governamentais

NFSe/infNFSe/IBSCBS/totCIBS/gTribCompraGov Alíquota do IBS de competência do Estado

NFSe/infNFSe/IBSCBS/totCIBS/gTribCompraGov Valor do Tributo do IBS da UF calculado

NFSe/infNFSe/IBSCBS/totCIBS/gTribCompraGov Alíquota do IBS de competência do

Município

NFSe/infNFSe/IBSCBS/totCIBS/gTribCompraGov Valor do Tributo do IBS do Município

calculado

NFSe/infNFSe/IBSCBS/totCIBS/gTribCompraGov Alíquota da CBS

NFSe/infNFSe/IBSCBS/totCIBS/gTribCompraGov Valor do Tributo da CBS calculado

2.2.3.1 Grupo de Informações Relativas às Totalizações do IBS

| CAMPO | ELE | TIPO | OCOR. | TAM. |  |
| --- | --- | --- | --- | --- | --- |
| gIBS | G | - | 1-1 | - |  |
| vIBSTot | E | N | 1-1 | 1- 15V2 |  |
| gIBSCredPres | G | - | 0-1 | - |  |
| pCredPresIBS | E | N | 1-1 | 1- 2V2 |  |
| vCredPresIBS | E | N | 1-1 | 1- 15V2 |  |
| gIBSUFTot | G | - | 1-1 | - |  |
| vDifUF | E | N | 1-1 | 1- 15V2 |  |
| vIBSUF | E | N | 1-1 | 1- 15V2 |  |

CAMINHO NO XML DESCRIÇÃO

NFSe/infNFSe/IBSCBS/totCIBS/ Grupo de totalizadores referentes ao IBS

Valor total do IBS. vIBSTot = vIBSUF + vIBSMun

NFSe/infNFSe/IBSCBS/totCIBS/gIBS/

NFSe/infNFSe/IBSCBS/totCIBS/gIBS/ Grupo de valores referentes ao crédito presumido para IBS

NFSe/infNFSe/IBSCBS/totCIBS/gIBS/gIBSCredPres/ Alíquota do crédito presumido para o IBS

Valor do Crédito Presumido para o IBS vCredPresIBS = vBC x pCredPresIBS

NFSe/infNFSe/IBSCBS/totCIBS/gIBS/gIBSCredPres/

NFSe/infNFSe/IBSCBS/totCIBS/gIBS/ Grupo de valores referentes ao IBS Estadual

Total do Diferimento do IBS estadual. vDifUF = vIBSUF x pDifUF

NFSe/infNFSe/IBSCBS/totCIBS/gIBS/gIBSUFTot/

Total valor do IBS estadual. vIBSUF = vBC x (pIBSUF ou pAliqEfetUF)

NFSe/infNFSe/IBSCBS/totCIBS/gIBS/gIBSUFTot/

14


<!-- página 15 -->

| gIBSMunTot | G | - | 1-1 | - |
| --- | --- | --- | --- | --- |
| vDifMun | E | N | 1-1 | 1- 15V2 |
| vIBSMun | E | N | 1-1 | 1- 15V2 |

NFSe/infNFSe/IBSCBS/totCIBS/gIBS/ Grupo de valores referentes ao IBS Municipal

Total do Diferimento do IBS municipal. vDifMun = vIBSMun x pDifMun

NFSe/infNFSe/IBSCBS/totCIBS/gIBS/gIBSMunTot/

Total valor do IBS municipal. vIBSMun = vBC x (pIBSMun ou pAliqEfetMun)

NFSe/infNFSe/IBSCBS/totCIBS/gIBS/gIBSMunTot/

2.2.3.2 Grupo de Informações Relativas às Totalizações da CBS

|  | CAMPO |  |  | ELE |  |  | TIPO |  |  | OCOR. |  |  | TAM. |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gCBS |  |  | G |  |  | - |  |  | 1-1 |  |  | - |  |  |  |
| gCBSCredPres |  |  | G |  |  | - |  |  | 0-1 |  |  | - |  |  |  |
| pCredPresCBS |  |  | E |  |  | N |  |  | 1-1 |  |  | 1-2V2 |  |  |  |
| vCredPresCBS |  |  | E |  |  | N |  |  | 1-1 |  |  | 1- 15V2 |  |  |  |
| vDifCBS |  |  | E |  |  | N |  |  | 1-1 |  |  | 1- 15V2 |  |  |  |
| vCBS |  |  | E |  |  | N |  |  | 1-1 |  |  | 1- 15V2 |  |  |  |

CAMINHO NO XML DESCRIÇÃO

NFSe/infNFSe/IBSCBS/totCIBS/ Grupo de valores referentes à CBS

NFSe/infNFSe/IBSCBS/totCIBS/gCBS/ Grupo de valores referentes ao crédito presumido para CBS

NFSe/infNFSe/IBSCBS/totCIBS/gCBS/gCBSCredPres/ Alíquota do crédito presumido para a CBS

Valor do Crédito Presumido da CBS. vCredPresCBS = vBC x pCredPresCBS

NFSe/infNFSe/IBSCBS/totCIBS/gCBS/gCBSCredPres/

Total do Diferimento CBS. vDifCBS = vCBS x pDifCBS

NFSe/infNFSe/IBSCBS/totCIBS/gCBS/

Total valor da CBS da União. vCBS = vBC x (pCBS ou pAliqEfetCBS)

NFSe/infNFSe/IBSCBS/totCIBS/gCBS/

SAMUEL KRUGER Auditor-Fiscal da Receita Federal do Brasil Secretário-Executivo da Secretaria-Executiva do Comitê Gestor da Nota Fiscal de Serviço

Eletrônica de Padrão Nacional (SE/CGNFS-e)

15
