# Manual_de_especificacoes_tecnicas_da_Contingencia_Offline_versao_1.2_30_04_2013

> Conversão automática do PDF original `Manual_de_especificacoes_tecnicas_da_Contingencia_Offline_versao_1.2_30_04_2013.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.


<!-- página 1 -->

Nota Fiscal Eletrônica para Consumidor Final – NFC-e

Manual de Padrões

PROJETO NFC-e

NOTA FISCAL ELETRÔNICA

PARA CONSUMIDOR FINAL

Padrões Técnicos Contingência Offline NFC-e

Versão 1.2 30 de abril de 2013

Pág. 1/ 7


<!-- página 2 -->

Nota Fiscal Eletrônica para Consumidor Final – NFC-e

Manual de Padrões

1. Conceito e Modelo Operacional da Contingência Offline para NFC-e

O modelo operacional atual da NFC-e prevê a utilização da alternativa de contingência

existente para a NF-e de impressão do DANFE em formulário de segurança (FS ou FSDA) e

a possibilidade de uso de uma nova forma chamada de “Contingência Off-line NFC-e”.

Nesta modalidade, o contribuinte que estiver com problemas técnicos para autorização

da NFC-e poderá emitir a NFC-e em contingência off-line, imprimir o DANFE NFC-e e

depois de superado o problema técnico, transmitir o arquivo XML da NFC-e para

autorização, em um prazo estabelecido pelo Fisco (atualmente de 24 horas) contado da data

e hora da emissão.

A possibilidade de uso da contingência off-line para NFC-e é um decisão exclusiva da

Unidade Federada que poderá vir a não autorizar esta modalidade de contingência para

todos ou determinados contribuintes emissores de NFC-e. Para tanto, foi definida regra de

validação específica no leiaute 3.0 possibilitando a implementação desta decisão pela UF.

A futura legislação nacional da NFC-e deverá prever a possibilidade, inclusive, que, a

critério da Unidade Federada, sejam adotadas outras formas de contingência, como a

emissão de cupom fiscal em papel por ECF, ou a geração de Cupom Fiscal Eletrônico por

SAT Fiscal.

A contingência off-line é de uso exclusivo como alternativa de contingência de emissão

de NFC-e, não sendo aceita esta modalidade de contingência, em nenhuma hipótese, para

a NF-e. Para garantia desta premissa foi também inserida regra de validação específica na

versão 3.0 para garantir o cumprimento desta regra.

A decisão pela entrada em contingência, bem como a escolha da alternativa de

contingência (dentre as aceitas pela UF) é exclusiva do contribuinte, devendo ser utilizada

nas situações em que ocorram problemas técnicos de comunicação ou processamento de

informações que impeçam a autorização da NFC-e em tempo real. Não existe exigência de

obtenção, pelo contribuinte, de autorização prévia do Fisco para entrada em contingência,

nem tampouco de efetuar qualquer termo de início e término de contingência no livro

modelo 6 – RUDFTO.

Todavia alertamos que as Notas Fiscais Eletrônicas para Consumidor Final devem ser

autorizadas, preferencialmente, em tempo real, antes da ocorrência do fato gerador, e que

as alternativas de contingência somente devem ser acionadas em situações extremas, que

interfiram de forma significativa na atividade operacional do estabelecimento.

Pág. 2/ 7


<!-- página 3 -->

Nota Fiscal Eletrônica para Consumidor Final – NFC-e

Manual de Padrões

Assim, a emissão de NFC-e em contingência off-line deve ser tratado como exceção,

sendo que a regra deve ser a emissão com autorização em tempo real.

O Fisco poderá solicitar esclarecimentos, e até mesmo restringir ao contribuinte, a

utilização da modalidade de contingência off-line ou outra alternativa de contingência, caso

seja identificado que o emissor da NFC-e utiliza a contingência em demasia e sem

justificativa aceitável, quando comparado a outros contribuintes em situação similar.

É importante ressaltar ainda que a utilização de contingência off-line deve se restringir

as situações de efetiva impossibilidade de autorização da NFC-e em tempo real, haja vista

que pode vir a representar custos e riscos adicionais ao contribuinte, em especial, pelos

seguintes aspectos:

 As NFC-e emitidas em contingência off-line deverão ser posteriormente

encaminhadas para autorização, podendo virem a ser rejeitadas, gerando

possíveis retrabalhos e problemas junto ao cliente, uma vez que a operação

comercial já ocorreu;

 As NFC-e emitidas em contingência off-line somente estarão disponíveis para

consulta pública pelos consumidores no site da SEFAZ ou via consulta QR Code

em momento posterior, quando forem autorizadas, havendo risco de

reclamações ou denúncias de consumidores por não localizarem a sua NFC-e

na consulta, imediatamente após a venda;

 Na utilização de contingência off-line, o contribuinte assume o risco de perda da

informação das NFC-e emitidas em contingência, até que as mesmas constem

da base de dados do Fisco. Já na autorização online da NFC-e, a informação já

está segura na base de dados do Fisco;

O nível de serviço acordado para a NFC-e pelos sistemas dos Estados Autorizadores

deve ser inferior a 30 (trinta) segundos, em 85% do tempo.

Pág. 3/ 7


<!-- página 4 -->

Nota Fiscal Eletrônica para Consumidor Final – NFC-e

Manual de Padrões

2. Detalhes Técnicos NFC-e Emitida em Contingência

Ao emitir um NFC-e em contingência, a primeira decisão é sobre a forma de emissão

em contingência dentre as disponíveis para NFC-e (de acordo as alternativas aceitas pela

Unidade Federada).

No arquivo eletrônico XML da NFC-e deverá ser indicada a forma de emissão em

contingência pelo preenchimento do campo tpEmis (B22) com um dos seguintes conteúdos:

 1-Emissão normal (não em contingência);

 2-Contingência FS-IA, com impressão do DANFE em formulário de segurança;

 5-Contingência FS-DA, com impressão do DANFE em formulário de segurança;

 9-Contingência off-line da NFC-e (as demais opções de contingência são válidas

também para a NFC-e);

Nas situações 2 e 5 acima o DANFE NFC-e deverá ser emitido em 2 vias, sendo que

uma via deverá ser armazenada pelo prazo decadencial (5 anos) pelo emitente e a outra

entregue ao consumidor. Após superado o problema técnico, ou em prazo máximo de 168

horas as NFC-e emitidas em contingência devem ser encaminhadas para autorização pela

Secretaria da Fazenda da jurisdição do contribuinte.

Na escolha de contingência off-line da NFC-e (tpEmis = 9) não é necessária a adoção

de série específica ou a utilização de papel especial, todavia deve ser observado o prazo de

24 horas da emissão da NFC-e para o envio para autorização da NFC-e.

Qualquer que seja a alternativa de contingência adotada, a informação de operação em

contingência deve ser impressa no DANFE NFC-e.

Além disso, o QR Code impresso no DANFE NFC-e emitida em contingência conterá a

informação da data e hora de emissão do documento fiscal eletrônico, possibilitando assim

que na consulta via QR Code pelo consumidor, a SEFAZ retorne a informação de que se

trata de emissão em contingência e o prazo máximo em que o documento fiscal eletrônico

deverá constar da base de dados do Fisco (24hs para contingência off-line e 168 horas para

DANFE em formulário de segurança).

Nos casos de contingência 2, 5 e 9 o contribuinte deverá preencher, obrigatoriamente,

os campos de Data e Hora da entrada em contingência (dhCont B28) e de Justificativa da

entrada em contingência (xJust B29) que, todavia, não serão impressos no DANFE NFC-e.

Pág. 4/ 7


<!-- página 5 -->

Nota Fiscal Eletrônica para Consumidor Final – NFC-e

Manual de Padrões

Outro ponto importante é a recomendação de que se avance um número na sequência

da numeração quando da entrada em contingência nos casos 2, 5 e 9 a fim de evitar que a

NFC-e emitida em contingência seja posteriormente rejeitada por duplicidade.

Também cabe alertar que nos casos 2, 5 e 9, ao se transmitir posteriormente, superado

o problema técnico, a NFC-e emitida em contingência, deve se manter a mesma chave de

acesso, inclusive com a manutenção do mesmo código numérico original (campo cNF B03).

Pág. 5/ 7


<!-- página 6 -->

Nota Fiscal Eletrônica para Consumidor Final – NFC-e

Manual de Padrões

3. Modelo Operacional Contingência Offline NFC-e

A contingência off-line para a NFC-e foi pensada como uma forma de garantir a

minimização de risco ao contribuinte de impacto operacional pela implantação e utilização

da NFC-e no varejo, sem acarretar a perda de controle pelo Fisco.

A operação comercial no varejo, como regra, envolve uma situação crítica em que o

consumidor esta presente no estabelecimento, escolhe a mercadoria e se dirige ao caixa

para pagamento e retirada do produto. Dessa forma, a autorização prévia da NFC-e no

frente de caixa exige um tempo de resposta adequado, da ordem de segundos, de forma a

evitar reclamações dos consumidores pela demora no atendimento.

Assim, em uma situação de problemas técnicos, seja nos servidores ou rede de

comunicação interna do contribuinte, seja no sistema de autorização da SEFAZ, ou ainda no

meio de comunicação Internet, em que o tempo de autorização não se mostre adequado, ou

não se consiga a autorização, não podem ocorrer reflexos significativos na operação de

frente de caixa.

Nessas situações é indicada a adoção da contingência off-line, em que as NFC-e são

geradas, assinadas e os respectivos DANFEs NFC-e são impressos sem a autorização

prévia da SEFAZ e posteriormente, superado o problema técnico e, em até 24 horas da

emissão, as NFC-e emitidas em contingência são transmitidas para obtenção da autorização

de uso.

A seguir detalhamos o preenchimento dos campos específicos da NFC-e no caso de

emissão em contingência off-line:

 Mod = 65 (NFC-e);

 dhCont = data e hora de entrada em contingência;

 xJust = preencher com a justificativa da entrada em contingência;

 idDest = 1 (operação interna);

 tpEmis = 9 (contingência off-line);

 finfe = 1 (finalidade de emissão normal);

 indFinal =1 (indicador de operação com consumidor final);

 indPres =1 (indicador de presença do consumidor no estabelecimento);

No caso de emissão em contingência deverá constar obrigatoriamente no DANFE NFC-

e a mensagem “EMITIDA EM CONTINGÊNCIA”.

Pág. 6/ 7


<!-- página 7 -->

Nota Fiscal Eletrônica para Consumidor Final – NFC-e

Manual de Padrões

O DANFE NFC-e tem por característica não trazer impressas as informações detalhadas

dos itens de mercadorias, que serão apresentadas no documento Detalhe da Venda ou no

resultado da consulta pública da NFC-e no portal da Secretaria de Fazenda.

No caso de emissão em contingência, é obrigatória a impressão do Detalhe da Venda e

do DANFE NFC-e, sendo que, nesta hipótese, deverá ser impressa uma segunda via do

DANFE NFC-e que deverá permanecer a disposição do Fisco no estabelecimento até que

tenha sido transmitida e autorizada a respectiva NFC-e emitida em contingência. Esta

obrigação poderá, a critério da Unidade Federada, ser dispensada.

Esta segunda via deverá estar identificada como “Via do Estabelecimento” conforme

modelo constante da figura 6 a seguir. Alternativamente a impressão da segunda via do

DANFE NFC-e quando de emissão em contingência, o contribuinte poderá optar pela

guarda eletrônica do respectivo arquivo XML da NFC-e.

Para poder fazer uso desta opção de guarda eletrônica do arquivo XML emitido em

contingência, deverá, previamente, lavrar termo no livro Registro de Utilização de

Documentos Fiscais e Termos de Ocorrência - modelo 6, ou formalizar declaração de opção

segundo disciplina que vier a ser estabelecida por sua Unidade Federada, assumindo total

responsabilidade pela guarda do arquivo e declarando ter ciência que não poderá,

posteriormente, alegar problemas técnicos para justificar a eventual perda desta informação

eletrônica que está sob sua posse, assumindo as consequências legais por ventura

cabíveis.

Pág. 7/ 7
