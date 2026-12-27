# NT-011--SE-CGNFSe---V1.0

> Conversão automática do PDF original `NT-011--SE-CGNFSe---V1.0.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Na conversão, linhas de tabela se partiram ou células se juntaram (páginas 14 e 15): a linha com o código pode trazer só o começo da regra, e a exceção, a condição ou o valor fica nas linhas de baixo, sem o código. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

> **Texto riscado sem marca.** O que o PDF risca foi retirado e não vale. Na conversão, parte desse texto ficou sem a marca ~~assim~~ (página 3) e parece vigente. Confira na linha "Riscado no original", no fim da página: ela traz o que o PDF risca ali. Na dúvida, vale o PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->

Projeto Reforma Tributária do Consumo –

Nota Fiscal de Serviço Eletrônica de Plataformas e Serviços Digitais – NFS-e Digi

Nota Técnica Nº 011 – Versão 1.00

11 de dezembro de 2026

Secretaria-Executiva do Comitê Gestor da Nota Fiscal de Serviço

Eletrônica de Padrão Nacional (SE/CGNFS-e)


<!-- página 2 -->

Sumário

1. Introdução ........................................................................................................................ 3

2. Contexto da Reforma Tributária e Motivação da NFS-e Digi ......................................... 4

3. Tratamento Tributário das Operações .............................................................................. 5

4. Público-Alvo, Enquadramento e Credenciamento ........................................................... 6

5. Pilares Tecnológicos ......................................................................................................... 8

5.1 Adoção Nativa do Protocol Buffers – Protobuf ....................................................... 8

5.2 Reporte Contínuo em Fluxo de Eventos .................................................................. 9

5.3 Operações Individualizadas (Unidades Atômicas) ................................................ 11

5.4 Arquitetura Desacoplada e Validação em Dois Estágios ....................................... 12

5.5 Imutabilidade dos Dados e Cadeia de Guarda Probatória...................................... 13

5.6 Autenticação e Segurança ...................................................................................... 13

5.7 Motor de Regras e Qualidade de Dados................................................................. 14

5.8 Comparativo: Modelo Tradicional × NFS-e Digi .................................................. 14

6. Fluxo de Recepção, Processamento e Consulta das Operações ..................................... 16

6.1 Estruturação das Informações e Formação dos Lotes ............................................ 16

6.2 Fluxo de Recepção dos Lotes ................................................................................. 16

6.3 Confirmação de Recebimento do Lote ................................................................... 16

6.4 Desunitização e Identificação das Operações ........................................................ 17

6.5 Processamento Individual das Operações .............................................................. 17

6.6 Processamento Síncrono e Assíncrono .................................................................. 18

6.7 Consulta dos Resultados do Processamento .......................................................... 18

6.8 Considerações sobre Rastreabilidade e Governança .............................................. 18

7. Layout da NFS-e Digi .................................................................................................... 19

2


<!-- página 3 -->

1. Introdução

Este documento apresenta a primeira versão do layout da Nota Fiscal de Serviço Eletrônica

de Plataformas e Serviços Digitais - NFS-e Digi, de padrão nacional.

A NFS-e Digi tem como público-alvo as pessoas jurídicas que explorem atividades próprias

de plataformas e serviços digitais para intermediação, disponibilização ou comercialização de

serviços em ambiente eletrônico, em operações cujas características demandam tratamento específico

no âmbito do novo modelo nacional.

Para isso, observadas as particularidades e volumetria de operações realizadas no contexto das

plataformas digitais, a NFS-e Digi adotará a tecnologia de Reporte de Operação de Consumo –

ReOps, sistemática que permite aos contribuintes enviar à Administração Tributária, em lote e de

forma individualizada, as informações sobre suas operações de consumo, em atendimento às

exigências da Reforma Tributária sobre o Consumo - RTC quanto à Contribuição sobre Bens e

Serviços - CBS e ao Imposto sobre Bens e Serviços - IBS.

Junto a esta nota técnica, será publicado, na seção de documentação técnica do portal da NFS-

e (https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica), o anexo listado abaixo:

• ANEXO_X-SNNFSeDigi-v1.00.xlsx

Este anexo possui o layout preliminar/inicial da NFS-e Digi que corresponde à primeira

versão desenvolvida no âmbito do ambiente da NFS-e Digi resultante de estudos técnicos e de Proof

of Concept - POC realizado com a participação de algumas empresas representativas do segmento de

plataformas e serviços digitais, com ampla atuação no mercado nacional. A iniciativa permitiu avaliar

alguns cenários operacionais reais e validar os requisitos tecnológicos e tributários necessários à

implementação da NFS-e Digi, tendo como base as disposições da Lei Complementar nº 116, de 31

de julho de 2003, da Lei Complementar nº 214, de 16 de janeiro de 2025 e dos regulamentos

correspondentes. Sua divulgação objetiva dar transparência aos entes, às empresas prestadoras de

serviço e de Tecnologia da Informação – TI e aos contribuintes do novo padrão que passará a vigorar

a partir de data definida em Ato Conjunto do Comitê Gestor do IBS - CGIBS e da Receita Federal do

Brasil – RFB. Esta primeira versão de layout da NFS-e Digi foi concebida com foco nos

Prestadores de Serviços Digitais de streaming enquadrados nos subitens 1.03, 1.05 e 1.09 da Lei

Complementar nº 116/2003, segmento caracterizado pelo elevado volume de operações e por

particularidades que demandam tratamento específico no novo modelo fiscal.

3

> **Riscado no original (texto retirado nesta versão):** e

<!-- página 4 -->

Para maiores detalhes sobre a arquitetura, os padrões de integração e os aspectos técnicos do

ambiente, será disponibilizado oportunamente um manual para desenvolvedores que também estará

disponível na seção de documentação técnica do portal da NFS-e.

Ademais, será publicado no portal da NFS-e o cronograma de implantação das

funcionalidades presentes nesta Nota Técnica, bem como a disponibilização de ambiente de testes

para empresas desenvolvedoras e contribuintes.

2. Contexto da Reforma Tributária e Motivação da NFS-e Digi

A Reforma Tributária sobre o Consumo - RTC introduziu um novo modelo de tributação sobre

o consumo baseado no Imposto sobre Bens e Serviços - IBS e na Contribuição sobre Bens e Serviços

- CBS, estabelecendo requisitos relacionados à identificação individualizada das operações, à

determinação do local de destino do consumo, à apropriação de créditos tributários e ao

compartilhamento tempestivo de informações entre os entes responsáveis pela administração

tributária.

Nesse contexto, os modelos de negócio operados por plataformas digitais apresentam

características específicas que demandam soluções tecnológicas diferenciadas para atendimento das

obrigações tributárias. Tais ambientes são caracterizados pelo elevado volume de transações, pelo

processamento contínuo de operações, pela participação de múltiplos agentes econômicos e pela

necessidade de transmitir informações detalhadas em escala compatível com a dinâmica de suas

atividades.

Embora o modelo tradicional da NFS-e atenda adequadamente à emissão de documentos

fiscais em operações convencionais de prestação de serviços, a crescente digitalização da economia

e os requisitos decorrentes da implementação do IBS e da CBS demandam mecanismos mais

aderentes à realidade operacional das plataformas digitais, especialmente quanto ao reporte

estruturado de grandes volumes de operações realizadas em ambiente eletrônico.

Adicionalmente, a implementação da Reforma Tributária do Consumo demanda a

disponibilização de informações operacionais em nível de detalhamento compatível com os novos

mecanismos de apuração, repartição e controle do IBS e da CBS. Nesse cenário, determinados

modelos tradicionais de emissão documental, concebidos para a geração individualizada de

documentos fiscais, podem não representar de forma otimizada a dinâmica operacional das

plataformas digitais, as quais processam volumes expressivos de eventos econômicos em bases

diárias e mensais. Para atender a esse contexto, a NFS-e Digi foi concebida como uma infraestrutura

4


<!-- página 5 -->

de recepção e processamento contínuo de operações, alinhada à tendência internacional de

Continuous Transaction Controls - CTC, possibilitando o compartilhamento estruturado e tempestivo

das informações necessárias às administrações tributárias.

Com o objetivo de atender a essas necessidades, o modelo foi destinado ao registro e à

transmissão de informações relativas às operações realizadas por plataformas digitais. Sua concepção

está fundamentada na utilização da tecnologia ReOps, ambiente desenvolvido para permitir o

recebimento, processamento e compartilhamento de informações operacionais em larga escala, de

forma padronizada, segura e interoperável.

A solução foi projetada para suportar o reporte individualizado das operações econômicas,

possibilitando a captura de informações necessárias à aplicação das regras tributárias relativas ao IBS,

à CBS e, quando aplicável, ao Imposto sobre Serviços de Qualquer Natureza - ISSQN, inclusive

durante o período de transição entre os modelos tributários. Adicionalmente, o modelo favorece a

rastreabilidade das operações, a melhoria da qualidade dos dados compartilhados com as

administrações tributárias e a integração com os ecossistemas tecnológicos previstos para a

operacionalização da RTC.

Dessa forma, a NFS-e Digi constitui um instrumento voltado à modernização do reporte fiscal

das plataformas digitais, alinhando os requisitos tributários estabelecidos pela RTC às necessidades

de escalabilidade, desempenho e governança inerentes aos ambientes digitais de grande volume

transacional.

3. Tratamento Tributário das Operações

Durante o período de transição decorrente da implementação da RTC, coexistirão informações

associadas a diferentes tributos para uma mesma operação. Em razão disso, a estrutura da NFS-e Digi

está sendo projetada para comportar, de forma independente e complementar, os elementos

necessários à identificação, ao cálculo e ao reporte dos tributos aplicáveis, preservando a

compatibilidade com os modelos atualmente utilizados e permitindo a evolução gradual dos processos

de apuração e arrecadação.

Para viabilizar esse tratamento, o layout preliminar/inicial da NFS-e Digi prevê grupos

específicos destinados ao reporte das informações tributárias relacionadas ao IBS, à CBS e ao ISSQN,

contemplando os elementos necessários à classificação tributária das operações, à determinação do

local de incidência, à definição das alíquotas aplicáveis e à apuração dos respectivos valores dos

tributos.

5


<!-- página 6 -->

4. Público-Alvo, Enquadramento e Credenciamento

O público-alvo da NFS-e Digi compreende pessoas jurídicas que explorem atividades de

plataformas digitais ou prestem serviços digitais em ambiente eletrônico, especialmente aquelas

sujeitas às disposições do art. 22 da Lei Complementar nº 214, de 2025, ou cujas características

operacionais demandem elevado volume de reporte de informações tributárias.

Nos termos do § 1º do art. 22 da Lei Complementar nº 214, de 16 de janeiro de 2025,

considera-se plataforma digital a entidade que atua como intermediária entre fornecedores e

adquirentes em operações ou importações realizadas de forma não presencial ou por meio eletrônico

e que, adicionalmente, controla pelo menos um dos elementos essenciais da operação, quais sejam a

cobrança, o pagamento, a definição dos termos e condições ou a entrega.

Por outro lado, a legislação exclui desse conceito as entidades que executam exclusivamente

atividades de fornecimento de acesso à internet, prestação de serviços de pagamento por instituições

autorizadas pelo Banco Central, publicidade ou busca e comparação de fornecedores, desde que não

sejam remuneradas com base nas vendas realizadas.

Dessa forma, para fins da Lei Complementar nº 214/2025, o enquadramento como plataforma

digital depende não apenas da intermediação da operação realizada em ambiente eletrônico, mas

também do efetivo controle sobre ao menos um dos elementos essenciais da transação.

Além das Plataformas Digitais, a NFS-e Digi destina-se também à formalização das operações

de determinados serviços digitais, tais como os realizados por Prestadores de Serviços Digitais de

streaming, abrangendo os serviços enquadrados nos subitens da lista de serviços anexa à Lei

Complementar nº 116, de 31 de julho de 2003:

1.03 - Processamento, armazenamento ou hospedagem de dados, textos, imagens, vídeos,

páginas eletrônicas, aplicativos e sistemas de informação, entre outros formatos, e congêneres.

1.05 – Licenciamento ou cessão de direito de uso de programas de computação.

1.09 - Disponibilização, sem cessão definitiva, de conteúdos de áudio, vídeo, imagem e texto

por meio da internet, respeitada a imunidade de livros, jornais e periódicos (exceto a

distribuição de conteúdos pelos prestadores de Serviço de Acesso Condicionado, de que trata

a Lei no 12.485, de 12 de setembro de 2011, sujeita ao ICMS).

6


<!-- página 7 -->

As definições operacionais e normativas relacionadas à NFS-e Digi ainda estão sendo

avaliadas conjuntamente pelo CGNFS-e, pela RFB e pelo CGIBS, no âmbito de suas respectivas

competências relacionadas à regulamentação da NFS-e e da Reforma Tributária sobre o

Consumo. Em razão disso, os procedimentos definitivos relativos à adesão ao modelo, ao

credenciamento e à habilitação de contribuintes, à emissão dos documentos fiscais e aos demais

aspectos operacionais serão oportunamente disciplinados por meio de Resolução do CGNFS-e, dos

regulamentos do IBS e da CBS e dos respectivos atos complementares. Não obstante, com base nas

discussões atualmente em curso, vislumbra-se, em caráter preliminar, a adoção das diretrizes

descritas a seguir.

A adesão ao modelo da NFS-e Digi compreenderá a aplicação de um regime especial de

emissão de documentos fiscais e será facultativa para os Prestadores de Serviços Digitais e para as

Plataformas Digitais, ao menos relativamente aos serviços próprios, permanecendo possível a

utilização da NFS-e convencional, desde que observadas todas as regras e requisitos aplicáveis à

emissão desse documento fiscal. A prestação das informações de que trata o § 5º do art. 22 da Lei

Complementar nº 214, de 2025, em princípio, deverá ser realizada por meio da NFS-e Digi, ainda que

tenha sido utilizada a NFS-e convencional para apuração do IBS e da CBS sobre suas próprias

operações.

Contudo, uma vez formalizada a adesão à NFS-e Digi para as operações abrangidas por esse

modelo, não será permitida a emissão de NFS-e convencional com destaque do IBS e da CBS para

essas mesmas operações. Nesses casos, as eventuais NFS-e convencionais emitidas para atendimento

de exigências específicas da legislação municipal ou para fins de destaque e apuração do ISSQN

deverão ser emitidas sem novo destaque do IBS e da CBS, utilizando o Código de Situação Tributária

- CST 820: "Tributação em documento específico", conforme tabela de códigos publicada em

documentação técnica própria.

Dessa forma, os regimes especiais atualmente adotados pelos municípios para fins de

apuração e recolhimento do ISSQN poderão ser mantidos, observadas as respectivas legislações

locais. Alternativamente, os entes municipais poderão aderir à NFS-e Digi para fins de apuração

do ISSQN, hipótese em que os regimes especiais anteriormente adotados poderão ser revistos

ou substituídos, conforme regulamentação local.

A emissão da NFS-e Digi estará condicionada ao prévio credenciamento do contribuinte,

abrangendo Plataformas Digitais e Prestadores de Serviços Digitais aptas à utilização do novo

modelo. As regras, procedimentos e condições para credenciamento, conforme disposto acima, serão

definidos em ato específico. Entre as alternativas em avaliação, encontra-se a possibilidade de

7


<!-- página 8 -->

realização da opção por meio dos portais da NFS-e, da RFB e/ou do CGIBS, com posterior

cadastramento, habilitação e vinculação do contribuinte ao regime especial do novo modelo de

emissão.

Após essas definições normativas e em momento oportuno, será disponibilizada seção

específica da NFS-e Digi no Portal Nacional da NFS-e, contendo as orientações operacionais, os

procedimentos de adesão, credenciamento e demais informações necessárias à utilização do novo

modelo.

5. Pilares Tecnológicos

Conforme mencionado, a NFS-e Digi adotará a tecnologia de Reporte de Operação de

Consumo – ReOps. Concebido para modelos de negócio com alto volume de operações, como

plataformas e serviços digitais, a sustentação operacional da NFS-e Digi apoia-se em um conjunto

de diretrizes e escolhas arquiteturais integradas que asseguram alta capacidade de processamento,

resiliência e rigor probatório. O funcionamento dessas tecnologias e a dinâmica de seus componentes

estruturantes são detalhados a seguir.

5.1 Adoção Nativa do Protocol Buffers – Protobuf

O Protocol Buffers (Protobuf) é um mecanismo de serialização de dados estruturados

desenvolvido pelo Google, independente de linguagem de programação e de plataforma.

Conceitualmente, desempenha função semelhante à de formatos como XML e JSON, porém com

maior eficiência de processamento e menor volume de dados trafegados, em razão de sua

representação binária compacta.

A estrutura das mensagens é definida em arquivos de esquema com extensão .proto, nos quais

são especificados os campos, seus tipos de dados e respectivos identificadores numéricos. A partir

desses esquemas, ferramentas oficiais geram automaticamente o código necessário para serialização

e desserialização das mensagens em diversas linguagens de programação. Dessa forma, os sistemas

consumidores utilizam os esquemas publicados para produzir e interpretar os dados, dispensando a

construção manual das mensagens.

Entre as principais vantagens do Protobuf, destacam-se:

8


<!-- página 9 -->

• utilização de representação binária compacta, resultando em mensagens

significativamente menores que suas equivalentes em XML ou JSON, com consequente

redução do consumo de banda e armazenamento;

• maior desempenho nos processos de serialização e desserialização, favorecendo

integrações de alto volume e baixa latência;

• definição explícita dos tipos de dados no esquema, contribuindo para a consistência e

validação das informações; e

• evolução compatível dos layouts, permitindo a inclusão de novos campos sem

comprometer a interoperabilidade com implementações de versões anteriores.

Adicionalmente, os dados validados podem ser convertidos e disponibilizados em outros

formatos amplamente utilizados, como XML, JSON e Parquet, quando necessário à integração com

sistemas consumidores.

Sob a perspectiva de eficiência computacional, estudos comparativos demonstram que a

utilização do Protobuf pode resultar em arquivos até 6,2 vezes menores, redução de aproximadamente

60% no tempo de processamento para serialização e consumo de memória significativamente inferior

quando comparado a implementações equivalentes baseadas em XML.

Nesse contexto, a NFS-e Digi adota o Protobuf como formato nativo tanto para a recepção de

dados por meio de suas APIs quanto para a comunicação interna entre microsserviços. Essa

arquitetura possibilita o processamento e a persistência de bilhões de registros com elevada eficiência,

reduzindo custos de armazenamento, tráfego de rede e utilização de recursos computacionais.

Para assegurar a interoperabilidade com sistemas externos que demandem formatos

específicos, inclusive soluções baseadas em XML utilizadas por administrações tributárias e

contribuintes, a NFS-e Digi disponibiliza uma Camada de Adaptação (Anti-Corruption Layer - ACL)

em sua borda de saída. Essa camada possibilitará a transformação automatizada das estruturas

internas em Protobuf para esquemas XSD e outros formatos de intercâmbio, preservando a

independência tecnológica da plataforma e minimizando impactos sobre os sistemas integrados.

5.2 Reporte Contínuo em Fluxo de Eventos

Na arquitetura da NFS-e Digi, as plataformas digitais devem transmitir as operações em fluxo

contínuo, preferencialmente de forma concomitante ou imediatamente posterior à ocorrência do fato

gerador (Near Real Time - NRT). Essa abordagem substitui o modelo tradicional baseado na

9


<!-- página 10 -->

consolidação e transmissão periódica de arquivos declaratórios em momentos específicos, como ao

final do período de apuração.

Sob a perspectiva da infraestrutura tecnológica, a ingestão contínua permite distribuir a carga

de processamento ao longo do tempo, mitigando os picos de utilização de rede, armazenamento e

capacidade computacional normalmente associados aos prazos de entrega de declarações periódicas.

Adicionalmente, a solução foi concebida para operar em regime contínuo, permitindo que os

processos de recepção, validação, apuração e fiscalização acompanhem a dinâmica das operações

econômicas com elevado grau de tempestividade.

Nesse contexto, a adoção da transmissão em fluxo contínuo (streaming) apresenta vantagens

operacionais relevantes quando comparada a modelos baseados na retenção e no agrupamento prévio

de transações (buffering):

• Redução da latência operacional

No modelo de streaming, os eventos podem ser transmitidos logo após sua ocorrência ou

conclusão, possibilitando seu processamento em tempo próximo ao real (NRT). Em contrapartida, o

modelo de buffering exige a retenção temporária das operações para posterior agrupamento e envio,

introduzindo atrasos inerentes ao processo de consolidação.

• Menor consumo de recursos computacionais nos sistemas emissores

A transmissão contínua reduz a necessidade de manutenção de estruturas intermediárias

para armazenamento temporário, ordenação e agrupamento de grandes volumes de dados. Já os

modelos baseados em buffering tendem a demandar recursos adicionais de memória, processamento

e gerenciamento de filas para retenção e consolidação das transações antes de sua transmissão.

• Distribuição uniforme da carga de processamento e tráfego

A transmissão contínua favorece uma utilização mais equilibrada da infraestrutura,

distribuindo o volume de dados ao longo do tempo. Em contrapartida, o envio periódico de lotes

previamente consolidados pode gerar concentrações de tráfego e processamento em determinados

intervalos, exigindo maior capacidade de absorção de picos por parte dos sistemas envolvidos.

10


<!-- página 11 -->

• Maior eficiência na composição das mensagens

A transmissão em fluxo contínuo permite compartilhar informações comuns entre

múltiplas operações, reduzindo redundâncias na estrutura das mensagens. Por outro lado,

determinados modelos de agrupamento prévio podem exigir a repetição de informações de contexto

para diferentes conjuntos de operações, aumentando o volume total de dados transmitidos e a

probabilidade de aproximação dos limites máximos de tamanho das mensagens.

Dessa forma, a adoção do modelo de transmissão contínua contribui para maior

tempestividade na disponibilização das informações fiscais, melhor aproveitamento dos recursos

computacionais e simplificação da arquitetura dos sistemas emissores, ao mesmo tempo em que

preserva a escalabilidade necessária para o tratamento de grandes volumes de operações.

5.3 Operações Individualizadas (Unidades Atômicas)

A operação individual constitui a unidade fundamental de processamento da NFS-e Digi.

Embora as plataformas transmitam as transações agrupadas em lotes para otimizar o transporte pela

rede de dados, o componente interno de desunitização decompõe o pacote binário e individualiza

cada transação pelo identificador único informado pela plataforma.

Dessa forma, no âmbito da NFS-e Digi, a rastreabilidade e a individualização das operações

fundamentam-se em uma chave de identificação composta e unívoca declarada diretamente pela

própria plataforma digital no documento fiscal. A identificação de cada operação individual é formada

pela combinação entre o identificador único (id) da NFS-e Digi e o número sequencial da operação,

ambos informados pela plataforma no documento.

Essa estrutura garante a autonomia operacional de cada transação atômica durante a etapa de

desunitização, permitindo a validação individualizada e a rejeição granular de eventuais

inconsistências sem comprometer a autorização das demais operações válidas contidas no documento.

Além de assegurar a integridade probatória e o controle fiscal, essa chave composta é propagada ao

longo de todo o fluxo de apuração e distribuição, vinculando a operação. Assim, apesar de a NFS-e

Digi possuir um único identificador para um lote com N operações, cada operação contará com

identificação individual, obtida pela combinação desse identificador com o número sequencial

informado pela plataforma para cada operação.

11


<!-- página 12 -->

Após o recebimento e o aceite síncrono da NFS-e Digi pela API de recepção, o lote binário é

disposto no barramento de eventos para o início do processamento assíncrono interno, no qual ocorre

essa etapa de desunitização. Esse processo consiste em decompor o reporte e separar cada operação

em uma unidade atômica e autônoma de processamento, desfazendo o agrupamento inicial de envio.

Caso uma operação específica contida em um lote apresente erro de preenchimento ou

inconsistência cadastral, por exemplo, apenas essa operação é rejeitada pelo Motor de Regras. Todas

as demais operações válidas contidas no mesmo lote são processadas, autorizadas e distribuídas

normalmente. Isso previne que uma falha isolada comprometa o lote inteiro e permite que a

plataforma corrija o item rejeitado retransmitindo-o em um novo documento, com um novo

sequencial.

5.4 Arquitetura Desacoplada e Validação em Dois Estágios

A tecnologia ReOps utiliza uma arquitetura orientada a eventos, Event Driven

Architecture – EDA. A esteira de recepção e validação do ReOps é inteiramente desacoplada,

operando sob o padrão Fast Delegate. No primeiro estágio, de caráter síncrono, a API de recepção

restringe-se a validar a sintaxe do esquema Protobuf, conferir o cabeçalho de idempotência HTTP

para evitar duplicidades e gravar o lote original de forma durável. Concluída essa gravação em

repositório de alta velocidade, o sistema devolve imediatamente ao contribuinte o resultado da

transmissão do documento (Aceito ou Rejeitado), que atesta exclusivamente o recebimento do

arquivo.

No segundo estágio, de caráter assíncrono, o lote é publicado em um barramento de

eventos (Kafka). Em segundo plano, microsserviços especializados realizam a desunitização,

conforme mencionado no tópico anterior, efetuam o enriquecimento com dados cadastrais de CPF e

CNPJ e submetem cada operação ao Motor de Regras. Esse motor aplica as validações semânticas e

fiscais que estiverem vigentes. Esse desacoplamento estrito protege o serviço de ingestão na borda

contra oscilações de tempo de resposta causadas por eventuais latências em consultas a bases

externas. Assim, será disponibilizada uma API de consulta para que as plataformas possam, a partir

do identificador único (id) da NFS-e Digi, obter informação das validações atômicas dos lotes

emitidos.

12


<!-- página 13 -->

5.5 Imutabilidade dos Dados e Cadeia de Guarda Probatória

A garantia de validade jurídica da NFS-e Digi repousa no pilar da imutabilidade dos

dados. Cada dado recepcionado e validado é preservado exatamente como transmitido pelo

contribuinte, sem qualquer possibilidade de alteração, substituição ou exclusão em banco de dados.

A cadeia de guarda probatória é sustentada pelo encadeamento indissociável de cinco elementos: a

Assinatura Eletrônica Qualificada, o Hash do Payload, o id único do reporte, a Persistência em

Armazenamento com Trava de Imutabilidade (WORM) e a Trilha de Auditoria Segregada. A NFS-e

Digi não possui máquina de estados declaratória de cancelamento ou retificação interna. Qualquer

ajuste promovido pelo contribuinte é tratado como um novo evento imutável dotado de seu próprio

identificador, preservando-se o histórico temporal completo para fins de auditabilidade fiscal.

5.6 Autenticação e Segurança

As informações da NFS-e Digi têm caráter declaratório e constituem confissão do valor devido

de IBS e de CBS. Por isso, é essencial garantir que cada envio seja realizado por quem efetivamente

o declara, que os dados não sejam alterados durante a transmissão e que o emitente não possa,

posteriormente, negar o envio (não repúdio).

A NFS-e Digi adota o padrão OAuth 2.0 (RFC 6749), na modalidade Client Credentials,

indicada para a comunicação entre sistemas. Cada emitente recebe credenciais exclusivas (client_id

e client_secret) que servem unicamente para solicitar um token de acesso (Figura 01). Esse token

deve ser incluído em todas as chamadas às APIs, no cabeçalho HTTP “Authorization: Bearer”,

conforme a RFC 6750 (Figura 02). Requisições sem token válido são automaticamente rejeitadas.

<!-- figura dd045c774b32 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Fluxo: Obtenção do token OAuth (método POST)
>
> Participantes: Cliente e Receita Federal API.
>
> 1. Cliente ("Configuração cliente": `client_id`, `client_secret`, `grant_type`) → Receita Federal API: Requisição POST (selo "Método POST") para `https://api.receitafederal.gov.br/token`, com `client_id`, `client_secret` e `grant_type` = `client_credentials`.
> 2. Receita Federal API → Cliente: Token OAuth, na resposta:
>
> ```
> { "access_token" : "eyJhbGciOuJIUzI1NiIsInR5VCi6IkpXVCJ9.eyJh ..." }
> ```

