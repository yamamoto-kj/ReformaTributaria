# Anexo-IV---Manual-de-Contingencia---NFC-e

> Conversão automática do PDF original `Anexo-IV---Manual-de-Contingencia---NFC-e.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.


<!-- página 1 -->

Sistema Nota Fiscal Eletrônica

Manual de Orientação do Contribuinte Anexo IV – Padrões Técnicos de Contingência Off-line NFC-e Versão 7.00 – Novembro de 2020


<!-- página 2 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

Sumário

Controle de Versões .................................................................................................................. 3

Histórico de Alterações / Cronograma....................................................................................... 4

1. Introdução ............................................................................................................................ 5

2. Conceito e Modelo Operacional da Contingência Off-line para NFC-e ............................. 5

3. Detalhes Técnicos NFC-e Emitida em Contingência ......................................................... 6

4. Modelo Operacional Contingência Off-line NFC-e ............................................................. 8

5. Exemplo Prático................................................................................................................. 11

Página 2 / 12


<!-- página 3 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

Controle de Versões

Versão Publicação Descrição

| 7.00 | Novembro/2020 |  | Criação deste manual como documento anexo do MOC 7.00. Corresponde ao |  |
| --- | --- | --- | --- | --- |
|  |  |  | Manual de Padrões Técnicos Contingência Off-line da NFC-e, que trata da |  |
|  |  |  | especificação técnica da emissão em Contingência da NFC-e. |  |

Página 3 / 12


<!-- página 4 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

Histórico de Alterações / Cronograma

Versão Histórico de atualizações Implantação Homologação

Implantação

Produção

|  | 7.00 |  |  | Conversão do Manual de Padrões Técnicos Contingência Off-line |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | da NFC-e para este manual específico. |  |  |  |  |  |  |  |

Página 4 / 12


<!-- página 5 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

1. Introdução

Este documento é parte integrante do Manual de Orientação do Contribuinte (MOC) e por objetivo a definição do leiaute da NF-e, modelos 55 e 65.

O Manual de Orientação do Contribuinte 7.0 é composto pelos seguintes documentos:

• MOC – Visão Geral • MOC – Anexo I – Leiaute NF-e/NFC-e e Regras de Validação • MOC – Anexo II – Manual de Especificações Técnicas do DANFE e Código de Barras • MOC – Anexo III – Manual de Contingência NF-e • MOC – Anexo IV – Manual de Contingência NFC-e As informações do DANFE NFC-e estão publicadas no Manual de Especificações Técnicas do DANFE NFC-e e QR Code, disponível no Portal Nacional da NFC-e Ao longo deste documento o acrônimo NF-e é utilizado para todas as situações que se aplicam indistintamente a ambos os modelos de NF-e (55 e 65). Sempre que é necessário identificar um dos dois modelos em particular, a diferenciação é feita pela expressão respectiva: NF-e modelo 55 ou NFC-e modelo 65.

2. Conceito e Modelo Operacional da Contingência Off-line para NFC-e

O modelo operacional atual da NFC-e prevê a utilização de “Contingência Off-line NFC-e”.

Nesta modalidade, o contribuinte que estiver com problemas técnicos para autorização da NFC-e poderá emiti-la em contingência off-line, imprimir o DANFE NFC-e e depois de superado o problema técnico, transmitir o arquivo XML da NFC-e para autorização. O prazo estabelecido pelo Fisco, atualmente, é o final do primeiro dia útil subsequente contado a partir de sua emissão.

Figura 1 – Conceito e Modelo Operacional da Contingência Off-line para NFC-e

<!-- figura 8afd5eb250ae -->

> **[Figura, página 5, descrita em texto a partir da imagem]**
>
> Fluxo: emissão da NFC-e em contingência off-line
>
> Participantes: Contribuinte, Administração Fazendária, consumidor e estabelecimento.
>
> 1. Contribuinte → Administração Fazendária: caminho interrompido (X vermelho). "Problemas técnicos de comunicação ou processamento de informações impedem a **autorização da NFC-e** em tempo real."
> 2. O contribuinte passa à **Emissão Off-line**, que tem dois ramos:
>    - **XML da Nota**: "Guardar XML da Nota para envio em até 24h após a emissão off-line". Depois, XML da Nota → Administração Fazendária: "Transmitir o arquivo XML da NFC-e para autorização".
>    - **Impressão**: "Imprime DANFE NFC-e em duas vias":
>      - DANFE NFC-e, **Via consumidor**: entregue ao consumidor.
>      - DANFE NFC-e, **Via estabelecimento**: "Mantido no estabelecimento até transmissão e autorização".

Página 5 / 12


<!-- página 6 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

A possibilidade de uso da contingência off-line para NFC-e é um decisão exclusiva da Unidade Federada, que poderá vir a não autorizar esta modalidade de contingência para todos ou determinados contribuintes emissores de NFC-e. Para tanto, foi definida regra de validação específica no leiaute possibilitando a implementação desta decisão pela UF.

A legislação nacional da NFC-e prevê a possibilidade, inclusive, que, a critério da Unidade Federada, sejam adotadas outras formas de contingência, ou utilização concomitante, como a emissão de cupom fiscal em papel por ECF, ou a geração de Cupom Fiscal Eletrônico por SAT Fiscal.

A contingência off-line é de uso exclusivo como alternativa de contingência de emissão de NFC-e, não sendo aceita esta modalidade de contingência, em nenhuma hipótese, para a NF-e. Para garantia desta premissa foi também inserida regra de validação específica para garantir o cumprimento desta regra.

A decisão pela entrada em contingência, bem como a escolha da alternativa de contingência (dentre as aceitas pela UF) é exclusiva do contribuinte, devendo ser utilizada nas situações em que ocorram problemas técnicos de comunicação ou processamento de informações que impeçam a autorização da NFC-e em tempo real. Não existe exigência de obtenção, pelo contribuinte, de autorização prévia do Fisco para entrada em contingência, tampouco de efetuar qualquer termo de início e término de contingência no livro modelo 6 – RUDFTO.

Todavia, alertamos que as NFC-e devem ser autorizadas, preferencialmente, em tempo real, antes da ocorrência do fato gerador, e que as alternativas de contingência somente devem ser acionadas em situações extremas, que interfiram de forma significativa na atividade operacional do estabelecimento.

Assim, a emissão de NFC-e em contingência off-line deve ser tratada como exceção, sendo que a regra deve ser a emissão com autorização em tempo real.

O Fisco poderá solicitar esclarecimentos, e até mesmo restringir ao contribuinte a utilização da modalidade de contingência off-line, caso seja identificado que o emissor da NFC-e utiliza a contingência em demasia e sem justificativa aceitável, quando comparado a outros contribuintes em situação similar.

É importante ressaltar ainda que a utilização de contingência off-line deve se restringir às situações de efetiva impossibilidade de autorização da NFC-e em tempo real, haja vista que pode vir a representar custos e riscos adicionais ao contribuinte, em especial, pelos seguintes aspectos:

• As NFC-e emitidas em contingência off-line deverão ser posteriormente encaminhadas para autorização, podendo virem a ser rejeitadas, gerando possíveis retrabalhos e problemas junto ao cliente, uma vez que a operação comercial já ocorreu; • As NFC-e emitidas em contingência off-line estarão disponíveis para consulta pública pelos consumidores no site da SEFAZ ou via consulta QR Code apenas em momento posterior, quando forem autorizadas, havendo risco de reclamações ou denúncias de consumidores por não localizarem a sua NFC-e na consulta realizada imediatamente após a venda; • Na utilização de contingência off-line, o contribuinte assume o risco de perda da informação das NFC-e emitidas em contingência, até que as mesmas constem da base de dados do Fisco. Na autorização online da NFC-e a informação já está segura na base de dados do Fisco;

O nível de serviço acordado para a NFC-e pelos sistemas dos Estados Autorizadores deve ser inferior a 30 (trinta) segundos, em 85% do tempo.

3. Detalhes Técnicos NFC-e Emitida em Contingência

Ao emitir uma NFC-e em contingência, a primeira decisão é sobre a forma de emissão em contingência dentre as disponíveis para NFC-e (de acordo as alternativas aceitas pela Unidade Federada).

No arquivo eletrônico XML da NFC-e deverá ser indicada a forma de emissão em contingência pelo preenchimento do campo tpEmis (B22) com um dos seguintes conteúdos:

• 1-Emissão normal (não em contingência); • 4 - Contingência EPEC (Evento Prévio da Emissão em Contingência); • 9 - Contingência off-line da NFC-e.

Página 6 / 12


<!-- página 7 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

Figura 2 – Evento de Emissão em Contingência, Visão Geral

<!-- figura 984b7597fc37 -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Fluxo: EPEC da NFC-e, visão geral
>
> Participantes: Empresa Emitente de NFC-e, SEFAZ Autorizadora para a UF e Web Service específico de Registro de EPEC da SEFAZ Autorizadora.
>
> 1. Empresa Emitente de NFC-e: gera a NFC-e.
> 2. NFC-e → SEFAZ Autorizadora para a UF: seta interrompida, "Impossibilidade de transmissão SEFAZ".
> 3. NFC-e → EPEC: "Gerar EPEC".
> 4. EPEC → *Web Service* específico de Registro de EPEC da SEFAZ Autorizadora: "Transmissão do Evento EPEC" (a seta traz desenhos de celulares e telefone).

Na escolha de contingência off-line da NFC-e (tpEmis = 9) não é necessária a adoção de série específica ou a utilização de papel especial.Todavia, deve ser observado o prazo de envio para autorização da NFC-eaté o final do primeiro dia útil subsequente contado a partir de sua emissão em contingência..

Qualquer que seja a alternativa de contingência adotada, a informação de operação em contingência deve ser impressa no DANFE NFC-e.

Figura 3 - DANFE de uma NFC-e Emitida em Contingência Off-Line

<!-- figura 46e65947ab3c -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e em contingência, dois leiautes (QR Code ao lado e QR Code abaixo)
>
>
>
> Os dois cupons têm o mesmo conteúdo; muda a posição do QR Code e das informações do consumidor. Blocos de cima para baixo:
>
> 1. Cabeçalho: logotipo NFC-e; `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; "Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ"; "Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica".
> 2. Faixa hachurada, centralizada: **EMITIDA EM CONTINGÊNCIA** / **Pendente de autorização**. Uma seta aponta para ela com a anotação "Área de mensagem fiscal -contingência-".
> 3. Itens:
>
> | Código | Descrição | Qtde UN | Vl Unit | Vl Total |
> |---|---|---|---|---|
> | 003277 | PRODUTO | 1 CX | 27,64 | 27,64 |
> | 085273 | PRODUTO | 3 LT | 22,00 | 66,00 |
> | 807194 | PRODUTO | 1 CX | 15,10 | 15,10 |
> | 046281 | PRODUTO | 1 LT | 30,00 | 30,00 |
>
> 4. Totais: Qtde. total de itens 6; Valor total R$ 138,74; Desconto R$ 8,00; Frete R$ 10,00; **Valor a Pagar R$ 140,74**.
> 5. FORMA PAGAMENTO / VALOR PAGO R$: Dinheiro 150,74; Troco R$ 10,00.
> 6. **Consulte pela Chave de Acesso em**, http://nfce.fazenda.rj.gov.br/consulta, chave em 11 grupos de 0000.
> 7. Consumidor, identificação e QR Code:
>    - Cupom da esquerda: QR Code à esquerda; à direita "**CONSUMIDOR** - CPF 000.000.000-00 - José da Silva - Rua Esperança, 100, Bairro Maré, Guarujá - SP", "**NFC-e nº 000000001 Série 001 10/03/2015 15:03:53** / **Via consumidor**" e, em letra grande, **EMITIDA EM CONTINGÊNCIA** / Pendente de autorização.
>    - Cupom da direita: tudo centralizado e empilhado: CONSUMIDOR (mesmo texto), "NFC-e nº 000000001 Série 001 10/03/2015 15:03:53 - Via consumidor", **EMITIDA EM CONTINGÊNCIA** / Pendente de autorização, e o QR Code abaixo.
>    - As mensagens de contingência desta parte dos dois cupons também têm setas com a anotação "Área de mensagem fiscal -contingência-".
> 8. Rodapé: "Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62".

