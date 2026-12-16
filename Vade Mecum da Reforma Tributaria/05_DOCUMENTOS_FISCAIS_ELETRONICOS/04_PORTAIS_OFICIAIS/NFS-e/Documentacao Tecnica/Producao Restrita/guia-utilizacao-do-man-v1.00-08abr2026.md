# guia-utilizacao-do-man-v1.00-08abr2026

> Conversão automática do PDF original `guia-utilizacao-do-man-v1.00-08abr2026.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.


<!-- página 1 -->

Guia para utilização do MAN (Módulo de Apuração Nacional)

1


<!-- página 2 -->

HISTÓRICO DE VERSÕES

| Versão | Data | Alterações da Versão |
| --- | --- | --- |
| 1.0 | 08/04/2026 |  |

Resumo do Documento

| Descrição: | Este documento apresenta o Módulo de Apuração Nacional (MAN) utilizado pelos municípios conveniados e contribuintes emissores, tomadores e intermediários de serviços. O documento aborda os conceitos das funcionalidades relacionadas às configurações a serem realizadas pelos municípios; e exemplos de utilização pelos contribuintes através do Emissor Nacional. |
| --- | --- |
| Destinação: | Municípios conveniados, contribuintes emissores, tomadores e intermediários de serviços. |

2


<!-- página 3 -->

Sumário  HISTÓRICO DE VERSÕES ........................................................................................................................................... 2

Resumo do Documento .................................................................................................................................................. 2

1. Módulo de Apuração Nacional – MAN .................................................................................................................... 5

1.1. Introdução ......................................................................................................................................................... 5

1.2. Objetivos do MAN ........................................................................................................................................... 5

1.3. Regras Gerais do MAN .................................................................................................................................. 6

1.4. Integrações do MAN ...................................................................................................................................... 7

1.4.1 MAN e o Painel Administrativo Nacional NFS-e .................................................................... 8

1.4.2 MAN e o Painel Administrativo Municipal NFS-e .................................................................. 9

1.4.3 MAN e o SIDAT ................................................................................................................................. 9

1.4.4 MAN e o Fibra Cálculo (ou Cálculo Único) ............................................................................ 10

1.4.5 MAN e o SENDA.............................................................................................................................. 10

1.4.6 MAN e o Rdoc .................................................................................................................................. 10

1.4.7 MAN e o SINSAT ............................................................................................................................ 10

2 Orientações Sobre a Utilização do MAN ........................................................................................................... 10

2.1 Painel Municipal – Adesão e Configurações pelo Município .................................................... 10

2.1.1 Acesso ao Painel Municipal ........................................................................................................ 10

2.1.2 Ativar o Módulo de Apuração Nacional .................................................................................. 11

2.1.3 Configurar as retenções do ISSQN ......................................................................................... 11

2.1.4 Configurar os Regimes Especiais de Tributação ................................................................ 12

2.1.5 Configurar os Benefícios Municipais para o MAN ............................................................... 14

2.1.6 Inclusão de Créditos ..................................................................................................................... 15

2.1.7 Inclusão de Débitos ...................................................................................................................... 17

2.2 Emissor Nacional – Operacionalização do MAN pelos contribuintes .................................... 19

2.2.1 Acessar o Emissor Nacional NFS-e ......................................................................................... 19

2.2.2 Emissão de NFS-e sem Retenção de ISSQN ....................................................................... 20

2.2.3 Emissão de NFS-e com Retenção de ISSQN ....................................................................... 23

2.2.4 Emissão de NFS-e com Regime Especial de Tributação ................................................. 25

2.2.5 Pré Apuração - Lista ..................................................................................................................... 27

2.2.6 Pré Apuração – Detalhamento e Redução de Base de Cálculo .................................... 28

2.2.7 Pré Apuração – Atualização de notas .................................................................................... 31

2.2.8 Pré Apuração – Utilização de Créditos e Apuração ........................................................... 33

2.2.9 Apuração – Lista ............................................................................................................................ 35

2.2.10 Apuração – Detalhamento ......................................................................................................... 35

2.2.11 Apuração – Cálculo de Juros/Multa e Emissão ................................................................... 36

2.2.12 Apuração – Exclusão de Apuração .......................................................................................... 38

2.2.13 Apuração – Histórico .................................................................................................................... 39

3


<!-- página 4 -->

2.2.14 Arrecadação – Lista ...................................................................................................................... 39

2.2.15 Arrecadação – Detalhamento ................................................................................................... 40

2.2.16 Arrecadação – Impressão........................................................................................................... 41

2.2.17 Arrecadação – Reemissão .......................................................................................................... 42

2.2.18 Arrecadação – Cancelamento ................................................................................................... 43

2.2.19 Arrecadação – Histórico .............................................................................................................. 43

2.2.20 Arrecadação – Simulação de Pagamento ............................................................................. 44

2.2.21 Créditos e Débitos – Consulta .................................................................................................. 45

4


<!-- página 5 -->

1.  Módulo de Apuração Nacional – MAN

1.1.  Introdução

O Módulo de Apuração Nacional – MAN é um sistema cuja principal finalidade é possibilitar ao contribuinte do ISSQN recolher o imposto para o município através de um documento de arrecadação único e padronizado nacionalmente.

1.2.  Objetivos do MAN

O Módulo de Apuração Nacional objetiva, primordialmente:

i. possibilitar ao usuário do sistema nacional a seleção de múltiplas notas, registradas no modelo de NFS-e padrão nacional, que deverão ser pagas;

ii. apurar o ISSQN devido das NFS-e selecionadas para pagamento em uma declaração de apuração padronizada nacionalmente;

iii. emitir documento de arrecadação padronizado nacionalmente único para pagamento de todo o ISSQN apurado;

iv. distribuir para cada município devido o valor do ISSQN apurado e pago no documento de arrecadação único, que for referente às NFS-e devidas ao município;

Além disso, terá as funcionalidades de:

i. consulta das NFS-e disponíveis para pagamento do ISS;

ii. consulta dos DNA gerados, incluindo informações sobre o status e possibilidade para download do PDF;

iii. consulta à créditos disponíveis para aproveitamento (Painel de Créditos);

iv. consulta à débitos disponíveis para pagamento (Painel de Débitos);

v. comunicar ao SENDA (Sistema de Emissão e Numeração de Documentos de Arrecadação) as informações necessárias para a emissão do DNA, documento para recolhimento do ISSQN apurado pelo MAN do Sistema Nacional NFS-e;

Segue abaixo uma visão geral das etapas desde as configurações da legislação municipal referente aos pagamentos do ISSQN apurado até a emissão do documento de arrecadação pelo Sistema Nacional NFS-e:

5


<!-- página 6 -->

1.3.  Regras Gerais do MAN

• Para que o município utilize o MAN, deverá aceitar as regras e padronizações estabelecidas pelo Comitê Gestor do SN NFS-e;

• Caso seja necessário, o município deverá adequar sua legislação para que possa aderir ao MAN;

• Todos os municípios aderidos ao MAN devem aceitar as regras do MAN para cálculo de Juros e Multas realizados. Estas regras serão parametrizadas pelo Comitê Gestor do SN NFS-e no Painel Administrativo Nacional NFS-e e deverão estar disponíveis apenas para consulta por eles (visualização da regra aplicada);

• O Comitê Gestor poderá definir o valor mínimo para o Documento Nacional de Arrecadação – DNA;

• A data de vencimento do DNA é estabelecida pelo Comitê Gestor do SN NFS-e válida para todos os municípios aderidos ao MAN;

6


<!-- página 7 -->

1.4.  Integrações do MAN

O Módulo de Apuração Nacional – MAN é um sistema cuja principal finalidade é possibilitar ao contribuinte do ISSQN recolher o imposto para o município através de um documento de arrecadação único e padronizado nacionalmente.

Para realizar esta finalidade, o sistema realizará integrações com outros sistemas já existentes inseridos no contexto nacional e que atendem a todos os municípios.

7


<!-- página 8 -->

Seguem abaixo as descrições de todas as integrações identificadas do MAN com outros módulos do SN NFS-e e com outros sistemas externos que são fundamentais para o funcionamento completo do MAN.

1.4.1 MAN e o Painel Administrativo Nacional NFS-e

Abaixo seguem os itens de parametrização municipal que devem ser verificados e realizados pelo município através do Painel Administrativo Nacional NFS-e:

a. Data de Vencimento no MAN

A data limite para pagamento do documento de arrecadação nacional (DNA) é estabelecida pelo comitê gestor do Sistema Nacional NFS-e e está parametrizada no sistema. Esta data estabelece o dia limite do mês para que todas as NFS-e emitidas no mês imediatamente anterior possam ser quitadas, ou seja, ter o ISSQN pago através do documento de arrecadação.

Assim, todos os municípios aderidos ao MAN possuem a mesma data limite para pagamento do DNA sem incorrer em acréscimos legais.

Como exemplo, se o comitê gestor do SN NFS-e estabelecer dia 10 como o dia limite para o pagamento do DNA significa que, todas as notas emitidas em um mês têm que ser apuradas e o ISSQN quitado até o dia 10 do mês imediatamente subsequente para não incorrerem em acréscimos.

Caso o contribuinte não apure e realize o pagamento do ISSQN devido até esta data de vencimento, o valor calculado sofrerá acréscimos conforme regra definida a seguir neste manual.

Para as situações em que o DNA for emitido para recolhimento previsto até a data limite para pagamento, ou seja, com data de vencimento anterior à data limite para pagamento (padronizada e parametrizada pelo comitê gestor no sistema), a data de vencimento será coincidente com a data limite para pagamento, uma vez que não há necessidade do cálculo de acréscimos.

Dessa forma, caso o contribuinte opte por emitir um DNA para recolhimento do ISSQN devido em data superior à data limite para pagamento, definida pelo Comitê Gestor e parametrizada no SN NFS-e, a data de vencimento do DNA será, então, a data estabelecida pelo contribuinte para o recolhimento e servirá como referencial para o cálculo dos acréscimos devidos.

Como exemplo, se o comitê gestor estabelecer o dia 10 como a data limite para pagamento e o contribuinte emitir um DNA no dia 5 com a data de vencimento deste documento de arrecadação para o dia 20, então a data de vencimento do DNA é superior à data limite para pagamento estabelecida pelo comitê gestor em 10 dias. O documento de arrecadação será emitido contabilizando 10 dias de acréscimos legais calculados sobre o valor do ISSQN apurado e devido no DNA.

Tal regra é necessária na medida em que o MAN precisará calcular o valor devido de ISSQN, incluindo todos os acréscimos, se for o caso, para a geração do DNA com os valores corretos para pagamento pelo contribuinte.

b. Valor Mínimo de DNA no MAN

O Comitê Gestor poderá definir o valor mínimo para o DNA. Ao definir o valor mínimo, o Comitê Gestor deverá respeitar o critério definido pelo sistema emissor do documento de arrecadação, que hoje é de R$ 10,00 (dez reais).

Todos os municípios aderidos ao MAN devem aceitar o valor mínimo padrão para o DNA. Este valor é definido pelo Comitê Gestor do SN NFS-e e estará parametrizado no Painel Administrativo Nacional NFS-e.

c. Cálculo de Juros e Multa

Todos os municípios aderidos ao MAN devem aceitar as regras do MAN para cálculo de Juros e Multas realizados. Estas regras serão parametrizadas pelo Comitê Gestor do SN NFS-e no Painel

8


<!-- página 9 -->

Administrativo Nacional NFS-e e deverão estar disponíveis apenas para consulta por eles (visualização da regra aplicada).

d. Multa

A multa será de 0,33% por dia de atraso, limitada a 20%. O número dos dias em atraso é calculado somando-se os dias, iniciando a contagem no primeiro dia útil a seguir do vencimento do tributo, e finalizando no dia em que ocorrer o seu pagamento. Se o percentual encontrado for maior que 20%, deve-se abandoná-lo e utilizar 20% como multa de mora.

e. Juros

Os juros de mora serão o resultado da soma da taxa Selic desde o mês seguinte ao do vencimento do tributo até o mês anterior ao do pagamento, e acrescenta-se a esta soma 1% referente ao mês de pagamento.

Não há cobrança de juros de mora para pagamentos feitos dentro do próprio mês de vencimento. Nesse caso será cobrada apenas a multa.

Para realizarmos o cálculo de juros e multa será realizada a integração com o sistema Cálculo Único, pois este já está integrado com o Banco Central do Brasil para obter as atualizações da taxa Selic e realizar todo o cálculo de Multa e Juros necessários ao MAN.

1.4.2 MAN e o Painel Administrativo Municipal NFS-e

Abaixo seguem os itens de parametrização municipal que devem ser verificados e realizados pelo município através do Painel Administrativo Municipal:

a. Aderência ao MAN

A adesão ao MAN é opcional para os municípios conveniados ao Sistema Nacional NFS-e. Um município pode estar conveniado ao SN NFS-e e não utilizar o Módulo de Apuração Nacional. A aderência é uma parametrização disponível no Painel Municipal e registrará a data de início da adesão do município ao MAN.

b. Cancelamento de NFS-e Pagas

Uma NFS-e é identificada no SN NFS-e como “paga” se possuir “Evento de Tributos Recolhidos”. Uma nota paga somente poderá ser cancelada se o município sujeito ativo autorizar esta possibilidade. O Evento de Tributos Recolhidos pode ser emitido pelo MAN, se a nota foi paga por meio de um DNA, ou pelo município sujeito ativo. Em qualquer um dos casos, o sistema somente irá permitir o cancelamento de uma NFS-e se houver parametrização municipal indicando esta permissão.

c. Benefício Municipal para Redução da Base de Cálculo

O município poderá parametrizar um benefício municipal que permite uma redução da base de cálculo sobre o total das bases de cálculo das NFS-e agrupadas sob o mesmo item da lista de serviço nacional, no momento da apuração de pagamentos de tributos para a geração da declaração de apuração nacional. Esta parametrização deve ser realizada para um CNPJ específico e um ou mais itens da lista de serviço nacional e indicará o valor percentual de redução.

1.4.3 MAN e o SIDAT

Para a verificação de Datas para Pagamento em Dias Úteis no MAN deve-se considerar feriados (inclusive locais) e finais de semana para determinar a Data de Vencimento e realizar a antecipação ou postecipação desta data no DNA.

O sistema SIDAT será integrado ao MAN para fornecer validação de datas de modo a identificar dias úteis em todos os municípios da união.

9


<!-- página 10 -->

Em caso de feriado municipal no domicílio tributário do contribuinte sujeito passivo (de acordo com o cadastro RFB), a Data de Vencimento do DNA será postecipada.

Para apuração realizada por procuração, a Data de Vencimento será postecipada caso coincida com feriado municipal do domicílio tributário (de acordo com o cadastro RFB) do contribuinte representado, ou seja, feriado municipal do Município do representante não impacta a Data de Vencimento.

1.4.4 MAN e o Fibra Cálculo (ou Cálculo Único)

Sistema que realiza o cálculo de Multa e Juros dos Débitos no MAN, conforme regra de acréscimos padronizada.

1.4.5 MAN e o SENDA

Sistema que gera a guia de pagamento (DNA).

1.4.6 MAN e o Rdoc

Gerencia as situações da guia de pagamento (DNA).

1.4.7 MAN e o SINSAT

Realiza a distribuição dos valores devidos de ISSQN apurados pelo MAN.

2 Orientações Sobre a Utilização do MAN

2.1 Painel Municipal – Adesão e Configurações pelo Município

2.1.1 Acesso ao Painel Municipal

Fazer login no Painel Municipal em:

https://www.nfse.gov.br/PainelMunicipal/Login?ReturnUrl=%2fPainelMunicipal

O acesso deverá ser feito com o certificado digital do Gestor Municipal, responsável pelo município, previamente cadastrado no Painel Municipal, quando da adesão ao convênio.

10


<!-- página 11 -->

2.1.2 Ativar o Módulo de Apuração Nacional

Abrir o menu “Parametrização” e clicar em “Informações do Convênio” para acessar a tela de configuração do convênio.

Na parte inferior da tela, onde aparecem as questões “O município irá utilizar o Módulo de Apuração Nacional?” e “O município permite aproveitamento de Créditos disponíveis no Painel de Créditos?”, escolher a opção “Sim” para ambas e clicar em “Salvar”.

2.1.3 Configurar as retenções do ISSQN

Para que notas emitidas por terceiros com retenção do ISSQN pelo Tomador/Adquirente ou Intermediário para determinados serviços ou responsáveis tributários cadastrados no convênio sejam apuradas no MAN, é necessário antes configurar as Retenções do ISSQN no Painel Municipal.

11


<!-- página 12 -->

Abrir o menu “Parametrização” e clicar em “Retenções do ISSQN”. Clicar em “Nova Retenção”, e preencher os campos obrigatórios:

• Descrição;

• Legislação;

• Início da vigência;

• Responsáveis pela retenção do ISSQN: Tomador/Adquirente e/ou Intermediário;

• Serviços vinculados (opcional);

• Responsáveis tributários, CPF ou CNPJ (opcional);

Caso os 2 (dois) campos opcionais não sejam preenchidos, a configuração de permissão de retenção será aplicada a todos os serviços, ou quaisquer contribuintes/responsáveis tributários do convênio.

Para cada serviço ou grupo de serviços, e responsáveis ou grupo de responsáveis tributários, a serem incluídos e vinculados para a opção de retenção de ISSQN, é necessário informar também obrigatoriamente o “Início de vigência” e a “Legislação” referente.

No exemplo de “Emissão de NFS-e com Retenção de ISSQN”, será utilizado o serviço “01.05.01 - Licenciamento ou cessão de direito de uso de programas de computação”. Incluir este serviço, e ao final, clicar em “Confirmar” para salvar as alterações.

2.1.4 Configurar os Regimes Especiais de Tributação

Para emitir notas e gerar apurações utilizando Regimes Especiais de Tributação, para determinados serviços ou contribuintes, é necessário antes configurar as atribuições e os tipos de regime “Ato Cooperado”, “Estimativa”, “Microempresa Municipal”, “Notário ou Registrador”, “Profissional Autônomo”, “Sociedade de Profissionais” e “Outros”, através do Painel Municipal.

Abrir o menu “Parametrização” e clicar em “Regimes Especiais de Tributação”. Clicar no menu à direita de cada tipo de regime, com 3 (três) pontos na vertical (⋮) e escolher “Configurar” para regimes ainda não configurados, ou ainda “Alterar Configuração” ou “Lista de Atribuições” para regimes já configurados anteriormente. Dentro de cada tipo de regime, preencher os campos obrigatórios:

• Configuração (“Não admitido pelo município”, “Informado na DPS pelo Emitente - Sem verificação” ou “Atribuído para contribuinte(s) específico(s)”);

• Início da vigência;

• Legislação;

12


<!-- página 13 -->

Caso seja escolhida a configuração “Atribuído para contribuinte(s) específico(s)”, é necessário preencher ainda pelo menos 1(um) contribuinte, e opcionalmente, os serviços vinculados a este regime especial.

Ainda nesta opção de configuração, é possível vincular determinados serviços a determinados contribuintes ou grupo de contribuintes separadamente. Para isto, após finalizar a configuração inicial, vinculando o primeiro contribuinte, ou lista de contribuintes obrigatória, clicar em “Lista de Atribuições” e clicar em “Nova Atribuição”.

Será aberta novamente a tela de configuração para que sejam preenchidos os dados referentes aos demais serviços e contribuintes a serem vinculados. Estas configurações podem ser efetuadas em grupo, por exemplo, selecionando diversos contribuintes e diversos serviços simultaneamente. Para cada serviço ou grupo de serviços adicionado é necessário também informar o “Início de vigência” e a “Legislação”.

13


<!-- página 14 -->

No exemplo de “Emissão de NFS-e com Regime Especial de Tributação”, será utilizado o serviço “01.06.01.000 - Assessoria e consultoria em informática”, para o tipo de regime de tributação especial “Sociedade de Profissionais”. Incluir este serviço e, ao final, clicar em “Confirmar” para salvar as alterações.

2.1.5 Configurar os Benefícios Municipais para o MAN

Para que apurações no MAN possam utilizar benefícios municipais de redução de base de cálculo percentual (%) ou monetário (R$) no cálculo do ISSQN, para determinados serviços ou responsáveis tributários, é necessário antes configurar os Benefícios Municipais no Painel Municipal.

Abrir o menu “Parametrização” e clicar em “Benefícios Municipais”. Clicar em “Novo Benefício”, e preencher os campos obrigatórios:

• Descrição;

• Legislação;

• Início da vigência;

• Tipo de Benefício para apuração do ISSQN (MAN);

• Redução da Base de Cálculo MAN;

• Tipo de Redução da BC (Redução por valor percentual ou monetário);

• Serviços vinculados (opcional);

• Contribuintes beneficiários vinculados ao serviço, CPF ou CNPJ (opcional);

14


<!-- página 15 -->

Para cada serviço ou grupo de serviços, e contribuintes ou grupo de contribuintes beneficiários vinculados, a serem incluídos para a opção de utilização do benefício municipal, é necessário informar também obrigatoriamente o “Início de vigência” e a “Legislação” referente. Ao final, clicar em “Confirmar” para salvar as alterações.

2.1.6 Inclusão de Créditos

É possível incluir créditos vinculados a determinados contribuintes do convênio através do painel de créditos e débitos. Os créditos incluídos são disponibilizados durante as pré-apurações, na forma de descontos que podem ser aplicados nas apurações do MAN.

Abrir o menu “Apuração Nacional” e clicar em “Créditos/Débitos”, clicar em “Novo”.

15


<!-- página 16 -->

Será aberta a tela de “Novo Crédito / Débito”. Escolher “Crédito” e preencher os campos obrigatórios:

• Motivo para a inclusão do crédito (“Tributo de NFS-e recolhido em Duplicidade”, “Benefício Fiscal”, “Processo Administrativo/Judicial”, “Outros”);

• CNPJ / CPF;

• Valor;

• Identificador do Crédito (opcional);

• Informações complementares (opcional);

O valor total de créditos disponíveis para utilização por cada contribuinte aparece na coluna “Valor Acumulado (R$)” da lista inicial exibida no painel de créditos e débitos. Para consultar e detalhar os créditos acumulados existentes, clicar na ação “Visualizar Detalhes” na listagem, no ícone azul (👁) à direita da coluna “Valor Acumulado (R$)”. Será mostrada a tela a seguir:

16


<!-- página 17 -->

Os créditos podem ser filtrados pelo “Identificador do Registro”, “Data Início”, “Data Fim”, e “Situação”, que por sua vez pode ser “Inclusão”, “Exclusão”, “Reserva” e “Utilização”, os quais informam se o crédito ainda está disponível para ser utilizado ou se houve alguma outra operação que tenha subtraído o valor do total acumulado. Para visualizar os detalhes da operação, clicar na ação “Visualizar Detalhes” na listagem, no ícone azul (👁) na coluna “Ações”.

2.1.7 Inclusão de Débitos

É possível incluir débitos vinculados a determinados contribuintes do convênio, através do painel de créditos e débitos. Os débitos incluídos para o contribuinte podem ser do tipo “Auto de Infração”, “Outros débitos” ou “Regime Especial de Tributação”, e são disponibilizados na forma de novas pré-apurações no MAN, referentes à data de competência informada durante a inclusão.

Abrir o menu “Apuração Nacional” e clicar em “Créditos/Débitos”, clicar em “Novo”.

Será aberta a tela de “Novo Crédito / Débito”. Escolher “Débito” e preencher os campos obrigatórios:

• Tipo do débito (“Auto de Infração”, “Outros débitos” ou “Regime Especial de Tributação”);

• Regime especial de tributação (se for o caso);

• CNPJ / CPF;

• Valor;

• Competência (mm-yyyy);

• Identificador de Auto de Infração, Identificador de Outros Débitos ou Identificador de RET, a depender do tipo do débito;

• Informações complementares (opcional)

17


<!-- página 18 -->

Caso o tipo do débito selecionado seja “Regime Especial de Tributação”, é necessário também preencher o tipo de regime especial de tributação, dentre as opções: “Ato Cooperado”, “Estimativa”, “Microempresa Municipal”, “Notário ou Registrador”, “Profissional Autônomo”, “Sociedade de Profissionais” e “Outros”.

Os débitos referentes à regime especial de tributação serão automaticamente vinculados a pré-apurações de NFS-e emitidas com o mesmo tipo de regime especial de tributação e que estejam agrupadas na mesma competência.

Os débitos referentes à “Auto de Infração” ou “Outros Débitos” gerarão uma nova pré-apuração com data na competência informada.

Para consultar e detalhar os débitos acumulados existentes, clicar na ação “Visualizar Detalhes” na listagem, no ícone azul (👁) na coluna “Ações”. Será mostrada a tela a seguir:

18


<!-- página 19 -->

Os débitos podem ser filtrados pelo “Identificador do Registro”, “Tipo de débito”, “Competência - De”, “Competência - Até”, e “Valor”. Para visualizar os detalhes de cada débito, clicar na ação “Visualizar Detalhes” na listagem, no ícone azul (👁) à direita da coluna “Situação”.

Os débitos que ainda estiverem na situação “Pré-Apurado” podem ser cancelados, através da operação “Cancelar Débito”, utilizando o ícone azul redondo () também na coluna “Ações”.

Ao cancelar um débito será apresentada a tela a seguir, onde deverá ser preenchido o campo obrigatório “Motivo para o cancelamento do débito”. Ao final, clicar em “Excluir” para cancelar o débito.

2.2 Emissor Nacional – Operacionalização do MAN pelos contribuintes

2.2.1 Acessar o Emissor Nacional NFS-e

Nos tópicos a seguir, serão demonstrados exemplos de utilização do MAN dentro do Emissor Nacional.

Fazer login no Emissor Nacional em:

https://www.nfse.gov.br/EmissorNacional/Login?ReturnUrl=%2fEmissorNacional

Preencher CPF e senha do contribuinte, responsável tributário que irá realizar as apurações no MAN e gerar as guias de arrecadação.

19


<!-- página 20 -->

2.2.2 Emissão de NFS-e sem Retenção de ISSQN

A seguir será feito um teste com a emissão de uma NFS-e completa como prestador/fornecedor, com ISSQN calculado a partir da alíquota vigente de um serviço, que já se encontra devidamente configurado nos parâmetros do convênio. Para isso, acessar o item “Emissão completa” do menu “Emissão”:

Na etapa “Pessoas”, selecionar “Não” para “Preencher as informações IBS/CBS?”, preencher os campos obrigatórios “Data de Competência”, escolher o emitente como “Prestador/Fornecedor”, selecionar o município, e selecionar “Tomador/Adquirente” e “Intermediário” como não informados, e clicar em “Avançar”.

20


<!-- página 21 -->

Na etapa “Serviços”, preencher o “Município”, escolher o “Código de Tributação Nacional” como “01.01.01 - Análise e desenvolvimento de sistemas”, selecionar o “Código Complementar Municipal”, se houver, selecionar “Não” para “O serviço prestado é um caso de: imunidade, exportação de serviço ou não incidência do ISSQN?”, selecionar o “Item da NBS correspondente ao serviço/fornecimento prestado” (p. ex.:  115021000) e preencher algum texto no campo “Descrição do Serviço/Fornecimento”. Os demais campos, deixar em branco, e clicar em “Avançar”.

Na etapa “Valores”, preencher algum valor no campo “Valor do serviço prestado”, no campo “Regime Especial de Tributação” deixar como “Nenhum”, selecionar “Não” nos campos “A exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa?”, “Há retenção do ISSQN pelo Tomador ou pelo Intermediário?”, “Este serviço prestado está amparado por algum benefício municipal?” e “Será aplicado algum tipo de Dedução/Redução à base de cálculo do ISSQN?”.

21


<!-- página 22 -->

Ainda na etapa “Valores”, selecionar “Nenhum” e “PIS/COFINS/CSLL Não Retidos” nos campos “Situação Tributária do PIS/COFINS” e “Tipo de retenção do PIS/COFINS/CSLL”, respectivamente. No campo “Valor Aproximado dos Tributos”, selecionar “Configurar os valores percentuais correspondentes” e preencher algum valor nos campos “Federal”, “Estadual” e “Municipal”. Os demais campos, deixar em branco, e clicar em “Avançar”.

Na etapa “Emitir NFS-e”, verificar o resumo da nota e, estando tudo ok, clicar no botão “Emitir NFS-e” na parte inferior da página.

Dentro de alguns segundos, a NFS-e emitida será incluída na etapa de Pré-Apuração do MAN (o

22


<!-- página 23 -->

acesso às telas do MAN será explicado mais adiante), com o tipo de pré-apuração “ISSQN calculado em NFS-e – Próprio”, competência “08/2025”, e “ISSQN Pré-Apurado” de “R$ 225,00”.

A nota de exemplo em questão foi emitida com data de competência ajustada para “01/08/2025” e valor do serviço prestado de “R$ 4.500,00”. O serviço com código de tributação nacional “01.01.01 - Análise e desenvolvimento de sistemas” está configurado com alíquota de “5%” de ISSQN no convênio do município escolhido. O ISSQN pré-apurado então será o cálculo de 5% de R$ 4.500,00, totalizando R$ 225,00.

2.2.3 Emissão de NFS-e com Retenção de ISSQN

A seguir será feito um teste com a emissão de uma NFS-e completa com retenção do ISSQN para o Tomador/Adquirente. Para isso será utilizado um outro contribuinte com acesso ao emissor nacional, que irá emitir a nota como “Prestador/Fornecedor”, e irá informar o contribuinte de teste anteriormente utilizado como o “Tomador/Adquirente”. Dessa forma a nota seria incluída nas pré-apurações do Tomador/Adquirente na competência informada.

Fazer login no Emissor Nacional, acessar o item “Emissão completa” no menu “Emissão”.

Na etapa “Pessoas”, selecionar “Não” para “Preencher as informações IBS/CBS?”, preencher os campos obrigatórios “Data de Competência”, escolher o emitente como “Prestador/Fornecedor” e selecionar o município. No item “Tomador/Adquirente do Serviço”, selecionar “Brasil” para o campo “Onde está localizado o estabelecimento/domicílio?”, e preencher o CNPJ no campo “CPF/CNPJ” do tomador/adquirente. O “Nome/Razão Social” e dados de endereço do tomador/adquirente serão preenchidos automaticamente. Selecionar “Intermediário” como não informado e clicar em “Avançar”.

23


<!-- página 24 -->

Na etapa “Serviços”, preencher o “Município”, escolher o “Código de Tributação Nacional” como “01.05.01 - Licenciamento ou cessão de direito de uso de programas de computação” (que foi previamente configurado para retenções na etapa “Configurar as Retenções do ISSQN”), selecionar o “Código Complementar Municipal”, se houver, selecionar “Não” para “O serviço prestado é um caso de: imunidade, exportação de serviço ou não incidência do ISSQN?”, selecionar o “Item da NBS correspondente ao serviço/fornecimento prestado” (p. ex.: 115021000) e preencher algum texto no campo “Descrição do Serviço/Fornecimento”. Os demais campos, deixar em branco, e clicar em “Avançar”.

Na etapa “Valores”, preencher algum valor no campo “Valor do serviço prestado”, no campo “Regime Especial de Tributação” deixar como “Nenhum”, selecionar “Não” nos campos “A exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa?” e “Este serviço prestado está amparado por algum benefício municipal?” e “Será aplicado algum tipo de Dedução/Redução à base de cálculo do ISSQN?”.

No campo “Há retenção do ISSQN pelo Tomador/Adquirente ou pelo Intermediário?”, selecionar “Sim”, e escolher “Retido pelo Tomador”.

Ainda na etapa “Valores”, selecionar “Nenhum” e “PIS/COFINS/CSLL Não Retidos” nos campos “Situação Tributária do PIS/COFINS” e “Tipo de retenção do PIS/COFINS/CSLL”, respectivamente. No campo “Valor Aproximado dos Tributos”, selecionar “Configurar os valores percentuais correspondentes” e preencher algum valor nos campos “Federal”, “Estadual” e “Municipal”. Os demais campos, deixar em branco, e clicar em “Avançar”.

Na etapa “Emitir NFS-e”, verificar o resumo da nota e, estando tudo ok, clicar no botão “Emitir NFS-e” na parte inferior da página.

Dentro de alguns segundos, a NFS-e emitida será incluída na etapa de Pré-Apuração do MAN, com o tipo de pré-apuração “ISSQN calculado em NFS-e – Retido”, competência “08/2025”, e “ISSQN Pré-Apurado” de “R$ 400,00”.

A nota de exemplo em questão foi emitida com data de competência ajustada para “01/08/2025” e valor do serviço prestado de “R$ 8.000,00”. O serviço com código de tributação nacional “01.05.01 - Licenciamento ou cessão de direito de uso de programas de computação” está configurado com alíquota de “5%” de ISSQN no convênio do município escolhido. O ISSQN pré-apurado então será o cálculo de 5% de R$ 8.000,00, totalizando R$ 400,00.

24


<!-- página 25 -->

2.2.4 Emissão de NFS-e com Regime Especial de Tributação

A seguir será feito um teste com a emissão de uma NFS-e completa como prestador/fornecedor, no entanto utilizando um regime especial de tributação, previamente configurado nos parâmetros do convênio, para o cálculo do ISSQN. Acessar o item “Emissão completa” no menu “Emissão”.

Na etapa “Pessoas”, selecionar “Não” para “Preencher as informações IBS/CBS?”, preencher os campos obrigatórios “Data de Competência”, escolher o emitente como “Prestador/Fornecedor”, selecionar o município,  selecionar “Tomador/Adquirente” e “Intermediário” como não informados e clicar em “Avançar”.

Na etapa “Serviços”, preencher o “Município”, escolher o “Código de Tributação Nacional” como “01.06.01 - Assessoria e consultoria em informática” (que foi previamente configurado para utilizar regime especial de tributação do tipo “Sociedade de Profissionais” na etapa “Configurar os Regimes Especiais de Tributação”), selecionar o “Código Complementar Municipal”, se houver, selecionar “Não” para “O serviço prestado é um caso de: imunidade, exportação de serviço ou não incidência do ISSQN?”, e preencher algum texto no campo “Descrição do Serviço/Fornecimento”. Os demais campos, deixar em branco, e clicar em “Avançar”.

Na etapa “Valores”, preencher algum valor no campo “Valor do serviço prestado”, no campo “Regime Especial de Tributação” escolher “Sociedade de Profissionais”. Selecionar “Não” nos campos “A exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa?”, “Há retenção do ISSQN pelo Tomador ou pelo Intermediário?”, “Este serviço prestado está amparado por algum benefício municipal?” e “Será aplicado algum tipo de Dedução/Redução à base de cálculo do ISSQN?”.

Ainda na etapa “Valores”, selecionar “Nenhum” e “PIS/COFINS/CSLL Não Retidos” nos campos “Situação Tributária do PIS/COFINS” e “Tipo de retenção do PIS/COFINS/CSLL”, respectivamente. No campo “Valor Aproximado dos Tributos”, selecionar “Configurar os valores percentuais correspondentes” e preencher algum valor nos campos “Federal”, “Estadual” e “Municipal”. Os demais campos, deixar em branco, e clicar em “Avançar”.

Na etapa “Emitir NFS-e”, verificar o resumo da nota e, estando tudo ok, clicar no botão “Emitir NFS-e” na parte inferior da página

Dentro de alguns segundos, a NFS-e emitida será incluída na etapa de Pré-Apuração do MAN, com o tipo de pré-apuração “RET – Sociedade de Profissionais”, competência “08/2025”, e “ISSQN Pré-Apurado” de “R$ 0,00”.

A nota de exemplo em questão foi emitida com data de competência ajustada para “01/08/2025” e valor do serviço prestado de “R$ 9.000,00”. O serviço com código de tributação nacional “01.06.01 - Assessoria e consultoria em informática” foi configurado para permitir o uso de regime especial de tributação do tipo “Sociedade de Profissionais” no convênio do município escolhido, e este regime especial foi selecionado durante a emissão da nota, na etapa “Valores”.

O ISSQN pré-apurado inicialmente para notas emitidas com regime especial de tributação é de R$ 0,00, pois é necessário posteriormente criar um débito que será vinculado às notas dessa competência e regime especial de tributação específico para o contribuinte em questão.

25


<!-- página 26 -->

O débito criado no Painel de Créditos e Débitos, através do Painel Municipal, pelo gestor do convênio do município escolhido, para esse contribuinte específico, deve ser gerado utilizando a mesma competência e mesmo tipo de regime especial da pré-apuração em questão. O valor informado para este débito, será então o valor do ISSQN vinculado na pré-apuração. Verificar como fazer a geração do débito na etapa anterior com o título “Inclusão de Débito”.

Após a inclusão de um débito no valor de R$ 200,00, competência “08-2025” e tipo de regime especial de tributação “Sociedade de Profissionais”, para o contribuinte, conforme imagem abaixo, a pré-apuração selecionada será exibida na lista de pré-apurações com o valor de “ISSQN Pré-Apurado”, atualizado então para o valor de R$ 200,00.

26


<!-- página 27 -->

2.2.5 Pré Apuração - Lista

Para começar a utilizar o Módulo de Apuração Nacional (MAN) e ter acesso à lista de pré- apurações já existentes para o contribuinte logado, acessar o menu “Apuração Nacional” e clicar em “Pré-Apuração”.

Será apresentada uma lista contendo as pré-apurações e alguns filtros de pesquisa, conforme imagem abaixo.

Serão exibidas na lista as pré-apurações definidas conforme os parâmetros informados pelo usuário. Pode-se, por exemplo, filtrar por “Município de Incidência”, “Tipo de Pré-Apuração”, “Competência – De”, “Competência – Até”, “Valor da Pré-Apuração”, “Identificador da Pré- Apuração”, e “Situação da Pré- Apuração”.

A lista também pode ser ordenada clicando-se nos títulos em verde das colunas, na linha abaixo

27


<!-- página 28 -->

do nome do município. No exemplo abaixo, ao clicar em “Total ISSQN – BC. Orig.” a lista foi ordenada de forma decrescente pelo valor total calculado de ISSQN pré-apurado pela base de cálculo original da NFS-e.

2.2.6 Pré Apuração – Detalhamento e Redução de Base de Cálculo

Para detalhar cada pré-apuração, mostrando as notas relacionadas, e demais informações referentes à mesma, como utilização de benefícios municipais e situação de inclusão de cada NFS-e na pré-apuração, basta clicar no link em azul na lista de pré-apurações, referente ao “Identificador da Pré- Apuração”, conforme imagem abaixo.

No caso de pré-apurações do tipo “ISSQN calculado em NFS-e – Próprio” e “ISSQN calculado em NFS-e – Retido”, é possível a utilização de benefícios municipais de redução de base de cálculo, de forma a reduzir o ISSQN devido pelo contribuinte. Os benefícios municipais devem estar previamente cadastrados, para o convênio, município, serviço e competência em questão, conforme a etapa anterior “Configurar os Benefícios Municipais para o MAN”.

Ao detalhar pré-apurações destes 2 (dois) tipos, irá aparecer uma tela conforme abaixo:

Caso haja benefícios municipais disponíveis para serem aplicados a algum dos serviços incluídos na pré-apuração, a caixa de seleção do benefício será habilitada, permitindo a sua seleção. No exemplo abaixo, para o serviço “01.01.01 - Análise e desenvolvimento de sistemas”, há disponíveis 2 (dois) benefícios municipais.

28


<!-- página 29 -->

Após escolher um benefício municipal, a caixa “Redutor de Base de Cálculo” para informar o valor de redução, à direita dos itens % e R$, ficará habilitada e funcionará de acordo com o tipo de benefício.

Caso seja um benefício municipal de redução de base de cálculo do tipo “Percentual”, o campo “%” será automaticamente selecionado, permitindo a entrada de valores percentuais, até o limite máximo que foi definido na configuração do benefício (no caso do exemplo, foi definido o limite máximo de 20,00% de redução. Qualquer valor acima disso será considerado inválido pela aplicação, exibindo uma mensagem de erro). Caso seja um benefício municipal de redução de base de cálculo do tipo “Monetário”, o campo “R$” será automaticamente selecionado, permitindo a entrada de valores monetários e funcionando da mesma forma que o tipo anterior.

Ao informar um valor de “10,00%” no campo “Redutor de Base de Cálculo”, os campos “BC Original | BC Reduzida” e “ISSQN do Serviço” mostrarão os valores atualizados, de acordo com a redução de base de cálculo.

29


<!-- página 30 -->

Nessa tela, também, é possível selecionar quais NFS-e serão incluídas ou excluídas na apuração, de acordo com os checkboxes (caixas de seleção) ao lado esquerdo dos campos “Chave de Acesso NFS-e”, conforme abaixo. Ao incluir e excluir notas, os valores de ISSQN da pré-apuração serão automaticamente recalculados.

Após editar os benefícios municipais dos serviços e modificar a inclusão/exclusão de NFS-e, o valor total de ISSQN da pré apuração será exibido no rodapé à direita da tela, próximo aos botões “Salvar”, “Fechar” e “Limpar”, disposto no campo “Total ISSQN em Pré-Apuração”.

Para salvar as alterações da pré-apuração, clicar em “Salvar”.

O botão “Limpar” serve para remover todos os benefícios municipais e incluir novamente todas as notas na pré-apuração, desfazendo quaisquer modificações feitas anteriormente. É necessário salvar após acionar o botão “Limpar”.

O botão “Fechar” serve para descartar as alterações e fechar a tela, mantendo o estado salvo anteriormente da pré-apuração.

No caso de pré-apurações do tipo “RET – Regime Especial de Tributação”, a tela de detalhamento é bem semelhante às telas de pré-apurações do tipo “ISSQN calculado em NFS- e”, no entanto, não há opções de alteração, apenas consulta.

30


<!-- página 31 -->

A pré-apuração pode já conter o valor de ISSQN apurado, caso o débito referente ao regime especial de tributação tenha sido gerado no Painel Municipal do convênio (para o mesmo contribuinte e competência da pré-apuração).

De outra forma, a tela de detalhamento virá com o ISSQN apurado de R$ 0,00, para regimes especiais de tributação, que estejam sem o débito vinculado, e irá aparecer o texto “O débito referente à ao Regime Especial de Tributação ainda não foi incluído na Pré-Apuração”.

No caso de pré-apurações do tipo “Auto de Infração”, ou “Outros Débitos do Município”, a tela de detalhamento consta basicamente do identificador do auto de infração ou débito, do valor, e de um texto de descrição, detalhando o débito ou infração. Esta tela também não tem opções de alteração, apenas consulta, conforme imagem abaixo.

2.2.7 Pré Apuração – Atualização de notas

Durante a fase de pré-apuração, as notas são agrupadas pelo seu tipo e competência, e pode haver casos em que mais notas sejam geradas, com data dessa mesma competência, e possuindo o mesmo tipo (NFS-e com ISSQN Retido ou Próprio).

Quando isto ocorre, caso a pré-apuração não tenha sido modificada, com adição de benefícios municipais ou com a exclusão/inclusão de notas, as novas NFS-e que forem geradas na mesma competência e com mesmo tipo são incluídas automaticamente na pré-apuração.

Caso já tenha havido alguma modificação na pré-apuração, as novas notas são acrescentadas à pré-apuração existente, no entanto, ficam desmarcadas para o cálculo do ISSQN. O usuário pode manualmente incluí-las efetivamente na pré apuração, bastando para isso utilizar os checkboxes (caixas de seleção) à esquerda da “Chave de Acesso NFS-e” ou então clicar no ícone azul ( ) que aparece no canto superior direito da tela de detalhamento, conforme imagem abaixo, onde aparece escrito em vermelho, “1 nota(s) recebidas”.

31


<!-- página 32 -->

Há, ainda, outra maneira de incluir as notas que foram recentemente adicionadas na pré-apuração, com a chegada de novas notas na mesma competência. Na lista de pré-apurações há um ícone azul ( ) que fica ao lado direito da tela, com o título “Atualizar: 1 NFS-e Aguardando Inclusão”, conforme imagem abaixo.

Também é possível selecionar todas as pré-apurações, com o primeiro checkbox (caixa de seleção) à esquerda do campo “Tipo de Pré-Apuração”, e em seguida clicar no ícone azul ( ) “Atualizar Todas” no canto superior direito.

32


<!-- página 33 -->

Ao clicar em algum dos ícones de atualização, será exibida uma mensagem de confirmação conforme abaixo.

As notas que estiverem listadas na tela de detalhamento, mas não forem efetivamente incluídas, ou que tiverem sido excluídas da pré-apuração em uma determinada competência, serão colocadas em uma nova pré-apuração nessa mesma competência, quando a pré-apuração atual for concluída e gerar uma apuração.

Para os casos de pré-apurações do tipo “Regime Especial de Tributação”, as novas notas que forem geradas com o mesmo tipo de regime especial e competência, serão incluídas automaticamente na pré-apuração existente, até o momento em que ela for apurada, pois nesse caso não há opção de inclusão/exclusão de notas ou inclusão de benefícios municipais. Caso cheguem novas notas em uma competência que já tenha sido apurada, uma nova pré- apuração é gerada, nessa mesma competência.

2.2.8 Pré Apuração – Utilização de Créditos e Apuração

Ao concluir as modificações em uma pré-apuração, é possível a utilização de créditos, que o contribuinte possa ter no município em questão, para reduzir o valor do ISSQN pré-apurado, antes de passar para a próxima etapa, e gerar a apuração.

O valor de créditos disponíveis para o contribuinte em cada município é exibido na coluna “Créditos Disponíveis”, no cabeçalho da listagem de pré- apurações, conforme imagem abaixo. Esse valor também pode ser consultado no painel de créditos e débitos no Painel Municipal, referente ao convênio deste município e contribuinte específico.

Para utilizar o crédito, ou parte do crédito em uma determinada pré-apuração, basta preencher a caixa onde é exibido inicialmente “R$ 0,00”, na coluna de créditos disponíveis, na mesma linha da pré-apuração ao qual se deseja utilizar o crédito.

No exemplo abaixo, foi utilizado R$ 200,00 de crédito em uma apuração com valor inicial de ISSQN de R$ 225,00, restando R$ 25,00 de ISSQN pré-apurado.

33


<!-- página 34 -->

Para concluir a pré apuração e gerar a apuração, basta clicar no ícone azul ( ) da calculadora na parte direita da lista. Nesse caso será exibida uma mensagem de confirmação conforme abaixo.

Também é possível concluir mais de uma pré-apuração simultaneamente. No exemplo abaixo, foram selecionadas 2 (duas) pré-apurações, que ficam destacadas em verde, sendo que na primeira optou-se por utilizar R$ 200,00 de créditos, para o total de ISSQN de R$ 225,00; e para a segunda optou-se por utilizar R$ 1.400,00 de créditos, para o total de ISSQN de R$ 1.500,00. Para gerar as 2 (duas) apurações simultaneamente, é necessário apenas clicar no botão azul da calculadora ( ) no topo à direita da lista, conforme marcado em vermelho na imagem abaixo.

34


<!-- página 35 -->

Ao clicar no botão “Apurar Todas”, será exibida uma mensagem de confirmação, conforme imagem abaixo.

Clicando “Sim”, as 2 (duas) pré-apurações serão concluídas, gerando 2 (duas) novas apurações.

2.2.9 Apuração – Lista

À medida que as pré-apurações forem sendo concluídas, novas apurações passam a ser exibidas na etapa “Apuração”. Para isso, basta acessar o menu “Apuração Nacional” e clicar em “Apuração”. Ou então clicar no ícone de acesso fácil redondo ao centro, ao lado direito do ícone “Pré-Apuração”, no topo da tela de pré-apurações. Ou ainda, clicar no botão azul “Avançar” próximo ao rodapé da tela de pré-apurações. Será apresentada então uma lista contendo as apurações e alguns filtros de pesquisa, conforme imagem abaixo.

Os filtros são bem semelhantes aos da tela das pré-apurações, sendo a única diferença os campos da “Situação da Apuração”, que pode ser “Desvinculado” (sem vinculação a um DNA - Documento Nacional de Arrecadação), “Vinculado” (vinculado a um DNA, no entanto sem arrecadação) ou “Em DAN” (vinculado a um DNA já arrecadado e escriturado em uma Declaração de Arrecadação Nacional). A lista de apurações também pode ser reordenada, bastando para isso clicar nos títulos das colunas, da mesma forma que a lista de pré-apurações.

2.2.10 Apuração – Detalhamento

As telas de detalhamento das apurações são bem semelhantes às telas de detalhamento das pré-apurações, no entanto, sem a opção de edição, ou modificação de benefícios municipais ou inclusão/exclusão de notas.

35


<!-- página 36 -->

A tela é apenas de consulta, apresentando todas as alterações realizadas na pré-apuração, como os benefícios municipais aplicados, além de constar também os valores de créditos utilizados ao concluir a pré-apuração. Um resumo dos valores aparecerá no rodapé da página, conforme imagem abaixo.

Caso a apuração já tenha sido incluída em um documento de arrecadação, e tenham sido gerados valores de Juros e Multas, estes valores também serão exibidos nas informações de valores do rodapé.

2.2.11 Apuração – Cálculo de Juros/Multa e Emissão

Para gerar o documento de arrecadação para recolhimento em atraso é necessário basicamente que sejam calculados os valores de juros e multa de cada apuração (com base em sua data de competência e valor de ISSQN apurado), e, conforme necessidade, concluir as apurações separadamente ou agrupá-las em um único documento de arrecadação.

No exemplo abaixo, iremos calcular os juros e multa de uma apuração com valor de ISSQN apurado de R$ 150,00 e competência 07-2025 (com 2 meses de atraso). Para isso, primeiro é necessário clicar no checkbox (caixa de seleção) à esquerda na lista, selecionando a apuração. A apuração ficará destacada em verde e o valor de R$ 150,00 irá aparecer no campo abaixo “Total ISSQN Apurado”, conforme imagem. Os valores de juros e multa e valor total apurado continuam ainda apresentando o valor R$ 0,00.

Em seguida, é necessário clicar no botão de data, quando um calendário será exibido, para que o contribuinte selecione o dia de vencimento da guia de arrecadação.

36


<!-- página 37 -->

Supondo que seja escolhido o dia “30/09/2025” no calendário. Nesse momento é realizado um cálculo automático do valor dos juros e multa da apuração selecionada e os respectivos campos serão atualizados e exibidos em vermelho para os juros e multa e em verde para o valor total apurado, conforme imagem a seguir.

É possível também selecionar mais de uma apuração, clicando nos checkboxes (caixas de seleção) à esquerda dos campos “Tipo de Apuração”. Ao selecionar/alterar a data, ou incluir/excluir apurações, clicando nos checkboxes, os valores de juros e multa são recalculados.

Estando tudo ok, basta clicar no botão azul “Emitir DNA”, para gerar o documento de arrecadação com a data de vencimento escolhida.

Uma mensagem de confirmação será exibida e, ao clicar “Sim”, um documento de arrecadação será então gerado, contendo todas as apurações selecionadas.

37


<!-- página 38 -->

2.2.12 Apuração – Exclusão de Apuração

Há a possibilidade de se excluir as apurações, antes que estas tenham sido concluídas com a geração do documento de arrecadação, de forma que retornem para a tela de pré-apurações.

Dessa forma, é possível efetuar alterações na pré-apuração, como a inclusão/exclusão de notas, aplicação de benefícios municipais ou alteração no valor de créditos utilizados para redução do ISSQN apurado. Para isso, basta clicar no ícone vermelho ( ) “Excluir Apuração”.

Uma mensagem de confirmação é apresentada. Clicando em “Sim”, a apuração é excluída e os itens incluídos na apuração existente retornam a uma pré-apuração, na etapa anterior. Os créditos que foram utilizados na pré-apuração, e que haviam sido reservados para pagamento do ISSQN, são liberados e voltam também para o valor acumulado de créditos do contribuinte naquele município.

38


<!-- página 39 -->

2.2.13 Apuração – Histórico

Para visualizar o histórico do passo a passo de uma apuração, desde a sua geração, emissão do documento de arrecadação, data de vencimento e situação atual, basta clicar no botão “Histórico”, ao lado direito do botão “Excluir Apuração”. Será mostrada uma tela contendo as datas dos eventos em ordem decrescente e as informações referentes a cada etapa. Caso um documento de arrecadação tenha sido gerado, e contenha mais de uma apuração, todas as apurações incluídas serão listadas nas informações do histórico.

2.2.14 Arrecadação – Lista

À medida que as apurações forem sendo concluídas, os documentos de arrecadação serão exibidos na etapa “Arrecadação”. Para isso basta acessar o menu “Apuração Nacional” e clicar em “Arrecadação”. Ou então clicar no ícone de acesso fácil redondo à direita, ao lado do ícone “Apuração”, no topo da tela de apurações. Ou ainda, clicar no botão azul “Avançar” próximo ao rodapé da tela de apurações. Será apresentada então uma lista contendo os documentos de arrecadação e alguns filtros de pesquisa, conforme imagem abaixo.

Os filtros são semelhantes aos da tela de apurações, tendo como diferenças os campos “Vencimento – De”, “Vencimento – Até”, e “Situação do DNA”, que podem ser “A pagar”, “Aguardando confirmação de pagamento”, “Vencido”, “Cancelado” e “Pago”. Como as apurações podem estar agrupadas, podendo haver apurações de vários tipos ou municípios juntos no mesmo documento de arrecadação, foram removidos os filtros de “Tipo de apuração” e “Município de Incidência”. A lista de documentos de arrecadação também pode ser reordenada, bastando para isso clicar nos títulos das colunas, da mesma forma que a lista de apurações.

39


<!-- página 40 -->

2.2.15 Arrecadação – Detalhamento

Para detalhar cada documento de arrecadação, exibindo as apurações incluídas e demais informações referentes ao mesmo, como valores de juros e multas, município de incidência, tipo de cada apuração individual incluída, além de informações de histórico de reemissão do documento, basta clicar no link em azul na lista de documentos, na coluna “Identificador DNA”. Será mostrada uma tela conforme imagem abaixo.

Caso o documento de arrecadação tenha sido reemitido uma ou mais vezes, os históricos de juros e multa calculados anteriormente serão mostrados na parte inferior da tela, replicando as informações das apurações, mas apresentando os valores antigos.

40


<!-- página 41 -->

Neste exemplo, é possível verificar que, devido à alteração na data de vencimento, ocorreu um novo cálculo de juros e multa, apresentando também o registro de histórico com o cálculo anterior, na parte inferior da tela.

2.2.16 Arrecadação – Impressão

Para documentos de arrecadação que estejam com o status “A pagar”, fica habilitada a função de impressão do documento. Para isso basta clicar no ícone de impressora à direita na listagem de documentos, ao lado das demais ações. Ao clicar no ícone, uma janela para visualização, impressão e/ou download do documento em PDF será mostrada.

41


<!-- página 42 -->

2.2.17 Arrecadação – Reemissão

Para documentos de arrecadação que estejam com o status “Aguardando confirmação de pagamento”, fica habilitada a função de reemissão do documento. Para isso basta clicar no ícone “Reemitir” ( ) à direita na listagem de documentos, ao lado das demais ações. Ao clicar no ícone, uma janela para reemissão do documento será mostrada, solicitando o preenchimento de uma nova data de vencimento.

Este status ocorre por um prazo de 2 (dois) dias após a data de vencimento do documento de arrecadação para aguardar a compensação do banco e outras operações financeiras que possam atrasar a chegada da notificação de que o pagamento foi realmente efetuado. Caso por algum motivo o pagamento ainda não tenha sido feito, há então a opção de reemitir o documento, de forma que o mesmo conjunto de apurações incluídas originalmente no documento seja mantido, trocando apenas a data de vencimento, e com um novo cálculo de juros e multa. Se após esses 2 (dois) dias não chegar a notificação de confirmação do pagamento, o status do documento é alterado então para “Vencido”.

Para reemitir o documento nesta tela de detalhamento e reemissão, basta clicar no botão do calendário, para escolher então uma nova data de vencimento. Esta tela tem o funcionamento bem semelhante à tela de emissão original das apurações. Após escolher a data, será feito um cálculo automático dos novos valores de juros e multas e, após isso, basta clicar no botão azul “Reemitir DNA”, no rodapé da página.

Ao clicar no botão “Reemitir DNA”, será exibida então uma mensagem de confirmação, conforme imagem abaixo. Ao clicar “Sim”, um novo documento de arrecadação será reemitido, cancelando o documento com os valores originais.

42


<!-- página 43 -->

Após a reemissão, ao abrir novamente a janela de detalhamento do documento de arrecadação, o documento atual será exibido na parte superior da tela, e o documento original com os valores e data de vencimento anteriores será exibido na parte inferior como “Histórico Documento 1”. Caso haja nova reemissão posteriormente, irá constar uma sequência com os documentos emitidos e cancelados, por exemplo “Histórico Documento 1”, “Histórico Documento 2”, etc.

2.2.18 Arrecadação – Cancelamento

Para documentos de arrecadação que estejam com o status “Vencido”, fica habilitada a função de cancelamento do documento. Para isso basta clicar no ícone “Cancelar Documento” () à direita na listagem de documentos, ao lado das demais ações.

Ao clicar no ícone de cancelamento, será mostrada então uma mensagem de confirmação, conforme imagem abaixo. Ao clicar “Sim”, o documento de arrecadação terá seu status modificado para “Cancelado”, liberando as apurações que nele estiverem contidas, retornando-as à etapa anterior “Apuração”, para que possam ser selecionadas novamente, e gerar novas guias de arrecadação. O documento cancelado continuará constando na etapa “Arrecadação”, para histórico, porém com o status “Cancelado”.

2.2.19 Arrecadação – Histórico

O ícone de “Histórico” na tela de “Arrecadação” tem o funcionamento bastante semelhante à tela de “Apuração”. Ao clicar no mesmo, é mostrada uma tela com o passo a passo de cada documento, desde as apurações, até a emissão, pagamento, vencimento, ou cancelamento, com

43


<!-- página 44 -->

as datas dos eventos em ordem decrescente e as informações referentes a cada etapa. Caso o documento de arrecadação contenha mais de uma apuração, todas as apurações incluídas serão listadas nas informações do histórico. Por fim, se o documento de arrecadação tiver sido reemitido, apenas os eventos referentes ao documento atual, ou mais recente, será mostrado na tela de histórico, com os valores e datas de cada evento desde a apuração.

2.2.20 Arrecadação – Simulação de Pagamento

Para documentos de arrecadação que estejam com o status “A pagar” ou “Aguardando confirmação de pagamento”, fica habilitada uma função para simular o pagamento do documento, para fins de teste do sistema. Para isso basta clicar no ícone “Pagar” ($) à direita na listagem de documentos, ao lado das demais ações, conforme imagem abaixo.

Ao clicar no ícone de pagamento, será exibida então uma mensagem de confirmação. Ao clicar “Sim”, o documento de arrecadação terá seu status modificado para “Pago”, concluindo todo o processo de pré-apuração, apuração e arrecadação do ISSQN. No caso de confirmação de

44


<!-- página 45 -->

pagamento do documento de arrecadação, seja pelo ícone de simulação de pagamento, ou pelo recebimento da notificação de pagamento da guia pelo sistema, os créditos reservados pelo contribuinte para o pagamento do ISSQN serão efetivamente utilizados e os eventos de pagamento do imposto devido, referente às notas e apurações incluídas no documento de arrecadação, serão gerados.

2.2.21 Créditos e Débitos – Consulta

No emissor nacional, há também um painel de Créditos/Débitos, semelhante ao existente no Painel Municipal. No entanto, ele serve apenas para consulta dos créditos e débitos relacionados ao CPF/CNPJ do contribuinte logado, para que este possa verificar o seu saldo em cada município ao qual é contribuinte. Para acessá-lo, basta abrir o menu “Apuração Nacional” e clicar em “Créditos/Débitos”. Será mostrada uma tela conforme a imagem abaixo.

O valor total de créditos e débitos do contribuinte em cada município aparece na coluna “Valor Acumulado (R$)”. Para consultar e detalhar os créditos ou débitos existentes, clicar na ação “Detalhar” (👁). Será exibida uma tela de detalhamento referente ao crédito ou débito selecionado, conforme as imagens abaixo.

45


<!-- página 46 -->

46
