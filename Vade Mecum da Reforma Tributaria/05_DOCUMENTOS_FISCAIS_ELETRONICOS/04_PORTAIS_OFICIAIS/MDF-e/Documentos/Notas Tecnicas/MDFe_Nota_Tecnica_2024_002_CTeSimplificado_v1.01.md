# MDFe_Nota_Tecnica_2024_002_CTeSimplificado_v1.01

> Conversão automática do PDF original `MDFe_Nota_Tecnica_2024_002_CTeSimplificado_v1.01.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.


<!-- página 1 -->

Projeto Manifesto Eletrônico de Documentos Fiscais  Nota Técnica 2024.002

Altera Schema e regras de validação do MDFe para CTe Simplificado

Versão 1.01 – agosto de 2024


<!-- página 2 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.002 v1.00

Histórico de Alterações / Cronograma

Implantação

Versão Histórico de atualizações Implantação Homologação

Produção

| 1.00 |  |  Inclusão da entrega parcial de CTe Simplificado |  | - | - |
| --- | --- | --- | --- | --- | --- |
|  |  |  Regras de validação associadas ao CTe simplificado com entrega parcial |  |  |  |
|  |  |  Alinhamento das Regras do PAA |  |  |  |

1.01  Ajuste no prazo da NT e regras do PAA 16/09/2024 21/10/2024

Página 2 / 6


<!-- página 3 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.002 v1.00

1 Resumo

Esta Nota Técnica visa adequar o leiaute e as regras de validação do MDFe para retratar as hipóteses

previstas no CTe Simplificado.

Alteração no leiaute do MDFe

No grupo de documentos originários do tipo Conhecimento de Transporte Eletrônico foram incluídos os

campos opcionais conforme figura abaixo:

| # |  |  | Campo |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocor. |  |  | Tam. |  |  | Descrição/Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | #01 |  |  | Sequência XML |  |  | - |  |  | infCTe |  |  | - |  |  | 0-1 |  |  | - |  |  |  |  |
| #02 indPrestacaoParcial E #01 N 1-1 1 Informar tag com valor fixo 1 (sinaliza que a prestação é parcial) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| #03 infNFePresParcial E #01 G 1-n - Grupo de informações das NFe entregues na prestação parcial do CTe (Este grupo sempre é informado quando indPrestacaoParcial estiver informado) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| #04 chNFe E #03 N 1-1 - Chave de acesso da NFe entregue na prestação parcial do CTe relacionado |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

Página 3 / 6


<!-- página 4 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.002 v1.00

Alteração nas regras de validação de veículos do modal rodoviário

| F36a | Se informado grupo CTe, para cada um dos CTe Obrig. 524. Rej. Rejeição: Prestação parcial só pode informados se indicador de Prestação Parcial ser informado para CTe Simplificado estiver informado (tag: indPrestacaoParcial=1): - Verificar se o CTe informado é do tipo CTe Simplificado |
| --- | --- |
|  | informados se indicador de Prestação Parcial |
|  | estiver informado (tag: indPrestacaoParcial=1): |
|  | - Verificar se o CTe informado é do tipo CTe |
|  | Simplificado |
| F36b | Se informadas NFe de prestação parcial, para cad |
|  | uma das NFe relacionadas |
|  | (infNFePrestParcial/chNFe) |
|  | Verificar se o Ano/Mês da chave de acesso da NF |
|  | do MDFe |
| F36c | Se informadas NFe de prestação parcial, para cad |
|  | uma das NFe relacionadas |
|  | (infNFePrestParcial/chNFe) |
|  | Verificar se existe alguma chave de acesso de NF |
|  | duplicada na prestação parcial |
|  | Retornar a chave duplicada |
| F36d | Se informadas NFe de prestação parcial, para cad |
|  | uma das NFe relacionadas |
|  | (infNFePrestParcial/chNFe) |
|  | - Validar chave de acesso |
|  | Chave de Acesso: CNPJ / CPF zerado ou inválido, |
|  | Ano &lt; 2006 ou maior que atual, Mês inválido (0 ou |
|  | &gt; 12), Modelo diferente de 55, Número zerado, |
|  | Tipo de emissão inválido, UF inválida ou DV |
|  | inválido |
|  | [chNFe: |
|  | 9999999999999999999999999999999999999999 |
|  | 999] |
|  | [Motivo: XXXXXXXXXXXX] |
| F36e Se informadas NFe de prestação parcial, para cada Facult 528 Rej. Rejeição: NFe informada em uma das NFe relacionadas . prestação parcial não existe na base (infNFePrestParcial/chNFe): de dados da SEFAZ Acesso BD NFe da SEFAZ Autorizadora (Chave: [chNFe: CNPJ / CPF Emit, Modelo, Serie, Nro.) com as XXXXXXXXXXXXXXXXXXXXXXXXX informações da chave chNFe indicada. XXXXXXXXXXXX] - Verificar se NFe existe Observação: Retornar a chave da NFe inexistente Exceção: NFe em contingência fica dispensada dessa validação | Se informadas NFe de prestação parcial, para cad |
|  | uma das NFe relacionadas |
|  | (infNFePrestParcial/chNFe) |
| F36f Se informadas NFe de prestação parcial, para cada Facult 529 Rej. Rejeição: NFe de prestação parcial uma das NFe relacionadas . informada com diferença de chave de (infNFePrestParcial/chNFe): acesso - NFe não pode existir com diferença de chave de [chNFe: acesso XXXXXXXXXXXXXXXXXXXXXXXXX XXXXXXXXXXXX] Observação: Retornar a chave de acesso de NFe com diferença na chave. Exceção: NFe em contingência fica dispensada dessa validação |  |
|  | com diferença na chave. |
|  | Exceção: NFe em contingência fica dispensada |
|  | dessa validação |
| F36g | Se informadas NFe de prestação parcial, para cad |
|  | uma das NFe relacionadas |
|  | (infNFePrestParcial/chNFe) |
|  | - Verificar se NFe indicada está cancelada ou |
|  | denegada |
|  | Observação: Retornar a chave da NFe com |
|  | situação irregular |
|  | Exceção: NFe em contingência fica dispensada |
|  | dessa validação |

Página 4 / 6


<!-- página 5 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.002 v1.00

2 Alinhamento das regras previstas para o Provedor de

Assinatura e Autorização.

Na especificação da versão 3.00b do MDFe foram previstas regras de validação para implementar o

Provedor de Assinatura e Autorização (PAA) vinculado à época ao Microempreendedor Individual

(MEI). Também se imaginava que os Provedores fariam a conexão direta com os ambientes de

autorização.

Posterior a publicação do MOC o conceito de Provedor de Assinatura foi ampliado para outros

contribuintes representados pelo provedor de emissão, alcançando também Transportadores

Autônomos de Cargas. Associado ao conceito da Nota Fiscal Fácil (NFF) e da Plataforma de Emissão

Simplificada (PES) para agregar ao PAA a facilidade de geração de um pedido de emissão, com dados

comerciais, e a geração do XML do MDFe efetivamente ser provido pelo ambiente da Plataforma de

Emissão Simplificada (ver Manual de Orientações do Provedor de Assinatura e Autorização disponível

em https://dfe-portal.svrs.rs.gov.br/Pes).

Portanto, o PAA poderá tanto submeter um XML completo de documento fiscal direto ao ambiente

autorizador, quanto utilizar-se do recurso da Plataforma de Emissão e enviar somente dados comerciais

para geração por parte do fisco, neste caso, o pedido assinado pelo contribuinte e pelo PAA será

inserido pela plataforma de emissão no campo xSolic do grupo de informações da NFF.

| # | Regra de Validação |  | Aplic. | cStat | Efeito | Mensagem |
| --- | --- | --- | --- | --- | --- | --- |
| PAA Se o grupo de informações do Provedor de Assinatura e Obrig. 909 Rej. Rejeição: CNPJ do PAA inválido 01 Autorização estiver informado (grupo: infPAA), o CNPJ do PAA dever ser válido (zeros, DV) |  |  |  |  |  |  |
| PAA Se o grupo de informações do Provedor de Assinatura e Obrig 911 Rej. Rejeição: Provedor de Assinatura e 02 Autorização estiver informado (grupo: infPAA): Autorização não existe na base da SEFAZ Verificar se o CNPJ do PAA (tag: CNPJPAA) existe na relação de Provedores de Autorização e Assinatura homologados pelo ENCAT |  |  |  |  |  |  |
| PAA Se o grupo de informações do Provedor de Assinatura e Obrig. 912 Rej. Rejeição: Emitente não associado ao PAA 03 Autorização estiver informado (grupo: infPAA): Verificar se o Emitente (tag: CNPJ/CPF grupo emit) possui vínculo ativo com o PAA (tag: CNPJPAA) |  |  |  |  |  |  |
| PAA Se o grupo de informações do Provedor de Assinatura e Obrig. 910 Rej. Rejeição: Emissão por PAA deve ser do tipo e 04 Autorização estiver informado (grupo: infPAA) e o CNPJ do emissão Nota Fiscal Fácil quando gerado pela certificado de assinatura for da SVRS: o tipo de emissão do Plataforma de Emissão MDFe deve ser Regime Especial da Nota Fiscal Fácil (tpEmis-3) |  |  |  |  |  |  |
| PAA 05 |  | Se o grupo de informações do Provedor de Assinatura e |  |  |  |  |
|  |  | Autorização estiver informado (grupo: infPAA) e o CNPJ do |  |  |  |  |
|  |  | certificado de assinatura for diferente da SVRS, o CNPJ do |  |  |  |  |
|  |  | certificado de assinatura DEVE ser igual ao CNPJ do PAA |  |  |  |  |
| PAA Se o grupo de informações do Provedor de Assinatura e Obrig. 914 Rej. Rejeição: Assinatura RSA inválida 06 Autorização estiver informado (grupo: infPAA): Validar assinatura RSA (tag:SignatureValue) com a chave pública do emitente (grupo: RSAKeyValue) |  |  |  |  |  |  |

Página 5 / 6


<!-- página 6 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.002 v1.00

Revogam-se as regras F76a e F76b da Autorização do MDFe.

Alterada regra do evento de cancelamento:

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe

K02 Emitente deve estar habilitado na base de dados para emissão do MDFe  Exceção: Esta regra não será aplicada quando a forma de emissão do MDFe (tpEmis) for Regime Especial da Nota Fiscal Fácil (3) ou quando MDFe gerado por PAA  Observação: Se evento gerado por PAA (grupo: infPAA) verificar se o CNPJ do emitente está em situação ativa no cadastro do CNPJ MEI da RFB

Alterada regra do evento de encerramento:

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe

K05 Emitente deve estar habilitado na base de dados para emissão do MDFe  Exceção: Esta regra não será aplicada quando a forma de emissão do MDFe (tpEmis) for Regime Especial da Nota Fiscal Fácil (3) ou quando MDFe gerado por PAA  Observação: Se evento gerado por PAA (grupo: infPAA) verificar se o CNPJ do emitente está em situação ativa no cadastro do CNPJ MEI da RFB

Alterada Regra do evento de inclusão de condutor:

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe

K02 Emitente deve estar habilitado na base de dados para emissão de MDFe  Observação: Se evento gerado por PAA (grupo: infPAA) verificar se o CNPJ do emitente está em situação ativa no cadastro do CNPJ MEI da RFB

Alterada regra do evento de inclusão de DFe:

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe

K02 Emitente deve estar habilitado na base de dados para emissão de MDFe  Observação: Se evento gerado por PAA (grupo: infPAA) verificar se o CNPJ do emitente está em situação ativa no cadastro do CNPJ MEI da RFB

Alterada regra do evento de pagamento da operação de transporte:

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe

K02 Emitente deve estar habilitado na base de dados para emissão de MDFe  Observação: Se evento gerado por PAA (grupo: infPAA) verificar se o CNPJ do emitente está em situação ativa no cadastro do CNPJ MEI da RFB

Página 6 / 6
