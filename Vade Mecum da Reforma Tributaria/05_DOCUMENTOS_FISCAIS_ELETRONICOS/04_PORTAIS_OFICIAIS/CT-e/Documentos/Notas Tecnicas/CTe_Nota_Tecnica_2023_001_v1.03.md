# CTe_Nota_Tecnica_2023_001_v1.03

> Conversão automática do PDF original `CTe_Nota_Tecnica_2023_001_v1.03.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.


<!-- página 1 -->

Projeto Conhecimento de Transporte Eletrônico  Nota Técnica 2023.001

Versão 1.03 – maio de 2023


<!-- página 2 -->

Página 2 de 7

Sumário

Controle de Versões ............................................................................................................................. 3

Histórico de Alterações / Cronograma .................................................................................................. 4

Resumo ................................................................................................................................................ 5

1 Eliminação da Denegação Interestadual ....................................................................................... 5

2 Eliminar o Serviço de Inutilização .................................................................................................. 6

3 Revogação de eventos de Marcação ............................................................................................ 6

4 CTe de Anulação e Substituição na Versão 3.00 ........................................................................... 6

5 Revogação do Evento de Informações da GTV no CTeOS e suas implicações ............................ 7

6 Retificação de informação do MOC 4.00 ....................................................................................... 7

2


<!-- página 3 -->

Página 3 de 7

Controle de Versões

Versão Publicação Descrição

| 1.00 | 03/2023 | Versão inicial da NT |
| --- | --- | --- |

1.01 04/2023 Ajustes nos códigos de rejeição da substituição e anulação

| 1.02 | 04/2023 | Ajustes nas datas das versões |
| --- | --- | --- |
| 1.03 | 05/2023 | Ajuste nas regras H025 e H045a |

1.03 05/2023 Ajuste nas regras H025 e H045a

3


<!-- página 4 -->

Página 4 de 7

Histórico de Alterações / Cronograma

Implantação

Versão Histórico de atualizações Implantação Homologação

Produção

| 1.00 |  |  Fim da Denegação |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  |  |  Desativação do serviço de inutilização |  |  |  |
|  |  |  Fica vedada a utilização do CTe de anulação e substituição na versão 3.00 |  |  |  |
|  |  |  Revogação dos eventos de marcação de redespacho, redespacho |  |  |  |
|  |  | intermediário e subcontratação |  |  |  |
|  |  |  Correção na tabela do MOC referente ao valor do CST do SN |  |  |  |
|  |  |  Eliminação do evento da GTV na CTeOS e suas implicações |  |  |  |

1.01  Correção dos códigos de rejeição 995 passa para 990 e 996 passa para 991 em razão desses códigos estarem em uso em outro webservice

|  | 1.02 |  |  |  Ajustes nas datas de liberações da V4.00 e NT 2023.001 nos ambientes de |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | autorização |  |  |  |  |  |  |  |

1.03  Ajuste na definição das regras H025 e H045a para esclarecer que só se aplica a CTe normal e substituição 24/04 até 12/06 26/06 (a confirmar)

Observação: As datas de implantação no ambiente de homologação poderão variar conforme o ambiente de autorização, mas como data limite o dia 12/06/2023.  A implantação no ambiente de produção deverá ser padronizada para todos autorizadores, com data prevista para 26/06, podendo ser postergada em revisão desta NT.

4


<!-- página 5 -->

Página 5 de 7

Resumo

Esta Nota Técnica promove ajustes nas regras de validação do CTe, CTeOS e GTVe visando adequar

o sistema à legislação aprovada no AJUSTE SINIEF.

1 Eliminação da Denegação Interestadual

As hipóteses da Denegação no processo de autorização dos documentos deixam de existir.  A validação do CTe poderá resultar em:

 Rejeição – o CTe será descartado, não sendo armazenada no Banco de Dados podendo ser

corrigido e novamente transmitido;

 Autorização de uso – o CTe será armazenado no Banco de Dados;

| Validação |  |  |  |  |  | Consequência |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | De forma |  |  | Situação do |  | Para o contribuinte | Banco de Dados |
|  | do CTe |  |  | CTe |  |  |  |
| Inválida |  |  | Rejeição |  |  | Corrigir CTe | Não gravar |
| Válida |  |  | Autorização de uso |  |  | Prestação Autorizada | Gravar |

Regras de Validação de CTe, CTeOS e GTVe

# Regra de Validação Aplic cStat Efeito Mensagem

|  | # |  |  | Regra de Validação |  | Aplic |  |  | cStat |  |  | Efeito |  |  | Mensagem |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Se Tipo do CT-e= 0 (Normal) ou 3 (Substituição), modal = Rejeição: CTe da Ferrovia de ferroviário e informado CT-e emitido pela ferrovia de Origem referenciado não pode estar origem &lt;chCTeFerroOrigem&gt; cancelado ou denegado Facult G036 -Acessar BD CHAVES CTE (Chave: CNPJ Emit, Modelo, 711 Rej. . Série, Nro): - O CT-e da Ferrovia de Origem não pode estar cancelado ou denegado |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Se estiver informado o grupo de documentos eletrônicos Rejeição: CTe referenciado em (idDocAntEle) em documentos anteriores: documentos anteriores não pode -Acessar BD CHAVES CTE (Chave: CNPJ Emit, Modelo, estar cancelado ou denegado Série, Nro): Facult G068 750 Rej. - Os CT-e informados em DocAnt (chCTe) não podem . estar cancelados ou denegados Observação: Retornar a primeira chave do CT-e anterior com situação inválida |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Se Tipo do CT-e= 0 (Normal) ou 3 (Substituição) e Tipo de Rejeição: CTe multimodal Serviço = “Serviço Vinculado a Multimodal” referenciado não pode estar -Acessar BD CHAVES CTE (Chave: CNPJ Emit, Modelo, cancelado ou denegado Série, Nro): Facult [chCTe: G074 692 Rej. - Os CT-e multimodal referenciados (chCTeMultimodal) . 999999999999999999999999999999999 não podem estar cancelados ou denegados 99999999999] Retornar a primeira chave do CT-e multimodal com situação inválida |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Rejeição: CT-e a ser substituído Se Tipo do CT-e= 3 (Substituição): G096 deve estar com a situação - O CT-e substituído não pode estar cancelado ou Obrig. 569 Rej. N064 autorizada (não pode estar denegado cancelado ou denegado) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| G133 - Emitente em situação irregular perante o Fisco (tratar 301 Uso Denegado: Irregularidade fiscal N089 duplicidade na inserção do CT-e, evitando a inserção de Obrig. ou Den. do emitente Q026 mais de um CT-e denegado) 205 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

5


<!-- página 6 -->

Página 6 de 7

Rejeição: Emissor não habilitado para emissão do CTe

Se informada IE do emitente (tpEmis diferente de 3): - Emitente deve estar habilitado na base de dados para emissão do CTe  Observação: IE em situação irregular perante o fisco deve rejeitar por esta regra para CTe, CTeOS e GTVe

G110

Obrig. 203 Rej.

Rejeição: CT-e está denegado na base de dados da SEFAZ

- Verificar se CT-e está denegado Retornar Protocolo e data de denegação. [nProt:999999999999999][dhDeneg: AAAA-MM- DDTHH:MM:SS TZD]

G183 N106

Obrig. 205 Rej.

Nos eventos a verificação da situação do CTe denegado será mantida apenas por questão de

compatibilidade com documentos que já existam na base nessa condição.

2 Eliminar o Serviço de Inutilização

O Webservice de Inutilização deixa de existir nas datas de implantação desta NT conforme o ambiente.

O acesso ao Serviço será bloqueado pela SEFAZ Autorizadora, podendo retornar um erro http 404 (Not

found) ou a rejeição 998 – Serviço Desativado

3 Revogação de eventos de Marcação

| 440130 | 57 | Autorizado Redespacho |
| --- | --- | --- |
| 440140 | 57 | Autorizado Redespacho intermediário |
| 440150 | 57 | Autorizado Subcontratação |
| 240150 | 57 e 67 | CTe de Anulação |

4 CTe de Anulação e Substituição na Versão 3.00

O CTe com tipo anulação e substituição deixam de existir na versão 3.00.

A nova sistemática de substituição passa a ser possível apenas na versão 4.00.

As seguintes Regras de Validação devem ser executadas no início das validações de CTe, CTeOS e

GTVe:

Rejeição: Vedado a utilização do CTe de anulação ou substituição na versão 3.00

Se Tipo do CT-e= 2 (Anulação) ou 3 (Substituição), rejeitar o CTe

Obrig. 990 Rej.

Rejeição: Dados do CTe de substituição não são permitidos na versão 3.00

O grupo de dado do CTe de substituição não pode ser informado (grupo: infCteSub) Obrig. 991 Rej.

Todas as regras de validação associadas aos CTe de anulação e substituição perdem o sentido porque

o ambiente de autorização não passará por elas.

6


<!-- página 7 -->

Página 7 de 7

5 Revogação do Evento de Informações da GTV no CTeOS e suas

implicações

Revoga-se o evento de Informações da GTV (em papel) no CTeOS de Transporte de valores para as versões 3.00 e 4.00.  Tipo de evento revogado: 110170.  Em relação as Regras de Validação do CTeOS as seguintes alterações serão aplicadas a versão 3.00 (até sua total desativação) e na versão 4.00:  Regra de Validação revogada:  Se tipo de serviço = Transporte de Valores - Verificar se existe CTe OS autorizado há mais de 45 dias para o mesmo CNPJ do emitente sem que exista pelo menos um evento de Informações da GTV vinculado  Observação: Retornar a chave de acesso do CTe OS mais antigo que causou o bloqueio Observação 2: Essa validação não deve ser aplicada no ambiente de homologação.  Observação 3: A validação não deve ser aplicada a CTe OS de transporte de valores que relacionam GTVe

Facult. 758 Rej. Rejeição: Existe CTe OS de Transporte de Valores autorizado há mais de 45 dias sem informar as GTV [chCTe: 99999999999999999999999999999999999999999 999]

Nova Regra de Validação para Transporte de Valores:  H045a Se o CTe for do tipo Normal ou Substituição e tipo de serviço for igual a Transporte de Valores - O grupo de informações infGTVe DEVE estar informado

Obrig. 927 Rej. Rejeição: Informações da GTVe devem ser preenchidas para CTe OS de transporte de valores

6 Correção exto de Regra do CTeOS

Obrig. 841 Rej. Rejeição: Informação do fretamento é obrigatória para transporte de pessoas

H025 Se o CTe for do tipo Normal ou Substituição e tipo de serviço = Transporte de Pessoas e modal rodoviário e Deverá ser informado o grupo de informações de fretamento (grupo: infFretamento)

7 Retificação de informação do MOC 4.00

O valor de preenchimento da tag CST do grupo ICMSSN deve ser conforme está no schema da versão 4.00 com o valor 90 – Simples Nacional e não 01 – Simples Nacional como saiu no MOC.

A tag correta deverá aceitar apenas o valor 90 – Simples Nacional.

7
