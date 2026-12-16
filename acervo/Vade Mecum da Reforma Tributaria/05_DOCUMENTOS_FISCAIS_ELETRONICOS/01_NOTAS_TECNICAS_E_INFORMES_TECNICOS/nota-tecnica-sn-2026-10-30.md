---
titulo: "Nota Técnica 2026.005 - Simples Nacional"
norma: "Nota Técnica 2026.005 - Simples Nacional"
area: "Documentos Fiscais Eletrônicos com IBS e CBS"
aplicacao_pratica: "Advocacia tributária (contencioso e consultivo), contabilidade e departamento fiscal, planejamento tributário, fisco, procuradoria e julgadores administrativos"
otimizado_para_ia: true
ementa: "Publicada NT que especifica os campos de preenchimento para os contribuintes do Simples Nacional em relação a IBS e CBS e define o evento do fisco de Tributação do Simples Nacional."
orgao: "Portal DF-e SVRS (SEFAZ-RS, autorizador nacional)"
fonte: "https://dfe-portal.svrs.rs.gov.br/CTE/DownloadArquivoEstatico/?sistema=CTE&tipoArquivo=3&nomeArquivo=CTe_Nota_Tecnica_2026_005_SN_v1.00.pdf"
versao_texto: "publicação original"
situacao: "desatualizada"
versao_vigente: "v1.01, de 02/12/2026"
versao_vigente_arquivo: "acervo/Vade Mecum da Reforma Tributaria/05_DOCUMENTOS_FISCAIS_ELETRONICOS/04_PORTAIS_OFICIAIS/CT-e/Documentos/Notas Tecnicas/CTe_Nota_Tecnica_2026_005_SN_v1.01.md"
palavras_chave:
  - documentos fiscais eletronicos
  - nf-e
  - nfs-e
  - leiaute
  - ibs
  - cbs
  - nota tecnica null 2026
---

> **Desatualizada.** A versão vigente é a v1.01, de 02/12/2026: `acervo/Vade Mecum da Reforma Tributaria/05_DOCUMENTOS_FISCAIS_ELETRONICOS/04_PORTAIS_OFICIAIS/CT-e/Documentos/Notas Tecnicas/CTe_Nota_Tecnica_2026_005_SN_v1.01.md`. Este texto fica como histórico.

# Nota Técnica 2026.005 - Simples Nacional

Projeto Conhecimento de Transporte Eletrônico Nota Técnica 2026.005 – Simples Nacional Versão 1.00 de outubro de 2026

Projeto

Conhecimento de Transporte Eletrônico – Simples Nacional NT 2026.005 v1.00

Sumário Histórico de Alterações / Cronograma ............................................................................................ 3 1

Introdução................................................................................................................................ 3

Orientações Gerais .................................................................................................................. 4 2.1 Criação do campo tpRegimeIBSCBS .................................................................................... 4 2.2. Orientação de preenchimento do grupo IBSCBS no fornecimento ....................................... 4

Novo campo no grupo de identificação do Emitente ................................................................ 5

Regras de Validação do Emitente ............................................................................................ 5

Grupo de informações da composição do valor de IBS e CBS para SN................................... 5

Regras de Validação do SN ..................................................................................................... 6

Grupo de Totais do DFe (CTe Simplificado) ............................................................................ 9

Evento de Tributação do Simples Nacional............................................................................ 10

Evento de Cancelamento da Tributação do Simples Nacional ............................................... 12

10

Regra de Validação para CTe Complementar .................................................................... 12

Projeto

Conhecimento de Transporte Eletrônico – Simples Nacional NT 2026.005 v1.00

Histórico de Alterações / Cronograma Versão 1.00

Criação de campos da tributação de IBS e da CBS no Simples Nacional

Implantação Homologação 26/10/2026

1.00

Aplicação da Regras de Validação desta NT

16/11/2026

14/12/2026

Implementação Futura

Implementação Futura

1.00

Histórico de atualizações

Evento de Tributação do SN

Implantação Produção 16/11/2026

Introdução

Esta Nota Técnica tem por objetivo disciplinar as adequações adicionais nos leiautes do CTe, necessárias à implementação das disposições decorrentes da Reforma Tributária do Consumo, regulamentada pela Lei Complementar nº 214/2025, aplicáveis às operações realizadas por contribuintes optantes pelo Simples Nacional. As alterações apresentadas visam viabilizar a apuração assistida do Simples Nacional, por meio da captura estruturada, em nível de item do documento fiscal eletrônico, das informações indispensáveis ao cálculo da Receita Bruta do Simples Nacional (RBSN) e da receita bruta acumulada nos doze meses antecedentes ao mês anterior ao do período de apuração (RBT12), bem como ao cálculo do Imposto sobre Bens e Serviços (IBS) e da Contribuição sobre Bens e Serviços (CBS) no âmbito desse regime. Para atender a esse objetivo, esta Nota Técnica estabelece a inclusão de novos campos e regras de validação destinados a identificar: • a situação cadastral e o enquadramento do contribuinte no âmbito do Simples Nacional; • a adequada classificação tributária das operações para fins de incidência do IBS e da CBS; • informações do IBS e da CBS para tributação pelo Simples Nacional. Adicionalmente, esta Nota Técnica cria o evento fiscal específico denominado “Evento de Tributação do Simples Nacional” (tpEvent = 412140). Este evento será gerado automaticamente pela Administração Tributária, com a finalidade de apoiar ações de conformidade das informações fiscais.

Projeto

Conhecimento de Transporte Eletrônico – Simples Nacional NT 2026.005 v1.00

Orientações Gerais

2.1 Criação do campo tpRegimeIBSCBS Os contribuintes do Simples Nacional (CRT = 1 ou 2) que tenham optado pelo Regime Regular do IBS/CBS devem informar: 

tpRegimeIBSCBS = 1.

Os contribuintes do Regime Normal (CRT = 3) que tenham solicitado opção pelo Simples Nacional e cujo pedido tenha sido indeferido, estando este indeferimento em discussão na esfera administrativa ou judicial, devem informar: 

tpRegimeIBSCBS = 2, se for optante pendente do Simples Nacional (CRT = 1) e não optante do regime regular do IBS e da CBS;

tpRegimeIBSCBS = 3, se for optante pendente do Simples Nacional, excesso sublimite de receita bruta (CRT = 2) e não optante do regime regular do IBS e da CBS;

tpRegimeIBSCBS = 4, se for optante pendente do Simples Nacional (vai migrar para CRT = 1 ou 2) e optante do regime regular do IBS e da CBS.

