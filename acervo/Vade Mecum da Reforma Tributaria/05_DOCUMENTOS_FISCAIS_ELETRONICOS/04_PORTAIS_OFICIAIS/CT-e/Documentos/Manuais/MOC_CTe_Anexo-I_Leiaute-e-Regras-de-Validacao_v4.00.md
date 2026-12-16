# MOC_CTe_Anexo-I_Leiaute-e-Regras-de-Validacao_v4.00

> Conversão automática do PDF original `MOC_CTe_Anexo-I_Leiaute-e-Regras-de-Validacao_v4.00.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.


<!-- página 1 -->

Projeto Conhecimento de Transporte Eletrônico  Manual de Orientação do Contribuinte

Anexo I – Leiaute e Regras de Validação do CTe

Versão 4.00 – agosto de 2022


<!-- página 2 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Sumário

Controle de Versões ..................................................................................................... 3

Histórico de Alterações / Cronograma .......................................................................... 4

1 Introdução ............................................................................................................. 5

2 Regras de Validação do CTe ................................................................................. 6

2.1 Regras de Validação do CTe (Modelo 57) ...................................................... 6

2.2 Regras de Validação do CTe OS (Modelo 67) .............................................. 30

2.3 Regras de Validação da GTVe (Modelo 64).................................................. 43

3 Leiaute do CTe de Transporte de Carga (Modelo 57) .......................................... 51

3.1 Leiaute do Modal Rodoviário ........................................................................ 75

3.2 Leiaute do Modal Aéreo ................................................................................ 75

3.3 Leiaute do Modal Ferroviário ........................................................................ 78

3.4 Leiaute do Modal Aquaviário ........................................................................ 79

3.5 Leiaute do Modal Dutoviário ......................................................................... 80

3.6 Leiaute do Multimodal ................................................................................... 81

3.7 Expressões Regulares e Valores de Domínio do Modelo 57 ........................ 81

5 Leiaute do CTe de Outros Serviços (Modelo 67) ................................................. 85

5.1 Leiaute do Modal Rodoviário OS .................................................................. 95

5.2 Expressões Regulares e Valores de Domínio do Modelo 67 ........................ 96

6 Leiaute da GTVe (Modelo 64) ............................................................................ 100

6.1 Expressões Regulares e Valores de Domínio do Modelo 64 ...................... 107

2


<!-- página 3 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Controle de Versões

Versão Publicação Descrição

| 4.00 | 08/2022 |  | Criação deste manual como documento anexo do MOC. Corresponde ao |  |
| --- | --- | --- | --- | --- |
|  |  |  | Anexo I do MOC 4.00, que trata do leiaute do CTe. |  |

3


<!-- página 4 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Histórico de Alterações / Cronograma

Implantação

Versão Histórico de atualizações Implantação Homologação

Produção

| 4.00 |  | Consolidação das Notas Técnicas do MOC 3.00b |  | 04/2023 | 06/2023 |
| --- | --- | --- | --- | --- | --- |
|  |  | Eliminação do SOAP Header dos Webservices |  |  |  |
|  |  | Eliminação da Denegação e do CTe de Anulação |  |  |  |
|  |  | Eliminação do Serviço de Autorização Assíncrono |  |  |  |
|  |  | Ampliação do Nro Seq dos Eventos |  |  |  |
|  |  | Eliminação do serviço de inutilização |  |  |  |

4


<!-- página 5 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

1 Introdução

Este documento é parte integrante do Manual de Orientação do Contribuinte (MOC) e

tem por objetivo a definição do leiaute do CTe e suas regras de validação dos modelos

57, 67 e 64.

O Manual de Orientação do Contribuinte 4.00 é composto pelos seguintes documentos:

 MOC – Visão Geral

 MOC – Anexo I – Leiaute e Regras de Validação do CTe

 MOC – Anexo II – Manual de Especificações Técnicas do DACTE

5


<!-- página 6 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

2 Regras de Validação do CTe

2.1 Regras de Validação do CTe (Modelo 57) As validações descritas a seguir aplicam-se ao CTe enviado ao serviço de recepção de CT-e (MOC Visão Geral).

| Grupo | Descrição |
| --- | --- |
| D | Validação do Certificado de Assinatura |
| E | Validação da Assinatura Digital |
| E-1 | Validação da Assinatura Digital (Regime Especial NFF) |
| E-2 | Validação da Assinatura Digital (PAA) |

| # | Regra de Validação | Aplic | cStat | Efeito | Mensagem |
| --- | --- | --- | --- | --- | --- |
| Validações Gerais |  |  |  |  |  |
| G001 Verificar se o tipo do ambiente do CTe difere do ambiente do Web Service Obrig. 252 Rej. Rejeição: Ambiente informado diverge do Ambiente de recebimento |  |  |  |  |  |
| G002 Se Tipo do Ambiente for igual 2 (homologação) e existir remetente, o campo razão Obrig. 646 Rej. Rejeição: CTe emitido em ambiente de homologação com Razão social (xNome) deve ser informado com a literal: Social do remetente diferente de CTE EMITIDO EM AMBIENTE “CTE EMITIDO EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL” DE HOMOLOGACAO - SEM VALOR FISCAL Exceção: regra não será aplicada na hipótese de Regime Especial da NFF |  |  |  |  |  |
| G003 Se Tipo do Ambiente for igual 2 (homologação) e existir expedidor, o campo razão Obrig. 647 Rej. Rejeição: CTe emitido em ambiente de homologação com Razão social (xNome) deve ser informado com a literal: Social do expedidor diferente de CTE EMITIDO EM AMBIENTE “CTE EMITIDO EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL” DE HOMOLOGACAO - SEM VALOR FISCAL Exceção: regra não será aplicada na hipótese de Regime Especial da NFF |  |  |  |  |  |
| G004 Se Tipo do Ambiente for igual 2 (homologação) e existir recebedor, o campo razão Obrig. 648 Rej. Rejeição: CTe emitido em ambiente de homologação com Razão social (xNome) deve ser informado com a literal: Social do recebedor diferente de CTE EMITIDO EM AMBIENTE “CTE EMITIDO EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL” DE HOMOLOGACAO - SEM VALOR FISCAL Exceção: regra não será aplicada na hipótese de Regime Especial da NFF |  |  |  |  |  |
| G005 Se Tipo do Ambiente for igual 2 (homologação) e existir destinatário, o campo razão Obrig. 649 Rej. Rejeição: CTe emitido em ambiente de homologação com Razão social (xNome) deve ser informado com a literal: Social do destinatário diferente de CTE EMITIDO EM AMBIENTE “CTE EMITIDO EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL” DE HOMOLOGACAO - SEM VALOR FISCAL |  |  |  |  |  |

Página 6 / 110


<!-- página 7 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Exceção: regra não será aplicada na hipótese de Regime Especial da NFF

Obrig. 670 Rej. Rejeição: Série utilizada não permitida no webservice

G006 A série informada não deve estar na faixa entre 890-899 (reservada) Exceção: regra não será aplicada na hipótese de Regime Especial da NFF

Obrig. 247 Rej. Rejeição: Sigla da UF do Emitente diverge da UF autorizadora

G007 Sigla da UF do Emitente difere da UF da Chave de Acesso Exceção: regra não será aplicada na hipótese de Regime Especial da NFF

G008 Se forma de emissão do CTe for diferente de 5 (FS-DA): dhCont e xJust não devem ser informados

Obrig. 586 Rej. Rejeição: Data e Justificativa de entrada em contingência não devem ser informadas para tipo de emissão diferente de FS-DA. G009 Se forma de emissão do CTe for igual a 5 (FS-DA): dhCont e xJust devem ser informados

Obrig. 587 Rej. Rejeição: Data e Justificativa de entrada em contingência devem ser informadas G010 Se Data de entrada em contingência estiver informada, esta deve ser menor ou igual à data de emissão

Obrig. 588 Rej. Rejeição: Data de entrada em contingência posterior a data de emissão. G011 Se Ambiente de Autorização SVC: - Tipo de Emissão difere do tpEmis da SVC (7=SVC-RS e 8=SVC-SP)  Observação: CTe da forma emissão NFF poderá ser autorizado na SVRS no modo SVC por opção da UF autorizadora

Obrig. 516 Rej. Rejeição: O tpEmis informado é incompatível com SVC-[SP/RS]

Obrig. 517 Rej. Rejeição: CTe informado em SVC deve ser Normal

G012 Se ambiente de Autorização SVC: - Não aceitar tipo de CTe diferente de 0 (Normal)

G013 Chave de acesso inválida (modelo diferente de 57) Obrig. 732 Rej. Rejeição: Chave de acesso inválida (modelo diferente de 57)

Obrig. 227 Rej. Rejeição: Erro na composição do Campo ID

G014 Verificar Campo ID: - Falta literal "CTe" - Chave de Acesso do campo ID difere da concatenação dos campos correspondentes

G015 Dígito Verificador inválido da Chave de acesso resultante da concatenação dos campos correspondentes

Obrig. 253 Rej. Rejeição: Dígito Verificador da chave de acesso composta inválido G016 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição): deve existir o grupo de CTe Normal

Obrig. 458 Rej. Rejeição: Grupo de CTe normal não informado para CTe normal

G017 Se Tipo do CTe= 1 (Complemento): deve existir o grupo de CTe complementar Obrig. 459 Rej. Rejeição: Grupo de CTe complementar não informado para CTe complementar G018 Tomador do serviço informado como remetente, mas inexiste remetente Obrig. 460 Rej. Rejeição: Não informado os dados do remetente indicado como tomador do serviço G019 Tomador do serviço informado como expedidor, mas inexiste expedidor Obrig. 461 Rej. Rejeição: Não informado os dados do expedidor indicado como tomador do serviço G020 Tomador do serviço informado como recebedor, mas inexiste recebedo Obrig. 462 Rej. Rejeição: Não informado os dados do recebedor indicado como tomador do serviço G021 Tomador do serviço informado como destinatário, mas inexiste destinatário Obrig. 463 Rej. Rejeição: Não informado os dados do destinatário indicado como tomador do serviço G022 Se indicador de tomador for igual a Contribuinte (indIEToma=1): - Rejeitar se o tomador indicado (toma3 ou toma4) não possuir informação da IE ou

Obrig. 481 Rej. Rejeição: IE deve ser informada para tomador Contribuinte

Página 7 / 110


<!-- página 8 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

se estiver informado “ISENTO”

Obrig. 482 Rej. Rejeição: IE do tomador isento deve ser preenchida com “ISENTO”

G023 Se indicador de tomador for igual a Isento de Inscrição (indIEToma=2): - Rejeitar se o tomador indicado (toma3 ou toma4) não possuir informação de IE ou se estiver informada diferente do literal “ISENTO"

Obrig. 617 Rej. Rejeição: UF do tomador não aceita ISENTO com Inscrição Estadual

G024 Rejeitar quando informado tomador como Contribuinte Isento de Inscrição Estadual (indIEToma=2) em UF que não permite esta situação, conforme abaixo: - AM, BA, CE, GO, MG, MS, MT, PE, RN, SE, SP

Validações dos Modais

Obrig. 579 Rej. Rejeição: Versão informada para o modal não suportada

G025 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição): - Verificar se a Versão do modal de transporte é suportada

Obrig. 580 Rej. Rejeição: Falha no Schema XML específico para o modal

G026 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição): - Verificar Schema XML conforme o modal de transporte (parte específica do modal de transporte)

Obrig. 581 Rej. Rejeição: Campo Valor da Carga deve ser informado para o modal

G027 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição): - O Valor Total da Carga &lt;vCarga&gt; deve ser informado para modal de transporte diferente de Dutoviário

Obrig. 526 Rej. Rejeição: Preencher informações dos containers somente para redespacho intermediário e serviço vinculado a multimodal

G028 Se CTe do tipo normal ou substituição, modal Aquaviário e tipo de serviço for igual a Redespacho Intermediário / Serviço vinculado a multimodal: - Exigir preenchimento do grupo de informações de detalhamento dos containers no modal Aquaviário

Validações do Tráfego Mútuo (Modal Ferroviário)

Obrig. 582 Rej. Rejeição: Grupo Tráfego Mútuo deve ser informado

G029 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), modal = ferroviário e &lt;tpTraf=1&gt; (tráfego mútuo), - O grupo Tráfego Mútuo &lt;trafMut&gt; deve ser informado

Obrig. 583 Rej. Rejeição: Ferrovia emitente deve ser a de origem quando respFat=1

G030 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), modal = ferroviário, o responsável pelo faturamento for a ferrovia de origem (&lt;respFat=1&gt;) - A ferrovia emitente do CTe &lt;ferrEmi&gt; deve ser igual a 1 (ferrovia de origem).

Obrig. 584 Rej. Rejeição: Referenciar o CTe que foi emitido pela ferrovia de origem

G031 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), modal = ferroviário e o responsável pelo faturamento for a ferrovia de destino &lt;respFat=2&gt; - Deve ser referenciado o CTe &lt;chCTeFerroOrigem&gt; emitido pela ferrovia de origem

Obrig. 842 Rej. Rejeição: Chave de acesso do CTe da Ferrovia de Origem inválida

G032 - Validar chave de acesso do CTe da Ferrovia de Origem Retornar motivo da rejeição da Chave de Acesso: CNPJ zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 57, Número zerado, Tipo de emissão inválido, UF inválida ou DV inválido) [Motivo: XXXXXXXXXXXX]

Facult. 709 Rej. Rejeição: CTe da Ferrovia de Origem referenciado inexistente na base de dados da SEFAZ

G033 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), modal = ferroviário e informado CTe emitido pela ferrovia de origem &lt;chCTeFerroOrigem&gt; - Acessar BD CHAVES CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro):

Página 8 / 110


<!-- página 9 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

- O CTe da Ferrovia de Origem deve existir

Facult. 710 Rej. Rejeição: CTe da Ferrovia de Origem referenciado existe com diferença de chave de acesso

G034 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), modal = ferroviário e informado CTe emitido pela ferrovia de origem &lt;chCTeFerroOrigem&gt; - O CTe da Ferrovia de Origem (chCTeFerroOrigem) não pode existir com diferença na chave de acesso

Facult. 711 Rej. Rejeição: CTe da Ferrovia de Origem referenciado não pode estar cancelado

G035 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), modal = ferroviário e informado CTe emitido pela ferrovia de origem &lt;chCTeFerroOrigem&gt; -Acessar BD CHAVES CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro): - O CTe da Ferrovia de Origem não pode estar cancelado

Validações dos Documentos Transportados

G036 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e Tipo de Serviço for DIFERENTE de Redespacho Intermediário ou Serviço Vinculado a Multimodal: - O grupo de Documentos Transportados (infDoc) deve ser informado.

Obrig. 693 Rej. Rejeição: Grupo Documentos Transportados deve ser informado para tipo de serviço diferente de redespacho intermediário e serviço vinculado a multimodal G037 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e Tipo de Serviço for IGUAL a Redespacho Intermediário ou Serviço Vinculado a Multimodal: - O grupo de Documentos Transportados (infDoc) não deve ser informado.

Obrig. 694 Rej. Rejeição: Grupo Documentos Transportados não pode ser informado para tipo de serviço redespacho intermediário e serviço vinculado a multimodal G038 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informado grupo informação de documentos (infDoc): Quantidade de documentos informados (infNF/infNFe/infOutros) não pode ultrapassar 2000 documentos

Obrig. 601 Rej. Rejeição: Quantidade de documentos informados no remetente excede limite de 2000

Obrig. 527 Rej. Rejeição: NFe duplicada no CTe [chNFe: 99999999999999999999999999999999999999999999]

G039 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informados grupos de informações de documentos (infDoc) e NFe (infNFe) - Verificar se existe alguma chave de acesso de NFe duplicada no CTe Retornar a chave duplicada

Obrig. 843 Rej. Rejeição: Chave de acesso da NFe transportada inválida

G040 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informados grupos de informações de documentos (infDoc) e NFe (infNfe), para cada uma das NFe´s relacionadas: - Validar chave de acesso Retornar a primeira chave inválida e o motivo da rejeição da Chave de Acesso: CNPJ / CPF zerado ou inválido, Ano &lt; 2005 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 55, Número zerado, Tipo de emissão inválido, UF inválida ou DV inválido) [chNFe: 99999999999999999999999999999999999999999999] [Motivo: XXXXXXXXXXXX]

Facult. 661 Rej. Rejeição: NFe inexistente na base de dados da SEFAZ

G041 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informados grupos de informações de documentos (infDoc) e NFe (infNfe), para cada uma das NFe´s relacionadas: - Acessar BD CHAVES NFE (Chave: UF, CNPJ/CPF Emit, Modelo, Série, Nro): - A NFe deve existir Retornar a primeira chave de acesso de NFe inexistente. Exceção: NFe em contingência fica dispensada dessa validação (verificar tpEmis

Página 9 / 110


<!-- página 10 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

da chave de acesso da NFe)

Facult. 662 Rej. Rejeição: NFe com diferença de Chave de Acesso

G042 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informados grupos de informações de documentos (infDoc) e NFe (infNfe), para cada uma das NFe´s relacionadas: - Acessar BD CHAVES NFE (Chave: UF, CNPJ/CPF Emit, Modelo, Série, Nro): - A NFe não pode existir com diferença de chave de acesso Retornar a primeira chave de acesso de NFe com situação inválida.

Facult. 652 Rej. Rejeição: NFe não pode estar cancelada ou denegada

G043 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informados grupos de informações de documentos (infDoc) e NFe (infNfe), para cada uma das NFe´s relacionadas: - Acessar BD CHAVES NFE (Chave: UF, CNPJ/CPF Emit, Modelo, Série, Nro): - A NFe não pode estar cancelada ou denegada Retornar a primeira chave de acesso de NFe com situação inválida.

Obrig. 540 Rej. Rejeição: Grupo de documentos informado inválido para remetente que emite NFe

G044 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), Tipo de Serviço for DIFERENTE de Redespacho Intermediário ou Serviço Vinculado, modal diferente de DUTOVIÁRIO e informado CNPJ do Remetente (rem) com UF início da prestação diferente da UF de fim da prestação: - Verificar se o CNPJ do remetente do CTe está habilitado para emissão de NFe  Observação: Se CNPJ estiver habilitado o grupo de documentos NF em papel (infDoc/infNF) NÃO deve estar preenchido.

Obrig. 813 Rej. Rejeição: Tipo de Documento inválido para operação interestadual

G045 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), Operação interestadual e informados grupos de informações de documentos (infDoc) com infOutros preenchido, para cada um dos documentos relacionados:  - Verificar Tipo do Documento (tpDoc) informado é NC-e SAT (59) ou NFC-e (65).

Validações de Valores

Obrig. 650 Rej. Rejeição: Valor total do serviço superior ao limite permitido (R$ 9.999.999,99)

G046 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição): - Verificar se valor total do serviço não ultrapassa limite de R$ 9.999.999,99  Observação: A SEFAZ poderá aumentar o limite para contribuintes que operam com valores acima desse teto.

Obrig. 675 Rej. Rejeição: Valor do imposto não corresponde à base de cálculo X alíquota

G047 - Verificar se Valor do ICMS corresponde ao Valor da base de cálculo X Aliquota.  Observação: Aplicar a regra de acordo com o grupo de informações de imposto informado (infCte/imp/ICMS). Considerar uma tolerância de R$ 0,01 para mais ou para menos.

Obrig. 531 Rej. Rejeição: Valor a receber deve ser menor ou igual Valor da Prestação

G048 Valor a receber (vRec) deve ser menor ou igual ao Valor da Prestação do Serviço (vtPrest)

Página 10 / 110


<!-- página 11 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Validações do CFOP

Obrig. 676 Rej. Rejeição: CFOP informado inválido

G049 - Verificar se o CFOP informado pertence a operação de transporte. Observação: Verificar a relação de CFOP válidos no item 12 do MOC Visão Geral

Obrig. 519 Rej. Rejeição: CFOP inválido para operação

G050 Verificar o CFOP informado considerando a seguinte matriz: Se UF de início da prestação = UF de fim de prestação (e UF fim &lt;&gt; EX) CFOP deve iniciar por 5 Se UF de início da prestação &lt;&gt; UF de fim da prestação (e UF fim &lt;&gt; EX) CFOP deve iniciar por 6 Se UF fim de prestação = EX CFOP deve iniciar por 7

Obrig. 524 Rej. Rejeição: CFOP inválido, informar 5932 ou 6932

G051 Se UF do emitente for diferente da UF de início da prestação e UF de início e fim da prestação forem diferentes de EX:  CFOP deve ser igual a 5932 ou 6932  Exceção: regra não será aplicada na hipótese de Regime Especial da NFF

Obrig. 908 Rej. Rejeição: CFOP inválido, não informar 5932 ou 6932

G052 Se UF do emitente for igual a UF de início da prestação e UF de início e fim da prestação forem diferentes de EX:   CFOP não pode ser 5932 ou 6932  Exceção: regra não será aplicada na hipótese de Regime Especial da NFF

Validações do Redespacho Intermediário e Serviço Vinculado a Multimodal

G053 Remetente deverá ser informado para tipo de serviço diferente de redespacho intermediário ou Serviço vinculado a multimodal

Obrig. 469 Rej. Rejeição: Remetente deve ser informado para tipo de serviço diferente de redespacho intermediário ou Serviço vinculado a multimodal G054 Destinatário deverá ser informado para tipo de serviço diferente de redespacho intermediário ou Serviço vinculado a multimodal

Obrig. 470 Rej. Rejeição: Destinatário deve ser informado para tipo de serviço diferente de redespacho intermediário ou serviço vinculado a multimodal G055 Expedidor deverá ser informado para tipo de serviço de redespacho intermediário e Serviço vinculado a multimodal

Obrig. 474 Rej. Rejeição: Expedidor deve ser informado para tipo de serviço de redespacho intermediário e serviço vinculado a multimodal G056 Recebedor deverá ser informado para tipo de serviço de redespacho intermediário e Serviço vinculado a multimodal

Obrig. 475 Rej. Rejeição: Recebedor deve ser informado para tipo de serviço de redespacho intermediário e serviço vinculado a multimodal G057 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e Tipo de Serviço = “Serviço Vinculado a Multimodal” deve ser referenciado pelo menos um CTe autorizado pelo OTM (infServVinc/infCTeMultimodal/chCTeMultimodal)

Obrig. 651 Rej. Rejeição: Referenciar o CTe Multimodal que foi emitido pelo OTM

Obrig. 814 Rej. Rejeição: Não devem ser informados CTe Multimodais para Tipo de Serviço diferente de Serviço Vinculado a Multimodal

G058 Se Tipo de Serviço diferente de “Serviço Vinculado a Multimodal”, não deve ser referenciado nenhum CTe autorizado por OTM (infServVinc/infCTeMultimodal/chCTeMultimodal)

G059 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e Tipo de Serviço for IGUAL a Redespacho / Redespacho Intermediário / Subcontratação: - O grupo de Documentos Anteriores (docAnt) deve ser informado

Obrig. 521 Rej. Rejeição: Os documentos de transporte anterior devem ser informados para os tipos de serviço Subcontratação, Redespacho e Redespacho Intermediário G060 Se estiver informado o grupo de documentos anteriores: Obrig. 747 Rej. Rejeição: Documentos anteriores informados para Tipo de Serviço

Página 11 / 110


<!-- página 12 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

- Rejeitar se o CTe estiver com tipo de serviço Normal (tpServ=0) Normal

Obrig. 543 Rej. Rejeição: Chave de CTe duplicada em documentos anteriores

G061 Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: - Verificar se existe alguma chave de acesso de CTe duplicada nos documentos anteriores. Retornar a chave duplicada

Obrig. 733 Rej. Rejeição: Emitente do documento anterior deve ser o mesmo indicado no grupo emiDocAnt

G062 Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: - Rejeitar se o CNPJ do emitente de algum CTe relacionado for diferente do CNPJ do emissor indicado no grupo emiDocAnt/CNPJ ou se estiver informado CPF Exceção: na hipótese de Regime Especial da NFF, será admitido CPF

Obrig. 745 Rej. Rejeição: CPF/CNPJ base do tomador deve ser igual ao CPF/CNPJ base indicado no grupo emiDocAnt

G063 Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: - Rejeitar se o CNPJ base/CPF do tomador for diferente do CNPJ base/CPF do emissor indicado no grupo emiDocAnt/CNPJ ou emiDocAnt/CPF

Obrig. 746 Rej. Rejeição: Tipo de Serviço inválido para o tomador informado

G064 Se Tipo do CTe= 0 (Normal) e tomador do serviço for emitente de CTe (verificar Cadastro de Emitentes), for contribuinte do ICMS (indIEToma=1) e diferente do CNPJ Base do Remetente ou Destinatário: - Rejeitar se o tipo de serviço informado for Normal (tpServ=0) Observação: Nas prestações de serviço que o tomador figurar como não contribuinte, indIEToma deve ser informado com 9, mesmo que exista uma Inscrição Estadual para o mesmo.

Obrig. 844 Rej. Rejeição: Chave de acesso do CTe anterior inválida

G065 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informados grupos de informações de documentos eletrônicos (idDocAntEle) em documentos anteriores (docAnt), para cada um dos CTe´s relacionados: - Validar chave de acesso Retornar a primeira chave inválida e o motivo da rejeição da Chave de Acesso: CNPJ/CPF zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 57, Número zerado, Forma de emissão inválido, UF inválida ou DV inválido) [chCTe: 99999999999999999999999999999999999999999999] [Motivo: XXXXXXXXXXXX]

Facult. 748 Rej. Rejeição: CTe referenciado em documentos anteriores inexistente na base de dados da SEFAZ

G066 Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: - Acessar BD CHAVES CTE (Chave: UF, CNPJ/CPF Emit, Modelo, Série, Nro): - Os CTe informados em DocAnt (chCTe) devem existir Observação: Retornar a primeira chave do CTe anterior inexistente

Facult. 749 Rej. Rejeição: CTe referenciado em documentos anteriores existe com diferença de chave de acesso

G067 Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: -Acessar BD CHAVES CTE (Chave: UF, CNPJ/CPF Emit, Modelo, Série, Nro):

Página 12 / 110


<!-- página 13 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

- Os CTe informados em DocAnt (chCTe) não podem existir com diferença de chave de acesso Retornar a primeira chave do CTe anterior com chave divergente G068 Se estiver informado o grupo de documentos eletrônicos (idDocAntEle) em documentos anteriores: -Acessar BD CHAVES CTE (Chave: UF, CNPJ/CPF Emit, Modelo, Série, Nro): - Os CTe informados em DocAnt (chCTe) não podem estar cancelados Observação: Retornar a primeira chave do CTe anterior com situação inválida

Facult. 750 Rej. Rejeição: CTe referenciado em documentos anteriores não pode estar cancelado

Facult. 832 Rej. Rejeição: Município de início e fim de prestação do CTe de subcontratação devem ser iguais ao CTe subcontratado

G069 Se o tipo de serviço for igual a Subcontratação: - Os CTe informados em DocAnt (chCTe) devem possuir o mesmo código de município de início e fim de prestação do CTe de subcontratação Observação: Retornar a primeira chave do CTe anterior com situação inválida A validação será possível somente para chaves de acesso que existam na base de dados da SEFAZ Autorizadora

Obrig. 714 Rej. Rejeição: Chave de CTe duplicada na relação de CTe Multimodal

G070 Se estiver informado o grupo de CTe multimodal no serviço vinculado: - Verificar se existe alguma chave de acesso de CTe duplicada na relação de multimodais. Retornar a chave duplicada

Obrig. 845 Rej. Rejeição: Chave de acesso do CTe multimodal inválida

G071 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informado grupo de informações dos CTe multimodais vinculados (infCTeMultimodal), para cada um dos CTe´s relacionados (chCTeMultimodal): - Validar chave de acesso Retornar a primeira chave inválida e o motivo da rejeição da Chave de Acesso: CNPJ zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 57, Número zerado, Tipo de emissão inválido, UF inválida ou DV inválido) [chCTe: 99999999999999999999999999999999999999999999] [Motivo: XXXXXXXXXXXX]

Facult. 690 Rej. Rejeição: CTe multimodal referenciado inexistente na base de dados da SEFAZ [chCTe: 99999999999999999999999999999999999999999999]

G072 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e Tipo de Serviço = “Serviço Vinculado a Multimodal” - Acessar BD CHAVES CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro): - Os CTe multimodal referenciados (chCTeMultimodal) devem existir Retornar a primeira chave do CTe Multimodal inexistente

Facult. 691 Rej. Rejeição: CTe multimodal referenciado existe com diferença de chave de acesso [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]

G073 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e Tipo de Serviço = “Serviço Vinculado a Multimodal” -Acessar BD CHAVES CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro): - Os CTe multimodal referenciados (chCTeMultimodal) não podem existir com diferença de chave de acesso Retornar a primeira chave do CTe Multimodal com chave divergente

G074 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e Tipo de Serviço = “Serviço Vinculado a Multimodal”

Facult. 692 Rej. Rejeição: CTe multimodal referenciado não pode estar cancelado [chCTe: 99999999999999999999999999999999999999999999]

Página 13 / 110


<!-- página 14 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

-Acessar BD CHAVES CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro): - Os CTe multimodal referenciados (chCTeMultimodal) não podem estar cancelados Retornar a primeira chave do CTe Multimodal com situação inválida G075 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e Tipo de Serviço = “Serviço Vinculado a Multimodal” O CNPJ-Base do Tomador deve ser igual ao CNPJ-Base do Emitente para todos os CTe multimodal informados (obter na chave de acesso em chCTeMultimodal) Observação: Retornar a primeira chave de CTe Multimodal com emitente diferente do tomador do CTe

Obrig. 667 Rej. Rejeição: CNPJ-Base do Tomador deve ser igual ao CNPJ-Base do Emitente do CTe multimodal [chCTe: 99999999999999999999999999999999999999999999]

Validações do CTe de Substituição

Obrig. 503 Rej. Rejeição: CTe substituto deve ter tipo de emissão = normal

G076 Se Tipo do CTe= 3 (Substituição): - O tipo de emissão deve ser normal

G077 Se Tipo do CTe= 3 (Substituição): - Deve existir o grupo de informações do CTe de substituição

Obrig. 505 Rej. Rejeição: Grupo CTe de Substituição não informado para o CTe de Substituição G078 Se Tipo do CTe= 3 (Substituição): - Validar chave de acesso do CTe substituído Retornar o motivo da rejeição da Chave de Acesso: CNPJ zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 57, Número zerado, Tipo de emissão inválido, UF inválida ou DV inválido) [chCTe: 99999999999999999999999999999999999999999999] [Motivo: XXXXXXXXXXXX]

Obrig. 847 Rej. Rejeição: Chave de acesso do CTe substituído inválida

Obrig. 568 Rej. Rejeição: CTe a ser substituído inexistente

G079 Se Tipo do CTe= 3 (Substituição): - O CTe substituído deve existir Acesso BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Obrig. 673 Rej. Rejeição: CTe substituído com diferença de Chave de Acesso [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]

G080 Se Tipo do CTe= 3 (Substituição): - CTe substituído não pode existir com diferença na Chave de Acesso Retornar a chave de acesso já autorizada, o número do protocolo e data de autorização do CTe [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]

G081 Se Tipo do CTe= 3 (Substituição): - O CTe substituído não pode estar cancelado

Obrig. 569 Rej. Rejeição: CTe a ser substituído deve estar com a situação autorizada (não pode estar cancelado) G082 Se Tipo do CTe= 3 (Substituição): - O CTe substituído não pode ter sido substituído anteriormente

Obrig. 570 Rej. Rejeição: CTe a ser substituído não pode ter sido substituído anteriormente

Obrig. 659 Rej. Rejeição: CTe substituído não pode ter sido complementado

G083 Se Tipo do CTe= 3 (Substituição): - O CTe substituído não pode ter sido complementado

Obrig. 739 Rej. Rejeição: O CTe substituído deve possuir evento de Prestação do Serviço em Desacordo

G084 Se Tipo do CTe=3 (Substituição): - O CTe substituído deve possuir evento de Prestação do Serviço em Desacordo

Página 14 / 110


<!-- página 15 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

em situação autorizado.  Observação: Eventos de Cancelamento do Evento de Prestação em desacordo anulam eventos de Prestação em Descordo G085 Se Tipo do CTe= 3 (Substituição): - O CTe substituído deve ser do Tipo = 0 (Normal) ou 3 (Substituição)

Obrig. 571 Rej. Rejeição: CTe a ser substituído deve ter Tipo = 0 (normal) ou 3 (Substituição)

Obrig. 510 Rej. Rejeição: CNPJ do emitente do CTe substituto deve ser igual ao informado no CTe substituído

G086 Se Tipo do CTe=3 (Substituição): - CNPJ do emitente do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 511 Rej. Rejeição: CNPJ/CPF do remetente do CTe substituto deve ser igual ao informado no CTe substituído

G087 Se Tipo do CTe=3 (Substituição): - O CNPJ/CPF do remetente do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 512 Rej. Rejeição: CNPJ/CPF do destinatário do CTe substituto deve ser igual ao informado no CTe substituído

G088 Se Tipo do CTe=3 (Substituição): - CNPJ/CPF do destinatário do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 550

Rej. Rejeição: O CNPJ/CPF do expedidor do CTe substituto deve ser igual ao informado no CTe substituído

G089 Se Tipo do CTe=3 (Substituição): - CNPJ/CPF do expedidor do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 551 Rej. Rejeição: O CNPJ/CPF do recebedor do CTe substituto deve ser igual ao informado no CTe substituído

G090 Se Tipo do CTe=3 (Substituição): - CNPJ/CPF do recebedor do CTe substituto deve ser igual ao informado no CTe substituído

G091 Se Tipo do CTe=3 (Substituição): - IE do emitente do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 553 Rej. Rejeição: A IE do emitente do CTe substituto deve ser igual ao informado no CTe substituído G092 Se Tipo do CTe=3 (Substituição): - UF de início da prestação do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 559 Rej. Rejeição: A UF de início da prestação deve ser igual ao informado no CTe substituído

Obrig. 560 Rej. Rejeição: A UF de fim da prestação deve ser igual ao informado no CTe substituído

G093 Se Tipo do CTe=3 (Substituição): - UF de fim da prestação do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 734 Rej. Rejeição: As NFe transportadas do CTe substituto devem ser iguais às informadas no CTe substituído

G094 Se Tipo do CTe=3 (Substituição): - Todas NFe transportadas no CTe substituto devem ser as mesmas informadas no CTe substituído

G095 Se Tipo do CTe= 3 (Substituição): - O CTe substituído deve ser do mesmo tipo de serviço do CTe substituto

Obrig. 834 Rej. Rejeição: O tipo de serviço do CTe de substituição deve ser igual ao CTe substituído G096 Se Tipo do CTe=3 (Substituição): - A autorização do CTe de substituição deve ocorrer em até 60 dias, ou outro limite conforme critério definido pela SEFAZ (a SEFAZ Virtual deve considerar a hora local do emissor para a validação) da data de autorização do CTe objeto substituição

Obrig. 563

Rej. Rejeição: A substituição de um CTe deve ocorrer no prazo máximo de 60 dias contados da data de autorização do CTe objeto de Substituição

Página 15 / 110


<!-- página 16 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Validações da Alteração de Tomador

Obrig. 738 Rej. Rejeição: A indicação do tomador do CTe de substituição deve ser igual à do CTe substituído

G097 Se Tipo do CTe=3 (Substituição) e informado toma3 sem informar indicador de alteração de tomador &lt;indAlteraToma&gt;: - A marcação do tomador do CTe substituto deve ser igual a informada no CTe substituído

Obrig. 552 Rej. Rejeição: O CNPJ/CPF do tomador do CTe substituto deve ser igual ao informado no CTe substituído

G098 Se Tipo do CTe=3 (Substituição) e informado toma4 sem informar indicador de alteração de tomador &lt;indAlteraToma&gt;: - CNPJ/CPF do tomador do CTe substituto deve ser igual ao informado no CTe substituído * O CTe substituído também deve ter informado o toma4 como tomador

Obrig. 740 Rej. Rejeição: O CNPJ base do tomador do CTe substituto deve estar relacionado nos papéis do CTe substituído para a alteração de tomador

G099 Se Tipo do CTe=3 (Substituição), informado indicador de alteração de tomador &lt;indAlteraToma&gt; e informado toma4: - O CNPJ base do tomador informado deve estar relacionado no CTe substituído como um dos papéis existentes (remetente, destinatário, recebedor, expedidor ou toma4)

Obrig. 741 Rej. Rejeição: A UF do tomdador do CTe substituto deve ser a mesma do tomador do CTe substituído para alteração de tomador

G100 Se Tipo do CTe=3 (Substituição), informado indicador de alteração de tomador &lt;indAlteraToma&gt; e informado toma4: - A UF do tomador informado deve ser a mesma do tomador informado no CTe substituído

Obrig. 742 Rej. Rejeição: Tomador do CTe substituto igual ao informado no CTe substituído para operação de alteração de tomador

G101 Se Tipo do CTe=3 (Substituição), informado indicador de alteração de tomador &lt;indAlteraToma&gt; e informado toma3: - O tomador indicado no CTe substituto deve ser diferente do indicado no CTe substituído

Validações da Data de Emissão

Obrig. 212 Rej. Rejeição Data de emissão CTe posterior a data de recebimento

G102 Data/Hora de Emissão posterior à Data/Hora de Recebimento (A SEFAZ Virtual deve considerar a hora local do emissor para a validação). A SEFAZ deve tolerar uma diferença máxima de 5 minutos quando a data/hora de emissão for maior que a data de recebimento, em função da sincronização de horário de servidores.

Obrig. 228 Rej. Rejeição: Data de Emissão muito atrasada

G103 Se tipo de emissão for diferente de FS-DA (tpEmis=5) e EPEC (tpEmis=4): Data-Hora de Emissão com atraso superior a 168 horas em relação ao horário de recepção na SEFAZ Autorizadora.

Validações do Emitente

Obrig. 207 Rej. Rejeição: CNPJ do emitente inválido

G104 Validar CNPJ Emitente (dígito controle, zeros ou nulo)  Exceção: O CNPJ não será informado se a forma de emissão (tpEmis) do CTe for Regime Especial da Nota Fiscal Fácil (3), em seu lugar será informado o CPF do TAC

Página 16 / 110


<!-- página 17 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Obrig. 229 Rej. Rejeição: IE do emitente não informada

G105 IE Emitente deve ser informada (zeros ou nulo)  Exceção: A IE não será informada se a forma de emissão (tpEmis) do CTe for Regime Especial da Nota Fiscal Fácil (3)  Exceção 2: Se CTe gerado por PAA (grupo: infPAA) a IE do Emitente é opcional (MEI não inscrito na UF)

Obrig. 209 Rej. Rejeição: IE do emitente inválida

G106 Se informada IE do emitente (tpEmis diferente de 3): Validar IE Emitente (erro no dígito de controle) Obs.: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE, se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador.

Obrig. 614 Rej. Rejeição: IE do Substituto Tributário inválida

G107 Validar IE do Substituto Tributário, quando esta for informada (erro no dígito de controle) Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE, se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador Exemplo:A validação dessa IE deverá levar em consideração da UF do tomador do CTe

Facult. 230 Rej. Rejeição: IE do emitente não cadastrada

G108 Se informada IE do emitente (tpEmis diferente de 3): Acessar Cadastro de Emitentes (Chave: UF, IE): - IE emitente não cadastrada

Obrig. 231 Rej. Rejeição: IE do emitente não vinculada ao CNPJ

G109 Se informada IE do emitente (tpEmis diferente de 3): - IE Emitente deve estar vinculada ao CNPJ (tratar Regime Especial de IE única)

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do CTe

G110 Se informada IE do emitente (tpEmis diferente de 3): - Emitente deve estar habilitado na base de dados para emissão do CTe  Observação: IE em situação irregular perante o fisco deve rejeitar por esta regra

Obrig. 585 Rej. Rejeição: IE Emitente não autorizada a emitir CTe para o modal informado

G111 Se informada IE do emitente (tpEmis diferente de 3): - IE emitente deve estar autorizada a emitir CTe para o modal de transporte informado

Obrig 915 Rej. Rejeição: CNPJ MEI inexistente na base de dados para emissão pelo PAA

G111a Se CTe for gerado por um Provedor de Assinatura e Autorização (PAA) (grupo:infPAA): - Verificar se o CNPJ do Emitente existe na base de dados MEI da Receita Federal do Brasil

Página 17 / 110


<!-- página 18 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Obrig 916 Rej. Rejeição: CNPJ MEI não habilitado para emissão de CTe através de PAA

G111b Se CTe for gerado por um Provedor de Assinatura e Autorização (PAA) (grupo:infPAA): - Verificar a situação do CNPJ na base de dados da Receita Federal do Brasil

Obrig 917 Rej. Rejeição: O CRT do emitente usuário do PAA deve ser igual a MEI

G111c Se CTe for gerado por um Provedor de Assinatura e Autorização (PAA) (grupo:infPAA): O Código do Regime Tributário (tag:CRT) deve ser igual a 4- Simples Nacional - Microempreendedor Individual – MEI

Obrig. 712 Rej. Rejeição: Código de Município diverge da UF de localização do emitente

G112 Município do Emitente diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF é compatível com a sigla da UF informada)  Exceção: regra não será aplicada na hipótese de Regime Especial da NFF

Obrig. 713 Rej. Rejeição: Município do Emitente inexistente

G113 Código do Município Emitente inexistente (Tabela Municípios do IBGE)

Validações do Remetente

Obrig. 415 Rej. Rejeição: CNPJ do remetente inválido

G114 Se CNPJ Remetente informado: - Validar CNPJ Remetente (dígito de controle, zeros)

Obrig. 416 Rej. Rejeição: CPF do remetente inválido

G115 Se CPF Remetente informado: - Validar CPF Remetente (dígito de controle, zeros)

Obrig. 418 Rej. Rejeição: Código de Município diverge da UF de localização remetente

G116 Se Remetente informado: - Município deve pertencer à UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF é compatível com a sigla da UF informada)

Obrig. 532 Rej. Rejeição: Município do Remetente inexistente

G117 Se Remetente informado: - Código do Município deve existir (Tabela Municípios do IBGE)

Obrig. 419 Rej. Rejeição: IE do remetente inválida

G118 Se IE Remetente informada: - Validar IE do Remetente (erro no dígito de controle) Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador.

Facult. 421 Rej. Rejeição: IE do remetente não cadastrada

G119 Se Tipo do CTe= 0 (Normal) e IE Remetente informada: Acessar Cadastro de Contribuinte da UF (Chave: IE Remet.) (*1) - IE deve estar cadastrada

Facult. 422 Rej. Rejeição: IE do remetente não vinculada ao CNPJ

G120 Se Tipo do CTe= 0 (Normal) e IE e CNPJ Remetente informados: Acessar Cadastro de Contribuinte da UF (Chave: IE Remet.) (*1) - IE deve estar vinculada ao CNPJ

Página 18 / 110


<!-- página 19 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| G121 Se Tipo do CTe= 0 (Normal) e IE Remetente = “ISENTO” ou não informada Facult. 716 Rej. Rejeição: IE do Remetente não informada Acessar Cadastro de Contribuinte da UF (*1) - Remetente possui IE ativa na UF |  |  |
| --- | --- | --- |
|  | (*1) Validação possível na operação interestadual ou no ambiente da SEFAZ Virtual utilizando o CCC-Cadastro Centralizado de Contribuintes. |  |
|  | Não deve ser validado para CTe com tipo de emissão EPEC quando Remetente for o tomador |  |
| Validações do Destinatário |  |  |
| G122 Se CNPJ Destinatário informado: Obrig. 208 Rej. Rejeição: CNPJ do destinatário inválido - Validar CNPJ do Destinatário (dígito de controle, zeros) |  |  |
| G123 Se CPF Destinatário informado: Obrig. 237 Rej. Rejeição: CPF do destinatário inválido - Validar CPF do Destinatário (dígito de controle, zeros) |  |  |
| G124 Se Destinatário informado: Obrig. 424 Rej. Rejeição: Código de Município diverge da UF de localização - Município deve pertencer à UF (verificar se as 2 posições da esquerda do código destinatário de município que identifica o código da UF estão de acordo com a sigla da UF informada) |  |  |
| G125 Se Destinatário informado: Obrig. 533 Rej. - Código do Município deve existir (Tabela Municípios do IBGE) |  |  |
| G126 Se IE Destinatário informado: Obrig. 210 Rej. Rejeição: IE do destinatário inválida - Validar IE do Destinatário (erro no dígito de controle ou conteúdo diferente de “ISENTO”) Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador. |  |  |
| G127 Se Tipo do CTe= 0 (Normal) e IE Destinatário informada: Facult. 426 Rej. Rejeição: IE do destinatário não cadastrada Acessar Cadastro de Contribuinte da UF (Chave: IE Dest.) (*1) - IE deve estar cadastrada |  |  |
| G128 Se Tipo do CTe= 0 (Normal) e IE e CNPJ Destinatário informados: Facult. 427 Rej. Rejeição: IE do destinatário não vinculada ao CNPJ Acessar Cadastro de Contribuinte da UF (Chave: IE Dest.) (*1) - IE deve estar vinculada ao CNPJ (Tratar Regime Especial de IE única) |  |  |
| G129 Se Tipo do CTe= 0 (Normal) e IE Destinatário = “ISENTO” ou não informada Facult. 232 Rej. Rejeição: IE do destinatário não informada Acessar Cadastro de Contribuinte da UF (*1) - Destinatário possui IE ativa na UF |  |  |
| G130 Se Inscr. SUFRAMA do Destinatário informada: Obrig. 235 Rej. Rejeição: Inscrição SUFRAMA inválida - Verificar dígito controle da Inscr. SUFRAMA |  |  |
| G131 Se Inscr. SUFRAMA informada: Obrig. 251 Rej. Rejeição: UF/Município destinatário não pertence a SUFRAMA - Verificar UF destinatário = AC-Acre, ou AM-Amazonas, ou RO-Rondônia, ou RR- Roraima, ou AP-Amapá (só para municípios 1600303-Macapá e 1600600-Santana) |  |  |

Página 19 / 110


<!-- página 20 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  | (*1) Validação possível na operação interestadual ou no ambiente da SEFAZ Virtual utilizando o CCC-Cadastro Centralizado de Contribuintes |  |
| --- | --- | --- |
|  | Não deve ser validado para CTe com tipo de emissão EPEC quando Destinatário for o tomador |  |
| Validações do Expedidor |  |  |
| G132 Se CNPJ Expedidor informado: Obrig. 428 Rej. Rejeição: CNPJ do expedidor inválido - Validar CNPJ do Expedidor (dígito de controle, zeros) |  |  |
| G133 Se CPF Expedidor informado: Obrig. 429 Rej. Rejeição: CPF do expedidor inválido - Validar CPF do Expedidor (dígito de controle, zeros) |  |  |
| G134 Se Expedidor informado: Obrig. 431 Rej. Rejeição: Código de Município diverge da UF de localização - Município deve pertencer à UF (verificar se as 2 posições da esquerda do código expedidor de município que identifica o código da UF estão de acordo com a sigla da UF informada) |  |  |
| G135 Se Expedidor informado: Obrig. 534 Rej. Rejeição: Município do Expedidor inexistente - Código do Município deve existir (Tabela Municípios do IBGE) |  |  |
| G136 Se IE Expedidor informado: Obrig. 432 Rej. Rejeição: IE do expedidor inválida - Validar IE do Expedidor (erro no dígito de controle) Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador. |  |  |
| G137 Se Tipo do CTe= 0 (Normal) e IE Expedidor informada: Facult. 434 Rej. Rejeição: IE do expedidor não cadastrada Acessar Cadastro de Contribuinte da UF (Chave: IE Exped.) (*1) - IE deve estar cadastrada |  |  |
| G138 Se Tipo do CTe= 0 (Normal) e IE e CNPJ Expedidor informados: Facult. 435 Rej. Rejeição: IE do expedidor não vinculada ao CNPJ Acessar Cadastro de Contribuinte da UF (Chave: IE Exped.) (*1) - IE deve estar vinculada ao CNPJ (Tratar Regime Especial de IE única) |  |  |
| G139 Se Tipo do CTe= 0 (Normal) e IE Expedidor = “ISENTO” ou não informada Facult. 717 Rej. Rejeição: IE do Expedidor não informada Acessar Cadastro de Contribuinte da UF (*1) - Expedidor possui IE ativa na UF |  |  |
|  | (*1) Validação possível na operação interestadual ou no ambiente da SEFAZ Virtual utilizando o CCC-Cadastro Centralizado de Contribuintes |  |
|  | Não deve ser validado para CTe com tipo de emissão EPEC quando expedidor for o tomador |  |
| Validações do Recebedor |  |  |
| G140 Se CNPJ Recebedor informado: Obrig. 436 Rej. Rejeição: CNPJ do recebedor inválido - Validar CNPJ do Recebedor (dígito de controle, zeros) |  |  |
| G141 Se CPF Recebedor informado: Obrig. 437 Rej. Rejeição: CPF do recebedor inválido - Validar CPF do Recebedor (dígito de controle, zeros) |  |  |
| G142 Se Recebedor informado: Obrig. 439 Rej. Rejeição: Código de Município diverge da UF de localização - Município deve pertencer à UF (verificar se as 2 posições da esquerda do código recebedor |  |  |

Página 20 / 110


<!-- página 21 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| de município que identifica o código da UF estão de acordo com a sigla da UF informada) |  |  |
| --- | --- | --- |
| G143 Se Recebedor informado: Obrig. 535 Rej. Rejeição: Município do Recebedor inexistente - Código do Município deve existir (Tabela Municípios do IBGE) |  |  |
| G144 Se IE Recebedor informado: Obrig. 440 Rej. Rejeição: IE do recebedor inválida - Validar IE do Recebedor (erro no dígito de controle) Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador. |  |  |
| G145 Se Tipo do CTe= 0 (Normal) e IE Recebedor informada: Facult. 442 Rej. Rejeição: IE do recebedor não cadastrada Acessar Cadastro de Contribuinte da UF (Chave: IE Receb.) (*1) - IE deve estar cadastrada |  |  |
| G146 Se Tipo do CTe= 0 (Normal) e IE e CNPJ Recebedor informados: Facult. 443 Rej. Rejeição: IE do recebedor não vinculada ao CNPJ Acessar Cadastro de Contribuinte da UF (Chave: IE Exped.) (*1) - IE deve estar vinculada ao CNPJ (Tratar Regime Especial de IE única) |  |  |
| G147 Se Tipo do CTe= 0 (Normal) e IE Recebedor = “ISENTO” ou não informada Facult. 718 Rej. Rejeição: IE do Recebedor não informada Acessar Cadastro de Contribuinte da UF (*1) - Recebedor possui IE ativa na UF |  |  |
|  | (*1) Validação possível na operação interestadual ou no ambiente da SEFAZ Virtual utilizando o CCC-Cadastro Centralizado de Contribuintes |  |
|  | Não deve ser validado para CTe com tipo de emissão EPEC quando recebedor for o tomador |  |
| Validações do Tomador (Aplicável ao tomador terceiro indicado no grupo toma4) |  |  |
| G148 Se CNPJ Tomador informado: Obrig. 444 Rej. Rejeição: CNPJ do tomador inválido - Validar CNPJ do Tomador (dígito de controle, zeros) |  |  |
| G149 Se CPF Tomador informado: Obrig. 445 Rej. Rejeição: CPF do tomador inválido - Validar CPF do Tomador (dígito de controle, zeros) |  |  |
| G150 Se Tomador informado: Obrig. 447 Rej. Rejeição: Código de Município diverge da UF de localização - Município deve pertencer à UF (verificar se as 2 posições da esquerda do código tomador de município que identifica o código da UF estão de acordo com a sigla da UF informada) |  |  |
| G151 Se Tomador informado: Obrig. 536 Rej. Rejeição: Município do Tomador inexistente - Código do Município deve existir (Tabela Municipios do IBGE) |  |  |
| G152 Se IE Tomador informado: Obrig. 448 Rej. Rejeição: IE do tomador inválida - Validar IE do Tomador (erro no dígito de controle) Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser |  |  |

Página 21 / 110


<!-- página 22 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador. |  |  |
| --- | --- | --- |
| G153 Se Tipo do CTe= 0 (Normal) e IE Tomador informada: Facult. 489 Rej. Rejeição: IE do tomador não cadastrada Acessar Cadastro de Contribuinte da UF (Chave: IE Tomador) (*1) - IE deve estar cadastrada |  |  |
| G154 Se Tipo do CTe= 0 (Normal) e IE e CNPJ Tomador informados: Facult. 490 Rej. Rejeição: IE do tomador não vinculada ao CNPJ Acessar Cadastro de Contribuinte da UF (Chave: IE Tomador) (*1) - IE deve estar vinculada ao CNPJ |  |  |
| G155 Se Tipo do CTe= 0 (Normal) e IE Tomador = “ISENTO” ou não informada Facult. 719 Rej. Rejeição: IE do Tomador não informada Acessar Cadastro de Contribuinte da UF (*1) - Tomador possui IE ativa na UF |  |  |
| G156 Se informado tomador como toma4: Obrig. 799 Rej. Rejeição: Identificação do tomador utilizada em outro papel no - Verificar se o par CNPJ/IE ou CPF/IE do tomador existe declarado em um dos CTe (CNPJ/CPF ou IE) grupos: remetente, destinatário, recebedor ou expedidor |  |  |
|  | (*1) Validação possível na operação interestadual ou no ambiente da SEFAZ Virtual utilizando o CCC-Cadastro Centralizado de Contribuintes |  |
|  | Não deve ser validado para CTe com tipo de emissão EPEC quando tomador terceiro |  |
| Validações Banco de Dados CTe |  |  |
| G157 Acessar BD CTE (Chave: UF, CNPJ/CPF Emit, Modelo, Série, Nro): Obrig. 539 Rej. Rejeição: Duplicidade de CTe, com diferença na Chave de - Verificar Duplicidade de CTe com diferença na Chave de Acesso Acesso (Campo de Código Numérico difere) [chCTe: [9999999999999999999999999999999999999999999] Retornar a chave de acesso já autorizada, o número do protocolo e data de [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD] autorização [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD] |  |  |
| G158 Acessar BD CTE (Chave: UF, CNPJ/CPF Emit, Modelo, Série, Nro): Obrig. 204 Rej. Rejeição: Duplicidade de CTe - Verificar Duplicidade de CTe [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD] Retornar Protocolo e data de autorização. [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]. Observação: Esta validação leva em consideração o ambiente de autorização do DF-e |  |  |
| G159 - Verificar se CTe está cancelado Obrig. 218 Rej. Rejeição: CTe já está cancelado na base de dados da SEFAZ Retornar Protocolo e data de autorização do evento de cancelamento. [nProt:999999999999999][dhCanc: AAAA-MM-DDTHH:MM:SS TZD]. [nProt:999999999999999][dhCanc: AAAA-MM-DDTHH:MM:SS TZD] |  |  |
|  | Validações do CTe complementar |  |
|  | Observação: Podem ser informados até 10 CTe que serão complementados pelo CTe complementar, as seguintes regras se aplicam a todos CTe informados |  |
| G160 Se Tipo do CTe = 1 (CTe complementar): Obrig. 269 Rej. Rejeição: CNPJ Emitente do CTe Complementar difere do CNPJ - Verificar se o Conhecimento complementado foi emitido pelo mesmo CNPJ. do CT complementado |  |  |

Página 22 / 110


<!-- página 23 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Obrig. 849 Rej. Rejeição: Chave de acesso do CTe complementado inválida

G161 Se Tipo do CTe= 1 (Complementar): - Validar chave de acesso do CTe complementado Retornar o motivo da rejeição da Chave de Acesso: CNPJ zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 57, Número zerado, Tipo de emissão inválido, UF inválida ou DV inválido) [chCTe: 99999999999999999999999999999999999999999999] [Motivo: XXXXXXXXXXXX]

Obrig. 267 Rej. Rejeição: CTe Complementar referência um CTe inexistente

G162 Se Tipo do CTe = 1 (CTe complementar): - Verificar se existe o CTe complementado. Acesso BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Obrig. 671 Rej. Rejeição: CTe complementado no CTe complementar com diferença de Chave de Acesso [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD].

G163 Se Tipo do CTe = 1 (CTe complementar): Acessar BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro) - Verificar se o CTe complementado existe com diferença na Chave de Acesso Retornar a chave de acesso já autorizada, o número do protocolo e data de autorização do CTe [chCTe: 99999999999999999999999999999999999999999999] [[nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD].

Obrig. 491 Rej. Rejeição: CTe complementado é diferente de Normal ou Substituição

G164 Se Tipo do CTe = 1 (CTe complementar): - CTe complementado deve ser do tipo Normal ou Substituição. Acessar BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Obrig. 655 Rej. Rejeição: CTe complementado deve estar com a situação autorizada (não pode estar cancelado)

G165 Se Tipo do CTe = 1 (CTe complementar): - Verificar se o CTe complementado está com Situação: Autorizado o Uso. Acesso BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Obrig. 657 Rej. Rejeição: CTe complementado não pode ter sido substituído

G166 Se Tipo do CTe= 1 (Complementar): - Verificar se o CTe complementado foi substituído.

Obrig. 520 Rej. Rejeição: CTe não pode receber mais do que 10 CTe Complementares

G167 Se Tipo do CT=e 1 (Complementar): - Verificar o número de Complementos que o CTe complementado já recebeu, não podendo exceder o limite de 10 CTe complementares para um mesmo CTe.

Obrig. 800 Rej. Rejeição: CNPJ/CPF do remetente do CTe complementar deve ser igual ao informado no CTe complementado

G168 Se Tipo do CT=e 1 (Complementar): - O CNPJ/CPF do remetente do CTe complementar deve ser igual ao informado no CTe complementado

Obrig. 801 Rej. Rejeição: CNPJ/CPF do destinatário do CTe complementar deve ser igual ao informado no CTe complementado

G169 Se Tipo do CT=e 1 (Complementar): - CNPJ/CPF do destinatário do CTe complementar deve ser igual ao informado no CTe complementado

Obrig. 802 Rej. Rejeição: O CNPJ/CPF do expedidor do CTe complementar deve ser igual ao informado no CTe complementado

G170 Se Tipo do CT=e 1 (Complementar): - CNPJ/CPF do expedidor do CTe complementar deve ser igual ao informado no CTe complementado

Obrig. 803 Rej. Rejeição: O CNPJ/CPF do recebedor do CTe complementar deve ser igual ao informado no CTe complementado

G171 Se Tipo do CT=e 1 (Complementar): - CNPJ/CPF do recebedor do CTe complementar deve ser igual ao informado no CTe complementado

Página 23 / 110


<!-- página 24 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Obrig. 804 Rej. Rejeição: O CNPJ/CPF do tomador do CTe complementar deve ser igual ao informado no CTe complementado

G172 Se Tipo do CT=e 1 (Complementar) e informado toma4: - CNPJ/CPF do tomador do CTe complementar deve ser igual ao informado no CTe complementado  Observação: O CTe complementado também deve ter informado o toma4 como tomador

Obrig. 805 Rej. Rejeição: A IE do emitente do CTe complementar deve ser igual ao informado no CTe complementado

G173 Se Tipo do CT=e 1 (Complementar): - IE do emitente do CTe complementar deve ser igual ao informado no CTe complementado

Obrig. 811 Rej. Rejeição: A UF de início da prestação deve ser igual ao informado no CTe complementado

G174 Se Tipo do CT=e 1 (Complementar): - UF de início da prestação do CTe complementar deve ser igual ao informado no CTe complementado

Obrig. 812 Rej. Rejeição: A UF de fim da prestação deve ser igual ao informado no CTe complementado

G175 Se Tipo do CTe=1 (Complementar): - UF de fim da prestação do CTe Complementar deve ser igual ao informado no CTe Complementado

G176 Se Tipo do CTe=1 (Complementar): - O CTe complementar deve ser do mesmo tipo de serviço do CTe Complementado

Obrig. 835 Rej. Rejeição: O tipo de serviço do CTe complementar deve ser igual ao CTe complementado G177 Se Tipo do CTe=1 (Complementar) e informados múltiplos CTe para serem complementados: A chave de acesso do CTe complementada não pode estar repetida no CTe complementar

Obrig. 907 Rej. Rejeição: CTe complementado não pode estar repetido no mesmo CTe Complementar

Validações do Início e Fim da Prestação

Obrig. 493 Rej. Rejeição: Código de Município diverge da UF de envio

G178 Município de envio do CTe diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF estão de acordo com a sigla da UF informada)

Obrig. 537 Rej. Rejeição: Município de Envio inexistente

G179 Código do Município de envio do CTe inexistente (Tabela Municípios do IBGE)

Obrig. 456 Rej. Rejeição: Código de Município diverge da UF de início da prestação

G180 Município de início da prestação diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF estão de acordo com a sigla da UF informada)

Obrig. 541 Rej. Rejeição: Município de início da prestação inexistente

G181 Código do Município de início da prestação inexistente (Tabela Municípios do IBGE)

Obrig. 414 Rej. Rejeição: Código de Município diverge da UF de término da prestação

G182 Município de término da prestação diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF estão de acordo com a sigla da UF informada)

Obrig. 542 Rej. Rejeição: Município de término da prestação inexistente

G183 Código do Município de término da prestação inexistente (Tabela Municípios do IBGE)

Validações do EPEC

G184 Rejeitar se forma de emissão do CTe for 4 (EPEC) e Tipo de CTe DIFERENTE de Obrig. 720 Rej. Rejeição: CTe EPEC deve ser do tipo Normal

Página 24 / 110


<!-- página 25 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Normal

Obrig. 640 Rej. Rejeição: Tipo de emissão do CTe difere de EPEC com EPEC autorizado na SVC-XX para este documento.

G185 Se forma de emissão do CTe for diferente de 4 (EPEC): Acessar BD CTe-EVENTOS (Chave: UF, CNPJ Emit, Modelo, Série, Nro obtidos na chave de acesso dos eventos registrados). - Verificar se existe EPEC para a chave natural do CTe  Observação: Concatenar a chave de acesso do CTe da EPEC na resposta

Obrig. 641 Rej. Rejeição: O evento prévio deste CTe não foi autorizado na SVC ou ainda não foi sincronizado. [OBS: Em caso de atraso na sincronização, favor aguardar alguns instantes para nova tentativa de transmissão]

G186 Se forma de emissão do CTe for 4 (EPEC): Acessar BD CTe-EVENTOS pela chave de acesso: - Verificar se existe Evento EPEC autorizado na SVC-[XX].  Observação: O processo de sincronização entre as SEFAZ poderá sofrer algum atraso. Em caso de receber essa rejeição, a empresa emitente deverá tentar a transmissão do CTe até que o EPEC esteja sincronizado com a SEFAZ Autorizadora.

Obrig. 642 Rej. Rejeição: Os valores de ICMS, ICMS ST, Prestação e Total da Carga do CTe devem ser iguais aos informados no EPEC.

G187 Se forma de emissão do CTe for 4 (EPEC): - Valor de ICMS, Valor de ICMS ST, Valor da Prestação e Valor Total da Carga do CTe devem ser iguais aos informados no evento prévio.

Obrig. 643 Rej. Rejeição: As informações do tomador de serviço do CTe devem ser iguais as informadas no EPEC

G188 Se forma de emissão do CTe for 4 (EPEC): - Tipo do Tomador do Serviço, CNPJ/CPF do Tomador e IE do tomador do CTe devem ser iguais aos informados no evento prévio.

G189 Se forma de emissão do CTe for 4 (EPEC): - Modal do CTe deve ser igual ao informado no evento prévio.

Obrig. 644 Rej. Rejeição: A informação do modal do CTe deve ser igual a informada no EPEC G190 Se forma de emissão do CTe for 4 (EPEC): - UF de início e UF de fim de prestação do CTe devem ser iguais aos informados no evento prévio.

Obrig. 645 Rej. Rejeição: A UF de início e fim de prestação do CTe devem ser iguais as informadas no EPEC.

Obrig. 697 Rej. Rejeição: CTe com emissão anterior ao evento prévio (EPEC)

G191 Se forma de emissão do CTe for 4 (EPEC): - Data de emissão do CTe deve ser menor ou igual a data de autorização do evento prévio

G192 Se forma de emissão do CTe for 4 (EPEC): - Data de emissão do CTe deve ser igual a data de emissão do evento prévio

Obrig. 756 Rej. Rejeição: Data de emissão do CTe deve ser igual à data de emissão da EPEC Validações dos Autorizados ao XML do CTe

Obrig. 699 Rej. Rejeição: CNPJ autorizado para download inválido

G193 Se informada autorização download XML com CNPJ: - Validar CNPJ (zeros ou dígito inválido)

Obrig. 700 Rej. Rejeição: CPF autorizado para download inválido

G194 Se informada autorização download do XML com CPF: - Validar CPF (zeros, nulo, números repetidos (111, 222, etc.), ou dígito de controle inválido)

Obrig. 715 Rej. Rejeição: Documento autorizado ao XML duplicado no CTe

G195 Se informada autorização download XML: - Verificar se existe duplicidade de CPF/CNPJ informado no CTe

Página 25 / 110


<!-- página 26 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

G196 Verificar se CNPJ/CPF informado já não existe declarado como um dos atores do CTe

Obrig. 828 Rej. Rejeição: CNPJ/CPF autorizado já declarado no CTe (remet/dest/exped/receb/tom) Validações do CTe Globalizado

G197 Se informado indicador de CTe globalizado (indGlobalizado): - UF de início deve ser igual a UF de fim da prestação

Facul. 743 Rej. Rejeição: CTe Globalizado não pode ser utilizado para operação interestadual G198 Se informado indicador de CTe globalizado (indGlobalizado): - Tomador do CTe deve ser Remetente ou Destinatário

Facul. 722 Rej. Rejeição: Tomador do serviço deve ser remetente ou destinatário para CTe Globalizado G199 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informado indicador de CTe globalizado (indGlobalizado): - Deve existir grupo de informações de documentos transportados do tipo NFe (infDoc/infNFe)

Facul. 723 Rej. Rejeição: CTe Globalizado deve conter apenas NFe nos documentos transportados

Facul. 724 Rej. Rejeição: CTe Globalizado deve conter NFe com CNPJ diferentes para múltiplos remetentes

G200 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informado indicador de CTe globalizado (indGlobalizado) e Tomador do Serviço for Destinatário: - O número de remetentes (CNPJ diferentes) nas chaves de acesso das NFe transportadas deve ser superior ou igual a 5.  * Verificar pelo CNPJ que compõe a chave de acesso

Facul. 744 Rej. Rejeição: CTe Globalizado para tomador remetente com NFe de emitentes diferentes

G201 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informado indicador de CTe globalizado (indGlobalizado) e Tomador do Serviço for remetente: - Todas NFe transportadas devem ser do mesmo emitente * Verificar pelo CNPJ que compõe a chave de acesso

Facul. 725 Rej. Rejeição: Razão Social do Remetente do CTe Globalizado inválido

G202 Se informado indicador de CTe globalizado (indGlobalizado), Tomador do Serviço for Destinatário e ambiente for Produção: - O campo razão social do Remetente (rem/xNome) deve ser informada com a literal: “DIVERSOS”

Facul. 726 Rej. Rejeição: Razão Social do Destinatário do CTe Globalizado inválido

G203 Se informado indicador de CTe globalizado (indGlobalizado), Tomador do Serviço for remetente e ambiente for Produção: - O campo razão social do Destinatário (dest/xNome) deve ser informado com a literal: “DIVERSOS”

Facul. 727 Rej. Rejeição: CNPJ do remetente do CTe Globalizado deve ser o mesmo do emitente do CTe

G204 Se informado indicador de CTe globalizado (indGlobalizado), Tomador do Serviço for Destinatário: - O campo CNPJ do remetente (rem/CNPJ) deve ser informado com o CNPJ do emitente do CTe

Facul. 728 Rej. Rejeição: CNPJ do destinatário do CTe Globalizado deve ser o mesmo do emitente do CTe

G205 Se informado indicador de CTe globalizado (indGlobalizado), Tomador do Serviço for remetente: - O campo CNPJ do Destinatário (dest/CNPJ) deve ser informado com o CNPJ do Emitente do CTe

Página 26 / 110


<!-- página 27 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Facul. 737 Rej. Rejeição: O CTe globalizado deve conter pelo menos 5 NFe para o mesmo emitente

G206 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e informado indicador de CTe globalizado (indGlobalizado) e Tomador do Serviço for remetente: - A quantidade de NFe relacionadas deve ser superior ou igual a 5

Facul. 729 Rej. Rejeição: NFe de múltiplos emitentes informadas nos documentos transportados sem indicador de CTe Globalizado

G207 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição) e NÃO for informado indicador de CTe globalizado e informado grupo de NFe em documentos transportados (infDoc/infNFe): - Não devem existir diversos remetentes nas chaves de acesso das NFe informadas. * Verificar pelo CNPJ/CPF que compõe a chave de acesso

Facul. 730 Rej. Rejeição: Razão Social inválida para remetente/destinatário sem indicador de CTe Globalizado

G208 Se não for informado indicador de CTe globalizado (indGlobalizado): - Rejeitar CTe se estiver informada razão social de remetente ou destinatário com a literal “DIVERSOS”

Validações do Responsável Técnico

Facul. 867 Rej. Rejeição: Obrigatória as informações do responsável técnico

G209 Não informado o grupo de informações do responsável técnico Observação: Implementação à critério da UF

G210 Se informado grupo do responsável técnico (infRespTec): - Validar CNPJ (dígito controle, zeros ou nulo).

Facul. 836 Rej. Rejeição: CNPJ do desenvolvedor do sistema inválido (zerado ou dígito inválido) G211 Obrigatória a informação do identificador do CSRT (tag:idCSRT) e Hash do CSRT (tag: hashCSRT) Observação: Implementação futura

Facul. 868 Rej. Rejeição: Obrigatória a informação do identificador do CSRT e do Hash do CSRT

Validações do QR Code

G212 O grupo de informações do QRCode (infCTeSupl) deve ser informado Obrig. 850 Rej. Rejeição: O QR Code do CTe deve ser informado

Obrig. 851 Rej. Rejeição: Endereço do site da UF da Consulta via QR Code diverge do previsto

G213 Endereço do site do Portal Nacional para a Consulta via QR Code difere do previsto. Nota: O uso diferenciado de maiúsculas ou minúsculas não deve ser considerado na validação. Observação: Para consultar as URLs utilizadas no QR Code, acesse: https://dfe- portal.svrs.rs.gov.br/CTe/Servicos

G214 Parâmetro Chave de Acesso no QR Code diverge da Chave de Acesso do CTe Obrig. 852 Rej. Rejeição: Parâmetro chave de acesso do QR Code divergente do CTe G215 Se tipo de emissão for igual a FS-DA (tpEmis=5), EPEC (tpEmis=4): O parâmetro sign deve informado no QR-Code

Obrig. 853 Rej. Rejeição: Parâmetro sign não informado no QR Code para emissão em contingência G216 Se tipo de emissão for igual a Normal ou SVC: O parâmetro sign não deve ser informado no QR-Code

Obrig. 854 Rej. Rejeição: Parâmetro sign não deve ser informado no QR Code para emissão Normal G217 Se tipo de emissão for igual FS-DA (tpEmis=5), EPEC (tpEmis=4): Valor da assinatura (sign) do QR-Code difere do valor calculado

Obrig. 855 Rej. Rejeição: Assinatura do QR-Code difere do calculado

Página 27 / 110


<!-- página 28 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

As validações referentes ao QR Code serão aplicadas somente após data previamente acertada entre Fisco e empresas, podendo essa data ser de prazo distinto e superior da data de entrada

em produção deste MOC.

Validações da NFF

Obrig. 902 Rej. Rejeição: Grupo de informações do pedido de emissão da NFF deve ser preenchido apenas para forma de emissão NFF

G218 Se a forma de emissão do CTe (tpEmis) for diferente de Regime Especial da Nota Fiscal Fácil (3): - O grupo de informações do pedido da NFF (infSolicNFF) não pode estar preenchido

Nota: A critério da SEFAZ Autorizadora a mensagem de erro poderá receber um texto adicional detalhando melhor a rejeição ou passando

alguma instrução ao contribuinte, observando que esta mensagem complementar deverá vir após a mensagem de rejeição do MOC, entre

colchetes, com o literal “Det:”

[Det: XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX]

Nota 2: Cada CTe relacionado no grupo CTe Complementar deverá receber o evento de marcação automático “Autorizado CTe Complementar”

(240130).

Em caso de cancelamento do CTe Complementar, os mesmos CTe deverão receber o evento “Cancelado CTe Complementar” (240131).

IMPORTANTE: O evento autorizado sempre será compartilhado entre os ambientes, embora esse processo possa atrasar devido a problemas

operacionais. Solicitamos ao emitente que aguarde para autorizar o CTe do EPEC caso ocorra esse atraso.

IMPORTANTE: Orientamos o emitente que não tente autorizar a numeração utilizada em um evento EPEC (autorizado na SVC) no ambiente

normal (com tipo de emissão Normal). Essa situação pode ocorrer em casos de atraso de sincronismo entre os ambientes e na prática alocará

a numeração do EPEC dificultando os processos de validação.

Página 28 / 110


<!-- página 29 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

IMPORTANTE: A orientação para EPEC também se aplica a emissão com FS-DA, ou seja, a numeração também não deve ser autorizada com

tipo de emissão Normal.

Página 29 / 110


<!-- página 30 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

2.2 Regras de Validação do CTe OS (Modelo 67)  As validações descritas a seguir aplicam-se ao CTe OS enviado ao serviço de recepção Síncrono (MOC Visão Geral - item 4.4).

| Grupo | Descrição |
| --- | --- |
| D | Validação do Certificado de Assinatura |
| E | Validação da Assinatura Digital |

| # | Regra de Validação | Aplic | cStat | Efeito | Mensagem |
| --- | --- | --- | --- | --- | --- |
| Validações Gerais |  |  |  |  |  |
| H001 Verificar se o tipo do ambiente do CTe difere do ambiente do Web Service Obrig. 252 Rej. Rejeição: Ambiente informado diverge do Ambiente de recebimento |  |  |  |  |  |
| H002 A serie informada não deve estar na faixa entre 890-899 (reservada) Obrig. 670 Rej. Rejeição: Série utilizada não permitida no webservice |  |  |  |  |  |
| H003 Sigla da UF do Emitente difere da UF da Chave de Acesso Obrig. 247 Rej. Rejeição: Sigla da UF do Emitente diverge da UF autorizadora |  |  |  |  |  |
| H004 Se forma de emissão do CTe for diferente de 5 (FS-DA: Obrig. 586 Rej. Rejeição: Data e Justificativa de entrada em contingência dhCont e xJust não devem ser informados não devem ser informadas para tipo de emissão diferente de FS-DA. |  |  |  |  |  |
| H005 Se forma de emissão do CTe for igual a 5 (FS-DA): Obrig. 587 Rej. Rejeição: Data e Justificativa de entrada em contingência dhCont e xJust devem ser informados devem ser informadas |  |  |  |  |  |
| H006 Se Data de entrada em contingência estiver informada, esta deve ser menor ou igual à Obrig 588 Rej. Rejeição: Data de entrada em contingência posterior a data data de emissão de emissão. |  |  |  |  |  |
| H007 Se Ambiente de Autorização Normal: Obrig 515 Rej. Rejeição: O tpEmis informado só é válido na contingência - Não aceitar tpEmis = 7 (SVC-RS) ou 8 (SVC-SP) SVC |  |  |  |  |  |
| H008 Se Ambiente de Autorização SVC: Obrig. 516 Rej. Rejeição: O tpEmis informado é incompatível com SVC- - Tipo de Emissão difere do tpEmis da SVC (7=SVC-RS e 8=SVC-SP) [SP/RS] |  |  |  |  |  |
| H009 Se ambiente de Autorização SVC: Obrig. 517 Rej. Rejeição: CTe informado em SVC deve ser Normal - Não aceitar tipo de CTe diferente de 0 (Normal) |  |  |  |  |  |
| H010 Chave de acesso inválida (modelo diferente de 67) Obrig. 721 Rej. Rejeição: Chave de acesso inválida (modelo diferente de 67) |  |  |  |  |  |
| H011 Verificar Campo ID: Obrig. 227 Rej. Rejeição: Erro na composição do Campo ID - Falta literal "CTe" - Chave de Acesso do campo ID difere da concatenação dos campos correspondentes |  |  |  |  |  |
| H012 Dígito Verificador inválido da Chave de acesso resultante da concatenação dos campos Obrig. 253 Rej. Rejeição: Dígito Verificador da chave de acesso composta correspondentes inválido |  |  |  |  |  |

Página 30 / 110


<!-- página 31 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

H013 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição): deve existir o grupo de CTe Normal Obrig. 458 Rej. Rejeição: Grupo de CTe normal não informado para CTe normal H014 Se Tipo do CTe= 1 (Complemento): deve existir o grupo de CTe Complementar Obrig. 459 Rej. Rejeição: Grupo de CTe complementar não informado para CTe complementar Validações dos Modais (Apenas para Transporte de Pessoas e Excesso de Bagagem)

H015 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição), modal rodoviário e tipo de serviço for igual a Transporte de Pessoas ou Excesso de Bagagem: - O grupo infModal deve estar preenchido

Obrig. 798 Rej. Rejeição: Os dados específicos do modal devem estar preenchidos para Transporte de Pessoas e Excesso de Bagagem H016 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), modal rodoviário tipo de serviço for igual a Transporte de Pessoas ou Excesso de Bagagem: - Verificar se a Versão do modal de transporte é suportada

Obrig 579 Rej Rejeição: Versão informada para o modal não suportada

Obrig. 580 Rej. Rejeição: Falha no Schema XML específico para o modal

H017 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), modal rodoviário e tipo de serviço for igual a Transporte de Pessoas ou Excesso de Bagagem: - Verificar Schema XML conforme o modal de transporte (parte específica do modal de transporte)

Obrig. 829 Rej. Rejeição: Grupo infModal não deve ser preenchido

H018 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição), e tipo de serviço igual a transporte de valores no Modal rodoviário ou qualquer tipo de serviço para os modais diferente de rodoviário: - Rejeitar se informado o layout específico no grupo infModal

Validações conforme o tipo de serviço

H019 Se tipo de serviço = Transporte de Pessoas - UF de início e UF de fim da prestação devem estar preenchidas

Obrig. 751 Rej. Rejeição: UF de início e Fim da prestação devem estar preenchidas para Transporte de Pessoas H020 Se tipo de serviço = Transporte de Pessoas - Município de início e Município de Fim da prestação devem estar preenchidos

Obrig. 752 Rej. Rejeição: Município de início e Fim da prestação devem estar preenchidos para Transporte de Pessoas H021 Se tipo de serviço = Transporte de Pessoas e modal Rodoviário, o grupo de informações de UF de percurso deverá ser preenchido na ordem Origem – Destino sempre que existir pelo menos uma UF entre a UF de início e UF de fim da prestação Observação: A regra será aplicada considerando as divisas possíveis na ordem definida para o percurso. Observação 2: Caso preenchido percurso para os outros tipos de serviço a ordem deverá ser respeitada da mesma forma

Obrig. 753 Rej. Rejeição: Percurso inválido

H022 Se tipo de serviço = Transporte de Pessoas ou Valores - O grupo de informações do tomador deverá estar informado

Obrig. 757 Rej. Rejeição: O tomador do serviço deve estar informado para Transporte de Pessoas e Valores  H023 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição) e tipo de serviço = Transporte de Pessoas, modal rodoviário com Operação Interna (UF de início for igual a UF de fim da prestação, ambas diferentes de EX) Deverá ser informado o campo NroRegEstadual.

Obrig. 839 Rej.

Rejeição: Número do Registro Estadual é obrigatório para transporte de pessoas rodoviário nas operações internas.

Página 31 / 110


<!-- página 32 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Obrig. 840 Rej.

H024 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição) e tipo de serviço = Transporte de Pessoas, modal rodoviário com Operação Interestadual (UF de início for diferente da UF de fim da prestação, ambas diferentes de EX) Deverá ser informado o campo TAF (Termo de Autorização de Fretamento).

Rejeição: Termo de Autorização de Fretamento é obrigatório para transporte de pessoas rodoviário interestadual

H025 Se tipo de serviço = Transporte de Pessoas e modal rodoviário e Deverá ser informado o grupo de informações de fretamento (grupo: infFretamento)

Obrig. 841 Rej. Rejeição: Informação do fretamento é obrigatória para transporte de pessoas H026 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição) e informado grupo de informações do Fretamento (rodoOS\infFretamento) com tipo de fretamento for igual a Eventual (tpFretamento=1): A data/hora da viagem deve ser informada.

Obrig. 837 Rej.

Rejeição: Data e hora da viagem deve ser informada para tipo de fretamento eventual

Obrig. 838 Rej. Rejeição: Data e hora da viagem deve ser superior a data de emissão do CTe

H027 Se tipo de CTe = 0 (Normal) e informada Data/hora da viagem nas informações do fretamento no transporte de pessoas, esta deve ser superior a data/hora de emissão do CTe.

H028 Se tipo de serviço = Excesso de Bagagem - O grupo de documentos referenciados deve estar informado (infDocRef)

Obrig. 754 Rej. Rejeição: Os documentos referenciados devem estar preenchidos para excesso de bagagem H029 Se tipo de serviço = Excesso de Bagagem e informada chave de BP-e referenciada (infDocRef\chBPe): Validar chave de acesso do BP-e referenciado Retornar o motivo da rejeição da Chave de Acesso: CNPJ zerado ou inválido, Ano &lt; 2017 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 63, Número zerado, Tipo de emissão inválido, UF inválida ou DV inválido) [chBPe: 99999999999999999999999999999999999999999999] [Motivo: XXXXXXXXXXXX]

Rejeição: Chave de acesso do BP-e referenciado inválida

Rej. 891 Obrig.

Rejeição: BP-e referenciado inexistente

H030 Se tipo de serviço = Excesso de Bagagem e informada chave de BP-e referenciada: (infDocRef\chBPe): - O BP-e referenciado deve existir Acesso BD BPE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Rej. 892 Obrig,

Rejeição: BP-e referenciado com diferença de Chave de Acesso [chBPe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]

H031 Se tipo de serviço = Excesso de Bagagem e informada chave de BP-e referenciada: (infDocRef\chBPe): - O BP-e referenciado não pode existir com diferença na chave de acesso Retornar a chave de acesso já autorizada, o número do protocolo e data de autorização do BP-e [chBPe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD].

Rej. 893 Obrig,

Rejeição: O BP-e referenciado não pode estar cancelado / substituído

H032 Se tipo de serviço = Excesso de Bagagem e informada chave de BP-e referenciada: (infDocRef\chBPe): O BP-e referenciado não pode estar cancelado ou substituído

Rej. 894 Obrig.

Rejeição: O BP-e referenciado não pode possuir evento de não embarque

H033 Se tipo de serviço = Excesso de Bagagem e informada chave de BP-e referenciada: (infDocRef\chBPe): O BP-e referenciado não pode ter evento de não embarque associado

Rej. 895 Obrig.

Página 32 / 110


<!-- página 33 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Rejeição: O BP-e referenciado deve possuir evento de excesso de bagagem

H034 Se tipo de serviço = Excesso de Bagagem e informada chave de BP-e referenciada: (infDocRef\chBPe): O BP-e referenciado deve possuir pelo menos um evento de excesso de bagagem associado

Rej. 896 Obrig.

Rejeição: O BP-e referenciado deve ser do mesmo CNPJ emitente do BP-e

H035 Se tipo de serviço = Excesso de Bagagem e informada chave de BP-e referenciada: (infDocRef\chBPe): O CNPJ da chave de acesso do BP-e referenciado deve ser do mesmo emitente do CTe OS

Rej. 897 Obrig.

Facult .

758 Rej. Rejeição: Existe CTe OS de Transporte de Valores autorizado há mais de 45 dias sem informar as GTV [chCTe: 99999999999999999999999999999999999999999999]

H036 Se tipo de serviço = Transporte de Valores - Verificar se existe CTe OS autorizado há mais de 45 dias para o mesmo CNPJ do emitente sem que exista pelo menos um evento de Informações da GTV vinculado  Observação: Retornar a chave de acesso do CTe OS mais antigo que causou o bloqueio Observação 2: Essa validação não deve ser aplicada no ambiente de homologação.  Observação 3: A validação não deve ser aplicada a CTe OS de transporte de valores que relacionam GTVe

H037 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição) e tipo de serviço transporte de pessoas: - Rejeitar se estiver referenciado CTe Cancelado (refCTeCanc)

Obrig. 815 Rej. Rejeição: Não é permitido referenciar CTe cancelado para este tipo de serviço H038 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição) e referenciado CTe cancelado (refCTeCanc): - Validar chave de acesso do CTe referenciado Retornar o motivo da rejeição da Chave de Acesso: CNPJ zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 67, Número zerado, Tipo de emissão inválido, UF inválida ou DV inválido) [chCTe: 99999999999999999999999999999999999999999999] [Motivo: XXXXXXXXXXXX]

Obrig. 856 Rej. Rejeição: Chave de acesso do CTe referenciado inválida

Obrig. 824 Rej. Rejeição: CTe referenciado inexistente na base de dados da SEFAZ

H039 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição) e referenciado CTe cancelado (refCTeCanc): - O CTe referenciado deve existir Acesso BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Obrig. 825 Rej. Rejeição: CTe referenciado existe com diferença de chave de acesso [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]

H040 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição) e referenciado CTe cancelado (refCTeCanc): - O CTe referenciado não pode existir com diferença na chave de acesso Retornar a chave de acesso já autorizada, o número do protocolo e data de autorização do CTe [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD].

Página 33 / 110


<!-- página 34 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Obrig. 826 Rej. Rejeição: CTe referenciado deve estar cancelado

H041 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição) e referenciado CTe cancelado (refCTeCanc): - O CTe referenciado deve estar cancelado

Obrig. 827 Rej. Rejeição: CTe referenciado deve ser do mesmo emitente do CTe

H042 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição) e referenciado CTe cancelado (refCTeCanc): - O CTe referenciado deve possuir o mesmo CNPJ de emitente.

Obrig. 830 Rej. Rejeição: CTe referenciado deve ser do mesmo tipo de serviço

H043 Se Tipo do CTe = 0 (Normal) ou 3 (Substituição) e referenciado CTe cancelado (refCTeCanc): - O CTe referenciado deve ser do mesmo tipo de serviço

831 Rej. Rejeição: Número do Registro Estadual Inválido

Facult .

H044 Se tipo de serviço = Transporte de Pessoas e informado o Número do Registro Estadual, com UF de início igual à UF do Emitente Verificar situação do Número do Registro Estadual junto à base de dados da SEFAZ ou órgão responsável na UF autorizadora Observação: Validar o NroRegEstadual quando informado em &lt;rodoOS&gt; e no grupo &lt;prop&gt;

Validações da GTVe

H045 Se tipo de serviço for diferente de Transporte de Valores - O grupo de informações infGTVe não pode estar informado

Obrig. 881 Rej. Rejeição: Informações da GTVe não podem ser preenchidas para CTe OS diferente de transporte de valores H046 Se tipo de serviço for Transporte de Valores e informado grupo infGTVe, para cada uma das chaves informadas: - Validar chave de acesso da GTVe Retornar o motivo da rejeição da Chave de Acesso: CNPJ zerado ou inválido, Ano &lt; 2020 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 64, Número zerado, Tipo de emissão inválido, UF inválida ou DV inválido) [chCTe: 99999999999999999999999999999999999999999999] [Motivo: XXXXXXXXXXXX]

Obrig. 882 Rej. Rejeição: Chave de acesso da GTVe inválida

Obrig, 883 Rej. Rejeição: GTVe inexistente

H047 Se tipo de serviço for Transporte de Valores e informado grupo infGTVe, para cada uma das chaves informadas: - A GTVe deve existir na base de dados da SEFAZ Acesso BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Obrig. 884 Rej. Rejeição: GTVe com diferença de Chave de Acesso [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]

H048 Se tipo de serviço for Transporte de Valores e informado grupo infGTVe, para cada uma das chaves informadas: - A GTVe não pode existir com diferença na chave de acesso Retornar a chave de acesso já autorizada, o número do protocolo e data de autorização da GTVe [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD].

Obrig. 885 Rej. Rejeição: GTVe referenciada não pode estar cancelada [chCTe: 99999999999999999999999999999999999999999999]

H049 Se tipo de serviço for Transporte de Valores e informado grupo infGTVe, para cada uma das chaves informadas: - A GTVe não pode estar cancelada

Página 34 / 110


<!-- página 35 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Obrig. 886 Rej. Rejeição: GTVe referenciada deve ser do mesmo emitente do CTe OS

H050 Se tipo de serviço for Transporte de Valores e informado grupo infGTVe, para cada uma das chaves informadas: - A GTVe deve possuir o mesmo CNPJ de emitente do CTe OS.

Obrig. 887 Rej. Rejeição: GTVe em duplicidade no CTe OS

H051 Se tipo de serviço for Transporte de Valores e informado grupo infGTVe, para cada uma das chaves informadas: - Não podem ser informadas chaves duplicadas de GTVe no CTe OS

H052 Se tipo do componente da GTVe (infGTVe\Comp\tpComp) for igual a Outros (6), a tag xComp deve ser informada.

Obrig. 898 Rej. Rejeição: O nome do componente da GTVe para o tipo outros deve ser informado H053 A soma dos valores componentes das GTVe (infGTVe\Comp\vComp) de todas as GTVe informadas deve ser igual ao valor total da Prestação do Serviço (vPrest\vTPrest)  Observação: deverá ser tolerada uma diferença de R$ 0,10 em virtude de arredondamento

Obrig. 899 Rej. Rejeição: A soma dos componentes da GTVe deve ser igual ao valor da prestação do serviço

Validações de Valores

Obrig. 650 Rej. Rejeição: Valor total do serviço superior ao limite permitido (R$ 9.999.999,99)

H054 Se Tipo do CTe= 0 (Normal) ou 3 (Substituição): - Verificar se valor total do serviço não ultrapassa limite de R$ 9.999.999,99 OBS: A SEFAZ poderá aumentar o limite para contribuintes que operam com valores acima desse teto.

Obrig. 675 Rej. Rejeição: Valor do imposto não corresponde à base de cálculo X alíquota

H055 - Verificar se Valor do ICMS corresponde ao Valor da base de cálculo X Alíquota. Observação: Aplicar a regra de acordo com o grupo de informações de imposto informado (infCte/imp/ICMS). Considerar uma tolerância de R$ 0,01 para mais ou para menos.

H056 Valor a receber (vRec) deve ser menor ou igual ao Valor da Prestação do Serviço (vtPrest)

Obrig. 531 Rej. Rejeição: Valor a receber deve ser menor ou igual Valor da Prestação H057 Valor de INSS deve ser informado quando tomador for pessoa Jurídica (CNPJ informado) e tipo de serviço for igual a Transporte de Pessoas

Obrig. 760 Rej. Rejeição: INSS deve ser preenchido para tomador pessoa jurídica Validações de CFOP

Obrig. 676 Rej. Rejeição: CFOP informado inválido

H058 - Verificar se o CFOP informado pertence a operação de transporte. Observação: Verificar a relação de CFOP válidos no item 12 do MOC Visão Geral

Validações do CTe de Substituição

Obrig. 503 Rej. Rejeição: CTe substituto deve ter tipo de emissão = normal

H059 Se Tipo do CTe= 3 (Substituição): - O tipo de emissão deve ser normal

H060 Se Tipo do CTe= 3 (Substituição): - Deve existir o grupo de informações do CTe de substituição

Obrig. 505 Rej. Rejeição: Grupo CTe de Substituição não informado para o CTe de Substituição H061 Se Tipo do CTe= 3 (Substituição): - Validar chave de acesso do CTe OS substituído

Obrig. 858 Rej. Rejeição: Chave de acesso do CTe OS substituído inválida

Página 35 / 110


<!-- página 36 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Retornar o motivo da rejeição da Chave de Acesso: CNPJ zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 67, Número zerado, Tipo de emissão inválido, UF inválida ou DV inválido) [chCTe: 99999999999999999999999999999999999999999999] [Motivo: XXXXXXXXXXXX] H062 Se Tipo do CTe= 3 (Substituição): - O CTe substituído deve existir Acesso BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Obrig. 568 Rej. Rejeição: CTe a ser substituído inexistente

Obrig. 673 Rej. Rejeição: CTe substituído com diferença de Chave de Acesso [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]

H063 Se Tipo do CTe= 3 (Substituição): - CTe substituído não pode existir com diferença na Chave de Acesso Retornar a chave de acesso já autorizada, o número do protocolo e data de autorização do CTe [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]

H064 Se Tipo do CTe= 3 (Substituição): - O CTe substituído não pode estar cancelado

Obrig. 569 Rej. Rejeição: CTe a ser substituído deve estar com a situação autorizada (não pode estar cancelado) H065 Se Tipo do CTe= 3 (Substituição): - O CTe substituído não pode ter sido substituído anteriormente

Obrig. 570 Rej. Rejeição: CTe a ser substituído não pode ter sido substituído anteriormente H066 Se Tipo do CTe= 3 (Substituição): - O CTe substituído não pode ter sido complementado

Obrig. 659 Rej. Rejeição: CTe substituído não pode ter sido complementado

Obrig. 739 Rej. Rejeição: O CTe substituído deve possuir evento de Prestação do Serviço em Desacordo

H067 Se Tipo do CTe=3 (Substituição): - O CTe substituído deve possuir evento de Prestação do Serviço em Desacordo em situação autorizado.  Observação: Eventos de Cancelamento do Evento de Prestação em desacordo anulam eventos de Prestação em Descordo

H068 Se Tipo do CTe= 3 (Substituição): - O CTe substituído deve ser do Tipo = 0 (Normal) ou 3 (Substituição)

Obrig. 571 Rej. Rejeição: CTe a ser substituído deve ter Tipo = 0 (normal) ou 3 (Substituição) H069 Se Tipo do CTe=3 (Substituição): - CNPJ do emitente do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 510 Rej. Rejeição: CNPJ do emitente do CTe substituto deve ser igual ao informado no CTe substituído H070 Se Tipo do CTe=3 (Substituição) e informado tomador: - CNPJ/CPF do tomador do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 552 Rej. Rejeição: O CNPJ/CPF do tomador do CTe substituto deve ser igual ao informado no CTe substituído

H071 Se Tipo do CTe=3 (Substituição): - IE do emitente do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 553 Rej. Rejeição: A IE do emitente do CTe substituto deve ser igual ao informado no CTe substituído H072 Se Tipo do CTe=3 (Substituição): - UF de início da prestação do CTe substituto deve ser igual ao informado no CTe substituído

Obrig. 559 Rej. Rejeição: A UF de início da prestação deve ser igual ao informado no CTe substituído

H073 Se Tipo do CTe=3 (Substituição): Obrig. 560 Rej. Rejeição: A UF de fim da prestação deve ser igual ao

Página 36 / 110


<!-- página 37 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

informado no CTe substituído

- UF de fim da prestação do CTe substituto deve ser igual ao informado no CTe substituído

H074 Se Tipo do CTe= 3 (Substituição): - O CTe substituído deve ser do mesmo tipo de serviço do CTe substituto

Obrig. 834 Rej Rejeição: O tipo de serviço do CTe de substituição deve ser igual ao CTe substituído H075 Se Tipo do CTe=3 (Substituição): - A autorização do CTe de substituição deve ocorrer em até 60 dias, ou outro limite conforme critério definido pela SEFAZ (a SEFAZ Virtual deve considerar a hora local do emissor para a validação) da data de autorização do CTe objeto substituição

Obrig. 563

Rej. Rejeição: A substituição de um CTe deve ocorrer no prazo máximo de 60 dias contados da data de autorização do CTe objeto de Substituição

Validações da Data de Emissão

Obrig. 212 Rej. Rejeição: Data de emissão CTe posterior a data de recebimento

H076 Data/Hora de Emissão posterior à Data/Hora de Recebimento (A SEFAZ Virtual deve considerar a hora local do emissor para a validação). A SEFAZ deve tolerar uma diferença máxima de 5 minutos quando a data/hora de emissão for maior que a data de recebimento, em função da sincronização de horário de servidores.

Obrig. 228 Rej. Rejeição: Data de Emissão muito atrasada

H077 Se tipo de emissão for diferente de FS-DA (tpEmis=5) Data-Hora de Emissão com atraso superior a 168 horas em relação ao horário de recepção na SEFAZ Autorizadora.

Validações do Emitente

H078 Validar CNPJ Emitente (dígito controle, zeros ou nulo) Obrig. 207 Rej. Rejeição: CNPJ do emitente inválido

H079 IE Emitente deve ser informada (zeros ou nulo) Obrig. 229 Rej. Rejeição: IE do emitente não informada

Obrig. 209 Rej. Rejeição: IE do emitente inválida

H080 Validar IE Emitente (erro no dígito de controle) Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE, se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador.

Obrig. 614 Rej. Rejeição: IE do Substituto Tributário inválida

H081 Validar IE do Substituto Tributário, quando esta for informada (erro no dígito de controle)  Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE, se necessário.  Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador Ex: A validação dessa IE deverá levar em consideração da UF do tomador Esta regra estará dispensada quando o tomador não for informado

Página 37 / 110


<!-- página 38 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

230 Rej. Rejeição: IE do emitente não cadastrada

H082 Acessar Cadastro de Emitentes (Chave: UF, IE): - IE emitente não cadastrada

Facult .

H083 - IE Emitente deve estar vinculada ao CNPJ (tratar Regime Especial de IE única) Obrig. 231 Rej. Rejeição: IE do emitente não vinculada ao CNPJ

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do CTe

H084 - Emitente deve estar habilitado na base de dados para emissão do CTe  Observação: IE em situação irregular perante o fisco deve rejeitar por esta regra

Obrig. 712 Rej Rejeição: Código de Município diverge da UF de localização do emitente

H085 Município do Emitente deve pertencer à UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF é compatível com a sigla da UF informada)

H086 Código do Município do Emitente deve existir na Tabela Municípios do IBGE Obrig. 713 Rej. Rejeição: Município do Emitente inexistente

Validações do Tomador

Obrig. 444 Rej. Rejeição: CNPJ do tomador inválido

H087 Se CNPJ Tomador informado: - Validar CNPJ do Tomador (dígito de controle, zeros)

Obrig. 445 Rej. Rejeição: CPF do tomador inválido

H088 Se CPF Tomador informado: - Validar CPF do Tomador (dígito de controle, zeros)

Obrig. 447 Rej. Rejeição: Código de Município diverge da UF de localização tomador

H089 Se Tomador informado: - Município deve pertencer à UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF estão de acordo com a sigla da UF informada)

Obrig. 536 Rej. Rejeição: Município do Tomador inexistente

H090 Se Tomador informado: - Código do Município deve existir na Tabela Municípios do IBGE

Obrig. 481 Rej. Rejeição: IE deve ser informada para tomador Contribuinte

H091 Se indicador de tomador for igual a Contribuinte (indIEToma=1): - Rejeitar se o tomador não possuir informação da IE ou se estiver informado “ISENTO”

H092 Se indicador de tomador for igual a Isento de Inscrição (indIEToma=2): - Rejeitar se o tomador não possuir informação de IE ou se estiver informada diferente do literal “ISENTO"

Obrig. 482 Rej. Rejeição: IE do tomador isento deve ser preenchida com “ISENTO”  H093 Rejeitar quando informado tomador como Contribuinte Isento de Inscrição Estadual (indIEToma=2) em UF que não permite esta situação, conforme abaixo: - AM, BA, CE, GO, MG, MS, MT, PE, RN, SE, SP

Obrig. 617 Rej. Rejeição: UF do tomador não aceita ISENTO com Inscrição Estadual  H094 Se IE Tomador informado: - Validar IE do Tomador (erro no dígito de controle)  Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador.

Obrig. 448 Rej. Rejeição: IE do tomador inválida

Página 38 / 110


<!-- página 39 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| H095 Se IE Tomador informada: Facult 489 Rej. Rejeição: IE do tomador não cadastrada Acessar Cadastro de Contribuinte da UF (Chave: IE Tomador) (*1) . - IE deve estar cadastrada |  |  |
| --- | --- | --- |
| H096 Se IE e CNPJ Tomador informados: Facult 490 Rej. Rejeição: IE do tomador não vinculada ao CNPJ Acessar Cadastro de Contribuinte da UF (Chave: IE Tomador) (*1) . - IE deve estar vinculada ao CNPJ |  |  |
| H097 Se IE Tomador = “ISENTO” ou não informada Facult 719 Rej. Rejeição: IE do Tomador não informada Acessar Cadastro de Contribuinte da UF (*1) . - Tomador possui IE ativa na UF |  |  |
| (*1) Validação possível na operação interestadual ou no ambiente da SEFAZ Virtual utilizando o CCC-Cadastro Centralizado de Contribuintes |  |  |
| Validações Banco de Dados CTe |  |  |
| H098 Acessar BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro): Obrig. 539 Rej. Rejeição: Duplicidade de CTe, com diferença na Chave de - Verificar Duplicidade de CTe com diferença na Chave de Acesso Acesso (Campo de Código Numérico difere) [chCTe: Retornar a chave de acesso já autorizada, o número do protocolo e data de autorização [9999999999999999999999999999999999999999999] [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD] TZD] |  |  |
| H099 Acessar BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro): Obrig. 204 Rej. Rejeição: Duplicidade de CTe - Verificar Duplicidade de CTe [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS Retornar Protocolo e data de autorização. TZD] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]. Observação: Esta validação leva em consideração o ambiente de autorização do DF-e |  |  |
| H100 - Verificar se CTe está cancelado Obrig. 218 Rej. Rejeição: CTe já está cancelado na base de dados da Retornar Protocolo e data de autorização do cancelamento. SEFAZ [nProt:999999999999999][dhCanc: AAAA-MM-DDTHH:MM:SS TZD]. [nProt:999999999999999][dhCanc: AAAA-MM-DDTHH:MM:SS TZD]. |  |  |
|  | Validações do CTe Complementar |  |
|  | Observação: Podem ser informados até 10 CTe que serão complementados pelo CTe complementar, as seguintes regras se aplicam a todos CTe informados |  |
| H101 Se Tipo do CTe = 1 (CTe complementar): Obrig. 269 Rej. Rejeição: CNPJ Emitente do CTe Complementar difere do - Verificar se o Conhecimento complementado foi emitido pelo mesmo CNPJ. CNPJ do CT complementado |  |  |
| H102 Se Tipo do CTe= 1 (Complementar): Obrig. 859 Rej. Rejeição: Chave de acesso do CTe OS complementado - Validar chave de acesso do CTe OS complementado inválida Retornar o motivo da rejeição da Chave de Acesso: CNPJ zerado ou inválido, Ano &lt; 2009 ou maior que atual, Mês inválido (0 ou &gt; 12), Modelo diferente de 67, Número zerado, Tipo de emissão inválido, UF inválida ou DV inválido) [chCTe: 99999999999999999999999999999999999999999999] |  |  |

Página 39 / 110


<!-- página 40 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

[Motivo: XXXXXXXXXXXX]

Obrig. 267 Rej. Rejeição: CTe Complementar referência um CTe inexistente

H103 Se Tipo do CTe = 1 (CTe complementar): - Verificar se existe o CTe complementado. Acesso BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Obrig. 671 Rej. Rejeição: CTe complementado no CTe complementar com diferença de Chave de Acesso [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD].

H104 Se Tipo do CTe = 1 (CTe complementar): Acessar BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro) - Verificar se o CTe complementado existe com diferença na Chave de Acesso Retornar a chave de acesso já autorizada, o número do protocolo e data de autorização do CTe [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]

Obrig. 491 Rej. Rejeição: CTe complementado é diferente de Normal ou Substituição

H105 Se Tipo do CTe = 1 (CTe complementar): - CTe complementado deve ser do tipo Normal ou Substituição. Acessar BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Obrig. 655 Rej. Rejeição: CTe complementado deve estar com a situação autorizada (não pode estar cancelado)

H106 Se Tipo do CTe = 1 (CTe complementar): - Verificar se o CTe complementado está com Situação: Autorizado o Uso. Acesso BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro)

Obrig. 657 Rej. Rejeição: CTe complementado não pode ter sido substituído

H107 Se Tipo do CTe= 1 (Complementar): - Verificar se o CTe complementado foi substituído.

Obrig. 520 Rej Rejeição: CTe não pode receber mais do que 10 CTe Complementares

H108 Se Tipo do CT=e 1 (Complementar): - Verificar o número de Complementos que o CTe complementado já recebeu, não podendo exceder o limite de 10 CTe complementares para um mesmo CTe.

Obrig. 804 Rej Rejeição: O CNPJ/CPF do tomador do CTe complementar deve ser igual ao informado no CTe complementado

H109 Se Tipo do CT=e 1 (Complementar) e informado Tomador: - CNPJ/CPF do tomador do CTe complementar deve ser igual ao informado no CTe complementado

H110 Se Tipo do CT=e 1 (Complementar): - IE do emitente do CTe complementar deve ser igual ao informado no CTe complementado

Obrig. 805 Rej Rejeição: A IE do emitente do CTe complementar deve ser igual ao informado no CTe complementado  H111 Se Tipo do CT=e 1 (Complementar): - UF de início da prestação do CTe complementar deve ser igual ao informado no CTe complementado

Obrig. 811 Rej Rejeição: A UF de início da prestação deve ser igual ao informado no CTe complementado

Obrig. 812 Rej Rejeição: A UF de fim da prestação deve ser igual ao informado no CTe complementado

H112 Se Tipo do CTe=1 (Complementar): - UF de fim da prestação do CTe Complementar deve ser igual ao informado no CTe Complementado

H113 Se Tipo do CTe=1 (Complementar): - O CTe complementar deve ser do mesmo tipo de serviço do CTe complementado

Obrig. 835 Rej. Rejeição: O tipo de serviço do CTe complementar deve ser igual ao CTe complementado H114 Se Tipo do CTe=1 (Complementar) e informados múltiplos CTe para serem complementados:

Obrig. 907 Rej. Rejeição: CTe complementado não pode estar repetido no mesmo CTe Complementar

Página 40 / 110


<!-- página 41 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

A chave de acesso do CTe complementada não pode estar repetida no CTe complementar

Validações do Início e Fim da Prestação

Obrig. 493 Rej. Rejeição: Código de Município diverge da UF de envio

H115 Município de envio do CTe diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF estão de acordo com a sigla da UF informada)

H116 Código do Município de envio do CTe inexistente (Tabela Municípios do IBGE) Obrig. 537 Rej. Rejeição: Município de Envio inexistente

Obrig. 456 Rej. Rejeição: Código de Município diverge da UF de início da prestação

H117 Se informado Município de início da prestação: - Verificar se diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF estão de acordo com a sigla da UF informada)

H118 Se informado Município de início da prestação: - Verificar se existe na Tabela Municípios do IBGE

Obrig. 541 Rej. Rejeição: Município de início da prestação inexistente  H119 Se informado Município de término da prestação: - Verificar se diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF estão de acordo com a sigla da UF informada)

Obrig. 414 Rej. Rejeição: Código de Município diverge da UF de término da prestação  H120 Se informado Município de término da prestação: - Verificar se existe na Tabela Municípios do IBGE

Obrig. 542 Rej. Rejeição: Município de término da prestação inexistente  Validações dos Autorizados ao XML do CTe OS

Obrig. 699 Rej. Rejeição: CNPJ autorizado para download inválido

H121 Se informada autorização download XML com CNPJ: - Validar CNPJ (zeros ou dígito inválido)

Obrig. 700 Rej. Rejeição: CPF autorizado para download inválido

H122 Se informada autorização download do XML com CPF: - Validar CPF (zeros, nulo, números repetidos (111,222, etc.), ou dígito de controle inválido)

H123 Se informada autorização download XML: - Verificar se existe duplicidade de CPF/CNPJ informado no CTe

Obrig. 715 Rej Rejeição: Documento autorizado ao XML duplicado no CTe  H124 Verificar se CNPJ/CPF informado já não existe declarado como um dos atores do CTe Obrig. 828 Rej. Rejeição: CNPJ/CPF autorizado já declarado no CTe (remet/dest/exped/receb/tom) Validações do Responsável Técnico

H125 Não informado o grupo de informações do responsável técnico Observação: Implementação à critério da UF

Facul. 867 Rej. Rejeição: Obrigatória as informações do responsável técnico  H126 Se informado grupo do responsável técnico (infRespTec): - Validar CNPJ (dígito controle, zeros ou nulo).

Obrig. 836 Rej. Rejeição: CNPJ do desenvolvedor do sistema inválido (zerado ou dígito inválido) H127 Obrigatória a informação do identificador do CSRT (tag:idCSRT) e Hash do CSRT (tag: hashCSRT)

Facul. 868 Rej. Rejeição: Obrigatória a informação do identificador do CSRT e do Hash do CSRT

Página 41 / 110


<!-- página 42 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Observação: Implementação futura

Validações do QR Code

H128 O grupo de informações do QRCode (infCTeSupl) deve ser informado Obrig. 850 Rej. Rejeição: O QR Code do CTe deve ser informado

Obrig. 851 Rej. Rejeição: Endereço do site da UF da Consulta via QR Code diverge do previsto

H129 Endereço do site do Portal Nacional para a Consulta via QR Code difere do previsto. Nota: O uso diferenciado de maiúsculas ou minúsculas não deve ser considerado na validação. Observação: Para consultar as URLs utilizadas no QR Code, acesse: https://dfe- portal.svrs.rs.gov.br/CTe/Servicos

H130 Parâmetro Chave de Acesso no QR Code diverge da Chave de Acesso do CTe Obrig. 852 Rej. Rejeição: Parâmetro chave de acesso do QR Code divergente do CTe H131 Se tipo de emissão for igual a FS-DA (tpEmis=5): O parâmetro sign deve informado no QR-Code

Obrig. 853 Rej. Rejeição: Parâmetro sign não informado no QR Code para emissão em contingência H132 Se tipo de emissão for igual a Normal ou SVC: O parâmetro sign não deve ser informado no QR-Code

Obrig. 854 Rej. Rejeição: Parâmetro sign não deve ser informado no QR Code para emissão Normal H133 Se tipo de emissão for igual FS-DA (tpEmis=5), EPEC (tpEmis=4): Valor da assinatura (sign) do QR-Code difere do valor calculado

Obrig. 855 Rej. Rejeição: Assinatura do QR-Code difere do calculado

As validações referentes ao QR Code serão aplicadas somente após data previamente acertada entre Fisco e empresas, podendo essa data ser de prazo distinto e superior da data de entrada

em produção deste MOC.

Nota: A critério da SEFAZ Autorizadora a mensagem de erro poderá receber um texto adicional detalhando melhor a rejeição ou passando

alguma instrução ao contribuinte, observando que esta mensagem complementar deverá vir após a mensagem de rejeição do MOC, entre

colchetes, com o literal “Det:

[Det: XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX]

Nota 2: Cada GTVe relacionada no CTe OS deverá receber o evento de marcação automático “Autorizado CTe OS” (240180).

Em caso de cancelamento do CTe OS, as mesmas GTVe deverão receber o evento “Cancelado CTe OS” (240181).

Página 42 / 110


<!-- página 43 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Nota 3: Cada CTe relacionado no grupo CTe Complementar deverá receber o evento de marcação automático “Autorizado CTe Complementar”

(240130).

Em caso de cancelamento do CTe Complementar, os mesmos CTe deverão receber o evento “Cancelado CTe Complementar” (240131).

2.3 Regras de Validação da GTVe (Modelo 64)  As validações descritas a seguir aplicam-se a GTVe enviada ao serviço de recepção Síncrono (MOC Visão Geral - item 4.5).

| Grupo | Descrição |
| --- | --- |
| D | Validação do Certificado de Assinatura |
| E | Validação da Assinatura Digital |

| # | Regra de Validação | Aplic | cStat | Efeito | Mensagem |
| --- | --- | --- | --- | --- | --- |
| Validações Gerais |  |  |  |  |  |
| I01 Verificar se o tipo do ambiente da GTVe difere do ambiente do Web Service Obrig. 252 Rej. Rejeição: Ambiente informado diverge do Ambiente de recebimento |  |  |  |  |  |
| I02 Se Tipo do Ambiente for igual 2 (homologação) o campo razão social (xNome) do remetente Obrig. 646 Rej. Rejeição: CTe emitido em ambiente de homologação deve ser informado com a literal: com Razão Social do remetente diferente de “CTE EMITIDO EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL” CTE EMITIDO EM AMBIENTE DE HOMOLOGACAO – SEM VALOR FISCAL |  |  |  |  |  |
| I03 Se Tipo do Ambiente for igual 2 (homologação) o campo razão social (xNome) do destinatário Obrig. 649 Rej. Rejeição: CTe emitido em ambiente de homologação com deve ser informado com a literal: Razão Social do destinatário diferente de CTE EMITIDO EM “CTE EMITIDO EM AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL” AMBIENTE DE HOMOLOGACAO - SEM VALOR FISCAL |  |  |  |  |  |
| I04 A série informada não deve estar na faixa entre 890-899 (reservada) Obrig. 670 Rej. Rejeição: Série utilizada não permitida no webservice |  |  |  |  |  |
| I05 Sigla da UF do Emitente difere da UF da chave de acesso Obrig. 247 Rej. Rejeição: Sigla da UF do Emitente diverge da UF autorizadora |  |  |  |  |  |
| I06 Se forma de emissão da GTVe for diferente de 2 (Contingência Off-line): Obrig. 874 Rej. Rejeição: Data e Justificativa de entrada em contingência não dhCont e xJust não devem ser informados devem ser informadas para tipo de emissão diferente de Contingência Off-line |  |  |  |  |  |
| I07 Se forma de emissão da GTVe for igual a 2 (Contingência Off-line): Obrig. 587 Rej. Rejeição: Data e Justificativa de entrada em contingência |  |  |  |  |  |

Página 43 / 110


<!-- página 44 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

dhCont e xJust devem ser informados devem ser informadas

I08 Se Data de entrada em contingência estiver informada, esta deve ser menor ou igual à data de emissão

Obrig. 588 Rej. Rejeição: Data de entrada em contingência posterior a data de emissão. I09 Se Ambiente de Autorização SVC: - Tipo de Emissão difere do tpEmis da SVC (7=SVC-RS e 8=SVC-SP)

Obrig. 516 Rej. Rejeição: O tpEmis informado é incompatível com SVC- [SP/RS] I10 Chave de acesso inválida (modelo diferente de 64) Obrig. 875 Rej. Rejeição: Chave de acesso inválida (modelo diferente de 64)

Obrig. 227 Rej. Rejeição: Erro na composição do Campo ID

I11 Verificar Campo ID: - Falta literal "CTe" - Chave de Acesso do campo ID difere da concatenação dos campos correspondentes

I12 Dígito Verificador inválido da Chave de acesso resultante da concatenação dos campos correspondentes

Obrig. 253 Rej. Rejeição: Dígito Verificador da chave de acesso composta inválido I13 Se indicador de tomador for igual a Contribuinte (indIEToma=1): - Rejeitar se o tomador indicado (toma ou tomaTerceiro) não possuir informação da IE ou se estiver informado “ISENTO”

Obrig. 481 Rej. Rejeição: IE deve ser informada para tomador Contribuinte

Obrig. 482 Rej. Rejeição: IE do tomador isento deve ser preenchida com “ISENTO”

I14 Se indicador de tomador for igual a Isento de Inscrição (indIEToma=2): - Rejeitar se o tomador indicado (toma ou tomaTerceiro) não possuir informação de IE ou se estiver informada diferente do literal “ISENTO"

I15 Rejeitar quando informado tomador como Contribuinte Isento de Inscrição Estadual (indIEToma=2) em UF que não permite esta situação, conforme abaixo: - AM, BA, CE, GO, MG, MS, MT, PE, RN, SE, SP

Obrig. 617 Rej. Rejeição: UF do tomador não aceita ISENTO com Inscrição Estadual  Validações da Data de Emissão

Obrig. 212 Rej. Rejeição: Data de emissão CTe posterior a data de recebimento

I16 Data/Hora de Emissão posterior à Data/Hora de Recebimento (A SEFAZ Virtual deve considerar a hora local do emissor para a validação). A SEFAZ deve tolerar uma diferença máxima de 5 minutos quando a data/hora de emissão for maior que a data de recebimento, em função da sincronização de horário de servidores.

Obrig. 228 Rej. Rejeição: Data de Emissão muito atrasada

I17 Se tipo de emissão for diferente de Contingência Off-line (tpEmis=2): Data-Hora de Emissão com atraso superior a 30 dias em relação ao horário de recepção na SEFAZ Autorizadora.

Validações do Emitente

I18 Validar CNPJ Emitente (dígito controle, zeros ou nulo) Obrig. 207 Rej. Rejeição: CNPJ do emitente inválido  I19 IE Emitente deve ser informada (zeros ou nulo) Obrig. 229 Rej. Rejeição: IE do emitente não informada

Página 44 / 110


<!-- página 45 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Obrig. 209 Rej. Rejeição: IE do emitente inválida

I20 Validar IE Emitente (erro no dígito de controle) Obs.: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE, se necessário.  Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador.

Obrig. 614 Rej.

I21 Validar IE do Substituto Tributário, quando esta for informada (erro no dígito de controle) Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE, se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador Exemplo: A validação dessa IE deverá levar em consideração da UF do tomador da GTVe

I22 Acessar Cadastro de Emitentes (Chave: UF, IE): - IE emitente não cadastrada

Facult. 230 Rej. Rejeição: IE do emitente não cadastrada  I23 - IE Emitente deve estar vinculada ao CNPJ (tratar Regime Especial de IE única) Obrig. 231 Rej. Rejeição: IE do emitente não vinculada ao CNPJ  I24 - Emitente deve estar habilitado na base de dados para emissão do CTe OS  Observação: IE em situação irregular perante o fisco deve rejeitar por esta regra

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do CTe

I25 Município do Emitente diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF é compatível com a sigla da UF informada)

Obrig. 712 Rej. Rejeição: Código de Município diverge da UF de localização do emitente I26 Código do Município Emitente inexistente (Tabela Municípios do IBGE) Obrig. 713 Rej. Rejeição: Município do Emitente inexistente

Validações do Remetente

Obrig. 415 Rej. Rejeição: CNPJ do remetente inválido

I27 Se CNPJ Remetente informado: - Validar CNPJ Remetente (dígito de controle, zeros)

Obrig. 416 Rej. Rejeição: CPF do remetente inválido

I28 Se CPF Remetente informado: - Validar CPF Remetente (dígito de controle, zeros)

I29 Município do Remetente deve pertencer à UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF é compatível com a sigla da UF informada)

Obrig. 418 Rej. Rejeição: Código de Município diverge da UF de localização remetente I30 Código do Município do Remetente deve existir (Tabela Municípios do IBGE) Obrig. 532 Rej. Rejeição: Município do Remetente inexistente

Página 45 / 110


<!-- página 46 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Obrig. 419 Rej. Rejeição: IE do remetente inválida

I31 Se IE Remetente informada: - Validar IE do Remetente (erro no dígito de controle)  Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com zeros não significativos previstos na definição do formato da IE se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador.

Facult. 421 Rej. Rejeição: IE do remetente não cadastrada

I32 Se IE Remetente informada: Acessar Cadastro de Contribuinte da UF (Chave: IE Remet.) (*1) - IE deve estar cadastrada

Facult. 422 Rej. Rejeição: IE do remetente não vinculada ao CNPJ

I33 Se IE e CNPJ Remetente informados: Acessar Cadastro de Contribuinte da UF (Chave: IE Remet.) (*1) - IE deve estar vinculada ao CNPJ

Facult. 716 Rej. Rejeição: IE do Remetente não informada

I34 Se IE Remetente = “ISENTO” ou não informada Acessar Cadastro de Contribuinte da UF (*1) - Remetente possui IE ativa na UF

(*1) Validação possível na operação interestadual ou no ambiente da SEFAZ Virtual utilizando o CCC-Cadastro Centralizado de Contribuintes.

Validações do Destinatário

I35 Se CNPJ Destinatário informado: - Validar CNPJ do Destinatário (dígito de controle, zeros)

Obrig. 208 Rej. Rejeição: CNPJ do destinatário inválido  I36 Se CPF Destinatário informado: - Validar CPF do Destinatário (dígito de controle, zeros)

Obrig. 237 Rej. Rejeição: CPF do destinatário inválido  I37 Município do Destinatário deve pertencer à UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF estão de acordo com a sigla da UF informada)

Obrig. 424 Rej. Rejeição: Código de Município diverge da UF de localização destinatário  I38 Código do Município do Destinatário deve existir (Tabela Municípios do IBGE) Obrig. 533 Rej. Rejeição: Município do Destinatário inexistente  I39 Se IE Destinatário informado: - Validar IE do Destinatário (erro no dígito de controle ou conteúdo diferente de “ISENTO”)  Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com zeros não significativos previstos na definição do formato da IE se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser

Obrig. 210 Rej. Rejeição: IE do destinatário inválida

Página 46 / 110


<!-- página 47 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador. |  |  |
| --- | --- | --- |
| I40 Se IE Destinatário informada: Facult. 426 Rej. Rejeição: IE do destinatário não cadastrada Acessar Cadastro de Contribuinte da UF (Chave: IE Dest.) (*1) - IE deve estar cadastrada |  |  |
| I41 Se IE e CNPJ Destinatário informados: Facult. 427 Rej. Rejeição: IE do destinatário não vinculada ao CNPJ Acessar Cadastro de Contribuinte da UF (Chave: IE Dest.) (*1) - IE deve estar vinculada ao CNPJ (Tratar Regime Especial de IE única) |  |  |
| I42 Se IE Destinatário = “ISENTO” ou não informada Facult. 232 Rej. Rejeição: IE do destinatário não informada Acessar Cadastro de Contribuinte da UF (*1) - Destinatário possui IE ativa na UF |  |  |
| I43 Se Inscr. SUFRAMA do Destinatário informada: Obrig. 235 Rej. Rejeição: Inscrição SUFRAMA inválida - Verificar dígito controle da Inscr. SUFRAMA |  |  |
| I44 Se Inscr. SUFRAMA informada: Obrig. 251 Rej. Rejeição: UF/Município destinatário não pertence a SUFRAMA - Verificar UF destinatário = AC-Acre, ou AM-Amazonas, ou RO-Rondônia, ou RR-Roraima, ou AP-Amapá (só para municípios 1600303-Macapá e 1600600-Santana) |  |  |
|  | (*1) Validação possível na operação interestadual ou no ambiente da SEFAZ Virtual utilizando o CCC-Cadastro Centralizado de Contribuintes |  |
| Validações do Tomador (Aplicável ao tomador terceiro indicado no grupo tomaTerceiro) |  |  |
| I45 Se CNPJ Tomador informado: Obrig. 444 Rej. Rejeição: CNPJ do tomador inválido - Validar CNPJ do Tomador (dígito de controle, zeros) |  |  |
| I46 Se CPF Tomador informado: Obrig. 445 Rej. Rejeição: CPF do tomador inválido - Validar CPF do Tomador (dígito de controle, zeros) |  |  |
| I47 Se Tomador informado: Obrig. 447 Rej. Rejeição: Código de Município diverge da UF de localização - Município deve pertencer à UF (verificar se as 2 posições da esquerda do código tomador de município que identifica o código da UF estão de acordo com a sigla da UF informada) |  |  |
| I48 Se Tomador informado: Obrig. 536 Rej. Rejeição: Município do Tomador inexistente - Código do Município deve existir (Tabela Municipios do IBGE) |  |  |
| I49 Se IE Tomador informado: Obrig. 448 Rej. Rejeição: IE do tomador inválida - Validar IE do Tomador (erro no dígito de controle) Observação: Antes da validação, a IE deverá ser normalizada, na aplicação da SEFAZ, com o acréscimo de zeros não significativos previstos na definição do formato da IE se necessário. Exemplo: IE informada 130000019, formato da IE: NNNNNNNNNND, a IE deve ser |  |  |

Página 47 / 110


<!-- página 48 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| padronizada para 00130000019, com o acréscimo dos zeros não significativos necessários para a validação do dígito verificador. |  |  |
| --- | --- | --- |
| I50 Se IE Tomador informada: Facult. 489 Rej. Rejeição: IE do tomador não cadastrada Acessar Cadastro de Contribuinte da UF (Chave: IE Tomador) (*1) - IE deve estar cadastrada |  |  |
| I51 Se IE e CNPJ Tomador informados: Facult. 490 Rej. Rejeição: IE do tomador não vinculada ao CNPJ Acessar Cadastro de Contribuinte da UF (Chave: IE Tomador) (*1) - IE deve estar vinculada ao CNPJ |  |  |
| I52 Se IE Tomador = “ISENTO” ou não informada Facult. 719 Rej. Rejeição: IE do Tomador não informada Acessar Cadastro de Contribuinte da UF (*1) - Tomador possui IE ativa na UF |  |  |
| I53 Se informado tomador terceiro: Obrig. 799 Rej. Rejeição: Identificação do tomador utilizada em outro papel no - Verificar se o par CNPJ/IE ou CPF/IE do tomador terceiro existe declarado em um dos CTe (CNPJ/CPF ou IE) grupos: remetente ou destinatário |  |  |
|  | (*1) Validação possível na operação interestadual ou no ambiente da SEFAZ Virtual utilizando o CCC-Cadastro Centralizado de Contribuintes |  |
| Validações Banco de Dados GTVe |  |  |
| I54 Acessar BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro): Obrig. 539 Rej. Rejeição: Duplicidade de CTe, com diferença na Chave de - Verificar Duplicidade de GTVe com diferença na Chave de Acesso Acesso (Campo de Código Numérico difere) [chCTe: Retornar a chave de acesso já autorizada, o número do protocolo e data de autorização [9999999999999999999999999999999999999999999] [chCTe: 99999999999999999999999999999999999999999999] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD] [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD] |  |  |
| I55 Acessar BD CTE (Chave: UF, CNPJ Emit, Modelo, Série, Nro): Obrig. 204 Rej. Rejeição: Duplicidade de CTe - Verificar Duplicidade de GTVe [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD] Retornar Protocolo e data de autorização. [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]. Observação: Esta validação leva em consideração o ambiente de autorização do DF-e |  |  |
| I56 - Verificar se GTVe está cancelada Obrig. 218 Rej. Rejeição: CTe já está cancelado na base de dados da SEFAZ |  |  |

Página 48 / 110


<!-- página 49 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Retornar Protocolo e data de autorização do evento de cancelamento. [nProt:999999999999999][dhCanc: AAAA-MM-DDTHH:MM:SS TZD]

[nProt:999999999999999][dhCanc: AAAA-MM-DDTHH:MM:SS TZD]. Validações de Município

I57 Município de envio da GTVe diverge da UF (verificar se as 2 posições da esquerda do código que identifica o código da UF estão de acordo com a sigla da UF informada)

Obrig. 493 Rej. Rejeição: Código de Município diverge da UF de envio  I58 Código do Município de envio da GTVe inexistente (Tabela Municípios do IBGE) Obrig. 537 Rej. Rejeição: Município de Envio inexistente  I59 Se informado grupo origem da GTVe: - Município de origem da GTVe diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF estão de acordo com a sigla da UF informada)

Obrig. 877 Rej. Rejeição: Código de Município diverge da UF de origem

Obrig. 878 Rej. Rejeição: Município de Origem inexistente

I60 Se informado grupo origem da GTVe: Código do Município de origem inexistente (Tabela Municípios do IBGE)

Obrig. 879 Rej. Rejeição: Código de Município diverge da UF de destino

I61 Se informado grupo destino da GTVe: Município de destino da GTVe diverge da UF (verificar se as 2 posições da esquerda do código de município que identifica o código da UF estão de acordo com a sigla da UF informada)

Obrig. 880 Rej. Rejeição: Município de destino inexistente

I62 Se informado grupo destino da GTVe: Código do Município de destino da GTVe inexistente (Tabela Municípios do IBGE)

Validações dos Autorizados ao XML da GTVe

Obrig. 699 Rej. Rejeição: CNPJ autorizado para download inválido

I63 Se informada autorização download XML com CNPJ: - Validar CNPJ (zeros ou dígito inválido)

Obrig. 700 Rej. Rejeição: CPF autorizado para download inválido

I64 Se informada autorização download do XML com CPF: - Validar CPF (zeros, nulo, números repetidos (111, 222, etc.), ou dígito de controle inválido)

I65 Se informada autorização download XML: - Verificar se existe duplicidade de CPF/CNPJ informado na GTVe

Obrig. 715 Rej. Rejeição: Documento autorizado ao XML duplicado no CTe

I66 Verificar se CNPJ/CPF informado já não existe declarado como um dos atores da GTVe Obrig. 828 Rej. Rejeição: CNPJ/CPF autorizado já declarado no CTe (remet/dest/exped/receb/tom) Validações do Responsável Técnico

I67 Não informado o grupo de informações do responsável técnico

Facul. 867 Rej. Rejeição: Obrigatória as informações do responsável técnico

Observação: Implementação à critério da UF

Página 49 / 110


<!-- página 50 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

Facul. 836 Rej. Rejeição: CNPJ do desenvolvedor do sistema inválido (zerado ou dígito inválido)

I68 Se informado grupo do responsável técnico (infRespTec): - Validar CNPJ (dígito controle, zeros ou nulo).

I69 Obrigatória a informação do identificador do CSRT (tag:idCSRT) e Hash do CSRT

Facul. 868 Rej. Rejeição: Obrigatória a informação do identificador do CSRT e do Hash do CSRT

(tag: hashCSRT)

Observação: Implementação à critério da UF

Validações do IR Code

I70 O grupo de informações do QRCode (infCTeSupl) deve ser informado Obrig. 850 Rej. Rejeição: O QR Code do CTe deve ser informado

Obrig. 851 Rej. Rejeição: Endereço do site da UF da Consulta via QR Code diverge do previsto

I71 Endereço do site do Portal Nacional para a Consulta via QR Code difere do previsto. Nota: O uso diferenciado de maiúsculas ou minúsculas não deve ser considerado na validação. Observação: Para consultar as URLs utilizadas no QR Code, acesse: https://dfe- portal.svrs.rs.gov.br/CTe/Servicos

I72 Parâmetro Chave de Acesso no QR Code diverge da Chave de Acesso da GTVe Obrig. 852 Rej. Rejeição: Parâmetro chave de acesso do QR Code divergente do CTe I73 Se tipo de emissão for igual a Contingência Off-line (tpEmis=2): O parâmetro sign deve informado no QR-Code

Obrig. 853 Rej. Rejeição: Parâmetro sign não informado no QR Code para emissão em contingência I74 Se tipo de emissão for igual a Normal ou SVC: O parâmetro sign não deve ser informado no QR-Code

Obrig. 854 Rej. Rejeição: Parâmetro sign não deve ser informado no QR Code para emissão Normal I75 Se tipo de emissão for igual a Contingência Off-line (tpEmis=2): Valor da assinatura (sign) do QR-Code difere do valor calculado

Obrig. 855 Rej. Rejeição: Assinatura do QR-Code difere do calculado

Nota: A critério da SEFAZ Autorizadora a mensagem de erro poderá receber um texto adicional detalhando melhor a rejeição ou passando

alguma instrução ao contribuinte, observando que esta mensagem complementar deverá vir após a mensagem de rejeição do MOC, entre

colchetes, com o literal “Det:

[Det: XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX]

Página 50 / 110


<!-- página 51 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

3 Leiaute do CTe de Transporte de Carga (Modelo 57)

Legendas coluna Ele (Elemento): A – Atributo, E – Elemento, G – Grupo, ES – Elemento da Sequência, CE – Choice Element (escolha entre elementos), CG – Choice Group (Escolha entre grupos).  Legendas coluna Tipo: N – Numérico, C – Caracteres, D – Data  ERXX – Expressão Regular (ver tabela de expressões regulares)  DXX – Valores de Domínio (ver tabela de valores de domínio)  Ocorr: 0 - 1 (opcional sem repetição), 1 – 1 (obrigatório sem repetição), 0 – n (opcional com múltiplas ocorrências), 1 – n (obrigatório com múltiplas ocorrências).

| # | Campo | Nível | Descrição | Ele | Tipo | Ocorr. | Tamanho | Domínio | Exp.Reg. | Observações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | infCte | 0 | Informações do CTe | G |  | 1 - 1 |  |  |  |  |
| 2 | versao | 1 | Versão do leiaute | A | C | 1 - 1 |  |  | ER56 | Ex: "4.00" |
| 3 | Id | 1 | Identificador da tag a ser assinada | A | C | 1 - 1 | 47 |  | ER45 | Informar a chave de acesso do CTe e precedida do literal "CTe" |
| 4 | ide | 1 | Identificação do CTe | G |  | 1 - 1 |  |  |  |  |
| 5 | cUF | 2 | Código da UF do emitente do CTe. | E | N | 1 - 1 | 2 | D2 |  | Utilizar a Tabela do IBGE. |
| 6 | cCT | 2 | Código numérico que compõe a Chave de Acesso. | E | C | 1 - 1 | 8 |  | ER41 | Número aleatório gerado pelo emitente para cada CTe, com o objetivo de evitar acessos indevidos ao documento. |
| 7 | CFOP | 2 | Código Fiscal de Operações e Prestações | E | C | 1 - 1 | 4 |  | ER51 |  |
| 8 | natOp | 2 | Natureza da Operação | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 9 | mod | 2 | Modelo do documento fiscal | E | N | 1 - 1 | 2 | D7 |  | Utilizar o código 57 para identificação do CTe, emitido em substituição aos modelos de conhecimentos em papel. |
| 10 | serie | 2 | Série do CTe | E | C | 1 - 1 | 1 - 3 |  | ER34 | Preencher com "0" no caso de série única |
| 11 | nCT | 2 | Número do CTe | E | C | 1 - 1 | 1 - 9 |  | ER32 |  |
| 12 | dhEmi | 2 | Data e hora de emissão do CTe | E | C | 1 - 1 | 21 |  | ER1 | Formato AAAA-MM-DDTHH:MM:DD TZD |
| 13 | tpImp | 2 | Formato de impressão do DACTE | E | N | 1 - 1 | 1 | D1 |  | Preencher com: 1 - Retrato; 2 - Paisagem. |
| 14 | tpEmis | 2 | Forma de emissão do CTe | E | N | 1 - 1 | 1 | D19 |  | Preencher com: 1 - Normal; 3 - Regime Especial NFF; 4 - EPEC pela SVC; |

Página 51 / 110


<!-- página 52 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  | 5 - Contingência FSDA; 7 - Autorização pela SVC-RS; 8 - Autorização pela SVC-SP |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 15 | cDV | 2 | Digito Verificador da chave de acesso do CTe | E | C | 1 - 1 | 1 |  | ER42 | Informar o dígito de controle da chave de acesso do CTe, que deve ser calculado com a aplicação do algoritmo módulo 11 (base 2,9) da chave de acesso. |
| 16 | tpAmb | 2 | Tipo do Ambiente | E | N | 1 - 1 | 1 | D1 |  | Preencher com:1 - Produção; 2 - Homologação. |
| 17 | tpCTe | 2 | Tipo do CTe | E | N | 1 - 1 | 1 | D39 |  | Preencher com: 0 - CTe Normal; 1 - CTe de Complemento de Valores; 3 - CTe de Substituição |
| 18 | procEmi | 2 | Identificador do processo de emissão do CTe | E | N | 1 - 1 | 1 | D43 |  | Preencher com: 0 - emissão de CTe com aplicativo do contribuinte; 3- emissão CTe pelo contribuinte com aplicativo fornecido pelo SEBRAE. |
| 19 | verProc | 2 | Versão do processo de emissão | E | C | 1 - 1 | 1 - 20 |  | ER36 | Informar a versão do aplicativo emissor de CTe. |
| 20 | indGlobalizado | 2 | Indicador de CTe globalizado | E | N | 0 - 1 | 1 | D20 |  | Informar valor 1 quando for globalizado e não informar a tag quando não tratar de CTe globalizado |
| 21 | cMunEnv | 2 | Código do Município de envio do CTe (de onde o documento foi transmitido) | E | C | 1 - 1 | 7 |  | ER3 | Utilizar a tabela do IBGE. Informar 9999999 para as operações com o exterior. |
| 22 | xMunEnv | 2 | Nome do Município de envio do CTe (de onde o documento foi transmitido) | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar PAIS/Município para as operações com o exterior. |
| 23 | UFEnv | 2 | Sigla da UF de envio do CTe (de onde o documento foi transmitido) | E | C | 1 - 1 | 2 | D11 |  | Informar 'EX' para operações com o exterior. |
| 24 | modal | 2 | Modal | E | N | 1 - 1 | 2 | D42 |  | Preencher com: 01-Rodoviário; 02-Aéreo; 03-Aquaviário; 04-Ferroviário; 05-Dutoviário; 06-Multimodal; |
| 25 | tpServ | 2 | Tipo do Serviço | E | N | 1 - 1 | 1 | D21 |  | Preencher com: 0 - Normal; |

Página 52 / 110


<!-- página 53 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  | 1 - Subcontratação; 2 - Redespacho; 3 - Redespacho Intermediário; 4 - Serviço Vinculado a Multimodal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 26 | cMunIni |  | 2 | Código do Município de início da prestação | E | C | 1 - 1 | 7 |  | ER3 | Utilizar a tabela do IBGE. Informar 9999999 para operações com o exterior. |
| 27 | xMunIni |  | 2 | Nome do Município do início da prestação | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar 'EXTERIOR' para operações com o exterior. |
| 28 | UFIni |  | 2 | UF do início da prestação | E | C | 1 - 1 | 2 | D11 |  | Informar 'EX' para operações com o exterior. |
| 29 | cMunFim |  | 2 | Código do Município de término da prestação | E | C | 1 - 1 | 7 |  | ER3 | Utilizar a tabela do IBGE. Informar 9999999 para operações com o exterior. |
| 30 | xMunFim |  | 2 | Nome do Município do término da prestação | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar 'EXTERIOR' para operações com o exterior. |
| 31 | UFFim |  | 2 | UF do término da prestação | E | C | 1 - 1 | 2 | D11 |  | Informar 'EX' para operações com o exterior. |
| 32 | retira |  | 2 | Indicador se o Recebedor retira no Aeroporto, Filial, Porto ou Estação de Destino? | E | N | 1 - 1 | 1 | D18 |  | Preencher com: 0 - Sim; 1 - Não |
| 33 | xDetRetira |  | 2 | Detalhes do retira | E | C | 0 - 1 | 1 - 160 |  | ER36 |  |
| 34 | indIEToma |  | 2 | Indicador do papel do tomador na prestação do serviço: 1 – Contribuinte ICMS; 2 – Contribuinte isento de inscrição; 9 – Não Contribuinte | E | N | 1 - 1 | 1 | D17 |  | Aplica-se ao tomador que for indicado no toma3 ou toma4 |
| 35 | toma3 | toma3 | 2 | Indicador do "papel" do tomador do | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  | serviço no CTe |  |  |  |  |  |  |  |
| 36 | toma |  | 3 | Tomador do Serviço | E | N | 1 - 1 | 1 | D22 |  | Preencher com: 0-Remetente; 1-Expedidor; 2-Recebedor; 3-Destinatário Serão utilizadas as informações contidas no respectivo grupo, conforme indicado pelo conteúdo deste campo |
| 37 | toma4 | toma4 | 2 | Indicador do "papel" do tomador do | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  | serviço no CTe |  |  |  |  |  |  |  |
| 38 | toma |  | 3 | Tomador do Serviço | E | N | 1 - 1 | 1 | D14 |  | Preencher com: 4 - Outros |

Página 53 / 110


<!-- página 54 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  | Obs: Informar os dados cadastrais do tomador do serviço |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 39 | CNPJ |  | 3 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Em caso de empresa não estabelecida no Brasil, será informado o CNPJ com zeros. Informar os zeros não significativos. |
| 40 | CPF |  | 3 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| 41 | IE |  | 3 | Inscrição Estadual | E | C | 0 - 1 | 14 |  | ER30 | Informar a IE do tomador ou ISENTO se tomador é contribuinte do ICMS isento de inscrição no cadastro de contribuintes do ICMS. Caso o tomador não seja contribuinte do ICMS não informar o conteúdo. |
| # | --- x --- |  | 3 | Sequência XML | - | - | 1 - 1 |  |  |  |  |
| 43 | xNome |  | 3 | Razão Social ou Nome | ES | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 44 | xFant |  | 3 | Nome Fantasia | ES | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 45 | fone |  | 3 | Telefone | ES | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 46 | enderToma |  | 3 | Dados do endereço | G |  | 1 - 1 |  |  |  |  |
| 47 | xLgr |  | 4 | Logradouro | E | C | 1 - 1 | 2 - 255 |  | ER36 |  |
| 48 | nro |  | 4 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 49 | xCpl |  | 4 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 50 | xBairro |  | 4 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 51 | cMun |  | 4 | Código do município (utilizar a tabela do IBGE) | E | C | 1 - 1 | 7 |  | ER3 | Informar 9999999 para operações com o exterior. |
| 52 | xMun |  | 4 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar EXTERIOR para operações com o exterior. |
| 53 | CEP |  | 4 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar os zeros não significativos |
| 54 | UF |  | 4 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o exterior. |
| 55 | cPais |  | 4 | Código do país | E | C | 0 - 1 | 1 - 4 |  | ER31 | Utilizar a tabela do BACEN |
| 56 | xPais |  | 4 | Nome do país | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 57 | email |  | 3 | Endereço de email | ES | C | 0 - 1 | 1 - 60 |  | ER52 |  |
| # | --- x --- |  | 2 | Sequência XML | - | - | 0 - 1 |  |  |  |  |
| 59 | dhCont |  | 2 | Data e Hora da entrada em contingência | ES | C | 1 - 1 | 21 |  | ER1 | Informar a data e hora no formato AAAA- MM-DDTHH:MM:SS |
| 60 | xJust |  | 2 | Justificativa da entrada em contingência | ES | C | 1 - 1 | 15 - 256 |  | ER36 |  |
| 61 | compl | compl | 1 | Dados complementares do CTe para | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  | fins operacionais ou comerciais |  |  |  |  |  |  |  |

Página 54 / 110


<!-- página 55 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 62 | xCaracAd |  | 2 | Característica adicional do transporte | E | C | 0 - 1 | 1 - 15 |  | ER36 | Texto livre: REENTREGA; DEVOLUÇÃO; REFATURAMENTO; etc |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 63 | xCaracSer |  | 2 | Característica adicional do serviço | E | C | 0 - 1 | 1 - 30 |  | ER36 | Texto livre: ENTREGA EXPRESSA; LOGÍSTICA REVERSA; CONVENCIONAL; EMERGENCIAL; etc |
| 64 | xEmi |  | 2 | Funcionário emissor do CTe | E | C | 0 - 1 | 1 - 20 |  | ER36 |  |
| 65 | fluxo | fluxo | 2 | Previsão do fluxo da carga | G |  | 0 - 1 |  |  |  | Preenchimento obrigatório para o modal |
|  |  |  |  |  |  |  |  |  |  |  | aéreo. |
| 66 | xOrig |  | 3 | Sigla ou código interno da Filial/Porto/Estação/ Aeroporto de Origem | E | C | 0 - 1 | 1 - 60 |  | ER36 | Observações para o modal aéreo: - Preenchimento obrigatório para o modal aéreo. - O código de três letras IATA do aeroporto de partida deverá ser incluído como primeira anotação. Quando não for possível, utilizar a sigla OACI. |
| 67 | pass |  | 3 |  | G |  | 0 - n |  |  |  |  |
| 68 | xPass |  | 4 | Sigla ou código interno da Filial/Porto/Estação/Aeroporto de Passagem | E | C | 0 - 1 | 1 - 15 |  | ER36 | Observação para o modal aéreo: - O código de três letras IATA, referente ao aeroporto de transferência, deverá ser incluído, quando for o caso. Quando não for possível, utilizar a sigla OACI. Qualquer solicitação de itinerário deverá ser incluída. |
| 69 | xDest |  | 3 | Sigla ou código interno da Filial/Porto/Estação/Aeroporto de Destino | E | C | 0 - 1 | 1 - 60 |  | ER36 | Observações para o modal aéreo: - Preenchimento obrigatório para o modal aéreo. - Deverá ser incluído o código de três letras IATA do aeroporto de destino. Quando não for possível, utilizar a sigla OACI. |
| 70 | xRota |  | 3 | Código da Rota de Entrega | E | C | 0 - 1 | 1 - 10 |  | ER36 |  |
| 71 | Entrega |  | 2 | Informações ref. a previsão de entrega | G |  | 0 - 1 |  |  |  |  |
| 72 | semData |  | 3 | Entrega sem data definida | CG |  | 1 - 1 |  |  |  | Esta opção é proibida para o modal aéreo. |
| 73 | tpPer |  | 4 | Tipo de data/período programado para entrega | E | N | 1 - 1 | 1 | D23 |  | 0- Sem data definida |
| 74 | comData |  | 3 | Entrega com data definida | CG |  | 1 - 1 |  |  |  |  |
| 75 | tpPer |  | 4 | Tipo de data/período programado para entrega | E | N | 1 - 1 | 1 | D24 |  | Preencher com: 1-Na data; |

Página 55 / 110


<!-- página 56 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  | 2-Até a data; 3-A partir da data |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 76 | dProg |  | 4 | Data programada | E | D | 1 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 77 | noPeriodo |  | 3 | Entrega no período definido | CG |  | 1 - 1 |  |  |  |  |
| 78 | tpPer |  | 4 | Tipo período | E | N | 1 - 1 | 1 | D14 |  | 4-No período |
| 79 | dIni |  | 4 | Data inicial | E | D | 1 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 80 | dFim |  | 4 | Data final | E | D | 1 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 81 | semHora |  | 3 | Entrega sem hora definida | CG |  | 1 - 1 |  |  |  |  |
| 82 | tpHor |  | 4 | Tipo de hora | E | N | 1 - 1 | 1 | D23 |  | 0- Sem hora definida |
| 83 | comHora |  | 3 | Entrega com hora definida | CG |  | 1 - 1 |  |  |  |  |
| 84 | tpHor |  | 4 | Tipo de hora | E | N | 1 - 1 | 1 | D24 |  | Preencher com: 1 - No horário; 2 - Até o horário; 3 - A partir do horário. |
| 85 | hProg |  | 4 | Hora programada | E | T | 1 - 1 | 8 |  | ER55 | Formato HH:MM:SS |
| 86 | noInter |  | 3 | Entrega no intervalo de horário definido | CG |  | 1 - 1 |  |  |  |  |
| 87 | tpHor |  | 4 | Tipo de hora | E | N | 1 - 1 | 1 | D14 |  | 4 - No intervalo de tempo |
| 88 | hIni |  | 4 | Hora inicial | E | T | 1 - 1 | 8 |  | ER55 | Formato HH:MM:SS |
| 89 | hFim |  | 4 | Hora final | E | T | 1 - 1 | 8 |  | ER55 | Formato HH:MM:SS |
| 90 | origCalc |  | 2 | Município de origem para efeito de cálculo do frete | E | C | 0 - 1 | 2 - 40 |  | ER36 |  |
| 91 | destCalc |  | 2 | Município de destino para efeito de cálculo do frete | E | C | 0 - 1 | 2 - 40 |  | ER36 |  |
| 92 | xObs |  | 2 | Observações Gerais | E | C | 0 - 1 | 1 - 2000 |  | ER36 |  |
| 93 | ObsCont | ObsCont | 2 | Campo de uso livre do contribuinte | G |  | 0 - 10 |  |  |  | Informar o nome do campo no atributo |
|  |  |  |  |  |  |  |  |  |  |  | xCampo e o conteúdo do campo no |
|  |  |  |  |  |  |  |  |  |  |  | XTexto |
| 94 | xCampo |  | 3 | Identificação do campo | A | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 95 | xTexto |  | 3 | Conteúdo do campo | E | C | 1 - 1 | 1 - 160 |  | ER36 |  |
| 96 | ObsFisco | ObsFisco | 2 | Campo de uso livre do contribuinte | G |  | 0 - 10 |  |  |  | Informar o nome do campo no atributo |
|  |  |  |  |  |  |  |  |  |  |  | xCampo e o conteúdo do campo no |
|  |  |  |  |  |  |  |  |  |  |  | XTexto |
| 97 | xCampo |  | 3 | Identificação do campo | A | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 98 | xTexto |  | 3 | Conteúdo do campo | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 99 | emit |  | 1 | Identificação do Emitente do CTe | G |  | 1 - 1 |  |  |  |  |
| 100 | CNPJ |  | 2 | CNPJ do emitente | CE | C | 1 - 1 | 14 |  | ER5 | Informar zeros não significativos |
| 101 | CPF |  | 2 | CPF do emitente | CE | C | 1 - 1 | 11 |  | ER9 | Informar zeros não significativos. Usar com série específica 920-969 para |

Página 56 / 110


<!-- página 57 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  | emitente pessoa física com inscrição estadual |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 102 | IE |  | 2 | Inscrição Estadual do Emitente | E | C | 0 - 1 | 14 |  | ER29 | A IE do emitente somente ficará sem informação para o caso do Regime Especial da NFF (tpEmis=3) |
| 103 | IEST |  | 2 | Inscrição Estadual do Substituto Tributário | E | C | 0 - 1 | 14 |  | ER29 |  |
| 104 | xNome |  | 2 | Razão social ou Nome do emitente | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 105 | xFant |  | 2 | Nome fantasia | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 106 | enderEmit |  | 2 | Endereço do emitente | G |  | 1 - 1 |  |  |  |  |
| 107 | xLgr |  | 3 | Logradouro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 108 | nro |  | 3 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 109 | xCpl |  | 3 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 110 | xBairro |  | 3 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 111 | cMun |  | 3 | Código do município (utilizar a tabela do IBGE) | E | C | 1 - 1 | 7 |  | ER3 |  |
| 112 | xMun |  | 3 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 113 | CEP |  | 3 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar zeros não significativos |
| 114 | UF |  | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D12 |  |  |
| 115 | fone |  | 3 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 116 | CRT |  | 2 | Código do Regime Tributário | E | N | 1 - 1 | 1 | D24 |  | Informar: 1=Simples Nacional; 2=Simples Nacional, excesso sublimite de receita bruta; 3=Regime Normal; 4=Simples Nacional - Microempreendedor Individual – MEI. |
| 117 | rem | rem | 1 | Informações do Remetente das | G |  | 0 - 1 |  |  |  | Poderá não ser informado para os CTe |
|  |  |  |  | mercadorias transportadas pelo CTe |  |  |  |  |  |  | de redespacho intermediário e serviço |
|  |  |  |  |  |  |  |  |  |  |  | vinculado a multimodal. Nos demais |
|  |  |  |  |  |  |  |  |  |  |  | casos deverá sempre ser informado. |
| 118 | CNPJ |  | 2 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Em caso de empresa não estabelecida no Brasil, será informado o CNPJ com zeros. Informar os zeros não significativos. |
| 119 | CPF |  | 2 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| 120 | IE |  | 2 | Inscrição Estadual | E | C | 0 - 1 | 14 |  | ER30 | Informar a IE do remetente ou ISENTO se remetente é contribuinte do ICMS isento de inscrição no cadastro de contribuintes do ICMS. Caso o remetente não seja contribuinte do ICMS não informar a tag. |
| 121 | xNome |  | 2 | Razão social ou nome do remetente | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |

Página 57 / 110


<!-- página 58 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 122 | xFant | 2 | Nome fantasia | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 123 | fone | 2 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 124 | enderReme | 2 | Dados do endereço | G |  | 1 - 1 |  |  |  |  |
| 125 | xLgr | 3 | Logradouro | E | C | 1 - 1 | 2 - 255 |  | ER36 |  |
| 126 | nro | 3 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 127 | xCpl | 3 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 128 | xBairro | 3 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 129 | cMun | 3 | Código do município (utilizar a tabela do IBGE) | E | C | 1 - 1 | 7 |  | ER3 | Informar 9999999 para operações com o exterior. |
| 130 | xMun | 3 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar EXTERIOR para operações com o exterior. |
| 131 | CEP | 3 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar os zeros não significativos |
| 132 | UF | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o exterior. |
| 133 | cPais | 3 | Código do país | E | C | 0 - 1 | 1 - 4 |  | ER31 | Utilizar a tabela do BACEN |
| 134 | xPais | 3 | Nome do país | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 135 | email | 2 | Endereço de email | E | C | 0 - 1 | 1 - 60 |  | ER52 |  |
| 136 | exped | 1 | Informações do Expedidor da Carga | G |  | 0 - 1 |  |  |  |  |
| 137 | CNPJ | 2 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Em caso de empresa não estabelecida no Brasil, será informado o CNPJ com zeros. Informar os zeros não significativos. |
| 138 | CPF | 2 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| 139 | IE | 2 | Inscrição Estadual | E | C | 0 - 1 | 14 |  | ER30 | Informar a IE do expedidor ou ISENTO se expedidor é contribuinte do ICMS isento de inscrição no cadastro de contribuintes do ICMS. Caso o expedidor não seja contribuinte do ICMS não informar a tag. |
| 140 | xNome | 2 | Razão Social ou Nome | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 141 | fone | 2 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 142 | enderExped | 2 | Dados do endereço | G |  | 1 - 1 |  |  |  |  |
| 143 | xLgr | 3 | Logradouro | E | C | 1 - 1 | 2 - 255 |  | ER36 |  |
| 144 | nro | 3 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 145 | xCpl | 3 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 146 | xBairro | 3 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 147 | cMun | 3 | Código do município (utilizar a tabela do IBGE) | E | C | 1 - 1 | 7 |  | ER3 | Informar 9999999 para operações com o exterior. |
| 148 | xMun | 3 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar EXTERIOR para operações com o exterior. |
| 149 | CEP | 3 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar os zeros não significativos |

Página 58 / 110


<!-- página 59 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 150 | UF |  | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o exterior. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 151 | cPais |  | 3 | Código do país | E | C | 0 - 1 | 1 - 4 |  | ER31 | Utilizar a tabela do BACEN |
| 152 | xPais |  | 3 | Nome do país | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 153 | email |  | 2 | Endereço de email | E | C | 0 - 1 | 1 - 60 |  | ER52 |  |
| 154 | receb |  | 1 | Informações do Recebedor da Carga | G |  | 0 - 1 |  |  |  |  |
| 155 | CNPJ |  | 2 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Em caso de empresa não estabelecida no Brasil, será informado o CNPJ com zeros. Informar os zeros não significativos. |
| 156 | CPF |  | 2 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| 157 | IE |  | 2 | Inscrição Estadual | E | C | 0 - 1 | 14 |  | ER30 | Informar a IE do recebedor ou ISENTO se recebedor é contribuinte do ICMS isento de inscrição no cadastro de contribuintes do ICMS. Caso o recebedor não seja contribuinte do ICMS não informar o conteúdo. |
| 158 | xNome |  | 2 | Razão Social ou Nome | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 159 | fone |  | 2 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 160 | enderReceb |  | 2 | Dados do endereço | G |  | 1 - 1 |  |  |  |  |
| 161 | xLgr |  | 3 | Logradouro | E | C | 1 - 1 | 2 - 255 |  | ER36 |  |
| 162 | nro |  | 3 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 163 | xCpl |  | 3 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 164 | xBairro |  | 3 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 165 | cMun |  | 3 | Código do município (utilizar a tabela do IBGE) | E | C | 1 - 1 | 7 |  | ER3 | Informar 9999999 para operações com o exterior. |
| 166 | xMun |  | 3 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar EXTERIOR para operações com o exterior. |
| 167 | CEP |  | 3 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar os zeros não significativos |
| 168 | UF |  | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o exterior. |
| 169 | cPais |  | 3 | Código do país | E | C | 0 - 1 | 1 - 4 |  | ER31 | Utilizar a tabela do BACEN |
| 170 | xPais |  | 3 | Nome do país | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 171 | email |  | 2 | Endereço de email | E | C | 0 - 1 | 1 - 60 |  | ER52 |  |
| 172 | dest | dest | 1 | Informações do Destinatário do CTe | G |  | 0 - 1 |  |  |  | Poderá não ser informado para os CTe |
|  |  |  |  |  |  |  |  |  |  |  | de redespacho intermediário e serviço |
|  |  |  |  |  |  |  |  |  |  |  | vinculado a multimodal. Nos demais |
|  |  |  |  |  |  |  |  |  |  |  | casos deverá sempre ser informado. |

Página 59 / 110


<!-- página 60 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 173 | CNPJ | 2 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Em caso de empresa não estabelecida no Brasil, será informado o CNPJ com zeros. Informar os zeros não significativos. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 174 | CPF | 2 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| 175 | IE | 2 | Inscrição Estadual | E | C | 0 - 1 | 14 |  | ER30 | Informar a IE do destinatário ou ISENTO se destinatário é contribuinte do ICMS isento de inscrição no cadastro de contribuintes do ICMS. Caso o destinatário não seja contribuinte do ICMS não informar o conteúdo. |
| 176 | xNome | 2 | Razão Social ou Nome do destinatário | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 177 | fone | 2 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 178 | ISUF | 2 | Inscrição na SUFRAMA | E | C | 0 - 1 | 8 - 9 |  | ER43 | (Obrigatório nas operações com as áreas com benefícios de incentivos fiscais sob controle da SUFRAMA) |
| 179 | enderDest | 2 | Dados do endereço | G |  | 1 - 1 |  |  |  |  |
| 180 | xLgr | 3 | Logradouro | E | C | 1 - 1 | 2 - 255 |  | ER36 |  |
| 181 | nro | 3 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 182 | xCpl | 3 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 183 | xBairro | 3 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 184 | cMun | 3 | Código do município (utilizar a tabela do IBGE) | E | C | 1 - 1 | 7 |  | ER3 | Informar 9999999 para operações com o exterior. |
| 185 | xMun | 3 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar EXTERIOR para operações com o exterior. |
| 186 | CEP | 3 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar os zeros não significativos |
| 187 | UF | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o exterior. |
| 188 | cPais | 3 | Código do país | E | C | 0 - 1 | 1 - 4 |  | ER31 | Utilizar a tabela do BACEN |
| 189 | xPais | 3 | Nome do país | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 190 | email | 2 | Endereço de email | E | C | 0 - 1 | 1 - 60 |  | ER52 |  |
| 191 | vPrest | 1 | Valores da Prestação de Serviço | G |  | 1 - 1 |  |  |  |  |
| 192 | vTPrest | 2 | Valor Total da Prestação do Serviço | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. Pode conter zeros quando o CTe for de complemento de ICMS |
| 193 | vRec | 2 | Valor a Receber | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 194 | Comp | 2 | Componentes do Valor da Prestação | G |  | 0 - n |  |  |  |  |

Página 60 / 110


<!-- página 61 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 195 | xNome |  | 3 | Nome do componente | E | C | 1 - 1 | 1 - 15 |  | ER36 | Exxemplos: FRETE PESO, FRETE VALOR, SEC/CAT, ADEME, AGENDAMENTO, etc |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 196 | vComp |  | 3 | Valor do componente | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 197 | imp |  | 1 | Informações relativas aos Impostos | G |  | 1 - 1 |  |  |  |  |
| 198 | ICMS |  | 2 | Informações relativas ao ICMS | G |  | 1 - 1 |  |  |  |  |
| 199 | ICMS00 | ICMS00 | 3 | Prestação sujeito à tributação normal | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  | do ICMS |  |  |  |  |  |  |  |
| 200 | CST |  | 4 | classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D31 |  | 00 - Tributação normal ICMS |
| 201 | vBC |  | 4 | Valor da BC do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 202 | pICMS |  | 4 | Alíquota do ICMS | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas decimais. |
| 203 | vICMS |  | 4 | Valor do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 204 | ICMS20 | ICMS20 | 3 | Prestação sujeito à tributação com | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  | redução de BC do ICMS |  |  |  |  |  |  |  |
| 205 | CST |  | 4 | Classificação Tributária do serviço | E | N | 1 - 1 | 2 | D32 |  | 20 - Tributação com BC reduzida do ICMS |
| 206 | pRedBC |  | 4 | Percentual de redução da BC | E | C | 1 - 1 | 3, 2 |  | ER15 | 5 posições, sendo 3 inteiras e 2 casas decimais. |
| 207 | vBC |  | 4 | Valor da BC do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 208 | pICMS |  | 4 | Alíquota do ICMS | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas decimais. |
| 209 | vICMS |  | 4 | Valor do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 210 | ICMS45 |  | 3 | ICMS Isento, não Tributado ou diferido | CG |  | 1 - 1 |  |  |  |  |
| 211 | CST |  | 4 | Classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D33 |  | Preencher com: 40 - ICMS isenção; 41 - ICMS não tributada; 51 - ICMS diferido |
| 212 | ICMS60 | ICMS60 | 3 | Tributação pelo ICMS60 - ICMS cobrado | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  | por substituição tributária. |  |  |  |  |  |  |  |
|  |  |  |  | Responsabilidade do recolhimento do |  |  |  |  |  |  |  |
|  |  |  |  | ICMS atribuído ao tomador ou 3º por ST |  |  |  |  |  |  |  |
| 213 | CST |  | 4 | Classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D34 |  | 60 - ICMS cobrado por substituição tributária |
| 214 | vBCSTRet |  | 4 | Valor da BC do ICMS ST retido | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |

Página 61 / 110


<!-- página 62 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  | Valor do frete sobre o qual será calculado o ICMS a ser substituído na Prestação. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 215 | vICMSSTRet |  | 4 | Valor do ICMS ST retido | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. Resultado da multiplicação do “vBCSTRet” x “pICMSSTRet” – que será valor do ICMS a ser retido pelo Substituto. Podendo o valor do ICMS a ser retido efetivamente, sofrer ajustes conforme a opção tributária do transportador substituído. |
| 216 | pICMSSTRet |  | 4 | Alíquota do ICMS | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas decimais. Percentual de Alíquota incidente na prestação de serviço de transporte. |
| 217 | vCred |  | 4 | Valor do Crédito outorgado/Presumido | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. Preencher somente quando o transportador substituído, for optante pelo crédito outorgado previsto no Convênio 106/96 e corresponde ao percentual de 20% do valor do ICMS ST retido. |
| 218 | ICMS90 |  | 3 | ICMS Outros | CG |  | 1 - 1 |  |  |  |  |
| 219 | CST |  | 4 | Classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D35 |  | 90 - ICMS outros |
| 220 | pRedBC |  | 4 | Percentual de redução da BC | E | C | 0 - 1 | 3, 2 |  | ER15 | 5 posições, sendo 3 inteiras e 2 casas decimais. |
| 221 | vBC |  | 4 | Valor da BC do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 222 | pICMS |  | 4 | Alíquota do ICMS | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas decimais. |
| 223 | vICMS |  | 4 | Valor do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 224 | vCred |  | 4 | Valor do Crédito Outorgado/Presumido | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 225 | ICMSOutraUF | ICMSOutraUF | 3 | ICMS devido à UF de origem da | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  | prestação, quando diferente da UF do |  |  |  |  |  |  |  |
|  |  |  |  | emitente |  |  |  |  |  |  |  |
| 226 | CST |  | 4 | Classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D35 |  | 90 - ICMS Outra UF |
| 227 | pRedBCOutraUF |  | 4 | Percentual de redução da BC | E | C | 0 - 1 | 3, 2 |  | ER15 | 5 posições, sendo 3 inteiras e 2 casas decimais. |

Página 62 / 110


<!-- página 63 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 228 | vBCOutraUF |  | 4 | Valor da BC do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 229 | pICMSOutraUF |  | 4 | Alíquota do ICMS | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas decimais. |
| 230 | vICMSOutraUF |  | 4 | Valor do ICMS devido outra UF | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 231 | ICMSSN |  | 3 | Simples Nacional | CG |  | 1 - 1 |  |  |  |  |
| 232 | CST |  | 4 | Classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D36 |  | 01 - Simples Nacional |
| 233 | indSN |  | 4 | Indica se o contribuinte é Simples Nacional 1=Sim | E | N | 1 - 1 | 1 | D20 |  |  |
| 234 | vTotTrib |  | 2 | Valor Total dos Tributos | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 235 | infAdFisco |  | 2 | Informações adicionais de interesse do Fisco | E | C | 0 - 1 | 1 - 2000 |  | ER36 | Norma referenciada, informações complementares etc. |
| 236 | ICMSUFFim | ICMSUFFim | 2 | Informações do ICMS de partilha com a | G |  | 0 - 1 |  |  |  | Grupo a ser informado nas prestações |
|  |  |  |  | UF de término do serviço de transporte |  |  |  |  |  |  | interestaduais para consumidor final, |
|  |  |  |  | na operação interestadual |  |  |  |  |  |  | não contribuinte do ICMS |
| 237 | vBCUFFim |  | 3 | Valor da BC do ICMS na UF de término da prestação do serviço de transporte | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 238 | pFCPUFFim |  | 3 | Percentual do ICMS relativo ao Fundo de Combate à pobreza (FCP) na UF de término da prestação do serviço de transporte | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas decimais. Alíquota adotada nas operações internas na UF do destinatário |
| 239 | pICMSUFFim |  | 3 | Alíquota interna da UF de término da prestação do serviço de transporte | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas decimais. Alíquota adotada nas operações internas na UF do destinatário |
| 240 | pICMSInter |  | 3 | Alíquota interestadual das UF envolvidas | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas decimais. Alíquota interestadual das UF envolvidas |
| 241 | vFCPUFFim |  | 3 | Valor do ICMS relativo ao Fundo de Combate á Pobreza (FCP) da UF de término da prestação | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 242 | vICMSUFFim |  | 3 | Valor do ICMS de partilha para a UF de término da prestação do serviço de transporte | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 243 | vICMSUFIni |  | 3 | Valor do ICMS de partilha para a UF de início da prestação do serviço de transporte | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |

Página 63 / 110


<!-- página 64 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 244 | infCTeNorm | infCTeNorm |  | 1 | Grupo de informações do CTe Normal e | CG |  | 1 - 1 |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  | Substituto |  |  |  |  |  |  |  |
| 245 | infCarga |  |  | 2 | Informações da Carga do CTe | G |  | 1 - 1 |  |  |  |  |
| 246 | vCarga |  |  | 3 | Valor total da carga | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. Dever ser informado para todos os modais, com exceção para o Dutoviário. |
| 247 | proPred |  |  | 3 | Produto predominante | E | C | 1 - 1 | 1 - 60 |  | ER36 | Informar a descrição do produto predominante |
| 248 | xOutCat |  |  | 3 | Outras características da carga | E | C | 0 - 1 | 1 - 30 |  | ER36 | "FRIA", "GRANEL", "REFRIGERADA", "Medidas: 12X12X12" |
| 249 | infQ |  | infQ | 3 | Informações de quantidades da Carga | G |  | 1 - n |  |  |  | Para o Aéreo é obrigatório o |
|  |  |  |  |  | do CTe |  |  |  |  |  |  | preenchimento desse campo da |
|  |  |  |  |  |  |  |  |  |  |  |  | seguinte forma. |
|  |  |  |  |  |  |  |  |  |  |  |  | 1 - Peso Bruto, sempre em quilogramas |
|  |  |  |  |  |  |  |  |  |  |  |  | (obrigatório); |
|  |  |  |  |  |  |  |  |  |  |  |  | 2 - Peso Cubado; sempre em |
|  |  |  |  |  |  |  |  |  |  |  |  | quilogramas; |
|  |  |  |  |  |  |  |  |  |  |  |  | 3 - Quantidade de volumes, sempre em |
|  |  |  |  |  |  |  |  |  |  |  |  | unidades (obrigatório); |
|  |  |  |  |  |  |  |  |  |  |  |  | 4 - Cubagem, sempre em metros |
|  |  |  |  |  |  |  |  |  |  |  |  | cúbicos (obrigatório apenas quando for |
|  |  |  |  |  |  |  |  |  |  |  |  | impossível preencher as dimensões |
|  |  |  |  |  |  |  |  |  |  |  |  | da(s) embalagem(ens) na tag xDime do |
|  |  |  |  |  |  |  |  |  |  |  |  | leiaute do Aéreo). |
| 250 | cUnid |  |  | 4 | Código da Unidade de Medida | E | N | 1 - 1 | 2 | D25 |  | Preencher com: 00-M3; 01-KG; 02-TON; 03-UNIDADE; 04-LITROS; 05-MMBTU |
| 251 | tpMed |  |  | 4 | Tipo da Medida | E | C | 1 - 1 | 1 - 20 |  | ER36 | Exemplos: PESO BRUTO, PESO DECLARADO, PESO CUBADO, PESO AFORADO, PESO AFERIDO, PESO BASE DE CÁLCULO, LITRAGEM, CAIXAS e etc |
| 252 | qCarga |  |  | 4 | Quantidade | E | C | 1 - 1 | 11, 4 |  | ER21 | 15 posições, sendo 11 inteiras e 4 casas decimais. |

Página 64 / 110


<!-- página 65 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 253 | vCargaAverb |  |  | 3 | Valor da Carga para efeito de averbação | E | C | 0 - 1 | 13, 2 |  | ER28 | 15 posições, sendo 13 inteiras e 2 casas decimais. Normalmente igual ao valor declarado da mercadoria, diferente por exemplo, quando a mercadoria transportada é isenta de tributos nacionais para exportação, onde é preciso averbar um valor maior, pois no caso de indenização, o valor a ser pago será maior |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 254 | infDoc | infDoc |  | 2 | Informações dos documentos | G |  | 0 - 1 |  |  |  | Poderá não ser informado para os CTe |
|  |  |  |  |  | transportados pelo CTe |  |  |  |  |  |  | de redespacho intermediário e serviço |
|  |  |  |  |  | Opcional para Redespacho |  |  |  |  |  |  | vinculado a multimodal. Nos demais |
|  |  |  |  |  | Intermediario e Serviço vinculado a |  |  |  |  |  |  | casos deverá sempre ser informado. |
|  |  |  |  |  | multimodal. |  |  |  |  |  |  |  |
| 255 | infNF |  | infNF | 3 | Informações das NF | CG |  | 1 - n |  |  |  | Este grupo deve ser informado quando |
|  |  |  |  |  |  |  |  |  |  |  |  | o documento originário for NF |
| 256 | nRoma |  |  | 4 | Número do Romaneio da NF | E | C | 0 - 1 | 1 - 20 |  | ER36 |  |
| 257 | nPed |  |  | 4 | Número do Pedido da NF | E | C | 0 - 1 | 1 - 20 |  | ER36 |  |
| 258 | mod |  |  | 4 | Modelo da Nota Fiscal | E | N | 1 - 1 | 2 | D8 |  | Preencher com: 01 - NF Modelo 01/1A e Avulsa; 04 - NF de Produtor |
| 259 | serie |  |  | 4 | Série | E | C | 1 - 1 | 1 - 3 |  | ER36 |  |
| 260 | nDoc |  |  | 4 | Número | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 261 | dEmi |  |  | 4 | Data de Emissão | E | D | 1 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 262 | vBC |  |  | 4 | Valor da Base de Cálculo do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 263 | vICMS |  |  | 4 | Valor Total do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 264 | vBCST |  |  | 4 | Valor da Base de Cálculo do ICMS ST | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 265 | vST |  |  | 4 | Valor Total do ICMS ST | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 266 | vProd |  |  | 4 | Valor Total dos Produtos | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 267 | vNF |  |  | 4 | Valor Total da NF | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 268 | nCFOP |  |  | 4 | CFOP Predominante | E | C | 1 - 1 | 4 |  | ER51 | CFOP da NF ou, na existência de mais de um, predominância pelo critério de valor econômico. |

Página 65 / 110


<!-- página 66 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 269 | nPeso |  |  | 4 | Peso total em Kg | E | C | 0 - 1 | 12, 3 |  | ER24 | 15 posições, sendo 12 inteiras e 3 casas decimais. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 270 | PIN |  |  | 4 | PIN SUFRAMA | E | C | 0 - 1 | 2 - 9 |  | ER47 | PIN atribuído pela SUFRAMA para a operação. |
| 271 | dPrev |  |  | 4 | Data prevista de entrega | E | D | 0 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 272 | infUnidCarga | infUnidCarga |  | 4 | Informações das Unidades de Carga | G |  | 0 - n |  |  |  | Dispositivo de carga utilizada (Unit |
|  |  |  |  |  | (Containeres/ULD/Outros) |  |  |  |  |  |  | Load Device - ULD) significa todo tipo |
|  |  |  |  |  |  |  |  |  |  |  |  | de contêiner de carga, vagão, contêiner |
|  |  |  |  |  |  |  |  |  |  |  |  | de avião, palete de aeronave com rede |
|  |  |  |  |  |  |  |  |  |  |  |  | ou palete de aeronave com rede sobre |
|  |  |  |  |  |  |  |  |  |  |  |  | um iglu. |
| 273 | tpUnidCarga |  |  | 5 | Tipo da Unidade de Carga | E | N | 1 - 1 | 1 | D10 |  | 1 - Container 2 - ULD 3 - Pallet 4 - Outros |
| 274 | idUnidCarga |  |  | 5 | Identificação da Unidade de Carga | E | C | 1 - 1 | 1 - 20 |  | ER49 | Informar a identificação da unidade de carga, por exemplo: número do container. |
| 275 | lacUnidCarga |  |  | 5 | Lacres das Unidades de Carga | G |  | 0 - n |  |  |  |  |
| 276 | nLacre |  |  | 6 | Número do lacre | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 277 | qtdRat |  |  | 5 | Quantidade rateada (Peso,Volume) | E | C | 0 - 1 | 3, 2 3, 3 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas decimais. |
| 278 | infUnidTransp | infUnidTransp |  | 4 | Informações das Unidades de | G |  | 0 - n |  |  |  | Deve ser preenchido com as |
|  |  |  |  |  | Transporte (Carreta/Reboque/Vagão) |  |  |  |  |  |  | informações das unidades de |
|  |  |  |  |  |  |  |  |  |  |  |  | transporte utilizadas. |
| 279 | tpUnidTransp |  |  | 5 | Tipo da Unidade de Transporte | E | N | 1 - 1 | 1 | D9 |  | 1 - Rodoviário Tração 2 - Rodoviário Reboque 3 - Navio 4 - Balsa 5 - Aeronave 6 - Vagão 7 - Outros |
| 280 | idUnidTransp |  |  | 5 | Identificação da Unidade de Transporte | E | C | 1 - 1 | 1 - 20 |  | ER49 | Informar a identificação conforme o tipo de unidade de transporte. Por exemplo: para rodoviário tração ou reboque deverá preencher com a placa do veículo. |
| 281 | lacUnidTransp |  |  | 5 | Lacres das Unidades de Transporte | G |  | 0 - n |  |  |  |  |
| 282 | nLacre |  |  | 6 | Número do lacre | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 283 | infUnidCarga |  | infUnidCarga | 5 | Informações das Unidades de Carga | G |  | 0 - n |  |  |  | Dispositivo de carga utilizada (Unit |
|  |  |  |  |  | (Containeres/ULD/Outros) |  |  |  |  |  |  | Load Device - ULD) significa todo tipo |

Página 66 / 110


<!-- página 67 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  | de contêiner de carga, vagão, contêiner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  | de avião, palete de aeronave com rede |
|  |  |  |  |  |  |  |  |  |  |  | ou palete de aeronave com rede sobre |
|  |  |  |  |  |  |  |  |  |  |  | um iglu. |
| 284 | tpUnidCarga |  | 6 | Tipo da Unidade de Carga | E | N | 1 - 1 | 1 | D10 |  | 1 - Container 2 - ULD 3 - Pallet 4 - Outros |
| 285 | idUnidCarga |  | 6 | Identificação da Unidade de Carga | E | C | 1 - 1 | 1 - 20 |  | ER49 | Informar a identificação da unidade de carga, por exemplo: número do container. |
| 286 | lacUnidCarga |  | 6 | Lacres das Unidades de Carga | G |  | 0 - n |  |  |  |  |
| 287 | nLacre |  | 7 | Número do lacre | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 288 | qtdRat |  | 6 | Quantidade rateada (Peso,Volume) | E | C | 0 - 1 | 3, 2 3, 3 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas decimais. |
| 289 | qtdRat |  | 5 | Quantidade rateada (Peso,Volume) | E | C | 0 - 1 | 3, 2 3, 3 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas decimais. |
| 290 | infNFe |  | 3 | Informações das NF-e | CG |  | 1 - n |  |  |  |  |
| 291 | chave |  | 4 | Chave de acesso da NF-e | E | C | 1 - 1 | 44 |  | ER4 |  |
| 292 | PIN |  | 4 | PIN SUFRAMA | E | C | 0 - 1 | 2 - 9 |  | ER47 | PIN atribuído pela SUFRAMA para a operação. |
| 293 | dPrev |  | 4 | Data prevista de entrega | E | D | 0 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 294 | infUnidCarga | infUnidCarga | 4 | Informações das Unidades de Carga | G |  | 0 - n |  |  |  | Dispositivo de carga utilizada (Unit |
|  |  |  |  | (Containeres/ULD/Outros) |  |  |  |  |  |  | Load Device - ULD) significa todo tipo |
|  |  |  |  |  |  |  |  |  |  |  | de contêiner de carga, vagão, contêiner |
|  |  |  |  |  |  |  |  |  |  |  | de avião, palete de aeronave com rede |
|  |  |  |  |  |  |  |  |  |  |  | ou palete de aeronave com rede sobre |
|  |  |  |  |  |  |  |  |  |  |  | um iglu. |
| 295 | tpUnidCarga |  | 5 | Tipo da Unidade de Carga | E | N | 1 - 1 | 1 | D10 |  | 1 - Container 2 - ULD 3 - Pallet 4 - Outros |
| 296 | idUnidCarga |  | 5 | Identificação da Unidade de Carga | E | C | 1 - 1 | 1 - 20 |  | ER49 | Informar a identificação da unidade de carga, por exemplo: número do container. |
| 297 | lacUnidCarga |  | 5 | Lacres das Unidades de Carga | G |  | 0 - n |  |  |  |  |
| 298 | nLacre |  | 6 | Número do lacre | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 299 | qtdRat |  | 5 | Quantidade rateada (Peso,Volume) | E | C | 0 - 1 | 3, 2 3, 3 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas decimais. |
| 300 | infUnidTransp | infUnidTransp | 4 | Informações das Unidades de | G |  | 0 - n |  |  |  | Deve ser preenchido com as |
|  |  |  |  | Transporte (Carreta/Reboque/Vagão) |  |  |  |  |  |  | informações das unidades de |
|  |  |  |  |  |  |  |  |  |  |  | transporte utilizadas. |

Página 67 / 110


<!-- página 68 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 301 | tpUnidTransp |  | 5 | Tipo da Unidade de Transporte | E | N | 1 - 1 | 1 | D9 |  | 1 - Rodoviário Tração 2 - Rodoviário Reboque 3 - Navio 4 - Balsa 5 - Aeronave 6 - Vagão 7 - Outros |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 302 | idUnidTransp |  | 5 | Identificação da Unidade de Transporte | E | C | 1 - 1 | 1 - 20 |  | ER49 | Informar a identificação conforme o tipo de unidade de transporte. Por exemplo: para rodoviário tração ou reboque deverá preencher com a placa do veículo. |
| 303 | lacUnidTransp |  | 5 | Lacres das Unidades de Transporte | G |  | 0 - n |  |  |  |  |
| 304 | nLacre |  | 6 | Número do lacre | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 305 | infUnidCarga | infUnidCarga | 5 | Informações das Unidades de Carga | G |  | 0 - n |  |  |  | Dispositivo de carga utilizada (Unit |
|  |  |  |  | (Containeres/ULD/Outros) |  |  |  |  |  |  | Load Device - ULD) significa todo tipo |
|  |  |  |  |  |  |  |  |  |  |  | de contêiner de carga, vagão, contêiner |
|  |  |  |  |  |  |  |  |  |  |  | de avião, palete de aeronave com rede |
|  |  |  |  |  |  |  |  |  |  |  | ou palete de aeronave com rede sobre |
|  |  |  |  |  |  |  |  |  |  |  | um iglu. |
| 306 | tpUnidCarga |  | 6 | Tipo da Unidade de Carga | E | N | 1 - 1 | 1 | D10 |  | 1 - Container 2 - ULD 3 - Pallet 4 - Outros |
| 307 | idUnidCarga |  | 6 | Identificação da Unidade de Carga | E | C | 1 - 1 | 1 - 20 |  | ER49 | Informar a identificação da unidade de carga, por exemplo: número do container. |
| 308 | lacUnidCarga |  | 6 | Lacres das Unidades de Carga | G |  | 0 - n |  |  |  |  |
| 309 | nLacre |  | 7 | Número do lacre | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 310 | qtdRat |  | 6 | Quantidade rateada (Peso,Volume) | E | C | 0 - 1 | 3, 2 3, 3 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas decimais. |
| 311 | qtdRat |  | 5 | Quantidade rateada (Peso,Volume) | E | C | 0 - 1 | 3, 2 3, 3 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas decimais. |
| 312 | infOutros |  | 3 | Informações dos demais documentos | CG |  | 1 - n |  |  |  |  |
| 313 | tpDoc |  | 4 | Tipo de documento originário | E | N | 1 - 1 | 2 | D26 |  | Preencher com: 00 - Declaração; 10 - Dutoviário; 59 - CF-e SAT; 65 - NFC-e; 99 - Outros |
| 314 | descOutros |  | 4 | Descrição do documento | E | C | 0 - 1 | 1 - 100 |  | ER36 |  |

Página 68 / 110


<!-- página 69 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 315 | nDoc |  |  | 4 | Número | E | C | 0 - 1 | 1 - 20 |  | ER36 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 316 | dEmi |  |  | 4 | Data de Emissão | E | D | 0 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 317 | vDocFisc |  |  | 4 | Valor do documento | E | C | 0 - 1 | 13, 2 |  | ER28 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 318 | dPrev |  |  | 4 | Data prevista de entrega | E | D | 0 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 319 | infUnidCarga | infUnidCarga |  | 4 | Informações das Unidades de Carga | G |  | 0 - n |  |  |  | Dispositivo de carga utilizada (Unit |
|  |  |  |  |  | (Containeres/ULD/Outros) |  |  |  |  |  |  | Load Device - ULD) significa todo tipo |
|  |  |  |  |  |  |  |  |  |  |  |  | de contêiner de carga, vagão, contêiner |
|  |  |  |  |  |  |  |  |  |  |  |  | de avião, palete de aeronave com rede |
|  |  |  |  |  |  |  |  |  |  |  |  | ou palete de aeronave com rede sobre |
|  |  |  |  |  |  |  |  |  |  |  |  | um iglu. |
| 320 | tpUnidCarga |  |  | 5 | Tipo da Unidade de Carga | E | N | 1 - 1 | 1 | D10 |  | 1 - Container 2 - ULD 3 - Pallet 4 - Outros |
| 321 | idUnidCarga |  |  | 5 | Identificação da Unidade de Carga | E | C | 1 - 1 | 1 - 20 |  | ER49 | Informar a identificação da unidade de carga, por exemplo: número do container. |
| 322 | lacUnidCarga |  |  | 5 | Lacres das Unidades de Carga | G |  | 0 - n |  |  |  |  |
| 323 | nLacre |  |  | 6 | Número do lacre | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 324 | qtdRat |  |  | 5 | Quantidade rateada (Peso,Volume) | E | C | 0 - 1 | 3, 2 3, 3 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas decimais. |
| 325 | infUnidTransp | infUnidTransp |  | 4 | Informações das Unidades de | G |  | 0 - n |  |  |  | Deve ser preenchido com as |
|  |  |  |  |  | Transporte (Carreta/Reboque/Vagão) |  |  |  |  |  |  | informações das unidades de |
|  |  |  |  |  |  |  |  |  |  |  |  | transporte utilizadas. |
| 326 | tpUnidTransp |  |  | 5 | Tipo da Unidade de Transporte | E | N | 1 - 1 | 1 | D9 |  | 1 - Rodoviário Tração 2 - Rodoviário Reboque 3 - Navio 4 - Balsa 5 - Aeronave 6 - Vagão 7 - Outros |
| 327 | idUnidTransp |  |  | 5 | Identificação da Unidade de Transporte | E | C | 1 - 1 | 1 - 20 |  | ER49 | Informar a identificação conforme o tipo de unidade de transporte. Por exemplo: para rodoviário tração ou reboque deverá preencher com a placa do veículo. |
| 328 | lacUnidTransp |  |  | 5 | Lacres das Unidades de Transporte | G |  | 0 - n |  |  |  |  |
| 329 | nLacre |  |  | 6 | Número do lacre | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 330 | infUnidCarga |  | infUnidCarga | 5 | Informações das Unidades de Carga | G |  | 0 - n |  |  |  | Dispositivo de carga utilizada (Unit |
|  |  |  |  |  | (Containeres/ULD/Outros) |  |  |  |  |  |  | Load Device - ULD) significa todo tipo |

Página 69 / 110


<!-- página 70 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  |  | de contêiner de carga, vagão, contêiner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  | de avião, palete de aeronave com rede |
|  |  |  |  |  |  |  |  |  |  |  |  | ou palete de aeronave com rede sobre |
|  |  |  |  |  |  |  |  |  |  |  |  | um iglu. |
| 331 | tpUnidCarga |  |  | 6 | Tipo da Unidade de Carga | E | N | 1 - 1 | 1 | D10 |  | 1 - Container 2 - ULD 3 - Pallet 4 - Outros |
| 332 | idUnidCarga |  |  | 6 | Identificação da Unidade de Carga | E | C | 1 - 1 | 1 - 20 |  | ER49 | Informar a identificação da unidade de carga, por exemplo: número do container. |
| 333 | lacUnidCarga |  |  | 6 | Lacres das Unidades de Carga | G |  | 0 - n |  |  |  |  |
| 334 | nLacre |  |  | 7 | Número do lacre | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 335 | qtdRat |  |  | 6 | Quantidade rateada (Peso,Volume) | E | C | 0 - 1 | 3, 2 3, 3 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas decimais. |
| 336 | qtdRat |  |  | 5 | Quantidade rateada (Peso,Volume) | E | C | 0 - 1 | 3, 2 3, 3 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas decimais. |
| 337 | docAnt |  |  | 2 | Documentos de Transporte Anterior | G |  | 0 - 1 |  |  |  |  |
| 338 | emiDocAnt |  |  | 3 | Emissor do documento anterior | G |  | 1 - n |  |  |  |  |
| 339 | CNPJ |  |  | 4 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Em caso de empresa não estabelecida no Brasil, será informado o CNPJ com zeros. Informar os zeros não significativos. |
| 340 | CPF |  |  | 4 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| # | --- x --- |  |  | 4 | Sequência XML | - | - | 0 - 1 |  |  |  |  |
| 342 | IE |  |  | 4 | Inscrição Estadual | ES | C | 1 - 1 | 14 |  | ER29 |  |
| 343 | UF |  |  | 4 | Sigla da UF | ES | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o exterior. |
| 344 | xNome |  |  | 4 | Razão Social ou Nome do expedidor | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 345 | idDocAnt | idDocAnt |  | 4 | Informações de identificação dos | G |  | 1 - 2 |  |  |  |  |
|  |  |  |  |  | documentos de Transporte Anterior |  |  |  |  |  |  |  |
| 346 | idDocAntPap |  | idDocAntPap | 5 | Documentos de transporte anterior em | CG |  | 1 - n |  |  |  |  |
|  |  |  |  |  | papel |  |  |  |  |  |  |  |
| 347 | tpDoc |  |  | 6 | Tipo do Documento de Transporte Anterior | E | N | 1 - 1 | 2 | D38 |  | Preencher com: 07-ATRE; 08-DTA (Despacho de Trânsito Aduaneiro); 09-Conhecimento Aéreo Internacional; 10 – Conhecimento - Carta de Porte Internacional; 11 – Conhecimento Avulso; |

Página 70 / 110


<!-- página 71 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  |  | 12-TIF (Transporte Internacional Ferroviário); 13-BL (Bill of Lading) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 348 | serie |  |  | 6 | Série do Documento Fiscal | E | C | 1 - 1 | 1 - 3 |  | ER36 |  |
| 349 | subser |  |  | 6 | Série do Documento Fiscal | E | C | 0 - 1 | 1 - 2 |  | ER36 |  |
| 350 | nDoc |  |  | 6 | Número do Documento Fiscal | E | C | 1 - 1 | 1 - 30 |  | ER36 |  |
| 351 | dEmi |  |  | 6 | Data de emissão (AAAA-MM-DD) | E | D | 1 - 1 | 10 |  | ER11 |  |
| 352 | idDocAntEle |  | idDocAntEle | 5 | Documentos de transporte anterior | CG |  | 1 - n |  |  |  |  |
|  |  |  |  |  | eletrônicos |  |  |  |  |  |  |  |
| 353 | chCTe |  |  | 6 | Chave de acesso do CTe | E | C | 1 - 1 | 44 |  | ER4 |  |
| 354 | infModal |  |  | 2 | Informações do modal | G |  | 1 - 1 |  |  |  |  |
| 355 | versaoModal |  |  | 3 | Versão do leiaute específico para o Modal | A | C | 1 - 1 | 4 |  | ER48 |  |
| 356 | xs:any |  |  | 3 | XML do modal Insira neste local o XML específico do modal (rodoviário, aéreo, ferroviário, aquaviário ou dutoviário). | E | C | 1 - 1 |  |  |  | O elemento do tipo -any- permite estender o documento XML com elementos não especificados pelo schema. Insira neste local - any- o XML específico do modal (rodoviário, aéreo, ferroviário, aquaviário ou dutoviário). A especificação do schema XML para cada modal pode ser encontrada nos arquivos que acompanham este pacote de liberação: Rodoviário - ver arquivo CTeModalRodoviario v9.99 _ Aéreo - ver arquivo CTeModalAereo v9.99 _ Aquaviário - arquivo CTeModalAquaviario v9.99 _ Ferroviário - arquivo CTeModalFerroviario v9.99 _ Dutoviário - arquivo CTeModalDutoviario v9.99 _ Onde v9.99 é a a designação genérica para a versão do arquivo. Por exemplo, o arquivo para o schema do modal Rodoviário na versão 1.04 será denominado "CTeModalRodoviario v4.00". |
| 357 | veicNovos | veicNovos |  | 2 | informações dos veículos | G |  | 0 - n |  |  |  | _ |
|  |  |  |  |  | transportados |  |  |  |  |  |  |  |
| 358 | chassi |  |  | 3 | Chassi do veículo | E | C | 1 - 1 | 17 |  | ER49 |  |

Página 71 / 110


<!-- página 72 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 359 | cCor |  |  |  | 3 | Cor do veículo | E | C | 1 - 1 | 1 - 4 |  | ER36 | Código de cada montadora |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 360 | xCor |  |  |  | 3 | Descrição da cor | E | C | 1 - 1 | 1 - 40 |  | ER36 |  |
| 361 | cMod |  |  |  | 3 | Código Marca Modelo | E | C | 1 - 1 | 1 - 6 |  | ER36 | Utilizar tabela RENAVAM |
| 362 | vUnit |  |  |  | 3 | Valor Unitário do Veículo | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 363 | vFrete |  |  |  | 3 | Frete Unitário | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 364 | cobr |  |  |  | 2 | Dados da cobrança do CTe | G |  | 0 - 1 |  |  |  |  |
| 365 | fat |  |  |  | 3 | Dados da fatura | G |  | 0 - 1 |  |  |  |  |
| 366 | nFat |  |  |  | 4 | Número da fatura | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 367 | vOrig |  |  |  | 4 | Valor original da fatura | E | C | 0 - 1 | 13, 2 |  | ER28 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 368 | vDesc |  |  |  | 4 | Valor do desconto da fatura | E | C | 0 - 1 | 13, 2 |  | ER28 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 369 | vLiq |  |  |  | 4 | Valor líquido da fatura | E | C | 0 - 1 | 13, 2 |  | ER28 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 370 | dup |  |  |  | 3 | Dados das duplicatas | G |  | 0 - n |  |  |  |  |
| 371 | nDup |  |  |  | 4 | Número da duplicata | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 372 | dVenc |  |  |  | 4 | Data de vencimento da duplicata (AAAA- MM-DD) | E | D | 0 - 1 | 10 |  | ER11 |  |
| 373 | vDup |  |  |  | 4 | Valor da duplicata | E | C | 0 - 1 | 13, 2 |  | ER28 | 15 posições, sendo 13 inteiras e 2 casas decimais. |
| 374 | infCteSub |  |  |  | 2 | Informações do CTe de substituição | G |  | 0 - 1 |  |  |  |  |
| 375 | chCte |  |  |  | 3 | Chave de acesso do CTe a ser substituído (original) | E | C | 1 - 1 | 44 |  | ER4 |  |
| 376 | indAlteraToma |  |  |  | 3 | Indicador de CTe Alteração de Tomador | E | N | 0 - 1 | 1 | D20 |  |  |
| 377 | infGlobalizado |  |  |  | 2 | Informações do CTe Globalizado | G |  | 0 - 1 |  |  |  |  |
| 378 | xObs |  |  |  | 3 | Preencher com informações adicionais, legislação do regime especial, etc | E | C | 1 - 1 | 15 - 256 |  | ER36 |  |
| 379 | infServVinc |  | infServVinc |  | 2 | Informações do Serviço Vinculado a | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  |  | Multimodal |  |  |  |  |  |  |  |
| 380 | infCTeMultimodal |  |  | infCTeMultimodal | 3 | informações do CTe multimodal | G |  | 1 - n |  |  |  |  |
|  |  |  |  |  |  | vinculado |  |  |  |  |  |  |  |
| 381 | chCTeMultimodal |  |  |  | 4 | Chave de acesso do CTe Multimodal | E | C | 1 - 1 | 44 |  | ER4 |  |
| 382 | infCteComp |  |  |  | 1 | Detalhamento do CTe complementado | CG |  | 1 - 10 |  |  |  |  |
| 383 | chCTe |  |  |  | 2 | Chave do CTe complementado | E | C | 1 - 1 | 44 |  | ER4 |  |
| 384 | autXML | autXML |  |  | 1 | Autorizados para download do XML do | G |  | 0 - 10 |  |  |  | Informar CNPJ ou CPF. Preencher os |
|  |  |  |  |  |  | DF-e |  |  |  |  |  |  | zeros não significativos. |
| 385 | CNPJ |  |  |  | 2 | CNPJ do autorizado | CE | C | 1 - 1 | 14 |  | ER5 | Informar zeros não significativos |

Página 72 / 110


<!-- página 73 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 386 | CPF |  |  | 2 | CPF do autorizado | CE | C | 1 - 1 | 11 |  | ER9 | Informar zeros não significativos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 387 | infRespTec | infRespTec |  | 1 | Informações do Responsável Técnico | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  | pela emissão do DF-e |  |  |  |  |  |  |  |
| 388 | CNPJ |  |  | 2 | CNPJ da pessoa jurídica responsável técnica pelo sistema utilizado na emissão do documento fiscal eletrônico | E | C | 1 - 1 | 14 |  | ER5 | Informar o CNPJ da pessoa jurídica desenvolvedora do sistema utilizado na emissão do documento fiscal eletrônico. |
| 389 | xContato |  |  | 2 | Nome da pessoa a ser contatada | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar o nome da pessoa a ser contatada na empresa desenvolvedora do sistema utilizado na emissão do documento fiscal eletrônico. No caso de pessoa física, informar o respectivo nome. |
| 390 | email |  |  | 2 | Email da pessoa jurídica a ser contatada | E | C | 1 - 1 | 1 - 60 |  | ER52 |  |
| 391 | fone |  |  | 2 | Telefone da pessoa jurídica a ser contatada | E | C | 1 - 1 | 7 - 12 |  | ER50 | Preencher com o Código DDD + número do telefone. |
| # | --- x --- |  |  | 0 | Sequência XML | - | - | 0 - 1 |  |  |  |  |
| 393 | idCSRT |  |  | 2 | Identificador do código de segurança do responsável técnico | ES | C | 1 - 1 | 3 |  | ER35 | Identificador do CSRT utilizado para geração do hash |
| 394 | hashCSRT |  |  | 2 | Hash do token do código de segurança do responsável técnico | ES | C | 1 - 1 | 20 |  |  | O hashCSRT é o resultado das funções SHA-1 e base64 do token CSRT fornecido pelo fisco + chave de acesso do DF-e. (Implementação em futura NT) Observação: 28 caracteres são representados no schema como 20 bytes do tipo base64Binary |
| 395 | infSolicNFF | infSolicNFF |  | 1 | Grupo de informações do pedido de | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  | emissão da Nota Fiscal Fácil |  |  |  |  |  |  |  |
| 396 | xSolic |  |  | 2 | Solicitação do pedido de emissão da NFF. | E | C | 1 - 1 | 2 - 2000 |  | ER36 | Será preenchido com a totalidade de campos informados no aplicativo emissor serializado. |
| 397 | infPAA |  | infPAA | 1 | Grupo de Informação do Provedor de | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  | Assinatura e Autorização |  |  |  |  |  |  |  |
| 398 | CNPJPAA |  |  | 2 | CNPJ do Provedor de Assinatura e Autorização | E | C | 1 - 1 | 14 |  | ER8 |  |
| 399 | PAASignature |  | PAASignature | 2 | Assinatura RSA do Emitente para DFe | G |  | 1 - 1 |  |  |  |  |
|  |  |  |  |  | gerados por PAA |  |  |  |  |  |  |  |
| 400 | SignatureValue |  |  | 3 | Assinatura digital padrão RSA | E | B64 | 1 - 1 |  |  |  | Converter o atributo Id do DFe para array de bytes e assinar com a chave privada do RSA com algoritmo SHA1 gerando um valor no formato base64. |

Página 73 / 110


<!-- página 74 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 401 | RSAKeyValue | 3 | Chave Pública no padrão XML RSA Key | G |  | 1 - 1 |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 402 | Modulus | 4 |  | E | B64 | 1 - 1 |  |  |  |  |
| 403 | Exponent | 4 |  | E | B64 | 1 - 1 |  |  |  |  |
| 404 | infCTeSupl | 0 | Informações suplementares do CTe | G |  | 0 - 1 |  |  |  |  |
| 405 | qrCodCTe | 1 | Texto com o QR-Code impresso no DACTE | E | C | 1 - 1 | 50 - 1000 |  | ER57 |  |
| 406 |  | 0 | ds:Signature | E | C | 1 - 1 |  |  |  |  |

406 0 ds:Signature E C 1 - 1

Página 74 / 110


<!-- página 75 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

3.1 Leiaute do Modal Rodoviário

| # | Campo |  | Nível | Descrição | Ele | Tipo | Ocorr. | Tamanho | Domínio | Exp.Reg. | Observações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | rodo |  | 0 | Informações do modal Rodoviário | G |  | 1 - 1 |  |  |  |  |
| 2 | RNTRC | RNTRC | 1 | Registro Nacional de Transportadores | E | C | 1 - 1 | 8 |  | ER44 | Registro obrigatório do emitente do CTe |
|  |  |  |  | Rodoviários de Carga |  |  |  |  |  |  | junto à ANTT para exercer a atividade de |
|  |  |  |  |  |  |  |  |  |  |  | transportador rodoviário de cargas por |
|  |  |  |  |  |  |  |  |  |  |  | conta de terceiros e mediante |
|  |  |  |  |  |  |  |  |  |  |  | remuneração. |
| 3 | occ |  | 1 | Ordens de Coleta associados | G |  | 0 - 10 |  |  |  |  |
| 4 | serie |  | 2 | Série da OCC | E | C | 0 - 1 | 1 - 3 |  | ER36 |  |
| 5 | nOcc |  | 2 | Número da Ordem de coleta | E | C | 1 - 1 | 1 - 6 |  | ER59 |  |
| 6 | dEmi |  | 2 | Data de emissão da ordem de coleta | E | D | 1 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 7 | emiOcc |  | 2 |  | G |  | 1 - 1 |  |  |  |  |
| 8 | CNPJ |  | 3 | Número do CNPJ | E | C | 1 - 1 | 14 |  | ER5 | Informar os zeros não significativos. |
| 9 | cInt |  | 3 | Código interno de uso da transportadora | E | C | 0 - 1 | 1 - 10 |  | ER36 | Uso interno das transportadoras. |
| 10 | IE |  | 3 | Inscrição Estadual | E | C | 1 - 1 | 14 |  | ER29 |  |
| 11 | UF |  | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o exterior. |
| 12 | fone |  | 3 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |

3.2 Leiaute do Modal Aéreo

| # | Campo |  | Nível | Descrição | Ele | Tipo | Ocorr. | Tamanho | Domínio | Exp.Reg. | Observações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | aereo |  | 0 | Informações do modal aéreo | G |  | 1 - 1 |  |  |  |  |
| 2 | nMinu | nMinu | 1 | Número da Minuta | E | C | 0 - 1 | 9 |  | ER62 | Documento que precede o CTe, assinado |
|  |  |  |  |  |  |  |  |  |  |  | pelo expedidor, espécie de pedido de |
|  |  |  |  |  |  |  |  |  |  |  | serviço |
| 3 | nOCA | nOCA | 1 | Número Operacional do Conhecimento | E | C | 0 - 1 | 11 |  | ER9 | Representa o número de controle |
|  |  |  |  | Aéreo |  |  |  |  |  |  | comumente utilizado pelo conhecimento |
|  |  |  |  |  |  |  |  |  |  |  | aéreo composto por uma sequência |
|  |  |  |  |  |  |  |  |  |  |  | numérica de onze dígitos. Os três |
|  |  |  |  |  |  |  |  |  |  |  | primeiros dígitos representam um código |
|  |  |  |  |  |  |  |  |  |  |  | que os operadores de transporte aéreo |
|  |  |  |  |  |  |  |  |  |  |  | associados à IATA possuem. Em seguida |
|  |  |  |  |  |  |  |  |  |  |  | um número de série de sete dígitos |
|  |  |  |  |  |  |  |  |  |  |  | determinados pelo operador de transporte |

Página 75 / 110


<!-- página 76 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  | aéreo. Para finalizar, um dígito verificador, |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  | que é um sistema de módulo sete |
|  |  |  |  |  |  |  |  |  |  |  | imponderado o qual divide o número de |
|  |  |  |  |  |  |  |  |  |  |  | série do conhecimento aéreo por sete e |
|  |  |  |  |  |  |  |  |  |  |  | usa o resto como dígito de verificação. |
| 4 | dPrevAereo |  | 1 | Data prevista da entrega | E | D | 1 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 5 | natCarga |  | 1 | Natureza da carga | G |  | 1 - 1 |  |  |  |  |
| 6 | xDime | xDime | 2 | Dimensão | E | C | 0 - 1 | 5 - 14 |  | ER36 | Formato:1234X1234X1234 (cm). Esse |
|  |  |  |  |  |  |  |  |  |  |  | campo deve sempre que possível ser |
|  |  |  |  |  |  |  |  |  |  |  | preenchido. Entretanto, quando for |
|  |  |  |  |  |  |  |  |  |  |  | impossível o preenchimento das |
|  |  |  |  |  |  |  |  |  |  |  | dimensões, fica obrigatório o |
|  |  |  |  |  |  |  |  |  |  |  | preenchimento da cubagem em metro |
|  |  |  |  |  |  |  |  |  |  |  | cúbico do leiaute do CTe da estrutura |
|  |  |  |  |  |  |  |  |  |  |  | genérica (infQ). |
| 7 | cInfManu | cInfManu | 2 | Informações de manuseio | E | N | 0 - n | 2 | D44 |  | 01 - certificado do expedidor para |
|  |  |  |  |  |  |  |  |  |  |  | embarque de animal vivo; |
|  |  |  |  |  |  |  |  |  |  |  | 02 - artigo perigoso conforme Declaração |
|  |  |  |  |  |  |  |  |  |  |  | do Expedidor anexa; |
|  |  |  |  |  |  |  |  |  |  |  | 03 - somente em aeronave cargueira; |
|  |  |  |  |  |  |  |  |  |  |  | 04 - artigo perigoso - declaração do |
|  |  |  |  |  |  |  |  |  |  |  | expedidor não requerida; |
|  |  |  |  |  |  |  |  |  |  |  | 05 - artigo perigoso em quantidade isenta; |
|  |  |  |  |  |  |  |  |  |  |  | 06 - gelo seco para refrigeração |
|  |  |  |  |  |  |  |  |  |  |  | (especificar no campo observações a |
|  |  |  |  |  |  |  |  |  |  |  | quantidade); |
|  |  |  |  |  |  |  |  |  |  |  | 07 - não restrito (especificar a Disposição |
|  |  |  |  |  |  |  |  |  |  |  | Especial no campo observações); |
|  |  |  |  |  |  |  |  |  |  |  | 08 - artigo perigoso em carga consolidada |
|  |  |  |  |  |  |  |  |  |  |  | (especificar a quantidade no campo |
|  |  |  |  |  |  |  |  |  |  |  | observações) |
|  |  |  |  |  |  |  |  |  |  |  | 09 - autorização da autoridade |
|  |  |  |  |  |  |  |  |  |  |  | governamental anexa (especificar no |
|  |  |  |  |  |  |  |  |  |  |  | campo observações); |
|  |  |  |  |  |  |  |  |  |  |  | 10 – baterias de íons de lítio em |
|  |  |  |  |  |  |  |  |  |  |  | conformidade com a Seção II da PI965 – |
|  |  |  |  |  |  |  |  |  |  |  | CAO |
|  |  |  |  |  |  |  |  |  |  |  | 11 - baterias de íons de lítio em |
|  |  |  |  |  |  |  |  |  |  |  | conformidade com a Seção II da PI966 |
|  |  |  |  |  |  |  |  |  |  |  | 12 - baterias de íons de lítio em |
|  |  |  |  |  |  |  |  |  |  |  | conformidade com a Seção II da PI967 |

Página 76 / 110


<!-- página 77 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  |  |  | 13 – baterias de metal lítio em |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  | conformidade com a Seção II da PI968 — |
|  |  |  |  |  |  |  |  |  |  |  |  |  | CAO; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 14 - baterias de metal lítio em |
|  |  |  |  |  |  |  |  |  |  |  |  |  | conformidade com a Seção II da PI969; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 15 - baterias de metal lítio em |
|  |  |  |  |  |  |  |  |  |  |  |  |  | conformidade com a Seção II da PI970 |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 99 - outro (especificar no campo |
|  |  |  |  |  |  |  |  |  |  |  |  |  | observações) |
| 8 | tarifa |  |  |  | 1 | Informações de tarifa | G |  | 1 - 1 |  |  |  |  |
| 9 | CL |  | CL |  | 2 | Classe | E | C | 1 - 1 | 1 |  | ER63 | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  |  | M - Tarifa Mínima; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | G - Tarifa Geral; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | E - Tarifa Específica |
| 10 | cTar |  | cTar |  | 2 | Código da Tarifa | E | C | 0 - 1 | 1 - 4 |  | ER36 | Deverão ser incluídos os códigos de três |
|  |  |  |  |  |  |  |  |  |  |  |  |  | dígitos, correspondentes à tarifa. |
| 11 | vTar |  | vTar |  | 2 | Valor da Tarifa | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Valor da tarifa por kg quando for o caso. |
| 12 | peri | peri |  |  | 1 | Preenchido quando for transporte de | G |  | 0 - n |  |  |  | O preenchimento desses campos não |
|  |  |  |  |  |  | produtos classificados pela ONU como |  |  |  |  |  |  | desobriga a empresa aérea de emitir os |
|  |  |  |  |  |  | perigosos. |  |  |  |  |  |  | demais documentos que constam na |
|  |  |  |  |  |  |  |  |  |  |  |  |  | legislação vigente. |
| 13 | nONU |  | nONU |  | 2 | Número ONU/UN | E | C | 1 - 1 | 4 |  | ER64 | Ver a legislação de transporte de produtos |
|  |  |  |  |  |  |  |  |  |  |  |  |  | perigosos aplicadas ao modal |
| 14 | qTotEmb |  | qTotEmb |  | 2 | Quantidade total de volumes contendo | E | C | 1 - 1 | 1 - 20 |  | ER36 | Preencher com o número de volumes |
|  |  |  |  |  |  | artigos perigosos |  |  |  |  |  |  | (unidades) de artigos perigosos, ou seja, |
|  |  |  |  |  |  |  |  |  |  |  |  |  | cada embalagem devidamente marcada e |
|  |  |  |  |  |  |  |  |  |  |  |  |  | etiquetada (por ex.: número de caixas, de |
|  |  |  |  |  |  |  |  |  |  |  |  |  | tambores, de bombonas, dentre outros). |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Não deve ser preenchido com o número |
|  |  |  |  |  |  |  |  |  |  |  |  |  | de ULD, pallets ou containers. |
| 15 | infTotAP |  | infTotAP |  | 2 | Grupo de informações das quantidades | G |  | 1 - 1 |  |  |  | Preencher conforme a legislação de |
|  |  |  |  |  |  | totais de artigos perigosos |  |  |  |  |  |  | transporte de produtos perigosos aplicada |
|  |  |  |  |  |  |  |  |  |  |  |  |  | ao modal |
| 16 | qTotProd |  |  | qTotProd | 3 | Quantidade total de artigos perigosos | E | C | 1 - 1 | 11, 4 |  | ER21 | 15 posições, sendo 11 inteiras e 4 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 15 posições, sendo 11 inteiras e 4 |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Deve indicar a quantidade total do artigo |

Página 77 / 110


<!-- página 78 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  | perigoso, tendo como base a unidade |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  | referenciada na Tabela 3-1 do Doc 9284, |
|  |  |  |  |  |  |  |  |  |  |  | por exemplo: litros; quilogramas; |
|  |  |  |  |  |  |  |  |  |  |  | quilograma bruto etc. O preenchimento |
|  |  |  |  |  |  |  |  |  |  |  | não deve, entretanto, incluir a unidade de |
|  |  |  |  |  |  |  |  |  |  |  | medida. No caso de transporte de material |
|  |  |  |  |  |  |  |  |  |  |  | radioativo, deve-se indicar o somatório |
|  |  |  |  |  |  |  |  |  |  |  | dos Índices de Transporte (TI). Não |
|  |  |  |  |  |  |  |  |  |  |  | indicar a quantidade do artigo perigoso |
|  |  |  |  |  |  |  |  |  |  |  | por embalagem. |
| 17 | uniAP | uniAP | 3 | Unidade de medida | E | N | 1 - 1 | 1 - 1 | D45 | ER36 | 1 – KG; |
|  |  |  |  |  |  |  |  |  |  |  | 2 – KG G (quilograma bruto); |
|  |  |  |  |  |  |  |  |  |  |  | 3 – LITROS; |
|  |  |  |  |  |  |  |  |  |  |  | 4 – TI (índice de transporte para |
|  |  |  |  |  |  |  |  |  |  |  | radioativos); |
|  |  |  |  |  |  |  |  |  |  |  | 5- Unidades (apenas para artigos |
|  |  |  |  |  |  |  |  |  |  |  | perigosos medidos em unidades que não |
|  |  |  |  |  |  |  |  |  |  |  | se enquadram nos itens acima. Exemplo: |
|  |  |  |  |  |  |  |  |  |  |  | baterias, celulares, equipamentos, |
|  |  |  |  |  |  |  |  |  |  |  | veículos, dentre outros) |

3.3 Leiaute do Modal Ferroviário

| # | Campo |  |  | Nível | Descrição | Ele | Tipo | Ocorr. | Tamanho | Domínio | Exp.Reg. | Observações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ferrov |  |  | 0 | Informações do modal Ferroviário | G |  | 1 - 1 |  |  |  |  |
| 2 | tpTraf | tpTraf |  | 1 | Tipo de Tráfego | E | N | 1 - 1 | 1 | D22 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 0-Próprio; |
|  |  |  |  |  |  |  |  |  |  |  |  | 1-Mútuo; |
|  |  |  |  |  |  |  |  |  |  |  |  | 2-Rodoferroviário; |
|  |  |  |  |  |  |  |  |  |  |  |  | 3-Rodoviário. |
| 3 | trafMut | trafMut |  | 1 | Detalhamento de informações para o | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  | tráfego mútuo |  |  |  |  |  |  |  |
| 4 | respFat |  | respFat | 2 | Responsável pelo Faturamento | E | N | 1 - 1 | 1 | D1 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 1-Ferrovia de origem; |
|  |  |  |  |  |  |  |  |  |  |  |  | 2-Ferrovia de destino |
| 5 | ferrEmi |  | ferrEmi | 2 | Ferrovia Emitente do CTe | E | N | 1 - 1 | 1 | D1 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 1-Ferrovia de origem; |
|  |  |  |  |  |  |  |  |  |  |  |  | 2-Ferrovia de destino |

Página 78 / 110


<!-- página 79 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 6 | vFrete |  | vFrete |  |  | 2 | Valor do Frete do Tráfego Mútuo | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 7 | chCTeFerroOrigem |  | chCTeFerroOrigem |  |  | 2 | Chave de acesso do CTe emitido pela | E | C | 0 - 1 | 44 |  | ER4 |  |
|  |  |  |  |  |  |  | ferrovia de origem |  |  |  |  |  |  |  |
| 8 | ferroEnv |  |  |  |  | 2 | Informações das Ferrovias Envolvidas | G |  | 0 - n |  |  |  |  |
| 9 | CNPJ |  |  | CNPJ |  | 3 | Número do CNPJ | E | C | 1 - 1 | 14 |  | ER5 | Informar o CNPJ da Ferrovia Envolvida. |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | Caso a Ferrovia envolvida não seja |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | inscrita no CNPJ o campo deverá |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | preenchido com zeros. |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | Informar os zeros não significativos. |
| 10 | cInt |  |  |  |  | 3 | Código interno da Ferrovia envolvida | E | C | 0 - 1 | 1 - 10 |  | ER36 | Uso da transportadora |
| 11 | IE |  |  |  |  | 3 | Inscrição Estadual | E | C | 0 - 1 | 14 |  | ER29 |  |
| 12 | xNome |  |  |  |  | 3 | Razão Social ou Nome | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 13 | enderFerro |  |  |  |  | 3 | Dados do endereço da ferrovia envolvida | G |  | 1 - 1 |  |  |  |  |
| 14 | xLgr |  |  |  |  | 4 | Logradouro | E | C | 1 - 1 | 2 - 255 |  | ER36 |  |
| 15 | nro |  |  |  |  | 4 | Número | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 16 | xCpl |  |  |  |  | 4 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 17 | xBairro |  |  |  |  | 4 | Bairro | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 18 | cMun |  |  |  | cMun | 4 | Código do município | E | C | 1 - 1 | 7 |  | ER3 | Utilizar a tabela do IBGE |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | Informar 9999999 para operações com o |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | exterior. |
| 19 | xMun |  |  |  | xMun | 4 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar EXTERIOR para operações com |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | o exterior. |
| 20 | CEP |  |  |  |  | 4 | CEP | E | C | 1 - 1 | 8 |  | ER41 |  |
| 21 | UF |  |  |  | UF | 4 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | exterior. |
| 22 | fluxo | fluxo |  |  |  | 1 | Fluxo Ferroviário | E | C | 1 - 1 | 1 - 10 |  | ER36 | Trata-se de um número identificador do |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | contrato firmado com o cliente |

3.4 Leiaute do Modal Aquaviário

| # | Campo |  | Nível | Descrição | Ele | Tipo | Ocorr. | Tamanho | Domínio | Exp.Reg. | Observações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | aquav |  | 0 | Informações do modal Aquaviário | G |  | 1 - 1 |  |  |  |  |
| 2 | vPrest | vPrest | 1 | Valor da Prestação Base de Cálculo do | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  | AFRMM |  |  |  |  |  |  | decimais. |
| 3 | vAFRMM | vAFRMM | 1 | AFRMM (Adicional de Frete para | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  | Renovação da Marinha Mercante) |  |  |  |  |  |  | decimais. |
| 4 | xNavio |  | 1 | Identificação do Navio | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |

Página 79 / 110


<!-- página 80 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 5 | balsa |  |  |  | 1 | Grupo de informações das balsas | G |  | 0 - 3 |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | xBalsa |  |  |  | 2 | Identificador da Balsa | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 7 | nViag |  |  |  | 1 | Número da Viagem | E | C | 0 - 1 | 1 - 10 |  | ER67 |  |
| 8 | direc | direc |  |  | 1 | Direção | E | C | 1 - 1 | 1 | D46 |  | Preencher com: N-Norte, L-Leste, S-Sul, |
|  |  |  |  |  |  |  |  |  |  |  |  |  | O-Oeste |
| 9 | irin |  |  |  | 1 | Irin do navio sempre deverá ser informado | E | C | 1 - 1 | 1 - 10 |  |  |  |
| 10 | detCont | detCont |  |  | 1 | Grupo de informações de detalhamento | G |  | 0 - n |  |  |  |  |
|  |  |  |  |  |  | dos conteiners |  |  |  |  |  |  |  |
|  |  |  |  |  |  | (Somente para Redespacho |  |  |  |  |  |  |  |
|  |  |  |  |  |  | Intermediário e Serviço Vinculado a |  |  |  |  |  |  |  |
|  |  |  |  |  |  | Multimodal) |  |  |  |  |  |  |  |
| 11 | nCont |  |  |  | 2 | Identificação do Container | E | C | 1 - 1 | 1 - 20 |  | ER49 |  |
| 12 | lacre |  | lacre |  | 2 | Grupo de informações dos lacres dos | G |  | 0 - 3 |  |  |  |  |
|  |  |  |  |  |  | cointainers da qtde da carga |  |  |  |  |  |  |  |
| 13 | nLacre |  |  |  | 3 | Lacre | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 14 | infDoc |  | infDoc |  | 2 | Informações dos documentos dos | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  |  | conteiners |  |  |  |  |  |  |  |
| 15 | infNF |  |  |  | 3 | Informações das NF | CG |  | 1 - n |  |  |  |  |
| 16 | serie |  |  |  | 4 | Série | E | C | 1 - 1 | 1 - 3 |  | ER36 |  |
| 17 | nDoc |  |  |  | 4 | Número | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 18 | unidRat |  |  | unidRat | 4 | Unidade de medida rateada | E | C | 0 - 1 | 3, 2 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas |
|  |  |  |  |  |  | (Peso,Volume) |  |  |  | 3, 3 |  |  | decimais. |
| 19 | infNFe |  |  |  | 3 | Informações das NFe | CG |  | 1 - n |  |  |  |  |
| 20 | chave |  |  |  | 4 | Chave de acesso da NF-e | E | C | 1 - 1 | 44 |  | ER4 |  |
| 21 | unidRat |  |  | unidRat | 4 | Unidade de medida rateada | E | C | 0 - 1 | 3, 2 |  | ER14 | 5 posições, sendo 3 inteiras e 2 a 3 casas |
|  |  |  |  |  |  | (Peso,Volume) |  |  |  | 3, 3 |  |  | decimais. |
| 22 | tpNav | tpNav |  |  | 1 | Tipo de Navegação | E | N | 0 - 1 | 1 | D18 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 0 - Interior; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 1 - Cabotagem |

3.5 Leiaute do Modal Dutoviário

| # | Campo |  | Nível | Descrição | Ele | Tipo | Ocorr. | Tamanho | Domínio | Exp.Reg. | Observações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | duto |  | 0 | Informações do modal Dutoviário | G |  | 1 - 1 |  |  |  |  |
| 2 | vTar | vTar | 1 | Valor da tarifa | E | C | 0 - 1 | 9, 6 |  | ER20 | 15 posições, sendo 9 inteiras e 6 casas |
|  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 3 | dIni |  | 1 | Data de Início da prestação do serviço | E | D | 1 - 1 | 10 |  | ER11 |  |
| 4 | dFim |  | 1 | Data de Fim da prestação do serviço | E | D | 1 - 1 | 10 |  | ER11 |  |

Página 80 / 110


<!-- página 81 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

3.6 Leiaute do Multimodal

| # | Campo |  |  |  | Nível | Descrição | Ele | Tipo | Ocorr. | Tamanho | Domínio | Exp.Reg. | Observações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | multimodal |  |  |  | 0 | Informações do Multimodal | G |  | 1 - 1 |  |  |  |  |
| 2 | COTM | COTM |  |  | 1 | Número do Certificado do Operador de | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
|  |  |  |  |  |  | Transporte Multimodal |  |  |  |  |  |  |  |
| 3 | indNegociavel | indNegociavel |  |  | 1 | Indicador Negociável | E | N | 1 - 1 | 1 | D18 |  |  |
|  |  |  |  |  |  | Preencher com: 0 - Não Negociável; 1 - |  |  |  |  |  |  |  |
|  |  |  |  |  |  | Negociável |  |  |  |  |  |  |  |
| 4 | seg |  |  |  | 1 | Informações de Seguro do Multimodal | G |  | 0 - 1 |  |  |  |  |
| 5 | infSeg |  |  |  | 2 | Informações da seguradora | G |  | 1 - 1 |  |  |  |  |
| 6 | xSeg |  |  |  | 3 | Nome da Seguradora | E | C | 1 - 1 | 1 - 30 |  | ER36 |  |
| 7 | CNPJ |  |  | CNPJ | 3 | Número do CNPJ da seguradora | E | C | 1 - 1 | 14 |  | ER8 | Obrigatório apenas se responsável pelo |
|  |  |  |  |  |  |  |  |  |  |  |  |  | seguro for (2) responsável pela |
|  |  |  |  |  |  |  |  |  |  |  |  |  | contratação do transporte - pessoa |
|  |  |  |  |  |  |  |  |  |  |  |  |  | jurídica |
| 8 | nApol |  |  |  | 2 | Número da Apólice | E | C | 1 - 1 | 1 - 20 |  | ER36 | Obrigatório pela lei 11.442/07 (RCTRC) |
| 9 | nAver |  | nAver |  | 2 | Número da Averbação | E | C | 1 - 1 | 1 - 20 |  | ER36 | Não é obrigatório, pois muitas averbações |
|  |  |  |  |  |  |  |  |  |  |  |  |  | ocorrem após a emissão do CT, |
|  |  |  |  |  |  |  |  |  |  |  |  |  | mensalmente, por exemplo. |

3.7 Expressões Regulares e Valores de Domínio do Modelo 57

| Expressões Regulares |  |
| --- | --- |
| ER1 | (((20(([02468][048])\|([13579][26]))-02-29))\|(20[0-9][0-9])-((((0[1-9])\|(1[0-2]))-((0[1-9])\|(1\d)\|(2[0-8])))\|((((0[13578])\|(1[02]))-31)\|(((0[1,3-9])\|(1[0-2]))- |
|  | (29\|30)))))T(20\|21\|22\|23\|[0-1]\d):[0-5]\d:[0-5]\d([\-,\+](0[0-9]\|10\|11):00\|([\+](12):00)) |
| ER2 | [0-9]{2} |
| ER3 | [0-9]{7} |
| ER4 | [0-9]{44} |
| ER5 | [0-9]{14} |
| ER6 | [0-9]{6,14} |
| ER7 | [0-9]{3,14} |
| ER8 | [0-9]{0}\|[0-9]{14} |
| ER9 | [0-9]{11} |
| ER10 | [0-9]{3,11} |
| ER11 | (((20(([02468][048])\|([13579][26]))-02-29))\|(20[0-9][0-9])-((((0[1-9])\|(1[0-2]))-((0[1-9])\|(1\d)\|(2[0-8])))\|((((0[13578])\|(1[02]))-31)\|(((0[1,3-9])\|(1[0-2]))-(29\|30))))) |
| ER12 | 0\|0\.[0-9]{2}\|[1-9]{1}[0-9]{0,2}(\.[0-9]{2})? |

Página 81 / 110


<!-- página 82 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| ER13 | 0\|0\.[0-9]{3}\|[1-9]{1}[0-9]{0,2}(\.[0-9]{3})? |
| --- | --- |
| ER14 | [0-9]{1,3}(\.[0-9]{2,3})? |
| ER15 | 0\.[0-9]{1}[1-9]{1}\|0\.[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,2}(\.[0-9]{2})? |
| ER16 | 0\|0\.[0-9]{3}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{3})? |
| ER17 | 0\.[1-9]{1}[0-9]{2}\|0\.[0-9]{2}[1-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{3})? |
| ER18 | 0\|0\.[0-9]{4}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{4})? |
| ER19 | 0\.[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}\|0\.[0-9]{2}[1-9]{1}[0-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{2}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{4})? |
| ER20 | 0\.[1-9]{1}[0-9]{5}\|0\.[0-9]{1}[1-9]{1}[0-9]{4}\|0\.[0-9]{2}[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}[0-9]{2}\|0\.[0-9]{4}[1-9]{1}[0-9]{1}\|0\.[0-9]{5}[1-9]{1}\|[1-9]{1}[0-9]{0,8}(\.[0- |
|  | 9]{6})? |
| ER21 | 0\|0\.[0-9]{4}\|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})? |
| ER22 | 0\.[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}\|0\.[0-9]{2}[1-9]{1}[0-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{2}\|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})? |
| ER23 | 0\|0\.[0-9]{3}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{3})? |
| ER24 | 0\.[1-9]{1}[0-9]{2}\|0\.[0-9]{2}[1-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{3})? |
| ER25 | 0\|0\.[0-9]{4}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{4})? |
| ER26 | 0\.[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}\|0\.[0-9]{2}[1-9]{1}[0-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{2}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{4})? |
| ER27 | 0\|0\.[0-9]{2}\|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})? |
| ER28 | 0\.[0-9]{1}[1-9]{1}\|0\.[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})? |
| ER29 | [0-9]{2,14} |
| ER30 | [0-9]{0,14}\|ISENTO |
| ER31 | [0-9]{1,4} |
| ER32 | [1-9]{1}[0-9]{0,8} |
| ER33 | [0-9]{15} |
| ER34 | 0\|[1-9]{1}[0-9]{0,2} |
| ER35 | [0-9]{3} |
| ER36 | [!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}\|[!-ÿ]{1} |
| ER37 | [0-9]\.[0-9]{6}\|[1-8][0-9]\.[0-9]{6}\|90\.[0-9]{6}\|-[0-9]\.[0-9]{6}\|-[1-8][0-9]\.[0-9]{6}\|-90\.[0-9]{6} |
| ER38 | [0-9]\.[0-9]{6}\|[1-9][0-9]\.[0-9]{6}\|1[0-7][0-9]\.[0-9]{6}\|180\.[0-9]{6}\|-[0-9]\.[0-9]{6}\|-[1-9][0-9]\.[0-9]{6}\|-1[0-7][0-9]\.[0-9]{6}\|-180\.[0-9]{6} |
| ER39 | (([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]) |
| ER40 | [A-Z]{2,3}[0-9]{4}\|[A-Z]{3,4}[0-9]{3}\|[A-Z0-9]{7} |
| ER41 | [0-9]{8} |
| ER42 | [0-9]{1} |
| ER43 | [0-9]{8,9} |
| ER44 | [0-9]{8}\|ISENTO |
| ER45 | CTe[0-9]{44} |
| ER46 | ((HTTPS?\|https?)://.*\?chCTe=[0-9]{44}&amp;amp;tpAmb=[1-2](&amp;amp;sign=[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}\|[!-ÿ]{1})?) |
| ER47 | [1-9]{1}[0-9]{1,8} |
| ER48 | 3\.(0[0-9]\|[1-9][0-9]) |
| ER49 | [A-Z0-9]+ |

Página 82 / 110


<!-- página 83 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| ER50 | [0-9]{7,12} |
| --- | --- |
| ER51 | [123567][0-9]([0-9][1-9]\|[1-9][0-9]) |
| ER52 | [^@]+@[^\.]+\..+ |
| ER53 | [0-9]{1,15} |
| ER54 | [0-9]{12} |
| ER55 | (([0-1][0-9])\|([2][0-3])):([0-5][0-9]):([0-5][0-9]) |
| ER56 | 4\.00 |
| ER57 | [0-9]{9} |
| ER58 | M |
| ER59 | [0-9]{4}\|ND |

| Domínio |  |
| --- | --- |
| D1 | 1, 2 |
| D2 | 11, 12, 13, 14, 15, 16, 17, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 35, 41, 42, 43, 50, 51, 52, 53 |
| D3 | 11, 12, 13, 14, 15, 16, 17, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 35, 41, 42, 43, 50, 51, 52, 53, 90, 91, 93, 94, 95, 96 |
| D4 | 67 |
| D5 | 64 |
| D6 | 57, 67 |
| D7 | 57 |
| D8 | 01, 04 |
| D9 | 1, 2, 3, 4, 5, 6, 7 |
| D10 | 1, 2, 3, 4 |
| D11 | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PE, PI, PR, RJ, RN, RO, RR, RS, SC, SE, SP, TO, EX |
| D12 | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PE, PI, PR, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| D13 | 01, 06 |
| D14 | 4 |
| D15 | 1, 2, 7, 8 |
| D16 | 9 |
| D17 | 1, 2, 9 |
| D18 | 0, 1 |
| D19 | 1, 3, 4, 5, 7, 8 |
| D20 | 1 |
| D21 | 0, 1, 2, 3, 4 |
| D22 | 0, 1, 2, 3 |
| D23 | 0 |
| D24 | 1, 2, 3 |
| D25 | 00, 01, 02, 03, 04, 05 |
| D26 | 00, 10, 59, 65, 99 |

Página 83 / 110


<!-- página 84 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| D27 | 1, 5, 7, 8 |
| --- | --- |
| D28 | 6, 7, 8 |
| D29 | 4, 5 |
| D30 | 1, 2, 3, 4, 5, 6 |
| D31 | 00 |
| D32 | 20 |
| D33 | 40, 41, 51 |
| D34 | 60 |
| D35 | 90 |
| D36 | 01 |
| D37 | 101, 102, 103, 104, 105, 106, 107, 108, 201, 302, 303, 304, 305, 401, 402, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413, 414, 415, |
|  | 416, 417, 418, 419, 420, 421, 422, 423, 501, 502, 503, 504, 505, 506, 507, 508, 509, 601, 602, 603, 604, 605, 701, 702, 703, 704, 705, 706, |
|  | 707, 708, 709, 710, 711, 712, 713, 716, 717, 718, 719, 720, 721, 722, 801, 802, 901, 902, 903, 1001, 1002, 1003, 1004, 1005, 1006, 1007, 100 |
|  | 8, 1009, 1010, 1101, 1102, 1103, 1104, 1201, 1202, 1203, 1204, 1205, 1206, 1207, 1208, 1209, 1210, 1211, 1212, 1213, 1214, 1215, 1216, 1217, |
|  | 1302, 1303, 1304, 1305, 1401, 1402, 1403, 1404, 1405, 1406, 1407, 1408, 1409, 1410, 1411, 1412, 1413, 1501, 1502, 1503, 1504, 1505, 1506, 1 |
|  | 507, 1508, 1509, 1510, 1511, 1512, 1513, 1514, 1515, 1516, 1517, 1518, 1601, 1701, 1702, 1703, 1704, 1705, 1706, 1708, 1709, 1710, 1711, 171 |
|  | 2, 1713, 1714, 1715, 1716, 1717, 1718, 1719, 1720, 1721, 1722, 1723, 1724, 1801, 1901, 2001, 2002, 2003, 2101, 2201, 2301, 2401, 2501, 2502, |
|  | 2503, 2504, 2601, 2701, 2801, 2901, 3001, 3101, 3201, 3301, 3401, 3501, 3601, 3701, 3801, 3901, 4001 |
| D38 | 07, 08, 09, 10, 11, 12, 13 |
| D39 | 0, 1, 3 |
| D40 | 01, 1B, 02, 2D, 2E, 04, 06, 07, 08, 8B, 09, 10, 11, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 55 |
| D41 | 01, 02, 03, 04 |
| D42 | 01, 02, 03, 04, 05, 06 |
| D43 | 0, 3 |
| D44 | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 99 |
| D45 | 1, 2, 3, 4, 5 |

Página 84 / 110


<!-- página 85 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

5 Leiaute do CTe de Outros Serviços (Modelo 67)

Legendas coluna Ele (Elemento): A – Atributo, E – Elemento, G – Grupo, ES – Elemento da Sequência, CE – Choice Element (escolha entre elementos), CG – Choice Group (Escolha entre grupos).  Legendas coluna Tipo: N – Numérico, C – Caracteres, D – Data  ERXX – Expressão Regular (ver tabela de expressões regulares)  DXX – Valores de Domínio (ver tabela de valores de domínio)  Ocorr: 0 - 1 (opcional sem repetição), 1 – 1 (obrigatório sem repetição), 0 – n (opcional com múltiplas ocorrências), 1 – n (obrigatório com múltiplas ocorrências).

| # | Campo |  |  | Nível | Descrição | Ele | Tipo | Ocorr. | Tamanho | Domínio | Exp.Reg. | Observações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | versao |  |  | 0 | Versão do leiaute | A | C | 1 - 1 |  |  | ER56 |  |
| 2 | infCte |  |  | 0 | Informações do CTe Outros Serviços | G |  | 1 - 1 |  |  |  |  |
| 3 | versao |  |  | 1 | Versão do leiaute | A | C | 1 - 1 |  |  | ER56 | Ex: "4.00" |
| 4 | Id | Id |  | 1 | Identificador da tag a ser assinada | A | C | 1 - 1 | 47 |  | ER45 | Informar a chave de acesso do CTe OS e |
|  |  |  |  |  |  |  |  |  |  |  |  | precedida do literal "CTe" |
| 5 | ide |  |  | 1 | Identificação do CTe Outros Serviços | G |  | 1 - 1 |  |  |  |  |
| 6 | cUF |  |  | 2 | Código da UF do emitente do CTe. | E | N | 1 - 1 | 2 | D2 |  | Utilizar a Tabela do IBGE. |
| 7 | cCT |  | cCT | 2 | Código numérico que compõe a Chave de | E | C | 1 - 1 | 8 |  | ER41 | Número aleatório gerado pelo emitente |
|  |  |  |  |  | Acesso. |  |  |  |  |  |  | para cada CTe, com o objetivo de evitar |
|  |  |  |  |  |  |  |  |  |  |  |  | acessos indevidos ao documento. |
| 8 | CFOP |  |  | 2 | Código Fiscal de Operações e Prestações | E | C | 1 - 1 | 4 |  | ER51 |  |
| 9 | natOp |  |  | 2 | Natureza da Operação | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 10 | mod |  | mod | 2 | Modelo do documento fiscal | E | N | 1 - 1 | 2 | D4 |  | Utilizar o código 67 para identificação do |
|  |  |  |  |  |  |  |  |  |  |  |  | CTe Outros Serviços, emitido em |
|  |  |  |  |  |  |  |  |  |  |  |  | substituição a Nota Fiscal Modelo 7 para |
|  |  |  |  |  |  |  |  |  |  |  |  | transporte de pessoas, valores e excesso |
|  |  |  |  |  |  |  |  |  |  |  |  | de bagagem. |
| 11 | serie |  |  | 2 | Série do CTe OS | E | C | 1 - 1 | 1 - 3 |  | ER34 | Preencher com "0" no caso de série única |
| 12 | nCT |  |  | 2 | Número do CTe OS | E | C | 1 - 1 | 1 - 9 |  | ER32 |  |
| 13 | dhEmi |  |  | 2 | Data e hora de emissão do CTe OS | E | C | 1 - 1 | 21 |  | ER1 | Formato AAAA-MM-DDTHH:MM:DD TZD |
| 14 | tpImp |  | tpImp | 2 | Formato de impressão do DACTE OS | E | N | 1 - 1 | 1 | D1 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 1 - Retrato; |
|  |  |  |  |  |  |  |  |  |  |  |  | 2 - Paisagem. |

Página 85 / 110


<!-- página 86 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 15 | tpEmis | tpEmis | 2 | Forma de emissão do CTe | E | N | 1 - 1 | 1 | D27 |  | Preencher com: |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  | 1 - Normal; |
|  |  |  |  |  |  |  |  |  |  |  | 5 - Contingência FSDA; |
|  |  |  |  |  |  |  |  |  |  |  | 7 - Autorização pela SVC-RS; |
|  |  |  |  |  |  |  |  |  |  |  | 8 - Autorização pela SVC-SP |
| 16 | cDV | cDV | 2 | Digito Verificador da chave de acesso do | E | C | 1 - 1 | 1 |  | ER42 | Informar o dígito de controle da chave de |
|  |  |  |  | CTe |  |  |  |  |  |  | acesso do CTe, que deve ser calculado |
|  |  |  |  |  |  |  |  |  |  |  | com a aplicação do algoritmo módulo 11 |
|  |  |  |  |  |  |  |  |  |  |  | (base 2,9) da chave de acesso. |
| 17 | tpAmb | tpAmb | 2 | Tipo do Ambiente | E | N | 1 - 1 | 1 | D1 |  | Preencher com:1 - Produção; 2 - |
|  |  |  |  |  |  |  |  |  |  |  | Homologação |
| 18 | tpCTe | tpCTe | 2 | Tipo do CTe OS | E | N | 1 - 1 | 1 | D39 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  | 0 - CTe Normal; |
|  |  |  |  |  |  |  |  |  |  |  | 1 - CTe Complementar; |
|  |  |  |  |  |  |  |  |  |  |  | 3 - CTe de Substituição. |
| 19 | procEmi | procEmi | 2 | Identificador do processo de emissão do | E | N | 1 - 1 | 1 | D43 |  | Preencher com: |
|  |  |  |  | CTe OS |  |  |  |  |  |  | 0 - emissão de CTe com aplicativo do |
|  |  |  |  |  |  |  |  |  |  |  | contribuinte; |
|  |  |  |  |  |  |  |  |  |  |  | 3- emissão CTe pelo contribuinte com |
|  |  |  |  |  |  |  |  |  |  |  | aplicativo fornecido pelo Fisco. |
| 20 | verProc | verProc | 2 | Versão do processo de emissão | E | C | 1 - 1 | 1 - 20 |  | ER36 | Informar a versão do aplicativo emissor de |
|  |  |  |  |  |  |  |  |  |  |  | CTe. |
| 21 | cMunEnv | cMunEnv | 2 | Código do Município de envio do CTe (de | E | C | 1 - 1 | 7 |  | ER3 | Utilizar a tabela do IBGE. Informar |
|  |  |  |  | onde o documento foi transmitido) |  |  |  |  |  |  | 9999999 para as operações com o |
|  |  |  |  |  |  |  |  |  |  |  | exterior. |
| 22 | xMunEnv | xMunEnv | 2 | Nome do Município de envio do CTe (de | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar PAIS/Município para as |
|  |  |  |  | onde o documento foi transmitido) |  |  |  |  |  |  | operações com o exterior. |
| 23 | UFEnv | UFEnv | 2 | Sigla da UF de envio do CTe (de onde o | E | C | 1 - 1 | 2 | D11 |  | Informar 'EX' para operações com o |
|  |  |  |  | documento foi transmitido) |  |  |  |  |  |  | exterior. |
| 24 | modal | modal | 2 | Modal do CTe OS | E | N | 1 - 1 | 2 | D41 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  | 01-Rodoviário; |
|  |  |  |  |  |  |  |  |  |  |  | 02- Aéreo; |
|  |  |  |  |  |  |  |  |  |  |  | 03 - Aquaviário; |
|  |  |  |  |  |  |  |  |  |  |  | 04 - Ferroviário. |
| 25 | tpServ | tpServ | 2 | Tipo do Serviço | E | N | 1 - 1 | 1 | D28 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  | 6 - Transporte de Pessoas; |
|  |  |  |  |  |  |  |  |  |  |  | 7 - Transporte de Valores; |
|  |  |  |  |  |  |  |  |  |  |  | 8 - Excesso de Bagagem. |
| 26 | indIEToma | indIEToma | 2 | Indicador da IE do tomador: | E | N | 1 - 1 | 1 | D17 |  | Aplica-se ao tomador que for indicado no |
|  |  |  |  | 1 – Contribuinte ICMS; |  |  |  |  |  |  | toma3 ou toma4 |

Página 86 / 110


<!-- página 87 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  | 2 – Contribuinte isento de inscrição; |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  | 9 – Não Contribuinte |  |  |  |  |  |  |  |
| 27 | cMunIni |  | cMunIni |  | 2 | Código do Município de início da | E | C | 0 - 1 | 7 |  | ER3 | Utilizar a tabela do IBGE. Informar |
|  |  |  |  |  |  | prestação |  |  |  |  |  |  | 9999999 para operações com o exterior. |
| 28 | xMunIni |  | xMunIni |  | 2 | Nome do Município do início da prestação | E | C | 0 - 1 | 2 - 60 |  | ER36 | Informar 'EXTERIOR' para operações com |
|  |  |  |  |  |  |  |  |  |  |  |  |  | o exterior. |
| 29 | UFIni |  | UFIni |  | 2 | UF do início da prestação | E | C | 0 - 1 | 2 | D11 |  | Informar 'EX' para operações com o |
|  |  |  |  |  |  |  |  |  |  |  |  |  | exterior. |
| 30 | cMunFim |  | cMunFim |  | 2 | Código do Município de término da | E | C | 0 - 1 | 7 |  | ER3 | Utilizar a tabela do IBGE. Informar |
|  |  |  |  |  |  | prestação |  |  |  |  |  |  | 9999999 para operações com o exterior. |
| 31 | xMunFim |  | xMunFim |  | 2 | Nome do Município do término da | E | C | 0 - 1 | 2 - 60 |  | ER36 | Informar 'EXTERIOR' para operações com |
|  |  |  |  |  |  | prestação |  |  |  |  |  |  | o exterior. |
| 32 | UFFim |  | UFFim |  | 2 | UF do término da prestação | E | C | 0 - 1 | 2 | D11 |  | Informar 'EX' para operações com o |
|  |  |  |  |  |  |  |  |  |  |  |  |  | exterior. |
| 33 | infPercurso |  | infPercurso |  | 2 | Informações do Percurso do CTe Outros | G |  | 0 - 25 |  |  |  |  |
|  |  |  |  |  |  | Serviços |  |  |  |  |  |  |  |
| 34 | UFPer |  |  | UFPer | 3 | Sigla das Unidades da Federação do | E | C | 1 - 1 | 2 | D11 |  | Não é necessário repetir as UF de Início e |
|  |  |  |  |  |  | percurso do veículo. |  |  |  |  |  |  | Fim |
| # | --- x --- |  |  |  | 2 | Sequência XML | - | - | 0 - 1 |  |  |  |  |
| 36 | dhCont |  | dhCont |  | 2 | Data e Hora da entrada em contingência | ES | C | 1 - 1 | 21 |  | ER1 | Informar a data e hora no formato AAAA- |
|  |  |  |  |  |  |  |  |  |  |  |  |  | MM-DDTHH:MM:SS |
| 37 | xJust |  |  |  | 2 | Justificativa da entrada em contingência | ES | C | 1 - 1 | 15 - 256 |  | ER36 |  |
| 38 | compl | compl |  |  | 1 | Dados complementares do CTe para | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  |  | fins operacionais ou comerciais |  |  |  |  |  |  |  |
| 39 | xCaracAd |  | xCaracAd |  | 2 | Característica adicional do transporte | E | C | 0 - 1 | 1 - 15 |  | ER36 | Texto livre: |
|  |  |  |  |  |  |  |  |  |  |  |  |  | REENTREGA; DEVOLUÇÃO; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | REFATURAMENTO; etc |
| 40 | xCaracSer |  | xCaracSer |  | 2 | Característica adicional do serviço | E | C | 0 - 1 | 1 - 30 |  | ER36 | Texto livre: |
|  |  |  |  |  |  |  |  |  |  |  |  |  | ENTREGA EXPRESSA; LOGÍSTICA |
|  |  |  |  |  |  |  |  |  |  |  |  |  | REVERSA; CONVENCIONAL; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | EMERGENCIAL; etc |
| 41 | xEmi |  |  |  | 2 | Funcionário emissor do CTe | E | C | 0 - 1 | 1 - 20 |  | ER36 |  |
| 42 | xObs |  |  |  | 2 | Observações Gerais | E | C | 0 - 1 | 1 - 2000 |  | ER36 |  |
| 43 | ObsCont |  | ObsCont |  | 2 | Campo de uso livre do contribuinte | G |  | 0 - 10 |  |  |  | Informar o nome do campo no atributo |
|  |  |  |  |  |  |  |  |  |  |  |  |  | xCampo e o conteúdo do campo no |
|  |  |  |  |  |  |  |  |  |  |  |  |  | XTexto |
| 44 | xCampo |  |  |  | 3 | Identificação do campo | A | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 45 | xTexto |  |  |  | 3 | Conteúdo do campo | E | C | 1 - 1 | 1 - 160 |  | ER36 |  |

Página 87 / 110


<!-- página 88 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 46 | ObsFisco |  | ObsFisco |  | 2 | Campo de uso livre do contribuinte | G |  | 0 - 10 |  |  |  | Informar o nome do campo no atributo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  | xCampo e o conteúdo do campo no |
|  |  |  |  |  |  |  |  |  |  |  |  |  | XTexto |
| 47 | xCampo |  |  |  | 3 | Identificação do campo | A | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 48 | xTexto |  |  |  | 3 | Conteúdo do campo | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 49 | emit |  |  |  | 1 | Identificação do Emitente do CTe OS | G |  | 1 - 1 |  |  |  |  |
| 50 | CNPJ |  |  |  | 2 | CNPJ do emitente | E | C | 1 - 1 | 14 |  | ER5 | Informar zeros não significativos |
| 51 | IE |  |  |  | 2 | Inscrição Estadual do Emitente | E | C | 1 - 1 | 14 |  | ER29 |  |
| 52 | IEST |  |  |  | 2 | Inscrição Estadual do Substituto Tributário | E | C | 0 - 1 | 14 |  | ER29 |  |
| 53 | xNome |  |  |  | 2 | Razão social ou Nome do emitente | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 54 | xFant |  |  |  | 2 | Nome fantasia | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 55 | enderEmit |  |  |  | 2 | Endereço do emitente | G |  | 1 - 1 |  |  |  |  |
| 56 | xLgr |  |  |  | 3 | Logradouro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 57 | nro |  |  |  | 3 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 58 | xCpl |  |  |  | 3 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 59 | xBairro |  |  |  | 3 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 60 | cMun |  |  | cMun | 3 | Código do município (utilizar a tabela do | E | C | 1 - 1 | 7 |  | ER3 |  |
|  |  |  |  |  |  | IBGE) |  |  |  |  |  |  |  |
| 61 | xMun |  |  |  | 3 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 62 | CEP |  |  |  | 3 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar zeros não significativos |
| 63 | UF |  |  |  | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D12 |  |  |
| 64 | fone |  |  |  | 3 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 65 | CRT |  | CRT |  | 2 | Código do Regime Tributário | E | N | 1 - 1 | 1 | D24 |  | Informar: |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 1 - Simples Nacional; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 2 - Simples Nacional, excesso sublimite |
|  |  |  |  |  |  |  |  |  |  |  |  |  | de receita bruta; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 3 - Regime Normal; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 4=Simples Nacional - Microempreendedor |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Individual – MEI. |
| 66 | toma | toma |  |  | 1 | Informações do Tomador/Usuário do | G |  | 0 - 1 |  |  |  | Opcional para Excesso de Bagagem |
|  |  |  |  |  |  | Serviço |  |  |  |  |  |  |  |
| 67 | CNPJ |  | CNPJ |  | 2 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Em caso de empresa não estabelecida no |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Brasil, será informado o CNPJ com zeros. |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Informar os zeros não significativos. |
| 68 | CPF |  |  |  | 2 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| 69 | IE |  | IE |  | 2 | Inscrição Estadual | E | C | 0 - 1 | 14 |  | ER30 | Informar a IE do tomador ou ISENTO se |
|  |  |  |  |  |  |  |  |  |  |  |  |  | tomador é contribuinte do ICMS isento de |
|  |  |  |  |  |  |  |  |  |  |  |  |  | inscrição no cadastro de contribuintes do |
|  |  |  |  |  |  |  |  |  |  |  |  |  | ICMS. Caso o tomador não seja |

Página 88 / 110


<!-- página 89 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  |  | contribuinte do ICMS não informar o |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  | conteúdo. |
| 70 | xNome |  |  | 2 | Razão social ou nome do tomador | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 71 | xFant |  |  | 2 | Nome fantasia | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 72 | fone |  |  | 2 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 73 | enderToma |  |  | 2 | Dados do endereço | G |  | 1 - 1 |  |  |  |  |
| 74 | xLgr |  |  | 3 | Logradouro | E | C | 1 - 1 | 2 - 255 |  | ER36 |  |
| 75 | nro |  |  | 3 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 76 | xCpl |  |  | 3 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 77 | xBairro |  |  | 3 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 78 | cMun |  | cMun | 3 | Código do município (utilizar a tabela do | E | C | 1 - 1 | 7 |  | ER3 | Informar 9999999 para operações com o |
|  |  |  |  |  | IBGE) |  |  |  |  |  |  | exterior. |
| 79 | xMun |  | xMun | 3 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar EXTERIOR para operações com |
|  |  |  |  |  |  |  |  |  |  |  |  | o exterior. |
| 80 | CEP |  |  | 3 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar os zeros não significativos |
| 81 | UF |  | UF | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o |
|  |  |  |  |  |  |  |  |  |  |  |  | exterior. |
| 82 | cPais |  |  | 3 | Código do país | E | C | 0 - 1 | 1 - 4 |  | ER31 | Utilizar a tabela do BACEN |
| 83 | xPais |  |  | 3 | Nome do país | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 84 | email |  |  | 2 | Endereço de email | E | C | 0 - 1 | 1 - 60 |  | ER52 |  |
| 85 | vPrest |  |  | 1 | Valores da Prestação de Serviço | G |  | 1 - 1 |  |  |  |  |
| 86 | vTPrest | vTPrest |  | 2 | Valor Total da Prestação do Serviço | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
|  |  |  |  |  |  |  |  |  |  |  |  | Pode conter zeros quando o CTe for de |
|  |  |  |  |  |  |  |  |  |  |  |  | complemento de ICMS |
| 87 | vRec | vRec |  | 2 | Valor a Receber | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 88 | Comp |  |  | 2 | Componentes do Valor da Prestação | G |  | 0 - n |  |  |  |  |
| 89 | xNome |  | xNome | 3 | Nome do componente | E | C | 1 - 1 | 1 - 15 |  | ER36 | Exemplos: FRETE PESO, FRETE |
|  |  |  |  |  |  |  |  |  |  |  |  | VALOR, SEC/CAT, ADEME, |
|  |  |  |  |  |  |  |  |  |  |  |  | AGENDAMENTO, etc |
| 90 | vComp |  | vComp | 3 | Valor do componente | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 91 | imp |  |  | 1 | Informações relativas aos Impostos | G |  | 1 - 1 |  |  |  |  |
| 92 | ICMS |  |  | 2 | Informações relativas ao ICMS | G |  | 1 - 1 |  |  |  |  |
| 93 | ICMS00 |  | ICMS00 | 3 | Prestação sujeito à tributação normal do | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  |  | ICMS |  |  |  |  |  |  |  |
| 94 | CST |  |  | 4 | classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D31 |  | 00 - Tributação normal ICMS |

Página 89 / 110


<!-- página 90 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 95 | vBC |  | vBC | 4 | Valor da BC do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 96 | pICMS |  | pICMS | 4 | Alíquota do ICMS | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 97 | vICMS |  | vICMS | 4 | Valor do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 98 | ICMS20 | ICMS20 |  | 3 | Prestação sujeito à tributação com | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  |  | redução de BC do ICMS |  |  |  |  |  |  |  |
| 99 | CST |  |  | 4 | Classificação Tributária do serviço | E | N | 1 - 1 | 2 | D32 |  | 20 - Tributação com BC reduzida do ICMS |
| 100 | pRedBC |  | pRedBC | 4 | Percentual de redução da BC | E | C | 1 - 1 | 3, 2 |  | ER15 | 5 posições, sendo 3 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 101 | vBC |  | vBC | 4 | Valor da BC do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 102 | pICMS |  | pICMS | 4 | Alíquota do ICMS | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 103 | vICMS |  | vICMS | 4 | Valor do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 104 | ICMS45 |  |  | 3 | ICMS Isento, não Tributado ou diferido | CG |  | 1 - 1 |  |  |  |  |
| 105 | CST |  | CST | 4 | Classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D33 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 40 - ICMS isenção; |
|  |  |  |  |  |  |  |  |  |  |  |  | 41 - ICMS não tributada; |
|  |  |  |  |  |  |  |  |  |  |  |  | 51 - ICMS diferido |
| 106 | ICMS90 |  |  | 3 | ICMS Outros | CG |  | 1 - 1 |  |  |  |  |
| 107 | CST |  |  | 4 | Classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D35 |  | 90 - Outros |
| 108 | pRedBC |  | pRedBC | 4 | Percentual de redução da BC | E | C | 0 - 1 | 3, 2 |  | ER15 | 5 posições, sendo 3 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 109 | vBC |  | vBC | 4 | Valor da BC do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 110 | pICMS |  | pICMS | 4 | Alíquota do ICMS | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 111 | vICMS |  | vICMS | 4 | Valor do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 112 | vCred |  | vCred | 4 | Valor do Crédito Outorgado/Presumido | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 113 | ICMSOutraUF | ICMSOutraUF |  | 3 | ICMS devido à UF de origem da | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  |  | prestação, quando diferente da UF do |  |  |  |  |  |  |  |
|  |  |  |  |  | emitente |  |  |  |  |  |  |  |
| 114 | CST |  |  | 4 | Classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D35 |  | 90 - ICMS Outra UF |
| 115 | pRedBCOutraUF |  | pRedBCOutraUF | 4 | Percentual de redução da BC | E | C | 0 - 1 | 3, 2 |  | ER15 | 5 posições, sendo 3 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  | decimais. |

Página 90 / 110


<!-- página 91 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 116 | vBCOutraUF |  |  | vBCOutraUF | 4 | Valor da BC do ICMS | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 117 | pICMSOutraUF |  |  | pICMSOutraUF | 4 | Alíquota do ICMS | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 118 | vICMSOutraUF |  |  | vICMSOutraUF | 4 | Valor do ICMS devido outra UF | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 119 | ICMSSN |  |  |  | 3 | Simples Nacional | CG |  | 1 - 1 |  |  |  |  |
| 120 | CST |  |  |  | 4 | Classificação Tributária do Serviço | E | N | 1 - 1 | 2 | D35 |  | 90 - ICMS Simples Nacional |
| 121 | indSN |  |  | indSN | 4 | Indica se o contribuinte é Simples | E | N | 1 - 1 | 1 | D20 |  |  |
|  |  |  |  |  |  | Nacional 1=Sim |  |  |  |  |  |  |  |
| 122 | vTotTrib | vTotTrib |  |  | 2 | Valor Total dos Tributos | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 123 | infAdFisco | infAdFisco |  |  | 2 | Informações adicionais de interesse do | E | C | 0 - 1 | 1 - 2000 |  | ER36 | Norma referenciada, informações |
|  |  |  |  |  |  | Fisco |  |  |  |  |  |  | complementares etc. |
| 124 | ICMSUFFim | ICMSUFFim |  |  | 2 | Informações do ICMS de partilha com a | G |  | 0 - 1 |  |  |  | Grupo a ser informado nas prestações |
|  |  |  |  |  |  | UF de término do serviço de transporte na |  |  |  |  |  |  | interestaduais para consumidor final, não |
|  |  |  |  |  |  | operação interestadual |  |  |  |  |  |  | contribuinte do ICMS |
| 125 | vBCUFFim |  | vBCUFFim |  | 3 | Valor da BC do ICMS na UF de término da | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  | prestação do serviço de transporte |  |  |  |  |  |  | decimais. |
| 126 | pFCPUFFim |  | pFCPUFFim |  | 3 | Percentual do ICMS relativo ao Fundo de | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas |
|  |  |  |  |  |  | Combate à pobreza (FCP) na UF de |  |  |  |  |  |  | decimais. |
|  |  |  |  |  |  | término da prestação do serviço de |  |  |  |  |  |  | Alíquota adotada nas operações internas |
|  |  |  |  |  |  | transporte |  |  |  |  |  |  | na UF do destinatário |
| 127 | pICMSUFFim |  | pICMSUFFim |  | 3 | Alíquota interna da UF de término da | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas |
|  |  |  |  |  |  | prestação do serviço de transporte |  |  |  |  |  |  | decimais. |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Alíquota adotada nas operações internas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | na UF do destinatário |
| 128 | pICMSInter |  | pICMSInter |  | 3 | Alíquota interestadual das UF envolvidas | E | C | 1 - 1 | 3, 2 |  | ER12 | 5 posições, sendo 3 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Alíquota interestadual das UF envolvidas |
| 129 | vFCPUFFim |  | vFCPUFFim |  | 3 | Valor do ICMS relativo ao Fundo de | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  | Combate á Pobreza (FCP) da UF de |  |  |  |  |  |  | decimais. |
|  |  |  |  |  |  | término da prestação |  |  |  |  |  |  |  |
| 130 | vICMSUFFim |  | vICMSUFFim |  | 3 | Valor do ICMS de partilha para a UF de | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  | término da prestação do serviço de |  |  |  |  |  |  | decimais. |
|  |  |  |  |  |  | transporte |  |  |  |  |  |  |  |
| 131 | vICMSUFIni |  | vICMSUFIni |  | 3 | Valor do ICMS de partilha para a UF de | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  | início da prestação do serviço de |  |  |  |  |  |  | decimais. |
|  |  |  |  |  |  | transporte |  |  |  |  |  |  |  |

Página 91 / 110


<!-- página 92 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 132 | infTribFed |  | infTribFed |  |  | 2 | Informações dos tributos federais | G |  | 0 - 1 |  |  |  | Grupo a ser informado nas prestações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | interestaduais para consumidor final, não |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | contribuinte do ICMS |
| 133 | vPIS |  |  | vPIS |  | 3 | Valor do PIS | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 134 | vCOFINS |  |  | vCOFINS |  | 3 | Valor COFINS | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 135 | vIR |  |  | vIR |  | 3 | Valor de Imposto de Renda | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 136 | vINSS |  |  | vINSS |  | 3 | Valor do INSS | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 137 | vCSLL |  |  | vCSLL |  | 3 | Valor do CSLL | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 138 | infCTeNorm | infCTeNorm |  |  |  | 1 | Grupo de informações do CTe OS | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  |  |  |  | Normal |  |  |  |  |  |  |  |
| 139 | infServico |  |  |  |  | 2 | Informações da Prestação do Serviço | G |  | 1 - 1 |  |  |  |  |
| 140 | xDescServ |  |  |  |  | 3 | Descrição do Serviço prestado | E | C | 1 - 1 | 1 - 30 |  | ER36 |  |
| 141 | infQ |  |  | infQ |  | 3 | Informações de quantidades da Carga do | G |  | 0 - 1 |  |  |  | Para Transporte de Pessoas indicar |
|  |  |  |  |  |  |  | CTe |  |  |  |  |  |  | número de passageiros, para excesso de |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | bagagem e transporte de valores indicar |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | número de Volumes/Malotes |
| 142 | qCarga |  |  |  | qCarga | 4 | Quantidade | E | C | 1 - 1 | 11, 4 |  | ER21 | 15 posições, sendo 11 inteiras e 4 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 143 | infDocRef |  | infDocRef |  |  | 2 | Informações dos documentos | G |  | 0 - n |  |  |  |  |
|  |  |  |  |  |  |  | referenciados |  |  |  |  |  |  |  |
| 144 | nDoc |  |  |  |  | 3 | Número | E | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 145 | serie |  |  |  |  | 3 | Série | E | C | 0 - 1 | 1 - 3 |  | ER36 |  |
| 146 | subserie |  |  |  |  | 3 | Subsérie | E | C | 0 - 1 | 1 - 3 |  | ER36 |  |
| 147 | dEmi |  |  |  |  | 3 | Data de Emissão | E | D | 1 - 1 | 10 |  | ER11 | Formato AAAA-MM-DD |
| 148 | vDoc |  |  | vDoc |  | 3 | Valor Transportado | E | C | 0 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 149 | chBPe |  |  | chBPe |  | 3 | Chave de acesso do BP-e que possui | CE | C | 1 - 1 | 44 |  | ER4 |  |
|  |  |  |  |  |  |  | eventos excesso de bagagem |  |  |  |  |  |  |  |
| 150 | seg |  |  |  |  | 2 | Informações de Seguro da Carga | G |  | 0 - n |  |  |  |  |
| 151 | respSeg |  |  | respSeg |  | 3 | Responsável pelo seguro | E | N | 1 - 1 | 1 - 1 | D29 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 - Emitente do CTe; |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | 5 - Tomador de Serviço. |
| 152 | xSeg |  |  |  |  | 3 | Nome da Seguradora | E | C | 0 - 1 | 1 - 30 |  | ER36 |  |
| 153 | nApol |  |  |  |  | 3 | Número da Apólice | E | C | 0 - 1 | 1 - 20 |  | ER36 | Obrigatório pela lei 11.442/07 (RCTRC) |

Página 92 / 110


<!-- página 93 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 154 | infModal | infModal |  |  | 2 | Informações do modal | G |  | 0 - 1 |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  | Obrigatório para Pessoas e Bagagem |  |  |  |  |  |  |  |
| 155 | versaoModal |  |  |  | 3 | Versão do leiaute específico para o Modal | A | C | 1 - 1 | 4 |  | ER48 |  |
| 156 | xs:any |  | xs:any |  | 3 | XML do modal | E | C | 1 - 1 |  |  |  | O elemento do tipo -any- permite estender |
|  |  |  |  |  |  | Insira neste local o XML específico do |  |  |  |  |  |  | o documento XML com elementos não |
|  |  |  |  |  |  | modal |  |  |  |  |  |  | especificados pelo schema. |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Insira neste local - any- o XML específico |
|  |  |  |  |  |  |  |  |  |  |  |  |  | do modal (rodoviário). A especificação do |
|  |  |  |  |  |  |  |  |  |  |  |  |  | schema XML para cada modal pode ser |
|  |  |  |  |  |  |  |  |  |  |  |  |  | encontrada nos arquivos que |
|  |  |  |  |  |  |  |  |  |  |  |  |  | acompanham este pacote de liberação: |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Rodoviário - ver arquivo |
|  |  |  |  |  |  |  |  |  |  |  |  |  | CTeModalRodoviarioOS v9.99 |
|  |  |  |  |  |  |  |  |  |  |  |  |  | _ |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Onde v9.99 é a a designação genérica |
|  |  |  |  |  |  |  |  |  |  |  |  |  | para a versão do arquivo. Por exemplo, o |
|  |  |  |  |  |  |  |  |  |  |  |  |  | arquivo para o schema do modal |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Rodoviário na versão 4.00 será |
|  |  |  |  |  |  |  |  |  |  |  |  |  | denominado |
|  |  |  |  |  |  |  |  |  |  |  |  |  | "CTeModalRodoviarioOS v4.00". |
| 157 | infCteSub |  |  |  | 2 | Informações do CTe de substituição | G |  | 0 - 1 |  |  |  | _ |
| 158 | chCte |  | chCte |  | 3 | Chave de acesso do CTe a ser substituído | E | C | 1 - 1 | 44 |  | ER4 |  |
|  |  |  |  |  |  | (original) |  |  |  |  |  |  |  |
| 159 | refCTeCanc | refCTeCanc |  |  | 2 | Chave de acesso do CTe Cancelado | E | C | 0 - 1 | 44 |  | ER4 |  |
|  |  |  |  |  |  | Somente para Transporte de Valores |  |  |  |  |  |  |  |
| 160 | cobr |  |  |  | 2 | Dados da cobrança do CTe | G |  | 0 - 1 |  |  |  |  |
| 161 | fat |  |  |  | 3 | Dados da fatura | G |  | 0 - 1 |  |  |  |  |
| 162 | nFat |  |  |  | 4 | Número da fatura | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 163 | vOrig |  |  | vOrig | 4 | Valor original da fatura | E | C | 0 - 1 | 13, 2 |  | ER28 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 164 | vDesc |  |  | vDesc | 4 | Valor do desconto da fatura | E | C | 0 - 1 | 13, 2 |  | ER28 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 165 | vLiq |  |  | vLiq | 4 | Valor líquido da fatura | E | C | 0 - 1 | 13, 2 |  | ER28 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 166 | dup |  |  |  | 3 | Dados das duplicatas | G |  | 0 - n |  |  |  |  |
| 167 | nDup |  |  |  | 4 | Número da duplicata | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 168 | dVenc |  |  | dVenc | 4 | Data de vencimento da duplicata (AAAA- | E | D | 0 - 1 | 10 |  | ER11 |  |
|  |  |  |  |  |  | MM-DD) |  |  |  |  |  |  |  |
| 169 | vDup |  |  | vDup | 4 | Valor da duplicata | E | C | 0 - 1 | 13, 2 |  | ER28 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |

Página 93 / 110


<!-- página 94 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 170 | infGTVe |  | infGTVe |  | 2 | Informações das GTVe relacionadas ao | G |  | 0 - n |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  | CTe OS |  |  |  |  |  |  |  |
| 171 | chCTe |  |  |  | 3 | Chave de acesso da GTVe | E | C | 1 - 1 | 44 |  | ER4 |  |
| 172 | Comp |  |  |  | 3 | Componentes do Valor da GTVe | G |  | 1 - n |  |  |  |  |
| 173 | tpComp |  |  | tpComp | 4 | Tipo do Componente | E | N | 1 - 1 | 1 | D30 |  | 1-Custodia |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 2-Embarque |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 3-Tempo de espera |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 4-Malote |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 5-Ad Valorem |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 6-Outros |
| 174 | vComp |  |  | vComp | 4 | Valor do componente | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 175 | xComp |  |  | xComp | 4 | Nome do componente (informar apenas | E | C | 0 - 1 | 0 - 15 |  | ER36 | Exemplos: FRETE PESO, FRETE |
|  |  |  |  |  |  | para outros) |  |  |  |  |  |  | VALOR, SEC/CAT, ADEME, |
|  |  |  |  |  |  |  |  |  |  |  |  |  | AGENDAMENTO, etc |
| 176 | infCteComp |  |  |  | 1 | Detalhamento do CTe complementado | CG |  | 1 - 10 |  |  |  |  |
| 177 | chCTe |  |  |  | 2 | Chave do CTe complementado | E | C | 1 - 1 | 44 |  | ER4 |  |
| 178 | autXML | autXML |  |  | 1 | Autorizados para download do XML do | G |  | 0 - 10 |  |  |  | Informar CNPJ ou CPF. Preencher os |
|  |  |  |  |  |  | DF-e |  |  |  |  |  |  | zeros não significativos. |
| 179 | CNPJ |  |  |  | 2 | CNPJ do autorizado | CE | C | 1 - 1 | 14 |  | ER5 | Informar zeros não significativos |
| 180 | CPF |  |  |  | 2 | CPF do autorizado | CE | C | 1 - 1 | 11 |  | ER9 | Informar zeros não significativos |
| 181 | infRespTec | infRespTec |  |  | 1 | Informações do Responsável Técnico | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  |  | pela emissão do DF-e |  |  |  |  |  |  |  |
| 182 | CNPJ |  | CNPJ |  | 2 | CNPJ da pessoa jurídica responsável | E | C | 1 - 1 | 14 |  | ER5 | Informar o CNPJ da pessoa jurídica |
|  |  |  |  |  |  | técnica pelo sistema utilizado na emissão |  |  |  |  |  |  | desenvolvedora do sistema utilizado na |
|  |  |  |  |  |  | do documento fiscal eletrônico |  |  |  |  |  |  | emissão do documento fiscal eletrônico. |
| 183 | xContato |  | xContato |  | 2 | Nome da pessoa a ser contatada | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar o nome da pessoa a ser |
|  |  |  |  |  |  |  |  |  |  |  |  |  | contatada na empresa desenvolvedora do |
|  |  |  |  |  |  |  |  |  |  |  |  |  | sistema utilizado na emissão do |
|  |  |  |  |  |  |  |  |  |  |  |  |  | documento fiscal eletrônico. No caso de |
|  |  |  |  |  |  |  |  |  |  |  |  |  | pessoa física, informar o respectivo nome. |
| 184 | email |  |  |  | 2 | Email da pessoa jurídica a ser contatada | E | C | 1 - 1 | 1 - 60 |  | ER52 |  |
| 185 | fone |  | fone |  | 2 | Telefone da pessoa jurídica a ser | E | C | 1 - 1 | 7 - 12 |  | ER50 | Preencher com o Código DDD + número |
|  |  |  |  |  |  | contatada |  |  |  |  |  |  | do telefone. |
| # | --- x --- |  |  |  | 0 | Sequência XML | - | - | 0 - 1 |  |  |  |  |
| 187 | idCSRT |  | idCSRT |  | 2 | Identificador do código de segurança do | ES | C | 1 - 1 | 3 |  | ER35 | Identificador do CSRT utilizado para |
|  |  |  |  |  |  | responsável técnico |  |  |  |  |  |  | geração do hash |
| 188 | hashCSRT |  | hashCSRT |  | 2 | Hash do token do código de segurança do | ES | C | 1 - 1 | 20 |  |  | O hashCSRT é o resultado das funções |
|  |  |  |  |  |  | responsável técnico |  |  |  |  |  |  | SHA-1 e base64 do token CSRT fornecido |
|  |  |  |  |  |  |  |  |  |  |  |  |  | pelo fisco + chave de acesso do DF-e. |

Página 94 / 110


<!-- página 95 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  | (Implementação em futura NT) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  | Observação: 28 caracteres são |
|  |  |  |  |  |  |  |  |  |  |  | representados no schema como 20 bytes |
|  |  |  |  |  |  |  |  |  |  |  | do tipo base64Binary |
| 189 | infCTeSupl |  | 0 | Informações suplementares do CTe | G |  | 0 - 1 |  |  |  |  |
| 190 | qrCodCTe | qrCodCTe | 1 | Texto com o QR-Code impresso no | E | C | 1 - 1 | 50 - 1000 |  | ER70 |  |
|  |  |  |  | DACTE |  |  |  |  |  |  |  |
| 191 |  |  | 0 | ds:Signature | E | C | 1 - 1 |  |  |  |  |

5.1 Leiaute do Modal Rodoviário OS

| # | Campo |  |  |  | Nível | Descrição | Ele | Tipo | Ocorr. | Tamanho | Domínio | Exp.Reg. | Observações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | rodoOS |  |  |  | 0 | Informações do modal Rodoviário | G |  | 1 - 1 |  |  |  |  |
| 2 | TAF | TAF |  |  | 1 | Termo de Autorização de Fretamento – | CE | C | 1 - 1 | 12 |  | ER54 | Registro obrigatório do emitente do CTe |
|  |  |  |  |  |  | TAF |  |  |  |  |  |  | OS junto à ANTT, de acordo com a |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Resolução ANTT nº 4.777/2015 |
| 3 | NroRegEstadual | NroRegEstadual |  |  | 1 | Número do Registro Estadual | CE | C | 1 - 1 | 25 |  | ER72 | Registro obrigatório do emitente do CTe |
|  |  |  |  |  |  |  |  |  |  |  |  |  | OS junto à Agência Reguladora Estadual. |
| 4 | veic |  |  |  | 1 | Dados do Veículo | G |  | 0 - 1 |  |  |  |  |
| 5 | placa |  |  |  | 2 | Placa do veículo | E | C | 1 - 1 | 4 |  | ER40 |  |
| 6 | RENAVAM |  |  |  | 2 | RENAVAM do veículo | E | C | 0 - 1 | 9 - 11 |  | ER36 |  |
| 7 | prop |  | prop |  | 2 | Proprietário ou possuidor do Veículo. | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  |  | Só preenchido quando o veículo não |  |  |  |  |  |  |  |
|  |  |  |  |  |  | pertencer à empresa emitente do CTe OS |  |  |  |  |  |  |  |
| 8 | CPF |  |  |  | 3 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| 9 | CNPJ |  |  |  | 3 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Informar os zeros não significativos. |
| 10 | TAF |  |  | TAF | 3 | Termo de Autorização de Fretamento – | CE | C | 1 - 1 | 12 |  | ER54 | De acordo com a Resolução ANTT nº |
|  |  |  |  |  |  | TAF |  |  |  |  |  |  | 4.777/2015 |
| 11 | NroRegEstadual |  |  | NroRegEstadual | 3 | Número do Registro Estadual | CE | C | 1 - 1 | 25 |  | ER72 | Registro obrigatório do emitente do CTe |
|  |  |  |  |  |  |  |  |  |  |  |  |  | OS junto à Agência Reguladora Estadual |
| 12 | xNome |  |  |  | 3 | Razão Social ou Nome do proprietário | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| # | --- x --- |  |  |  | 3 | Sequência XML | - | - | 0 - 1 |  |  |  |  |
| 14 | IE |  |  |  | 3 | Inscrição Estadual | ES | C | 1 - 1 | 14 |  | ER30 |  |
| 15 | UF |  |  |  | 3 | UF | ES | C | 1 - 1 | 2 | D11 |  |  |
| 16 | tpProp |  |  | tpProp | 3 | Tipo Proprietário ou possuidor | E | N | 1 - 1 | 1 | D47 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 0-TAC – Agregado; |

Página 95 / 110


<!-- página 96 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  |  | 1-TAC Independente; ou |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  | 2 – Outros. |
| 17 | UF |  |  | 2 | UF em que veículo está licenciado | E | C | 0 - 1 | 2 | D11 |  | Sigla da UF de licenciamento do veículo. |
| 18 | infFretamento | infFretamento |  | 1 | Dados do fretamento (apenas para | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  | Transporte de Pessoas) |  |  |  |  |  |  |  |
| 19 | tpFretamento |  | tpFretamento | 2 | Tipo Fretamento | E | N | 1 - 1 | 1 | D1 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 1 - Eventual |
|  |  |  |  |  |  |  |  |  |  |  |  | 2 - Continuo |
| 20 | dhViagem |  | dhViagem | 2 | Data e hora da viagem (Apenas para | E | C | 0 - 1 | 21 |  | ER1 | Formato AAAA-MM-DDTHH:MM:DD TZD |
|  |  |  |  |  | fretamento eventual) |  |  |  |  |  |  |  |

5.2 Expressões Regulares e Valores de Domínio do Modelo 67

| Expressões Regulares |  |
| --- | --- |
| ER1 | (((20(([02468][048])\|([13579][26]))-02-29))\|(20[0-9][0-9])-((((0[1-9])\|(1[0-2]))-((0[1-9])\|(1\d)\|(2[0-8])))\|((((0[13578])\|(1[02]))-31)\|(((0[1,3-9])\|(1[0-2]))- |
|  | (29\|30)))))T(20\|21\|22\|23\|[0-1]\d):[0-5]\d:[0-5]\d([\-,\+](0[0-9]\|10\|11):00\|([\+](12):00)) |
| ER2 | [0-9]{2} |
| ER3 | [0-9]{7} |
| ER4 | [0-9]{44} |
| ER5 | [0-9]{14} |
| ER6 | [0-9]{6,14} |
| ER7 | [0-9]{3,14} |
| ER8 | [0-9]{0}\|[0-9]{14} |
| ER9 | [0-9]{11} |
| ER10 | [0-9]{3,11} |
| ER11 | (((20(([02468][048])\|([13579][26]))-02-29))\|(20[0-9][0-9])-((((0[1-9])\|(1[0-2]))-((0[1-9])\|(1\d)\|(2[0-8])))\|((((0[13578])\|(1[02]))-31)\|(((0[1,3-9])\|(1[0-2]))-(29\|30))))) |
| ER12 | 0\|0\.[0-9]{2}\|[1-9]{1}[0-9]{0,2}(\.[0-9]{2})? |
| ER13 | 0\|0\.[0-9]{3}\|[1-9]{1}[0-9]{0,2}(\.[0-9]{3})? |
| ER14 | [0-9]{1,3}(\.[0-9]{2,3})? |
| ER15 | 0\.[0-9]{1}[1-9]{1}\|0\.[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,2}(\.[0-9]{2})? |
| ER16 | 0\|0\.[0-9]{3}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{3})? |
| ER17 | 0\.[1-9]{1}[0-9]{2}\|0\.[0-9]{2}[1-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{3})? |
| ER18 | 0\|0\.[0-9]{4}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{4})? |
| ER19 | 0\.[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}\|0\.[0-9]{2}[1-9]{1}[0-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{2}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{4})? |
| ER20 | 0\.[1-9]{1}[0-9]{5}\|0\.[0-9]{1}[1-9]{1}[0-9]{4}\|0\.[0-9]{2}[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}[0-9]{2}\|0\.[0-9]{4}[1-9]{1}[0-9]{1}\|0\.[0-9]{5}[1-9]{1}\|[1-9]{1}[0-9]{0,8}(\.[0- |
|  | 9]{6})? |
| ER21 | 0\|0\.[0-9]{4}\|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})? |

Página 96 / 110


<!-- página 97 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| ER22 | 0\.[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}\|0\.[0-9]{2}[1-9]{1}[0-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{2}\|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})? |
| --- | --- |
| ER23 | 0\|0\.[0-9]{3}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{3})? |
| ER24 | 0\.[1-9]{1}[0-9]{2}\|0\.[0-9]{2}[1-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{3})? |
| ER25 | 0\|0\.[0-9]{4}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{4})? |
| ER26 | 0\.[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}\|0\.[0-9]{2}[1-9]{1}[0-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{2}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{4})? |
| ER27 | 0\|0\.[0-9]{2}\|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})? |
| ER28 | 0\.[0-9]{1}[1-9]{1}\|0\.[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})? |
| ER29 | [0-9]{2,14} |
| ER30 | [0-9]{0,14}\|ISENTO |
| ER31 | [0-9]{1,4} |
| ER32 | [1-9]{1}[0-9]{0,8} |
| ER33 | [0-9]{15} |
| ER34 | 0\|[1-9]{1}[0-9]{0,2} |
| ER35 | [0-9]{3} |
| ER36 | [!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}\|[!-ÿ]{1} |
| ER37 | [0-9]\.[0-9]{6}\|[1-8][0-9]\.[0-9]{6}\|90\.[0-9]{6}\|-[0-9]\.[0-9]{6}\|-[1-8][0-9]\.[0-9]{6}\|-90\.[0-9]{6} |
| ER38 | [0-9]\.[0-9]{6}\|[1-9][0-9]\.[0-9]{6}\|1[0-7][0-9]\.[0-9]{6}\|180\.[0-9]{6}\|-[0-9]\.[0-9]{6}\|-[1-9][0-9]\.[0-9]{6}\|-1[0-7][0-9]\.[0-9]{6}\|-180\.[0-9]{6} |
| ER39 | (([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]) |
| ER40 | [A-Z]{2,3}[0-9]{4}\|[A-Z]{3,4}[0-9]{3}\|[A-Z0-9]{7} |
| ER41 | [0-9]{8} |
| ER42 | [0-9]{1} |
| ER43 | [0-9]{8,9} |
| ER44 | [0-9]{8}\|ISENTO |
| ER45 | CTe[0-9]{44} |
| ER46 | ((HTTPS?\|https?)://.*\?chCTe=[0-9]{44}&amp;amp;tpAmb=[1-2](&amp;amp;sign=[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}\|[!-ÿ]{1})?) |
| ER47 | [1-9]{1}[0-9]{1,8} |
| ER48 | 3\.(0[0-9]\|[1-9][0-9]) |
| ER49 | [A-Z0-9]+ |
| ER50 | [0-9]{7,12} |
| ER51 | [123567][0-9]([0-9][1-9]\|[1-9][0-9]) |
| ER52 | [^@]+@[^\.]+\..+ |
| ER53 | [0-9]{1,15} |
| ER54 | [0-9]{12} |
| ER55 | (([0-1][0-9])\|([2][0-3])):([0-5][0-9]):([0-5][0-9]) |
| ER56 | 4\.00 |
| ER57 | [0-9]{25} |

Domínio

Página 97 / 110


<!-- página 98 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| D1 | 1, 2 |
| --- | --- |
| D2 | 11, 12, 13, 14, 15, 16, 17, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 35, 41, 42, 43, 50, 51, 52, 53 |
| D3 | 11, 12, 13, 14, 15, 16, 17, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 35, 41, 42, 43, 50, 51, 52, 53, 90, 91, 93, 94, 95, 96 |
| D4 | 67 |
| D5 | 64 |
| D6 | 57, 67 |
| D7 | 57 |
| D8 | 01, 04 |
| D9 | 1, 2, 3, 4, 5, 6, 7 |
| D10 | 1, 2, 3, 4 |
| D11 | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PE, PI, PR, RJ, RN, RO, RR, RS, SC, SE, SP, TO, EX |
| D12 | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PE, PI, PR, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| D13 | 01, 06 |
| D14 | 4 |
| D15 | 1, 2, 7, 8 |
| D16 | 9 |
| D17 | 1, 2, 9 |
| D18 | 0, 1 |
| D19 | 1, 3, 4, 5, 7, 8 |
| D20 | 1 |
| D21 | 0, 1, 2, 3, 4 |
| D22 | 0, 1, 2, 3 |
| D23 | 0 |
| D24 | 1, 2, 3 |
| D25 | 00, 01, 02, 03, 04, 05 |
| D26 | 00, 10, 59, 65, 99 |
| D27 | 1, 5, 7, 8 |
| D28 | 6, 7, 8 |
| D29 | 4, 5 |
| D30 | 1, 2, 3, 4, 5, 6 |
| D31 | 00 |
| D32 | 20 |
| D33 | 40, 41, 51 |
| D34 | 60 |
| D35 | 90 |
| D36 | 01 |
| D37 | 101, 102, 103, 104, 105, 106, 107, 108, 201, 302, 303, 304, 305, 401, 402, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413, 414, 415, |
|  | 416, 417, 418, 419, 420, 421, 422, 423, 501, 502, 503, 504, 505, 506, 507, 508, 509, 601, 602, 603, 604, 605, 701, 702, 703, 704, 705, 706, |

Página 98 / 110


<!-- página 99 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  | 707, 708, 709, 710, 711, 712, 713, 716, 717, 718, 719, 720, 721, 722, 801, 802, 901, 902, 903, 1001, 1002, 1003, 1004, 1005, 1006, 1007, 100 |
| --- | --- |
|  | 8, 1009, 1010, 1101, 1102, 1103, 1104, 1201, 1202, 1203, 1204, 1205, 1206, 1207, 1208, 1209, 1210, 1211, 1212, 1213, 1214, 1215, 1216, 1217, |
|  | 1302, 1303, 1304, 1305, 1401, 1402, 1403, 1404, 1405, 1406, 1407, 1408, 1409, 1410, 1411, 1412, 1413, 1501, 1502, 1503, 1504, 1505, 1506, 1 |
|  | 507, 1508, 1509, 1510, 1511, 1512, 1513, 1514, 1515, 1516, 1517, 1518, 1601, 1701, 1702, 1703, 1704, 1705, 1706, 1708, 1709, 1710, 1711, 171 |
|  | 2, 1713, 1714, 1715, 1716, 1717, 1718, 1719, 1720, 1721, 1722, 1723, 1724, 1801, 1901, 2001, 2002, 2003, 2101, 2201, 2301, 2401, 2501, 2502, |
|  | 2503, 2504, 2601, 2701, 2801, 2901, 3001, 3101, 3201, 3301, 3401, 3501, 3601, 3701, 3801, 3901, 4001 |
| D38 | 07, 08, 09, 10, 11, 12, 13 |
| D39 | 0, 1, 3 |
| D40 | 01, 1B, 02, 2D, 2E, 04, 06, 07, 08, 8B, 09, 10, 11, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 55 |
| D41 | 01, 02, 03, 04 |
| D42 | 01, 02, 03, 04, 05, 06 |
| D43 | 0, 3 |
| D44 | 0, 1, 2 |

Página 99 / 110


<!-- página 100 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

6 Leiaute da GTVe (Modelo 64)

Legendas coluna Ele (Elemento): A – Atributo, E – Elemento, G – Grupo, ES – Elemento da Sequência, CE – Choice Element (escolha entre elementos), CG – Choice Group (Escolha entre grupos).  Legendas coluna Tipo: N – Numérico, C – Caracteres, D – Data  ERXX – Expressão Regular (ver tabela de expressões regulares)  DXX – Valores de Domínio (ver tabela de valores de domínio)  Ocorr: 0 - 1 (opcional sem repetição), 1 – 1 (obrigatório sem repetição), 0 – n (opcional com múltiplas ocorrências), 1 – n (obrigatório com múltiplas ocorrências).

| # | Campo |  |  | Nível | Descrição | Ele | Tipo | Ocorr. | Tamanho | Domínio | Exp.Reg. | Observações |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | versao |  |  | 0 | Versão do leiaute | A | C | 1 - 1 |  |  | ER56 |  |
| 2 | infCte |  |  | 0 | Informações do CTe do tipo GTVe | G |  | 1 - 1 |  |  |  |  |
| 3 | versao |  |  | 1 | Versão do leiaute | A | C | 1 - 1 |  |  | ER56 | Ex: "4.00" |
| 4 | Id | Id |  | 1 | Identificador da tag a ser assinada | A | C | 1 - 1 | 47 |  | ER45 | Informar a chave de acesso da GTVe e |
|  |  |  |  |  |  |  |  |  |  |  |  | precedida do literal "CTe" |
| 5 | ide |  |  | 1 | Identificação da GTVe | G |  | 1 - 1 |  |  |  |  |
| 6 | cUF |  |  | 2 | Código da UF do emitente da GTVe. | E | N | 1 - 1 | 2 | D2 |  | Utilizar a Tabela do IBGE. |
| 7 | cCT |  | cCT | 2 | Código numérico que compõe a Chave de | E | C | 1 - 1 | 8 |  | ER41 | Número aleatório gerado pelo emitente |
|  |  |  |  |  | Acesso. |  |  |  |  |  |  | para cada CTe, com o objetivo de evitar |
|  |  |  |  |  |  |  |  |  |  |  |  | acessos indevidos ao documento. |
| 8 | CFOP |  |  | 2 | Código Fiscal de Operações e Prestações | E | C | 1 - 1 | 4 |  | ER51 |  |
| 9 | natOp |  |  | 2 | Natureza da Operação | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 10 | mod |  | mod | 2 | Modelo do documento fiscal | E | N | 1 - 1 | 2 | D5 |  | Utilizar o código 64 para identificação do |
|  |  |  |  |  |  |  |  |  |  |  |  | CTe Guia de Transporte de Valores |
| 11 | serie |  |  | 2 | Série da GTVe | E | C | 1 - 1 | 1 - 3 |  | ER34 | Preencher com "0" no caso de série única |
| 12 | nCT |  |  | 2 | Número da GTVe | E | C | 1 - 1 | 1 - 9 |  | ER32 |  |
| 13 | dhEmi |  |  | 2 | Data e hora de emissão da GTVe | E | C | 1 - 1 | 21 |  | ER1 | Formato AAAA-MM-DDTHH:MM:DD TZD |
| 14 | tpImp |  | tpImp | 2 | Formato de impressão do DACTE | E | N | 1 - 1 | 1 | D1 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 1 - Retrato; |
|  |  |  |  |  |  |  |  |  |  |  |  | 2 - Paisagem. |
| 15 | tpEmis |  | tpEmis | 2 | Forma de emissão da GTVe | E | N | 1 - 1 | 1 | D15 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 1 - Normal; |
|  |  |  |  |  |  |  |  |  |  |  |  | 2- Contingência offline |
|  |  |  |  |  |  |  |  |  |  |  |  | 7 - Autorização pela SVC-RS; |
|  |  |  |  |  |  |  |  |  |  |  |  | 8 - Autorização pela SVC-SP |

Página 100 / 110


<!-- página 101 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 16 | cDV | cDV |  | 2 | Digito Verificador da chave de acesso da | E | C | 1 - 1 | 1 |  | ER42 | Informar o dígito de controle da chave de |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  | GTVe |  |  |  |  |  |  | acesso do CTe, que deve ser calculado |
|  |  |  |  |  |  |  |  |  |  |  |  | com a aplicação do algoritmo módulo 11 |
|  |  |  |  |  |  |  |  |  |  |  |  | (base 2,9) da chave de acesso. |
| 17 | tpAmb | tpAmb |  | 2 | Tipo do Ambiente | E | N | 1 - 1 | 1 | D1 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 1 - Produção; |
|  |  |  |  |  |  |  |  |  |  |  |  | 2 - Homologação |
| 18 | tpCTe | tpCTe |  | 2 | Tipo da GTVe | E | N | 1 - 1 | 1 | D14 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 4 - GTVe |
| 19 | verProc | verProc |  | 2 | Versão do processo de emissão | E | C | 1 - 1 | 1 - 20 |  | ER36 | Informar a versão do aplicativo emissor de |
|  |  |  |  |  |  |  |  |  |  |  |  | CTe. |
| 20 | cMunEnv | cMunEnv |  | 2 | Código do Município de envio da GTVe | E | C | 1 - 1 | 7 |  | ER3 | Utilizar a tabela do IBGE. Informar |
|  |  |  |  |  | (de onde o documento foi transmitido) |  |  |  |  |  |  | 9999999 para as operações com o |
|  |  |  |  |  |  |  |  |  |  |  |  | exterior. |
| 21 | xMunEnv | xMunEnv |  | 2 | Nome do Município de envio da GTVe (de | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar PAIS/Município para as |
|  |  |  |  |  | onde o documento foi transmitido) |  |  |  |  |  |  | operações com o exterior. |
| 22 | UFEnv | UFEnv |  | 2 | Sigla da UF de envio da GTVe (de onde o | E | C | 1 - 1 | 2 | D11 |  | Informar 'EX' para operações com o |
|  |  |  |  |  | documento foi transmitido) |  |  |  |  |  |  | exterior. |
| 23 | modal | modal |  | 2 | Modal da GTVe | E | N | 1 - 1 | 2 | D13 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 01-Rodoviário |
|  |  |  |  |  |  |  |  |  |  |  |  | 06-Multimodal |
| 24 | tpServ | tpServ |  | 2 | Tipo do Serviço | E | N | 1 - 1 | 1 | D16 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 9 - GTV |
| 25 | indIEToma | indIEToma |  | 2 | Indicador da IE do tomador: | E | N | 1 - 1 | 1 | D17 |  | Aplica-se ao tomador que for indicado no |
|  |  |  |  |  | 1 – Contribuinte ICMS; |  |  |  |  |  |  | toma3 ou toma4 |
|  |  |  |  |  | 2 – Contribuinte isento de inscrição; |  |  |  |  |  |  |  |
|  |  |  |  |  | 9 – Não Contribuinte |  |  |  |  |  |  |  |
| 26 | dhSaidaOrig |  |  | 2 | Data e hora de saída da origem | E | C | 1 - 1 | 21 |  | ER1 | Formato AAAA-MM-DDTHH:MM:DD TZD |
| 27 | dhChegadaDest |  |  | 2 | Data e hora de chegada no destino | E | C | 1 - 1 | 21 |  | ER1 | Formato AAAA-MM-DDTHH:MM:DD TZD |
| 28 | toma | toma |  | 2 | Indicador do "papel" do tomador do | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  |  | serviço no GTVe |  |  |  |  |  |  |  |
| 29 | toma |  | toma | 3 | Tomador do Serviço | E | N | 1 - 1 | 1 | D18 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 0-Remetente; |
|  |  |  |  |  |  |  |  |  |  |  |  | 1-Destinatário |
| 30 | tomaTerceiro | tomaTerceiro |  | 2 | Indicador do "papel" do tomador do | CG |  | 1 - 1 |  |  |  |  |
|  |  |  |  |  | serviço no CTV-e |  |  |  |  |  |  |  |
| 31 | toma |  | toma | 3 | Tomador do Serviço | E | N | 1 - 1 | 1 | D14 |  | Preencher com: |
|  |  |  |  |  |  |  |  |  |  |  |  | 4 - Outros |

Página 101 / 110


<!-- página 102 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  |  |  |  | Obs: Informar os dados cadastrais do |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | tomador do serviço |
| 32 | CNPJ |  |  | CNPJ |  | 3 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Em caso de empresa não estabelecida no |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | Brasil, será informado o CNPJ com zeros. |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | Informar os zeros não significativos. |
| 33 | CPF |  |  |  |  | 3 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| 34 | IE |  |  | IE |  | 3 | Inscrição Estadual | E | C | 0 - 1 | 14 |  | ER30 | Informar a IE do tomador ou ISENTO se |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | tomador é contribuinte do ICMS isento de |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | inscrição no cadastro de contribuintes do |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | ICMS. Caso o tomador não seja |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | contribuinte do ICMS não informar o |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | conteúdo. |
| 35 | xNome |  |  |  |  | 3 | Razão Social ou Nome | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 36 | xFant |  |  |  |  | 3 | Nome Fantasia | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 37 | fone |  |  |  |  | 3 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 38 | enderToma |  |  |  |  | 3 | Dados do endereço | G |  | 1 - 1 |  |  |  |  |
| 39 | xLgr |  |  |  |  | 4 | Logradouro | E | C | 1 - 1 | 2 - 255 |  | ER36 |  |
| 40 | nro |  |  |  |  | 4 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 41 | xCpl |  |  |  |  | 4 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 42 | xBairro |  |  |  |  | 4 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 43 | cMun |  |  |  | cMun | 4 | Código do município (utilizar a tabela do | E | C | 1 - 1 | 7 |  | ER3 | Informar 9999999 para operações com o |
|  |  |  |  |  |  |  | IBGE) |  |  |  |  |  |  | exterior. |
| 44 | xMun |  |  |  | xMun | 4 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar EXTERIOR para operações com |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | o exterior. |
| 45 | CEP |  |  |  |  | 4 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar os zeros não significativos |
| 46 | UF |  |  |  | UF | 4 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | exterior. |
| 47 | cPais |  |  |  |  | 4 | Código do país | E | C | 0 - 1 | 1 - 4 |  | ER31 | Utilizar a tabela do BACEN |
| 48 | xPais |  |  |  |  | 4 | Nome do país | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 49 | email |  |  |  |  | 3 | Endereço de email | E | C | 0 - 1 | 1 - 60 |  | ER52 |  |
| # | --- x --- |  |  |  |  | 2 | Sequência XML | - | - | 0 - 1 |  |  |  |  |
| 51 | dhCont |  | dhCont |  |  | 2 | Data e Hora da entrada em contingência | ES | C | 1 - 1 | 21 |  | ER1 | Informar a data e hora no formato AAAA- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | MM-DDTHH:MM:SS |
| 52 | xJust |  |  |  |  | 2 | Justificativa da entrada em contingência | ES | C | 1 - 1 | 15 - 256 |  | ER36 |  |
| 53 | compl | compl |  |  |  | 1 | Dados complementares da GTVe para | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  |  |  | fins operacionais ou comerciais |  |  |  |  |  |  |  |
| 54 | xCaracAd |  | xCaracAd |  |  | 2 | Característica adicional do transporte | E | C | 0 - 1 | 1 - 15 |  | ER36 | Texto livre: |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | REENTREGA; DEVOLUÇÃO; |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  | REFATURAMENTO; etc |

Página 102 / 110


<!-- página 103 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 55 | xCaracSer |  | xCaracSer |  | 2 | Característica adicional do serviço | E | C | 0 - 1 | 1 - 30 |  | ER36 | Texto livre: |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  | ENTREGA EXPRESSA; LOGÍSTICA |
|  |  |  |  |  |  |  |  |  |  |  |  |  | REVERSA; CONVENCIONAL; |
|  |  |  |  |  |  |  |  |  |  |  |  |  | EMERGENCIAL; etc |
| 56 | xEmi |  |  |  | 2 | Funcionário emissor da GTVe | E | C | 0 - 1 | 1 - 20 |  | ER36 |  |
| 57 | xObs |  |  |  | 2 | Observações Gerais | E | C | 0 - 1 | 1 - 2000 |  | ER36 |  |
| 58 | ObsCont |  | ObsCont |  | 2 | Campo de uso livre do contribuinte | G |  | 0 - 10 |  |  |  | Informar o nome do campo no atributo |
|  |  |  |  |  |  |  |  |  |  |  |  |  | xCampo e o conteúdo do campo no |
|  |  |  |  |  |  |  |  |  |  |  |  |  | XTexto |
| 59 | xCampo |  |  |  | 3 | Identificação do campo | A | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 60 | xTexto |  |  |  | 3 | Conteúdo do campo | E | C | 1 - 1 | 1 - 160 |  | ER36 |  |
| 61 | ObsFisco |  | ObsFisco |  | 2 | Campo de uso livre do contribuinte | G |  | 0 - 10 |  |  |  | Informar o nome do campo no atributo |
|  |  |  |  |  |  |  |  |  |  |  |  |  | xCampo e o conteúdo do campo no |
|  |  |  |  |  |  |  |  |  |  |  |  |  | XTexto |
| 62 | xCampo |  |  |  | 3 | Identificação do campo | A | C | 1 - 1 | 1 - 20 |  | ER36 |  |
| 63 | xTexto |  |  |  | 3 | Conteúdo do campo | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 64 | emit |  |  |  | 1 | Identificação do Emitente da GTVe | G |  | 1 - 1 |  |  |  |  |
| 65 | CNPJ |  |  |  | 2 | CNPJ do emitente | E | C | 1 - 1 | 14 |  | ER5 | Informar zeros não significativos |
| 66 | IE |  |  |  | 2 | Inscrição Estadual do Emitente | E | C | 1 - 1 | 14 |  | ER29 |  |
| 67 | IEST |  |  |  | 2 | Inscrição Estadual do Substituto Tributário | E | C | 0 - 1 | 14 |  | ER29 |  |
| 68 | xNome |  |  |  | 2 | Razão social ou Nome do emitente | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 69 | xFant |  |  |  | 2 | Nome fantasia | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 70 | enderEmit |  |  |  | 2 | Endereço do emitente | G |  | 1 - 1 |  |  |  |  |
| 71 | xLgr |  |  |  | 3 | Logradouro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 72 | nro |  |  |  | 3 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 73 | xCpl |  |  |  | 3 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 74 | xBairro |  |  |  | 3 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 75 | cMun |  |  | cMun | 3 | Código do município (utilizar a tabela do | E | C | 1 - 1 | 7 |  | ER3 |  |
|  |  |  |  |  |  | IBGE) |  |  |  |  |  |  |  |
| 76 | xMun |  |  |  | 3 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 77 | CEP |  |  |  | 3 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar zeros não significativos |
| 78 | UF |  |  |  | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D12 |  |  |
| 79 | fone |  |  |  | 3 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 80 | rem | rem |  |  | 1 | Informações do Remetente | G |  | 1 - 1 |  |  |  | Poderá não ser informado para os CTe |
|  |  |  |  |  |  |  |  |  |  |  |  |  | de redespacho intermediário e serviço |
|  |  |  |  |  |  |  |  |  |  |  |  |  | vinculado a multimodal. Nos demais |
|  |  |  |  |  |  |  |  |  |  |  |  |  | casos deverá sempre ser informado. |

Página 103 / 110


<!-- página 104 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 81 | CNPJ |  | CNPJ |  | 2 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Em caso de empresa não estabelecida no |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Brasil, será informado o CNPJ com zeros. |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Informar os zeros não significativos. |
| 82 | CPF |  |  |  | 2 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| 83 | IE |  | IE |  | 2 | Inscrição Estadual | E | C | 0 - 1 | 14 |  | ER30 | Informar a IE do remetente ou ISENTO se |
|  |  |  |  |  |  |  |  |  |  |  |  |  | remetente é contribuinte do ICMS isento |
|  |  |  |  |  |  |  |  |  |  |  |  |  | de inscrição no cadastro de contribuintes |
|  |  |  |  |  |  |  |  |  |  |  |  |  | do ICMS. Caso o remetente não seja |
|  |  |  |  |  |  |  |  |  |  |  |  |  | contribuinte do ICMS não informar a tag. |
| 84 | xNome |  |  |  | 2 | Razão social ou nome do remetente | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 85 | xFant |  |  |  | 2 | Nome fantasia | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 86 | fone |  |  |  | 2 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 87 | enderReme |  |  |  | 2 | Dados do endereço | G |  | 1 - 1 |  |  |  |  |
| 88 | xLgr |  |  |  | 3 | Logradouro | E | C | 1 - 1 | 2 - 255 |  | ER36 |  |
| 89 | nro |  |  |  | 3 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 90 | xCpl |  |  |  | 3 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 91 | xBairro |  |  |  | 3 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 92 | cMun |  |  | cMun | 3 | Código do município (utilizar a tabela do | E | C | 1 - 1 | 7 |  | ER3 | Informar 9999999 para operações com o |
|  |  |  |  |  |  | IBGE) |  |  |  |  |  |  | exterior. |
| 93 | xMun |  |  | xMun | 3 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar EXTERIOR para operações com |
|  |  |  |  |  |  |  |  |  |  |  |  |  | o exterior. |
| 94 | CEP |  |  |  | 3 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar os zeros não significativos |
| 95 | UF |  |  | UF | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o |
|  |  |  |  |  |  |  |  |  |  |  |  |  | exterior. |
| 96 | cPais |  |  |  | 3 | Código do país | E | C | 0 - 1 | 1 - 4 |  | ER31 | Utilizar a tabela do BACEN |
| 97 | xPais |  |  |  | 3 | Nome do país | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 98 | email |  |  |  | 2 | Endereço de email | E | C | 0 - 1 | 1 - 60 |  | ER52 |  |
| 99 | dest | dest |  |  | 1 | Informações do Destinatário | G |  | 1 - 1 |  |  |  | Poderá não ser informado para os CTe |
|  |  |  |  |  |  |  |  |  |  |  |  |  | de redespacho intermediário e serviço |
|  |  |  |  |  |  |  |  |  |  |  |  |  | vinculado a multimodal. Nos demais |
|  |  |  |  |  |  |  |  |  |  |  |  |  | casos deverá sempre ser informado. |
| 100 | CNPJ |  | CNPJ |  | 2 | Número do CNPJ | CE | C | 1 - 1 | 14 |  | ER8 | Em caso de empresa não estabelecida no |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Brasil, será informado o CNPJ com zeros. |
|  |  |  |  |  |  |  |  |  |  |  |  |  | Informar os zeros não significativos. |
| 101 | CPF |  |  |  | 2 | Número do CPF | CE | C | 1 - 1 | 11 |  | ER9 | Informar os zeros não significativos. |
| 102 | IE |  | IE |  | 2 | Inscrição Estadual | E | C | 0 - 1 | 14 |  | ER30 | Informar a IE do destinatário ou ISENTO |
|  |  |  |  |  |  |  |  |  |  |  |  |  | se destinatário é contribuinte do ICMS |
|  |  |  |  |  |  |  |  |  |  |  |  |  | isento de inscrição no cadastro de |
|  |  |  |  |  |  |  |  |  |  |  |  |  | contribuintes do ICMS. Caso o |

Página 104 / 110


<!-- página 105 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  |  |  | destinatário não seja contribuinte do ICMS |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  | não informar o conteúdo. |
| 103 | xNome |  |  |  | 2 | Razão Social ou Nome do destinatário | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 104 | fone |  |  |  | 2 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 105 | ISUF |  | ISUF |  | 2 | Inscrição na SUFRAMA | E | C | 0 - 1 | 8 - 9 |  | ER43 | (Obrigatório nas operações com as áreas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | com benefícios de incentivos fiscais sob |
|  |  |  |  |  |  |  |  |  |  |  |  |  | controle da SUFRAMA) |
| 106 | enderDest |  |  |  | 2 | Dados do endereço | G |  | 1 - 1 |  |  |  |  |
| 107 | xLgr |  |  |  | 3 | Logradouro | E | C | 1 - 1 | 2 - 255 |  | ER36 |  |
| 108 | nro |  |  |  | 3 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 109 | xCpl |  |  |  | 3 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 110 | xBairro |  |  |  | 3 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 111 | cMun |  |  | cMun | 3 | Código do município (utilizar a tabela do | E | C | 1 - 1 | 7 |  | ER3 | Informar 9999999 para operações com o |
|  |  |  |  |  |  | IBGE) |  |  |  |  |  |  | exterior. |
| 112 | xMun |  |  | xMun | 3 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar EXTERIOR para operações com |
|  |  |  |  |  |  |  |  |  |  |  |  |  | o exterior. |
| 113 | CEP |  |  |  | 3 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar os zeros não significativos |
| 114 | UF |  |  | UF | 3 | Sigla da UF | E | C | 1 - 1 | 2 | D11 |  | Informar EX para operações com o |
|  |  |  |  |  |  |  |  |  |  |  |  |  | exterior. |
| 115 | cPais |  |  |  | 3 | Código do país | E | C | 0 - 1 | 1 - 4 |  | ER31 | Utilizar a tabela do BACEN |
| 116 | xPais |  |  |  | 3 | Nome do país | E | C | 0 - 1 | 2 - 60 |  | ER36 |  |
| 117 | email |  |  |  | 2 | Endereço de email | E | C | 0 - 1 | 1 - 60 |  | ER52 |  |
| 118 | origem | origem |  |  | 1 | Informações do endereço da origem do | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  |  | serviço |  |  |  |  |  |  |  |
| 119 | xLgr |  |  |  | 2 | Logradouro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 120 | nro |  |  |  | 2 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 121 | xCpl |  |  |  | 2 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |
| 122 | xBairro |  |  |  | 2 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 123 | cMun |  | cMun |  | 2 | Código do município (utilizar a tabela do | E | C | 1 - 1 | 7 |  | ER3 |  |
|  |  |  |  |  |  | IBGE) |  |  |  |  |  |  |  |
| 124 | xMun |  |  |  | 2 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 125 | CEP |  |  |  | 2 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar zeros não significativos |
| 126 | UF |  |  |  | 2 | Sigla da UF | E | C | 1 - 1 | 2 | D12 |  |  |
| 127 | fone |  |  |  | 2 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 128 | destino | destino |  |  | 1 | Informações do endereço do destino | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  |  | do serviço |  |  |  |  |  |  |  |
| 129 | xLgr |  |  |  | 2 | Logradouro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 130 | nro |  |  |  | 2 | Número | E | C | 1 - 1 | 1 - 60 |  | ER36 |  |
| 131 | xCpl |  |  |  | 2 | Complemento | E | C | 0 - 1 | 1 - 60 |  | ER36 |  |

Página 105 / 110


<!-- página 106 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| 132 | xBairro |  |  |  | 2 | Bairro | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 133 | cMun |  | cMun |  | 2 | Código do município (utilizar a tabela do | E | C | 1 - 1 | 7 |  | ER3 |  |
|  |  |  |  |  |  | IBGE) |  |  |  |  |  |  |  |
| 134 | xMun |  |  |  | 2 | Nome do município | E | C | 1 - 1 | 2 - 60 |  | ER36 |  |
| 135 | CEP |  |  |  | 2 | CEP | E | C | 0 - 1 | 8 |  | ER41 | Informar zeros não significativos |
| 136 | UF |  |  |  | 2 | Sigla da UF | E | C | 1 - 1 | 2 | D12 |  |  |
| 137 | fone |  |  |  | 2 | Telefone | E | C | 0 - 1 | 6 - 14 |  | ER6 |  |
| 138 | detGTV | detGTV |  |  | 1 | Grupo de informações detalhadas da | G |  | 1 - 1 |  |  |  |  |
|  |  |  |  |  |  | GTVe |  |  |  |  |  |  |  |
| 139 | infEspecie |  |  |  | 2 | Informações das Espécies transportadas | G |  | 1 - n |  |  |  |  |
| 140 | tpEspecie |  |  | tpEspecie | 3 | Tipo da Espécie | E | N | 1 - 1 | 1 | D10 |  | 1 - Cédula |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 2 - Cheque |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 3 - Moeda |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 4 - Outros |
| 141 | vEspecie |  |  | vEspecie | 3 | Valor Transportada em Espécie indicada | E | C | 1 - 1 | 13, 2 |  | ER27 | 15 posições, sendo 13 inteiras e 2 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 142 | tpNumerario |  |  | tpNumerario | 3 | Nacionalidade do Numerário | E | N | 1 - 1 | 1 | D1 |  | 1 - Nacional |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 2 - Estrangeiro |
| 143 | xMoedaEstr |  |  | xMoedaEstr | 3 | Nome da Moeda | E | C | 0 - 1 | 2 - 60 |  | ER36 | Informar somente se tipo de numerário for |
|  |  |  |  |  |  |  |  |  |  |  |  |  | 2 - Estrangeiro |
| 144 | qCarga |  | qCarga |  | 2 | Quantidade de volumes/malotes | E | C | 1 - 1 | 11, 4 |  | ER21 | 15 posições, sendo 11 inteiras e 4 casas |
|  |  |  |  |  |  |  |  |  |  |  |  |  | decimais. |
| 145 | infVeiculo |  | infVeiculo |  | 2 | Grupo de informações dos veículos | G |  | 1 - n |  |  |  |  |
|  |  |  |  |  |  | utilizados no transporte de valores |  |  |  |  |  |  |  |
| 146 | placa |  |  |  | 3 | Placa do veículo | E | C | 1 - 1 | 4 |  | ER40 |  |
| 147 | UF |  |  |  | 3 | UF em que veículo está licenciado | E | C | 0 - 1 | 2 | D11 |  | Sigla da UF de licenciamento do veículo. |
| 148 | RNTRC |  |  |  | 3 | RNTRC do transportador | E | C | 0 - 1 | 8 |  | ER44 |  |
| 149 | autXML | autXML |  |  | 1 | Autorizados para download do XML do | G |  | 0 - 10 |  |  |  | Informar CNPJ ou CPF. Preencher os |
|  |  |  |  |  |  | DF-e |  |  |  |  |  |  | zeros não significativos. |
| 150 | CNPJ |  |  |  | 2 | CNPJ do autorizado | CE | C | 1 - 1 | 14 |  | ER5 | Informar zeros não significativos |
| 151 | CPF |  |  |  | 2 | CPF do autorizado | CE | C | 1 - 1 | 11 |  | ER9 | Informar zeros não significativos |
| 152 | infRespTec | infRespTec |  |  | 1 | Informações do Responsável Técnico | G |  | 0 - 1 |  |  |  |  |
|  |  |  |  |  |  | pela emissão do DF-e |  |  |  |  |  |  |  |
| 153 | CNPJ |  | CNPJ |  | 2 | CNPJ da pessoa jurídica responsável | E | C | 1 - 1 | 14 |  | ER5 | Informar o CNPJ da pessoa jurídica |
|  |  |  |  |  |  | técnica pelo sistema utilizado na emissão |  |  |  |  |  |  | desenvolvedora do sistema utilizado na |
|  |  |  |  |  |  | do documento fiscal eletrônico |  |  |  |  |  |  | emissão do documento fiscal eletrônico. |
| 154 | xContato |  | xContato |  | 2 | Nome da pessoa a ser contatada | E | C | 1 - 1 | 2 - 60 |  | ER36 | Informar o nome da pessoa a ser |
|  |  |  |  |  |  |  |  |  |  |  |  |  | contatada na empresa desenvolvedora do |
|  |  |  |  |  |  |  |  |  |  |  |  |  | sistema utilizado na emissão do |

Página 106 / 110


<!-- página 107 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

|  |  |  |  |  |  |  |  |  |  |  |  | documento fiscal eletrônico. No caso de |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  | pessoa física, informar o respectivo nome. |
| 155 | email |  |  | 2 | Email da pessoa jurídica a ser contatada | E | C | 1 - 1 | 1 - 60 |  | ER52 |  |
| 156 | fone |  | fone | 2 | Telefone da pessoa jurídica a ser | E | C | 1 - 1 | 7 - 12 |  | ER50 | Preencher com o Código DDD + número |
|  |  |  |  |  | contatada |  |  |  |  |  |  | do telefone. |
| # | --- x --- |  |  | 0 | Sequência XML | - | - | 0 - 1 |  |  |  |  |
| 158 | idCSRT |  | idCSRT | 2 | Identificador do código de segurança do | ES | C | 1 - 1 | 3 |  | ER35 | Identificador do CSRT utilizado para |
|  |  |  |  |  | responsável técnico |  |  |  |  |  |  | geração do hash |
| 159 | hashCSRT |  | hashCSRT | 2 | Hash do token do código de segurança do | ES | C | 1 - 1 | 20 |  |  | O hashCSRT é o resultado das funções |
|  |  |  |  |  | responsável técnico |  |  |  |  |  |  | SHA-1 e base64 do token CSRT fornecido |
|  |  |  |  |  |  |  |  |  |  |  |  | pelo fisco + chave de acesso do DF-e. |
|  |  |  |  |  |  |  |  |  |  |  |  | (Implementação em futura NT) |
|  |  |  |  |  |  |  |  |  |  |  |  | Observação: 28 caracteres são |
|  |  |  |  |  |  |  |  |  |  |  |  | representados no schema como 20 bytes |
|  |  |  |  |  |  |  |  |  |  |  |  | do tipo base64Binary |
| 160 | infCTeSupl |  |  | 0 | Informações suplementares da GTVe | G |  | 0 - 1 |  |  |  |  |
| 161 | qrCodCTe | qrCodCTe |  | 1 | Texto com o QR-Code impresso no | E | C | 1 - 1 | 50 - 1000 |  | ER73 |  |
|  |  |  |  |  | DACTE |  |  |  |  |  |  |  |
| 162 |  |  |  | 0 | ds:Signature | E | C | 1 - 1 |  |  |  |  |

162 0 ds:Signature E C 1 - 1

6.1 Expressões Regulares e Valores de Domínio do Modelo 64

| Expressões Regulares |  |
| --- | --- |
| ER1 | (((20(([02468][048])\|([13579][26]))-02-29))\|(20[0-9][0-9])-((((0[1-9])\|(1[0-2]))-((0[1-9])\|(1\d)\|(2[0-8])))\|((((0[13578])\|(1[02]))-31)\|(((0[1,3-9])\|(1[0-2]))- |
|  | (29\|30)))))T(20\|21\|22\|23\|[0-1]\d):[0-5]\d:[0-5]\d([\-,\+](0[0-9]\|10\|11):00\|([\+](12):00)) |
| ER2 | [0-9]{2} |
| ER3 | [0-9]{7} |
| ER4 | [0-9]{44} |
| ER5 | [0-9]{14} |
| ER6 | [0-9]{6,14} |
| ER7 | [0-9]{3,14} |
| ER8 | [0-9]{0}\|[0-9]{14} |
| ER9 | [0-9]{11} |
| ER10 | [0-9]{3,11} |
| ER11 | (((20(([02468][048])\|([13579][26]))-02-29))\|(20[0-9][0-9])-((((0[1-9])\|(1[0-2]))-((0[1-9])\|(1\d)\|(2[0-8])))\|((((0[13578])\|(1[02]))-31)\|(((0[1,3-9])\|(1[0-2]))-(29\|30))))) |
| ER12 | 0\|0\.[0-9]{2}\|[1-9]{1}[0-9]{0,2}(\.[0-9]{2})? |

Página 107 / 110


<!-- página 108 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| ER13 | 0\|0\.[0-9]{3}\|[1-9]{1}[0-9]{0,2}(\.[0-9]{3})? |
| --- | --- |
| ER14 | [0-9]{1,3}(\.[0-9]{2,3})? |
| ER15 | 0\.[0-9]{1}[1-9]{1}\|0\.[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,2}(\.[0-9]{2})? |
| ER16 | 0\|0\.[0-9]{3}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{3})? |
| ER17 | 0\.[1-9]{1}[0-9]{2}\|0\.[0-9]{2}[1-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{3})? |
| ER18 | 0\|0\.[0-9]{4}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{4})? |
| ER19 | 0\.[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}\|0\.[0-9]{2}[1-9]{1}[0-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{2}\|[1-9]{1}[0-9]{0,7}(\.[0-9]{4})? |
| ER20 | 0\.[1-9]{1}[0-9]{5}\|0\.[0-9]{1}[1-9]{1}[0-9]{4}\|0\.[0-9]{2}[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}[0-9]{2}\|0\.[0-9]{4}[1-9]{1}[0-9]{1}\|0\.[0-9]{5}[1-9]{1}\|[1-9]{1}[0-9]{0,8}(\.[0- |
|  | 9]{6})? |
| ER21 | 0\|0\.[0-9]{4}\|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})? |
| ER22 | 0\.[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}\|0\.[0-9]{2}[1-9]{1}[0-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{2}\|[1-9]{1}[0-9]{0,10}(\.[0-9]{4})? |
| ER23 | 0\|0\.[0-9]{3}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{3})? |
| ER24 | 0\.[1-9]{1}[0-9]{2}\|0\.[0-9]{2}[1-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{3})? |
| ER25 | 0\|0\.[0-9]{4}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{4})? |
| ER26 | 0\.[1-9]{1}[0-9]{3}\|0\.[0-9]{3}[1-9]{1}\|0\.[0-9]{2}[1-9]{1}[0-9]{1}\|0\.[0-9]{1}[1-9]{1}[0-9]{2}\|[1-9]{1}[0-9]{0,11}(\.[0-9]{4})? |
| ER27 | 0\|0\.[0-9]{2}\|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})? |
| ER28 | 0\.[0-9]{1}[1-9]{1}\|0\.[1-9]{1}[0-9]{1}\|[1-9]{1}[0-9]{0,12}(\.[0-9]{2})? |
| ER29 | [0-9]{2,14} |
| ER30 | [0-9]{0,14}\|ISENTO |
| ER31 | [0-9]{1,4} |
| ER32 | [1-9]{1}[0-9]{0,8} |
| ER33 | [0-9]{15} |
| ER34 | 0\|[1-9]{1}[0-9]{0,2} |
| ER35 | [0-9]{3} |
| ER36 | [!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}\|[!-ÿ]{1} |
| ER37 | [0-9]\.[0-9]{6}\|[1-8][0-9]\.[0-9]{6}\|90\.[0-9]{6}\|-[0-9]\.[0-9]{6}\|-[1-8][0-9]\.[0-9]{6}\|-90\.[0-9]{6} |
| ER38 | [0-9]\.[0-9]{6}\|[1-9][0-9]\.[0-9]{6}\|1[0-7][0-9]\.[0-9]{6}\|180\.[0-9]{6}\|-[0-9]\.[0-9]{6}\|-[1-9][0-9]\.[0-9]{6}\|-1[0-7][0-9]\.[0-9]{6}\|-180\.[0-9]{6} |
| ER39 | (([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]) |
| ER40 | [A-Z]{2,3}[0-9]{4}\|[A-Z]{3,4}[0-9]{3}\|[A-Z0-9]{7} |
| ER41 | [0-9]{8} |
| ER42 | [0-9]{1} |
| ER43 | [0-9]{8,9} |
| ER44 | [0-9]{8}\|ISENTO |
| ER45 | CTe[0-9]{44} |
| ER46 | ((HTTPS?\|https?)://.*\?chCTe=[0-9]{44}&amp;amp;tpAmb=[1-2](&amp;amp;sign=[!-ÿ]{1}[ -ÿ]{0,}[!-ÿ]{1}\|[!-ÿ]{1})?) |
| ER47 | [1-9]{1}[0-9]{1,8} |
| ER48 | 3\.(0[0-9]\|[1-9][0-9]) |
| ER49 | [A-Z0-9]+ |

Página 108 / 110


<!-- página 109 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| ER50 | [0-9]{7,12} |
| --- | --- |
| ER51 | [123567][0-9]([0-9][1-9]\|[1-9][0-9]) |
| ER52 | [^@]+@[^\.]+\..+ |
| ER53 | [0-9]{1,15} |
| ER54 | [0-9]{12} |
| ER55 | (([0-1][0-9])\|([2][0-3])):([0-5][0-9]):([0-5][0-9]) |
| ER56 | 4\.00 |

| Domínio |  |
| --- | --- |
| D1 | 1, 2 |
| D2 | 11, 12, 13, 14, 15, 16, 17, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 35, 41, 42, 43, 50, 51, 52, 53 |
| D3 | 11, 12, 13, 14, 15, 16, 17, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 35, 41, 42, 43, 50, 51, 52, 53, 90, 91, 93, 94, 95, 96 |
| D4 | 67 |
| D5 | 64 |
| D6 | 57, 67 |
| D7 | 57 |
| D8 | 01, 04 |
| D9 | 1, 2, 3, 4, 5, 6, 7 |
| D10 | 1, 2, 3, 4 |
| D11 | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PE, PI, PR, RJ, RN, RO, RR, RS, SC, SE, SP, TO, EX |
| D12 | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PE, PI, PR, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| D13 | 01, 06 |
| D14 | 4 |
| D15 | 1, 2, 7, 8 |
| D16 | 9 |
| D17 | 1, 2, 9 |
| D18 | 0, 1 |
| D19 | 1, 3, 4, 5, 7, 8 |
| D20 | 1 |
| D21 | 0, 1, 2, 3, 4 |
| D22 | 0, 1, 2, 3 |
| D23 | 0 |
| D24 | 1, 2, 3 |
| D25 | 00, 01, 02, 03, 04, 05 |
| D26 | 00, 10, 59, 65, 99 |
| D27 | 1, 5, 7, 8 |
| D28 | 6, 7, 8 |
| D29 | 4, 5 |

Página 109 / 110


<!-- página 110 -->

Projeto Conhecimento de Transporte Eletrônico MOC 4.00

| D30 | 1, 2, 3, 4, 5, 6 |
| --- | --- |
| D31 | 00 |
| D32 | 20 |
| D33 | 40, 41, 51 |
| D34 | 60 |
| D35 | 90 |
| D36 | 01 |
| D37 | 101, 102, 103, 104, 105, 106, 107, 108, 201, 302, 303, 304, 305, 401, 402, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413, 414, 415, |
|  | 416, 417, 418, 419, 420, 421, 422, 423, 501, 502, 503, 504, 505, 506, 507, 508, 509, 601, 602, 603, 604, 605, 701, 702, 703, 704, 705, 706, |
|  | 707, 708, 709, 710, 711, 712, 713, 716, 717, 718, 719, 720, 721, 722, 801, 802, 901, 902, 903, 1001, 1002, 1003, 1004, 1005, 1006, 1007, 100 |
|  | 8, 1009, 1010, 1101, 1102, 1103, 1104, 1201, 1202, 1203, 1204, 1205, 1206, 1207, 1208, 1209, 1210, 1211, 1212, 1213, 1214, 1215, 1216, 1217, |
|  | 1302, 1303, 1304, 1305, 1401, 1402, 1403, 1404, 1405, 1406, 1407, 1408, 1409, 1410, 1411, 1412, 1413, 1501, 1502, 1503, 1504, 1505, 1506, 1 |
|  | 507, 1508, 1509, 1510, 1511, 1512, 1513, 1514, 1515, 1516, 1517, 1518, 1601, 1701, 1702, 1703, 1704, 1705, 1706, 1708, 1709, 1710, 1711, 171 |
|  | 2, 1713, 1714, 1715, 1716, 1717, 1718, 1719, 1720, 1721, 1722, 1723, 1724, 1801, 1901, 2001, 2002, 2003, 2101, 2201, 2301, 2401, 2501, 2502, |
|  | 2503, 2504, 2601, 2701, 2801, 2901, 3001, 3101, 3201, 3301, 3401, 3501, 3601, 3701, 3801, 3901, 4001 |
| D38 | 07, 08, 09, 10, 11, 12, 13 |
| D39 | 0, 1, 3 |
| D40 | 01, 1B, 02, 2D, 2E, 04, 06, 07, 08, 8B, 09, 10, 11, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 25, 26, 27, 28, 55 |
| D41 | 01, 02, 03, 04 |
| D42 | 01, 02, 03, 04, 05, 06 |
| D43 | 0, 3 |

Página 110 / 110