<!-- figura f230126e6ce5 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Fluxo: Envio de requisição com Bearer Token
>
> Participantes: Cliente Autorizado (com Bearer Token) e a API.
>
> 1. Cliente Autorizado → API: Requisição POST para `https://api.receitafederal.gov.br/urgos/evento/v1`[?], com o cabeçalho:
>
> ```
> Authorization : Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXCVC9.eyJh...
> ```
>
> 2. API → Resposta:
>
> ```
> { "protocolo": 2409573086, data_protocolo": 2024-04-[ilegível]5377Z}
> ```

Figura 01: Fluxo de Gerar Token na API (Método POST) Figura 02: Fluxo de Chamada de API com Bearer Token (Método POST)

Toda a comunicação ocorre por canal criptografado (TLS/HTTPS). Após a validação, os

reportes recebem assinatura eletrônica qualificada da Administração Tributária e não podem mais ser

13


<!-- página 14 -->

alterados. Eventos como os relacionados a cancelamentos, substituições e devoluções são enviados

separadamente e vinculados ao reporte original. As operações que sofrerem uma rejeição assíncrona

na NFS-e Digi original serão ajustadas em novo envio de NFS-e Digi com essas operações. Registros

de auditoria e logs de acesso asseguram a rastreabilidade das operações. As credenciais devem ser