Contribuintes nessa situação serão considerados, para todos os fins, como pertencentes ao regime regular. A tag não deve ser informada para situações diversas das mencionadas acima. 2.2. Orientação de preenchimento do grupo IBSCBS no fornecimento O preenchimento das informações de tributação do IBS e da CBS serão conforme a tabela abaixo: Regime de Apuração do Emitente Simples Nacional com Regime Regular do IBS/CBS

CRT 1

tpRegimeIBSCBS Informar “1”

Como Preencher gIBSCBS (*) Informar: - gIBSUF - gIBSMun - gCBS

gTribSN Não informar

Simples Nacional, excesso sublimite de receita bruta com Regime Regular do IBS/CBS Simples Nacional sem Regime Regular do IBS/CBS

Informar “1”

Informar: - gIBSUF - gIBSMun - gCBS

Não informar

Não informar

Não informar

Informar: - gIBSSN - gCBSSN

Simples Nacional, excesso sublimite de receita bruta sem Regime Regular do IBS/CBS Contribuinte do Regime Normal com opção pendente pelo CRT=”1simples Nacional” sem regime regular do IBS e da CBS Contribuinte do Regime Normal com opção pendente pelo CRT=”2Simples Nacional, excesso sublimite de receita bruta” sem regime regular do IBS e da CBS Contribuinte do Regime Normal com opção pendente pelo Simples Nacional (CRT=1 ou 2), com regime regular do IBS e da CBS

Não informar

Informar: - gIBSUF - gIBSMun - gCBS, com alíquota zerada

Informar: - gCBSSN

Informar “2”

Informar: - gIBSUF - gIBSMun - gCBS

Informar: - gIBSSN - gCBSSN

Informar “3”

Informar: - gIBSUF - gIBSMun - gCBS

Informar: - gCBSSN

Informar “4”

Informar: - gIBSUF - gIBSMun - gCBS

Não informar

(*) informar o grupo gIBSCBS caso seja exigido pelo CST. O Simples Nacional - Microempreendedor Individual - MEI (CRT = 4) não deve informar o grupo IBSCBS.

Novo campo no grupo de identificação do Emitente

Campo

Ele

Pai

Tipo

Ocor.

Tam.

Descrição/Observação

tpRegimeIBSCBS

emit

0-1

Tipo de Regime de Apuração do IBS e da CBS 1 - Contribuinte do Simples Nacional (CRT=1 ou 2) com opção pelo regime regular do IBS e da CBS; 2 - Contribuinte do Regime Normal (CRT=3) com opção pendente pelo CRT=”1 - Simples Nacional” sem regime regular do IBS e da CBS; 3 - Contribuinte do Regime Normal (CRT=3) com opção pendente pelo CRT=”2-Simples Nacional, excesso sublimite de receita bruta” sem regime regular do IBS e da CBS; 4 - Contribuinte do Regime Normal (CRT=3) com opção pendente pelo Simples Nacional (CRT=1 ou 2), com regime regular do IBS e da CBS.

Regras de Validação do Emitente

Regra de Validação

Aplic.

cStat

Efeito

Mensagem

01

Se CRT do emitente for igual a 1 (Simples Nacional) ou 2 (Simples Nacional, excesso sublimite) e a tag tpRegimeIBSCBS estiver informada: o valor DEVE ser igual a 1. Se CRT do emitente for igual a 3 (Regime Normal) e a tag tpRegimeIBSCBS estiver informada: o valor DEVE ser igual a 2, 3 ou 4.

Obrig.

1090

Rej.

Rejeição: Tipo de Regime de Apuração incompatível com contribuinte Optante pelo Simples Nacional

Obrig.

1091

Rej.

Rejeição: Tipo de Regime de Apuração incompatível com contribuinte do Regime Normal

Se CRT do emitente for igual a 4 Microempreendedor Individual): o tpRegimeIBSCBS NÃO DEVE ser informado.

Obrig.

1092

Rej.

Rejeição: Tipo de Regime de Apuração não deve ser informado para MEI

02

03

