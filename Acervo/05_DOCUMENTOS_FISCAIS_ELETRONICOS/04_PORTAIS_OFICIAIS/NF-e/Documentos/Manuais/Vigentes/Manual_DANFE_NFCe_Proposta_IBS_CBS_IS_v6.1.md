# Manual_DANFE_NFCe_Proposta_IBS_CBS_IS_v6.1

> Conversão automática do PDF original `Manual_DANFE_NFCe_Proposta_IBS_CBS_IS_v6.1.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Na conversão, linhas de tabela se partiram ou células se juntaram (páginas 2 e 33): a linha com o código pode trazer só o começo da regra, e a exceção, a condição ou o valor fica nas linhas de baixo, sem o código. Tabela sem linhas desenhadas, que a verificação não enxerga por inteiro: páginas 9, 27, 28, 36 e 37. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

> **Texto riscado sem marca.** O que o PDF risca foi retirado e não vale. Na conversão, parte desse texto ficou sem a marca ~~assim~~ (página 47) e parece vigente. Confira na linha "Riscado no original", no fim da página: ela traz o que o PDF risca ali. Na dúvida, vale o PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->

DANFE NFC-e QR-Code – Versões 2.00 e 3.00

Versão 6.1 – Dezembro/2026

Manual de Padrões


<!-- página 2 -->

|  | CONTROLE DE VERSÕES |  |
| --- | --- | --- |

| DATA | ALTERAÇÕES |
| --- | --- |
| Fevereiro/2018 | (1ª Publicação) |
| Dezembro/2019 | pág. 6 de: No DANFE NFC-e não devem ser inseridas informações que não constem do respectivo arquivo eletrônico XML da NFC-e, exceto o protocolo de autorização da NFC-e; Para: No DANFE NFC-e não devem ser inseridas informações que não constem do respectivo arquivo eletrônico XML da NFC-e, exceto as informações do XML de retorno da autorização da NFC-e (ex.: protocolo autorização, cMsg e xMsg); |
|  | pág. 10 Possibilidade de inclusão no DANFE NFC-e de informações IDs: I15, I16, I17 e I17a, tags: vFrete, vSeg, vDesc e vOutro, a critério da UF, poderem estar discriminadas por item. Adicionado modelo de DANFE NFC-e para a ocorrência. |
|  | pág. 13 de: Esta divisão é reservada para a impressão de mensagens de interesse fiscal que constem do campo informações fiscais do arquivo eletrônico da NFC-e (tag: infAdFisco). Para: Esta divisão é reservada para a impressão de mensagens de interesse fiscal que constem do campo informações fiscais do arquivo eletrônico da NFC-e (tag: infAdFisco) ou, a critério da UF, a tag x Msg contida no XML de retorno da autorização da NFC-e. |
| Março/2025 | Item 3.1.1 – Informações de Cabeçalho Inclusão de CPF como emissor de NFC-e. Item 4.4 - Geração da imagem do QR Code para NFC-e – Leiaute Versão 3.00 Inclusão da versão 3.00 do QR Code do DANFE NFC-e Item 5.3 – Relação de mensagens de validações Exclusão da denegação |
| Dezembro/2026 | Proposta de adequação do DANFE NFC-e à apresentação do IBS, CBS e IS: |
|  | opção de exibição por item, bloco de tributos destacados após o Valor a Pagar, |
|  | adequação de orientações e inclusão de exemplos ilustrativos. |

Manual de Padrões


<!-- página 3 -->

3

Sumário

1. Vigência ......................................................................................................................... 5

2. Leiaute de Impressão DANFE NFC-e ........................................................................... 6

3. Modelos de Impressão do DANFE NFC-e .................................................................... 8

3.1 Modelo do DANFE NFC-e ............................................................................................... 8

3.1.1 Divisão I - Informações do Cabeçalho ........................................................................ 9

3.1.2 Divisão II – Informações de detalhes de produtos/serviços ........................................ 9

3.1.3 Divisão III – Informações de Totais do DANFE NFC-e ............................................. 11

3.1.4 Divisão IV – Informações da consulta via chave de acesso ...................................... 14

3.1.5 Divisão V – Informações da consulta via QR Code................................................... 14

3.1.6 Divisão VI – Informações sobre o Consumidor ......................................................... 15

3.1.7 Divisão VII –Informações de Identificação da NFC-e e do Protocolo de Autorização 16

3.1.8 Divisão VIII – Área de Mensagem Fiscal .................................................................. 16

3.1.9 Divisão IX – Mensagem de Interesse do Contribuinte .............................................. 18

3.2 Exemplos de DANFE NFC-e ......................................................................................... 20

3.3 Requisitos do Papel e Margens do DANFE NFC-e ....................................................... 24

3.4 Dimensões mínimas do QR Code ................................................................................. 24

4. QR Code do DANFE NFC-e ......................................................................................... 25

4.1 Licença ......................................................................................................................... 26

4.2 Geração da imagem do QR Code para NFC-e.............................................................. 26

4.3 Geração da imagem do QR Code para NFC-e – Versão 2.00 ....................................... 26

4.3.1 Parâmetros da URL do QR Code na emissão ONLINE – Versão 2.00 .................... 27

4.3.2 Parâmetros da URL do QR Code na emissão em contingência OFFLINE – Versão

2.00 28

4.3.3 Conceito e objetivo do hash do QR Code – Versão 2.00 .......................................... 29

4.3.4 Geração do Hash do QR Code na emissão ONLINE – Versão 2.00 ........................ 29

4.3.5 Geração do Hash do QR Code na emissão em contingência OFFLINE – Versão 2.00

30

4.3.6 Exemplo de QR Code e Hash QR Code – Versão 2.00 ........................................... 30

4.4 Geração da imagem do QR Code para NFC-e – Versão 3.00 ....................................... 35

4.4.1 Parâmetros da URL do QR Code na emissão ONLINE – Versão 3.00 ..................... 36

4.4.2 Parâmetros da URL do QR Code na emissão em contingência OFFLINE – Versão

3.00 37

4.5 Configurações para QR Code ....................................................................................... 37

4.5.1 Capacidade de armazenamento ............................................................................... 37

4.5.2 Capacidade de correção de erros ............................................................................. 38

4.5.3 Tipo de caracteres .................................................................................................... 38

Manual de Padrões


<!-- página 4 -->

4

4.6 Fornecimento do CSC................................................................................................... 38

4.6.1 Outros Detalhes sobre o CSC .................................................................................. 39

4.7 Implementação no sistema do contribuinte ................................................................... 39

4.8 URL da Consulta da NFC-e via QR-Code no XML - obrigatoriedade ............................ 40

5. Consulta Pública NFC-e .............................................................................................. 41

5.1 Consulta Pública de NFC-e via Digitação de Chave de Acesso .................................... 41

5.2 Consulta Pública de NFC-e via QR Code...................................................................... 44

5.3 Tabela padronizada com os códigos e mensagens na consulta de NFC-e ................... 45

Manual de Padrões


<!-- página 5 -->

5

1. Vigência

As alterações no leiaute do DANFE NFC-e trazidas pela presente versão do

Manual serão de observância obrigatória a partir de 01/10/2018, e somente se aplica às

NFC-e emitidas na versão 4.00 ou superior do XML.

Recomenda-se que as empresas e desenvolvedores observem os seguintes

prazos para adequação da versão do leiaute de impressão do DANFE NFC-e,

especialmente no que concerne à alteração da versão do QR Code:

▪ 04/06/2018 - Início da homologação da versão 4.00 do XML para a NFC-e

▪ 02/07/2018 – Início da produção da versão 4.00 do XML para a NFC-e – início da

concomitância com a versão 1.00 do QR Code (a versão 4.00 do XML da NFC-e aceitará

as versões 1.00 e 2.00 do QR Code)

▪ 01/10/2018 – Desativação da versão 3.10 do XML para a NFC-e

▪ 01/10/2018 – Fim da concomitância com a versão 1.00 do QR Code (a versão 4.00 do

XML da NFC-e aceitará somente a versão 2.00 do QR Code)

Manual de Padrões


<!-- página 6 -->

6

2. Leiaute de Impressão DANFE NFC-e

Este capítulo descreve o leiaute de impressão do Documento Auxiliar da NFC-e

pelo contribuinte, chamado de DANFE NFC-e, assim como os requisitos mínimos do

Detalhe da Venda que poderá constar do DANFE NFC-e, a critério do consumidor final e da

UF.

Algumas considerações acerca da impressão do DANFE NFC-e:

▪ O DANFE NFC-e é um documento fiscal auxiliar, sendo apenas uma representação

simplificada em papel da transação de venda no varejo, de forma a facilitar a consulta do

documento fiscal eletrônico, no ambiente da SEFAZ, pelo consumidor final;

▪ A impressão do DANFE NFC-e é efetuada diretamente pelo aplicativo do contribuinte em

impressora comum (não fiscal), com base nas informações do arquivo eletrônico XML da

NFC-e;

▪ No DANFE NFC-e não devem ser inseridas informações que não constem do respectivo

arquivo eletrônico XML da NFC-e, exceto as informações do XML de retorno da

autorização da NFC-e (ex.: protocolo autorização, cMsg e xMsg);

▪ Até a adequação do leiaute da NFC-e para contemplar os campos específicos

dos valores finais dos produtos, fica permitida a apresentação, no DANFE NFC-

e, dos valores unitários e totais dos itens com os novos tributos incluídos,

mesmo que não correspondam diretamente aos campos existentes no XML,

desde que representem os valores efetivamente cobrados do adquirente e sejam

compatíveis com as informações da operação.

▪ Poderá ser impresso apenas o DANFE NFC-e resumido ou ecológico, sem o

detalhamento dos itens da venda, desde que a Unidade Federada permita esta opção em

sua legislação e o consumidor assim o solicite. O consumidor que aceitar receber

somente o DANFE NFC-e resumido poderá, posteriormente, solicitar ao emissor a

impressão, sem custo, do correspondente DANFE NFC-e completo. O consumidor

também poderá imprimir o DANFE NFC-e completo apresentado no portal da Secretaria

da Fazenda em resposta à consulta pública pela chave de acesso ou pela leitura do QR

Code. O prazo máximo de que dispõe o consumidor para a solicitação de impressão do

DANFE NFC-e completo (com detalhe de itens) ao emitente corresponde ao prazo de

garantia da mercadoria, segundo o código de defesa do consumidor;

▪ No DANFE NFC-e resumido, quando não houver a Divisão II, não haverá discriminação

de IBS, CBS e IS por item. Permanece prevista a apresentação dos totais desses tributos

após o Valor a Pagar, conforme este manual.

Manual de Padrões


<!-- página 7 -->

7

▪ O contribuinte emitente de NFC-e fica dispensado de enviar ou disponibilizar download

ao consumidor do arquivo XML da NFC-e, exceto se o consumidor assim o solicitar,

desde que antes de iniciada a emissão da NFC-e;

▪ A legislação estadual poderá facultar que, por opção do adquirente da mercadoria, o

DANFE NFC-e tenha sua impressão substituída pelo envio em formato eletrônico ou pelo

envio da chave de acesso do documento fiscal a qual ele se refere, ou ainda, seja

impresso apenas o DANFE NFC-e resumido, sem a impressão do detalhe dos itens de

mercadoria.

A legibilidade do texto impresso no DANFE NFC-e, assim como a durabilidade

do papel empregado, deverão ser garantidos, no mínimo, pelo prazo de (6) seis meses.

Manual de Padrões


<!-- página 8 -->

8

3. Modelos de Impressão do DANFE NFC-e

3.1 Modelo do DANFE NFC-e

Seguem abaixo nas Figuras 1A e 1B as divisões de informações que compõem o

DANFE NFC-e.

Figura 1A: Modelo DANFE NFC-e – QR Code na lateral

<!-- figura 60f42814f045 -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e com QR Code na lateral (Figura 1A)
>
> Blocos de cima para baixo, com o nome que a figura dá a cada um. Os valores são de exemplo.
>
> **1. Cabeçalho** (centralizado)
>
> - CNPJ: 00.000.000/000-99 **Razão Social da Empresa**
> - Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ
> - Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica
>
> **2. Detalhes de produtos/serviços**
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | PRODUTO | 1 | CX | 27,64 | 27,64 |
> | 085273 | PRODUTO | 3 | LT | 22,00 | 66,00 |
> | 807194 | PRODUTO | 1 | CX | 15,10 | 15,10 |
> | 046281 | PRODUTO | 1 | LT | 30,00 | 30,00 |
>
> **3. Informações de totais do DANFE NFC-e** (rótulo à esquerda, valor à direita)
>
> | Rótulo | Valor |
> |---|---|
> | Qtde. total de itens | 4 |
> | Valor total R$ | 138,74 |
> | Desconto R$ | 8,00 |
> | **Valor a Pagar R$** | **130,74** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Dinheiro | 150,74 |
> | Troco R$ | 20,00 |
>
> **4. Consulta via chave de acesso** (centralizado)
>
> - **Consulte pela Chave de Acesso em**
> - www.fazenda.rj.gov.br/nfce/consulta
> - 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000
>
> **5. Consulta via QR Code**: QR Code de exemplo, à esquerda. Os blocos 6 e 7 ficam à direita dele.
>
> **6. Informações sobre o consumidor**
>
> - **CONSUMIDOR - CPF 000.000.000-00** - nome e endereço (dado de exemplo)
>
> **7. Identificação da NFC-e**
>
> - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
> - **Protocolo de autorização:** 314 1300004001 80
> - **Data de autorização** 10/03/2015 15:03:53
>
> **8. Mensagem de interesse do contribuinte** (centralizado, no rodapé)
>
> - Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62

<!-- figura b3e8e8a3738d -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e com QR Code centralizado (Figura 1B)
>
> A figura mostra só a parte de baixo do DANFE NFC-e, tudo centralizado. Blocos de cima para baixo, com o nome que a figura dá a cada um. Os valores são de exemplo.
>
> **1. Consulta via chave de acesso**
>
> - **Consulte pela Chave de Acesso em**
> - www.fazenda.rj.gov.br/nfce/consulta
> - 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000
>
> **2. Informações sobre o consumidor**
>
> - **CONSUMIDOR - CPF 000.000.000-00**
>
> **3. Identificação da NFC-e**
>
> - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
> - **Protocolo de autorização:** 314 1300004001 80
> - **Data de autorização** 10/03/2015 15:03:53
>
> **4. Consulta via QR Code centralizado**: QR Code de exemplo, abaixo da identificação.
>
> **5. Mensagem de interesse do contribuinte**
>
> - Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62

Manual de Padrões


<!-- página 9 -->

9

Figura 1B: QR Code centralizado

3.1.1 Divisão I - Informações do Cabeçalho

O cabeçalho deverá conter as seguintes informações:

▪ CNPJ do Emitente – formatado com a máscara 99.999.999/9999-99 (ID: C02, tag: CNPJ)

ou CPF do Emitente – formatado com a máscara 999.999.999-99 (ID: C02a, tag: CPF); ▪ Razão Social ou Nome do Emitente (ID: C03, tag: xNome); ▪ Endereço Completo do Emitente sem a indicação do país ▪ Texto: “Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica”. A critério do emissor da NFC-e poderá ser incluído, no canto esquerdo desta divisão, o logotipo da empresa ou o logotipo da NFC-e.

3.1.2 Divisão II – Informações de detalhes de produtos/serviços

<!-- figura 2f410481dee4 -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Exemplo: Detalhes de produtos/serviços no DANFE NFC-e
>
> | Código | Descrição | Qtde UN | Vl Unit | Vl Total |
> |---|---|---|---|---|
> | 003277 | PRODUTO | 1 CX | 27,64 | 27,64 |
> | 085273 | PRODUTO | 3 LT | 22,00 | 66,00 |
> | 807194 | PRODUTO | 1 CX | 15,10 | 15,10 |
> | 046281 | PRODUTO | 1 LT | 30,00 | 30,00 |
>
> Uma seta com o rótulo "Detalhes de produtos/serviços" aponta para o bloco.

Figura 2: Detalhes de produtos/serviços

A divisão II (exibida na Figura 2) corresponde ao local onde poderão ser

impressas as informações de detalhamento dos produtos/serviços adquiridos. A critério da

Unidade Federada poderá ser autorizado ao emissor de NFC-e, pela legislação estadual,

imprimir o DANFE NFC-e sem o detalhamento dos itens de mercadoria/serviço, desde que o

consumidor esteja de acordo. Nessa hipótese não existirá a divisão II no DANFE NFC-e.

Caso exista a divisão II, não são reguladas as posições das informações dos

detalhes de produtos/serviços e forma de sua impressão, mas são obrigatórias, no mínimo,

as seguintes informações:

▪ Código: código do produto adotado pelo estabelecimento (ID: I02, tag: cProd);

▪ Descrição: descrição do produto (ID: I04, tag: xProd);

▪ Qtde: quantidade de unidades do produto adquiridas pelo consumidor (ID: I10, tag: qCom);

▪ Un: unidade de medida do produto (ID: I09, tag: uCom);

▪ Valor unit.: valor de uma unidade do produto (ID: I10a, tag: vUnCom);

| o Observação: Até a adequação do leiaute da NFC-e para contemplar os |  |  |
| --- | --- | --- |
|  | campos específicos dos valores finais dos produtos, o valor unitário |  |
|  | apresentado no DANFE NFC-e deverá corresponder ao preço comercial |  |
|  | anunciado ao adquirente (valor de gôndola), incluindo o IBS, a CBS e o IS, |  |
|  | quando incidentes, ainda que não corresponda ao valor informado no campo |  |
|  | vUnCom do XML da NFC-e. |  |

▪ Valor total: valor total do produto (ID: I11, tag: vProd).

Manual de Padrões


<!-- página 10 -->

10

o Observação: Até a adequação do leiaute da NFC-e para contemplar os

campos específicos dos valores finais dos produtos, o valor total apresentado no DANFE NFC-e deverá corresponder à multiplicação da quantidade comercializada pelo preço unitário anunciado ao adquirente (valor de gôndola), incluindo o IBS, a CBS e o IS, quando incidentes, ainda que não corresponda ao valor informado no campo vProd do XML da NFC-e.

<!-- figura 6e536e977410 -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e com as regras do valor unitário e do valor total por item (IBS, CBS e IS)
>
> Cabeçalho do cupom:
>
> - Quadro "LOGO da EMPRESA" à esquerda.
> - `CNPJ: 00.000.000/0000-00.` **Razão Social da Empresa**
> - `Av. da Tecnologia, 030, Centro, Rio de Janeiro, RJ`
> - `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`
>
> Itens:
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | Cadeira Est. Contemp. | 2 | Peça | 500,00 | 1.000,00 |
> | | *Frete* | | | | *25,00* |
> | | *Meramente informativo* CBS R$ 9,00 · IBS R$ 1,00 · IS R$ 1,00 | | | | |
> | 085273 | Mesa | 1 | Peça | 1.500,00 | 1.500,00 |
> | | *Desconto* | | | | *-500,00* |
> | | *Frete* | | | | *25,00* |
> | | *Meramente informativo* CBS R$ 9,45 · IBS R$ 1,05 · IS R$ 1,00 | | | | |
>
> Totais:
>
> | Linha | Valor |
> |---|---|
> | Valor dos itens | 2.500,00 |
> | Desconto total | -500,00 |
> | Frete total | 50,00 |
> | **Valor a pagar R$** | **2.050,00** |
>
> Observações ligadas por setas às colunas:
>
> - **Valor unit.** (aponta para a coluna `Vl Unit`): até a adequação do leiaute da NFC-e, o valor unitário exibido no DANFE deve corresponder ao preço comercial anunciado ao adquirente (valor de gôndola), incluindo IBS, CBS e IS, quando incidentes, ainda que não corresponda ao campo `vUnCom` do XML.
> - **Valor total** (aponta para a coluna `Vl Total`): até a adequação do leiaute da NFC-e, o valor total exibido no DANFE deve corresponder à multiplicação da quantidade comercializada pelo preço unitário anunciado ao adquirente (valor de gôndola), incluindo IBS, CBS e IS, quando incidentes, ainda que não corresponda ao campo `vProd` do XML.

Figura 2B: Detalhes de produtos/serviços - Vl Unit e Vl Total – Preço anunciado

A critério do emitente, poderão ser impressos, após a identificação e os valores

do produto e após as eventuais linhas de desconto, frete, seguro e outras despesas

atribuídas ao item, os valores da CBS, do IBS e do IS, inclusive aqueles relativos à

tributação monofásica, quando aplicáveis, conforme os respectivos campos e grupos

previstos no leiaute da NF-e e NFC-e, disponível no Manual de Orientação ao Contribuinte

(MOC)

<!-- figura b48af3db7942 -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Modelo: linha de tributos por item no DANFE NFC-e
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | Cadeira Est. Contemp. | 2 | Peça | 500,00 | 1.000,00 |
> | | *Frete* | | | | *25,00* |
> | | *Meramente informativo* CBS R$ 9,00 · IBS R$ 1,00 · IS R$ 1,00 (destacada) | | | | |
> | 085273 | Mesa | 1 | Peça | 1.500,00 | 1.500,00 |
> | | *Desconto* | | | | *-500,00* |
> | | *Frete* | | | | *25,00* |
> | | *Meramente informativo* CBS R$ 9,45 · IBS R$ 1,05 · IS R$ 1,00 (destacada) | | | | |
>
> | Linha | Valor |
> |---|---|
> | Valor dos itens | 2.500,00 |
> | Desconto total | -500,00 |
> | Frete total | 50,00 |
> | **Valor a pagar R$** | **2.050,00** |
>
> Observação que aponta para as duas linhas destacadas: **Tributos por item (meramente informativo)**. Impressão facultativa, a critério do emitente, após o item e as eventuais linhas de desconto, frete, seguro e outras despesas, contendo os valores de CBS, IBS e IS, inclusive os relativos à tributação monofásica.

Manual de Padrões


<!-- página 11 -->

11

<!-- figura 4cddf24982d9 -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Modelo: linha de tributos por item no DANFE NFC-e
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | Cadeira Est. Contemp. | 2 | Peça | 500,00 | 1.000,00 |
> | | *Frete* | | | | *25,00* |
> | | *Meramente informativo* CBS R$ 9,00 · IBS R$ 1,00 · IS R$ 1,00 (destacada) | | | | |
> | 085273 | Mesa | 1 | Peça | 1.500,00 | 1.500,00 |
> | | *Desconto* | | | | *-500,00* |
> | | *Frete* | | | | *25,00* |
> | | *Meramente informativo* CBS R$ 9,45 · IBS R$ 1,05 · IS R$ 1,00 (destacada) | | | | |
>
> | Linha | Valor |
> |---|---|
> | Valor dos itens | 2.500,00 |
> | Desconto total | -500,00 |
> | Frete total | 50,00 |
> | **Valor a pagar R$** | **2.050,00** |
>
> Observação que aponta para as duas linhas destacadas: **Tributos por item (meramente informativo)**. Impressão facultativa, a critério do emitente, após o item e as eventuais linhas de desconto, frete, seguro e outras despesas, contendo os valores de CBS, IBS e IS, inclusive os relativos à tributação monofásica.

Figura 2C: Detalhes de produtos/serviços com tributos informativos

Poderão ser omitidos os tributos que não incidirem ou que não possuírem

valores no XML. Os valores devem corresponder aos campos tributários informados para

cada item, sem estimativas adicionais.

A expressão “Meramente informativo” refere-se à apresentação adicional do

destaque tributário, sem caracterizar cobrança autônoma ou acréscimo ao preço. O tributo já

integra o valor exibido ao consumidor, sua informação não poderá ser somada novamente

ao total do item.

As informações de valores devem ter as casas decimais separadas por vírgula e

ser utilizado ponto para a indicação de milhar.

3.1.3 Divisão III – Informações de Totais do DANFE NFC-e

<!-- figura e3a0d7610272 -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Modelo: informações de totais do DANFE NFC-e
>
> | Linha | Valor |
> |---|---|
> | Qtde. total de itens | 4 |
> | Valor total R$ | 138,74 |
> | Desconto R$ | 8,00 |
> | **Valor a Pagar R$** | **130,74** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Dinheiro | 150,74 |
> | Troco R$ | 20,00 |
>
> Uma seta identifica este bloco como "Informações de totais do DANFE NFC-e".

Figura 3: informações de totais do DANFE NFC-e

Esta divisão define os totais que deverão ser impressos no DANFE NFC-e de

acordo com o detalhamento abaixo:

▪ Qtde. Total de Itens: somatório da quantidade de itens (observação: a quantidade de

itens refere-se à quantidade de itens de produtos/serviços distintos na NFC-e não

guardando qualquer relação com a soma de quantidade de produtos/serviços);

▪ Valor Total R$: somatório dos valores totais dos itens;

o Os valores apresentados como “Valor Total R$” e “Valor a Pagar R$”

devem permanecer conciliados com os totais do XML, observadas as

Manual de Padrões


<!-- página 12 -->

12

disposições das Notas Técnicas aplicáveis à composição do preço e à

inclusão de IBS, CBS e IS.

▪ Acréscimos (frete, seguro e outras despesas) /Desconto R$: somatório dos valores

dos itens dos acréscimos (frete, seguro e outras despesas) e dos descontos (deve ser

impressa a linha apenas se existir acréscimo ou desconto)) (IDs: W08, W09, W10 e W15,

tags: vFrete, vSeg, vDesc e vOutro);

OBS 1.: Estas informações, a critério da UF, podem estar discriminadas por item (IDs: I15, -

I16, I17 e I17a, tags: vFrete, vSeg, vDesc e vOutro).

<!-- figura 802135b966eb -->

> **[Figura, página 12, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e completo, com desconto e frete por item (via empresa)
>
> Blocos, de cima para baixo:
>
> 1. Cabeçalho: quadro "LOGO da EMPRESA" à esquerda; `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; `Av. da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
> 2. Itens:
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | Cadeira Est. Contemp. | 2 | Peça | 500,00 | 1.000,00 |
> | | *Frete* | | | | 25,00 |
> | 085273 | Mesa | 1 | Peça | 1.500,00 | 1.500,00 |
> | | *Desconto* | | | | -500,00 |
> | | *Frete* | | | | 25,00 |
>
> 3. Totais e pagamento:
>
> | Linha | Valor |
> |---|---|
> | Qtde. total de itens | 2 |
> | Valor total R$ | 2.500,00 |
> | Desconto total R$ | -500,00 |
> | Frete total R$ | 50,00 |
> | **Valor a Pagar R$** | **2.050,00** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Cartão de crédito | 1.050,00 |
> | Cartão de crédito | 1.000,00 |
>
> 4. Consulta, centralizada: **Consulte pela Chave de Acesso em**; `www.fazenda.rj.gov.br/nfce/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 5. QR Code de exemplo à esquerda e, à direita dele:
>    - **CONSUMIDOR** `CPF: 099.999.999-99 - Rua Dois de Fevereiro, 30, Icaraí - Niterói - RJ - CEP: 88.999-999`
>    - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
>    - **Via empresa**
>    - **Protocolo de autorização:** 314 1300004001 80
>    - **Data de autorização** 10/03/2015 15:03:53
> 6. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012) - Total R$200,00`.

Figura C: DANFE NFC-e

OBS. 2: Até a adequação do leiaute da NFC-e para contemplar os campos específicos

dos valores finais dos produtos, os valores de acréscimos (frete, seguro e outras

despesas) e descontos apresentados no DANFE NFC-e deverão considerar os efeitos do

IBS, da CBS e do IS, quando incidentes, ainda que não coincidam com os respectivos

valores informados no XML da NFC-e. Essas diferenças deverão se limitar aos valores

intermediários da operação, de modo que o valor final apresentado no DANFE NFC-e

corresponda ao valor efetivamente cobrado do adquirente e, quando informado, ao

campo vNFTot do XML da NFC-e.

Manual de Padrões


<!-- página 13 -->

13

<!-- figura 64a3861c4a7c -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e com acréscimos e descontos discriminados por item (IBS, CBS e IS)
>
> Cabeçalho: quadro "LOGO da EMPRESA"; `CNPJ: 00.000.000/0000-00.` **Razão Social da Empresa**; `Av. da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | Cadeira Est. Contemp. | 2 | Peça | 500,00 | 1.000,00 |
> | | *Desconto* (destacado) | | | | *-50,00* |
> | | *Frete* (destacado) | | | | *25,00* |
> | | *Meramente informativo* CBS R$ 9,00 · IBS R$ 1,00 · IS R$ 1,00 | | | | |
> | 085273 | Mesa | 1 | Peça | 1.500,00 | 1.500,00 |
> | | *Desconto* (destacado) | | | | *-500,00* |
> | | *Frete* (destacado) | | | | *25,00* |
> | | *Meramente informativo* CBS R$ 9,45 · IBS R$ 1,05 · IS R$ 1,00 | | | | |
>
> | Linha | Valor |
> |---|---|
> | Valor dos itens | 2.500,00 |
> | Desconto total | -550,00 |
> | Frete total | 50,00 |
> | **Valor a pagar R$** | **2.000,00** |
>
> Observações:
>
> - **Acréscimos (frete, seguro e outras despesas) / Desconto R$:** (aponta para as linhas destacadas) podem ser discriminados por item (IDs: I15, I16, I17 e I17a, tags: `vFrete`, `vSeg`, `vDesc` e `vOutro`).
> - **OBS.:** Até a adequação do leiaute da NFC-e para contemplar os campos específicos dos valores finais dos produtos, os valores de acréscimos (frete, seguro e outras despesas) e descontos apresentados por item no DANFE NFC-e deverão considerar os efeitos do IBS, da CBS e do IS, quando incidentes, de forma que o valor final do item corresponda ao preço efetivamente cobrado do adquirente, ainda que não coincidam com os respectivos valores informados no XML da NFC-e.
>
> Exemplo (item 1):
>
> - **Valor unit. (Vl Unit):** R$ 500,00 (valor de gôndola, já com IBS, CBS e IS).
> - **Valor total do produto (Vl Total):** R$ 1.000,00 (2 x 500,00).
> - **Acréscimo – Frete:** R$ 25,00 (com os tributos, se incidentes).
> - **Desconto:** R$ -50,00 (com os tributos, se incidentes).
> - **Valor final do item:** R$ 975,00 (1.000,00 + 25,00 - 50,00).