tratadas pelo contribuinte como informação sigilosa.

Em síntese, a combinação do Protobuf, das APIs e do OAuth 2.0 permite à tecnologia ReOps

receber grandes volumes de operações com menor custo, maior desempenho e segurança jurídica,

aproximando a NFS-e Digi dos modelos de negócio atuais.

5.7 Motor de Regras e Qualidade de Dados

O Motor de Regras e Qualidade de Dados processa as operações reportadas. Ele executa as

validações cadastrais e tributárias, enriquece as informações, faz a correlação com as tabelas de

referência e aplica as regras de negócio que garantem a consistência dos dados.

As validações são realizadas de forma assíncrona, após o recebimento do lote. O resultado é

comunicado ao contribuinte por meio dos eventos de processamento.

5.8 Comparativo: Modelo Tradicional × NFS-e Digi

A NFS-e Digi não pretende substituir os modelos atuais existentes (NFS-e, NF-e, CT-e etc),

mas oferecer uma alternativa para cenários de grande volume, processamento contínuo e

compartilhamento de informações em tempo próximo ao da ocorrência dos fatos econômicos.

O quadro abaixo traz um comparativo entre os modelos tradicionais e a NFS-e Digi, além dos

impactos/vantagens práticas da adoção desse modelo:

| Critério |  | Modelo tradicional |  | NFS-e Digi | Impacto prático / vantagem |
| --- | --- | --- | --- | --- | --- |
|  |  | (NFS-e, NF-e, CT-e |  |  |  |
|  |  | etc.) |  |  |  |
| Assinatura e não repúdio | Assinatura digital no XML (XMLDSig) realizada na origem (cliente) ou pela |  |  | Autenticação por token, trilhas de auditoria e mecanismos centralizados de | Reduz o processamento criptográfico nos sistemas dos contribuintes e simplifica o |

