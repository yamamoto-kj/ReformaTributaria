# CTe_Nota_Tecnica_2027_Preco-Final_001_v1.00

> Conversão automática do PDF original `CTe_Nota_Tecnica_2027_Preco-Final_001_v1.00.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Na conversão, linhas de tabela se partiram ou células se juntaram (páginas 3 a 5): a linha com o código pode trazer só o começo da regra, e a exceção, a condição ou o valor fica nas linhas de baixo, sem o código. Este documento tem tabelas sem linhas desenhadas, e a verificação não enxerga todas: a lista de páginas pode estar incompleta. Leia todas as tabelas no PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

> **Texto riscado sem marca.** O que o PDF risca foi retirado e não vale. Na conversão, parte desse texto ficou sem a marca ~~assim~~ (página 6) e parece vigente. Confira na linha "Riscado no original", no fim da página: ela traz o que o PDF risca ali. Na dúvida, vale o PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->



Projeto Conhecimento de Transporte Eletrônico Nota Técnica 2027.001

Valor Final do Serviço

Versão 1.00 – dezembro 2026




<!-- página 2 -->

Projeto Conhecimento de Transporte Eletrônico NT 2027.001 – Preço Final

Sumário Histórico de Alterações / Cronograma ............................................................................................. 3 1 Resumo .......................................................................................................................... 4 2 Demonstração da formação do preço do serviço ............................................................ 4 3 Simples Nacional e MEI .................................................................................................. 4 4 Alteração no Leiaute do CTe ........................................................................................... 5 5 Alteração no CTe Complementar .................................................................................... 6 6 Regra do valor total do DFe ............................................................................................ 7 7 Ajuste no prazo da Regra de Compras Governamentais ................................................ 7

Página 2 / 7


<!-- página 3 -->

Projeto Conhecimento de Transporte Eletrônico NT 2027.001 – Preço Final

Histórico de Alterações / Cronograma

| Versão | Histórico de atualizações |  |  |  | Implantação |  |  | Implantação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  | Teste |  |  | Produção |  |
| 1.00 |  | Criação dos campos de Valor Final da Prestação e valor Líquido e Final |  |  | 08/02/2027 |  |  | 01/03/2027 |  |
|  |  | dos componentes |  |  |  |  |  |  |  |
|  |  | Limitação para CTe complementar alcançar um complemento por vez |  |  |  |  |  |  |  |

1.00 Postergação RTC março/27 - 01/01/2027

IMPORTANTE: Em virtude da prorrogação do prazo de implantação da reforma tributária para 01 de

março de 2027, todas as regras de validação que consideram alíquotas para IBS e CBS, passam a

aceitar no ambiente de produção os valores de alíquotas definidos para 2026 e 2027 (conforme já

praticado em homologação). Neste sentido até 28 de fevereiro de 2027 23h59 min o sistema aceitará

a seguinte validação:

A alíquota de CBS poderá ser informada com 0.9 ou 10.40

A alíquota de IBS UF poderá ser informada com 0.1 ou 0.05

A alíquota de IBS Mun poderá ser informada com 0.0 ou 0.05

OBSERVAÇÃO: As alíquotas acima poderão ser informadas durante o período de transição

exclusivamente para fins de testes e validação dos sistemas, não implicando efetiva tributação

das operações, devendo os respectivos valores de IBS e CBS não compor o valor a pagar

nem ser cobrados ou repassados ao adquirente.

O campo vTotDFe, durante este período não deverá somar IBS e CBS, a regra de validação

do vTotDFe deverá manter a redação de 2026 até 28 de fevereiro de 2027 23:59.

Página 3 / 7


<!-- página 4 -->

Projeto Conhecimento de Transporte Eletrônico NT 2027.001 – Preço Final

1 Resumo

Esta Nota Técnica cria campos para que a CTe, CTe Simplificado e CTeOS demonstrem o valor final do serviço: o valor do

serviço com os tributos embutidos no preço e com o IBS e a CBS devidos na prestação do serviço.

A NT 2026.004 criou os campos de valor líquido (vTPrestLiq), que representam o valor do serviço sem tributos. Como o IBS

e a CBS são calculados por fora e não integram o vTPrest, nenhum campo do leiaute antigo demonstrava o valor do serviço

com todos esses tributos.

Esta Nota Técnica cria o conceito do vTPrestFinal e estende esse conceito de valor líquido e valor final aos campos dos

componentes da prestação do serviço, trazendo mais transparência para o tomador do serviço.

Os campos novos não alteram o conteúdo dos campos existentes, a forma de cálculo do vTPrest, as bases de cálculo e os

valores destacados.

2 Demonstração da formação do preço do serviço

Com os campos desta Nota Técnica, o DFe passa a demonstrar a formação do preço em três níveis:

| Nível | Total Serviço | Conteúdo | Origem |
| --- | --- | --- | --- |
| 1. Valor líquido | vTPrestLiq | Valor do serviço sem tributos. | NT 2026.004 |
| 2. Valor bruto | vTPrest | Valor do serviço com os tributos considerados na formação do preço, por exemplo ICMS, porém sem o IBS e a CBS. | MOC |
|  |  | Valor bruto acrescido do IBS e da CBS da própria | Esta NT |
| 3. Valor final | vTPrestFinal |  |  |
|  |  | prestação atribuídos ao serviço. |  |

 vTPrest − vTPrestLiq: tributos considerados na formação do valor bruto, por exemplo ICMS.

 vTPrestFinal − vTPrest: IBS e CBS da própria prestação atribuídos ao serviço.

Os mesmos três níveis se aplicam ao valor a receber, com valor líquido (vRecLiq), valor bruto (vRec) e valor final (vRecFinal),

e aos componentes da prestação, com valor líquido (vCompLiq), valor bruto (vComp) e valor final (vCompFinal).

3 Simples Nacional e MEI

O regime é identificado pelos campos CRT e tpRegimeIBSCBS do emitente (NT 2026.005):

| CRT / tpRegimeIBSCBS | Situação | Tratamento no valor final |
| --- | --- | --- |
| CRT = 1, sem tpRegimeIBSCBS | Simples Nacional sem regime regular | O IBS e a CBS apurados pelo Simples Nacional já são considerados na formação do preço e não são adicionados novamente aos valores finais. |
| CRT = 1, tpRegimeIBSCBS = 1 | Simples Nacional com regime regular | Os valores de IBS e CBS devidos no regime regular devem ser considerados na formação dos valores finais, com distribuição entre produto, desconto e despesas acessórias. |
| CRT = 2, sem tpRegimeIBSCBS | Excesso de sublimite sem regime regular | O IBS é apurado pelo regime regular e suas parcelas devem integrar os respectivos valores finais. A CBS apurada pelo Simples Nacional já é considerada na formação do preço e não deve ser adicionada novamente. |
| CRT = 2 e tpRegimeIBSCBS = 1 | Excesso de sublimite com regime regular | O IBS e a CBS são apurados pelo regime regular. As parcelas correspondentes devem integrar os valores finais do produto, do desconto e das despesas acessórias. |
| CRT = 3, sem tpRegimeIBSCBS | Regime normal | As parcelas de IBS e CBS devidas no regime regular e que componham o valor da operação integram os respectivos valores finais. |
| CRT = 3, tpRegimeIBSCBS = 2 | Regime normal com opção pendente pelo Simples Nacional (CRT 1), sem regime regular | Enquanto perdurar a condição de opção pendente, aplica-se o tratamento do regime regular. As parcelas de IBS e CBS destacadas no regime regular integram os valores finais. |
| CRT = 3, tpRegimeIBSCBS = 3 | Regime normal com opção pendente pelo Simples Nacional (CRT 2), sem regime regular | Aplica-se o tratamento do regime regular, considerando as parcelas de IBS e CBS destacadas na operação. |

Página 4 / 7


<!-- página 5 -->

Projeto Conhecimento de Transporte Eletrônico NT 2027.001 – Preço Final

| CRT / tpRegimeIBSCBS | Situação | Tratamento no valor final |
| --- | --- | --- |
| CRT = 3 e tpRegimeIBSCBS = 4 | Regime normal com opção pendente pelo Simples, com regime regular | Aplicam-se as regras do regime regular. As parcelas de IBS e CBS devidas na operação integram os respectivos campos de valor final. |
| CRT = 4 | Microempreendedor Individual (MEI) | Como não há preenchimento do grupo IBSCBS, não há valores de IBS e CBS a acrescentar separadamente aos campos de valor final. Os valores informados nos campos fiscais são preservados, ressalvados outros tributos que devam compor o valor do item. |

4 Alteração no Leiaute do CTe CTe e CTeOS

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Descrição/Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ... | vPrest | G | infCte | - | 1-1 | - | Valores da Prestação de Serviço |  |
| vTPrest E vPrest N 1-1 13v2 Valor Total da Prestação do Serviço |  |  |  |  |  |  |  |  |
| vTPrestLiq E vPrest N 0-1 13v2 Valor Líquido total da Prestação SEM tributos |  |  |  |  |  |  |  |  |
| vTPrestFinal E vPrest N 0-1 13v2 Valor bruto total da Prestação acrescido de IBS e CBS |  |  |  |  |  |  |  |  |
| vRec E vPrest N 1-1 13v2 Valor a Receber |  |  |  |  |  |  |  |  |
| vRecLiq E vPrest N 0-1 13v2 Valor a Receber sem tributos |  |  |  |  |  |  |  |  |
| vRecFinal E vPrest N 0-1 13v2 Valor a Receber acrescido de IBS e CBS |  |  |  |  |  |  |  |  |
|  | Comp | G | vPrest | - | 0..n |  | Componentes do valor da prestação |  |
| xNome E Comp C 1-1 15 Nome do componente |  |  |  |  |  |  |  |  |
| vComp E Comp N 1-1 13v2 Valor do componente |  |  |  |  |  |  |  |  |
| vCompLiq E Comp N 0-1 13v2 Valor do componente sem tributos |  |  |  |  |  |  |  |  |
| vCompFinal E Comp N 0-1 13v2 |  |  |  |  |  |  |  | Valor do componente bruto acrescido de IBS e CBS |
|  |  |  |  |  |  |  |  | Observação: adicionar o valor de IBS e CBS que compete a |
|  |  |  |  |  |  |  |  | cada componente |

CTeSimp

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Descrição/Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ... | det | G | infCte | - | 1-999 | - |  | Detalhamento das entregas / prestações do CTe |  |
|  |  |  |  |  |  |  |  | Simplificado |  |
| ... |  |  |  |  |  |  |  |  |  |
| vPrest E det N 1-1 13v2 Valor da Prestação do Serviço |  |  |  |  |  |  |  |  |  |
| vPrestLiq E det det 0-1 13v2 Valor Líquido da Prestação SEM tributos |  |  |  |  |  |  |  |  |  |
| vPrestFinal E det det 0-1 13v2 Valor bruto total da Prestação acrescido de IBS e CBS |  |  |  |  |  |  |  |  |  |
| vRec E det det 1-1 13v2 Valor a Receber |  |  |  |  |  |  |  |  |  |
| vRecLiq E det det 0-1 13v2 Valor a Receber sem tributos |  |  |  |  |  |  |  |  |  |
| vRecFinal E det det 0-1 13v2 Valor a Receber acrescido de IBS e CBS |  |  |  |  |  |  |  |  |  |
|  | Comp | G | det | - | 0..n |  | Componentes do valor da prestação |  |  |
| xNome E Comp C 1-1 15 Nome do componente |  |  |  |  |  |  |  |  |  |
| vComp E Comp N 1-1 13v2 Valor do componente |  |  |  |  |  |  |  |  |  |
| vCompLiq E Comp N 0-1 13v2 Valor do componente sem tributos |  |  |  |  |  |  |  |  |  |
| vCompFinal E Comp N 0-1 13v2 Valor do componente bruto acrescido de IBS e CBS |  |  |  |  |  |  |  |  |  |

Página 5 / 7


<!-- página 6 -->

Projeto Conhecimento de Transporte Eletrônico NT 2027.001 – Preço Final

Grupo Totais do CTe Simplificado

|  | # |  |  | Campo |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocor. | Tam. |  | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | ... |  |  | total |  |  | G |  |  | infCte |  |  | - |  | 1-1 |  | - |  | Valores totais do CTe |
| vTPrest E total N 1-1 13v2 Valor Total da Prestação do Serviço |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| vTPrestLiq E total N 0-1 13v2 Valor Total Líquido da Prestação do Serviço sem tributos |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| vTPrestFinal E total N 0-1 13v2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Valor Total Bruto da Prestação do Serviço acrescido de IBS |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | e CBS |
| vTRec E total N 1-1 13v2 Valor total a Receber |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| vTRecLiq E total N 0-1 13v2 Valor total a Receber sem tributos |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| vTRecFinal E total N 0-1 13v2 Valor total a Receber acrescido de IBS e CBS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

Validações do CTe Simplificado

|  | Regra de Validação |  | Aplic. |  |  | cStat | Efeito |  |  | Mensagem |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Se informado pelo menos em uma viagem o vPrestFinal (tag: det\vPrestFinal), o campo Total Final da prestação deverá ser informado. (tag:total\vTPrestFinal). Obrig. 1113 Rej. Rejeição: Total Final da prestação deve ser informado |  |  |  |  |  |  |  |  |  |  |  |
| Total Final da Prestação (tag: total\vTPrestFinal) difere do somatório do valor final da prestação declarada nos itens (vPrestFinal). Obrig. 1114 Rej. Rejeição: Total Final da prestação difere do somatório dos itens |  |  |  |  |  |  |  |  |  |  |  |
| Se informado pelo menos em uma viagem o vRecLiq (tag: det\vRecLiq), o campo Total líquido a receber sem tributos deverá ser informado. (tag:total\vTRecLiq). Obrig. 1115 Rej. Rejeição: Total Líquido a receber deve ser informado |  |  |  |  |  |  |  |  |  |  |  |
| Total Líquido a Receber sem tributos (tag: total\vTRecLiq) difere do somatório do valor líquido a receber declarada nos itens (vRecLiq). Obrig. 1116 Rej. Rejeição: Total Líquido a receber difere do somatório dos itens |  |  |  |  |  |  |  |  |  |  |  |
| Se informado pelo menos em uma viagem o vRecFinal (tag: det\vRecFinal), o campo Total Final a receber deverá ser informado. (tag:total\vTRecFinal). Obrig. 1117 Rej. Rejeição: Total Final a receber deve ser informado |  |  |  |  |  |  |  |  |  |  |  |
| Total Final a Receber (tag: total\vTRecFinal) difere do somatório do valor final a receber declarada nos itens (vRecFinal). Obrig. 1118 Rej. Rejeição: Total Final a receber difere do somatório dos itens |  |  |  |  |  |  |  |  |  |  |  |

5 Alteração no CTe Complementar

O CTe do tipo complemento de valores passa a limitar em apenas um CTe referenciado para o complemento.

Validações do CTe (mod57) e CTeOS (mod 67)

|  | Regra de Validação |  | Aplic. |  |  | cStat | Efeito |  |  | Mensagem |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Se Tipo do CTe = 1 (Complementar): Rejeitar se informado mais de uma ocorrência do grupo de CTe complementado (infCteComp) Obrig. 1119 Rej. Rejeição: Permitido informar apenas um CTe complementado no CTe Complementar |  |  |  |  |  |  |  |  |  |  |  |

Revogada RV do SN (NT 2026.005)

| Regra de Validação | Aplic. | cStat | Efeit |  | Mensagem |
| --- | --- | --- | --- | --- | --- |
|  |  |  | o |  |  |
| ~~Se Tipo do CTe=1 (Complementar) e emitente com CRT~~ ~~1=Simples Nacional OU 2 = Simples Nacional, excesso sublimite~~ ~~de receita bruta OU 3 = Regime Normal com indicador de SN~~ ~~Pendente (tag tpRegimeIBSCBS = 2) OU CRT 4=Simples Nacional~~ ~~- Microempreendedor Individual – MEI:~~ ~~Quando Informados múltiplos CTes para serem~~ complementados ~~- Chaves de acesso dos CTes complementados com ano e mês~~ ~~de emissão diferentes.~~ Obrig. 909 Rej. ~~Rejeição: As chaves de acesso de todos os CTes~~ ~~complementados devem corresponder ao mesmo~~ ~~período (ano e mês).~~ |  |  |  |  |  |

Regra Obsoleta (CTe e CTeOS)

|  | Regra de Validação |  | Aplic. |  |  | cStat | Efeito |  |  | Mensagem |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ~~Se Tipo do CTe=1 (Complementar) e informados múltiplos CTe~~ ~~para serem complementados:~~ ~~A chave de acesso do CTe complementada não pode estar~~ ~~repetida no CTe complementar.~~ Obrig. 907 Rej. ~~Rejeição: CTe complementado não pode estar~~ ~~repetido no mesmo CTe Complementar.~~ |  |  |  |  |  |  |  |  |  |  |  |

Página 6 / 7

> **Riscado no original (texto retirado nesta versão):** Se Tipo do CTe=1 (Complementar) e emitente com CRT · 1=Simples Nacional OU 2 = Simples Nacional, excesso sublimite · de receita bruta OU 3 = Regime Normal com indicador de SN · Pendente (tag tpRegimeIBSCBS = 2) OU CRT 4=Simples Nacional · - Microempreendedor Individual – MEI: · Quando Informados múltiplos CTes para serem · complementados · - Chaves de acesso dos CTes complementados com ano e mês · de emissão diferentes. · Obrig. · 909 · Rej. · Rejeição: As chaves de acesso de todos os CTes · complementados devem corresponder ao mesmo · período (ano e mês). · Se Tipo do CTe=1 (Complementar) e informados múltiplos CTe · para serem complementados: · A chave de acesso do CTe complementada não pode estar · repetida no CTe complementar. · Obrig. · 907 · Rej. · Rejeição: CTe complementado não pode estar · repetido no mesmo CTe Complementar.



<!-- página 7 -->

Projeto Conhecimento de Transporte Eletrônico NT 2027.001 – Preço Final

6 Regra do valor total do DFe

| Regra de Validação | Aplic. | cStat | Efeito | Mensagem |
| --- | --- | --- | --- | --- |
| O total geral do DFe deverá ser INFORMADO com a soma do total da prestação + IBS + CBS vTotDFe = vPrest/vTPrest + gIBSCBS/vIBS + gCBS/vCBS Exceção: Até 01/03/2027 não somar IBS e CBS, usando a fórmula: vTotDFe = vPrest/vTPrest Obrig. 365 Rej. Rejeição: Total do DFe inválido |  |  |  |  |

7 Ajuste no prazo da Regra de Compras Governamentais

|  | Regra de Validação |  |  | Aplic. |  |  | cStat |  |  | Efeito |  |  | Mensagem |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Se informado o grupo de informações de compra governamental (grupo:ide\gCompraGov) e tipo do Ente (gCompraGov\tpEntGov) diferente de 5 e 6, o DFe de compra governamental deve ter alíquota de outros entes igual a zero. De 01 de março de 2027 até 2032 Para compra da união (tag: tpEnteGov = 1):  Alíquota do IBS da UF (tag: pIBSUF) deve ser igual a zero.  Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero. Para compra estadual (tag: tpEnteGov = 2):  Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero. Para compra do DF (tag: tpEnteGov = 3)  Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero. Para compra municipal (tag: tpEnte = 4)  Alíquota do IBS da UF (tag: pIBSUF) deve ser igual a zero. A partir de 2033: Para compra da união (tag: tpEnteGov = 1):  Alíquota do IBS da UF (tag: pIBSUF) deve ser igual a zero.  Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero. Para compra estadual (tag: tpEnteGov = 2):  Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero.  Alíquota do CBS (tag: pCBS) deve ser igual a zero. Para compra do DF (tag: tpEnteGov = 3)  Alíquota do IBS do Município (tag: pIBSMun) deve ser igual a zero.  Alíquota do CBS (tag: pCBS) deve ser igual a zero. Para compra municipal (tag: tpEnte = 4)  Alíquota do IBS da UF (tag: pIBSUF) deve ser igual a zero.  Alíquota do CBS (tag: pCBS) deve ser igual a zero. Obrig. 347 Rej. Rejeição: DFe de compra governamental e alíquota dos outros entes diferentes de zero. |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

Página 7 / 7
