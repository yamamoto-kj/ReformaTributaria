# NT2022_004_v1_00---Regras-de-Validacao-ISSQN

> Conversão automática do PDF original `NT2022_004_v1_00---Regras-de-Validacao-ISSQN.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.


<!-- página 1 -->

Sistema Nota Fiscal Eletrônica  Nota Técnica 2022.004

Aperfeiçoamento de Regra de Validação de ISSQN

Versão 1.00 – Dezembro de 2022


<!-- página 2 -->

Nota Fiscal Eletrônica Nota Técnica 2022.004 v1.00 – Aperfeiçoamento de Regra de Validação de ISSQN

Sumário

Controle de Versões ............................................................................................................................ 3

Histórico de Alterações / Cronograma .................................................................................................. 4

1 Resumo ........................................................................................................................................... 5

2 Objetivo ........................................................................................................................................... 6

3 Regra de Validação ......................................................................................................................... 7

3.1  Verificar se a NF-e/NFC-e tem pelo menos um item sujeito ao ICMS ........................................ 7

Página 2 / 7


<!-- página 3 -->

Nota Fiscal Eletrônica Nota Técnica 2022.004 v1.00 – Aperfeiçoamento de Regra de Validação de ISSQN

Controle de Versões

Versão Publicação Descrição

|  | 1.00 |  |  | Dezembro/2022 |  |  | Publicação da NT. |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Página 3 / 7


<!-- página 4 -->

Nota Fiscal Eletrônica Nota Técnica 2022.004 v1.00 – Aperfeiçoamento de Regra de Validação de ISSQN

Histórico de Alterações / Cronograma

| Versão | Histórico de atualizações |  | Implantação |  |  | Implantação |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  | Teste |  |  | Produção |  |
| 1.00 | • Aperfeiçoamento de regra de validação relativas ao ISSQN | Até 28/12/2022 |  |  |  | 02/01/2023 |  |
|  |  |  |  |  |  | Conforme, |  |
|  |  |  |  |  |  | calendário da |  |
|  |  |  |  |  |  | cada UF |  |

Página 4 / 7


<!-- página 5 -->

Nota Fiscal Eletrônica Nota Técnica 2022.004 v1.00 – Aperfeiçoamento de Regra de Validação de ISSQN

1  Resumo

Esta Nota Técnica – NT divulga o aperfeiçoamento da regra de validação do campo de ISSQN.

Página 5 / 7


<!-- página 6 -->

Nota Fiscal Eletrônica Nota Técnica 2022.004 v1.00 – Aperfeiçoamento de Regra de Validação de ISSQN

2 Objetivo

Essa NT tem o objetivo de aperfeiçoar a regra de validação do campo de ISSQN, permitindo que as UF possam parametrizar com precisão a aceitação, ou não, da autorização de NF-e/NFC-e com a Tag de item de Serviço.  Visando dar transparência na identificação da parametrização adotada pela UF, poderá ser realizada consulta na Tabela publicada no link &lt;http://nfce.encat.org/&gt;, aba “Desenvolvedor”, opção “Regras de Validação”.  Essa NT não gera grandes impactos de desenvolvimento para os contribuintes, permitindo que o prazo de implantação em homologação e produção sejam reduzidos e vem da necessidade de o Distrito Federal adequar a emissão das notas fiscais eletrônicas, modelo 55 e 65, dos seus contribuintes em virtude da publicação de legislação interna para implementação, no âmbito do DF, da Nota Fiscal Eletrônica de Serviço – NFS-e para itens sujeitos ao Imposto Sobre Serviços de Qualquer Natureza – ISS.

Página 6 / 7


<!-- página 7 -->

Nota Fiscal Eletrônica Nota Técnica 2022.004 v1.00 – Aperfeiçoamento de Regra de Validação de ISSQN

3 Regra de Validação

3.1  Verificar se a NF-e/NFC-e tem pelo menos um item sujeito ao ICMS

| Campo-Seq | Modelo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |
| --- | --- | --- | --- | --- | --- | --- |
| U01-20 | 55/65 | Informado grupo de tributação do ISSQN (id:U01) sem informar nenhum grupo de ICMS (id:N01) Exceção: A critério da UF poderá ser autorizada/vedada a emissão de NF-e/NFC-e que só tenham itens sujeitos ao ISSQN. (NT 2010/010); Parametrizações possíveis: - 0=Não aceita item de Serviço; - 1=Aceita item de Serviço; - 2=Aceita item de Serviço somente na NF-e/NFC-e conjugada (que contenha também itens de ICMS). | Facul. | 592 | Rej. | Rejeição: A NF-e deve ter pelo menos um item de produto sujeito ao ICMS. |

Página 7 / 7