14


<!-- página 15 -->

| Critério |  | Modelo tradicional |  | NFS-e Digi | Impacto prático / vantagem |
| --- | --- | --- | --- | --- | --- |
|  |  | (NFS-e, NF-e, CT-e |  |  |  |
|  |  | etc.) |  |  |  |
|  | administração tributária. |  |  | integridade e não repúdio. | gerenciamento de certificados. |
| Flexibilidade e escopo | Estrutura rígida, baseada em layouts e schemas específicos para cada documento. |  |  | Arquitetura modular com endpoints especializados por tipo de operação. | Cada integração usa apenas os serviços e dados necessários ao seu processo de negócio. |
| Formato dos dados | XML (estruturado por XML Schema – XSD). |  |  | Protocol Buffers (Protobuf). | Compactação binária eficiente, serialização mais rápida e menor consumo de banda e armazenamento. |
| Autenticação | TLS com certificado digital (A1/A3) nas requisições. |  |  | OAuth 2.0 (tokens de acesso com tempo de vida controlado). | Autenticação mais simples, menor complexidade operacional e integração facilitada com plataformas e APIs modernas. |
| Transmissão | Processamento síncrono ou assíncrono baseado em documentos XML. |  |  | Envio estruturado de operações em lote ou unitizadas, otimizado para alto volume. | Maior throughput e melhor adequação a grandes volumes e processamento em tempo quase real. |
| Delegação (software houses) | Procuração eletrônica, compartilhamento de certificados ou mecanismos específicos de autorização. |  |  | Delegação nativa baseada em OAuth 2.0 (escopos e granularidade de permissões). | Autorizações mais seguras, controladas e transparentes, sem compartilhar chaves privadas ou certificados. |

