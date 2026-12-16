# Nota-Tecnica-2023.003---v1.00---Altera-RV-CFOP-NFC-e

> Conversão automática do PDF original `Nota-Tecnica-2023.003---v1.00---Altera-RV-CFOP-NFC-e.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.


<!-- página 1 -->

Projeto Nota Fiscal Eletrônica  Nota Técnica 2023.003

Alteração em Regras de Validação

CFOP para NFC-e

Versão 1.00 – Junho 2023


<!-- página 2 -->

Projeto Nota Fiscal Eletrônica NT 2023.003 v1. NT 2023.003 v1.00 – Regras de Validação – CFOP – NFC-e

Sumário  Controle de Versões ............................................................................................................................ 3 Histórico de Alterações / Cronograma .................................................................................................. 3 1. Resumo ........................................................................................................................................... 4 2. Visão Geral ...................................................................................................................................... 5

2.1.1. Alteração das Regras de Validação N12-40 e N12a-40................................................................. 5

3. Regras de Validação ........................................................................................................................ 6

3.1. N. Item / Tributo: ICMS .............................................................................................................. 6


<!-- página 3 -->

Projeto Nota Fiscal Eletrônica NT 2023.003 v1.00 – Regras de Validação – CFOP – NFC-e

Controle de Versões

Versão Publicação Descrição

|  | 1.00 |  |  | Junho 2023 |  |  | Publicação da NT. |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Histórico de Alterações / Cronograma

| Versão |  |  | Histórico de atualizações |  | Implantação |  |  | Implantação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  | Teste |  |  | Produção |  |
|  | 1.00 |  | Alteração em regras de validação |  | 05/06/2023 |  |  | 03/07/2023 |  |

Página 3 / 6


<!-- página 4 -->

Projeto Nota Fiscal Eletrônica NT 2023.003 v1.00 – Regras de Validação – CFOP – NFC-e

1. Resumo

Essa Nota Técnica divulga alteração de Regras de Validação da NF-e versão 4.0.  O prazo previsto para a implementação das mudanças é:

o Ambiente de Homologação (ambiente de teste das empresas): 05/06/2023 o Ambiente de Produção: 03/07/2023

Página 4 / 6


<!-- página 5 -->

Projeto Nota Fiscal Eletrônica NT 2023.003 v1.00 – Regras de Validação – CFOP – NFC-e

2. Visão Geral

Essa Nota Técnica tem o objetivo de permitir a emissão de NFC-e utilizando o CFOP para 5.949 para casos específicos, a critério da UF.

2.1.1. Alteração das Regras de Validação N12-40 e N12a-40

Para permitir a emissão NFC-e utilizando o CFOP 5.949 com o CST 90 ou com o CSOSN 900.  .

Página 5 / 6


<!-- página 6 -->

Projeto Nota Fiscal Eletrônica NT 2023.003 v1.00 – Regras de Validação – CFOP – NFC-e

3. Regras de Validação

3.1. N. Item / Tributo: ICMS

| Campo-Seq | Modelo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |
| --- | --- | --- | --- | --- | --- | --- |
| N12-40 | 65 | NFC-e com CST=00, 20, 40, 41 ou 90 e - CFOP diferente de 5.101, 5.102, 5.103, 5.104, 5.115 (NT 2015.002) Observação: Para a UF do RS, poderá ser permitido o uso do CST 90 com o CFOP 5.949. | Obrig. | 382 | Rej. | Rejeição: CFOP não permitido para o CST informado [nItem:nnn] |
|  |  | Observação: Para a UF do RS, poderá ser permitido o uso do CST 90 com o |  |  |  |  |
|  |  | CFOP 5.949. |  |  |  |  |

| Campo-Seq | Modelo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |
| --- | --- | --- | --- | --- | --- | --- |
| N12a-40 | 65 | NFC-e com CSOSN=102, 103, 300, 400 ou 900 CFOP diferente de 5.101, 5.102, 5.103, 5.104, 5.115 (NT 2015.002) Observação: Para a UF do RS, poderá ser permitido o uso do CSOSN 900 com o CFOP 5.949. | Obrig. | 386 | Rej. | Rejeição: CFOP não permitido para o CSOSN informado [nItem: nnn] |
|  |  | o CFOP 5.949. |  |  |  |  |

Página 6 / 6