Além disso, o QR Code impresso no DANFE daNFC-e emitida em contingência conterá a informação da data e hora de emissão do documento fiscal eletrônico. Isto possibilita que na consulta via QR Code, pelo consumidor, a SEFAZ retorne a informação de que se trata de emissão em contingência e o prazo máximo para o documento fiscal eletrônico constar da base de dados do Fisco.

Página 7 / 12


<!-- página 8 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

Nos casos de contingências 4 e 9 o contribuinte deverá preencher, obrigatoriamente, os campos de Data e Hora da entrada em contingência (dhCont B28) e de Justificativa da entrada em contingência (xJust B29) que, todavia, não serão impressos no DANFE NFC-e.

Outro ponto importante é a recomendação de que se avance um número na sequência da numeração quando da entrada em contingência a fim de evitar que a NFC-e emitida em contingência seja posteriormente rejeitada por duplicidade.

Também cabe alertar que, superado o problema técnico, na transmissão da NFC-e emitida em contingência, deve-se manter a mesma chave de acesso, inclusive com a manutenção do mesmo código numérico original (campo cNF B03).

Figura 4 - DANFE de uma NFC-e Emitida em Contingência EPEC

<!-- figura 906d01269d1d -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e impresso em contingência com EPEC (via consumidor)
>
> Blocos, de cima para baixo:
>
> 1. Cabeçalho: logotipo da NFC-e à esquerda; `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; `Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
> 2. Faixa com fundo cinza: **EMITIDA EM CONTINGÊNCIA** e, abaixo, **Pendente de autorização**.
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
> 5. Centralizado: **Consulte pela Chave de Acesso em**; `http://nfce.fazenda.rj.gov.br/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 6. **CONSUMIDOR** - CPF 000.000.000-00 - (nome de exemplo) - Rua Esperança, 100, Bairro Maré, Guarujá - SP
> 7. **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53 - Via consumidor**
> 8. Mensagem da contingência por EPEC, centralizada, em três linhas:
>    - **DANFE-NFC-e impresso em contingência - EPEC**
>    - **Regularmente recebido pela administração tributária autorizadora**
>    - Data entrada contingência: 10/03/2015 15:03:53
> 9. QR Code, centralizado.
> 10. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62`.

