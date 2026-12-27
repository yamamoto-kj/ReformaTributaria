# MDFe_Nota_Tecnica_2024_001_v1.02

> Conversão automática do PDF original `MDFe_Nota_Tecnica_2024_001_v1.02.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Na conversão, linhas de tabela se partiram ou células se juntaram (páginas 2, 3 e 5): a linha com o código pode trazer só o começo da regra, e a exceção, a condição ou o valor fica nas linhas de baixo, sem o código. Este documento tem tabelas sem linhas desenhadas, e a verificação não enxerga todas: a lista de páginas pode estar incompleta. Leia todas as tabelas no PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

> **Texto riscado sem marca.** O que o PDF risca foi retirado e não vale. Na conversão, parte desse texto ficou sem a marca ~~assim~~ (página 3) e parece vigente. Confira na linha "Riscado no original", no fim da página: ela traz o que o PDF risca ali. Na dúvida, vale o PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->

Projeto Manifesto Eletrônico de Documentos Fiscais Nota Técnica 2024.001

Altera regras de validação do MDFe

Versão 1.02 – março de 2024


<!-- página 2 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.001 v1.02

Histórico de Alterações / Cronograma

Versão Histórico de atualizações Implantação Homologação

Implantação

Produção

| 1.00 |  |  Limitação nas chaves de acesso dos DFe originários relacionados |  | - | - |
| --- | --- | --- | --- | --- | --- |
|  |  |  Prazo de cancelamento da Nota Fiscal Fácil |  |  |  |
|  |  |  Regra de validação da placa do veículo |  |  |  |
|  |  |  Regra de validação do veículo de tração |  |  |  |
|  |  |  Encerramento pelo transportador |  |  |  |
|  |  |  Desligamento do Serviço de Lote Assíncrono e do Serviço de Resposta ao |  |  |  |
|  |  | Lote (30/06/2024) |  |  |  |

1.01  Inclusão de tag indicador de encerramento por terceiro no evento de Encerramento do MDFe

| 1.02 |  |  Ampliação para até 20.000 documentos originários por município de |  | 11/03/2024 | 08/04/2024 |
| --- | --- | --- | --- | --- | --- |
|  |  | descarregamento |  |  |  |
|  |  |  Exceção as regras de validação da ANTT para transportador regular de |  |  |  |
|  |  | passageiros |  |  |  |

Página 2 / 5


<!-- página 3 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.001 v1.02

1 Resumo

Esta Nota Técnica visa adequar regras de validação do MDFe para melhorar a qualidade da informação

remetida ao ambiente de autorização e adequar a legislação aprovada no CONFAZ.

Limitação de tempo nas chaves de acesso relacionadas no MDFe

Visando qualificar o sistema de autorização e com vistas aos inúmeros eventos de marcação que são

gerados de forma automática no trânsito de mercadorias, entende-se relevante manter uma data de

corte na indicação de chaves de acesso de documentos associados ao MDFe.

| F30a | Se informado grupo CTe, para cada um dos CTe | Rejeição: Chave de acesso do CTe |
| --- | --- | --- |
|  | relacionados: | muito antiga |
|  | Verificar se o Ano/Mês da chave de acesso são | [chCTe: |
|  | anteriores a 6 meses da Data de Autorização do | 9999999999999999999999999999999 |
|  | MDFe | 9999999999999] |
| F37a Obrig. 519 Rej. Rejeição: Chave de acesso da NFe informada muito antiga [chNFe: 9999999999999999999999999999999 9999999999999] | Se informado grupo NFe, para cada uma das NFe |  |
|  | relacionadas: |  |
|  | Verificar se o Ano/Mês da chave de acesso são |  |
|  | anteriores a 6 meses da Data de Autorização do |  |
|  | MDFe |  |
| F45a | Se informado o grupo MDFeTransp, para cada um |  |
|  | dos MDFe relacionados: |  |
|  | Verificar se o Ano/Mês da chave de acesso são |  |
|  | anteriores a 6 meses da Data de Autorização do |  |
|  | MDFe |  |

Obrig. 518 Rej.

Obrig. 520 Rej. Rejeição: Chave de acesso de MDFe informada muito antiga [chMDFe: 9999999999999999999999999999999 9999999999999]

Alteração nas regras de validação de veículos do modal rodoviário

F89a Se modal rodoviário, UF Carregamento e Descarregamento forem diferentes de Exterior: Verificar se as placas informadas (veículo Tração e Reboques) estão válidas de acordo com validador do órgão SENATRAN Observação: Validação será aplicada após integração prevista com o órgão SENATRAN for efetivada

Facul. 521 Rej. Rejeição: Placa de veículo inválida conforme SENATRAN

F89b Se modal rodoviário, UF Carregamento e Descarregamento forem diferentes de Exterior: Verificar se a placa informada para o veículo de tração (tag: veicTracao) é do tipo Tração conforme base de dados do RNTRC da ANTT

Facul. 522 Rej. Rejeição: Placa informada no veículo de tração pertence a um veículo rebocável

F89c Se modal rodoviário e tipo do rodado for igual a Cavalo Mecânico (tag: tpRod=03): Rejeitar se não informado ao menos 1 veículo de reboque

Obrig. 523 Rej Rejeição: Pelo menos um reboque deve ser colocado na composição em um transporte com cavalo mecânico.

F113 ~~Se modal rodoviário, UF Carregamento e~~ ~~Descarregamento forem diferentes de Exterior e~~ ~~informado RNTRC~~ ~~Verificar se foi informado CIOT quando este for~~ ~~obrigatório para o RNTRC~~

Facult 684 Rej ~~Rejeição: CIOT obrigatório para~~ ~~RNTRC informado.~~

Página 3 / 5

> **Riscado no original (texto retirado nesta versão):** F113 · Se modal rodoviário, UF Carregamento e · Descarregamento forem diferentes de Exterior e · informado RNTRC · Verificar se foi informado CIOT quando este for · obrigatório para o RNTRC · Facult · 684 · Rej · Rejeição: CIOT obrigatório para · RNTRC informado.

<!-- página 4 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.001 v1.02

Regas de Validação da ANTT

Aplica-se a todas as regras do conjunto de validações a seguinte observação:

| Exceção: Esta regra não deve ser aplicada para empresa (CNPJ14) credenciada a emissão do Bilhete |  |
| --- | --- |
| de Passagem Eletrônico (BPe) |  |

Aplicável às RV´s: F89b, F108, F109, F110, F111 e F112 Encerramento pelo Transportador

Alteração do Schema do evento Encerramento do MDFe.

| # |  |  | Campo |  |  | Ele |  | Pai |  |  | Tipo |  |  | Ocor. |  |  | Tam. |  |  | Descrição/Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | HP01 |  |  | evEncMDFe |  |  | G |  | - |  |  | - |  |  | - |  |  | - |  |  | TAG raiz |  |
| HP02 descEvento E HP01 C 1-1 12 Descrição do Evento: ‘Encerramento’ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| HP03 nProt E HP01 N 1-1 15 Informar o número do protocolo de autorização do MDFe a ser encerrado |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| HP04 dtEnc E HP01 D 1-1 - Data que o MDFe foi encerrado |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| HP05 cUF E HP01 N 1-1 2 Informar a UF de encerramento do manifesto |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| HP06 cMUn E HP01 N 1-1 7 Informar o código do município de encerramento do manifesto |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| HP07 indEncPorTerceiro E HP01 N 0-1 1 Indicador que deve ser informado quando o encerramento for registrado pelo transportador terceiro Informar valor “1” quando o MDFe for encerrado pelo transportador terceiro, este sendo diferente do emitente do MDFe |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

Regras do Sistema de Registro de Eventos – Parte Geral J09 Se evento do emissor verificar se CNPJ / CPF do Autor diferente do CNPJ / CPF da chave de acesso do MDFe ou difere do CNPJ / CPF do proprietário do veículo que está realizando o transporte APENAS para evento de ENCERRAMENTO PELO TRANSPORTADOR (grupo: veicTracao\prop informado no modal rodoviário) Observação: Verificar CPF se a série estiver na faixa 920-969 ou para Regime Especial da Nota Fiscal Fácil (tpEmis=3) para todas as demais verificar como CNPJ

Obrig. 632 Rej. Rejeição: O autor do evento diverge do emissor do MDFe

|  | Regras da parte específica do evento de encerramento do MDFe |  |
| --- | --- | --- |
| K05 Emitente deve estar habilitado na base de dados para emissão do MDFe Exceção: Esta regra não será aplicada quando a forma de emissão do MDFe (tpEmis) for Regime Especial da Nota Fiscal Fácil (3) ou quando o evento for gerado pelo proprietário do veículo que está realizando o transporte identificado pelo login da plataforma gov.br ou certificado digital Observação: Se evento gerado por PAA (grupo: infPAA) verificar se o CNPJ do emitente está em situação ativa no cadastro do CNPJ MEI da RFB Obrig. 203 Rej. Rejeição: Emissor não habilitado para emissão do MDFe |  |  |

Página 4 / 5


<!-- página 5 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2024.001 v1.02

| K11 | Se informado indicador de Encerramento Por |
| --- | --- |
|  | Terceiro o Autor do Evento tem que ser o |
|  | proprietário ou possuidor do veículo de tração e |
|  | diferente do emitente do MDFe |
| K12 | Se Não informado indicador de Encerramento |
|  | Por Terceiro o Autor do Evento deve ser igual |
|  | ao emitente do MDFe |

Obrig. 524 Rej. Rejeição: Autor inválido para encerramento por terceiro

Obrig. 525 Rej. Rejeição: Autor inválido para encerramento

Prazo de Cancelamento do MDFe gerado pelo aplicativo da NFF

K04 Verificar MDFe autorizado há mais de 24 horas Observação: Exceto se existir evento de Manifestação do Fisco do tipo “Liberação do Prazo de Cancelamento” Exceção: Não aplicar validação para MDFe emitido com a indicação de carregamento posterior (indCarregaPosterior=1) e não possuir evento de inclusão de DF-e Exceção 2: Para MDFe com tipo de emissão NFF (tpEmis=3) o prazo concedido será de 168 horas

Obrig. 220 Rej. Rejeição: MDFe autorizado há mais de 24 horas

Desativação do Serviço Assíncrono

Conforme especificado no MOC do MDFe, o webservice de lote assíncrono e o serviço de consulta

resposta do Lote serão desativados. O MDFe sempre trabalhou com lote de um MDFe, o que não é

interessante do ponto de vista de processo uma vez que o serviço síncrono responde de forma imediata

a autorização.

Data de Desativação dos Serviços MDFeRecepcao e MDFeRetornoRecepcao: 30/06/2024

Alteração de Schema do MDFe

Ampliam-se para até 20.000 ocorrências de documentos originários por município de descarregamento no schema do MDFe.

<!-- figura fb7f67fece5a -->

> **[Figura, página 5, descrita em texto a partir da imagem]**
>
> Diagrama: Grupo `infDoc` do MDF-e com limite de 20000 documentos
>
> Setas vermelhas apontam para o limite `0..20000` dos três grupos de documentos.
>
> - `infDoc`: Informações dos Documentos fiscais vinculados ao manifesto. Filho:
>   - `infMunDescarga` (`1..1000`): Informações dos Municípios de descarregamento. Filhos em ordem:
>     - `cMunDescarga`: Código do Município de Descarregamento
>     - `xMunDescarga`: Nome do Município de Descarregamento
>     - `infCTe` (opcional, `0..20000`): Conhecimentos de Tranporte - usar este grupo quando for prestador de serviço de transporte (tem filhos não mostrados)
>     - `infNFe` (opcional, `0..20000`): Nota Fiscal Eletronica (tem filhos não mostrados)
>     - `infMDFeTransp` (opcional, `0..20000`): Manifesto Eletrônico de Documentos Fiscais. Somente para modal Aquaviário (vide regras MOC) (tem filhos não mostrados)

Página 5 / 5
