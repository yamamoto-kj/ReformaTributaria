# MDFe_Nota_Tecnica_2023_02_v1.00

> Conversão automática do PDF original `MDFe_Nota_Tecnica_2023_02_v1.00.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Este documento tem tabelas sem linhas desenhadas, e a verificação não enxerga todas: pode haver linha partida sem aviso. Leia todas as tabelas no PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->

Projeto Manifesto Eletrônico de Documentos Fiscais Nota Técnica 2023.002

Altera o retorno do WebService de Consulta Situação para MDFe –

Integração com InfraSA

Versão 1.00 – agosto de 2023


<!-- página 2 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2023.002 v1.00

Controle de Versões

Versão Publicação Descrição

| 1.00 | 08/2023 | Versão inicial da NT |
| --- | --- | --- |

Página 2 / 5


<!-- página 3 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2023.002 v1.00

Histórico de Alterações / Cronograma

Versão Histórico de atualizações Implantação Homologação

Implantação

Produção

|  | 1.00 |  |  |  Ajusta mensagem de retorno do serviço de consulta situação |  |  | 09/2023 |  |  | 09/2023 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Página 3 / 5


<!-- página 4 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2023.002 v1.00

1 Resumo

Esta Nota Técnica modifica o retorno do serviço de consulta situação do MDFe apenas para

documentos de transporte de carga dos modais rodoviário e ferroviário. O objetivo é indicar o número

de protocolo e data de disponibilização do MDFe para geração do DTe pela InfraSA (governo federal)

de forma automatizada e utilizando os dados do próprio MDFe.

As informações também serão disponibilizadas nas consultas públicas do portal nacional do MDFe em

https://dfe-portal.svrs.rs.gov.br/MDFe

Nome Serviço: MDFeConsulta Método: mdfeConsultaMDF Parâmetro da Mensagem da área de dados: XML sem compactação

1.1.1 Leiaute Mensagem de Entrada Entrada: Estrutura XML contendo a consulta por chave de acesso do MDFe Schema XML: consSitMDFe_v9.99.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DP01 | consSitMDFe | Raiz | - | - | - | - | TAG raiz |
| DP02 versao A DP01 N 1-1 2v2 Versão do leiaute |  |  |  |  |  |  |  |
| DP03 tpAmb E DP01 N 1-1 1 Identificação do Ambiente: 1 – Produção / 2 - Homologação |  |  |  |  |  |  |  |
| DP04 xServ E DP01 C 1-1 9 Serviço solicitado: ‘CONSULTAR’ |  |  |  |  |  |  |  |
| DP05 chMDFe E DP01 N 1-1 44 Chave de acesso do MDFe |  |  |  |  |  |  |  |

1.1.2 Leiaute Mensagem de Retorno Retorno: Estrutura XML com o resultado da consulta situação. Schema XML: retConsSitMDFe_v9.99.xsd

| # |  |  | Campo |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocor. |  |  | Tam. |  |  | Descrição/Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DR01 |  |  | retConsSitMDFe |  |  | Raiz |  |  | - |  |  | - |  |  | - |  |  | - |  |  | TAG raiz da Resposta |  |  |
| DR02 versao A DR01 N 1-1 2v2 Versão do leiaute |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| DR03 tpAmb E DR01 N 1-1 1 Identificação do Ambiente: 1 – Produção / 2 - Homologação |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| DR04 verAplic E DR01 C 1-1 1-20 Versão do Aplicativo que processou a consulta |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| DR05 cStat E DR01 N 1-1 3 Código do status da resposta |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| DR06 xMotivo E DR01 C 1-1 1- 255 Descrição literal do status da resposta |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| DR07 cUF E DR01 N 1-1 2 Código da UF que atendeu à solicitação |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| DR08 protMDFe G DR01 XML 0-1 - Protocolo de autorização de uso do MDFe |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| DR09 procEventoMDFe G DR01 XML 0-N - Informações dos eventos e respectivo protocolo de registro de evento. |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| DR10 procInfraSA G DR01 G 0-1 - |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Grupo de informações do compartilhamento do |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | MDFe com InfraSA para geração do DTe |  |
|  | DR11 |  |  | nProtDTe |  |  | E |  |  | DR10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | Número do Protocolo de Geração do DTe |  |
| - | DR12 |  |  | dhProt |  |  | E |  |  | DR10 |  |  | D |  |  | 1-1 |  |  |  |  |  | Data e hora de geração do protocolo, no formato |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | AAAA-MM-DDTHH:MM:SS TZD. |  |
| Observação: as tags DR10, DR11 e DR12 serão alimentadas somente para MDFe dos modais ferroviário e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

rodoviário e somente após a disponibilização para a InfraSA.

Página 4 / 5


<!-- página 5 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2023.002 v1.00

<!-- figura 5d91bbf0ed45 -->

> **[Figura, página 5, descrita em texto a partir da imagem]**
>
> Diagrama: Retorno da consulta de situação do MDF-e (`retConsSitMDFe`), com o novo grupo `procInfraSA`
>
> - `retConsSitMDFe`: Schema XML de validação do retorno da consulta da situação atual do MDF-e. Tipo `TRetConsSitMDFe`:
>   - atributos (recolhidos na figura, não mostrados)
>   - filhos em ordem:
>     - `tpAmb`: Identificação do Ambiente: 1 - Produção; 2 - Homologação
>     - `verAplic`: Versão do Aplicativo que processou o MDF-e
>     - `cStat`: Código do status da mensagem enviada.
>     - `xMotivo`: Descrição literal do status do serviço solicitado.
>     - `cUF`: código da UF de atendimento
>     - `protMDFe` (opcional; tem filhos não mostrados)
>     - `procEventoMDFe` (opcional, `0..∞`; tem filhos não mostrados)
>     - `procInfraSA` (opcional; destacado em azul): Grupo de informações do compartilhamento do MDFe com InfraSA para geração do DTe. Filhos em ordem:
>       - `nProtDTe`: Número do Protocolo de geração do DTe
>       - `dhProt`: Data e hora de geração do protocolo, no formato AAAA-MM-DDTHH:MM:SS TZD.

Página 5 / 5