(MEI campo

Grupo de informações da composição do valor de IBS e CBS para SN

Campo

Ele

Pai

Tipo

Ocor.

gTribSN

IBSCBS

0-1

Tam.

Grupo de informações da composição do valor do IBS e da CBS para o Simples Nacional

gIBSSN

gTribSN

0-1

Grupo de informações da composição do valor do IBS para o Simples Nacional

pIBSSN

gIBSSN

1-1

3v2-4

Descrição/Observação

Alíquota efetiva do IBS para os Optantes do Simples Observação: nos anos de 2027 e 2028, no caso de Compra Governamental: - Se tpEnteGov igual a ”1-União”, pIBSSN deve ser zero; - Se tpEnteGov diferente de ”1-União”, pIBSSN deve ser a alíquota efetiva do Simples Nacional para o IBS.

vIBSSN

gIBSSN

1-1

gCBSSN

gTribSN

0-1

pCBSSN

gCBSSN

1-1

13v2

Valor do IBS para os Optantes do Simples Nacional Grupo de informações da composição do valor da CBS para o Simples Nacional

3v2-4

Alíquota efetiva da CBS para os Optantes do Simples Observação: nos anos de 2027 e 2028, no caso de Compra Governamental: - Se tpEnteGov igual a ”1-União”, pCBSSN deve ser a soma das alíquotas efetivas de IBS e CBS para o Simples Nacional; - Se tpEnteGov diferente de ”1-União”, pCBSSN deve ser a alíquota efetiva do Simples Nacional para a CBS.

vCBSSN

gCBSSN

1-1

13v2

Valor do CBS para os Optantes do Simples Nacional

Projeto

Conhecimento de Transporte Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00

Regras de Validação do SN

Regra de Validação

Aplic.

cStat

Efeito

Mensagem

01

Se o CST informado possuir indicador que EXIGE preenchimento do grupo de informações específicas do IBS/CBS, este grupo DEVE estar informado (grupo: gIBSCBS)

Obrig

315

Rej.

Rejeição: Grupo IBS/CBS deve ser preenchido para o CST informado

Obrig.

1100

Rej.

Rejeição: Grupo de informações do IBS e CBS (gIBSCBS) NÃO PODE ser informado para optante sem regime regular

Obrig.

1101

Rej.

Rejeição: Grupo de tributação do Simples Nacional (gTribSN) obrigatório para optante sem regime regular

Obrig.

1102

Rej.

Rejeição: Grupo de tributação do Simples Nacional (gTribSN) não deve ser informado para contribuinte no regime regular

Obrig.

326

Rej.

Rejeição: Alíquota da CBS inválida

Exceção: Se o CRT informado pelo emitente for 1Simples Nacional, 2Simples Nacional, excesso sublimite de receita bruta ou 4 -MEI, o grupo gIBSCBS NÃO será exigido

02

Exceção: Esta RV não se aplica quando CRT=”1Simples Nacional” e tpRegimeIBSCBS não informado. Se CRT = 1 e tpRegimeIBSCBS NÃO estiver informado (Optante SN sem Regime Regular): – O grupo gIBSCBS NÃO DEVE ser informado.

03

Se CRT = 1 e tpRegimeIBSCBS NÃO estiver informado (Optante SN sem Regime Regular): – O grupo gTribSN DEVE ser informado, contendo obrigatoriamente os subgrupos gIBSSN e gCBSSN.

04

Se CRT = 1 ou 2 com tpRegimeIBSCBS = 1 (Optante Regime Regular) OU CRT = 3 com tpRegimeIBSCBS = 4 (Normal Pendente com Regime Regular): – O grupo gTribSN NÃO DEVE ser informado.

05

VÁLIDA PARA 2026: Se informado grupo CBS (gCBS), a alíquota de CBS deverá ser de 0,90 % para documento com data de emissão no ano de 2026. (Art. 346 da LC 214/25) Exceção: Se o cClassTrib possuir indicador de tributação regular o pCBS deve ser igual a zero Exceção 2: A Alíquota da CBS (tag: pCBS) pode ser igual a zero quando as condições abaixo forem atendidas: - Se CRT = 2 e tpRegimeIBSCBS NÃO estiver informado (Excesso Sublimite sem Regime Regular) - Código de Classificação do Produto (cClass) permitir alíquota zero para CBS em zona incentivada. - Município do Fato Gerador (cMunFG) e emitente devem pertencer a um município da ZFM Cod. IBGE 1302603 1303569 1301902

Nome Município Manaus Rio Preto da Eva Itacoatiara

Página 6 / 12

Projeto

Conhecimento de Transporte Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00 OU - Município do Fato Gerador (cMunFG) e Município do Emitente devem estar localizados nos municípios pares da mesma ALC. ALC 1 2 3

Município Início

Município Fim

1304062-Tabatinga (AM)

1304062-Tabatinga (AM)

1100106-Guajará-Mirim (RO)

1100106-Guajará-Mirim (RO)

1400100-Boa Vista (RR)

1400100-Boa Vista (RR)

1400100-Boa Vista (RR)

1400159-Bonfim (RR)

1400159-Bonfim (RR)

1400100-Boa Vista (RR)

1400159-Bonfim (RR)

1400159-Bonfim (RR)

1600303-Macapá (AP)

1600303-Macapá (AP)

1600303-Macapá (AP)

1600600-Santana (AP)

1600600-Santana (AP)

1600303-Macapá (AP)

1600600-Santana (AP)

1600600-Santana (AP)

1200104-Brasileia (AC)

1200104-Brasileia (AC)

1200104-Brasileia (AC)

1200252-Epitaciolândia (AC)

1200104-Brasileia (AC)

1200203-Cruzeiro do Sul (AC)

1200252-Epitaciolândia (AC)

1200104-Brasileia (AC)

1200252-Epitaciolândia (AC)

1200252-Epitaciolândia (AC)

1200252-Epitaciolândia (AC)

1200203-Cruzeiro do Sul (AC)

1200203-Cruzeiro do Sul (AC)

1200104-Brasileia (AC)

1200203-Cruzeiro do Sul (AC)

1200252-Epitaciolândia (AC)

1200203-Cruzeiro do Sul (AC)

1200203-Cruzeiro do Sul (AC)

Observação: As cores definem quais municípios são da mesma área incentivada, e isto será observado na regra de validação EXCEÇÂO: Até que seja publicada a alíquota de referência da CBS para 2027, deverá ser informada a alíquota de 2026, inclusive para testes de simulação de 2027 no AMBIENTE DE HOMOLOGAÇÃO (tpAmb=2), quando a alíquota de 2027 estiver publicada, ela também será aceita para testes ainda em 2026 06

VÁLIDA A PARTIR de 2027:

Obrig.

326

Rej.

Rejeição: Alíquota da CBS inválida

Obrig.

1103

Rej.

Rejeição: Para excesso de sublimite sem regime regular o grupo gCBSSN deve ser informado

A alíquota da CBS (tag: pCBS) deve ser igual a alíquota vigente para o período conforme legislação. Exceção: Se o cClassTrib possuir indicador de tributação regular o pCBS deve ser igual a zero Exceção 2: Se o grupo gALCZFMCBS estiver preenchido, o pCBS deve ser igual a zero. Exceção 3: Se CRT = 2 e tpRegimeIBSCBS NÃO estiver informado (Excesso Sublimite sem Regime Regular), o pCBS deve ser igual a zero Observação: Consultar Tabela de Alíquotas da CBS. IMPORTANTE: Somente serviços PRESENCIAIS podem utilizar o benefício da alíquota zero para Área Incentivada. 07

Se CRT = 2 e tpRegimeIBSCBS NÃO estiver informado (Excesso Sublimite sem Regime Regular): – O grupo gTribSN DEVE ser informado contendo o subgrupo gCBSSN

Página 7 / 12

Projeto

Conhecimento de Transporte Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00 08

Se CRT = 2 e tpRegimeIBSCBS NÃO estiver informado (Excesso Sublimite sem Regime Regular):

Obrig.

1104

Rej.

Rejeição: Para excesso de sublimite sem regime regular o grupo gIBSSN Não deve ser informado

Obrig,

1105

Rej.

Rejeição: Grupo gTribSN (com gIBSSN e gCBSSN) e gIBSCBS devem ser informados.

Obrig.

1106

Rej.

Rejeição: Para opção pendente CRT=2, informar apenas gCBSSN no grupo gTribSN

Obrig.

1107

Rej.

Rejeição: Grupos gIBSCBS e gTribSN não devem ser preenchidos para MEI

Obrig

1108

Rej.

Rejeição: Alíquota do IBS do Simples Nacional deve ser zero para compras governamentais da União nos anos de 2027 e 2028

Obrig

1109

Rej.

Rejeição: Valor do IBS do Simples Nacional deve ser zero para compras governamentais da União nos anos de 2027 e 2028

– O grupo gTribSN DEVE ser informado SEM INFORMAR o grupo gIBSSN 09

Se CRT = 3 e tpRegimeIBSCBS = 2 (Opção pendente CRT=1 sem regime regular): – O grupo gIBSCBS DEVE ser informado normalmente (respeitando o indicador de exigência de gIBSCBS no CST). – O grupo gTribSN DEVE ser informado contendo gIBSSN e gCBSSN.

10

Se CRT = 3 e tpRegimeIBSCBS = 3 (Opção pendente CRT=2 sem regime regular): – O grupo gIBSCBS DEVE ser informado normalmente (respeitando o indicador de exigência de gIBSCBS no CST). – O grupo gTribSN DEVE ser informado contendo apenas o subgrupo gCBSSN (o subgrupo gIBSSN NÃO DEVE ser informado).

11

Se CRT = 4 (MEI - Microempreendedor Individual): – Os grupos gIBSCBS e gTribSN NÃO DEVEM ser informados no item.

12

Se informado o grupo de Compra Governamental (ide/gCompraGov) com Ente da União (tpEnteGov = 1) para documento com data de emissão em 2027 ou 2028 e informados gTribSN e gIBSSN: – A alíquota do IBS do Simples Nacional (gTribSN/gIBSSN/pIBSSN) deve ser igual a zero

13

Se informado o grupo de Compra Governamental (ide/gCompraGov) com Ente da União (tpEnteGov = 1) para documento com data de emissão em 2027 ou 2028 e informados gTribSN e gIBSSN: – O valor do IBS SN ((gTribSN/gIBSSN/vIBSSN)) deve ser igual a 0,00

Página 8 / 12

Projeto

Conhecimento de Transporte Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00

Grupo de Totais do DFe (CTe Simplificado)

Campo

Ele

Pai

Tipo

Ocor.

Tam.

Descrição/Observação

gTribSN

IBSCBSTot

0-1

vIBSSN

gTribSN

1-1

13v2

Valor Total do IBS para os Optantes do Simples Nacional

vCBSSN

gTribSN

1-1

13v2

Valor Total do CBS para os Optantes do Simples Nacional

Grupo de informações de totais do IBS e da CBS para o Simples Nacional

Regra de Validação

Aplic.

cStat

Efeito

Mensagem

01

O grupo total da tributação do Simples Nacional deverá ser informado se pelo menos um dos itens apresentar o grupo gTribSN (IBSCBS\gTribSN)

Obrig.

1110

Rej.

Rejeição: Total de Tributação SN deve ser informada se existir tributação de Simples Nacional no documento

02

O total de IBS SN (Se informando) deverá ser a soma do campo vIBSSN informados nos itens

Obrig.

1111

Rej.

Rejeição: Total de IBS SN difere da soma dos itens

03

O total do CBS SN (Se informando) deverá ser a soma do campo vCBSSN informados nos itens

Obrig.

1112

Rej.

Rejeição: Total de CBS SN difere da soma dos itens

Página 9 / 12

Projeto

Conhecimento de Transporte Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00

Evento de Tributação do Simples Nacional

O evento “Tributação do Simples Nacional” (tpEvent = 412140) será gerado automaticamente pela Administração Tributária, com base nos DFe recebidos e emitidos por contribuintes enquadrados no Simples Nacional ou por contribuintes do Regime Normal que estejam com a opção pelo Simples Nacional pendente. O CGIBS e a RFB usarão os mesmos algoritmos para cálculo dos tributos e verificação de conformidade, tendo como referência inicial as regras implementadas na calculadora de tributos.

Função: Evento gerado pela administração tributária contendo informações relativas à tributação do Simples Nacional para fins de análise da conformidade da composição da receita bruta, dos valores dos tributos informados e da eventual necessidade de constituição de crédito tributário. Autor do Evento: Administração Tributária Código do Tipo de Evento: 412140 Schema XML: evTributacaoSN_v9.99.xsd #

Campo

Ele

Pai

Tipo

Ocor.

evTribSN

Raiz

detEvento

1-1

Tam.

descEvento

evTribSN

1-1

30

nProt

evTribSN

1-1

15

gTribItemSN

evTribSN

1-990

Descrição/Observação Schema XML de validação do evento de Tributação do SN 412140 Descrição do Evento - “Tributação do Simples Nacional” Número do protocolo de autorização do DFe Detalhamento dos tributos. Observação: Para CTe e CTeOS será gerado apenas um item Para CTe Simplificado a mesma qtd de viagens declaradas com tributação.

nItem

gTribItemSN

1-1

1-3

Número do item (1-990)

vRBSNitem

gTribItemSN

1-1

13v2

Valor da receita bruta do Simples Nacional atribuída ao item Se item tributável, RBSNitem = vTPrest

tpRBSN

gTribItemSN

1-1

Tipo de Receita Bruta do Simples Nacional referente ao cClassTrib do item 0 - Não é receita bruta 1 - Receita bruta - interna 2 - Receita bruta - interna sem cálculo de IBS e CBS 3 - Receita bruta – exportação direta 4 - Receita bruta - exportação indireta 5 - Receita bruta - mercado interno e exportação 9 - Fornecimento incompatível com SN

pIBSSN

gTribItemSN

0-1

3v2-4

Alíquota aplicável de cálculo do IBS referente ao item

vIBSSN

gTribItemSN

0-1

13v2

Valor do IBS devido pelo Simples Nacional.

pCBSSN

gTribItemSN

0-1

3v2-4

Alíquota aplicável de cálculo da CBS referente ao item

Página 10 / 12

Projeto

Conhecimento de Transporte Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00 10

vCBSSN

gTribItemSN

0-1

13v2

Valor da CBS devida pelo Simples Nacional.

11

vIBSPendSusp

gTribItemSN

0-1

13v2

Valor do IBS pendente ou suspenso referente ao item

12

vCBSPendSusp

gTribItemSN

0-1

13v2

Valor da CBS pendente ou suspenso referente ao item.

13

gTotalSN

evTribSN

1-1

Totais do CTe

14

vRBSNtot

gTotalSN

1-1

13v2

Valor total da receita bruta do Simples Nacional, correspondente ao somatório dos valores atribuídos aos itens do DFe

15

vIBSSNtot

gTotalSN

0-1

13v2

Valor total do IBS devido pelo Simples Nacional apurado no documento

16

vIBSSNtotPendSusp

gTotalSN

0-1

13v2

Valor total do IBS devido pelo Simples Nacional cuja apropriação encontra-se pendente ou com exigibilidade suspensa

17

vCBSSNtot

gTotalSN

0-1

13v2

Valor total da CBS devida pelo Simples Nacional apurada no documento

18

vCBSSNtotPendSusp

gTotalSN

0-1

13v2

Valor total da CBS devida pelo Simples Nacional

Página 11 / 12

Projeto

Conhecimento de Transporte Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00

Evento de Cancelamento da Tributação do Simples Nacional

Função: Evento para indicar o cancelamento de um evento de Tributação do Simples Nacional nas ocasiões em que ocorrer erro na geração do evento. Autor do Evento: Administração Tributária Código do Tipo de Evento: 412141 (Este evento exige existência do DFe em situação autorizado) Schema XML: evCancTribSN_v9.99.xsd #

Campo

Ele

IP01

evCancTribSN

IP02

descEvento

IP03 IP04

Pai

Tipo

Ocor.

Tam.

Descrição/Observação

TAG raiz

IP01

1-1

46

nProt

IP01

1-1

15

nProtEvTribSN

IP01

1-1

15

Descrição do Evento: “Cancelamento da Tributação do Simples Nacional” Informar o número do protocolo de autorização do DFe Informar o número do protocolo de autorização do evento de tributação do SN que será cancelado

10 Regra de Validação para CTe Complementar Se Tipo do CTe=1 (Complementar) e emitente com CRT 1=Simples Nacional OU 2 = Simples Nacional, excesso sublimite de receita bruta OU 3 = Regime Normal com indicador de SN Pendente (tag tpRegimeIBSCBS = 2) OU CRT 4=Simples Nacional - Microempreendedor Individual – MEI:

Obrig.

909

Rej.

Rejeição: As chaves de acesso de todos os CTes complementados devem corresponder ao mesmo período (ano e mês).

Quando Informados múltiplos CTes para serem complementados - Chaves de acesso dos CTes complementados com ano e mês de emissão diferentes.

Página 12 / 12

## Anexo (BPe_Nota_Tecnica_2026_005_SN_v1.00.pdf)

Projeto Bilhete de Passagem Eletrônico Nota Técnica 2026.005 – Simples Nacional Versão 1.00 de outubro de 2026

Projeto

Bilhete de Passagem Eletrônico – Simples Nacional NT 2026.005 v1.00

Sumário Histórico de Alterações / Cronograma ............................................................................................ 3 1

Introdução................................................................................................................................ 3

Orientações Gerais .................................................................................................................. 4 2.1 Criação do campo tpRegimeIBSCBS .................................................................................... 4 2.2. Orientação de preenchimento do grupo IBSCBS no fornecimento ....................................... 4

Novo campo no grupo de identificação do Emitente ................................................................ 5

Regras de Validação do Emitente ............................................................................................ 5

Grupo de informações da composição do valor de IBS e CBS para SN................................... 5

Regras de Validação do SN ..................................................................................................... 6

Grupo de Totais do DFe (BPeTM) ........................................................................................... 9

Evento de Tributação do Simples Nacional............................................................................ 10

Evento de Cancelamento da Tributação do Simples Nacional ............................................... 12

Projeto

Bilhete de Passagem Eletrônico – Simples Nacional NT 2026.005 v1.00

Histórico de Alterações / Cronograma Versão 1.00

Criação de campos da tributação de IBS e da CBS no Simples Nacional

Implantação Homologação 26/10/2026

1.00

Aplicação da Regras de Validação desta NT

16/11/2026

14/12/2026

Implementação Futura

Implementação Futura

1.00

Histórico de atualizações

Evento de Tributação do SN

Implantação Produção 16/11/2026

Introdução

Esta Nota Técnica tem por objetivo disciplinar as adequações adicionais nos leiautes do BPe, necessárias à implementação das disposições decorrentes da Reforma Tributária do Consumo, regulamentada pela Lei Complementar nº 214/2025, aplicáveis às operações realizadas por contribuintes optantes pelo Simples Nacional. As alterações apresentadas visam viabilizar a apuração assistida do Simples Nacional, por meio da captura estruturada, em nível de item do documento fiscal eletrônico, das informações indispensáveis ao cálculo da Receita Bruta do Simples Nacional (RBSN) e da receita bruta acumulada nos doze meses antecedentes ao mês anterior ao do período de apuração (RBT12), bem como ao cálculo do Imposto sobre Bens e Serviços (IBS) e da Contribuição sobre Bens e Serviços (CBS) no âmbito desse regime. Para atender a esse objetivo, esta Nota Técnica estabelece a inclusão de novos campos e regras de validação destinados a identificar: • a situação cadastral e o enquadramento do contribuinte no âmbito do Simples Nacional; • a adequada classificação tributária das operações para fins de incidência do IBS e da CBS; • informações do IBS e da CBS para tributação pelo Simples Nacional. Adicionalmente, esta Nota Técnica cria o evento fiscal específico denominado “Evento de Tributação do Simples Nacional” (tpEvent = 412140). Este evento será gerado automaticamente pela Administração Tributária, com a finalidade de apoiar ações de conformidade das informações fiscais.

Projeto

Bilhete de Passagem Eletrônico – Simples Nacional NT 2026.005 v1.00

Orientações Gerais

2.1 Criação do campo tpRegimeIBSCBS Os contribuintes do Simples Nacional (CRT = 1 ou 2) que tenham optado pelo Regime Regular do IBS/CBS devem informar: 

tpRegimeIBSCBS = 1.

Os contribuintes do Regime Normal (CRT = 3) que tenham solicitado opção pelo Simples Nacional e cujo pedido tenha sido indeferido, estando este indeferimento em discussão na esfera administrativa ou judicial, devem informar: 

tpRegimeIBSCBS = 2, se for optante pendente do Simples Nacional (CRT = 1) e não optante do regime regular do IBS e da CBS;

tpRegimeIBSCBS = 3, se for optante pendente do Simples Nacional, excesso sublimite de receita bruta (CRT = 2) e não optante do regime regular do IBS e da CBS;

tpRegimeIBSCBS = 4, se for optante pendente do Simples Nacional (vai migrar para CRT = 1 ou 2) e optante do regime regular do IBS e da CBS.

Contribuintes nessa situação serão considerados, para todos os fins, como pertencentes ao regime regular. A tag não deve ser informada para situações diversas das mencionadas acima. 2.2. Orientação de preenchimento do grupo IBSCBS no fornecimento O preenchimento das informações de tributação do IBS e da CBS serão conforme a tabela abaixo: Regime de Apuração do Emitente Simples Nacional com Regime Regular do IBS/CBS

CRT 1

tpRegimeIBSCBS Informar “1”

Como Preencher gIBSCBS (*) Informar: - gIBSUF - gIBSMun - gCBS

gTribSN Não informar

Simples Nacional, excesso sublimite de receita bruta com Regime Regular do IBS/CBS Simples Nacional sem Regime Regular do IBS/CBS

Informar “1”

Informar: - gIBSUF - gIBSMun - gCBS

Não informar

Não informar

Não informar

Informar: - gIBSSN - gCBSSN

Simples Nacional, excesso sublimite de receita bruta sem Regime Regular do IBS/CBS Contribuinte do Regime Normal com opção pendente pelo CRT=”1simples Nacional” sem regime regular do IBS e da CBS Contribuinte do Regime Normal com opção pendente pelo CRT=”2Simples Nacional, excesso sublimite de receita bruta” sem regime regular do IBS e da CBS Contribuinte do Regime Normal com opção pendente pelo Simples Nacional (CRT=1 ou 2), com regime regular do IBS e da CBS

Não informar

Informar: - gIBSUF - gIBSMun - gCBS, com alíquota zerada

Informar: - gCBSSN

Informar “2”

Informar: - gIBSUF - gIBSMun - gCBS

Informar: - gIBSSN - gCBSSN

Informar “3”

Informar: - gIBSUF - gIBSMun - gCBS

Informar: - gCBSSN

Informar “4”

Informar: - gIBSUF - gIBSMun - gCBS

Não informar

(*) informar o grupo gIBSCBS caso seja exigido pelo CST. O Simples Nacional - Microempreendedor Individual - MEI (CRT = 4) não deve informar o grupo IBSCBS.

Novo campo no grupo de identificação do Emitente

Campo

Ele

Pai

Tipo

Ocor.

Tam.

Descrição/Observação

tpRegimeIBSCBS

emit

0-1

Tipo de Regime de Apuração do IBS e da CBS 1 - Contribuinte do Simples Nacional (CRT=1 ou 2) com opção pelo regime regular do IBS e da CBS; 2 - Contribuinte do Regime Normal (CRT=3) com opção pendente pelo CRT=”1 - Simples Nacional” sem regime regular do IBS e da CBS; 3 - Contribuinte do Regime Normal (CRT=3) com opção pendente pelo CRT=”2-Simples Nacional, excesso sublimite de receita bruta” sem regime regular do IBS e da CBS; 4 - Contribuinte do Regime Normal (CRT=3) com opção pendente pelo Simples Nacional (CRT=1 ou 2), com regime regular do IBS e da CBS.

Regras de Validação do Emitente

Regra de Validação

Aplic.

cStat

Efeito

Mensagem

01

Se CRT do emitente for igual a 1 (Simples Nacional) ou 2 (Simples Nacional, excesso sublimite) e a tag tpRegimeIBSCBS estiver informada: o valor DEVE ser igual a 1. Se CRT do emitente for igual a 3 (Regime Normal) e a tag tpRegimeIBSCBS estiver informada: o valor DEVE ser igual a 2, 3 ou 4.

Obrig.

1090

Rej.

Rejeição: Tipo de Regime de Apuração incompatível com contribuinte Optante pelo Simples Nacional

Obrig.

1091

Rej.

Rejeição: Tipo de Regime de Apuração incompatível com contribuinte do Regime Normal

Se CRT do emitente for igual a 4 Microempreendedor Individual): o tpRegimeIBSCBS NÃO DEVE ser informado.