4. Modelo Operacional Contingência Off-line NFC-e

A contingência off-line para a NFC-e foi pensada como uma forma de garantir ao contribuinte a minimização de risco de impacto operacional pela implantação e utilização da NFC-e no varejo, sem acarretar a perda de controle pelo Fisco.

A operação comercial no varejo, como regra, envolve uma situação crítica em que o consumidor está presente no estabelecimento, escolhe a mercadoria e se dirige ao caixa para pagamento e retirada do produto. Dessa forma, a autorização prévia da NFC-e na frente de caixa exige um tempo de resposta adequado, da ordem de poucos segundos, de forma a evitar reclamações dos consumidores pela demora no atendimento.

Assim, em uma situação de problemas técnicos, seja nos servidores ou rede de comunicação interna do contribuinte, seja no sistema de autorização da SEFAZ, ou ainda no meio de comunicação Internet,

Página 8 / 12


<!-- página 9 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

em que o tempo de autorização não se mostre adequado, ou não se consiga a autorização, não podem ocorrer reflexos significativos na operação de frente de caixa.

Nessas situações é indicada a adoção da contingência off-line, em que as NFC-e são geradas, assinadas e os respectivos DANFE NFC-e são impressos sem a autorização prévia da SEFAZ. Posteriormente, superado o problema técnico, até o final do primeiro dia útil seguinte à emissão, as NFC-e emitidas em contingência deverão ser transmitidas para obtenção da autorização de uso.