Figura D: DANFE NFC-e – Frete, Seguro, Desconto, Outras Despesas – Valores Anunciados

▪ Valor a Pagar R$: valor final da operação, considerando o somatório dos valores totais

dos itens, acrescido do frete, seguro e outras despesas e deduzidos os descontos, com a

inclusão do IBS, da CBS e do IS, quando incidentes, sem duplicidade de valores.

OBS.: O valor apresentado como “Valor a Pagar R$” deverá corresponder ao valor

efetivamente cobrado do adquirente e, quando informado o campo vNFTot no XML da NFC-

e, deverá ser igual ao valor nele registrado. A partir da obrigatoriedade de preenchimento do

campo vNFTot, essa correspondência deverá ser observada em todas as operações

abrangidas pela exigência.

<!-- figura 76d983fdf7ee -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Modelo: quadro "Tributos meramente informativos" do DANFE NFC-e (CBS, IBS e IS)
>
> Trecho do cupom, de cima para baixo:
>
> | Linha | Valor |
> |---|---|
> | **Valor a pagar R$** | **2.050,00** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Cartão de crédito | 1.050,00 |
> | Cartão de crédito | 1.000,00 |
>
> Quadro destacado, logo abaixo das formas de pagamento:
>
> - **TRIBUTOS MERAMENTE INFORMATIVOS** (Já incluídos no valor a pagar)
> - Linha 1: **CBS R$** 18,45 | **IBS UF R$** 1,03 | **IBS Mun R$** 1,02 | **IS R$** 2,00
> - Linha 2: **CBS Monof.** R$ 0,00 | **IBS UF Monof.** R$ 0,00 | **IBS Mun Monof.** R$ 0,00
> - Valores exibidos apenas para transparência tributária. Não alteram o valor total da NF-e nem o valor a pagar.
>
> Depois do quadro: **Consulte pela Chave de Acesso em** `www.fazenda.rj.gov.br/nfce/consulta` e a chave de acesso em zeros.
>
> Observação que aponta para o quadro: **Tributos totais da operação (meramente informativo)**. Impressão obrigatória, com o total de CBS, IBS e IS da operação, inclusive os valores relativos à tributação monofásica.