15


<!-- página 16 -->

6. Fluxo de Recepção, Processamento e Consulta das Operações

6.1 Estruturação das Informações e Formação dos Lotes

No modelo adotado pela NFS-e Digi, com tecnologia ReOps, as informações são transmitidas

em formato estruturado utilizando mensagens serializadas em Protobuf, organizadas em lotes

compostos por N operações.

Cada lote constitui a unidade de transmissão entre o contribuinte e o ambiente da NFS-e Digi,

podendo conter diferentes agrupamentos de operações conforme sua natureza e características como,

por exemplo, a classificação tributária da operação.

Antes da transmissão, as operações devem ser geradas em conformidade com o layout oficial

da NFS-e Digi, observando as regras de preenchimento, domínios de validação e dependências

previstas para cada campo. As operações são agrupadas em um único documento e encaminhadas à

plataforma por meio de uma Application Programming Interface - API específica de recepção.

6.2 Fluxo de Recepção dos Lotes

Após a autenticação da aplicação junto à plataforma e obtenção do respectivo token de acesso,

o documento é transmitido por meio da API de recepção. Durante essa etapa são executadas

validações síncronas relacionadas à autenticidade da requisição, integridade da mensagem, estrutura

do arquivo e conformidade básica do layout informado.

Concluídas as validações preliminares com sucesso, o ambiente retorna imediatamente uma

