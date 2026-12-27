# MDFe_Nota_Tecnica_2024_002_CTeSimplificado_v1.01

> Conversão automática do PDF original `MDFe_Nota_Tecnica_2024_002_CTeSimplificado_v1.01.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Na conversão, linhas de tabela se partiram ou células se juntaram (página 4): a linha com o código pode trazer só o começo da regra, e a exceção, a condição ou o valor fica nas linhas de baixo, sem o código. Este documento tem tabelas sem linhas desenhadas, e a verificação não enxerga todas: a lista de páginas pode estar incompleta. Leia todas as tabelas no PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->

Projeto Manifesto Eletrônico de Documentos Fiscais Nota Técnica 2024.002

Altera Schema e regras de validação do MDFe para CTe Simplificado

Versão 1.01 – agosto de 2024


<!-- página 2 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.002 v1.00

Histórico de Alterações / Cronograma

Versão Histórico de atualizações Implantação Homologação

Implantação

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

<!-- figura 4fcc2d705bf3 -->

> **[Figura, página 3, descrita em texto a partir da imagem]**
>
> Diagrama: Grupo `infDoc` do MDF-e com a prestação parcial do CT-e Simplificado
>
> Uma seta vermelha aponta para a nova sequência opcional dentro de `infCTe` (`indPrestacaoParcial` e `infNFePrestParcial`), destacada em azul.
>
> - `infDoc`: Informações dos Documentos fiscais vinculados ao manifesto. Filho:
>   - `infMunDescarga` (`1..1000`): Informações dos Municípios de descarregamento. Filhos em ordem:
>     - `cMunDescarga`: Código do Município de Descarregamento
>     - `xMunDescarga`: Nome do Município de Descarregamento
>     - `infCTe` (opcional, `0..20000`): Conhecimentos de Tranporte - usar este grupo quando for prestador de serviço de transporte. Filhos em ordem:
>       - `chCTe`: Conhecimento Eletrônico - Chave de Acesso
>       - `SegCodBarra` (opcional): Segundo código de barras
>       - `indReentrega` (opcional): Indicador de Reentrega
>       - `infUnidTransp` (opcional, `0..∞`): Informações das Unidades de Transporte (Carreta/Reboque/Vagão) (tem filhos não mostrados)
>       - `peri` (opcional, `0..∞`): Preenchido quando for transporte de produtos classificados pela ONU como perigosos. (tem filhos não mostrados)
>       - `infEntregaParcial` (opcional): Grupo de informações da Entrega Parcial (Corte de Voo) (tem filhos não mostrados)
>       - sequência opcional (**nova**), em ordem:
>         - `indPrestacaoParcial`: Indicador de Prestação parcial
>         - `infNFePrestParcial` (`1..∞`): Grupo de informações das NFe que foram entregues do CTe relacionado. Filho:
>           - `chNFe`: Nota Fiscal Eletrônica
>     - `infNFe` (opcional, `0..20000`): Nota Fiscal Eletronica (tem filhos não mostrados)
>     - `infMDFeTransp` (opcional, `0..20000`): Manifesto Eletrônico de Documentos Fiscais. (descrição cortada na figura; tem filhos não mostrados)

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

| F36a | Se informado grupo CTe, para cada um dos CTe Obrig. 524. Rej. Rejeição: Prestação parcial só pode ser informado para CTe Simplificado |
| --- | --- |
|  | informados se indicador de Prestação Parcial |
|  | estiver informado (tag: indPrestacaoParcial=1): |
|  | - Verificar se o CTe informado é do tipo CTe |
|  | Simplificado |
| F36b | Se informadas NFe de prestação parcial, para cada |
|  | uma das NFe relacionadas |
|  | (infNFePrestParcial/chNFe): |
|  | Verificar se o Ano/Mês da chave de acesso da NFe |
|  | do MDFe |
| F36c | Se informadas NFe de prestação parcial, para cada |
|  | uma das NFe relacionadas |
|  | (infNFePrestParcial/chNFe): |
|  | Verificar se existe alguma chave de acesso de NFe |
|  | duplicada na prestação parcial |
|  | Retornar a chave duplicada |
| F36d | Se informadas NFe de prestação parcial, para cada |
|  | uma das NFe relacionadas |
|  | (infNFePrestParcial/chNFe): |
|  | - Validar chave de acesso |
|  | Chave de Acesso: CNPJ / CPF zerado ou inválido, |
|  | Ano &lt; 2006 ou maior que atual, Mês inválido (0 ou |
|  | &gt; 12), Modelo diferente de 55, Número zerado, |
|  | Tipo de emissão inválido, UF inválida ou DV |
|  | inválido) |
|  | [chNFe: |
|  | 99999999999999999999999999999999999999999 |
|  | 999] |
|  | [Motivo: XXXXXXXXXXXX] |
| F36e Acesso BD NFe da SEFAZ Autorizadora (Chave: CNPJ / CPF Emit, Modelo, Serie, Nro.) com as informações da chave chNFe indicada. - Verificar se NFe existe Observação: Retornar a chave da NFe inexistente Exceção: NFe em contingência fica dispensada dessa validação Facult . 528 Rej. Rejeição: NFe informada em prestação parcial não existe na base de dados da SEFAZ [chNFe: XXXXXXXXXXXXXXXXXXXXXXXXX XXXXXXXXXXXX] | Se informadas NFe de prestação parcial, para cada |
|  | uma das NFe relacionadas |
|  | (infNFePrestParcial/chNFe): |
| F36f Se informadas NFe de prestação parcial, para cada uma das NFe relacionadas (infNFePrestParcial/chNFe): - NFe não pode existir com diferença de chave de acesso Observação: Retornar a chave de acesso de NFe Facult . 529 Rej. Rejeição: NFe de prestação parcial informada com diferença de chave de acesso [chNFe: XXXXXXXXXXXXXXXXXXXXXXXXX XXXXXXXXXXXX] |  |
|  | com diferença na chave. |
|  | Exceção: NFe em contingência fica dispensada |
|  | dessa validação |
| F36g | Se informadas NFe de prestação parcial, para cada |
|  | uma das NFe relacionadas |
|  | (infNFePrestParcial/chNFe): |
|  | - Verificar se NFe indicada está cancelada ou |
|  | denegada |
|  | Observação: Retornar a chave da NFe com |
|  | situação irregular |
|  | Exceção: NFe em contingência fica dispensada |
|  | dessa validação |

Obrig. 525 Rej. Rejeição: Chave de acesso da NFe de prestação parcial muito antiga

são anteriores a 6 meses da Data de Autorização

Obrig. 526 Rej; Rejeição: Chave de acesso da NFe em prestação parcial duplicada. [chNFe: 999999999999999999999999999999 99999999999999] [Motivo: XXXXXXXXXXXX] Retornar chave inválida e o motivo da rejeição da

Obrig. 527 Rej. Rejeição: Chave de acesso da NFe em prestação parcial informada inválida [chNFe: 999999999999999999999999999999 99999999999999] [Motivo: XXXXXXXXXXXX]

Facult .

530 Rej. Rejeição: NFe informada em prestação parcial não pode estar cancelada/denegada na base da SEFAZ [chNFe: XXXXXXXXXXXXXXXXXXXXXXXXX XXXXXXXXXXXX]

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
| PAA 01 Se o grupo de informações do Provedor de Assinatura e Autorização estiver informado (grupo: infPAA), o CNPJ do PAA dever ser válido (zeros, DV) Obrig. 909 Rej. Rejeição: CNPJ do PAA inválido |  |  |  |  |  |  |
| PAA 02 Se o grupo de informações do Provedor de Assinatura e Autorização estiver informado (grupo: infPAA): Verificar se o CNPJ do PAA (tag: CNPJPAA) existe na relação de Provedores de Autorização e Assinatura homologados pelo ENCAT Obrig 911 Rej. Rejeição: Provedor de Assinatura e Autorização não existe na base da SEFAZ |  |  |  |  |  |  |
| PAA 03 Se o grupo de informações do Provedor de Assinatura e Autorização estiver informado (grupo: infPAA): Verificar se o Emitente (tag: CNPJ/CPF grupo emit) possui vínculo ativo com o PAA (tag: CNPJPAA) Obrig. 912 Rej. Rejeição: Emitente não associado ao PAA |  |  |  |  |  |  |
| PAA 04 Se o grupo de informações do Provedor de Assinatura e Autorização estiver informado (grupo: infPAA) e o CNPJ do certificado de assinatura for da SVRS: o tipo de emissão do MDFe deve ser Regime Especial da Nota Fiscal Fácil (tpEmis-3) Obrig. 910 Rej. Rejeição: Emissão por PAA deve ser do tipo e emissão Nota Fiscal Fácil quando gerado pela Plataforma de Emissão |  |  |  |  |  |  |
| PAA 05 |  | Se o grupo de informações do Provedor de Assinatura e |  |  |  |  |
|  |  | Autorização estiver informado (grupo: infPAA) e o CNPJ do |  |  |  |  |
|  |  | certificado de assinatura for diferente da SVRS, o CNPJ do |  |  |  |  |
|  |  | certificado de assinatura DEVE ser igual ao CNPJ do PAA |  |  |  |  |
| PAA 06 Se o grupo de informações do Provedor de Assinatura e Autorização estiver informado (grupo: infPAA): Validar assinatura RSA (tag:SignatureValue) com a chave pública do emitente (grupo: RSAKeyValue) Obrig. 914 Rej. Rejeição: Assinatura RSA inválida |  |  |  |  |  |  |

915 Rej. Rejeição: Emissão por PAA deve ser assinada pelo CNPJ do Provedor de Assinatura

Página 5 / 6


<!-- página 6 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.002 v1.00

Revogam-se as regras F76a e F76b da Autorização do MDFe.

Alterada regra do evento de cancelamento:

K02 Emitente deve estar habilitado na base de dados para emissão do MDFe Exceção: Esta regra não será aplicada quando a forma de emissão do MDFe (tpEmis) for Regime Especial da Nota Fiscal Fácil (3) ou quando MDFe gerado por PAA ~~Observação: Se evento gerado por PAA (grupo:~~ ~~infPAA) verificar se o CNPJ do emitente está em~~ ~~situação ativa no cadastro do CNPJ MEI da RFB~~

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe

Alterada regra do evento de encerramento:

K05 Emitente deve estar habilitado na base de dados para emissão do MDFe Exceção: Esta regra não será aplicada quando a forma de emissão do MDFe (tpEmis) for Regime Especial da Nota Fiscal Fácil (3) ou quando MDFe gerado por PAA ~~Observação: Se evento gerado por PAA (grupo:~~ ~~infPAA) verificar se o CNPJ do emitente está em~~ ~~situação ativa no cadastro do CNPJ MEI da RFB~~

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe

Alterada Regra do evento de inclusão de condutor:

K02 Emitente deve estar habilitado na base de dados para emissão de MDFe ~~Observação: Se evento gerado por PAA (grupo:~~ ~~infPAA) verificar se o CNPJ do emitente está em~~ ~~situação ativa no cadastro do CNPJ MEI da RFB~~

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe

Alterada regra do evento de inclusão de DFe:

K02 Emitente deve estar habilitado na base de dados para emissão de MDFe ~~Observação: Se evento gerado por PAA (grupo:~~ ~~infPAA) verificar se o CNPJ do emitente está em~~ ~~situação ativa no cadastro do CNPJ MEI da RFB~~

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe

Alterada regra do evento de pagamento da operação de transporte:

K02 Emitente deve estar habilitado na base de dados para emissão de MDFe ~~Observação: Se evento gerado por PAA (grupo:~~ ~~infPAA) verificar se o CNPJ do emitente está em~~ ~~situação ativa no cadastro do CNPJ MEI da RFB~~

Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe

Página 6 / 6

> **Riscado no original (texto retirado nesta versão):** Observação: Se evento gerado por PAA (grupo: · infPAA) verificar se o CNPJ do emitente está em · situação ativa no cadastro do CNPJ MEI da RFB · Observação: Se evento gerado por PAA (grupo: · infPAA) verificar se o CNPJ do emitente está em · situação ativa no cadastro do CNPJ MEI da RFB · Observação: Se evento gerado por PAA (grupo: · infPAA) verificar se o CNPJ do emitente está em · situação ativa no cadastro do CNPJ MEI da RFB · Observação: Se evento gerado por PAA (grupo: · infPAA) verificar se o CNPJ do emitente está em · situação ativa no cadastro do CNPJ MEI da RFB · Observação: Se evento gerado por PAA (grupo: · infPAA) verificar se o CNPJ do emitente está em · situação ativa no cadastro do CNPJ MEI da RFB

