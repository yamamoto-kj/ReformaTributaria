# CTe_Nota_Tecnica_2020_001_NFF_1.05

> Conversão automática do PDF original `CTe_Nota_Tecnica_2020_001_NFF_1.05.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.


<!-- página 1 -->

Projeto Conhecimento de Transporte Eletrônico  Nota Técnica 2020.001

Nota Fiscal Fácil (NFF)

Versão 1.05 – julho de 2021


<!-- página 2 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

Sumário

Controle de Versões ............................................................................................................................. 3

Histórico de Alterações / Cronograma .................................................................................................. 4

1 Resumo ......................................................................................................................................... 5

2 Regra de formação da chave de acesso do CT-e .......................................................................... 5

Chave de acesso.................................................................................................................... 5

3 Alterações de Schema .................................................................................................................. 6

Forma de emissão .................................................................................................................. 6

Emitente do CT-e ................................................................................................................... 6

Criação do grupo de informações do pedido de emissão da NFF .......................................... 7

Autor do evento do CT-e ........................................................................................................ 7

4 Serviço Síncrono de Recepção CT-e (Modelo 57) ......................................................................... 8

5 Serviço Assíncrono de Recepção de CT-e (Modelo 57) .............................................................. 10

6 Serviço de consulta situação do CT-e ......................................................................................... 10

7 Sistema de Registro de Eventos – Parte Geral............................................................................ 11

8 Evento Cancelamento do CT-e ................................................................................................... 12

9 Evento Comprovante de Entrega do CT-e ................................................................................... 12

10 Mensagens de Rejeição .......................................................................................................... 12

Página 2 / 12


<!-- página 3 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

Controle de Versões

Versão Publicação Descrição

| 1.00 | 05/2020 | Versão inicial da NT de integração do CT-e com a NFF |
| --- | --- | --- |

1.01 06/2020 Ajustes RV

| 1.02 | 07/2020 | Novas exceções de regras de validação para a NFF |
| --- | --- | --- |

1.03 07/2020 Regras para geração chave de acesso e numeração

| 1.04 | 01/2021 | Ajuste na regra de validação da série reservada |
| --- | --- | --- |

1.05 07/2021 Ajuste na regra do município do emitente

Página 3 / 12


<!-- página 4 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

Histórico de Alterações / Cronograma

Implantação

Versão Histórico de atualizações Implantação Homologação

Produção

| 1.00 |  |  Alterações no CT-e de transporte de cargas para emissão de documentos |  | - | - |
| --- | --- | --- | --- | --- | --- |
|  |  | fiscais a partir do aplicativo emissor do Regime Especial da Nota Fiscal |  |  |  |
|  |  | Fácil |  |  |  |

1.01  Ajustes RV - -

| 1.02 |  Novas exceções em RV´s para autorização da NFF | - | - |
| --- | --- | --- | --- |

1.03  Alteração na formação da chave de acesso e regra de formação do número do CT-e da NFF - -

| 1.04 |  Ajuste na validação da série reservada | 02/2021 | 03/2021 |
| --- | --- | --- | --- |

Os prazos apresentados serão implementados à critério da UF, portanto, eventualmente a não disponibilização desta NT por alguma UF implica em não participação do Regime Especial da Nota Fiscal Fácil até que a NT seja implantada.  A SEFAZ Virtual RS autorizará de forma centralizada os CT-e do regime especial da NFF gerados pelo aplicativo emissor de NFF. O modelo de autorização seguirá o processo igual da SVC e o protocolo de autorização da NFF terá o tipo autorizador = 7 (SVCRS).

Página 4 / 12


<!-- página 5 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

1 Resumo

O objetivo do Regime Especial Nota Fiscal Fácil (NFF) é tornar o processo de emissão de documentos fiscais eletrônicos, de vendas de mercadorias e prestação de serviços de transportes, mais simples para os contribuintes, deixando a complexidade trazida pela legislação fiscal sob a responsabilidade de um sistema centralizado, disponível no Portal Nacional da NFF, que a partir de sua “inteligência fiscal” possibilita uma emissão fácil e completamente intuitiva do documento.  Para atingir este ambicioso objetivo, as Secretarias de Fazenda dos Estados estão disponibilizando um aplicativo de geração da solicitação de emissão de documentos fiscais, denominado Aplicativo Emissor de Documentos Fiscais Eletrônicos (App NFF), cuja principal funcionalidade é coletar as informações necessárias e suficientes para esta finalidade.  A primeira versão do aplicativo disponibiliza a emissão de documentos fiscais de transporte (CT-e e MDF-e) para o transportador autônomo de cargas (TAC), portanto, faz-se necessária uma nota técnica para adequar o ambiente de autorização do CT-e na autorização desses documentos.  Uma das premissas do projeto NFF é a não rejeição de documentos fiscais originadas no aplicativo emissor, nesse sentido, esta Nota Técnica visa criar condições para que o XML, gerado exclusivamente pelo portal da NFF, seja autorizado em todos os cenários possíveis. Como a geração será em ambiente controlado e ainda, transmitida e assinada pelo e-CNPJ da SEFAZ Virtual, existem as garantias que são necessárias para os controles da emissão do CT-e.

| Para atingir este ambicioso objetivo, as Secretarias de Fazenda dos Estados estão disponibilizando um |  |
| --- | --- |
| aplicativo de geração da solicitação de emissão de documentos fiscais, denominado Aplicativo Emissor |  |
| de Documentos Fiscais Eletrônicos (App NFF), cuja principal funcionalidade é coletar as informações |  |
| necessárias e suficientes para esta finalidade. |  |

| A primeira versão do aplicativo disponibiliza a emissão de documentos fiscais de transporte (CT-e e |  |
| --- | --- |
| MDF-e) para o transportador autônomo de cargas (TAC), portanto, faz-se necessária uma nota técnica |  |
| para adequar o ambiente de autorização do CT-e na autorização desses documentos. |  |

| Uma das premissas do projeto NFF é a não rejeição de documentos fiscais originadas no aplicativo |  |
| --- | --- |
| emissor, nesse sentido, esta Nota Técnica visa criar condições para que o XML, gerado exclusivamente |  |
| pelo portal da NFF, seja autorizado em todos os cenários possíveis. Como a geração será em ambiente |  |
| controlado e ainda, transmitida e assinada pelo e-CNPJ da SEFAZ Virtual, existem as garantias que |  |
| são necessárias para os controles da emissão do CT-e. |  |

2 Regra de formação da chave de acesso do CT-e

Chave de acesso  A chave de acesso do CT-e deverá ser gerada pelo aplicativo da NFF, que controlará a série e a numeração de ambas.  A Chave de Acesso da NFF será composta da seguinte forma:

Código

AAMM da

CPF do

Modelo

Forma de

DV

Número (Dia Emi. +

Série (serie)

Código Numérico

da UF

emissão

TAC

(mod)

emissão

PV + Nro.

DFe)

|  | Quantidade |  | 02 | 04 | 14 | 02 | 03 | 09 | 01 | 08 | 01 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | de |  |  |  |  |  |  |  |  |  |  |
|  | caracteres |  |  |  |  |  |  |  |  |  |  |

 cUF - Código da UF do carregamento do DF-e

 AAMM - Ano e Mês de emissão do CT-e

 CPF- CPF do emitente TAC preenchido com zeros a esquerda.

 mod - Modelo do Documento Fiscal (57)

 serie - Série do Documento Fiscal

o Gerado e controlado por dispositivo

 1 dígito para identificar o Nro. Do dispositivo

 2 dígitos para identificar o ano

Página 5 / 12


<!-- página 6 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

 nCT - Número do Documento Fiscal

o Gerado e controlado sequencialmente por dispositivo:

 2 dígitos do mês da emissão

 2 dígitos do dia da emissão

 5 dígitos sequenciais para o número com reinício diário por dispositivo

 tpEmis - forma de emissão do DF-e

o 3 – Emissão pelo regime especial da NFF

 cCT - Código Numérico que compõe a Chave de Acesso

o Randômico de 8 dígitos

 cDV - Dígito Verificador da Chave de Acesso

o O dígito verificador da chave de acesso do CT-e é baseado em um cálculo do

módulo 11

3 Alterações de Schema

Forma de emissão  A forma de emissão do CT-e modelo 57 passa a aceitar o valor 3 – Regime Especial da NFF na tag tpEmis, consequentemente a chave de acesso passa a poder receber esse valor na posição 35.

| tpEmis | Forma de emissão do CT-e | Preencher com: 1 - Normal; 3 – Regime Especial da NFF 4 - EPEC pela SVC; 5 - Contingência FSDA; 7 - Autorização pela SVC-RS; 8 - Autorização pela SVC-SP. |
| --- | --- | --- |

Emitente do CT-e  O emitente passa a poder ser identificado pelo CPF do transportador autônomo de cargas (TAC), desde que atendidas as regras da NFF. A IE do emitente passa a ser uma tag opcional, que não será informada somente no caso da NFF.

|  | emit | Identificação do Emitente do CT-e | G |  | 1 - 1 |  |
| --- | --- | --- | --- | --- | --- | --- |
| CNPJ |  | CNPJ do emitente | CE | N | 1 - 1 | 14 |
| CPF |  | CPF do emitente (TAC) | CE | N | 1 - 1 | 14 |
| IE |  | Inscrição Estadual do Emitente | E | N | 0 - 1 | 14 |
| IEST |  | Inscrição Estadual do Substituto Tributário | E | N | 0 - 1 | 14 |
| xNome |  | Razão social ou Nome do emitente | E | C | 1 - 1 | 2 - 60 |
| xFant |  | Nome fantasia | E | C | 0 - 1 | 2 - 60 |

Página 6 / 12


<!-- página 7 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

Criação do grupo de informações do pedido de emissão da NFF  O pedido de emissão da NFF existirá somente na hipótese de forma de emissão = 3 e será gerado exclusivamente pelo aplicativo emissor. Essa tag deverá conter todos os campos e valores preenchidos pelo usuário do aplicativo no formato JSON.  A estrutura a seguir será adicionada ao schema do CT-e e do pedido de Evento.

Autor do evento do CT-e  O Schema geral dos eventos passa a aceitar CPF para autor dos eventos de CT-e com forma de emissão Regime Especial da Nota Fiscal Fácil (tpEmis=3).

Página 7 / 12


<!-- página 8 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

4 Serviço Síncrono de Recepção CT-e (Modelo 57)

| Validação do Certificado Digital do Transmissor (protocolo TLS) |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| A08 Se a forma de emissão (tpEmis) do CT-e for Regime Especial da Nota Fiscal Fácil Obrig. 900 Rej. (3): No ambiente de autorização da SVRS: Rejeitar se o certificado de transmissor for diferente do certificado e-CNPJ da SEFAZ Virtual RS |  |  |  |  |
| A09 Se ambiente de autorização diferente da SVRS, rejeitar quando a forma de emissão Obrig. 906 Rej. (tpEmis) do CT-e for Regime Especial da Nota Fiscal Fácil |  |  |  |  |

| Validações do Certificado utilizado na Assinatura Digital do CT-e |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| Se a forma de emissão (tpEmis) do CT-e for Regime Especial da Nota Fiscal Fácil (3): E08 Obrig. 901 Rej. Rejeitar se o certificado de assinatura for diferente do certificado da SEFAZ Virtual RS |  |  |  |  |

| Validações da Assinatura Digital do CT-e |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| CNPJ-Base do Emitente difere do CNPJ-Base do Certificado Digital F03 Obrig. 213 Rej. Exceção: Se a forma de emissão do CT-e for Regime Especial da Nota Fiscal Fácil, o CNPJ de assinatura será o e-CNPJ da SVRS |  |  |  |  |

| Validações das Regras de Negócio CT-e |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| Se Tipo do Ambiente for igual 2 (homologação) e existir remetente, o campo razão social (xNome) deve ser informado com a literal: G002 Obrig. 646 Rej. “CT-E EMITIDO EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL” Exceção: regra não será aplicada na hipótese de Regime Especial da NFF |  |  |  |  |
| Se Tipo do Ambiente for igual 2 (homologação) e existir expedidor, o campo razão social (xNome) deve ser informado com a literal: G003 Obrig. 647 Rej. “CT-E EMITIDO EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL” Exceção: regra não será aplicada na hipótese de Regime Especial da NFF |  |  |  |  |
| Se Tipo do Ambiente for igual 2 (homologação) e existir recebedor, o campo razão social (xNome) deve ser informado com a literal: G004 Obrig. 648 Rej. “CT-E EMITIDO EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL” Exceção: regra não será aplicada na hipótese de Regime Especial da NFF |  |  |  |  |
| Se Tipo do Ambiente for igual 2 (homologação) e existir destinatário, o campo razão social (xNome) deve ser informado com a literal: G005 Obrig. 649 Rej. “CT-E EMITIDO EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL” Exceção: regra não será aplicada na hipótese de Regime Especial da NFF |  |  |  |  |
| A série informada não deve estar na faixa entre 890-899 (reservada) G006 Obrig. 670 Rej. Exceção: regra não será aplicada na hipótese de Regime Especial da NFF |  |  |  |  |

Página 8 / 12


<!-- página 9 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

Código da UF do Emitente difere da UF Autorizadora

G007

Obrig. 226 Rej.

Exceção: regra não será aplicada na hipótese de Regime Especial da NFF

Sigla da UF do Emitente difere da UF Autorizadora

G008

Obrig. 247 Rej.

Exceção: regra não será aplicada na hipótese de Regime Especial da NFF

Se Ambiente de Autorização SVC:

- Tipo de Emissão difere do tpEmis da SVC (7=SVC-RS e 8=SVC-SP)

G012

Obrig. 516 Rej.

Observação: CT-e da forma emissão NFF poderá ser autorizado na SVRS no modo SVC por opção da UF autorizadora

Para CT-e do tipo Normal, complementar ou Substituição, se UF do emitente for diferente da UF de início da prestação e UF de início e fim da prestação forem diferentes de EX:   CFOP deve ser igual a 5932 ou 6932

G052

Obrig. 524 Rej.

Exceção: regra não será aplicada na hipótese de Regime Especial da NFF

Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: - Rejeitar se o CNPJ/CPF do emitente de algum CT-e relacionado for diferente do CNPJ/CPF do emissor indicado no grupo emiDocAnt/CNPJ ou se estiver informado CPF Exceção: na hipótese de Regime Especial da NFF, será admitido CPF

G062

Obrig. 733 Rej.

Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: - Rejeitar se o CNPJ/CPF base do tomador for diferente do CNPJ/CPF base do emissor indicado no grupo emiDocAnt/CNPJ ou emiDocAnt/CPF

G063

Obrig. 745 Rej.

Se Tipo do CT-e= 0 (Normal) ou 3 (Substituição) e informados grupos de informações de documentos eletrônicos (idDocAntEle) em documentos anteriores (docAnt), para cada um dos CT-e´s relacionados: - Validar chave de acesso Retornar a primeira chave inválida e o motivo da rejeição da Chave de Acesso: CNPJ/CPF zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 57, Número zerado, Forma de emissão inválido, UF inválida ou DV inválido) [chCTe: 99999999999999999999999999999999999999999999] [Motivo: XXXXXXXXXXXX]

G065

Obrig. 844 Rej.

Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: - Acessar BD CHAVES CTE (Chave: CNPJ/CPF Emit, Modelo, Série, Nro): - Os CT-e informados em DocAnt (chCTe) devem existir Observação: Retornar a primeira chave do CT-e anterior inexistente

G066

Facult. 748 Rej.

Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: -Acessar BD CHAVES CTE (Chave: CNPJ/CPF Emit, Modelo, Série, Nro): - Os CT-e informados em DocAnt (chCTe) não podem existir com diferença de chave de acesso Retornar a primeira chave do CT-e anterior com chave divergente

G067

Facult. 749 Rej.

Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: -Acessar BD CHAVES CTE (Chave: CNPJ/CPF Emit, Modelo, Série, Nro): - Os CT-e informados em DocAnt (chCTe) não podem estar cancelados ou denegados Observação: Retornar a primeira chave do CT-e anterior com situação inválida

G068

Facult. 750 Rej.

Validar CNPJ Emitente (dígito controle, zeros ou nulo)  Exceção: O CNPJ não será informado se a forma de emissão (tpEmis) do CT-e for Regime Especial da Nota Fiscal Fácil (3), em seu lugar será informado o CPF do TAC, conforme alteração de schema descrita no item 3.3

G125

Obrig. 207 Rej.

IE Emitente deve ser informada (zeros ou nulo) Exceção: A IE não será informada se a forma de emissão (tpEmis) do CT-e for Regime Especial da Nota Fiscal Fácil (3)

G126

Obrig. 229 Rej.

Página 9 / 12


<!-- página 10 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

Se informada IE do emitente (tpEmis diferente de 3): Validar IE Emitente (erro no dígito de controle) Obs.: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE, se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador.

G127

Obrig. 209 Rej.

Se informada IE do emitente (tpEmis diferente de 3): Acessar Cadastro de Emitentes (Chave: UF, IE): - IE emitente não cadastrada

G129

Facult. 230 Rej.

G130 Se informada IE do emitente (tpEmis diferente de 3): - IE Emitente deve estar vinculada ao CNPJ (tratar Regime Especial de IE única)

Obrig. 231 Rej.

G131 Se informada IE do emitente (tpEmis diferente de 3): - Emitente deve estar habilitado na base de dados para emissão do CT-e

Obrig. 203 Rej.

Se informada IE do emitente (tpEmis diferente de 3): - IE emitente deve estar autorizada a emitir CT-e para o modal de transporte informado

G132

Obrig. 585 Rej.

301 ou 205 Den.

Se informada IE do emitente (tpEmis diferente de 3): - Verificar se Emitente em situação irregular perante o Fisco (tratar duplicidade na inserção do CT-e, evitando a inserção de mais de um CT-e denegado)

G133

Obrig.

Município do Emitente diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF é compatível com a sigla da UF informada)  Exceção: regra não será aplicada na hipótese de Regime Especial da NFF

G134

Obrig. 712 Rej.

Acessar BD CTE (Chave: CNPJ/CPF Emit, Modelo, Série, Nro): - Verificar Duplicidade de CT-e com diferença na Chave de Acesso (Campo de Código Numérico difere) Retornar a chave de acesso já autorizada, o número do protocolo e data de autorização [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]

G180

Obrig. 539 Rej.

Acessar BD CTE (Chave: CNPJ/CPF Emit, Modelo, Série, Nro): - Verificar Duplicidade de CT-e Retornar Protocolo e data de autorização. [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD].

G181

Obrig. 204 Rej.

Se a forma de emissão do CT-e (tpEmis) for diferente de Regime Especial da Nota Fiscal Fácil (3): - O grupo de informações do pedido da NFF (infSolicNFF) não pode estar preenchido

G244

Obrig. 902 Rej.

5 Serviço Assíncrono de Recepção de CT-e (Modelo 57)

| Validações de Forma Aplicadas ao CT-e |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| D09 Rejeitar se no lote existir CT-e que possua a forma de emissão (tpEmis) do Regime Obrig. 903 Rej. Especial da Nota Fiscal Fácil (3) |  |  |  |  |

6 Serviço de consulta situação do CT-e

| Validações das Regras de Negócio da Consulta Situação |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| J04 - Validar chave de acesso Obrig. 236 Rej. Retornar motivo da rejeição da Chave de Acesso: CNPJ/CPF zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 57/67, Número zerado, Forma de emissão inválido, UF inválida ou DV inválido) [Motivo: XXXXXXXXXXXX] |  |  |  |  |
| J05 Acesso BD CT-e (Chave: CNPJ/CPF Emit, Modelo, Série, Nro): Obrig. 217 Rej. - Verificar se CT-e não existe |  |  |  |  |

Página 10 / 12


<!-- página 11 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

Observação: SE o CT-e não existir, deverá ser verificado em BD CTE-EVENTOS (Chave:CNPJ/CPF Emit, Modelo, Série, Nro obtidos na chave de acesso do CT-e): - Verificar se existe EPEC para a chave natural do CT-e: Se existir deverá ser retornado apenas o procEvento

7 Sistema de Registro de Eventos – Parte Geral

| # | Regra de Validação | Crítica | Msg | Efeito |
| --- | --- | --- | --- | --- |
| A08 Se a forma de emissão (tpEmis) da chave de acesso do CT-e for Regime Especial da Obrig. 904 Rej. Nota Fiscal Fácil (3): Rejeitar se o certificado de transmissor for diferente do certificado e-CNPJ da SEFAZ Virtual RS para os eventos do emissor (por exemplo: Cancelamento, Comprovante de entrega e Cancelamento do Comprovante de entrega) |  |  |  |  |

| Validações da Assinatura Digital do Evento |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| CNPJ-Base do Autor difere do CNPJ-Base do Certificado Digital F03 Exceção: Se a forma de emissão do CT-e for Regime Especial da Nota Fiscal Fácil, o Obrig. 213 Rej. CNPJ de assinatura DEVERÁ ser o e-CNPJ da SVRS para os eventos do emissor (por exemplo: Cancelamento, Comprovante de Entrega e Canc. Comprovante de entrega) |  |  |  |  |

| Validações das Regras de Negócio dos Eventos – Parte Geral |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| L04 Validar CNPJ do autor do evento (DV ou zeros) Obrig. 627 Rej. Exceção: Se o evento for de emissor (por exemplo: Cancelamento, Comprovante de entrega, Canc. Comprovante de Entrega) quando a forma de emissão do CT-e (tpEmis) for Regime Especial da Nota Fiscal Fácil (3), no lugar do CNPJ será informado o CPF do TAC emitente, conforme alteração de schema descrita no item 3.5 |  |  |  |  |
| L04c Se forma de emissão da chave de acesso do CT-e for Regime Especial da Nota Fiscal Obrig. 905 Rej. Fácil e o tipo de evento for do emissor: - Validar CPF do autor do evento (DV ou zeros) |  |  |  |  |
| L10 - Validar chave de acesso do CT-e Obrig. 236 Rej. Retornar motivo da rejeição da Chave de Acesso: CNPJ/CPF zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 57/67, Número zerado, Forma de emissão inválido, UF inválida ou DV inválido) [Motivo: XXXXXXXXXXXX] |  |  |  |  |
| L14 Se evento do emissor verificar se CNPJ/CPF do Autor diferente do CNPJ/CPF da Obrig. 632 Rej. chave de acesso do CT-e |  |  |  |  |
| L17 Se evento exige CT-e: Obrig. 217 Rej. Acesso BD CT-e (Chave: CNPJ/CPF Emit, Modelo, Série, Nº): - Verificar se CT-e não existe |  |  |  |  |
| L23 Se a forma de emissão do CT-e (tpEmis) for diferente de Regime Especial da Nota Obrig. 902 Rej. Fiscal Fácil (3): - O grupo de informações do pedido de registro de evento da NFF (infSolicNFF) não pode estar preenchido |  |  |  |  |

Página 11 / 12


<!-- página 12 -->

Projeto Conhecimento de Transporte Eletrônico NT 2020.001 - NFF

8 Evento Cancelamento do CT-e

| Validações das Regras Específicas |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| M03 Emitente deve estar habilitado na base de dados para emissão do CT-e Obrig. 203 Rej. Exceção: Esta regra não será aplicada quando a forma de emissão do CT-e (tpEmis) for Regime Especial da Nota Fiscal Fácil (3) |  |  |  |  |
| M04 Verificar Situação Fiscal irregular do Emitente Obrig. 240 Rej. Exceção: Esta regra não será aplicada quando a forma de emissão do CT-e (tpEmis) for Regime Especial da Nota Fiscal Fácil (3) |  |  |  |  |

9 Evento Comprovante de Entrega do CT-e

| Validações das Regras Específicas |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| M11 Se o CT-e for do tipo de serviço diferente de Normal Obrig. 871 Rej. O grupo infEntrega não deve ser informado Exceção: Esta regra não será aplicada quando a forma de emissão do CT-e (tpEmis) for Regime Especial da Nota Fiscal Fácil (3) e o CT-e for de Subcontratação |  |  |  |  |

10 Mensagens de Rejeição

| CÓDIGO | MOTIVOS DE NÃO ATENDIMENTO DA SOLICITAÇÃO |
| --- | --- |
| 733 Rejeição: Emitente do documento anterior deve ser o mesmo indicado no grupo emiDocAnt |  |
| 745 Rejeição: CPF/CNPJ base do tomador deve ser igual ao CPF/CNPJ base indicado no grupo emiDocAnt |  |
| 900 Rejeição: CT-e do Regime Especial da Nota fiscal fácil deve ser transmitido exclusivamente pelo e-CNPJ da SVRS |  |
| 901 Rejeição: CT-e do Regime Especial da Nota fiscal fácil deve ser assinado exclusivamente pelo e-CNPJ da SVRS |  |
| 902 Rejeição: Grupo de informações do pedido de emissão da NFF deve ser preenchido apenas para forma de emissão NFF |  |
| 903 Rejeição: Lote de CT-e não pode conter CT-e do Regime Especial da Nota Fiscal Fácil |  |
| 904 Rejeição: Evento de emitente do CT-e do Regime Especial da Nota fiscal fácil deve ser transmitido exclusivamente pelo e-CNPJ da SVRS |  |
| 905 Rejeição: CPF do autor inválido |  |
| 906 Rejeição: NFF autorizada apenas pela SVRS |  |

Página 12 / 12