confirmação de recebimento do lote. Caso sejam identificadas inconsistências estruturais, a

transmissão é rejeitada e são retornadas as respectivas mensagens de erro.

Importante destacar que a mensagem retornada nesta etapa representa exclusivamente a

confirmação de recebimento do lote pelo ambiente, não correspondendo à aceitação definitiva das

operações nele contidas.

6.3 Confirmação de Recebimento do Lote

A confirmação de recebimento é gerada pela plataforma no momento da aceitação síncrona

da transmissão. Os contribuintes usuários do ambiente devem manter registrados os identificadores

(ids) dos documentos transmitidos, bem como o controle de suas respectivas autorizações e rejeições.

16


<!-- página 17 -->

Essas informações devem ser armazenadas pelo sistema transmissor, de forma a viabilizar consultas

posteriores ao processamento das solicitações e, quando necessário, o reprocessamento de

documentos que tenham sido rejeitados.

Esse identificador único para cada documento recepcionado constitui o principal mecanismo

de rastreabilidade do processamento, permitindo acompanhar a situação das operações transmitidas

ao longo de todo o ciclo de tratamento pelo ambiente da NFS-e Digi.

6.4 Desunitização e Identificação das Operações

Após a recepção, o lote é submetido ao processo interno de desunitização que, conforme