Obrig.

1092

Rej.

Rejeição: Tipo de Regime de Apuração não deve ser informado para MEI

02

03

(MEI campo

Grupo de informações da composição do valor de IBS e CBS para SN

Campo

Ele

Pai

Tipo

Ocor.

gTribSN

IBSCBS

0-1

Grupo de informações da composição do valor do IBS e da CBS para o Simples Nacional

gIBSSN

gTribSN

0-1

Grupo de informações da composição do valor do IBS para o Simples Nacional

pIBSSN

gIBSSN

1-1

Tam.

3v2-4

Descrição/Observação

Alíquota efetiva do IBS para os Optantes do Simples Observação: nos anos de 2027 e 2028, no caso de Compra Governamental: - Se tpEnteGov igual a ”1-União”, pIBSSN deve ser zero; - Se tpEnteGov diferente de ”1-União”, pIBSSN deve ser a alíquota efetiva do Simples Nacional para o IBS.

vIBSSN

gIBSSN

1-1

gCBSSN

gTribSN

0-1

pCBSSN

gCBSSN

1-1

13v2

Valor do IBS para os Optantes do Simples Nacional Grupo de informações da composição do valor da CBS para o Simples Nacional

3v2-4

Alíquota efetiva da CBS para os Optantes do Simples Observação: nos anos de 2027 e 2028, no caso de Compra Governamental: - Se tpEnteGov igual a ”1-União”, pCBSSN deve ser a soma das alíquotas efetivas de IBS e CBS para o Simples Nacional; - Se tpEnteGov diferente de ”1-União”, pCBSSN deve ser a alíquota efetiva do Simples Nacional para a CBS.

vCBSSN

gCBSSN

1-1

13v2

Valor do CBS para os Optantes do Simples Nacional

Projeto

Bilhete de Passagem Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00

Regras de Validação do SN

Regra de Validação

Aplic.

cStat

Efeito

Mensagem

01

Se o CST informado possuir indicador que EXIGE preenchimento do grupo de informações específicas do IBS/CBS, este grupo DEVE estar informado (grupo: gIBSCBS)

Obrig

315

Rej.

Rejeição: Grupo IBS/CBS deve ser preenchido para o CST informado

Obrig.

1100

Rej.

Rejeição: Grupo de informações do IBS e CBS (gIBSCBS) NÃO PODE ser informado para optante sem regime regular

Obrig.

1101

Rej.

Rejeição: Grupo de tributação do Simples Nacional (gTribSN) obrigatório para optante sem regime regular

Obrig.

1102

Rej.

Rejeição: Grupo de tributação do Simples Nacional (gTribSN) não deve ser informado para contribuinte no regime regular

Obrig.

326

Rej.

Rejeição: Alíquota da CBS inválida

Exceção: Se o CRT informado pelo emitente for 1-Simples Nacional, 2Simples Nacional, excesso sublimite de receita bruta ou 4 -MEI, o grupo gIBSCBS NÃO será exigido

02

Exceção: Esta RV não se aplica quando CRT=”1-Simples Nacional” e tpRegimeIBSCBS não informado. Se CRT = 1 e tpRegimeIBSCBS NÃO estiver informado (Optante SN sem Regime Regular): – O grupo gIBSCBS NÃO DEVE ser informado.

03

Se CRT = 1 e tpRegimeIBSCBS NÃO estiver informado (Optante SN sem Regime Regular): – O grupo gTribSN DEVE ser informado, contendo obrigatoriamente os subgrupos gIBSSN e gCBSSN.

04

Se CRT = 1 ou 2 com tpRegimeIBSCBS = 1 (Optante Regime Regular) OU CRT = 3 com tpRegimeIBSCBS = 4 (Normal Pendente com Regime Regular): – O grupo gTribSN NÃO DEVE ser informado.

05

VÁLIDA PARA 2026: Se informado grupo CBS (gCBS), a alíquota de CBS deverá ser de 0,90 % para documento com data de emissão no ano de 2026. (Art. 346 da LC 214/25) Exceção: Se o cClassTrib possuir indicador de tributação regular o pCBS deve ser igual a zero Exceção 2: A Alíquota da CBS (tag: pCBS) pode ser igual a zero quando as condições abaixo forem atendidas: - Se CRT = 2 e tpRegimeIBSCBS NÃO estiver informado (Excesso Sublimite sem Regime Regular) - Código de Classificação do Produto (cClass) permitir alíquota zero para CBS em zona incentivada. - Município do Fato Gerador (cMunFG) e emitente devem pertencer a um município da ZFM Cod. IBGE Nome Município 1302603 Manaus 1303569

Rio Preto da Eva

1301902

Itacoatiara

OU

Página 6 / 12

Projeto

Bilhete de Passagem Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00 - Município do Fato Gerador (cMunFG) e Município do Emitente devem estar localizados nos municípios pares da mesma ALC. ALC 1 2 3

Município Início

Município Fim

1304062-Tabatinga (AM)

1304062-Tabatinga (AM)

1100106-Guajará-Mirim (RO)

1100106-Guajará-Mirim (RO)

1400100-Boa Vista (RR)

1400100-Boa Vista (RR)

1400100-Boa Vista (RR)

1400159-Bonfim (RR)

1400159-Bonfim (RR)

1400100-Boa Vista (RR)

1400159-Bonfim (RR)

1400159-Bonfim (RR)

1600303-Macapá (AP)

1600303-Macapá (AP)

1600303-Macapá (AP)

1600600-Santana (AP)

1600600-Santana (AP)

1600303-Macapá (AP)

1600600-Santana (AP)

1600600-Santana (AP)

1200104-Brasileia (AC)

1200104-Brasileia (AC)

1200104-Brasileia (AC)

1200252-Epitaciolândia (AC)

1200104-Brasileia (AC)

1200203-Cruzeiro do Sul (AC)

1200252-Epitaciolândia (AC)

1200104-Brasileia (AC)

1200252-Epitaciolândia (AC)

1200252-Epitaciolândia (AC)

1200252-Epitaciolândia (AC)

1200203-Cruzeiro do Sul (AC)

1200203-Cruzeiro do Sul (AC)

1200104-Brasileia (AC)

1200203-Cruzeiro do Sul (AC)

1200252-Epitaciolândia (AC)

1200203-Cruzeiro do Sul (AC)

1200203-Cruzeiro do Sul (AC)

Observação: As cores definem quais municípios são da mesma área incentivada, e isto será observado na regra de validação EXCEÇÂO: Até que seja publicada a alíquota de referência da CBS para 2027, deverá ser informada a alíquota de 2026, inclusive para testes de simulação de 2027 no AMBIENTE DE HOMOLOGAÇÃO (tpAmb=2), quando a alíquota de 2027 estiver publicada, ela também será aceita para testes ainda em 2026 06

VÁLIDA A PARTIR de 2027:

Obrig.

326

Rej.

Rejeição: Alíquota da CBS inválida

Obrig.

1103

Rej.

Rejeição: Para excesso de sublimite sem regime regular o grupo gCBSSN deve ser informado

Obrig.

1104

Rej.

Rejeição: Para excesso de sublimite sem regime regular o grupo gIBSSN Não deve ser informado

A alíquota da CBS (tag: pCBS) deve ser igual a alíquota vigente para o período conforme legislação. Exceção: Se o cClassTrib possuir indicador de tributação regular o pCBS deve ser igual a zero Exceção 2: Se o grupo gALCZFMCBS estiver preenchido, o pCBS deve ser igual a zero. Exceção 3: Se CRT = 2 e tpRegimeIBSCBS NÃO estiver informado (Excesso Sublimite sem Regime Regular), o pCBS deve ser igual a zero Observação: Consultar Tabela de Alíquotas da CBS. IMPORTANTE: Somente serviços PRESENCIAIS podem utilizar o benefício da alíquota zero para Área Incentivada.

07

Se CRT = 2 e tpRegimeIBSCBS NÃO estiver informado (Excesso Sublimite sem Regime Regular): – O grupo gTribSN DEVE ser informado contendo o subgrupo gCBSSN

08

Se CRT = 2 e tpRegimeIBSCBS NÃO estiver informado (Excesso Sublimite sem Regime Regular): – O grupo gTribSN DEVE ser informado SEM INFORMAR o grupo gIBSSN

Página 7 / 12

Projeto

Bilhete de Passagem Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00 09

Se CRT = 3 e tpRegimeIBSCBS = 2 (Opção pendente CRT=1 sem regime regular):

Obrig,

1105

Rej.

Rejeição: Grupo gTribSN (com gIBSSN e gCBSSN) e gIBSCBS devem ser informados.

Obrig.

1106

Rej.

Rejeição: Para opção pendente CRT=2, informar apenas gCBSSN no grupo gTribSN

Obrig.

1107

Rej.

Rejeição: Grupos gIBSCBS e gTribSN não devem ser preenchidos para MEI

Obrig

1108

Rej.

Rejeição: Alíquota do IBS do Simples Nacional deve ser zero para compras governamentais da União nos anos de 2027 e 2028

Obrig

1109

Rej.

Rejeição: Valor do IBS do Simples Nacional deve ser zero para compras governamentais da União nos anos de 2027 e 2028

– O grupo gIBSCBS DEVE ser informado normalmente (respeitando o indicador de exigência de gIBSCBS no CST). – O grupo gTribSN DEVE ser informado contendo gIBSSN e gCBSSN. 10

Se CRT = 3 e tpRegimeIBSCBS = 3 (Opção pendente CRT=2 sem regime regular): – O grupo gIBSCBS DEVE ser informado normalmente (respeitando o indicador de exigência de gIBSCBS no CST). – O grupo gTribSN DEVE ser informado contendo apenas o subgrupo gCBSSN (o subgrupo gIBSSN NÃO DEVE ser informado).

11

Se CRT = 4 (MEI - Microempreendedor Individual): – Os grupos gIBSCBS e gTribSN NÃO DEVEM ser informados no item.

12

Se informado o grupo de Compra Governamental (ide/gCompraGov) com Ente da União (tpEnteGov = 1) para documento com data de emissão em 2027 ou 2028 e informados gTribSN e gIBSSN: – A alíquota do IBS do Simples Nacional (gTribSN/gIBSSN/pIBSSN) deve ser igual a zero

13

Se informado o grupo de Compra Governamental (ide/gCompraGov) com Ente da União (tpEnteGov = 1) para documento com data de emissão em 2027 ou 2028 e informados gTribSN e gIBSSN: – O valor do IBS SN ((gTribSN/gIBSSN/vIBSSN)) deve ser igual a 0,00

Página 8 / 12

Projeto

Bilhete de Passagem Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00

Grupo de Totais do DFe (BPeTM)

Campo

Ele

Pai

Tipo

Ocor.

gTribSN

IBSCBSTot

0-1

Tam.

Descrição/Observação

vIBSSN

gTribSN

1-1

13v2

Valor Total do IBS para os Optantes do Simples Nacional

vCBSSN

gTribSN

1-1

13v2

Valor Total do CBS para os Optantes do Simples Nacional

Grupo de informações de totais do IBS e da CBS para o Simples Nacional

Regra de Validação

Aplic.

cStat

Efeito

Mensagem

01

O grupo total da tributação do Simples Nacional deverá ser informado se pelo menos um dos itens apresentar o grupo gTribSN (IBSCBS\gTribSN)

Obrig.

1110

Rej.

Rejeição: Total de Tributação SN deve ser informada se existir tributação de Simples Nacional no documento

02

O total de IBS SN (Se informando) deverá ser a soma do campo vIBSSN informados nos itens

Obrig.

1111

Rej.

Rejeição: Total de IBS SN difere da soma dos itens

03

O total do CBS SN (Se informando) deverá ser a soma do campo vCBSSN informados nos itens

Obrig.

1112

Rej.

Rejeição: Total de CBS SN difere da soma dos itens

Página 9 / 12

Projeto

Bilhete de Passagem Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00

Evento de Tributação do Simples Nacional

O evento “Tributação do Simples Nacional” (tpEvent = 412140) será gerado automaticamente pela Administração Tributária, com base nos DFe recebidos e emitidos por contribuintes enquadrados no Simples Nacional ou por contribuintes do Regime Normal que estejam com a opção pelo Simples Nacional pendente. O CGIBS e a RFB usarão os mesmos algoritmos para cálculo dos tributos e verificação de conformidade, tendo como referência inicial as regras implementadas na calculadora de tributos. Função: Evento gerado pela administração tributária contendo informações relativas à tributação do Simples Nacional para fins de análise da conformidade da composição da receita bruta, dos valores dos tributos informados e da eventual necessidade de constituição de crédito tributário. Autor do Evento: Administração Tributária Código do Tipo de Evento: 412140 Schema XML: evTributacaoSN_v9.99.xsd #

Campo

Ele

Pai

Tipo

Ocor.

evTribSN

Raiz

detEvento

1-1

Tam.

Descrição/Observação

1-1

30

1-1

15

Schema XML de validação do evento de Tributação do SN 412140 Descrição do Evento - “Tributação do Simples Nacional” Número do protocolo de autorização do DFe

descEvento

evTribSN

nProt

evTribSN

gTribItemSN

evTribSN

1-990

Detalhamento dos tributos. Observação: Para BPe e BPeTA será gerado apenas um item Para BPeTM a mesma qtd de viagens declaradas com tributação.

nItem

gTribItemSN

1-1

1-3

Número do item (1-990)

vRBSNitem

gTribItemSN

1-1

13v2

Valor da receita bruta do Simples Nacional atribuída ao item Se item tributável, RBSNitem = vTPrest

tpRBSN

gTribItemSN

1-1

Tipo de Receita Bruta do Simples Nacional referente ao cClassTrib do item 0 - Não é receita bruta 1 - Receita bruta - interna 2 - Receita bruta - interna sem cálculo de IBS e CBS 3 - Receita bruta – exportação direta 4 - Receita bruta - exportação indireta 5 - Receita bruta - mercado interno e exportação 9 - Fornecimento incompatível com SN

pIBSSN

gTribItemSN

0-1

3v2-4

Alíquota aplicável de cálculo do IBS referente ao item

vIBSSN

gTribItemSN

0-1

13v2

Valor do IBS devido pelo Simples Nacional.

pCBSSN

gTribItemSN

0-1

3v2-4

Alíquota aplicável de cálculo da CBS referente ao item

10

vCBSSN

gTribItemSN

0-1

13v2

Valor da CBS devida pelo Simples Nacional.

11

vIBSPendSusp

gTribItemSN

0-1

13v2

Valor do IBS pendente ou suspenso referente ao item

Página 10 / 12

Projeto

Bilhete de Passagem Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00 12

vCBSPendSusp

gTribItemSN

0-1

13v2

Valor da CBS pendente ou suspenso referente ao item.

13

gTotalSN

evTribSN

1-1

Totais do BPe

14

vRBSNtot

gTotalSN

1-1

13v2

Valor total da receita bruta do Simples Nacional, correspondente ao somatório dos valores atribuídos aos itens do DFe

15

vIBSSNtot

gTotalSN

0-1

13v2

Valor total do IBS devido pelo Simples Nacional apurado no documento

16

vIBSSNtotPendSusp

gTotalSN

0-1

13v2

Valor total do IBS devido pelo Simples Nacional cuja apropriação encontra-se pendente ou com exigibilidade suspensa

17

vCBSSNtot

gTotalSN

0-1

13v2

Valor total da CBS devida pelo Simples Nacional apurada no documento

18

vCBSSNtotPendSusp

gTotalSN

0-1

13v2

Valor total da CBS devida pelo Simples Nacional

Página 11 / 12

Projeto

Bilhete de Passagem Eletrônico - Reforma Tributária do Consumo NT 2026.005 v1.00

Evento de Cancelamento da Tributação do Simples Nacional

Função: Evento para indicar o cancelamento de um evento de Tributação do Simples Nacional nas ocasiões em que ocorrer erro na geração do evento. Autor do Evento: Administração Tributária Código do Tipo de Evento: 412141 (Este evento exige existência do DFe em situação autorizado) Schema XML: evCancTribSN_v9.99.xsd #

Campo

Ele

IP01

evCancTribSN

IP02

descEvento

IP03 IP04

Pai

Tipo

Ocor.

Tam.

Descrição/Observação

TAG raiz

IP01

1-1

46

nProt

IP01

1-1

15

nProtEvTribSN

IP01

1-1

15

Descrição do Evento: “Cancelamento da Tributação do Simples Nacional” Informar o número do protocolo de autorização do DFe Informar o número do protocolo de autorização do evento de tributação do SN que será cancelado

Página 12 / 12