A seguir detalhamos o preenchimento dos campos específicos da NFC-e no caso de emissão em contingência off-line:

• Mod = 65 (NFC-e); • dhCont = data e hora de entrada em contingência; • xJust = preencher com a justificativa da entrada em contingência; • idDest = 1 (operação interna); • tpEmis = 9 (contingência off-line); • finfe = 1 (finalidade de emissão normal); • indFinal =1 (indicador de operação com consumidor final); • indPres =1 (indicador de presença do consumidor no estabelecimento);

No caso de emissão em contingência deverá constar obrigatoriamente no DANFE NFC-e a mensagem “EMITIDA EM CONTINGÊNCIA”.

O DANFE NFC-e tem por característica não trazer impressas as informações detalhadas dos itens de mercadorias, que serão apresentadas no documento Detalhe da Venda ou no resultado da consulta pública da NFC-e no portal da Secretaria de Fazenda.

No caso de emissão em contingência off-line, é obrigatória a impressão do Detalhe da Venda e do DANFE NFC-e, sendo que, nesta hipótese, deverá ser impressa uma segunda via do DANFE NFC-e que deverá permanecer a disposição do Fisco no estabelecimento até que tenha sido transmitida e autorizada a respectiva NFC-e emitida em contingência. Esta obrigação poderá, a critério da Unidade Federada, ser dispensada.

Esta segunda via deverá estar identificada como “Via do Estabelecimento” conforme modelo constante da figura a seguir. Alternativamente à impressão da segunda via do DANFE NFC-e, quando de emissão em contingência, o contribuinte poderá optar pela guarda eletrônica, em local seguro, do respectivo arquivo XML da NFC-e. Neste caso, o contribuinte deverá possibilitar a impressão do respectivo DANFE NFC-e para apresentação ao fisco quando solicitado.

Página 9 / 12


<!-- página 10 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