descrito nos tópicos anteriores, consiste na individualização das operações nele contidas para fins de

processamento independente.

Nessa etapa, cada operação passa a receber uma identificação própria, composta pelo

identificador do documento (id) acrescido do número sequencial da operação, ambos informados pela

plataforma. Dessa forma, cada operação passa a possuir um identificador único, permitindo sua

rastreabilidade individual ao longo de todo o ciclo de processamento no ambiente da NFS-e Digi.

6.5 Processamento Individual das Operações

Uma vez desunitizadas, as operações são processadas individualmente, de forma que a

aceitação, rejeição ou ocorrência de erro em determinada operação não interfere no resultado das

demais operações pertencentes ao mesmo lote.

Durante o processamento são executadas diversas verificações, entre as quais:

• validação das regras de negócio;

• validação de tabelas e códigos de domínio;

• verificação de consistência das informações;

• verificação de unicidade dos registros;

• enriquecimento dos dados, quando aplicável;

• controles internos de integridade e rastreabilidade.

Essa abordagem possibilita maior robustez operacional, reduzindo impactos decorrentes de

rejeições parciais e permitindo o tratamento individualizado de eventuais inconsistências

identificadas.

17


<!-- página 18 -->

6.6 Processamento Síncrono e Assíncrono

Na fase síncrona, executada durante a recepção do lote, são realizadas apenas validações

estruturais e de integridade necessárias para o aceite da transmissão, culminando na geração de uma

mensagem de recebimento ou de rejeição do documento.

Já o processamento das operações ocorre de forma assíncrona, em etapas internas executadas

após a recepção do lote. Isso permite maior escalabilidade e desempenho da solução, evitando que o

contribuinte aguarde o processamento completo durante a transmissão dos dados.

Como consequência, o resultado definitivo do tratamento das operações não é disponibilizado

imediatamente após a transmissão, devendo ser consultado posteriormente por meio dos serviços

próprios de consulta.

6.7 Consulta dos Resultados do Processamento

A consulta dos resultados do processamento é realizada mediante utilização do id da NFS-e

Digi que foi processado, após nova autenticação da aplicação junto ao ambiente de integração.

Por meio dessa consulta, o contribuinte poderá acompanhar a situação de processamento das

operações, que poderá indicar, entre outros estados: em processamento; processada com sucesso;

rejeitada por erro de validação.

Quando houver rejeições ou inconsistências, os retornos disponibilizarão os respectivos

códigos e descrições dos erros identificados, possibilitando a correção das informações e eventual

retransmissão das operações afetadas em um novo documento.

6.8 Considerações sobre Rastreabilidade e Governança

A arquitetura da NFS-e Digi foi concebida para garantir rastreabilidade completa das

informações transmitidas, desde o recebimento do lote até o resultado final do processamento. A

utilização de validações, identificadores únicos das operações e processamento individualizado

permite auditoria, monitoramento e tratamento granular das ocorrências identificadas durante o ciclo

de vida dos reportes encaminhados ao ambiente.

Esse modelo favorece a confiabilidade, a escalabilidade e a integridade do processo de

recepção e tratamento das informações reportadas pelas plataformas e serviços digitais.

18


<!-- página 19 -->

7. Layout da NFS-e Digi

Importante destacar que o layout apresentado no ANEXO_X-SNNFSeDigi-v1.00.xlsx possui

caráter inicial e preliminar, tendo sido elaborado com o propósito de viabilizar as primeiras discussões

técnicas e permitir o início dos processos de adequação por parte dos contribuintes e demais

interessados.

Esta versão representa o estágio atual dos trabalhos conduzidos pelo Comitê Gestor da NFS-

e - CGNFS-e, pela Receita Federal do Brasil – RFB e pelo Comitê Gestor do IBS – CGIBS,

responsáveis pela regulamentação e implementação da NFS-e Digi, sendo esperado que o modelo

passe por evoluções contínuas à medida que avançam as análises operacionais, normativas e

tecnológicas relacionadas ao novo documento fiscal.

A concepção desta primeira versão teve como foco prioritário os Prestadores de Serviços

Digitais de streaming, especialmente aqueles enquadrados nos subitens 1.03 (processamento,

armazenamento ou hospedagem de dados, textos, imagens, vídeos, páginas eletrônicas, aplicativos e

sistemas de informação), 1.05 (licenciamento ou cessão de direito de uso de programas de

computação) e 1.09 (disponibilização, sem cessão definitiva, de conteúdos de áudio, vídeo, imagem

e texto por meio da internet) da Lei Complementar nº 116, de 2003, segmento que apresenta elevado

