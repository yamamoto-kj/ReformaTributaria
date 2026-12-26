# SC: Circular SEF/DIAT 09/2025, ativação das regras do cBenef

- **Fonte:** https://www.sef.sc.gov.br/api-portal/Documento/Ver/6969
- **Data:** 29/05/2025
- **Consulta:** 26/12/2026
- **Situação:** a notícia de 29/08/2025 diz que a data final passou a 01/09/2025

> Conversão automática do PDF original `2025-05-29_sc-circular-09-ativacao-do-cbenef.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.


<!-- página 1 -->

ESTADO DE SANTA CATARINA SECRETARIA DE ESTADO DA FAZENDA DIRETORIA DE ADMINISTRAÇÃO TRIBUTÁRIA

Florianópolis, 29 de maio de 2025 Correio Eletrônico Circular SEF/DIAT/Nº 09 / 2025 ASSUNTO: DIAT - ATIVAÇÃO DAS REGRAS DE VALIDAÇÃO DOS CAMPOS DA NFE (MODELO 55) E NFCE (MODELO 65) RELATIVOS A BENEFÍCIOS FISCAIS

Prezado(a) Senhor(a),

A Diretoria de Administração Tributária (DIAT) da Secretaria de Estado da Fazenda de Santa Catarina vem informar, por meio deste correio eletrônico, que, a partir das datas abaixo elencadas, serão ativadas as regras de validação dos campos da NFe (modelo 55) e NFCe (modelo 65) vinculados às informações relativas aos benefícios fiscais utilizados pelo sujeito passivo, conforme definido no Ato DIAT nº 35/2024 e na Nota Técnica 2019.001 - Criação e Atualização de Regras de Validação, versão 1.64.

Informamos que a ativação da Regra de Validação N12-85 (NF-e / NFC-e) que estava prevista para 02/06/2025 foi prorrogada para 07/07/2025, sendo que o não preenchimento do campo cBenef (ID I05f) de acordo com as regras estipuladas irá acarretar, dentre outros, a rejeição do envio do documento fiscal a partir desta data.

Informamos também que a ativação da Regra de Validação N12-94, N12-98, N14a-20 e I05h-10 que estavam previstas para 07/07/2025 foram prorrogadas para 04/08/2025, sendo que a não adequação de acordo com as regras estipuladas irá acarretar, dentre outros, a rejeição do envio do documento fiscal a partir desta data.

Os códigos de benefícios de que tratam o Ato DIAT nº 35/2024 poderão ser encontrados na Tabela de Informações Adicionais da Apuração - Valores Declaratórios - cBenef (Tabela 5.2), disponível na página oficial da Secretaria de Estado da Fazenda de Santa Catarina, no endereço eletrônico https://www.sef.sc.gov.br/saiba-mais/sped-fiscal.

A ativação das regras de validação dos campos da NF-e (modelo 55) e NFC-e (modelo 65) vinculados às informações relativas aos benefícios fiscais seguirá o seguinte cronograma:

| Regra de validação | Descrição da regra de validação | Data de ativação no ambiente de produção |
| --- | --- | --- |


<!-- página 2 -->

ESTADO DE SANTA CATARINA SECRETARIA DE ESTADO DA FAZENDA DIRETORIA DE ADMINISTRAÇÃO TRIBUTÁRIA

| N12-85 (NF-e) | Se informado CST e não informado código de benefício fiscal: verificar se CST exige código de benefício fiscal (tag: cBenef), conforme tabela de código de benefício fiscal por UF publicada no Portal da Secretaria de Fazenda de Santa Catarina. | 07/07/2025 |
| --- | --- | --- |
| N12-85 (NFC-e) | Se informado CST e não informado código de benefício fiscal: verificar se CST exige código de benefício fiscal (tag: cBenef), conforme tabela de código de benefício fiscal por UF publicada no Portal da Secretaria de Fazenda de Santa Catarina. | 07/07/2025 |
| N12-94 (NF-e e NFC-e) | Se informado CST e informado código de benefício fiscal: verificar se código de benefício fiscal corresponde ao CST informado, conforme tabela de código de benefício fiscal por UF publicada no Portal da Secretaria de Fazenda de Santa Catarina. | 04/08/2025 |
| N12-98 (NF-e e NFC-e) | Se informado código de benefício fiscal: verificar se o código de benefício fiscal existe e está vigente, conforme tabela de código de benefício fiscal por UF publicada no Portal da Secretaria de Fazenda de Santa Catarina. | 04/08/2025 |
| N14a-20 (NF-e) | Se CST de ICMS = 51 (diferimento) e informado tag:ICMS51/cBenefRBC (id:N14a): verificar se código de benefício fiscal de redução de BC (cBenefRBC) existe, está vigente e corresponde a um código de benefício de redução de base de cálculo (coluna CST 20 = SIM), conforme tabela de código de benefício fiscal por UF publicada no Portal da Secretaria de Fazenda de Santa Catarina (NT 2019.001). | 04/08/2025 |
| I05h-10 (NF-e e NFC-e) | Se informado código de crédito presumido (tag: cCredPresumido): verificar se código de crédito presumido existe, está vigente e corresponde a um código de crédito presumido, conforme tabela de código de benefício fiscal por UF publicada no Portal da Secretaria de Fazenda de Santa Catarina (NT 2019.001). | 04/08/2025 |
| N12-86 | Se informado CST e informado código de benefício fiscal: verificar se CST não possui código de benefício | 01/09/2025 |


<!-- página 3 -->

ESTADO DE SANTA CATARINA SECRETARIA DE ESTADO DA FAZENDA DIRETORIA DE ADMINISTRAÇÃO TRIBUTÁRIA

| (NF-e e NFC-e) | fiscal (tag: cBenef), conforme tabela de código de benefício fiscal por UF publicada no Portal da Secretaria de Fazenda de Santa Catarina. |  |
| --- | --- | --- |
| N14a-10 (NF-e) | Se CST de ICMS = 51 (diferimento) e informado tag:ICMS51/pRedBC (id:N14) maior que zero, é obrigatório informar cBenefRBC (id:N14a) (NT 2019.001). | 01/09/2025 |

Vale destacar que as regras foram ativadas em ambiente de teste/homologação em 04/11/2024 e 02/12/2024, conforme Nota Técnica 2019.001, para que as empresas possam fazer os testes necessários em suas aplicações até a data de ativação das regras no ambiente de produção.

Salienta-se que não será aceito o literal ‘SEM CBENEF’, e a partir da ativação da Regra de Validação N12-98 passará a causar rejeição do documento fiscal caso informado.

O cBenef de crédito presumido não deverá ser informado no campo cBenef (ID I05f), devendo ser informado no campo cCredPresumido (ID I05h) conforme define o Ato DIAT nº 35/2024. A partir da ativação da Regra de Validação N12-86 passará a causar rejeição do documento fiscal se tal código for informado no campo cBenef (ID I05f).

Ademais, considerando que o Ato DIAT 11/2025 revogou a obrigatoriedade de preenchimento dos campos “pCredPresumido” e “vCredPresumido”, fica facultado ao contribuinte optar pelo preenchimento ou não. Contudo, ressalta-se que tais campos são de preenchimento obrigatório no XML da NF-e, conforme a Nota Técnica 2019.001. Portanto, caso o contribuinte opte por não informar os referidos campos, deverá preenchê-los com valores zerados, uma vez que a omissão das tags “pCredPresumido” e “vCredPresumido” dentro do elemento “gCred” no XML resultará na rejeição da NF-e por Falha no Schema XML.

Para as operações em que possuem redução de base de cálculo com permissão de uso de alíquota efetiva deve-se usar o CST 20 e informar o campo cBenef (ID I05f), podendo usar a alíquota efetiva e informar o campo pRedBC = 0. Para esses casos, não deverá ser feito o uso da alíquota efetiva com CST 00 e cBenef, visto que também estará sujeito a rejeição pela Regra de Validação N12-86.

Destaca-se que as regras também se aplicam aos produtores primários, no que couber. Aos produtores que utilizam os emissores fornecidos pela SEF-SC (SAT e NFF), os mesmos serão adaptados tempestivamente para adequação às regras. Já os produtores que utilizam emissor próprio devem proceder às adaptações necessárias aos seus emissores para adequação.

Por fim, vale destacar também que a omissão ou inexatidão das informações nos respectivos campos poderá acarretar a rejeição do envio do documento fiscal e a perda


<!-- página 4 -->

ESTADO DE SANTA CATARINA SECRETARIA DE ESTADO DA FAZENDA DIRETORIA DE ADMINISTRAÇÃO TRIBUTÁRIA

do direito de usufruir do respectivo benefício (art. 43-A, da Lei 10.297, de 26 de dezembro de 1996), além de multa, nos termos da legislação tributária vigente.

Eventuais dúvidas poderão ser esclarecidas pela CAF - Central de Atendimento Fazendária (https://caf2.sef.sc.gov.br/Views/Shared/NovoTicket.aspx), por meio do assunto “CBENEF”.

Cordialmente,

Dilson Jiroo Takeyama

Diretor de Administração Tributária

Avisos de caráter geral: Outros Correios Eletrônicos Circulares como este estão disponíveis para consulta no site da SEF, no endereço: http://www.sef.sc.gov.br/servicos/servico/128 ATENÇÃO: Correios eletrônicos circulares também podem ser direcionados diretamente para empresas, ao invés de seus contabilistas. Como consequência negativa, empresas que ainda não estiverem credenciadas no DTEC podem perder informações importantes. Portanto, a SEF recomenda que todas empresas contribuintes de impostos estaduais se credenciem no sistema. Como contabilista responsável pela empresa, pedimos por gentileza que alerte a mesma a respeito da necessidade de se credenciarem. Os detalhes estão disponíveis neste link:

https://www.sef.sc.gov.br/dtec

Acompanhe o credenciamento das empresas sob sua responsabilidade

Contabilistas podem acompanhar o credenciamento das empresas pelas quais são responsáveis através da aplicação “DTEC - Gerenciamento de credenciamento para contabilistas”: https://sat.sef.sc.gov.br/tax.NET/Sat.Dtec.Web/Gerenciamento/ConsultaGruposCredenciados.aspx