<!-- figura df047cae84f9 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Modelo: quadro "Tributos meramente informativos" do DANFE NFC-e, com ICMS
>
> Trecho do cupom, de cima para baixo:
>
> | Linha | Valor |
> |---|---|
> | **Valor a pagar R$** | **2.050,00** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Cartão de crédito | 1.050,00 |
> | Cartão de crédito | 1.000,00 |
>
> Quadro destacado, logo abaixo das formas de pagamento:
>
> - **TRIBUTOS MERAMENTE INFORMATIVOS** (Já incluídos no valor a pagar)
> - Linha 1: **ICMS** R$ 24,30 | **CBS** R$ 18,45 | **IBSUF** R$ 1,23 | **IBSMun** R$ 0,82 | **IS** R$ 2,00
> - Linha 2: **CBS Monof.** R$ 0,00 | **IBSUF Monof.** R$ 0,00 | **IBSMun Monof.** R$ 0,00
> - Valores exibidos apenas para transparência tributária. Não alteram o valor total da NF-e nem o valor a pagar.
>
> Depois do quadro começa o bloco **Consulte pela Chave de Acesso em** (cortado).
>
> Observação que aponta para o quadro: **Tributos totais da operação (meramente informativo)**. Impressão obrigatória, com o total de ICMS, CBS, IBSUF, IBSMun e IS da operação, inclusive os valores relativos à tributação monofásica.

Figura E: DANFE NFC-e – Tributos Totais

Manual de Padrões


<!-- página 14 -->

14

▪ Imediatamente após a linha “Valor a Pagar R$”, e formas de pagamento, deverá ser

apresentado o bloco “TRIBUTOS MERAMENTE INFORMATIVOS”, contendo os totais de

IBS, CBS e IS, conforme os valores correspondentes informados no XML. A exibição dos

tributos por item permanece facultativa.

▪ Caso não haja valor informado para determinado tributo, sua linha poderá ser omitida.

Não se deve exibir valor fictício, tributo não informado no XML ou uma rubrica estimada

em substituição ao valor efetivamente destacado.