volume transacional e características operacionais que demandam tratamento específico no âmbito

da NFS-e Digi.

Os trabalhos de especificação e aperfeiçoamento do modelo permanecem em andamento e

contemplarão a avaliação de novos cenários de negócio, requisitos operacionais e necessidades de

diferentes setores econômicos abrangidos pelo conceito de Plataformas Digitais e Prestadores de

Serviços Digitais.

Nesse contexto, estão previstas reuniões técnicas e atividades de interlocução com

representantes dos contribuintes de diferentes verticais de Plataformas Digitais, com o objetivo de

colher subsídios, validar premissas, aprimorar o layout e assegurar que as futuras evoluções da NFS-

e Digi atendam adequadamente às particularidades de cada segmento econômico, sem prejuízo da

observância das diretrizes normativas e dos objetivos de simplificação e padronização das

administrações tributárias.

Para melhor compreensão das informações disponibilizadas no Anexo XXX que dispõe sobre

o layout preliminar e inicial da NFS-e Digi, segue um breve glossário.

19


<!-- página 20 -->

• CAMPO

Nome do atributo definido no esquema (.proto), associado a um número de campo (tag

numérica) e tipo de dado.

• ELE

Elemento ou valor do campo que deve ser informado. Pode ser dos tipos:

o ID: Campo identificador do documento;

o E: Element (Elemento), atributo deve ser informado no campo;

o G: Group (Grupo) – grupo de informações que será formado por elements (E), choice

elements (CE) ou outros grupos;

o CG: Choice Group (Grupo de Escolha) – identifica um grupo que deverá ser

informado a depender da escolha do emitente;

o CE: Choice Element (Elemento de Escolha), elemento de uma lista pré-determinada,

a ser preenchida pelo emitente.

• TIPO

Tipo do campo que deve ser informado para a tag específica. Pode ser dos tipos:

o ID: Identificador;

o N: Numérico;

o C: Caractere;

o D: Data.

Nas tags G ou CG (Group ou Choice Group), como são apenas informações de agrupamento

de campos, não há um tipo relacionado.

• TAM.

Tamanho da informação para o campo/tag. Por exemplo:

o 14: Campo de tamanho fixo com 14 caracteres ou números;

o 1-150: Campo de tamanho variável, podendo possuir de 1 a 150 caracteres ou

números;

20


<!-- página 21 -->

o 1-3V2: Campo de tamanho variável, podendo possuir de 1 a 3 números mais duas

casas decimais.

Nas tags G ou CG (Group ou Choice Group), como são apenas informações de agrupamento

de campos, não há um tamanho relacionado.

• NÍVEL

Nível hierárquico de dados (grupos e elementos) que compõem a estrutura Protobuf da NFS-

e Digi. Especifica a relação de subordinação (estrutura em árvore/pai-filho) entre os blocos de

informação do lote, por exemplo:

o Nível 1 (Topo/Cabeçalho): Identifica o nó raiz da mensagem, contendo metadados

gerais como dados do remetente, declarante e tipo de operação

o Níveis Intermediários (Níveis 2 a 8): Organizam o encadeamento de grupos de

informações compartilhadas — tais como classificação tributária, município de

incidência/destino e agrupamentos de tomador/prestador

o Nível 9 (Nó Folha / Operações Atômicas): Corresponde ao nível mais profundo da

estrutura, onde estão localizadas as transações individuais de grande volume (contendo

sequencial, horário, ID de transação financeira, etc.)

• OCOR.

Quantidade de ocorrências possíveis para o campo/tag. Por exemplo:

o 0-1: A informação não é obrigatória e, caso seja informada, só será possível de ser

informada uma única vez no documento;

o 1-1: Informação obrigatória e que deverá ser informada apenas uma vez no

documento;

o 1-N: Informação obrigatória que poderá ser informada N vezes com única limitação

ao tamanho do payload definido na estrutura do documento.

• ORIGEM DA INFORMAÇÃO

Especifica quem gera, fornece ou de onde é extraído cada campo da estrutura de dados da

NFS-e Digi. Podem ser dos tipos:

21


<!-- página 22 -->

o Plataforma Digital / Contribuinte / Emitente: Informações declaradas diretamente pelo

contribuinte no arquivo binário Protobuf no momento do envio;

o Ambiente NFS-e Digi / Gateway INTEGRA (Gerado pelo Sistema): identificadores

gerados automaticamente pela própria infraestrutura receptora durante as etapas de

recepção, validação e auditoria;

o Enriquecimento Cadastral / Bases de Dados: Informações agregadas de forma

assíncrona ao reporte a partir de consultas a sistemas externos ou ao Cadastro

Compartilhado (RFB e CGIBS).

• DESCRIÇÃO

Descrição sucinta do que representa cada campo e como deve ser preenchido.

• PADRÃO PROTOBUF

No padrão Protobuf, os nomes dos campos seguem, por convenção, a nomenclatura

snake_case, caracterizada pelo uso de letras minúsculas e palavras separadas por sublinhado. Cada

campo é associado a um número identificador, utilizado em sua representação binária. Dessa forma,

esta coluna apresenta os nomes dos campos conforme definidos no arquivo de esquema .proto.

• POSIÇÃO

Representa o número de identificação sequencial do campo, que no contexto do Protobuf

corresponde diretamente ao número do campo (Field Number ou Tag) atribuído dentro da

mensagem no arquivo .proto.

CARLOS EDUARDO BURKLE Auditor Fiscal de Tributos – Londrina/PR Secretário-Executivo da Secretaria-Executiva do Comitê Gestor da Nota Fiscal de Serviço

Eletrônica de Padrão Nacional (SE/CGNFS-e)

22