Figura 5 – Contingência Off-Line, Via do Estabelecimento

<!-- figura f719bb102c79 -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Modelo: DANFE NFC-e em contingência off-line, via estabelecimento
>
> Blocos, de cima para baixo:
>
> 1. Cabeçalho: logotipo da NFC-e à esquerda; `CNPJ: 00.000.000/000-99` **Razão Social da Empresa**; `Av da Tecnologia, 030, Centro, Rio de Janeiro, RJ`; `Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica`.
> 2. Faixa com fundo cinza: **EMITIDA EM CONTINGÊNCIA** e, abaixo, **Pendente de autorização**.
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
> 5. Centralizado: **Consulte pela Chave de Acesso em**; `http://nfce.fazenda.rj.gov.br/consulta`; chave de acesso `0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000`.
> 6. QR Code à esquerda e, à direita dele:
>    - **CONSUMIDOR** - CPF 000.000.000-00 - (nome de exemplo) - Rua Esperança, 100, Bairro Maré, Guarujá - SP
>    - **NFC-e nº 000000001 Série 001 10/03/2015 15:03:53**
>    - **Via estabelecimento** (destacado com um círculo laranja)
>    - **EMITIDA EM CONTINGÊNCIA** e, abaixo, Pendente de autorização
> 7. Rodapé: `Tributos Totais Incidentes (Lei Federal 12.741/2012): R$65,62`.

Para poder fazer uso desta opção de guarda eletrônica do arquivo XML emitido em contingência, o contribuinte deverá, previamente, lavrar termo no livro Registro de Utilização de Documentos Fiscais e Termos de Ocorrência - modelo 6, ou formalizar declaração de opção segundo disciplina que vier a ser estabelecida por sua Unidade Federada, assumindo total responsabilidade pela guarda do arquivo e declarando ter ciência que não poderá, posteriormente, alegar problemas técnicos para justificar a eventual perda desta informação eletrônica sob sua posse, assumindo as consequências legais por ventura cabíveis.

Página 10 / 12


<!-- página 11 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

5. Exemplo Prático

Figura 5 – Exemplo Prático de Emissão em Contingência

<!-- figura 415ec8b1d8c7 -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Fluxo: NFC-e sem retorno da SEFAZ e emissão off-line com outro número
>
> Participantes: Contribuinte, Administração Fazendária, consumidor e estabelecimento.
>
> 1. **Tentativa de transmissão da NFC-e nº 20**: Contribuinte → Administração Fazendária. O caminho é interrompido (X vermelho) por "Problemas técnicos de comunicação ou processamento de informações". "Não há retorno da SEFAZ."
> 2. **Emissão off-line da NFC-e nº 21** (número novo) pelo Contribuinte, com dois ramos:
>    - gera o XML da Nota;
>    - "Imprime DANFE NFC-e em duas vias": DANFE NFC-e **Via consumidor** e DANFE NFC-e **Via estabelecimento**.
> 3. **Transmissão NFC-e**: XML da Nota (nº 21) → Administração Fazendária.

Tentativa de transmissão

• Há a tentativa de transmissão de uma NFC-e com numeração 20. • Há um problema técnico na comunicação ou processamento das informações. • Não há retorno da SEFAZ.

Observação: É vedada a reutilização, em contingência, de número de NFC-e transmitida com tipo de emissão 'Normal'.

Emissão off-line

A NFC-e é emitida offline com numeração diferente, n° 21, para evitar a duplicidade da nota. Deve-se imprimir o DANFE-NFCe, em duas vias ou manter em local seguro o arquivo digital, sendo impresso para apresentar ao fisco quando solicitado

Observações:

• Caso na tentativa de transmissão (opção 1) o serviço de comunicação seja retomado, e a NFC-e autorizada,o procedimento correto é cancelar a NFC-e n°20. • Caso não haja tentativa de transmissão, a numeração utilizada na emissão off-line pode ser mantida.

Transmissão Superado o problema técnico, a NFC-e n°21 é transmitida para obtenção da autorização de uso.

Se vier a ser rejeitada, gerar novamente o arquivo com a mesma numeração e série, sanando a irregularidade e transmitir novamente.

Para aquela que ficou pendente de retorno (a nota n° 20 desse exemplo):

Página 11 / 12


<!-- página 12 -->

Nota Fiscal Eletrônica

MOC 7.0 – Anexo IV, Padrões Técnicos de Contingência Off-line NFC-e

• inutilizar a numeração, se não autorizada; ou • cancelar, se autorizada.

Página 12 / 12