▪ Forma de Pagamento: forma na qual o pagamento da NFC-e foi efetuado (podem

ocorrer mais de uma forma de pagamento, devendo nesse caso ser indicado o montante

parcial do pagamento para a respectiva forma. Exemplo: em dinheiro, em cheque etc (ID:

YA02, tag: tPag);

▪ Valor Pago: valor pago efetivamente em cada forma de pagamento (ID: YA03, tag:

vPag);

▪ Troco: valor do troco (ID:YA09, tag: vTroco).

As informações de valores devem ter as casas decimais separadas por vírgula e

ser utilizado ponto para a indicação de milhar.

A informação do troco será obrigatória a partir da nova versão do leiaute da

NFC-e, conforme NT 2016.002.

3.1.4 Divisão IV – Informações da consulta via chave de acesso

Esta divisão contém as informações referentes à consulta NFC-e. Deve iniciar

com o texto “Consulte pela Chave de Acesso em” seguido do endereço eletrônico para

consulta pública da NFC-e no Portal da Secretaria da Fazenda da Unidade Federada do

contribuinte (endereços disponíveis no Portal Nacional da NFC-e - http://NFC-e.encat.org/

na opção "Consumidor" - "Consulte sua Nota"), e a chave de acesso impressa em 11 blocos

de quatro dígitos, com um espaço entre cada bloco.

A URL da consulta chaves de acesso da NFC-e deve constar do arquivo XML da

NFC-e, no campo destinado às Informações Suplementares da Nota Fiscal (tag ZX-03).

3.1.5 Divisão V – Informações da consulta via QR Code

A divisão V corresponde à área de impressão do QR Code no DANFE NFC-e. A

imagem do QR Code poderá ser impressa à esquerda das informações exigidas nas

Divisões VI e VII, conforme figura 4, ou centralizada, conforme figura 5, e deve ter tamanho

mínimo 25mm x 25mm, sendo 22mm de conteúdo para 3mm de margem segura (quiet

Manual de Padrões


<!-- página 15 -->

15

zone). Para dimensões superiores a 25mm, considerar a margem segura de 10% da

dimensão total.

<!-- figura 2e643b1ba838 -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Modelo: parte inferior do DANFE NFC-e, com QR Code, consumidor e identificação da nota
>
> Blocos, de cima para baixo:
>
> 1. Centralizado: **Consulte pela Chave de Acesso em**; `www.fazenda.rj.gov.br/nfce/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 2. QR Code à esquerda. Legenda: "Consulta via QR Code à esquerda".
> 3. À direita do QR Code:
>    - **CONSUMIDOR - CPF 000.000.000-00** - (nome de exemplo) - Rua Esperança, 100, Bairro Maré, Guarujá - SP. Legenda: "Informações sobre o consumidor".
>    - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
>    - **Protocolo de autorização:** 314 1300004001 80. Legenda: "Identificação da NFC-e".
>    - **Data de autorização** 10/03/2015 15:03:53
> 4. Rodapé, abaixo do QR Code: `Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62`. Legenda: "Mensagem de interesse do contribuinte".

Figura 4: layout DANFE NFC-eQR Code à esquerda

<!-- figura 10c63d7e41ab -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e com QR Code centralizado (Figura 1B)
>
> A figura mostra só a parte de baixo do DANFE NFC-e, tudo centralizado. Blocos de cima para baixo, com o nome que a figura dá a cada um. Os valores são de exemplo.
>
> **1. Consulta via chave de acesso**
>
> - **Consulte pela Chave de Acesso em**
> - www.fazenda.rj.gov.br/nfce/consulta
> - 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000
>
> **2. Informações sobre o consumidor**
>
> - **CONSUMIDOR - CPF 000.000.000-00**
>
> **3. Identificação da NFC-e**
>
> - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
> - **Protocolo de autorização:** 314 1300004001 80
> - **Data de autorização** 10/03/2015 15:03:53
>
> **4. Consulta via QR Code centralizado**: QR Code de exemplo, abaixo da identificação.
>
> **5. Mensagem de interesse do contribuinte**
>
> - Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62

Figura 5: layout DANFE NFC-eQR Code centralizado

3.1.6 Divisão VI – Informações sobre o Consumidor

Nesta Divisão deve ser informada a identificação do consumidor no DANFE

NFC-e, à direita ou antes da Divisão V, conforme exemplo nas figuras 4 ou 5. Deverá

constar uma das seguintes opções, em caixa alta, conforme o caso: “CONSUMIDOR CNPJ:”

e o respectivo CNPJ (ID: E02, tag: CNPJ); “CONSUMIDOR CPF:” e o respectivo CPF (ID:

E03, tag: CPF); ou “CONSUMIDOR Id. Estrangeiro:” e a respectiva identificação do

estrangeiro (ID: E03a, tag: idEstrangeiro), como passaporte, ou documento de identificação

do respectivo país. As informações de CNPJ, CPF ou de identificação de estrangeiro

somente deverão ser impressas se constarem do arquivo eletrônico da NFC-e em

decorrência de NFC-e de valor igual ou superior a R$ 10.000,00 (valor que poderá ser

Manual de Padrões


<!-- página 16 -->

16

menor, a critério da UF - http://NFC-e.encat.org/desenvolvedor/regras-de-validacao/), NFC-e

para entrega em domicílio ou atendendo pedido de identificação do consumidor.

Poderá ser incluído nesta divisão também o nome do consumidor e/ou seu

endereço. No caso de emissão de NFC-e com entrega em domicílio é obrigatória a

impressão do nome do consumidor e do endereço de entrega.

Na hipótese de o consumidor não desejar ser identificado, e em se tratando de

NFC-e de valor inferior a R$ 10.000,00 (valor a critério da UF) e que não se refira a entrega

em domicílio, deverá ser impressa apenas nesta divisão a mensagem “CONSUMIDOR NÃO

IDENTIFICADO”.

3.1.7 Divisão VII –Informações de Identificação da NFC-e e do Protocolo de Autorização

As informações da divisão VII deverão ser impressas em uma das formas

indicadas nas figuras 4 ou 5, devendo conter:

▪ Número da NFC-e (ID: B08, tag: nNF)

▪ Série da NFC-e (ID: B07, tag: serie)

▪ Data e Hora de Emissão da NFC-e (ID: B09, tag: dhEmi), convertida para o horário local

(apesar da data de emissão constar no arquivo XML da NFC-e em formato UTC, esta

data deverá ser impressa no DANFE NFC-e sempre convertida para o horário local)

▪ O texto “Protocolo de autorização:” seguido do número do protocolo de autorização (ID:

PR09, tag: nProt) obtido para NFC-e e a data e hora da autorização (ID: PR08, tag:

dhRecbto). A data de autorização é fornecida pela SEFAZ no formato UTC e deve ser

impressa no DANFE NFC-e convertida para o horário local. No caso de emissão em

contingência a informação sobre o protocolo de autorização será suprimida.

3.1.8 Divisão VIII – Área de Mensagem Fiscal

Esta divisão é reservada para a impressão de mensagens de interesse fiscal que

constem do campo informações fiscais do arquivo eletrônico da NFC-e (tag: infAdFisco) ou,

a critério da UF, a tag x Msg contida no XML de retorno da autorização da NFC-e.

Na hipótese de emissão de NFC-e em contingência é obrigatório imprimir em

destaque o texto em duas linhas: “EMITIDA EM CONTINGÊNCIA Pendente de autorização”.

O texto deve ser exibido em dois locais no documento:

▪ Abaixo do cabeçalho (divisão I): centralizado em duas linhas, entre bloco de linhas,

conforme imagem a seguir.

Manual de Padrões


<!-- página 17 -->

17

▪ Abaixo da identificação da NFC-e (divisão VII) em duas linhas, conforme imagem a

seguir.

<!-- figura 81368f80be82 -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e em contingência off-line, nas duas disposições do QR Code (via consumidor)
>
> A figura mostra dois modelos lado a lado com o mesmo conteúdo. Nos dois, setas marcam as duas áreas em que a contingência é impressa, com a legenda "Área de mensagem fiscal -contingência-".
>
> Partes comuns, de cima para baixo:
>
> 1. Cabeçalho: logotipo da NFC-e à esquerda; `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; `Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
> 2. **Primeira área de mensagem fiscal**, faixa com fundo cinza entre o cabeçalho e os itens: **EMITIDA EM CONTINGÊNCIA** e, abaixo, **Pendente de autorização**.
> 3. Itens:
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | PRODUTO | 1 | CX | 27,64 | 27,64 |
> | 085273 | PRODUTO | 3 | LT | 22,00 | 66,00 |
> | 807194 | PRODUTO | 1 | CX | 15,10 | 15,10 |
> | 046281 | PRODUTO | 1 | LT | 30,00 | 30,00 |
>
> 4. Totais e pagamento:
>
> | Linha | Valor |
> |---|---|
> | Qtde. total de itens | 6 |
> | Valor total R$ | 138,74 |
> | Desconto R$ | 8,00 |
> | Frete R$ | 10,00 |
> | **Valor a Pagar R$** | **140,74** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Dinheiro | 150,74 |
> | Troco R$ | 10,00 |
>
> 5. Consulta, centralizada: **Consulte pela Chave de Acesso em**; `http://nfce.fazenda.rj.gov.br/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
>
> Modelo da esquerda (QR Code ao lado das informações):
>
> 6. QR Code à esquerda e, à direita dele:
>    - **CONSUMIDOR** - CPF 000.000.000-00 - (nome de exemplo) - Rua Esperança, 100, Bairro Maré, Guarujá - SP
>    - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53** e, abaixo, **Via consumidor**
>    - **Segunda área de mensagem fiscal**: **EMITIDA EM CONTINGÊNCIA** e, abaixo, Pendente de autorização
> 7. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62`.
>
> Modelo da direita (QR Code abaixo das informações, tudo centralizado):
>
> 6. **CONSUMIDOR** - CPF 000.000.000-00 - (nome de exemplo) - Rua Esperança, 100, Bairro Maré, Guarujá - SP
> 7. **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53 - Via consumidor**
> 8. **Segunda área de mensagem fiscal**: **EMITIDA EM CONTINGÊNCIA** e, abaixo, Pendente de autorização
> 9. QR Code
> 10. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62`.

Figura 6: DANFE NFC-e emitida em contingência

Ainda na hipótese de contingência, deverá ser impressa uma segunda via do

DANFE NFC-e que deverá permanecer a disposição do Fisco no estabelecimento até que

tenha sido transmitida e autorizada a respectiva NFC-e emitida em contingência. Essa

obrigação poderá, a critério da Unidade Federada, ser dispensada. Alternativamente à

impressão da segunda via do DANFE NFC-e quando de emissão em contingência, o

contribuinte poderá optar pela guarda eletrônica, em local seguro, do respectivo arquivo

XML da NFC-e que deve possibilitar impressão do respectivo DANFE NFC-e para

apresentação ao fisco quando solicitado.

Para poder fazer uso desta opção de guarda eletrônica do arquivo XML emitido

em contingência, deverá, previamente, lavrar termo no livro Registro de Utilização de

Documentos Fiscais e Termos de Ocorrência - modelo 6, ou formalizar declaração de opção

segundo disciplina que vier a ser estabelecida por sua Unidade Federada, assumindo total

responsabilidade pela guarda do arquivo e declarando ter ciência que não poderá,

posteriormente, alegar problemas técnicos para justificar a eventual perda desta informação

eletrônica que está sob sua posse, assumindo as consequências legais porventura cabíveis.

Para qualquer NFC-e emitida em ambiente de homologação é obrigatório

imprimir nesta área, de forma centralizada e em caixa alta, o seguinte texto: “EMITIDA EM

AMBIENTE DE HOMOLOGAÇÃO – SEM VALOR FISCAL”.

Manual de Padrões


<!-- página 18 -->

18

No caso de emissão de NFC-e em contingência, a 2ª via do DANFE NFC-e

deverá ser identificada com a impressão ao lado da data e hora da emissão do texto “Via do

Estabelecimento”.

3.1.9 Divisão IX – Mensagem de Interesse do Contribuinte

Esta divisão corresponde à parte final do DANFE NFC-e e se refere à área em

que poderão ser impressas mensagens de interesse do contribuinte que façam parte do

arquivo eletrônico da NFC-e no campo informações complementares do contribuinte (ID:

Z03, tag: infCpl).

Caso o contribuinte queira imprimir, no mesmo papel do DANFE NFC-e,

mensagens institucionais ou outras informações que não estejam no arquivo XML da NFC-e,

as mesmas deverão ser apresentadas logo após o final do DANFE NFC-e (imediatamente

após a divisão IX de mensagem de interesse do contribuinte).

3.1.9.1 Informações exigidas pela Lei Federal nº 12.741/2012

A critério do emissor da NFC-e poderão ser impressas na área de mensagem de

interesse do contribuinte (divisão IX) as informações exigidas pela Lei Federal nº 12.741, de

10 de dezembro de 2012, que trata da discriminação da carga tributária nos documentos

fiscais. No leiaute atual da NF-e e NFC-e existe apenas um campo de valor total de tributos

por item de mercadoria (campo 183a – vTotTrib) e um campo de valor total de tributos no

documento fiscal (campo 341a – vTotTrib).

Esses campos não são de preenchimento obrigatório, e têm natureza informativa

ao consumidor sobre a carga tributária total do produto ou serviço, e portanto, não é

possível ser feita qualquer validação com relação a soma de tributos destacados na NF-e ou

NFC-e.

A informação de carga tributária aproximada da Lei Federal nº 12.741/2012

(vTotTrib) não se confunde com o bloco de valores destacados de IBS, CBS e IS. Ambas

podem coexistir no DANFE NFC-e, sem somatório entre si e sem duplicação de valores na

apuração do Valor a Pagar.

Fica facultado ao contribuinte emissor de NFC-e que assim desejar, imprimir

também na divisão II do detalhe de produtos/serviços o valor total de carga tributária por

item de mercadoria.

Também é importante ressaltar que, alternativamente à impressão de

informação no documento fiscal, a lei 12.741/12 possibilita a empresa que detalhe a carga

Manual de Padrões


<!-- página 19 -->

19

tributária por produto por meio de painel afixado ou meio eletrônico disponível ao

consumidor no estabelecimento.

Manual de Padrões


<!-- página 20 -->

20

3.2 Exemplos de DANFE NFC-e

Para facilitar aos emissores e aos desenvolvedores de NFC-e apresentamos a

seguir alguns exemplos hipotéticos de DANFE NFC-e.

.

Exemplo 0A: DANFE NFC-e completo com tributos informativos no item (exibição

facultativa) e totais após Valor a Pagar.

<!-- figura fa76196f1d0d -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e completo com ICMS, CBS e IBS por item e no total (via do consumidor)
>
> Blocos, de cima para baixo:
>
> 1. Cabeçalho: quadro "LOGO da EMPRESA" à esquerda; `CNPJ: 00.000.000/0000-00` **Razão Social da Empresa**; `Av. da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; **Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica**.
> 2. Itens:
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | Cadeira Est. Contemp. | 2 | Peça | 500,00 | 1.000,00 |
> | | *Frete* | | | | *25,00* |
> | | *Meramente informativo* ICMS R$ 12,15 · CBS R$ 9,00 · IBS R$ 1,00 | | | | |
> | 085273 | Mesa | 1 | Peça | 1.500,00 | 1.500,00 |
> | | *Desconto* | | | | *-500,00* |
> | | *Frete* | | | | *25,00* |
> | | *Meramente informativo* ICMS R$ 12,15 · CBS R$ 9,45 · IBS R$ 1,05 | | | | |
>
> 3. Totais e pagamento:
>
> | Linha | Valor |
> |---|---|
> | Valor dos itens | 2.500,00 |
> | Desconto total | -500,00 |
> | Frete total | 50,00 |
> | **Valor a pagar R$** | **2.050,00** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Cartão de crédito | 1.050,00 |
> | Cartão de crédito | 1.000,00 |
>
> 4. Quadro **TRIBUTOS MERAMENTE INFORMATIVOS** (não compõem o valor a pagar): **ICMS R$** 24,30 | **CBS R$** 18,45 | **IBS R$** 2,05. Texto do quadro: "Valores exibidos apenas para transparência tributária. Não alteram o valor total da NF-e nem o valor a pagar."
> 5. Consulta, centralizada: **Consulte pela Chave de Acesso em**; `www.fazenda.rj.gov.br/nfce/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 6. QR Code de exemplo à esquerda e, à direita dele:
>    - **CONSUMIDOR** `CNPJ: 00.000.000/0000-00`, Rua do Consumidor, 123, Icaraí - Niterói - RJ, CEP: 88.999-999
>    - **NFC-e nº 000000001 Série 001 10/03/2025** 15:03:53
>    - Via do consumidor
>    - **Protocolo de autorização:** 314 1300004001 80
>    - **Data de autorização:** 10/03/2025 15:03:53
> 7. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012) - Total R$200,00 10% Federal 40% Estadual 30% Municipal 30%`.

Exemplo 1: DANFE NFC-e normal com vários itens e sem identificação do consumidor

DANFE NFC-e completo

Manual de Padrões


<!-- página 21 -->

21

<!-- figura 5bc4df0cddb7 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e completo, consumidor não identificado
>
> Blocos, de cima para baixo:
>
> 1. Cabeçalho centralizado: `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; `Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
> 2. Itens:
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | PRODUTO | 1 | CX | 27,64 | 27,64 |
> | 085273 | PRODUTO | 3 | LT | 22,00 | 66,00 |
> | 807194 | PRODUTO | 1 | CX | 15,10 | 15,10 |
> | 046281 | PRODUTO | 1 | LT | 30,00 | 30,00 |
>
> 3. Totais e pagamento:
>
> | Linha | Valor |
> |---|---|
> | Qtde. total de itens | 4 |
> | Valor total R$ | 138,74 |
> | Desconto R$ | 8,00 |
> | **Valor a Pagar R$** | **130,74** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Dinheiro | 150,74 |
> | Troco R$ | 20,00 |
>
> 4. Consulta, centralizada: **Consulte pela Chave de Acesso em**; `www.fazenda.rj.gov.br/nfce/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 5. QR Code de exemplo à esquerda e, à direita dele:
>    - **CONSUMIDOR NÃO IDENTIFICADO**
>    - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
>    - **Protocolo de autorização:** 314 1300004001 80
>    - **Data de autorização** 10/03/2015 15:03:53
> 6. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62`.

DANFE NFC-e Resumido

<!-- figura f60d98aadda1 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e resumido (sem o detalhe dos itens), com consumidor identificado
>
> Blocos, de cima para baixo, tudo centralizado salvo os totais:
>
> 1. Cabeçalho: `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; `Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
> 2. Totais e pagamento (não há lista de itens):
>
> | Linha | Valor |
> |---|---|
> | Qtde. total de itens | 4 |
> | Valor total R$ | 138,74 |
> | Desconto R$ | 8,00 |
> | **Valor a Pagar R$** | **130,74** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Dinheiro | 150,74 |
> | Troco R$ | 20,00 |
>
> 3. Consulte pela Chave de Acesso em `www.fazenda.rj.gov.br/nfce/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 4. **CONSUMIDOR** - CPF 000.000.000-00 - (nome de exemplo) - Rua Esperança, 100, Bairro Maré, Guarujá - SP.
> 5. **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
> 6. **Protocolo de autorização:** 314 1300004001 80
> 7. **Data de autorização** 10/03/2015 15:03:53
> 8. QR Code de exemplo, centralizado, abaixo das informações.
> 9. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62`.

Exemplo 2: DANFE NFC-e normal com 2 itens, 2 formas de pagamento, desconto, frete (ou

taxa de entrega), entrega em domicílio e com identificação do consumidor (com endereço

entrega)

Manual de Padrões


<!-- página 22 -->

22

DANFE NFC-e completo

<!-- figura da27e626f50e -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e completo com logotipo, desconto e frete nos totais (via empresa)
>
> Blocos, de cima para baixo:
>
> 1. Cabeçalho: quadro "LOGO da EMPRESA" à esquerda; `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; `Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
> 2. Itens (como impresso na figura):
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | Cadeira Est. Comtemp. | 2 | Peça | 500,00 | 1.000,00 |
> | 085273 | Mesa | 1 | Peça | 1.500,00 | 1.000,00 |
>
> 3. Totais e pagamento:
>
> | Linha | Valor |
> |---|---|
> | Qtde. total de itens | 2 |
> | Valor total R$ | 2.500,00 |
> | Desconto R$ | 500,00 |
> | Frete R$ | 50,00 |
> | **Valor a Pagar R$** | **2.050,00** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Cartão de crédito | 1.050,00 |
> | Cartão de crédito | 1.000,00 |
>
> 4. Consulta, centralizada: **Consulte pela Chave de Acesso em**; `www.fazenda.rj.gov.br/nfce/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 5. QR Code de exemplo à esquerda e, à direita dele:
>    - **CONSUMIDOR** `CPF: 099.999.999-99 - Rua Dois de Fevereiro, 30, Icaraí - Niterói - RJ - CEP: 88.999-999`
>    - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
>    - **Via empresa**
>    - **Protocolo de autorização:** 314 1300004001 80
>    - **Data de autorização** 10/03/2015 15:03:53
> 6. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012) - Total R$200,00 10% Federal 40% Estadual 30% Municipal 30%`.

<!-- figura 03cf1d94cfe4 -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e resumido (sem o detalhe dos itens), com desconto e frete (via consumidor)
>
> Blocos, de cima para baixo, tudo centralizado salvo os totais:
>
> 1. Cabeçalho: `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; `Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
> 2. Totais e pagamento (não há lista de itens):
>
> | Linha | Valor |
> |---|---|
> | Qtde. total de itens | 2 |
> | Valor total R$ | 2.500,00 |
> | Desconto R$ | 500,00 |
> | Frete R$ | 50,00 |
> | **Valor a Pagar R$** | **2.050,00** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Cartão de crédito | 1.050,00 |
> | Cartão de crédito | 1.000,00 |
>
> 3. Consulte pela Chave de Acesso em `www.fazenda.rj.gov.br/nfce/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 4. **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
> 5. **Via consumidor**
> 6. **CONSUMIDOR** `CPF: 099.999.999-99 - Rua Dois de Fevereiro, 30, Icaraí - Niterói - RJ - CEP: 88.999-999`
> 7. **Protocolo de autorização:** 314 1300004001 80
> 8. **Data de autorização** 10/03/2015 15:03:53
> 9. QR Code de exemplo, centralizado, abaixo das informações.
> 10. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012) - Total R$200,00 10% Federal 40% Estadual 30% Municipal 30%`.

DANFE NFC-e Resumido

Manual de Padrões


<!-- página 23 -->

23

Exemplo 3: DANFE NFC-e com Logo da Empresa, NFC-e Contingência com 2 itens, 2

formas de pagamento e com identificação do consumidor

Via Consumidor

<!-- figura dd8f3013c48f -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e emitido em contingência (via consumidor)
>
> Blocos, de cima para baixo:
>
> 1. Cabeçalho: quadro "LOGO da EMPRESA" à esquerda; `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; `Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
> 2. Faixa com fundo cinza, entre o cabeçalho e os itens: **EMITIDA EM CONTINGÊNCIA** e, abaixo, **Pendente de autorização**.
> 3. Itens (como impresso na figura):
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | Tablet | 2 | Peça | 500,00 | 1.000,00 |
> | 085273 | Smartphone | 1 | Peça | 1.500,00 | 1.000,00 |
>
> 4. Totais e pagamento:
>
> | Linha | Valor |
> |---|---|
> | Qtde. total de itens | 2 |
> | Valor total R$ | 2.500,00 |
> | Desconto R$ | 500,00 |
> | **Valor a Pagar R$** | **2.000,00** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Cartão de crédito | 1.000,00 |
> | Cartão de crédito | 1.000,00 |
>
> 5. Consulta, centralizada: **Consulte pela Chave de Acesso em**; `www.fazenda.rj.gov.br/nfce/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 6. QR Code de exemplo à esquerda e, à direita dele:
>    - **CONSUMIDOR** `CNPJ: 99.999.999/00001-99`
>    - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
>    - **Via consumidor**
>    - **EMITIDA EM CONTINGÊNCIA** e, abaixo, Pendente de autorização (no lugar do protocolo e da data de autorização)
> 7. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012) - Total R$200,00 10% Federal 40% Estadual 30% Municipal 30%`.

Via Empresa

<!-- figura 11f735f11fd7 -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e emitido em contingência (via consumidor)
>
> Blocos, de cima para baixo:
>
> 1. Cabeçalho: quadro "LOGO da EMPRESA" à esquerda; `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; `Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
> 2. Faixa com fundo cinza, entre o cabeçalho e os itens: **EMITIDA EM CONTINGÊNCIA** e, abaixo, **Pendente de autorização**.
> 3. Itens (como impresso na figura):
>
> | Código | Descrição | Qtde | UN | Vl Unit | Vl Total |
> |---|---|---|---|---|---|
> | 003277 | Tablet | 2 | Peça | 500,00 | 1.000,00 |
> | 085273 | Smartphone | 1 | Peça | 1.500,00 | 1.000,00 |
>
> 4. Totais e pagamento:
>
> | Linha | Valor |
> |---|---|
> | Qtde. total de itens | 2 |
> | Valor total R$ | 2.500,00 |
> | Desconto R$ | 500,00 |
> | **Valor a Pagar R$** | **2.000,00** |
> | FORMA PAGAMENTO | VALOR PAGO R$ |
> | Cartão de crédito | 1.000,00 |
> | Cartão de crédito | 1.000,00 |
>
> 5. Consulta, centralizada: **Consulte pela Chave de Acesso em**; `www.fazenda.rj.gov.br/nfce/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 6. QR Code de exemplo à esquerda e, à direita dele:
>    - **CONSUMIDOR** `CNPJ: 99.999.999/00001-99`
>    - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
>    - **Via consumidor**
>    - **EMITIDA EM CONTINGÊNCIA** e, abaixo, Pendente de autorização (no lugar do protocolo e da data de autorização)
> 7. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012) - Total R$200,00 10% Federal 40% Estadual 30% Municipal 30%`.

Manual de Padrões


<!-- página 24 -->

24

3.3 Requisitos do Papel e Margens do DANFE NFC-e

Na impressão do DANFE NFC-e deve ser utilizado papel com largura mínima de

56mm. O papel utilizado deve garantir a legibilidade das informações impressas por, no

mínimo, seis meses. As margens laterais deverão ter, no mínimo, 2mm em cada lateral.

Não existe restrição que se imprima o DANFE NFC-e em outros tamanhos de

papel, que pode ser impresso em papel do padrão A4 (cujas dimensões são de 210mm x

297mm), conforme norma ISO 216.

Não é permitida, em nenhuma hipótese, a impressão do DANFE NFC-e em

Equipamento Emissor de Cupom Fiscal – ECF, ainda que em modo de relatório gerencial.

3.4 Dimensões mínimas do QR Code

A dimensão mínima para a imagem do QR Code será 25mm X 25mm (sendo

22mm de conteúdo para 3mm de margem segura – “quiet zone”), tendo em vista ter sido

essa a menor dimensão que se conseguiu leitura em dispositivos móveis que não possuem

zoom (aproximação de imagem). Para dimensões superiores a 25mm, considerar a

margem segura de 10% da dimensão total.

É importante que seja observada a margem de segurança necessária para

proporcionar uma melhor leitura do QR Code e evitar erros de leitura nos dispositivos.

Manual de Padrões


<!-- página 25 -->

25

4. QR Code do DANFE NFC-e

O QR code é um código de barras bidimensional que foi criado em 1994 pela

empresa japonesa Denso-Wave. QR significa "quick response" devido à capacidade de ser

interpretado rapidamente. Esse tipo de codificação permite que possa ser armazenada uma

quantidade significativa de caracteres:

Numéricos: 7.089

Alfanumérico: 4.296

Binário (8 bits): 2.953

O QR code a ser impresso na Nota Fiscal do Consumidor eletrônica – NFC-e

seguirá o padrão internacional ISO/IEC 18004.

<!-- figura 9db438732ce1 -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
>
> Diagrama: estrutura de um QR Code
>
> Desenho de um QR Code com as áreas coloridas e a legenda (em inglês):
>
> 1. **Version Information** (azul): dois blocos, um à esquerda do marcador do canto superior direito e outro acima do marcador do canto inferior esquerdo.
> 2. **Format Information** (vermelho): faixas junto aos três marcadores de posição.
> 3. **Data and Error Correction Keys** (cinza): o restante da área.
> 4. **Required Patterns** (preto e branco):
>    - 4.1. **Position**: os três quadrados grandes, nos cantos superior esquerdo, superior direito e inferior esquerdo.
>    - 4.2. **Alignment**: o quadrado menor, próximo ao canto inferior direito.
>    - 4.3. **Timing**: as linhas pontilhadas que ligam os marcadores de posição.

Figura 7: Padrão da imagem do QR Code – Fonte: Wikipédia

O QR Code deverá existir no DANFE NFC-e relativo à emissão em operação

normal ou em contingência, seja ele impresso ou virtual (DANFE NFC-e em mensagem

eletrônica).

A impressão do QR Code no DANFE NFC-e tem a finalidade de facilitar a

consulta dos dados do documento fiscal eletrônico pelos consumidores, mediante leitura

com o uso de aplicativo leitor de QR Code, instalado em smartphones ou tablets.

Atualmente, existem no mercado inúmeros aplicativos gratuitos para

smartphones que possibilitam a leitura de QR Code.

Esta tecnologia tem sido amplamente difundida e é de crescente utilização como

forma de comunicação.

Manual de Padrões


<!-- página 26 -->

26

<!-- figura e7598ad90a75 -->

> **[Figura, página 26, descrita em texto a partir da imagem]**
>
> Fluxo: consulta da NFC-e pela leitura do QR Code
>
> 1. DANFE NFC-e impresso → celular: o consumidor fotografa o QR Code ("foto QRCode").
> 2. Celular: o aplicativo decodifica o QR Code ("Decodificando").
> 3. Celular → Site: abre a página de consulta da NFC-e, com os itens e os totais da compra ("Site").

Figura 8: Processo de leitura do QR Code (adaptado)

4.1 Licença

O uso do código QR é livre, sendo definido e publicado como um padrão ISO. Os

direitos de patente pertencem a Denso Wave, mas a empresa escolheu não os exercer,

sendo que o termo QR Code é uma marca registrada da Denso Wave Incorporated.

4.2 Geração da imagem do QR Code para NFC-e

A imagem do QR Code deverá ser impressa no DANFE NFC-e com os padrões

residentes das impressoras de não impacto (térmica, laser ou deskjet), conforme mostrado

no item 3.2, tendo largura e altura mínimas de 25mm x 25mm. A largura e altura mínimas

foram definidas conforme testes realizados, nos quais o leitor de QR Code conseguiu ler a

imagem.

QR Code do DANFE NFC-e - Versão 2.00

4.3 Geração da imagem do QR Code para NFC-e – Versão 2.00

A imagem do QR Code deverá conter uma URL composta com as seguintes

informações:

| 1ª parte: |  | Endereço do site da Secretaria da Fazenda de localização do emitente da |  |
| --- | --- | --- | --- |
|  |  | NFC-e. Exemplo: http://www.sefazexemplo.gov.br/NFC-e/QRCode?p= |  |

Manual de Padrões


<!-- página 27 -->

27

2ª parte: Parâmetros constantes da tabela 2 para emissão online (seção 4.3.1) e da

tabela 3 para emissão em contingência off-line (seção 4.3.2), utilizando query

string.

Tabela 1: Formação da URL do QR Code

Os endereços de consulta a serem utilizados no QR Code para as Unidades

Federadas participantes do Projeto NFC-e em ambiente de produção e ambiente de

homologação estão disponíveis no Portal Nacional da NFC-e (http://nfce.encat.org/ -&gt;

Desenvolvedor -&gt; URL por UF utilizada QR code) -

http://nfce.encat.org/desenvolvedor/qrcode/

A critério da Unidade Federada poderá ser utilizado o mesmo endereço para

consulta no ambiente de produção e ambiente de homologação. Nesse caso, a distinção

entre os ambientes de consulta será feita diretamente pela aplicação da UF, a partir do

conteúdo do parâmetro de identificação do ambiente, constante do QR Code.

O QR Code deverá ser impresso com os padrões residentes das impressoras de

não impacto (térmica, laser ou deskjet).

A URL do QR code deverá ser composta de duas maneiras diferentes: uma para

NFC-e emitidas de forma online (sem contingência), e outra para as NFC-e emitidas na

contingência off-line.

4.3.1 Parâmetros da URL do QR Code na emissão ONLINE – Versão 2.00

Posição Descrição do

Bytes Orientações de preenchimento

Parâmetro

| 1º |  | Chave de Acesso da |  | 44* | Informar a chave de acesso da NFC-e |
| --- | --- | --- | --- | --- | --- |
|  |  | NFC-e |  |  |  |

2º Versão do QR Code 1* Para esta versão de documento, preencher o com

“2”.

| 3º |  | Identificação do |  | 1* | Informar valor do campo B24 do leiaute NFC-e. |
| --- | --- | --- | --- | --- | --- |
|  |  | Ambiente (1 – |  |  |  |
|  |  | Produção, 2 – |  |  |  |
|  |  | Homologação) |  |  |  |

4º Identificador do CSC

1-6 Deve ser informado sem os “0” (zeros) não significativos. A identificação do CSC corresponde a

(Código de Segurança do Contribuinte no Banco de Dados da

ordem do CSC no banco de dados da SEFAZ, não

confundir com o próprio CSC.

SEFAZ)

| 5º |  | Código Hash dos |  | 40* | Ver geração do Hash do QR Code na emissão online na seção 4.3.1 deste documento. |
| --- | --- | --- | --- | --- | --- |
|  |  | Parâmetros |  |  |  |

Tabela 2: Relação de Parâmetros da URL do QR Code para NFC-e ONLINE

O asterisco (*) na tabela acima indica que o preenchimento deve ser exato com

a quantidade de bytes indicada.

Manual de Padrões


<!-- página 28 -->

28

Dessa forma, o modelo da URL na emissão online, será:

|  | http://&lt;dominio&gt;/nfce/qrcode?p=&lt;chave_acesso&gt;\|&lt;versao_qrcode&gt;\|&lt;tipo_ambien |  |
| --- | --- | --- |
|  | te&gt;\|&lt;identificador_csc&gt;\|&lt;codigo_hash&gt; |  |

4.3.2 Parâmetros da URL do QR Code na emissão em contingência OFFLINE – Versão 2.00

Posição Descrição do

Byte

Orientações de preenchimento

Parâmetro

s

| 1º |  | Chave de Acesso da |  | 44* | Informar a chave de acesso da NFC-e |
| --- | --- | --- | --- | --- | --- |
|  |  | NFC-e |  |  |  |

2º Versão do QR Code 1* Para esta versão de documento, preencher com “2”.

| 3º |  | Identificação do |  | 1* | Informar valor do campo B24 do leiaute NFC-e |
| --- | --- | --- | --- | --- | --- |
|  |  | Ambiente (1 – |  |  |  |
|  |  | Produção, 2 – |  |  |  |
|  |  | Homologação) |  |  |  |

4º Dia da data de

2* Informar o dia da data de emissão, que consta no

campo B09 do leiaute NFC-e. O valor deverá ter

emissão

exatamente dois dígitos.

| 5º | Valor Total da NFC-e | 15 |  | Informar valor do campo W16 do leiaute NFC-e. O |  |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  | valor deve ser informado com ponto (“.”) como |  |
|  |  |  |  | separador decimal; não informar separador de milhar |  |
|  |  |  |  | ou sinais. |  |

6º DigestValue da NFC-e 56* Corresponde ao algoritmo SHA1 sobre o arquivo XML

da NFC-e, convertido para formato hexadecimal. Ao

se efetuar a assinatura digital da NFC-e emitida em

contingência off-line, o campo DigestValue constante

da XML Signature deve obrigatoriamente ser idêntico

ao encontrado quando da geração do DigestValue

para a montagem QR Code.

| 7º |  | Identificador do CSC |  | 1-6 | Deve ser informado sem os “0” (zeros) não significativos. A identificação do CSC corresponde a ordem do CSC no banco de dados da SEFAZ, não confundir com o próprio CSC. |
| --- | --- | --- | --- | --- | --- |
|  |  | (Código de Segurança |  |  |  |
|  |  | do Contribuinte no |  |  |  |
|  |  | Banco de Dados da |  |  |  |
|  |  | SEFAZ) |  |  |  |

8º Código Hash dos

40* Ver geração do Hash do QR Code na emissão contingência offline na seção 4.3.2 deste documento.

Parâmetros

Tabela 3: Relação de Parâmetros da URL do QR Code para NFC-e OFFLINE

O asterisco (*) na tabela acima indica que o preenchimento deve ser exato com a quantidade de bytes indicada.

Dessa forma, o modelo da URL na emissão contingência offline, será:

Manual de Padrões


<!-- página 29 -->

29

http://&lt;dominio&gt;/nfce/qrcode/?p=&lt;chave_acesso&gt;|&lt;versao_qrcode&gt;|&lt;tipo_ambiente&gt;|&lt;d

ia_data_emissao&gt;|&lt;valor_total_nfce&gt;|&lt;digVal&gt;|&lt;identificador_csc&gt;|&lt;codigo_hash&gt;

4.3.3 Conceito e objetivo do hash do QR Code – Versão 2.00

A fim de garantir maior segurança ao processo da NFC-e no que diz respeito à

impressão do DANFE NFC-e e à geração de QR Code, foi incluído o parâmetro “hash do

QR Code”.

Esse hash é gerado sobre um conjunto padrão de informações essenciais da

NFC-e e também sobre CSC – Código de Segurança do Contribuinte válido para a

empresa na Unidade Federada.

O CSC corresponde a um código de segurança alfanumérico (16 a 36 bytes) de

conhecimento apenas da Secretaria da Fazenda da Unidade Federada do emitente e do

próprio contribuinte. Importante destacar que até versão anterior deste manual (versão 3.2)

o código de segurança CSC era chamado de “Token”, todavia optou-se pela adequação do

nome para minimizar eventuais confusões decorrentes da palavra “token”.

Desta forma é possível garantir a autoria do DANFE NFC-e e do respectivo QR

Code pois somente o Fisco e o contribuinte emissor conhecem o valor válido do CSC para

aquela empresa na UF.

Para a geração do hash do QR Code sobre os parâmetros da consulta NFC-e

via QR Code, deve ser utilizado o algoritmo SHA-1 e o resultado obtido deve ser convertido

para hexadecimal, correspondendo a 40 bytes. Informações adicionais sobre esse algoritmo

podem ser encontradas no endereço eletrônico http://pt.wikipedia.org/wiki/SHA1.

Para verificar se a conversões realizadas do HEXA do DigestValue e SHA-1 do

hash do QR Code estão corretas ou não, foi disponibilizada uma página de validação da

URL no Portal Nacional NFC-e - Desenvolvedor (http://nfce.encat.org/desenvolvedor/) na

opção "Validador de SHA1 e HEXA".

4.3.4 Geração do Hash do QR Code na emissão ONLINE – Versão 2.00

Os passos para geração do Hash do QR Code na emissão online estão descritos

a seguir e exemplificados na seção:

• Passo 1: Concatenar os parâmetros de 1 a 4 constantes da tabela 2 (seção 4.3.1)

separados por “|” na ordem indicada;

Manual de Padrões


<!-- página 30 -->

30

• Passo 2: Adicionar ao final da string o CSC (disponibilizado pela SEFAZ da UF onde

a empresa está localizada);

• Passo 3: Aplicar o algoritmo SHA-1 sobre o resultado e converter para hexadecimal,

correspondendo a 40 bytes.

4.3.5 Geração do Hash do QR Code na emissão em contingência OFFLINE – Versão 2.00

Os passos para geração do Hash do QR Code na emissão em contingência

offline estão descritos a seguir e exemplificados na seção 4.3.6.2 :

• Passo 1: Converter o valor do DigestValue da NFC-e (digVal) para HEXA;

• Passo 2: Concatenar os parâmetros de 1 a 7 constantes da tabela 3 (seção 4.3.2)

separados por “|”, na ordem indicada;

• Passo 3: Adicionar ao final da string o CSC (disponibilizado pela SEFAZ da UF onde

a empresa está localizada);

• Passo 4: Aplicar o algoritmo SHA-1 sobre o resultado e converter para hexadecimal,

correspondendo a 40 bytes.

4.3.6 Exemplo de QR Code e Hash QR Code – Versão 2.00

A seguir se apresentam exemplos de QR Code para facilitar as implementações

por parte das empresas e as validações por parte das Unidades Federadas. O exemplo

hipotético serve para orientá-lo no desenvolvimento da montagem da URL de consulta via

QR Code, como também na geração da imagem do QR Code.

4.3.6.1 Exemplo de QR Code para NFC-e ONLINE – Versão 2.00

Considere uma situação hipotética de emissão de NFC-e em ambiente de

produção na forma ONLINE, cujos parâmetros a serem utilizados no cálculo do hash do QR

Code são:

• Chave de Acesso: 28170800156225000131650110000151341562040824

• Versão do QR Code: 2

• Identificação do Ambiente: 1 (Produção)

• Identificação do CSC: 1 (informar sem os zeros não significativos) • CSC de produção 1: CODIGO-CSC-CONTRIBUINTE-36-CARACTERES

Seguindo as sequências descritas nas seções 4.2.1 e 4.3.1:

• Passo 1: Montar a string com os valores dos parâmetros separados por barra “|”, na

ordem indicada na tabela 2 (seção 4.3.1);

Manual de Padrões


<!-- página 31 -->

31

Resultado: 28170800156225000131650110000151341562040824|2|1|1

• Passo 2: Adicionar, ao final dos parâmetros, o CSC referente ao identificador

indicado no parâmetro 4 (CSC do contribuinte disponibilizado pela SEFAZ da UF

onde a empresa está localizada):

Resultado:28170800156225000131650110000151341562040824|2|1|1SEU-

CODIGO-CSC-CONTRIBUINTE-36-CARACTERES

• Passo 3: Gerar o Hash, aplicando o algoritmo SHA-1 sobre o resultado acima. A

saída do algoritmo SHA-1 deve ser em HEXADECIMAL. Para verificar se a

conversão realizada está correta, acesse o Portal Nacional NFC-e -&gt; Desenvolvedor

(nfce.encat.org/desenvolvedor/) na opção "Validador de SHA1 e HEXA".

Entrada: 28170800156225000131650110000151341562040824|2|1|1SEU-

CODIGO-CSC-CONTRIBUINTE-36-CARACTERES

Saída: Hash do QR Code = DC6AE2C2B9A992BE59679AC365E29922DE6B7511

• Passo 4: Gerar a imagem do QR Code, conforme descrito na seção 4.2: 1ª parte

(endereço da consulta) + 2ª parte (parâmetros da tabela 2 separados por “|”)

O resultado da URL formada deverá ser incluída na imagem QR Code:

|  | 1ª parte |  | http://www.sefazexemplo.gov.br/nfce/qrcode?p= |
| --- | --- | --- | --- |
|  | 2ª parte |  | 28170800156225000131650110000151341562040824\|2\|1\|1\|DC6AE2C2B9A9 92BE59679AC365E29922DE6B7511 |

Tabela 4: Demonstração das partes componentes da URL da consulta via QR Code

A URL para se adicionar dentro da imagem do QR Code ficaria então assim:

http://www.sefazexemplo.gov.br/NFC-

e/QRCode?p=28170800156225000131650110000151341562040824|2|1|1|DC6AE2C2B9A

992BE59679AC365E29922DE6B7511

A figura Error! Reference source not found.09 foi gerada com a URL

apresentada acima. Se desejar, você pode testar efetuando a leitura do QR Code da

Figura.

Manual de Padrões


<!-- página 32 -->

32

<!-- figura cde117f4d695 -->

> **[Figura, página 32, descrita em texto a partir da imagem]**
>
> Exemplo: QR Code gerado do exemplo hipotético (NFC-e on-line)
>
> Só a imagem do QR Code, sem texto junto.

Figura 9: QR Code gerado do exemplo hipotético

4.3.6.2 Exemplo de QR Code e Hash QR Code para NFC-e OFFLINE – Versão 2.00

Considere uma situação hipotética de emissão de NFC-e em ambiente de

produção na forma OFFLINE (contingência), cujos parâmetros a serem utilizados no cálculo

do hash do QR Code são:

• Chave de Acesso: 28170800156225000131650110000151349562040824

• Versão do QR Code: 2

• Identificação do Ambiente: 1 (Produção)

• Dia da data de emissão da NFC-e: 02

• Valor Total da NFC-e: 60.90

• DigestValue da NFC-e: yzGYhUx1/XYYzksWB+fPR3Qc50c=

• Identificação do CSC: 1 (informar sem os zeros não significativos)

• CSC de produção 1: CODIGO-CSC-CONTRIBUINTE-36-CARACTERES

Seguindo as sequências descritas nas seções 4.3.1 e 4.3.2:

Passo 1: Converter o valor do DigestValue da NFC-e para HEXADECIMAL. Para

verificar se a conversão realizada está correta, acesse o site: Portal Nacional NFC-e

- Desenvolvedor (http://nfce.encat.org/desenvolvedor/) na opção "Validador de SHA1

e HEXA".

Entrada: yzGYhUx1/XYYzksWB+fPR3Qc50c=

Saída: 797a4759685578312f5859597a6b7357422b6650523351633530633d

• Passo 2: Montar a string com os valores dos parâmetros separados por “|”, na ordem

indicada na tabela 3 (seção 4.3.2);

Manual de Padrões


<!-- página 33 -->

33

Resultado:

28170800156225000131650110000151349562040824|2|1|02|60.90|797a4759685578312f5

859597a6b7357422b6650523351633530633d|1

• Passo 3: Adicionar, ao final dos parâmetros, o CSC referente ao identificador indicado

no parâmetro 7 (CSC do contribuinte disponibilizado pela SEFAZ da UF onde a empresa

está localizada):

Resultado:

28170800156225000131650110000151349562040824|2|1|02|60.90|797a4759685578312f5

859597a6b7357422b6650523351633530633d|1SEU-CODIGO-CSC-CONTRIBUINTE-36-

CARACTERES

• Passo 4: Aplicar o algoritmo SHA-1 sobre todos os parâmetros concatenados. A saída

do algoritmo SHA-1 deve ser em HEXADECIMAL. Para verificar se a conversão

realizada está correta, acesse o site:

Portal Nacional NFC-e - Desenvolvedor (http://nfce.encat.org/desenvolvedor/) na

opção "Validador de SHA1 e HEXA".

Entrada:

28170800156225000131650110000151349562040824|2|1|02|60.90|797a475968557831

2f5859597a6b7357422b6650523351633530633d|1SEU-CODIGO-CSC-CONTRIBUINTE-

36-CARACTERES

Saída:4615A93BB0D7C4E780F8D30EE77EDD5BA55C7D66

• Passo 5: Gerar a imagem do QR Code, conforme descrito na seção 4.2: 1ª parte

(endereço da consulta) + 2ª parte (parâmetros da tabela 3 separados por “|”)

O resultado da URL formada deverá ser incluída na imagem QR Code:

|  | 1ª parte |  | http://www.sefazexemplo.gov.br/nfce/qrcode?p= |  |  |
| --- | --- | --- | --- | --- | --- |
|  | 2ª parte |  |  | 28170800156225000131650110000151349562040824\|2\|1\|02\|60.90\|797a4759 |  |
|  |  |  |  | 685578312f5859597a6b7357422b6650523351633530633d\|1\|4615A93BB0D7 |  |
|  |  |  |  | C4E780F8D30EE77EDD5BA55C7D66 |  |

Tabela 5: Demonstração das partes componentes da URL da consulta via QR Code

A URL para se adicionar dentro da imagem do QR Code ficaria então assim:

http://www.sefazexemplo.gov.br/nfce/qrcode?p=28170800156225000131650110000151349

562040824|2|1|02|60.90|797a4759685578312f5859597a6b7357422b665052335163353063

3d|1|4615A93BB0D7C4E780F8D30EE77EDD5BA55C7D66

A figura 10 foi gerada com a URL apresentada acima. Se desejar, você pode

testar efetuando a leitura do QR Code da Figura.

Manual de Padrões


<!-- página 34 -->

34

<!-- figura c7343ce7a790 -->

> **[Figura, página 34, descrita em texto a partir da imagem]**
>
> Exemplo: QR Code gerado do exemplo hipotético (NFC-e off-line)
>
> Só a imagem do QR Code, sem texto junto.

Figura 10: QR Code gerado do exemplo hipotético

Manual de Padrões


<!-- página 35 -->

35

QR Code do DANFE NFC-e - Versão 3.00

4.4 Geração da imagem do QR Code para NFC-e – Versão 3.00

A imagem do QR Code deverá ser impressa no DANFE NFC-e com os padrões

residentes das impressoras de não impacto (térmica, laser ou deskjet), conforme mostrado

no item 3.2, tendo largura e altura mínimas de 25mm x 25mm. A largura e altura mínimas

foram definidas conforme testes realizados, nos quais o leitor de QR Code conseguiu ler a

imagem.

A imagem do QR Code deverá conter uma URL composta com as seguintes

informações:

| 1ª parte | Endereço do site da Secretaria da Fazenda de localização do emitente da NFC-e. |
| --- | --- |
|  | Exemplo: http://www.sefazexemplo.gov.br/nfce/qrcode?p= |

2ª parte Parâmetros constantes da tabela 6 para emissão online e da tabela 7 para emissão em contingência off-line, utilizando query string. Parâmetros da consulta a chave de acesso da NFC-e separados pelo caractere “|”.

Os endereços de consulta a serem utilizados no QR Code para as Unidades

Federadas participantes do Projeto NFC-e em ambiente de produção e ambiente de

homologação estão disponíveis no Portal Nacional da NFC-e (http://nfce.encat.org/ -&gt;

Desenvolvedor -&gt; URL por UF utilizada QR code) -

http://nfce.encat.org/desenvolvedor/qrcode/

A critério da Unidade Federada poderá ser utilizado o mesmo endereço para

consulta no ambiente de produção e ambiente de homologação. Neste caso, a distinção

entre os ambientes de consulta será feita diretamente pela aplicação da UF, a partir do

conteúdo do parâmetro de identificação do ambiente, constante do QR Code.

O QR Code deverá ser impresso com os padrões residentes das impressoras de

não impacto (térmica, laser ou deskjet).

A URL do QR code deverá ser composta de duas maneiras diferentes: uma para

NFC-e emitidas de forma online (sem contingência), e outra para NFC-e emitidas na

contingência off-line.

Observação 1 – Sobre a nova versão do leiaute do QR-Code (versão 3):

Neste novo leiaute do QR-Code (versão 3) não é necessária a obtenção de um CSC

previamente combinado com a SEFAZ. Portanto, não são necessários também os

controles da empresa sobre o idCSC, para manter somente 2 CSC ativos a cada

momento. Desta forma, o controle sobre a autenticidade do conteúdo do QR-Code

Manual de Padrões


<!-- página 36 -->

36

impresso no DANFE NFC-e é feito pela assinatura dos parâmetros do QR-Code, com a

inclusão do resultado dessa assinatura no próprio QR-Code.

Observação 2 – Sobre o QR-Code para o Emitente Produtor Rural (Pessoa Física)

No caso de Produtor Rural, em várias UF é concedida uma Inscrição Estadual que pode

ser utilizada por qualquer Pessoa Física (CPF) participante do Estabelecimento Rural, ou

seja, uma Inscrição Estadual pode possuir vários participantes, Pessoa Física (CPF) ou

Pessoa Jurídica (CNPJ). Portanto, existe uma complexidade operacional na manutenção

do CSC para esse tipo de Estabelecimento.

A orientação atual é adotar o novo leiaute do QR-Code (versão 3) para o Produtor Rural

Pessoa Física, evitando a necessidade de conceder, e controlar, o CSC por Pessoa

Física e UF. (exceto PR)

Observação 3 – Sobre o QR-Code para Emitente Pessoa Jurídica (CNPJ)

No caso de emitente Pessoa Jurídica (CNPJ) é opção da empresa adotar esse novo

leiaute do QR-Code, ou não. A adoção do novo leiaute do QR-Code pode ser feita tanto

para o CNPJ de Produtor Rural, quanto para o CNPJ de uma Inscrição Estadual normal.

4.4.1 Parâmetros da URL do QR Code na emissão ONLINE – Versão 3.00

Posição Descrição do Parâmetro Bytes Orientações de preenchimento

| 1º | Chave de Acesso da NFC-e | 44* | Informar a chave de acesso da NFC-e |
| --- | --- | --- | --- |

2º Versão do QR Code 1* Para esta versão de documento, preencher o com “3”.

| 3º | Identificação do Ambiente (1 – | 1* | Informar valor do campo B24 do leiaute NFC-e - tpAmb |
| --- | --- | --- | --- |
|  | Produção, 2 – Homologação) |  |  |

Tabela 6: Relação de Parâmetros da URL do QR Code para NFC-e ONLINE

O asterisco (*) na tabela acima indica que o preenchimento deve ser exato com

a quantidade de bytes indicada.

Dessa forma, o modelo da URL na emissão online, será:

|  | http://www.sefazexemplo.gov.br/nfce/qrcode?p=&lt;chave_acesso&gt;\|&lt;3&gt;\|&lt;tpAmb&gt; |  |
| --- | --- | --- |

<!-- figura bea9ac61ac4c -->

> **[Figura, página 36, descrita em texto a partir da imagem]**
>
> Exemplo: QR Code gerado do exemplo hipotético (versão 3.00, emissão on-line)
>
> Só a imagem do QR Code, sem texto junto.

Figura 11: QR Code gerado do exemplo hipotético

Manual de Padrões


<!-- página 37 -->

37

4.4.2 Parâmetros da URL do QR Code na emissão em contingência OFFLINE – Versão 3.00

Posição Descrição do Parâmetro Bytes Orientações de preenchimento

| 1º | Chave de Acesso da NFC-e | 44* | Informar a chave de acesso da NFC-e |  |  |
| --- | --- | --- | --- | --- | --- |
| 2º Versão do QR Code 1* Para esta versão de documento, preencher o com |  |  |  | “3”. |  |
| 3º | Identificação do Ambiente | 1* | Informar valor do campo B24 do leiaute NFC-e-tpAmb |  |  |
|  | (1 – Produção, 2 – |  |  |  |  |
|  | Homologação) |  |  |  |  |

4º Dia da data de emissão 2* Informar o dia da data de emissão, que consta no campo B09 do

leiaute NFC-e. O valor deverá ter exatamente dois dígitos.

| 5º | Valor Total da NFC-e | 15 | Informar valor do campo W16 do leiaute NFC-e. O valor deve ser |
| --- | --- | --- | --- |
|  |  |  | informado com ponto (“.”) como separador decimal; não informar |
|  |  |  | separador de milhar ou sinais. |

6º Tipo de Identificação do

1 1=CNPJ; 2=CPF; 3=idEstrangeiro; Caso Destinatário não identificado, informar apenas o separador “|”.

Destinatário

| 7º | Identificação do | 3-14 | Identificação do Destinatário CPF ou CNPJ na NFC-e. |
| --- | --- | --- | --- |
|  | Destinatário |  | Caso Destinatário estrangeiro ou não identificado, informar apenas |
|  |  |  | o separador “\|”. |

8º Assinatura Assinatura digital da concatenação dos parâmetros de 1 a 7, mantendo os separadores (“|”). Assinatura no padrão RSA SHA-1 (Base64), com o mesmo certificado digital que assina a NFC-e. Este parâmetro deve ser adicionado aos demais usando um caractere “|” como separador. Tabela 7: Relação de Parâmetros da URL do QR Code para NFC-e OFFLINE

O asterisco (*) na tabela acima indica que o preenchimento deve ser exato com a quantidade de bytes indicada.

Dessa forma, o modelo da URL na emissão contingência offline, será:

|  | http://www.sefazexemplo.gov.br/nfce/qrcode?p=&lt;chave_acesso&gt;\|&lt;3&gt;\|&lt;tpAmb&gt;\|&lt;dia_data_ |  |
| --- | --- | --- |
|  | emissao&gt;\|&lt;vNF&gt;\|&lt;tp_idDest&gt;\|&lt;idDest&gt;\|ZZSKiypy7fkg22MUv6TUh71EI+wLYWr/fUHJy3Py |  |
|  | WnL7d5mzEqtxu6bVbhE7AeNiDTirh1u9gVfC2Hw+Lsno2XNL5FRUc5NcuMTT2hA6E9HY |  |
|  | C9gryvtWAIgiCZUNG5cWWLCh0G62QdnNe8iSrlSooQu9Z5g1vbGaTFMxaugzzvo= |  |

<!-- figura 1ced46eae34f -->

> **[Figura, página 37, descrita em texto a partir da imagem]**
>
> Exemplo: QR Code gerado do exemplo hipotético (versão 3.00, contingência off-line)
>
> Só a imagem do QR Code, sem texto junto.

Figura 12: QR Code gerado do exemplo hipotético

4.5 Configurações para QR Code

O QR Code permite algumas configurações adicionais conforme descrito a seguir:

4.5.1 Capacidade de armazenamento

As configurações para capacidade de armazenamento de caracteres do QR Code:

1 - Numérica - máx. 7089 caracteres

Manual de Padrões


<!-- página 38 -->

38

2 - Alfanumérica - máx. 4296 caracteres

3 - Binário (8 bits) - máx. 2953 bytes

4 - Kanji/Kana - máx. 1817 caracteres

Fonte: http://en.wikipedia.org/wiki/QRcode

4.5.2 Capacidade de correção de erros

Seguem as configurações para correções de erros do QR Code:

• Nível L (Low) 7% das palavras do código podem ser recuperadas;

• Nível M (Medium) 15% das palavras de código podem ser restauradas;

• Nível Q (Quartil) 25% das palavras de código podem ser restauradas;

• Nível H (High) 30% das palavras de código podem ser restauradas.

Fonte: http://en.wikipedia.org/wiki/QRcode

Para o QR Code do DANFE NFC-e será utilizado Nível M.

4.5.3 Tipo de caracteres

Existem dois padrões de caracteres que podem ser configurados na geração do QR Code, conforme visto abaixo:

1 – ISO-8859-1

2 – UTF-8

Fonte: http://en.wikipedia.org/wiki/QR_code

Para o QR Code da NFC-e será utilizada a opção 2 – UTF-8.

4.6 Fornecimento do CSC

O processo de fornecimento de CSC é feito por meio de página web específica

da Secretaria de Fazenda da UF de cada Contribuinte Emissor. Também disponíveis no

Portal Nacional da NFC-e (http://NFC-e.encat.org/ - Empresário - CSC). Por meio desta

página o contribuinte deve poder solicitar novo CSC, consultar CSC válidos e revogar CSC.

A critério da UF poderá o CSC ser fornecido também por Web Service, segundo

especificações técnicas padronizadas nacionalmente.

O contribuinte pode solicitar até 2 CSC para toda a empresa na UF. Todavia, se

a empresa necessitar de um terceiro CSC deverá indicar, previamente, qual dos dois outros

CSC válidos deseja revogar, uma vez que a empresa na UF somente poderá ter,

simultaneamente, apenas 2 CSC válidos.

Manual de Padrões


<!-- página 39 -->

39

O CSC corresponderá a um conjunto de no mínimo 16, e no máximo 36

caracteres alfanuméricos, sendo que cada CSC possui associado um código sequencial de

identificação de até 6 dígitos para facilitar a identificação do respectivo CSC e validação do

QR Code pelo Fisco quando da realização da consulta pelo consumidor.

O código de identificação do CSC será um sequencial numérico crescente por

empresa (CNPJ base 8 dígitos) na UF.

No banco de dados do Fisco da UF ficarão armazenados os seguintes dados:

CNPJ base da empresa, código de identificação do CSC, CSC, data de ativação do CSC e

eventual data de revogação do CSC.

Para a emissão de NFC-e em ambiente de homologação a empresa deverá

utilizar CSC que solicitou pela página web de sua Secretaria da Fazenda. A critério da

Unidade Federada poderá ser disponibilizada página web específica para fornecimento de

CSC para uso em ambiente de homologação.

4.6.1 Outros Detalhes sobre o CSC

O contribuinte pode solicitar até 2 CSC para toda a empresa na UF. Todavia, se

for necessário um terceiro CSC deverá ser indicado, previamente, qual dos dois outros CSC

válidos deseja revogar, uma vez que a empresa na UF somente poderá ter,

simultaneamente, apenas 2 CSC válidos.

O código de identificação do CSC será um sequencial numérico crescente por

empresa (CNPJ base 8 dígitos) na UF.

No banco de dados do Fisco da UF ficarão armazenados os seguintes dados:

CNPJ base da empresa, código de identificação do CSC, CSC, data de ativação do CSC e

eventual data de revogação do CSC.

Para a emissão de NFC-e em ambiente de homologação a empresa deverá

utilizar o CSC que solicitou pela página web de sua Secretaria da Fazenda. A critério da

Unidade Federada poderá ser disponibilizada página web específica para fornecimento de

CSC para uso em ambiente de homologação.

4.7 Implementação no sistema do contribuinte

Na emissão da NFC-e, o sistema do contribuinte adicionará a imagem gerada e

armazenará no local especificado do DANFE NFC-e. A saída de impressão, por default,

deverá ser na tela do computador do frente de caixa, com a opção de envio para a

impressora, caso o consumidor deseje o DANFE NFC-e impresso ou para meio eletrônico

(e-mail ou SMS).

Manual de Padrões


<!-- página 40 -->

40

4.8 URL da Consulta da NFC-e via QR-Code no XML - obrigatoriedade

A NT 002.2015 determina que a URL da Consulta da NFC-e via QR Code deve

constar do arquivo da NFC-e (XML) no grupo ZX. Informações Suplementares da Nota

Fiscal.

Manual de Padrões


<!-- página 41 -->

41

5. Consulta Pública NFC-e

Para que o consumidor possa verificar a validade e autenticidade da NFC-e, a

UF do contribuinte emitente deverá disponibilizar o serviço de consulta pública da NFC-e.

Esta consulta poderá ser efetuada pelo consumidor de duas formas: pela

digitação em página web dos 44 caracteres numéricos da chave de acesso constantes

impressos no DANFE NFC-e ou consulta via leitura do QR Code impresso ou disponibilizado

em meio eletrônico, utilizando aplicativos gratuitos de leitura de QR Code, disponíveis em

dispositivos móveis como smartphones e tablets.

5.1 Consulta Pública de NFC-e via Digitação de Chave de Acesso

O endereço que deve estar impresso no DANFE NFC-e destinado à consulta

utilizando a chave de acesso, está indicado por cada Unidade Federada, e consta do Portal

Nacional NFC-e (http://NFC-e.encat.org/) na opção "Consumidor" - "Consulte sua Nota".

A NT determina que a URL da consulta por chaves da NFC-e deve constar do arquivo da NFC-e (XML) em ZX-03, tag: urlChave, do grupo. Informações Suplementares da Nota Fiscal.

Nesta hipótese o consumidor deverá acessá-los pela internet e digitar a chave

de acesso composta por 44 caracteres numéricos.

<!-- figura f01a3e31cc94 -->

> **[Figura, página 41, descrita em texto a partir da imagem]**
>
> Tela: "Consulta NFC-e e NF-e por chave de acesso"
>
> - Chave de acesso* (campo vazio).
> - Ambiente:* "Produção" (marcado) ou "Teste (ambiente de testes para contribuinte)".
> - reCAPTCHA: imagem com o texto a digitar, campo "Type the text" e link "Privacy & Terms".
> - Botão Consultar.
> - "**Chave de Acesso:** Deve ser informado o número de 44 dígitos presentes no DANFE (Documento Auxiliar da Nota Fiscal Eletrônica) ou no DANFE NFC-e - Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica. (?)"
> - "Caso se trate de CT-e(modelo 57), acesse." (link)

Figura 13: Tela de consulta da NFC-e com digitação da chave de acesso

Manual de Padrões


<!-- página 42 -->

42

Como resultado da consulta pública, deverá ser apresentado ao consumidor na

tela o DANFE NFC-e completo (com itens de mercadoria). Nessa tela o consumidor terá a

opção de imprimir o DANFE NFC-e completo ou optar pela visualização do conteúdo da

NFC-e em formato de abas.

A opção visualização por abas apresentará os dados da mesma NFC-e todavia

com apresentação similar à consulta pública atual da NF-e modelo 55.

<!-- figura fe38246bf723 -->

> **[Figura, página 42, descrita em texto a partir da imagem]**
>
> Tela: resultado da consulta pública da NFC-e
>
> Página que mostra ao consumidor os dados da NFC-e consultada.
>
> - Botões no alto: "Nova consulta", "Visualizar NFC-e detalhada", "Download do documento*" (*Requer certificado digital) e "Imprimir DANFE".
> - Texto: "Confira as informações da sua compra na NFC-e abaixo."
> - Logotipo da NFC-e e título "DOCUMENTO AUXILIAR DA NOTA FISCAL DE CONSUMIDOR ELETRÔNICA".
> - Emitente: EMPRESA EXEMPLO EMPRESA; `CNPJ: 99.999.999/9999-99/0001-77`; RUA DO MARECHAL, 127, LOJA 1, MEIER, RIO DE JANEIRO, RJ.
> - Campo de busca "Filtrar itens...".
> - Itens:
>
> | Descrição | Código | Qtde. | UN | Vl. Unit. | Vl. Total |
> |---|---|---|---|---|---|
> | LAPIS | 00000000000034 | 20 | DV | 1 | 20,00 |
> | PAPEL A4 REPORT | 07891191003733 | 1 | UN | 14,5 | 14,50 |
> | PASTA OFICIO FINA POLIBRAS | 00000000000169 | 1 | UN | 2,5 | 2,50 |
> | LAPIS COR 12 CORES FABER C/14 | 07891360564843 | 1 | UN | 15,1 | 15,10 |
> | CANETA | 00000000000033 | 50 | DV | 1 | 50,00 |
>
> - Totais: Qtd. total de itens: 5; Valor a pagar R$: 102,10; Forma de pagamento: Cartão de Crédito, Valor pago R$: 102,10.
> - Seções que abrem e fecham:
>   - **Informações gerais da Nota**: EMISSÃO NORMAL; Número: 988888 Série: 1 Emissão: 07/03/2015 10:43:24 - Via Consumidor; Protocolo de Autorização: 999999999999999 07/03/2015 10:43:32; Ambiente de Produção - Versão XML: 3.10 - Versão XSLT: 2.02.
>   - **Chave de acesso**: Consulte pela Chave de Acesso em www.fazenda.rj.gov.br/nfce/consulta; Chave de acesso: `9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999`.
>   - **Consumidor**: Consumidor não identificado.
>   - **Informações de interesse do contribuinte**: "Venda Comum - via do Consumidor;Val Aproximado Tributos 49,69 (48,66%) Fonte: IBOPE OBRIGADO PELA PREFERENCIA ;VOLTE SEMPRE".
> - Rodapé: Data/Hora da Consulta: 07/06/2016 11:19:02.

Figura 13A: Resultado da consulta da NFC-e com digitação da chave de acesso

Manual de Padrões


<!-- página 43 -->

43

Na hipótese da consulta pública de um NFC-e que esteja com status de

cancelada (Figura 14), será apresentado o dado da respectiva NFC-e consultada, todavia

com mensagem ao consumidor indicativa de que se trata de documento inválido – sem valor

fiscal.

<!-- figura 76caf4786c8b -->

> **[Figura, página 43, descrita em texto a partir da imagem]**
>
> Tela: consulta de NFC-e inválida (página web)
>
> Botões no alto: "Nova consulta", "Visualizar NFC-e detalhada", "Download do documento*" ("*Requer certificado digital"), "Imprimir DANFE". "Confira as informações da sua compra na NFC-e abaixo."
>
> Aviso em vermelho: **"Documento fiscal eletrônico cancelado em 23/06/2015 13:16:17. Protocolo: 999999999999999"**
>
> Abaixo: logotipo NFC-e, "DOCUMENTO AUXILIAR DA NOTA FISCAL DE CONSUMIDOR ELETRÔNICA" e o documento, coberto por um carimbo vermelho **INVÁLIDO – Nota cancelada pelo emitente**:
>
> - NOME DA EMPRESA EXEMPLO; CNPJ: 99.999.999/0001-99; EST DAS MARGARIDAS, 19, LOJA, CAMPO GRANDE, RIO DE JANEIRO, RJ.
> - Item: "BOMBA DAGUA CORSA EFI/MPFI 8V CELTA (Código: NP021451)", Qtde.: 1, UN: UND, Vl. Unit.: 69,8, Vl. Total 69,80. Qtd. total de itens: 1.
> - Demais totais parcialmente cobertos pelo carimbo (69,80; tributos totais da Lei Federal 12.741/2012 com final ",02").
> - "Informações gerais da Nota": EMISSÃO NORMAL; Número: 9999 Série: 2 Emissão: 22/06/2015 17:51:56 - Via Consumidor; Protocolo de Autorização: 999999999999999 22/06/2015 17:52:25; Ambiente de Produção - Versão XML: 3.10 - Versão XSLT: 2.02.
> - "Chave de acesso": Consulte pela Chave de Acesso em www.fazenda.rj.gov.br/nfce/consulta; chave com 11 grupos de 9999.
> - "Consumidor": Consumidor não identificado.
> - "Data/Hora da Consulta: 08/06/2016 09:33:56".

Figura 14: Resultado da consulta da NFC-e com status CANCELADA

Manual de Padrões


<!-- página 44 -->

44

5.2 Consulta Pública de NFC-e via QR Code

A aplicação de consulta pública da NFC-e via QR Code será efetuada por cada

Unidade Federada e efetuará validações do conteúdo de informações constantes do QR

Code versus o conteúdo da respectiva NFC-e, bem como a conferência do hash do QR

Code.

Nesta hipótese, o consumidor deverá apontar o seu dispositivo móvel

(smartphone ou tablet) para a imagem do QR Code gerada na tela do caixa ou impressa no

DANFE NFC-e entregue pelo operador do caixa. O leitor de QR Code se encarregará de

interpretar a imagem e efetuar a consulta da NFC-e da URL recuperada no Portal da SEFAZ

da Unidade Federada da emissão do documento.

<!-- figura e7598ad90a75 -->

> **[Figura, página 44, descrita em texto a partir da imagem]**
>
> Fluxo: consulta da NFC-e pela leitura do QR Code
>
> 1. DANFE NFC-e impresso → celular: o consumidor fotografa o QR Code ("foto QRCode").
> 2. Celular: o aplicativo decodifica o QR Code ("Decodificando").
> 3. Celular → Site: abre a página de consulta da NFC-e, com os itens e os totais da compra ("Site").

Figura 15: Processo de leitura do QR Code (adaptado)

Como resultado da consulta QR Code, deverá ser apresentado ao consumidor

na tela do dispositivo móvel o DANFE NFC-e completo (com itens de mercadoria). Nesta

tela, o consumidor terá a opção de imprimir o DANFE NFC-e completo ou optar pela

visualização do conteúdo da NFC-e também em formato de abas. O resultado deve ser

idêntico ao resultado utilizando a consulta com digitação em tela conforme visto no tópico

5.1.

Eventuais divergências encontradas entre as informações da NFC-e constantes

dos parâmetros do QR Code ou problemas na validação do Hash do QR Code deverão ser

informadas ao consumidor em área de mensagem a ser disponibilizada na tela de resposta

da consulta pública sem, todavia, um detalhamento excessivo do erro identificado, que será

Manual de Padrões


<!-- página 45 -->

45

de pouco interesse ao consumidor e apenas poderá acabar por gerar dúvidas e

inseguranças.

Assim, será apresentado na tela ao consumidor o código do erro e uma

mensagem de aviso mais genérica.

5.3 Tabela padronizada com os códigos e mensagens na consulta de NFC-e

A tabela relaciona todas as mensagens de validações utilizadas na consulta de

NFC-e seja por digitação em tela ou via QR Code. Estas mensagens somente serão

utilizadas na implementação da consulta pela SEFAZ.

Manual de Padrões


<!-- página 46 -->

46

|  | Tabela do item 5.3 - Relação de mensagens de validações na consulta de NFC-e |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Código |  | Mensagem |  |  |  | Exibir para o Consumidor |  |
| 100 |  |  | Hash QR Code inválido. |  |  | QR Code Inválido |  |  |
|  | 101 |  |  | CSC inválido para o contribuinte. |  |  | QR Code Inválido |  |
| 102 |  |  | CSC revogado. |  |  | QR Code Inválido |  |  |
|  | 103 |  |  | Identificador de CSC inexistente. |  |  | QR Code Inválido |  |
| 104 |  |  | Identificador de CSC inválido. |  |  | QR Code Inválido |  |  |
|  | 201 |  |  | Dígito verificador da Chave de Acesso da NFC-e inválido. |  |  | Problemas na Chave de Acesso da NFC-e |  |
| 202 |  |  | Chave de Acesso da NFC-e com menos de 44 caracteres. |  |  | Problemas na Chave de Acesso da NFC-e |  |  |
|  | 203 |  |  | Ano e mês da Chave de Acesso da NFC-e inconsistente com data de emissão. |  |  | Problemas na Chave de Acesso da NFC-e |  |
| 204 |  |  | Modelo constante da Chave de Acesso difere de 65 (NFC-e). |  |  | Problemas na Chave de Acesso da NFC-e |  |  |
|  | 205 |  |  | CNPJ do emitente constante da Chave de Acesso da NFC-e com dígito verificador inválido. |  |  | Problemas na Chave de Acesso da NFC-e |  |
| 206 |  |  | Chave de acesso da NFC-e não preenchida. |  |  | Problemas na Chave de Acesso da NFC-e |  |  |
|  | 211 |  |  | Versão do QR Code inválida. |  |  | Inconsistência de Informações no QR Code |  |
| 212 |  |  | Versão do QR Code não preenchida. |  |  | Inconsistência de Informações no QR Code |  |  |
|  | 213 |  |  | Identificação do ambiente difere de 1 ou 2. |  |  | Inconsistência de Informações no QR Code |  |
| 214 |  |  | Identificação do ambiente não preenchida. |  |  | Inconsistência de Informações no QR Code |  |  |
|  | 217 |  |  | Dia da data de emissão informada no QR Code inválida. |  |  | Inconsistência de Informações no QR Code |  |
| 218 |  |  | Dia da data de emissão não preenchido. |  |  | Inconsistência de Informações |  |  |
|  | 219 |  |  | Dia da data de emissão inconsistente com dado informado na NFC-e. |  |  | Inconsistência de Informações |  |
| 220 |  |  | Valor total informado no QR Code em formato inválido. |  |  | Inconsistência de Informações no QR Code |  |  |
|  | 221 |  |  | Valor total informado no QR Code inconsistente com dado constante da NFC-e. |  |  | Inconsistência de Informações no QR Code |  |
|  | 227 |  |  | DigestValue informado no QR Code inconsistente com dado constante da NFC-e. |  |  | Inconsistência de Informações no QR Code |  |
|  | 229 |  |  | Nota Fiscal do Consumidor CANCELADA. |  |  | A NFC-e está CANCELADA |  |
| 230 |  |  | Hash do QR Code não preenchido no QR Code. |  |  | Inconsistência de Informações no QR Code |  |  |

Manual de Padrões


<!-- página 47 -->

47

|  | 231 |  |  | Valor total da NFC-e não preenchido no QR Code. |  |  | Inconsistência de Informações no QR Code |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 233 |  |  | DigestValue não preenchido no QR Code. |  |  | Inconsistência de Informações no QR Code |  |
| 234 |  |  | O prazo de 24h para o envio desta NFC-e já foi ultrapassado. |  |  | Regra de negócios da NFC-e |  |  |
|  | 235 |  |  | NFC-e foi emitida em contingência. Volte a consultar após 24h. |  |  | Regra de negócios da NFC-e |  |
| 236 |  |  | A NFC-e da chave de acesso não existe. |  |  | Regra de negócios da NFC-e |  |  |
|  | 237 |  |  | Código da imagem é inválido. |  |  | Erro na digitação dos dados |  |
| 238 |  |  | NFC-e emitida ainda não consta na nossa base de dados. Favor volte a consultar em outra hora. |  |  | Regra de negócios da NFC-e |  |  |
|  | 239 |  |  | A UF da chave de acesso está diferente do código da UF |  |  | Problemas na Chave de Acesso da NFC-e |  |
| 240 |  |  | NFC-e CANCELADA - Documento cancelado pelo emitente. |  |  | Documento Inválido - Sem Valor Fiscal |  |  |
|  | 241 |  |  | ~~NFC-e DENEGADA - Emitente não autorizado pelo fisco.~~ |  |  | ~~Documento Inválido - Sem Valor Fiscal~~ |  |
| 242 |  |  | Dia da data de emissão informada é inválido. |  |  | Inconsistência de Informações |  |  |
| 245 |  |  | Chave de Acesso da NFC-e inválida. |  |  | Problema na Chave de Acesso |  |  |
| 246 |  |  | A chave de acesso informada não é de uma NFC-e (modelo 65). Verifique o modelo do documento fiscal eletrônico (DF-e). |  |  | Problema na Chave de Acesso |  |  |
| 247 |  |  |  | A chave de acesso informada não se refere a uma NFC-e emitida por contribuinte da UF indicada. |  | Problema na Chave de Acesso |  |  |

Tabela 8: Mensagens de validações de consulta da NFC-e

Manual de Padrões

> **Riscado no original (texto retirado nesta versão):** 241 · NFC-e DENEGADA - Emitente não autorizado pelo fisco. · Documento Inválido - Sem Valor Fiscal

