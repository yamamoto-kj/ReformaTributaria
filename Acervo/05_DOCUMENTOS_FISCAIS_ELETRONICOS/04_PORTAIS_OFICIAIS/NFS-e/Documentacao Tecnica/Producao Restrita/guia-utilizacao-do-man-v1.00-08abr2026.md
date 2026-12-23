# guia-utilizacao-do-man-v1.00-08abr2026

> Conversão automática do PDF original `guia-utilizacao-do-man-v1.00-08abr2026.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.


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

Sumário HISTÓRICO DE VERSÕES ........................................................................................................................................... 2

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

1. Módulo de Apuração Nacional – MAN

1.1. Introdução

O Módulo de Apuração Nacional – MAN é um sistema cuja principal finalidade é possibilitar ao contribuinte do ISSQN recolher o imposto para o município através de um documento de arrecadação único e padronizado nacionalmente.

1.2. Objetivos do MAN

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

<!-- figura 35630bbfa36e -->

> **[Figura, página 5, descrita em texto a partir da imagem]**
>
> Fluxo: Visão das etapas e interligação (MAN NFS-e)
>
> Infográfico "VISÃO DAS ETAPAS E INTERLIGAÇÃO", etapas em sequência ligadas por uma linha ondulada:
>
> 1. **Painel Municipal, Configurar** (mapa do Brasil, ícones de prefeitura e pessoas, ferramenta e lista).
> 2. **Emissor, Emitir NFSe**: DPS, SEFIN NAC, aprovação.
> 3. **MAN, Selecionar NFSe**: Critério (filtro), Selecionar NFSe, Manutenção.
> 4. **MAN, Gerar DAN**: DAN gerada, Vencimento, R$ 999,99, Cod. ID.
> 5. **SENDA, Emitir DNA**: documento de arrecadação (NFSe), vencimento, pagamento, "Cod. ID + ID SENDA".
>
> Faixa inferior "Municípios": "Define % de tributação e regras específicas", com miniaturas ilegíveis de fluxogramas, telas e do documento de arrecadação.

5


<!-- página 6 -->

1.3. Regras Gerais do MAN

• Para que o município utilize o MAN, deverá aceitar as regras e padronizações estabelecidas pelo Comitê Gestor do SN NFS-e;

• Caso seja necessário, o município deverá adequar sua legislação para que possa aderir ao MAN;

• Todos os municípios aderidos ao MAN devem aceitar as regras do MAN para cálculo de Juros e Multas realizados. Estas regras serão parametrizadas pelo Comitê Gestor do SN NFS-e no Painel Administrativo Nacional NFS-e e deverão estar disponíveis apenas para consulta por eles (visualização da regra aplicada);

• O Comitê Gestor poderá definir o valor mínimo para o Documento Nacional de Arrecadação – DNA;

• A data de vencimento do DNA é estabelecida pelo Comitê Gestor do SN NFS-e válida para todos os municípios aderidos ao MAN;

6


<!-- página 7 -->

1.4. Integrações do MAN

O Módulo de Apuração Nacional – MAN é um sistema cuja principal finalidade é possibilitar ao contribuinte do ISSQN recolher o imposto para o município através de um documento de arrecadação único e padronizado nacionalmente.

Para realizar esta finalidade, o sistema realizará integrações com outros sistemas já existentes inseridos no contexto nacional e que atendem a todos os municípios.

<!-- figura 70e3be1e564c -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Fluxo: Apuração Nacional (raias Integrações, MAN e Ambiente Nacional NFSe)
>
> **Raias e elementos**
> - Integrações: "Painel Administrativo Nacional / Painel Administrativo Municipal" (Data de Vencimento; Valor Mínimo; Benefício para Redução BC; Painel de Créditos); CPF CNPJ; FIBRA CALCULO e SIDAT & CALCULO UNICO (caixas brancas); SENDA; Rdoc (base de dados); AVAL; CLACON; "Painel Administrativo Municipal / Painel de Créditos".
> - MAN: várias NPP; RECEBER APURACAO APT; VALIDAR REGRAS; DAN 1 SP, DAN 2 SP, DAN 3 BH, DAN 5 RJ; DNA; ENVIAR EV. INCLUSAO DAN; CONSULTAR PAGAMENTO DNA; ENVIAR EVENTO TRIBUTO RECOLHIDO PARA NFS-e.
> - Ambiente Nacional NFSe: NFS-e Pagáveis; ENVIAR NPPs POR MUNICÍPIO; ENVIAR APT POR MUNICÍPIO; CONSULTAR DADOS DAS NFS-e; RECEBER EVENTO INCLUSAO DE NFS-e EM DAN; NFS-e; decisão; GERAR CREDITO.
> - Fora das raias: atores e banco.
>
> **Ligações**
> 1. Início → CONSULTAR NFS-e PAGÁVEIS (usuário) ↔ Ambiente Nacional.
> 2. APURAR CRÉDITOS E BENEFÍCIOS MUNICIPAIS → ENVIAR APT POR MUNICÍPIO → RECEBER APURACAO APT.
> 3. NPPs → RECEBER APURACAO APT → VALIDAR REGRAS (NPPs também seguem direto para VALIDAR REGRAS).
> 4. VALIDAR REGRAS ↔ Painel Administrativo Nacional/Municipal; ↔ CPF CNPJ; ↔ CONSULTAR DADOS DAS NFS-e.
> 5. ENVIAR EV. INCLUSAO DAN → RECEBER EVENTO INCLUSAO DE NFS-e EM DAN.
> 6. VALIDAR REGRAS → DAN (1 SP, 2 SP, 3 BH, 5 RJ).
> 7. Início → EMITIR DNA (usuário) → DNA.
> 8. DNA ↔ SIDAT & CALCULO UNICO; DNA ↔ SENDA; SENDA → Rdoc ("DNA Emitidos").
> 9. DNA → PAGAR DNA; Início → PAGAR DNA (usuário) → BANCO CONVENIADO PARA PGTO DE IMPOSTOS MUNICIPAIS → AVAL → Rdoc.
> 10. Rdoc – CLACON (ligação sem seta); CLACON → BANCO DO BRASIL CONTAS MUNICIPAIS.
> 11. Rdoc ↔ CONSULTAR PAGAMENTO DNA → ENVIAR EVENTO TRIBUTO RECOLHIDO PARA NFS-e → NFS-e.
> 12. NFS-e → decisão "SE A NFS-e CANCELADA, PAGA OU BLOQUEADA PARA INCLUSÃO EM DAN OU TRIBUTO RECOLHIDO" → GERAR CREDITO → Painel Administrativo Municipal / Painel de Créditos.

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

<!-- figura 5ac50537d35c -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Tela: Acesso ao Portal de Gestão NFS-e - Administração Municipal
>
> "O Portal de Gestão NFS-e - Administração Municipal é de uso restrito dos gestores municipais previamente cadastrados pelos municípios conveniados ao Sistema Nacional da NFS-e e necessita de autenticação com certificado digital para acesso. Clique na imagem abaixo e em seguida selecione o seu e-CPF." Botão "Certificado Digital" e link "Saiba como obter o certificado digital".

O acesso deverá ser feito com o certificado digital do Gestor Municipal, responsável pelo município, previamente cadastrado no Painel Municipal, quando da adesão ao convênio.

10


<!-- página 11 -->

2.1.2 Ativar o Módulo de Apuração Nacional

Abrir o menu “Parametrização” e clicar em “Informações do Convênio” para acessar a tela de configuração do convênio.

<!-- figura 6dc36ecb0759 -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Tela: Menu Parametrização, Informações do Convênio (homologação)
>
> Faixa "AMBIENTE DE HOMOLOGAÇÃO". Menu "Parametrização": Benefícios Municipais, Dados do Município, Decisões Administrativas/Judiciais, Eventos de NFS-e, **Informações do Convênio** (selecionado), Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, Retenções do ISSQN.

Na parte inferior da tela, onde aparecem as questões “O município irá utilizar o Módulo de Apuração Nacional?” e “O município permite aproveitamento de Créditos disponíveis no Painel de Créditos?”, escolher a opção “Sim” para ambas e clicar em “Salvar”.

<!-- figura eff5a1376143 -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Tela: Módulo de Apuração Nacional - MAN NFS-e (opções do convênio)
>
> - "O município irá utilizar o Módulo de Apuração Nacional? *": Sim (marcado) / Não.
> - "O município permite aproveitamento de Créditos disponíveis no Painel de Créditos? *": Sim (marcado) / Não.
>
> Botão: Salvar.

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

<!-- figura 2b89532069c4 -->

> **[Figura, página 12, descrita em texto a partir da imagem]**
>
> Tela: Retenção municipal (vigência, responsáveis e serviços)
>
> `Início da vigência *` 01/01/2025. "Selecione o(s) responsável(eis) pela retenção do ISSQN *": Retido pelo Tomador e Retido pelo Intermediario (marcados). Serviços vinculados (Incluir, pesquisa): "01.05.01.000 - Licenciamento ou cessão de direito de uso de programas de computação."

2.1.4 Configurar os Regimes Especiais de Tributação

Para emitir notas e gerar apurações utilizando Regimes Especiais de Tributação, para determinados serviços ou contribuintes, é necessário antes configurar as atribuições e os tipos de regime “Ato Cooperado”, “Estimativa”, “Microempresa Municipal”, “Notário ou Registrador”, “Profissional Autônomo”, “Sociedade de Profissionais” e “Outros”, através do Painel Municipal.

Abrir o menu “Parametrização” e clicar em “Regimes Especiais de Tributação”. Clicar no menu à direita de cada tipo de regime, com 3 (três) pontos na vertical (⋮) e escolher “Configurar” para regimes ainda não configurados, ou ainda “Alterar Configuração” ou “Lista de Atribuições” para regimes já configurados anteriormente. Dentro de cada tipo de regime, preencher os campos obrigatórios:

• Configuração (“Não admitido pelo município”, “Informado na DPS pelo Emitente - Sem verificação” ou “Atribuído para contribuinte(s) específico(s)”);

• Início da vigência;

• Legislação;

12


<!-- página 13 -->

Caso seja escolhida a configuração “Atribuído para contribuinte(s) específico(s)”, é necessário preencher ainda pelo menos 1(um) contribuinte, e opcionalmente, os serviços vinculados a este regime especial.

<!-- figura c494e23e66a9 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Tela: Regimes Especiais de Tributação
>
> | Nome | Configuração atual | Início de Vigência | Final de Vigência |
> |---|---|---|---|
> | Ato Cooperado | - | - | - |
> | Estimativa | - | - | - |
> | Microempresa Municipal | - | - | - |
> | Notário ou Registrador | Não admitido pelo município | 27/01/2026 | - |
> | Profissional Autônomo | Não admitido pelo município | 27/01/2026 | - |
> | Sociedade de Profissionais | - | - | - |
> | Outros | Não admitido pelo município | 01/01/2026 | - |

Ainda nesta opção de configuração, é possível vincular determinados serviços a determinados contribuintes ou grupo de contribuintes separadamente. Para isto, após finalizar a configuração inicial, vinculando o primeiro contribuinte, ou lista de contribuintes obrigatória, clicar em “Lista de Atribuições” e clicar em “Nova Atribuição”.

Será aberta novamente a tela de configuração para que sejam preenchidos os dados referentes aos demais serviços e contribuintes a serem vinculados. Estas configurações podem ser efetuadas em grupo, por exemplo, selecionando diversos contribuintes e diversos serviços simultaneamente. Para cada serviço ou grupo de serviços adicionado é necessário também informar o “Início de vigência” e a “Legislação”.

<!-- figura fefc2400b734 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Tela: Atribuições de Regime Especial de Tributação - Sociedade de Profissionais
>
> Botão Nova Atribuição, pesquisa; botão "Lista de Regimes".
>
> | Identificador | Descrição | Início de Vigência | Final de Vigência |
> |---|---|---|---|
> | 41137000400003 | Teste RET Sociedade de Profissionais | 01/01/2025 | - |
> | 41137000400001 | teste | 01/12/2024 | - |

13


<!-- página 14 -->

<!-- figura 8a5d6ab021fa -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Tela: Atribuição de regime especial, seleção de serviços
>
> Janela "Seleção de Serviços Municipais" sobre os blocos "Contribuintes vinculados" (CNPJ e Razão Social: dado de exemplo) e "Serviços vinculados" (01.02.01.000 - Programação). Árvore: 37 - Serviços de artistas, atletas, modelos e manequins; 38 - Serviços de museologia (marcado); 39 - Serviços de ourivesaria e lapidação (marcado); 40 - Serviços relativos a obras de arte sob encomenda (marcado); 99 - Serviços sem a incidência de ISSQN e ICMS. Campos: `Início da vigência *` 01/01/2025; `Legislação *` "Lei Ordinária 1111/2019 - Legislação teste"; `Observações`. Botões: Confirmar, Cancelar.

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

<!-- figura 2bfbc8e60429 -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Tela: Benefícios Municipais com tipos do MAN
>
> Botão Novo Benefício, pesquisa.
>
> | Identificador | Descrição | Tipo | Início vigência | Fim vigência |
> |---|---|---|---|---|
> | 41137000200018 |  | Redução da BC MAN (R$) | 01/01/2025 | - |
> | 41137000200017 |  | Redução da BC MAN (%) | 01/01/2025 | - |
> | 41137000200016 |  | Redução da BC (R$) | 01/01/2025 | - |
> | 41137000200015 |  | Redução da BC (%) | 01/01/2025 | - |
>
> Abaixo, recorte do cadastro: "Tipo de Benefício para apuração do ISSQN (MAN)": Redução da Base de Cálculo MAN; "Tipo de Redução da BC *": Redução por valor percentual (marcado) / Redução por valor monetário; "Limite percentual de redução *" 20,00 %.

<!-- figura 0dc428719716 -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Tela: Benefício, serviços e beneficiários vinculados
>
> Serviços vinculados ao benefício (botão Incluir Serviço): "01.01.01.000 - Análise e desenvolvimento de sistemas.", início 01/01/2025, fim "-". Contribuintes beneficiários: "Este benefício possui algum contribuinte beneficiário específico? *": Sim.

Para cada serviço ou grupo de serviços, e contribuintes ou grupo de contribuintes beneficiários vinculados, a serem incluídos para a opção de utilização do benefício municipal, é necessário informar também obrigatoriamente o “Início de vigência” e a “Legislação” referente. Ao final, clicar em “Confirmar” para salvar as alterações.

2.1.6 Inclusão de Créditos

É possível incluir créditos vinculados a determinados contribuintes do convênio através do painel de créditos e débitos. Os créditos incluídos são disponibilizados durante as pré-apurações, na forma de descontos que podem ser aplicados nas apurações do MAN.

Abrir o menu “Apuração Nacional” e clicar em “Créditos/Débitos”, clicar em “Novo”.

15


<!-- página 16 -->

<!-- figura cbcbb055308f -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Tela: Créditos e Débitos
>
> Botões Novo, Filtros, atualizar; "Pesquisar por CPF ou CNPJ". Cada linha tem ícone de olho; a coluna Contribuinte está apagada.
>
> | Data do Último Registro | Contribuinte | Tipo de Operação | Valor Acumulado (R$) |
> |---|---|---|---|
> | 03/09/2025 |  | Crédito | R$ 5.427,50 |
> | 03/09/2025 |  | Débito | R$ 600,00 |
> | 10/07/2025 |  | Crédito | R$ 143.155,03 |
> | 10/07/2025 |  | Débito | R$ 1.000.270,00 |
> | 24/04/2025 |  | Crédito | R$ 10,00 |
> | 24/04/2025 |  | Débito | R$ 20,00 |
> | 18/12/2024 |  | Débito | R$ 1.460,00 |
> | 18/12/2024 |  | Crédito | R$ 1.450,00 |

Será aberta a tela de “Novo Crédito / Débito”. Escolher “Crédito” e preencher os campos obrigatórios:

• Motivo para a inclusão do crédito (“Tributo de NFS-e recolhido em Duplicidade”, “Benefício Fiscal”, “Processo Administrativo/Judicial”, “Outros”);

• CNPJ / CPF;

• Valor;

• Identificador do Crédito (opcional);

• Informações complementares (opcional);

<!-- figura 736477163b81 -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Tela: Novo Crédito / Débito (crédito)
>
> `Inserir novo`: Crédito (marcado) / Débito. `Motivo para a inclusão do crédito *` (lista aberta): Selecione...; Tributo de NFS-e recolhido em Duplicidade; Benefício Fiscal; Processo Administrativo/Judicial; Outros. Campos: `CNPJ / CPF *`, `Nome / Razão Social`, `Valor *` (R$), `Identificador do Crédito`, `Informações complementares`. Botões: Inserir, Cancelar.

O valor total de créditos disponíveis para utilização por cada contribuinte aparece na coluna “Valor Acumulado (R$)” da lista inicial exibida no painel de créditos e débitos. Para consultar e detalhar os créditos acumulados existentes, clicar na ação “Visualizar Detalhes” na listagem, no ícone azul (👁) à direita da coluna “Valor Acumulado (R$)”. Será mostrada a tela a seguir:

16


<!-- página 17 -->

<!-- figura 069c639d8a6a -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Tela: Detalhamento de crédito
>
> Cabeçalho: Contribuinte, Município; Tipo de Operação Crédito; Data da Consulta 04/09/2025; Valor Disponível R$ 5.427,50; botão Novo crédito. Filtros: `Identificador do Registro`, `Data início`, `Data fim`, `Situação`; Filtrar, Limpar.
>
> | Identificador do registro | Data do registro | Situação | Valor do registro | Valor disponível |
> |---|---|---|---|---|
> | (dado de exemplo) | 03/09/2025 | Inclusão | R$ 1.000,00 | R$ 5.427,50 |
> | (dado de exemplo) | 11/07/2025 | Reserva | R$ 152,50 | R$ 4.427,50 |
> | (dado de exemplo) | 11/07/2025 | Utilização | R$ 150,00 | - |
> | (dado de exemplo) | 11/07/2025 | Reserva | R$ 150,00 | R$ 4.580,00 |
> | (dado de exemplo) | 11/07/2025 | Reserva | R$ 120,00 | R$ 4.730,00 |
>
> Paginação 1, 2; botão Fechar.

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

<!-- figura f5bf00f46c43 -->

> **[Figura, página 18, descrita em texto a partir da imagem]**
>
> Tela: Novo Crédito / Débito (débito)
>
> `Inserir novo`: Débito (marcado). `Tipo de débito *`: Regime especial de tributação. `Regime especial de tributação *` (lista aberta): Ato Cooperado; Estimativa; Microempresa Municipal; Notário ou Registrador; Profissional Autônomo; Sociedade de Profissionais. Campos: `CNPJ / CPF *`, `Nome / Razão Social *`, `Valor *` (R$), `Competência *`, `Identificador de RET *`, `Informações complementares`. Botões: Inserir, Cancelar.

Caso o tipo do débito selecionado seja “Regime Especial de Tributação”, é necessário também preencher o tipo de regime especial de tributação, dentre as opções: “Ato Cooperado”, “Estimativa”, “Microempresa Municipal”, “Notário ou Registrador”, “Profissional Autônomo”, “Sociedade de Profissionais” e “Outros”.

Os débitos referentes à regime especial de tributação serão automaticamente vinculados a pré-apurações de NFS-e emitidas com o mesmo tipo de regime especial de tributação e que estejam agrupadas na mesma competência.

Os débitos referentes à “Auto de Infração” ou “Outros Débitos” gerarão uma nova pré-apuração com data na competência informada.

Para consultar e detalhar os débitos acumulados existentes, clicar na ação “Visualizar Detalhes” na listagem, no ícone azul (👁) na coluna “Ações”. Será mostrada a tela a seguir:

<!-- figura e1936a0da363 -->

> **[Figura, página 18, descrita em texto a partir da imagem]**
>
> Tela: Detalhamento de débito
>
> Cabeçalho: Contribuinte, Município; Tipo de Operação Débito; Data da Consulta 04/09/2025; Valor total de débitos já pago R$ 695.266,44; Valor total de débitos a pagar R$ 1.000.270,00; botão Novo débito. Filtros: `Identificador do Registro`, `Tipo de débito`, `Competência - De` 07-2024, `Competência - Até` 12-2025, `Valor de débitos` (R$ 0,00 a R$ 1.000.000,00); "Situação do débito": Pré-apurados, Apurados, Aguardando confirmação de pagamento, Pagos, Excluídos (marcados); Filtrar, Limpar.
>
> Colunas: Identificador do registro, Tipo de débito (ícone), Competência, Valor do débito, Situação (sequência de quatro ícones), Ações (cancelar, ver). Linhas (identificadores: dado de exemplo), todas competência 12-2025: R$ 200,00; R$ 40,00; R$ 2,00; R$ 20,00; R$ 10,00. Botão Fechar.

18


<!-- página 19 -->

Os débitos podem ser filtrados pelo “Identificador do Registro”, “Tipo de débito”, “Competência - De”, “Competência - Até”, e “Valor”. Para visualizar os detalhes de cada débito, clicar na ação “Visualizar Detalhes” na listagem, no ícone azul (👁) à direita da coluna “Situação”.

Os débitos que ainda estiverem na situação “Pré-Apurado” podem ser cancelados, através da operação “Cancelar Débito”, utilizando o ícone azul redondo () também na coluna “Ações”.

Ao cancelar um débito será apresentada a tela a seguir, onde deverá ser preenchido o campo obrigatório “Motivo para o cancelamento do débito”. Ao final, clicar em “Excluir” para cancelar o débito.

<!-- figura 233a8925b970 -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Tela: Excluir Débito
>
> `Identificador de Operação do Registro do Débito` (dado de exemplo); `Identificador Municipal` 61165165464; `Motivo para o cancelamento do débito *`: Erro na Emissão (marcado), Débito Indevido, Outros; `Descrição`. Botões: Excluir, Cancelar.

2.2 Emissor Nacional – Operacionalização do MAN pelos contribuintes

2.2.1 Acessar o Emissor Nacional NFS-e

Nos tópicos a seguir, serão demonstrados exemplos de utilização do MAN dentro do Emissor Nacional.

Fazer login no Emissor Nacional em:

https://www.nfse.gov.br/EmissorNacional/Login?ReturnUrl=%2fEmissorNacional

Preencher CPF e senha do contribuinte, responsável tributário que irá realizar as apurações no MAN e gerar as guias de arrecadação.

19


<!-- página 20 -->

<!-- figura b2cabb2b849a -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tela: Login do Portal de Gestão NFS-e - Contribuinte
>
> Três formas de acesso:
> - "Acesso com usuário/senha": `CPF/CNPJ`, `Senha`, botão Entrar, links "Fazer primeiro acesso" e "Esqueci a minha senha".
> - "Acesso com certificado digital": "Se você já possui certificado digital, clique na imagem abaixo"; "Saiba como obter o certificado digital".
> - "Acesso via GovBR": "O GovBR é um serviço online de identificação e autenticação digital do cidadão em único meio, para acesso aos diversos serviços públicos digitais."; botão "Entrar com gov.br"; "Saiba mais sobre GOV.BR".
>
> Versão 1.4.0.27.

2.2.2 Emissão de NFS-e sem Retenção de ISSQN

A seguir será feito um teste com a emissão de uma NFS-e completa como prestador/fornecedor, com ISSQN calculado a partir da alíquota vigente de um serviço, que já se encontra devidamente configurado nos parâmetros do convênio. Para isso, acessar o item “Emissão completa” do menu “Emissão”:

<!-- figura 34418d947833 -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tela: Menu de emissão de NFS-e
>
> Ícone "NFSe +" aberto. "Tipos de emissão:": Emissão completa (selecionada), Emissão simplificada, Emissão por decisão administrativa/judicial.

Na etapa “Pessoas”, selecionar “Não” para “Preencher as informações IBS/CBS?”, preencher os campos obrigatórios “Data de Competência”, escolher o emitente como “Prestador/Fornecedor”, selecionar o município, e selecionar “Tomador/Adquirente” e “Intermediário” como não informados, e clicar em “Avançar”.

20


<!-- página 21 -->

<!-- figura 7fe68e1b7912 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tela: Emissor, emissão completa, passo Pessoas
>
> Passos: Pessoas (atual), Serviço, Valores, Emitir NFS-e.
> - Informações gerais: "Preencher as informações IBS/CBS? *": Sim / Não (marcado); `Data de Competência *` 01/08/2025; caixa "Informar série e número da DPS".
> - Emitente da NFS-e: "Você irá emitir esta NFS-e como? *": Prestador/Fornecedor (marcado), Tomador/Adquirente, Intermediário; `Município *`; `Indicador Municipal` (desabilitado).

Na etapa “Serviços”, preencher o “Município”, escolher o “Código de Tributação Nacional” como “01.01.01 - Análise e desenvolvimento de sistemas”, selecionar o “Código Complementar Municipal”, se houver, selecionar “Não” para “O serviço prestado é um caso de: imunidade, exportação de serviço ou não incidência do ISSQN?”, selecionar o “Item da NBS correspondente ao serviço/fornecimento prestado” (p. ex.: 115021000) e preencher algum texto no campo “Descrição do Serviço/Fornecimento”. Os demais campos, deixar em branco, e clicar em “Avançar”.

<!-- figura 1e4c2e89efae -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tela: Emissor, passo Serviço
>
> - Local do fornecimento/prestação do serviço: `País *` Brasil; `Município *`.
> - Serviço/fornecimento prestado: `Código de Tributação Nacional *` "01.01.01 - Análise e desenvolvimento de sistemas."; `Código Complementar Municipal *` "01.01.01.003 - teste"; "O serviço/fornecimento prestado é um caso de: imunidade, exportação de serviço ou não incidência do ISSQN? *": Não (marcado) / Sim; `Município de incidência do ISSQN` e `Data de Competência` 01/08/2025 (desabilitados); `Item da NBS correspondente ao serviço/fornecimento prestado *` "115021000 - Serviços de projeto, desenvolvimento e instalação de aplicativos e programas não personalizados (não customizados)"; `Código indicador da operação`; `Descrição do Serviço/Fornecimento *` "Texto descrição".

Na etapa “Valores”, preencher algum valor no campo “Valor do serviço prestado”, no campo “Regime Especial de Tributação” deixar como “Nenhum”, selecionar “Não” nos campos “A exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa?”, “Há retenção do ISSQN pelo Tomador ou pelo Intermediário?”, “Este serviço prestado está amparado por algum benefício municipal?” e “Será aplicado algum tipo de Dedução/Redução à base de cálculo do ISSQN?”.

21


<!-- página 22 -->

<!-- figura 9bcd97d86dda -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Tela: Emissor, passo Valores
>
> **Valores do fornecimento/serviço prestado:** `Valor da operação/serviço prestado *` R$ 4.500,00; `Valor recebido pelo intermediário`; `Desconto incondicionado`; `Desconto condicionado`.
>
> Aviso: "As informações de Tributação Municipal abaixo, exceto retenção, não podem ser alteradas pois o tributo (ISSQN) será apurado pelo Simples Nacional. Para alguns serviços, dedução/redução pode ser alterada. Confira as regras do sistema."
>
> **Tributação municipal:** `Tributação do ISSQN sobre o serviço prestado` Operação Tributável; `Regime Especial de Tributação *` Nenhum. Perguntas (todas com Não marcado / Sim):
> - "A exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa? *"
> - "Há retenção do ISSQN pelo Tomador ou pelo Intermediário? *"
> - "Este serviço prestado está amparado por algum benefício municipal? *"
> - "Será aplicado algum tipo de Dedução/Redução à base de cálculo do ISSQN? *"
>
> `Alíquota` 5,00 %; `BC ISSQN` R$ 4.500,00; `Valor ISSQN` R$ 225,00.

Ainda na etapa “Valores”, selecionar “Nenhum” e “PIS/COFINS/CSLL Não Retidos” nos campos “Situação Tributária do PIS/COFINS” e “Tipo de retenção do PIS/COFINS/CSLL”, respectivamente. No campo “Valor Aproximado dos Tributos”, selecionar “Configurar os valores percentuais correspondentes” e preencher algum valor nos campos “Federal”, “Estadual” e “Municipal”. Os demais campos, deixar em branco, e clicar em “Avançar”.

<!-- figura 85c7573c2caf -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Tela: Emissor, passo Valores (tributação federal, IBS/CBS e tributos aproximados)
>
> - Tributação federal: `Situação Tributária do PIS/COFINS *` "00 - Nenhum"; `Tipo de retenção do PIS/COFINS/CSLL *` "PIS/COFINS/CSLL Não Retidos"; `IRRF`, `Contribuições Sociais - Retidas` (desabilitado), `Contribuição Previdenciária - Retida` (R$).
> - IBS/CBS: aviso "Selecione os códigos de Situação e Classificação Tributária apropriados para o IBS/CBS."; `Código de Situação Tributária`, `Código de Classificação Tributária` (desabilitados). Aviso "Documentos referenciados nos casos de reembolso, repasse e ressarcimento que serão considerados na base de cálculo do IBS/CBS. Podem ser informados os seguintes documentos: NFS-e, NF-e, CT-e, Outros Documentos Fiscais e Outros Documentos."; botão Incluir Documento.
> - Valor aproximado dos tributos: "Preencher os valores monetários em cada NFS-e emitida" / "Configurar os valores percentuais correspondentes" (marcado); `Federal *` 0,01 %, `Estadual *` 0,01 %, `Municipal *` 0,01 %.

Na etapa “Emitir NFS-e”, verificar o resumo da nota e, estando tudo ok, clicar no botão “Emitir NFS-e” na parte inferior da página.

Dentro de alguns segundos, a NFS-e emitida será incluída na etapa de Pré-Apuração do MAN (o

22


<!-- página 23 -->

acesso às telas do MAN será explicado mais adiante), com o tipo de pré-apuração “ISSQN calculado em NFS-e – Próprio”, competência “08/2025”, e “ISSQN Pré-Apurado” de “R$ 225,00”.

A nota de exemplo em questão foi emitida com data de competência ajustada para “01/08/2025” e valor do serviço prestado de “R$ 4.500,00”. O serviço com código de tributação nacional “01.01.01 - Análise e desenvolvimento de sistemas” está configurado com alíquota de “5%” de ISSQN no convênio do município escolhido. O ISSQN pré-apurado então será o cálculo de 5% de R$ 4.500,00, totalizando R$ 225,00.

<!-- figura 3b73f9ac8087 -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Tela: MAN, Pré-Apuração com a linha da nota emitida destacada
>
> Passos: Pré-Apuração (atual), Apuração, Arrecadação. Filtros: `Identificador Pré-Apuração`, `Competência - De` 01-2025, `Competência - Até` 09-2025, `Valor da Pré-Apuração` (R$ 0,00 a Máximo), `Município de Incidência` Todos, `Tipo de Pré-Apuração` Todas, `Situação da Pré-Apuração`: Não Apurada (marcada), Apurada; Filtrar, Limpar.
>
> Créditos Disponíveis R$ 5.427,50 (cada linha com campo de crédito 0,00). Identificadores: dado de exemplo (mostrado o final).
>
> | Tipo de Pré-Apuração | Competência | Identificador (final) | Total ISSQN - BC Orig. | Total ISSQN - BC Red. | ISSQN Pré-Apurado |
> |---|---|---|---|---|---|
> | ISSQN calculado em NFS-e - Retido | 09/2025 | …202509020000004 | R$ 375,00 | R$ 375,00 | R$ 375,00 |
> | ISSQN calculado em NFS-e - Próprio | 09/2025 | …202509010000003 | R$ 200,00 | R$ 200,00 | R$ 200,00 |
> | RET - Sociedade de Profissionais | 09/2025 | …202509030000002 | R$ 100,00 | R$ 100,00 | R$ 100,00 |
> | **ISSQN calculado em NFS-e - Próprio** (destacada) | 08/2025 | …202508010000001 | R$ 225,00 | R$ 225,00 | R$ 225,00 |
> | ISSQN calculado em NFS-e - Próprio | 07/2025 | …202507010000002 | R$ 1.500,00 | R$ 1.500,00 | R$ 1.500,00 |
> | ISSQN calculado em NFS-e - Próprio | 03/2025 | …202503010000001 | R$ 3.400,00 | R$ 3.400,00 | R$ 3.400,00 |
> | Auto de Infração | 01/2025 | …202501040000002 | R$ 500,00 | R$ 500,00 | R$ 500,00 |
> | ISSQN calculado em NFS-e - Próprio | 01/2025 | …202501010000001 | R$ 475,00 | R$ 475,00 | R$ 475,00 |

2.2.3 Emissão de NFS-e com Retenção de ISSQN

A seguir será feito um teste com a emissão de uma NFS-e completa com retenção do ISSQN para o Tomador/Adquirente. Para isso será utilizado um outro contribuinte com acesso ao emissor nacional, que irá emitir a nota como “Prestador/Fornecedor”, e irá informar o contribuinte de teste anteriormente utilizado como o “Tomador/Adquirente”. Dessa forma a nota seria incluída nas pré-apurações do Tomador/Adquirente na competência informada.

Fazer login no Emissor Nacional, acessar o item “Emissão completa” no menu “Emissão”.

Na etapa “Pessoas”, selecionar “Não” para “Preencher as informações IBS/CBS?”, preencher os campos obrigatórios “Data de Competência”, escolher o emitente como “Prestador/Fornecedor” e selecionar o município. No item “Tomador/Adquirente do Serviço”, selecionar “Brasil” para o campo “Onde está localizado o estabelecimento/domicílio?”, e preencher o CNPJ no campo “CPF/CNPJ” do tomador/adquirente. O “Nome/Razão Social” e dados de endereço do tomador/adquirente serão preenchidos automaticamente. Selecionar “Intermediário” como não informado e clicar em “Avançar”.

<!-- figura 9014eb71f2cb -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Tela: Emissor, Tomador/Adquirente do serviço
>
> "Onde está localizado o estabelecimento/domicílio? *": Brasil (marcado), Exterior, Tomador/Adquirente não informado. Campos: `CPF/CNPJ *`, `Indicador Municipal`, `Nome/Razão Social *` (nome fictício), `Telefone`, `E-mail`, caixa "Informar endereço" (marcada), `CEP *`, `Município`.

23


<!-- página 24 -->

Na etapa “Serviços”, preencher o “Município”, escolher o “Código de Tributação Nacional” como “01.05.01 - Licenciamento ou cessão de direito de uso de programas de computação” (que foi previamente configurado para retenções na etapa “Configurar as Retenções do ISSQN”), selecionar o “Código Complementar Municipal”, se houver, selecionar “Não” para “O serviço prestado é um caso de: imunidade, exportação de serviço ou não incidência do ISSQN?”, selecionar o “Item da NBS correspondente ao serviço/fornecimento prestado” (p. ex.: 115021000) e preencher algum texto no campo “Descrição do Serviço/Fornecimento”. Os demais campos, deixar em branco, e clicar em “Avançar”.

Na etapa “Valores”, preencher algum valor no campo “Valor do serviço prestado”, no campo “Regime Especial de Tributação” deixar como “Nenhum”, selecionar “Não” nos campos “A exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa?” e “Este serviço prestado está amparado por algum benefício municipal?” e “Será aplicado algum tipo de Dedução/Redução à base de cálculo do ISSQN?”.

No campo “Há retenção do ISSQN pelo Tomador/Adquirente ou pelo Intermediário?”, selecionar “Sim”, e escolher “Retido pelo Tomador”.

<!-- figura 6b2b4a6b27b3 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Tela: Emissor, retenção do ISSQN
>
> "Há retenção do ISSQN pelo Tomador ou pelo Intermediário? *": Não / Sim (marcado). "Informe abaixo por quem o imposto será retido *": Retido pelo Tomador (marcado; dado de exemplo) / Retido pelo Intermediário (Não informado). Botões: Editar Tomador, Incluir Intermediário.

Ainda na etapa “Valores”, selecionar “Nenhum” e “PIS/COFINS/CSLL Não Retidos” nos campos “Situação Tributária do PIS/COFINS” e “Tipo de retenção do PIS/COFINS/CSLL”, respectivamente. No campo “Valor Aproximado dos Tributos”, selecionar “Configurar os valores percentuais correspondentes” e preencher algum valor nos campos “Federal”, “Estadual” e “Municipal”. Os demais campos, deixar em branco, e clicar em “Avançar”.

Na etapa “Emitir NFS-e”, verificar o resumo da nota e, estando tudo ok, clicar no botão “Emitir NFS-e” na parte inferior da página.

Dentro de alguns segundos, a NFS-e emitida será incluída na etapa de Pré-Apuração do MAN, com o tipo de pré-apuração “ISSQN calculado em NFS-e – Retido”, competência “08/2025”, e “ISSQN Pré-Apurado” de “R$ 400,00”.

A nota de exemplo em questão foi emitida com data de competência ajustada para “01/08/2025” e valor do serviço prestado de “R$ 8.000,00”. O serviço com código de tributação nacional “01.05.01 - Licenciamento ou cessão de direito de uso de programas de computação” está configurado com alíquota de “5%” de ISSQN no convênio do município escolhido. O ISSQN pré-apurado então será o cálculo de 5% de R$ 8.000,00, totalizando R$ 400,00.

<!-- figura 21a161d02810 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Tela: MAN, Pré-Apuração com o ISSQN retido destacado
>
> Mesma tela de Pré-Apuração (competência 01-2025 a 09-2025, Não Apurada; Créditos Disponíveis R$ 5.427,50). Linhas: 09/2025 Retido R$ 375,00; 09/2025 Próprio R$ 200,00; 09/2025 RET - Sociedade de Profissionais R$ 100,00; **destacada:** ISSQN calculado em NFS-e - Retido, 08/2025, identificador (final) …202508020000002, BC Orig. R$ 400,00, BC Red. R$ 400,00, Pré-Apurado R$ 400,00.

24


<!-- página 25 -->

2.2.4 Emissão de NFS-e com Regime Especial de Tributação

A seguir será feito um teste com a emissão de uma NFS-e completa como prestador/fornecedor, no entanto utilizando um regime especial de tributação, previamente configurado nos parâmetros do convênio, para o cálculo do ISSQN. Acessar o item “Emissão completa” no menu “Emissão”.

Na etapa “Pessoas”, selecionar “Não” para “Preencher as informações IBS/CBS?”, preencher os campos obrigatórios “Data de Competência”, escolher o emitente como “Prestador/Fornecedor”, selecionar o município, selecionar “Tomador/Adquirente” e “Intermediário” como não informados e clicar em “Avançar”.

Na etapa “Serviços”, preencher o “Município”, escolher o “Código de Tributação Nacional” como “01.06.01 - Assessoria e consultoria em informática” (que foi previamente configurado para utilizar regime especial de tributação do tipo “Sociedade de Profissionais” na etapa “Configurar os Regimes Especiais de Tributação”), selecionar o “Código Complementar Municipal”, se houver, selecionar “Não” para “O serviço prestado é um caso de: imunidade, exportação de serviço ou não incidência do ISSQN?”, e preencher algum texto no campo “Descrição do Serviço/Fornecimento”. Os demais campos, deixar em branco, e clicar em “Avançar”.

Na etapa “Valores”, preencher algum valor no campo “Valor do serviço prestado”, no campo “Regime Especial de Tributação” escolher “Sociedade de Profissionais”. Selecionar “Não” nos campos “A exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa?”, “Há retenção do ISSQN pelo Tomador ou pelo Intermediário?”, “Este serviço prestado está amparado por algum benefício municipal?” e “Será aplicado algum tipo de Dedução/Redução à base de cálculo do ISSQN?”.

Ainda na etapa “Valores”, selecionar “Nenhum” e “PIS/COFINS/CSLL Não Retidos” nos campos “Situação Tributária do PIS/COFINS” e “Tipo de retenção do PIS/COFINS/CSLL”, respectivamente. No campo “Valor Aproximado dos Tributos”, selecionar “Configurar os valores percentuais correspondentes” e preencher algum valor nos campos “Federal”, “Estadual” e “Municipal”. Os demais campos, deixar em branco, e clicar em “Avançar”.

Na etapa “Emitir NFS-e”, verificar o resumo da nota e, estando tudo ok, clicar no botão “Emitir NFS-e” na parte inferior da página

Dentro de alguns segundos, a NFS-e emitida será incluída na etapa de Pré-Apuração do MAN, com o tipo de pré-apuração “RET – Sociedade de Profissionais”, competência “08/2025”, e “ISSQN Pré-Apurado” de “R$ 0,00”.

A nota de exemplo em questão foi emitida com data de competência ajustada para “01/08/2025” e valor do serviço prestado de “R$ 9.000,00”. O serviço com código de tributação nacional “01.06.01 - Assessoria e consultoria em informática” foi configurado para permitir o uso de regime especial de tributação do tipo “Sociedade de Profissionais” no convênio do município escolhido, e este regime especial foi selecionado durante a emissão da nota, na etapa “Valores”.

O ISSQN pré-apurado inicialmente para notas emitidas com regime especial de tributação é de R$ 0,00, pois é necessário posteriormente criar um débito que será vinculado às notas dessa competência e regime especial de tributação específico para o contribuinte em questão.

25


<!-- página 26 -->

<!-- figura d04d5e817f8c -->

> **[Figura, página 26, descrita em texto a partir da imagem]**
>
> Tela: MAN, Pré-Apuração com RET zerado destacado
>
> Mesma tela de Pré-Apuração. Linhas: 09/2025 Retido R$ 375,00; 09/2025 Próprio R$ 200,00; 09/2025 RET R$ 100,00; **destacada:** RET - Sociedade de Profissionais, 08/2025, identificador (final) …202508030000003, BC Orig. R$ 0,00, BC Red. R$ 0,00, Pré-Apurado R$ 0,00.

O débito criado no Painel de Créditos e Débitos, através do Painel Municipal, pelo gestor do convênio do município escolhido, para esse contribuinte específico, deve ser gerado utilizando a mesma competência e mesmo tipo de regime especial da pré-apuração em questão. O valor informado para este débito, será então o valor do ISSQN vinculado na pré-apuração. Verificar como fazer a geração do débito na etapa anterior com o título “Inclusão de Débito”.

Após a inclusão de um débito no valor de R$ 200,00, competência “08-2025” e tipo de regime especial de tributação “Sociedade de Profissionais”, para o contribuinte, conforme imagem abaixo, a pré-apuração selecionada será exibida na lista de pré-apurações com o valor de “ISSQN Pré-Apurado”, atualizado então para o valor de R$ 200,00.

<!-- figura ff289a98c18c -->

> **[Figura, página 26, descrita em texto a partir da imagem]**
>
> Tela: Novo Débito (regime especial)
>
> `Inserir novo`: Débito (marcado); `Tipo de débito *` Regime especial de tributação; `Regime especial de tributação *` Sociedade de Profissionais; `CNPJ / CPF *` (dado de exemplo); `Nome / Razão Social *` (nome fictício); `Valor *` R$ 200,00; `Competência *` 08-2025; `Identificador do Crédito`; `Identificador de RET *` 12345678909; `Informações complementares`. Botões: Inserir, Cancelar.

26


<!-- página 27 -->

<!-- figura 1b6405a5f2a7 -->

> **[Figura, página 27, descrita em texto a partir da imagem]**
>
> Tela: MAN, Pré-Apuração com o RET de R$ 200,00 destacado
>
> Mesma tela de Pré-Apuração. Linha destacada: RET - Sociedade de Profissionais, 08/2025, identificador (final) …202508030000003, BC Orig. R$ 200,00, BC Red. R$ 200,00, Pré-Apurado R$ 200,00.

2.2.5 Pré Apuração - Lista

Para começar a utilizar o Módulo de Apuração Nacional (MAN) e ter acesso à lista de pré- apurações já existentes para o contribuinte logado, acessar o menu “Apuração Nacional” e clicar em “Pré-Apuração”.

<!-- figura 3c2c5e722feb -->

> **[Figura, página 27, descrita em texto a partir da imagem]**
>
> Tela: Menu Apuração Nacional
>
> Ícone "$" aberto, "Apuração Nacional:": **Pré-Apuração** (selecionada), Apuração, Arrecadação, Créditos/Débitos.

Será apresentada uma lista contendo as pré-apurações e alguns filtros de pesquisa, conforme imagem abaixo.

<!-- figura 0145442df6ae -->

> **[Figura, página 27, descrita em texto a partir da imagem]**
>
> Tela: MAN, Pré-Apuração
>
> Filtros: competência 01-2025 a 09-2025, Município de Incidência Todos, Tipo Todas, Não Apurada marcada; Filtrar, Limpar. Créditos Disponíveis R$ 5.427,50. Linhas visíveis: 09/2025 Retido R$ 375,00; 09/2025 Próprio R$ 200,00; 09/2025 RET - Sociedade de Profissionais R$ 100,00.

Serão exibidas na lista as pré-apurações definidas conforme os parâmetros informados pelo usuário. Pode-se, por exemplo, filtrar por “Município de Incidência”, “Tipo de Pré-Apuração”, “Competência – De”, “Competência – Até”, “Valor da Pré-Apuração”, “Identificador da Pré- Apuração”, e “Situação da Pré- Apuração”.

A lista também pode ser ordenada clicando-se nos títulos em verde das colunas, na linha abaixo

27


<!-- página 28 -->

do nome do município. No exemplo abaixo, ao clicar em “Total ISSQN – BC. Orig.” a lista foi ordenada de forma decrescente pelo valor total calculado de ISSQN pré-apurado pela base de cálculo original da NFS-e.

<!-- figura 812020302d38 -->

> **[Figura, página 28, descrita em texto a partir da imagem]**
>
> Tela: Pré-Apuração ordenada por Total ISSQN - BC Orig.
>
> A coluna "Total ISSQN - BC Orig." (ordenação) está destacada em vermelho.
>
> | Tipo de Pré-Apuração | Competência | Total ISSQN - BC Orig. | BC Red. | ISSQN Pré-Apurado |
> |---|---|---|---|---|
> | ISSQN calculado em NFS-e - Próprio | 03/2025 | R$ 3.400,00 | R$ 3.400,00 | R$ 3.400,00 |
> | ISSQN calculado em NFS-e - Próprio | 07/2025 | R$ 1.500,00 | R$ 1.500,00 | R$ 1.500,00 |
> | Auto de Infração | 01/2025 | R$ 500,00 | R$ 500,00 | R$ 500,00 |
> | ISSQN calculado em NFS-e - Próprio | 01/2025 | R$ 475,00 | R$ 475,00 | R$ 475,00 |

2.2.6 Pré Apuração – Detalhamento e Redução de Base de Cálculo

Para detalhar cada pré-apuração, mostrando as notas relacionadas, e demais informações referentes à mesma, como utilização de benefícios municipais e situação de inclusão de cada NFS-e na pré-apuração, basta clicar no link em azul na lista de pré-apurações, referente ao “Identificador da Pré- Apuração”, conforme imagem abaixo.

<!-- figura 1357b84dc9e2 -->

> **[Figura, página 28, descrita em texto a partir da imagem]**
>
> Tela: Pré-Apuração, link do identificador
>
> Colunas Tipo de Pré-Apuração, Competência, Identificador Pré-Apuração, Total ISSQN - BC Orig. Linhas de 09/2025: Retido R$ 375,00 (…202509020000004); Próprio R$ 200,00 (…202509010000003, **destacado** em vermelho); RET - Sociedade de Profissionais R$ 100,00 (…202509030000002).

No caso de pré-apurações do tipo “ISSQN calculado em NFS-e – Próprio” e “ISSQN calculado em NFS-e – Retido”, é possível a utilização de benefícios municipais de redução de base de cálculo, de forma a reduzir o ISSQN devido pelo contribuinte. Os benefícios municipais devem estar previamente cadastrados, para o convênio, município, serviço e competência em questão, conforme a etapa anterior “Configurar os Benefícios Municipais para o MAN”.

Ao detalhar pré-apurações destes 2 (dois) tipos, irá aparecer uma tela conforme abaixo:

<!-- figura bb63b8001fc7 -->

> **[Figura, página 28, descrita em texto a partir da imagem]**
>
> Tela: Detalhe da Pré-Apuração (ISSQN próprio)
>
> Cabeçalho: Identificador (final …202509010000003), Tipo "ISSQN calculado em NFS-e - Próprio", Município, Contribuinte, Competência 09/2025; botão atualizar com selo "1 nota(s) recebidas".
>
> Por serviço: Código do Serviço, Benefício Municipal (lista), Redutor de Base de Cálculo (% ou R$), BC Original \| BC Reduzida, Alíquota, ISSQN do Serviço:
> - 01.01.01.000 - Análise e desenvolvimento de sistemas: R$ 4.000,00; 5,0%; R$ 200,00. NFS-e marcada (chave: dado de exemplo), Prestador, BC R$ 4.000,00, 5,0%, ISSQN R$ 200,00.
> - 01.02.01.000 - Programação: R$ 0,00; 5,0%; R$ 0,00. NFS-e desmarcadas: Prestador, R$ 2.000,00, 5,0%, R$ 100,00; Prestador, R$ 5.000,00, 5,0%, R$ 250,00.
>
> "Total ISSQN em Pré-Apuração R$ 200,00". Botões: Salvar (desabilitado), Fechar, Limpar.

Caso haja benefícios municipais disponíveis para serem aplicados a algum dos serviços incluídos na pré-apuração, a caixa de seleção do benefício será habilitada, permitindo a sua seleção. No exemplo abaixo, para o serviço “01.01.01 - Análise e desenvolvimento de sistemas”, há disponíveis 2 (dois) benefícios municipais.

28


<!-- página 29 -->

<!-- figura 690e9ab99c2a -->

> **[Figura, página 29, descrita em texto a partir da imagem]**
>
> Tela: Pré-Apuração, escolha de benefício municipal
>
> Serviço "01.01.01.000 - Análise e desenvolvimento de sist..." com a lista `Benefício Municipal` aberta: Selecione; teste; Redução BC MAN - Percentual (20,00%). `Redutor de Base de Cálculo` (% / R$) desabilitado. NFS-e marcada (chave: dado de exemplo), BC original R$ 4.000,00. Abaixo, "01.02.01.000 - Programação."

Após escolher um benefício municipal, a caixa “Redutor de Base de Cálculo” para informar o valor de redução, à direita dos itens % e R$, ficará habilitada e funcionará de acordo com o tipo de benefício.

Caso seja um benefício municipal de redução de base de cálculo do tipo “Percentual”, o campo “%” será automaticamente selecionado, permitindo a entrada de valores percentuais, até o limite máximo que foi definido na configuração do benefício (no caso do exemplo, foi definido o limite máximo de 20,00% de redução. Qualquer valor acima disso será considerado inválido pela aplicação, exibindo uma mensagem de erro). Caso seja um benefício municipal de redução de base de cálculo do tipo “Monetário”, o campo “R$” será automaticamente selecionado, permitindo a entrada de valores monetários e funcionando da mesma forma que o tipo anterior.

<!-- figura 237e799e06a8 -->

> **[Figura, página 29, descrita em texto a partir da imagem]**
>
> Tela: Pré-Apuração, benefício selecionado
>
> `Benefício Municipal` "Redução BC MAN - Percentual (20,..."; `Redutor de Base de Cálculo`: % (marcado) / R$, campo vazio.

Ao informar um valor de “10,00%” no campo “Redutor de Base de Cálculo”, os campos “BC Original | BC Reduzida” e “ISSQN do Serviço” mostrarão os valores atualizados, de acordo com a redução de base de cálculo.

<!-- figura 28605e95bc9b -->

> **[Figura, página 29, descrita em texto a partir da imagem]**
>
> Tela: Pré-Apuração, redutor aplicado
>
> `Redutor de Base de Cálculo` 10,00 %; `BC Original | BC Reduzida` R$ 4.000,00 \| **R$ 3.600,00**; `Alíquota` 5,0%; `ISSQN do Serviço` R$ 180,00. Linha da NFS-e: BC Original R$ 4.000,00; Alíq. 5,0%; ISSQN NFS-e R$ 200,00.

29


<!-- página 30 -->

Nessa tela, também, é possível selecionar quais NFS-e serão incluídas ou excluídas na apuração, de acordo com os checkboxes (caixas de seleção) ao lado esquerdo dos campos “Chave de Acesso NFS-e”, conforme abaixo. Ao incluir e excluir notas, os valores de ISSQN da pré-apuração serão automaticamente recalculados.

<!-- figura 9fc9590b9f9a -->

> **[Figura, página 30, descrita em texto a partir da imagem]**
>
> Tela: Pré-Apuração, notas por código de serviço
>
> Coluna "Código do Serviço":
> - 01.01.01.000 - Análise e desenvolvimento de sist...: uma NFS-e marcada (chave de acesso: dado de exemplo).
> - 01.02.01.000 - Programação.: duas NFS-e desmarcadas (chaves: dado de exemplo).

Após editar os benefícios municipais dos serviços e modificar a inclusão/exclusão de NFS-e, o valor total de ISSQN da pré apuração será exibido no rodapé à direita da tela, próximo aos botões “Salvar”, “Fechar” e “Limpar”, disposto no campo “Total ISSQN em Pré-Apuração”.

Para salvar as alterações da pré-apuração, clicar em “Salvar”.

O botão “Limpar” serve para remover todos os benefícios municipais e incluir novamente todas as notas na pré-apuração, desfazendo quaisquer modificações feitas anteriormente. É necessário salvar após acionar o botão “Limpar”.

O botão “Fechar” serve para descartar as alterações e fechar a tela, mantendo o estado salvo anteriormente da pré-apuração.

<!-- figura c88455c53dae -->

> **[Figura, página 30, descrita em texto a partir da imagem]**
>
> Tela: Rodapé da Pré-Apuração
>
> "Total ISSQN em Pré-Apuração **R$ 180,00**". Botões: Salvar, Fechar, Limpar.

No caso de pré-apurações do tipo “RET – Regime Especial de Tributação”, a tela de detalhamento é bem semelhante às telas de pré-apurações do tipo “ISSQN calculado em NFS- e”, no entanto, não há opções de alteração, apenas consulta.

30


<!-- página 31 -->

A pré-apuração pode já conter o valor de ISSQN apurado, caso o débito referente ao regime especial de tributação tenha sido gerado no Painel Municipal do convênio (para o mesmo contribuinte e competência da pré-apuração).

De outra forma, a tela de detalhamento virá com o ISSQN apurado de R$ 0,00, para regimes especiais de tributação, que estejam sem o débito vinculado, e irá aparecer o texto “O débito referente à ao Regime Especial de Tributação ainda não foi incluído na Pré-Apuração”.

<!-- figura dedea739bcd5 -->

> **[Figura, página 31, descrita em texto a partir da imagem]**
>
> Tela: Detalhe da Pré-Apuração por regime especial (RET)
>
> Identificador (final …202509030000002), Município, Contribuinte, Competência 09/2025. Serviço 01.02.01.000 - Programação: Benefício (desabilitado), BC Original R$ 11.000,00, Alíquota "R.E.T.", ISSQN "-". Duas NFS-e marcadas e desabilitadas (chaves: dado de exemplo): Prestador, R$ 5.000,00, R.E.T.; Prestador, R$ 6.000,00, R.E.T.
>
> | Tipo de Apuração | Tipo de Regime Especial de Tributação | Valor |
> |---|---|---|
> | Regime Especial de Tributação | Sociedade de Profissionais | R$ 100,00 |

No caso de pré-apurações do tipo “Auto de Infração”, ou “Outros Débitos do Município”, a tela de detalhamento consta basicamente do identificador do auto de infração ou débito, do valor, e de um texto de descrição, detalhando o débito ou infração. Esta tela também não tem opções de alteração, apenas consulta, conforme imagem abaixo.

<!-- figura 0ba2cae7b38d -->

> **[Figura, página 31, descrita em texto a partir da imagem]**
>
> Tela: Detalhe da Pré-Apuração de auto de infração
>
> Identificador (final …202501040000002), Município, Contribuinte, Competência 01/2025.
>
> | Tipo de Apuração | Identificador | Valor |
> |---|---|---|
> | Auto de Infração | 61165165464 | R$ 500,00 |
>
> Descrição: "Auto de infração de R$ 500,00 devido à dsfjdsfdsfkljj[?]". "Total ISSQN em Pré-Apuração R$ 500,00". Botão Fechar.

2.2.7 Pré Apuração – Atualização de notas

Durante a fase de pré-apuração, as notas são agrupadas pelo seu tipo e competência, e pode haver casos em que mais notas sejam geradas, com data dessa mesma competência, e possuindo o mesmo tipo (NFS-e com ISSQN Retido ou Próprio).

Quando isto ocorre, caso a pré-apuração não tenha sido modificada, com adição de benefícios municipais ou com a exclusão/inclusão de notas, as novas NFS-e que forem geradas na mesma competência e com mesmo tipo são incluídas automaticamente na pré-apuração.

Caso já tenha havido alguma modificação na pré-apuração, as novas notas são acrescentadas à pré-apuração existente, no entanto, ficam desmarcadas para o cálculo do ISSQN. O usuário pode manualmente incluí-las efetivamente na pré apuração, bastando para isso utilizar os checkboxes (caixas de seleção) à esquerda da “Chave de Acesso NFS-e” ou então clicar no ícone azul ( ) que aparece no canto superior direito da tela de detalhamento, conforme imagem abaixo, onde aparece escrito em vermelho, “1 nota(s) recebidas”.

31


<!-- página 32 -->

<!-- figura ecddc45f43fb -->

> **[Figura, página 32, descrita em texto a partir da imagem]**
>
> Tela: Pré-Apuração, aviso de nota recebida
>
> Cabeçalho: Contribuinte (dado de exemplo), Competência 09/2025; botão atualizar com selo vermelho "1 nota(s) recebidas" (destacado). Serviço: BC R$ 4.000,00, 5,0%, ISSQN R$ 200,00; NFS-e marcada com BC R$ 4.000,00, 5,0%, R$ 200,00. Na lista "Chave de Acesso NFS-e / Situação Tributária": uma marcada (Prestador) e uma nova desmarcada (Prestador), esta destacada em vermelho. Chaves: dado de exemplo.

Há, ainda, outra maneira de incluir as notas que foram recentemente adicionadas na pré-apuração, com a chegada de novas notas na mesma competência. Na lista de pré-apurações há um ícone azul ( ) que fica ao lado direito da tela, com o título “Atualizar: 1 NFS-e Aguardando Inclusão”, conforme imagem abaixo.

<!-- figura 2bd84efc3af4 -->

> **[Figura, página 32, descrita em texto a partir da imagem]**
>
> Tela: Pré-Apuração, botão atualizar da linha
>
> Créditos Disponíveis R$ 5.427,50; ISSQN Pré-Apurado R$ 375,00, R$ 200,00, R$ 100,00. Destacado o ícone de atualizar da linha de R$ 200,00, com a dica "Atualizar: 1 NFS-e Aguardando inclusão".

Também é possível selecionar todas as pré-apurações, com o primeiro checkbox (caixa de seleção) à esquerda do campo “Tipo de Pré-Apuração”, e em seguida clicar no ícone azul ( ) “Atualizar Todas” no canto superior direito.

<!-- figura f39da8d3ee9f -->

> **[Figura, página 32, descrita em texto a partir da imagem]**
>
> Tela: Pré-Apuração, atualização em lote
>
> As três linhas de 09/2025 (Retido R$ 375,00; Próprio R$ 200,00; RET R$ 100,00) marcadas; o ícone de atualizar do cabeçalho está destacado em vermelho.

32


<!-- página 33 -->

Ao clicar em algum dos ícones de atualização, será exibida uma mensagem de confirmação conforme abaixo.

<!-- figura 7f06df0433d7 -->

> **[Figura, página 33, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de atualização da pré-apuração
>
> "Confirmação": "A pré-apuração (identificador …202509010000003) será atualizada, incluindo todas as NFS-e de mesmo tipo, recebidas na competência. Deseja continuar?" Botões: SIM, NÃO.

As notas que estiverem listadas na tela de detalhamento, mas não forem efetivamente incluídas, ou que tiverem sido excluídas da pré-apuração em uma determinada competência, serão colocadas em uma nova pré-apuração nessa mesma competência, quando a pré-apuração atual for concluída e gerar uma apuração.

Para os casos de pré-apurações do tipo “Regime Especial de Tributação”, as novas notas que forem geradas com o mesmo tipo de regime especial e competência, serão incluídas automaticamente na pré-apuração existente, até o momento em que ela for apurada, pois nesse caso não há opção de inclusão/exclusão de notas ou inclusão de benefícios municipais. Caso cheguem novas notas em uma competência que já tenha sido apurada, uma nova pré- apuração é gerada, nessa mesma competência.

2.2.8 Pré Apuração – Utilização de Créditos e Apuração

Ao concluir as modificações em uma pré-apuração, é possível a utilização de créditos, que o contribuinte possa ter no município em questão, para reduzir o valor do ISSQN pré-apurado, antes de passar para a próxima etapa, e gerar a apuração.

O valor de créditos disponíveis para o contribuinte em cada município é exibido na coluna “Créditos Disponíveis”, no cabeçalho da listagem de pré- apurações, conforme imagem abaixo. Esse valor também pode ser consultado no painel de créditos e débitos no Painel Municipal, referente ao convênio deste município e contribuinte específico.

<!-- figura da825fd7cfc6 -->

> **[Figura, página 33, descrita em texto a partir da imagem]**
>
> Tela: Coluna Créditos Disponíveis
>
> "Créditos Disponíveis R$ 5.427,50" destacado, entre "Total ISSQN - BC Red." (R$ 375,00; R$ 200,00; R$ 100,00) e "ISSQN Pré-Apurado" (R$ 375,00; R$ 200,00; R$ 100,00); campos de crédito em 0,00.

Para utilizar o crédito, ou parte do crédito em uma determinada pré-apuração, basta preencher a caixa onde é exibido inicialmente “R$ 0,00”, na coluna de créditos disponíveis, na mesma linha da pré-apuração ao qual se deseja utilizar o crédito.

No exemplo abaixo, foi utilizado R$ 200,00 de crédito em uma apuração com valor inicial de ISSQN de R$ 225,00, restando R$ 25,00 de ISSQN pré-apurado.

33


<!-- página 34 -->

<!-- figura 55c16612d132 -->

> **[Figura, página 34, descrita em texto a partir da imagem]**
>
> Tela: Uso de crédito na pré-apuração
>
> Linhas: R$ 400,00, crédito 0,00, Pré-Apurado R$ 400,00; **destacada:** R$ 225,00, crédito R$ 200,00, Pré-Apurado R$ 25,00; R$ 1.500,00, crédito 0,00, Pré-Apurado R$ 1.500,00.

Para concluir a pré apuração e gerar a apuração, basta clicar no ícone azul ( ) da calculadora na parte direita da lista. Nesse caso será exibida uma mensagem de confirmação conforme abaixo.

<!-- figura 39cb58830467 -->

> **[Figura, página 34, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de apuração com crédito
>
> "Confirmação": "A pré-apuração (identificador …202508010000001) com valor total de ISSQN de **R$ 225,00** será apurada, com a reserva de **R$ 200,00** em créditos. Deseja continuar?" Botões: SIM, NÃO.

Também é possível concluir mais de uma pré-apuração simultaneamente. No exemplo abaixo, foram selecionadas 2 (duas) pré-apurações, que ficam destacadas em verde, sendo que na primeira optou-se por utilizar R$ 200,00 de créditos, para o total de ISSQN de R$ 225,00; e para a segunda optou-se por utilizar R$ 1.400,00 de créditos, para o total de ISSQN de R$ 1.500,00. Para gerar as 2 (duas) apurações simultaneamente, é necessário apenas clicar no botão azul da calculadora ( ) no topo à direita da lista, conforme marcado em vermelho na imagem abaixo.

<!-- figura 2c8fc892e3d2 -->

> **[Figura, página 34, descrita em texto a partir da imagem]**
>
> Tela: Pré-Apuração, apurar várias linhas
>
> Ícone de calculadora do cabeçalho destacado. Créditos Disponíveis R$ 3.827,50.
>
> | Marcada | Tipo | Competência | BC Orig. | BC Red. | Crédito (R$) | ISSQN Pré-Apurado |
> |---|---|---|---|---|---|---|
> | não | ISSQN em NFS-e - Retido | 09/2025 | R$ 375,00 | R$ 375,00 | 0,00 | R$ 375,00 |
> | não | ISSQN em NFS-e - Próprio | 09/2025 | R$ 200,00 | R$ 200,00 | 0,00 | R$ 200,00 |
> | não | RET - Sociedade de Profissionais | 09/2025 | R$ 100,00 | R$ 100,00 | 0,00 | R$ 100,00 |
> | não | RET - Sociedade de Profissionais | 08/2025 | R$ 200,00 | R$ 200,00 | 0,00 | R$ 200,00 |
> | não | ISSQN em NFS-e - Retido | 08/2025 | R$ 400,00 | R$ 400,00 | 0,00 | R$ 400,00 |
> | sim | ISSQN em NFS-e - Próprio | 08/2025 | R$ 225,00 | R$ 225,00 | 200,00 | R$ 25,00 |
> | sim | ISSQN em NFS-e - Próprio | 07/2025 | R$ 1.500,00 | R$ 1.500,00 | 1.400,00 | R$ 100,00 |
> | não | ISSQN em NFS-e - Próprio | 03/2025 | R$ 3.400,00 | R$ 3.400,00 | 0,00 | R$ 3.400,00 |

34


<!-- página 35 -->

Ao clicar no botão “Apurar Todas”, será exibida uma mensagem de confirmação, conforme imagem abaixo.

<!-- figura 434f9a8330b3 -->

> **[Figura, página 35, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de apuração de várias pré-apurações
>
> "Confirmação": "As 2 pré-apurações com valor total de ISSQN de **R$ 1.725,00** serão apuradas, com a reserva total de **R$ 1.600,00** em créditos. Deseja continuar?" Botões: SIM, NÃO.

Clicando “Sim”, as 2 (duas) pré-apurações serão concluídas, gerando 2 (duas) novas apurações.

2.2.9 Apuração – Lista

À medida que as pré-apurações forem sendo concluídas, novas apurações passam a ser exibidas na etapa “Apuração”. Para isso, basta acessar o menu “Apuração Nacional” e clicar em “Apuração”. Ou então clicar no ícone de acesso fácil redondo ao centro, ao lado direito do ícone “Pré-Apuração”, no topo da tela de pré-apurações. Ou ainda, clicar no botão azul “Avançar” próximo ao rodapé da tela de pré-apurações. Será apresentada então uma lista contendo as apurações e alguns filtros de pesquisa, conforme imagem abaixo.

<!-- figura 9b09b76308bf -->

> **[Figura, página 35, descrita em texto a partir da imagem]**
>
> Tela: MAN, Apuração
>
> Passo "Apuração". Filtros: `Identificador Apuração`, `Competência - De/Até` 07-2025, `Valor Apurado` (R$ 0,00 a R$ 150,00), `Município de Incidência` Todos, `Tipo de Apuração` Todas, `Situação da Apuração`: Desvinculado, Vinculado, Em DAN; Filtrar, Limpar. Colunas: Tipo de Apuração, Município de Incidência, Identificador Apuração, ISSQN Apurado (R$), Competência, Data de Vencimento, Juros Multa (R$), Valor Apurado (R$). Linha: (final …250701000000100018), 150,00, 07/2025, valor 150,00. Totais: ISSQN Apurado R$ 0,00; `Data de Vencimento`; Juros e Multas R$ 0,00; Valor Apurado R$ 0,00; botão Emitir DNA.

Os filtros são bem semelhantes aos da tela das pré-apurações, sendo a única diferença os campos da “Situação da Apuração”, que pode ser “Desvinculado” (sem vinculação a um DNA - Documento Nacional de Arrecadação), “Vinculado” (vinculado a um DNA, no entanto sem arrecadação) ou “Em DAN” (vinculado a um DNA já arrecadado e escriturado em uma Declaração de Arrecadação Nacional). A lista de apurações também pode ser reordenada, bastando para isso clicar nos títulos das colunas, da mesma forma que a lista de pré-apurações.

2.2.10 Apuração – Detalhamento

As telas de detalhamento das apurações são bem semelhantes às telas de detalhamento das pré-apurações, no entanto, sem a opção de edição, ou modificação de benefícios municipais ou inclusão/exclusão de notas.

35


<!-- página 36 -->

A tela é apenas de consulta, apresentando todas as alterações realizadas na pré-apuração, como os benefícios municipais aplicados, além de constar também os valores de créditos utilizados ao concluir a pré-apuração. Um resumo dos valores aparecerá no rodapé da página, conforme imagem abaixo.

<!-- figura da41598d3d46 -->

> **[Figura, página 36, descrita em texto a partir da imagem]**
>
> Tela: Rodapé de totais da apuração
>
> "Total ISSQN Apurado **R$ 200,00** \| Créditos Utilizados **R$ 50,00** \| Total Juros e Multas **R$ 0,00** \| Total Valor Apurado **R$ 150,00**". Botão Fechar.

Caso a apuração já tenha sido incluída em um documento de arrecadação, e tenham sido gerados valores de Juros e Multas, estes valores também serão exibidos nas informações de valores do rodapé.

2.2.11 Apuração – Cálculo de Juros/Multa e Emissão

Para gerar o documento de arrecadação para recolhimento em atraso é necessário basicamente que sejam calculados os valores de juros e multa de cada apuração (com base em sua data de competência e valor de ISSQN apurado), e, conforme necessidade, concluir as apurações separadamente ou agrupá-las em um único documento de arrecadação.

No exemplo abaixo, iremos calcular os juros e multa de uma apuração com valor de ISSQN apurado de R$ 150,00 e competência 07-2025 (com 2 meses de atraso). Para isso, primeiro é necessário clicar no checkbox (caixa de seleção) à esquerda na lista, selecionando a apuração. A apuração ficará destacada em verde e o valor de R$ 150,00 irá aparecer no campo abaixo “Total ISSQN Apurado”, conforme imagem. Os valores de juros e multa e valor total apurado continuam ainda apresentando o valor R$ 0,00.

<!-- figura c9fbb4b843c0 -->

> **[Figura, página 36, descrita em texto a partir da imagem]**
>
> Tela: Apuração, linha selecionada
>
> | Marcada | Tipo de Apuração | Identificador (final) | ISSQN Apurado | Competência | Valor Apurado |
> |---|---|---|---|---|---|
> | não | ISSQN calculado em NFS-e - Retido | …250902000000400014 | R$ 250,00 | 09/2025 | R$ 250,00 |
> | sim | ISSQN calculado em NFS-e - Próprio | …250701000000100018 | R$ 150,00 | 07/2025 | R$ 150,00 |
>
> Totais: ISSQN Apurado R$ 150,00; Data de Vencimento (vazia); Juros e Multas R$ 0,00; Valor Apurado R$ 0,00; botão Emitir.

Em seguida, é necessário clicar no botão de data, quando um calendário será exibido, para que o contribuinte selecione o dia de vencimento da guia de arrecadação.

<!-- figura 7bd7163fa9ad -->

> **[Figura, página 36, descrita em texto a partir da imagem]**
>
> Tela: Apuração, escolha da data de vencimento
>
> `Situação da Apuração`: Sem DNA (marcada); calendário aberto em Setembro 2025 (ícone de calendário destacado; dia 30 marcado). Linhas R$ 250,00 e R$ 150,00 (selecionada); total ISSQN R$ 150,00, juros R$ 0,00, valor R$ 0,00; botão Emitir.

36


<!-- página 37 -->

Supondo que seja escolhido o dia “30/09/2025” no calendário. Nesse momento é realizado um cálculo automático do valor dos juros e multa da apuração selecionada e os respectivos campos serão atualizados e exibidos em vermelho para os juros e multa e em verde para o valor total apurado, conforme imagem a seguir.

<!-- figura 75698102a869 -->

> **[Figura, página 37, descrita em texto a partir da imagem]**
>
> Tela: Apuração com juros e multa calculados
>
> Linhas: R$ 250,00, 09/2025, valor R$ 250,00 (não marcada); R$ 150,00, 07/2025, vencimento 30/09/2025, juros e multa R$ 26,25, valor R$ 176,25 (marcada). Totais: ISSQN R$ 150,00; vencimento 30/09/2025; juros e multas R$ 26,25; valor R$ 176,25; botão Emitir.

É possível também selecionar mais de uma apuração, clicando nos checkboxes (caixas de seleção) à esquerda dos campos “Tipo de Apuração”. Ao selecionar/alterar a data, ou incluir/excluir apurações, clicando nos checkboxes, os valores de juros e multa são recalculados.

<!-- figura 0256700b2e51 -->

> **[Figura, página 37, descrita em texto a partir da imagem]**
>
> Tela: Apuração com duas linhas selecionadas
>
> | Tipo | ISSQN Apurado | Competência | Data Venc. | Juros Multa | Valor Apurado |
> |---|---|---|---|---|---|
> | ISSQN calculado em NFS-e - Retido | R$ 250,00 | 09/2025 | 30/09/2025 | - | R$ 250,00 |
> | ISSQN calculado em NFS-e - Próprio | R$ 150,00 | 07/2025 | 30/09/2025 | R$ 26,25 | R$ 176,25 |
>
> Totais: R$ 400,00; vencimento 30/09/2025; juros e multas R$ 26,25; valor R$ 426,25; botão Emitir.

Estando tudo ok, basta clicar no botão azul “Emitir DNA”, para gerar o documento de arrecadação com a data de vencimento escolhida.

<!-- figura 68f8c65863f2 -->

> **[Figura, página 37, descrita em texto a partir da imagem]**
>
> Tela: Botão Emitir da apuração
>
> Linhas: R$ 250,00 (09/2025, 30/09/2025, -, R$ 250,00) e R$ 150,00 (07/2025, 30/09/2025, R$ 26,25, R$ 176,25). Totais: ISSQN R$ 400,00; vencimento 30/09/2025; juros R$ 26,25; valor R$ 426,25. Botão **Emitir** destacado.

Uma mensagem de confirmação será exibida e, ao clicar “Sim”, um documento de arrecadação será então gerado, contendo todas as apurações selecionadas.

<!-- figura 9b9a24d8ff62 -->

> **[Figura, página 37, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de geração do DNA
>
> "Confirmação": "O Documento Nacional de Arrecadação, com valor total de ISSQN de **R$ 426,25** e data de vencimento em **30/09/2025** será gerado. Deseja continuar?" Botões: SIM, NÃO.

37


<!-- página 38 -->

2.2.12 Apuração – Exclusão de Apuração

Há a possibilidade de se excluir as apurações, antes que estas tenham sido concluídas com a geração do documento de arrecadação, de forma que retornem para a tela de pré-apurações.

Dessa forma, é possível efetuar alterações na pré-apuração, como a inclusão/exclusão de notas, aplicação de benefícios municipais ou alteração no valor de créditos utilizados para redução do ISSQN apurado. Para isso, basta clicar no ícone vermelho ( ) “Excluir Apuração”.

<!-- figura 8e8a298bc974 -->

> **[Figura, página 38, descrita em texto a partir da imagem]**
>
> Tela: Excluir apuração
>
> Linhas: R$ 50,00, 08/2025, valor R$ 50,00; R$ 150,00, 08/2025, valor R$ 150,00. O ícone "X" (excluir) da segunda está destacado; ao lado, ícone de histórico.

Uma mensagem de confirmação é apresentada. Clicando em “Sim”, a apuração é excluída e os itens incluídos na apuração existente retornam a uma pré-apuração, na etapa anterior. Os créditos que foram utilizados na pré-apuração, e que haviam sido reservados para pagamento do ISSQN, são liberados e voltam também para o valor acumulado de créditos do contribuinte naquele município.

<!-- figura a9cd8aacfbe8 -->

> **[Figura, página 38, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de exclusão de apuração
>
> "Confirmação": "A apuração (identificador …202508030000000300011), com valor total de ISSQN de **R$ 150,00** e data de competência em **08/2025** será excluída. Deseja continuar?" Botões: SIM, NÃO.

38


<!-- página 39 -->

2.2.13 Apuração – Histórico

Para visualizar o histórico do passo a passo de uma apuração, desde a sua geração, emissão do documento de arrecadação, data de vencimento e situação atual, basta clicar no botão “Histórico”, ao lado direito do botão “Excluir Apuração”. Será mostrada uma tela contendo as datas dos eventos em ordem decrescente e as informações referentes a cada etapa. Caso um documento de arrecadação tenha sido gerado, e contenha mais de uma apuração, todas as apurações incluídas serão listadas nas informações do histórico.

<!-- figura 9cd3fd8338ee -->

> **[Figura, página 39, descrita em texto a partir da imagem]**
>
> Tela: Histórico Apuração
>
> "Apuração selecionada" (final …202502010000000200014). Linha do tempo, de cima para baixo:
>
> - 07/09/2025: SITUAÇÃO DO DOCUMENTO NACIONAL DE ARRECADAÇÃO - **VENCIDO**.
> - 03/09/2025: VENCIMENTO DO DOCUMENTO NACIONAL DE ARRECADAÇÃO. "O prazo para pagamento do Documento Nacional de Arrecadação 7012524770606664 venceu no dia 03/09/2025."
> - 03/09/2025: DATA DE VENCIMENTO DO DOCUMENTO NACIONAL DE ARRECADAÇÃO.
> - 04/09/2025: EMISSÃO DO DOCUMENTO NACIONAL DE ARRECADAÇÃO. "O Documento Nacional de Arrecadação 7012524770606664, com data de vencimento em 03/09/2025 foi emitido no dia 04/09/2025 às 16:45, com valor total do documento de R$ 506,96 incluindo todas as apurações selecionadas: (apuração): R$ 506,96 (juros e multa R$ 106,96)".
> - 11/07/2025: APURAÇÃO GERADA COM O VALOR DE **R$ 400,00**. "A apuração foi gerada no dia 11/07/2025 às 13:33 com utilização de R$ 152,50 em créditos, para a competência 02/2025." Rodapé: "Data registro: 11/07/25 13:33 \| Responsável Tributário: (dado de exemplo)".
>
> Botão Fechar.

2.2.14 Arrecadação – Lista

À medida que as apurações forem sendo concluídas, os documentos de arrecadação serão exibidos na etapa “Arrecadação”. Para isso basta acessar o menu “Apuração Nacional” e clicar em “Arrecadação”. Ou então clicar no ícone de acesso fácil redondo à direita, ao lado do ícone “Apuração”, no topo da tela de apurações. Ou ainda, clicar no botão azul “Avançar” próximo ao rodapé da tela de apurações. Será apresentada então uma lista contendo os documentos de arrecadação e alguns filtros de pesquisa, conforme imagem abaixo.

Os filtros são semelhantes aos da tela de apurações, tendo como diferenças os campos “Vencimento – De”, “Vencimento – Até”, e “Situação do DNA”, que podem ser “A pagar”, “Aguardando confirmação de pagamento”, “Vencido”, “Cancelado” e “Pago”. Como as apurações podem estar agrupadas, podendo haver apurações de vários tipos ou municípios juntos no mesmo documento de arrecadação, foram removidos os filtros de “Tipo de apuração” e “Município de Incidência”. A lista de documentos de arrecadação também pode ser reordenada, bastando para isso clicar nos títulos das colunas, da mesma forma que a lista de apurações.

39


<!-- página 40 -->

<!-- figura daff525209ed -->

> **[Figura, página 40, descrita em texto a partir da imagem]**
>
> Tela: MAN, Arrecadação
>
> Passo "Arrecadação". Filtros: `Identificador DNA`, `Vencimento - De` 06-2025, `Vencimento - Até` 09-2025, `Valor DNA` (R$ 0,00 a Máximo); Situação do DNA (todas marcadas): A pagar, Aguardando confirmação de pagamento, Vencido, Cancelado, Pago; Filtrar, Limpar. Ações por linha: imprimir, atualizar, cancelar, histórico, pagar ($).
>
> | Identificador DNA | Data de Emissão | Data de Vencimento | Valor DNA | Situação do DNA | Data de Pagamento |
> |---|---|---|---|---|---|
> | 7012519802508194 | 17/07/2025 - 15:58 | 15/06/2025 | R$ 1.732,11 | Cancelado | - |
> | 7012519902510093 | 18/07/2025 - 16:24 | 31/07/2025 | R$ 1.802,79 | Vencido | - |
> | 7012524770606664 | 04/09/2025 - 16:45 | 03/09/2025 | R$ 506,96 | Cancelado | - |
> | 7012525070608174 | 07/09/2025 - 00:56 | 06/09/2025 | R$ 426,74 | Aguardando confirmação de pagamento | - |
> | 7012525070608239 | 07/09/2025 - 01:43 | 30/09/2025 | R$ 506,96 | Pago | 07/09/2025 |
> | 7012524770606656 | 04/09/2025 - 16:44 | 30/09/2025 | R$ 1.774,69 | A pagar | - |

2.2.15 Arrecadação – Detalhamento

Para detalhar cada documento de arrecadação, exibindo as apurações incluídas e demais informações referentes ao mesmo, como valores de juros e multas, município de incidência, tipo de cada apuração individual incluída, além de informações de histórico de reemissão do documento, basta clicar no link em azul na lista de documentos, na coluna “Identificador DNA”. Será mostrada uma tela conforme imagem abaixo.

<!-- figura 245eaa599784 -->

> **[Figura, página 40, descrita em texto a partir da imagem]**
>
> Tela: Detalhe do DNA 7012525070608190
>
> DNA 7012525070608190; Situação "A pagar"; Data de emissão 07/09/2025 - 12:09; Data de vencimento 08/09/2025; Valor total R$ 415,85.
>
> | Tipo de Apuração | Mun. Incidência | Identificador (final) | Contribuinte | ISSQN Apurado | Competência | Data Venc. | Juros e Multa | Valor Apurado |
> |---|---|---|---|---|---|---|---|---|
> | ISSQN calculado em NFS-e - Retido |  | …000400014 | (dado de exemplo) | R$ 250,00 | 09/2025 | 08/09/2025 | - | R$ 250,00 |
> | ISSQN calculado em NFS-e - Próprio |  | …000100018 | (dado de exemplo) | R$ 150,00 | 07/2025 | 08/09/2025 | R$ 15,85 | R$ 165,85 |

Caso o documento de arrecadação tenha sido reemitido uma ou mais vezes, os históricos de juros e multa calculados anteriormente serão mostrados na parte inferior da tela, replicando as informações das apurações, mas apresentando os valores antigos.

<!-- figura f9f0d2fd685f -->

> **[Figura, página 40, descrita em texto a partir da imagem]**
>
> Tela: Detalhe do DNA com histórico do documento anterior
>
> DNA 7012525070608190, A pagar, emissão 07/09/2025 - 12:09, vencimento 08/09/2025, total R$ 415,85. Linhas: Retido R$ 250,00 (09/2025, 08/09/2025, -, R$ 250,00); Próprio R$ 150,00 (07/2025, 08/09/2025, R$ 15,85, R$ 165,85).
>
> Destacado em vermelho "Histórico Documento 1 (07/09/2025 00:56:31 - DNA 7012525070608174 - Valor Total Apurado: R$ 426,74)": Retido R$ 250,00 (09/2025, 30/09/2025, -, R$ 250,00); Próprio R$ 150,00 (07/2025, 30/09/2025, R$ 26,25, R$ 176,25).
>
> "Valor Total ISSQN R$ 415,85". Botão Fechar.

40


<!-- página 41 -->

<!-- figura 8fc74d836810 -->

> **[Figura, página 41, descrita em texto a partir da imagem]**
>
> Tela: Nova data de vencimento e valor do DNA
>
> Destacado: Data de vencimento 08/09/2025; Valor total R$ 415,85; linhas R$ 250,00 (09/2025, 08/09/2025, -, R$ 250,00) e R$ 150,00 (07/2025, 08/09/2025, R$ 15,85, R$ 165,85). Abaixo (histórico): R$ 250,00 (09/2025, 30/09/2025, -, R$ 250,00) e R$ 150,00 (07/2025, 30/09/2025, R$ 26,25, R$ 176,25).

Neste exemplo, é possível verificar que, devido à alteração na data de vencimento, ocorreu um novo cálculo de juros e multa, apresentando também o registro de histórico com o cálculo anterior, na parte inferior da tela.

2.2.16 Arrecadação – Impressão

Para documentos de arrecadação que estejam com o status “A pagar”, fica habilitada a função de impressão do documento. Para isso basta clicar no ícone de impressora à direita na listagem de documentos, ao lado das demais ações. Ao clicar no ícone, uma janela para visualização, impressão e/ou download do documento em PDF será mostrada.

<!-- figura f83b52ceccea -->

> **[Figura, página 41, descrita em texto a partir da imagem]**
>
> Tela: Lista de DNA, botão imprimir
>
> | Valor DNA | Situação do DNA | Data de Pagamento |
> |---|---|---|
> | R$ 1.732,11 | Cancelado | - |
> | R$ 1.802,79 | Vencido | - |
> | R$ 506,96 | Cancelado | - |
> | R$ 1.774,69 | Aguardando confirmação de pagamento | - |
> | R$ 415,85 | A pagar | - |
> | R$ 506,96 | Pago | 07/09/2025 |
>
> Ícone de impressora da linha "A pagar" destacado.

<!-- figura 3cb452a75657 -->

> **[Figura, página 41, descrita em texto a partir da imagem]**
>
> Modelo: Documento Nacional de Arrecadação (DNA) em visualização
>
> Janela "Documento Nacional de Arrecadação": DNA 7012525070608190; Situação A pagar; Data de emissão 07/09/2025 - 12:09; Data de vencimento 08/09/2025; Valor total R$ 415,85. Visualizador de PDF (página 1 de 1) e botões Baixar, Fechar.
>
> Documento (parte visível), de cima para baixo:
> 1. Logotipo Simples Nacional; título "Documento de Arrecadação do Simples Nacional"; logotipo NFS-e.
> 2. `CNPJ` (dado de exemplo); `Razão Social` (nome fictício).
> 3. `Período de Apuração` "Diversos"; `Data de Vencimento` (vazio); `Número do Documento` 07.01.25250.7060819-0; quadro verde "Pagar este documento até" 08/09/2025.
> 4. `Observações`: "TEXTO FIXO OBS 1", "TEXTO FIXO OBS 2", "TEXTO FIXO OBS 3"; quadro verde "Valor Total do Documento" 415,85.

41


<!-- página 42 -->

2.2.17 Arrecadação – Reemissão

Para documentos de arrecadação que estejam com o status “Aguardando confirmação de pagamento”, fica habilitada a função de reemissão do documento. Para isso basta clicar no ícone “Reemitir” ( ) à direita na listagem de documentos, ao lado das demais ações. Ao clicar no ícone, uma janela para reemissão do documento será mostrada, solicitando o preenchimento de uma nova data de vencimento.

<!-- figura cf6024f9c360 -->

> **[Figura, página 42, descrita em texto a partir da imagem]**
>
> Tela: DNA aguardando pagamento
>
> "Documento Nacional de Arrecadação": DNA 7012525070608301; Situação "Aguardando confirmação de pagamento"; emissão 07/09/2025 - 17:58; vencimento 06/09/2025; total R$ 101,65. Linha: ISSQN calculado em NFS-e - Retido; R$ 100,00; 08/2025; 06/09/2025; juros e multa R$ 1,65; valor R$ 101,65. Totais: R$ 100,00; data de vencimento 06/09/2025 (editável); R$ 1,65; R$ 101,65.

Este status ocorre por um prazo de 2 (dois) dias após a data de vencimento do documento de arrecadação para aguardar a compensação do banco e outras operações financeiras que possam atrasar a chegada da notificação de que o pagamento foi realmente efetuado. Caso por algum motivo o pagamento ainda não tenha sido feito, há então a opção de reemitir o documento, de forma que o mesmo conjunto de apurações incluídas originalmente no documento seja mantido, trocando apenas a data de vencimento, e com um novo cálculo de juros e multa. Se após esses 2 (dois) dias não chegar a notificação de confirmação do pagamento, o status do documento é alterado então para “Vencido”.

Para reemitir o documento nesta tela de detalhamento e reemissão, basta clicar no botão do calendário, para escolher então uma nova data de vencimento. Esta tela tem o funcionamento bem semelhante à tela de emissão original das apurações. Após escolher a data, será feito um cálculo automático dos novos valores de juros e multas e, após isso, basta clicar no botão azul “Reemitir DNA”, no rodapé da página.

<!-- figura 0001e256daa0 -->

> **[Figura, página 42, descrita em texto a partir da imagem]**
>
> Tela: Escolha de novo vencimento do DNA
>
> Calendário Setembro 2025 aberto (dia 30 marcado); ícone de calendário destacado; campo 06/09/2025; ISSQN R$ 100,00; juros e multa R$ 1,65; valor R$ 101,65.

Ao clicar no botão “Reemitir DNA”, será exibida então uma mensagem de confirmação, conforme imagem abaixo. Ao clicar “Sim”, um novo documento de arrecadação será reemitido, cancelando o documento com os valores originais.

42


<!-- página 43 -->

<!-- figura 56a5809ea231 -->

> **[Figura, página 43, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de novo DNA
>
> "Confirmação": "Um novo Documento Nacional de Arrecadação, com valor total de ISSQN de **R$ 106,60** e data de vencimento em **30/09/2025** será emitido, cancelando o documento atual **7012525070608301** com valor de **R$ 101,65** e data de vencimento em **06/09/2025**. Deseja continuar?" Botões: SIM, NÃO.

Após a reemissão, ao abrir novamente a janela de detalhamento do documento de arrecadação, o documento atual será exibido na parte superior da tela, e o documento original com os valores e data de vencimento anteriores será exibido na parte inferior como “Histórico Documento 1”. Caso haja nova reemissão posteriormente, irá constar uma sequência com os documentos emitidos e cancelados, por exemplo “Histórico Documento 1”, “Histórico Documento 2”, etc.

<!-- figura 62bcf1641339 -->

> **[Figura, página 43, descrita em texto a partir da imagem]**
>
> Tela: Novo DNA com histórico
>
> DNA 7012525070608255; A pagar; emissão 07/09/2025 - 18:16; vencimento 30/09/2025; total R$ 106,60. Linha: Retido, R$ 100,00, 08/2025, 30/09/2025, juros e multa R$ 6,60, valor R$ 106,60. "Histórico Documento 1" (destacado; 07/09/2025 17:58:50 - DNA 7012525070608301 - Valor Total Apurado: R$ 101,65): R$ 100,00, 08/2025, 06/09/2025, R$ 1,65, R$ 101,65.

2.2.18 Arrecadação – Cancelamento

Para documentos de arrecadação que estejam com o status “Vencido”, fica habilitada a função de cancelamento do documento. Para isso basta clicar no ícone “Cancelar Documento” () à direita na listagem de documentos, ao lado das demais ações.

Ao clicar no ícone de cancelamento, será mostrada então uma mensagem de confirmação, conforme imagem abaixo. Ao clicar “Sim”, o documento de arrecadação terá seu status modificado para “Cancelado”, liberando as apurações que nele estiverem contidas, retornando-as à etapa anterior “Apuração”, para que possam ser selecionadas novamente, e gerar novas guias de arrecadação. O documento cancelado continuará constando na etapa “Arrecadação”, para histórico, porém com o status “Cancelado”.

<!-- figura 9d130e99a3e2 -->

> **[Figura, página 43, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de cancelamento de DNA
>
> "Confirmação": "O documento de arrecadação **7012519902510093**, com valor total de ISSQN de **R$ 1.802,79** e data de vencimento em **31/07/2025** será cancelado. Deseja continuar?" Botões: SIM, NÃO.

2.2.19 Arrecadação – Histórico

O ícone de “Histórico” na tela de “Arrecadação” tem o funcionamento bastante semelhante à tela de “Apuração”. Ao clicar no mesmo, é mostrada uma tela com o passo a passo de cada documento, desde as apurações, até a emissão, pagamento, vencimento, ou cancelamento, com

43


<!-- página 44 -->

as datas dos eventos em ordem decrescente e as informações referentes a cada etapa. Caso o documento de arrecadação contenha mais de uma apuração, todas as apurações incluídas serão listadas nas informações do histórico. Por fim, se o documento de arrecadação tiver sido reemitido, apenas os eventos referentes ao documento atual, ou mais recente, será mostrado na tela de histórico, com os valores e datas de cada evento desde a apuração.

<!-- figura 097bfa45da02 -->

> **[Figura, página 44, descrita em texto a partir da imagem]**
>
> Tela: Histórico Documento Nacional de Arrecadação (pago)
>
> "Documento Nacional de Arrecadação selecionado": 7012525070608239. Linha do tempo, de cima para baixo:
>
> - 30/09/2025: DATA DE VENCIMENTO DO DOCUMENTO NACIONAL DE ARRECADAÇÃO.
> - 07/09/2025: SITUAÇÃO DO DOCUMENTO NACIONAL DE ARRECADAÇÃO - **PAGO**.
> - 06/09/2025: PAGAMENTO DO DOCUMENTO NACIONAL DE ARRECADAÇÃO. "O Documento Nacional de Arrecadação 7012525070608239 foi pago no dia 06/09/2025 às 22:43 (Número de Documento 0000000000)."
> - 07/09/2025: EMISSÃO DO DOCUMENTO NACIONAL DE ARRECADAÇÃO. "O Documento Nacional de Arrecadação 7012525070608239, com data de vencimento em 30/09/2025 foi emitido no dia 07/09/2025 às 01:43, com valor total do documento de R$ 506,96 incluindo todas as apurações selecionadas: (apuração): R$ 506,96 (juros e multa R$ 106,96)".
> - 11/07/2025: APURAÇÃO GERADA COM O VALOR DE **R$ 400,00**. "A apuração (final …202502010000000200014) foi gerada no dia [...]".
>
> Botão Fechar.

2.2.20 Arrecadação – Simulação de Pagamento

Para documentos de arrecadação que estejam com o status “A pagar” ou “Aguardando confirmação de pagamento”, fica habilitada uma função para simular o pagamento do documento, para fins de teste do sistema. Para isso basta clicar no ícone “Pagar” ($) à direita na listagem de documentos, ao lado das demais ações, conforme imagem abaixo.

<!-- figura c95fe3d19379 -->

> **[Figura, página 44, descrita em texto a partir da imagem]**
>
> Tela: Lista de DNA, botão Pagar
>
> | Valor DNA | Situação do DNA | Data de Pagamento |
> |---|---|---|
> | R$ 1.732,11 | Cancelado | - |
> | R$ 1.802,79 | Vencido | - |
> | R$ 506,96 | Cancelado | - |
> | R$ 1.774,69 | Aguardando confirmação de pagamento | - |
> | R$ 415,85 | A pagar | - |
> | R$ 106,60 | A pagar | - |
> | R$ 506,96 | Pago | 07/09/2025 |
>
> Destacado o ícone "$" (dica "Pagar") da linha de R$ 1.774,69.

Ao clicar no ícone de pagamento, será exibida então uma mensagem de confirmação. Ao clicar “Sim”, o documento de arrecadação terá seu status modificado para “Pago”, concluindo todo o processo de pré-apuração, apuração e arrecadação do ISSQN. No caso de confirmação de

44


<!-- página 45 -->

pagamento do documento de arrecadação, seja pelo ícone de simulação de pagamento, ou pelo recebimento da notificação de pagamento da guia pelo sistema, os créditos reservados pelo contribuinte para o pagamento do ISSQN serão efetivamente utilizados e os eventos de pagamento do imposto devido, referente às notas e apurações incluídas no documento de arrecadação, serão gerados.

2.2.21 Créditos e Débitos – Consulta

No emissor nacional, há também um painel de Créditos/Débitos, semelhante ao existente no Painel Municipal. No entanto, ele serve apenas para consulta dos créditos e débitos relacionados ao CPF/CNPJ do contribuinte logado, para que este possa verificar o seu saldo em cada município ao qual é contribuinte. Para acessá-lo, basta abrir o menu “Apuração Nacional” e clicar em “Créditos/Débitos”. Será mostrada uma tela conforme a imagem abaixo.

<!-- figura 8cf93fa03964 -->

> **[Figura, página 45, descrita em texto a partir da imagem]**
>
> Tela: Créditos e Débitos (visão do contribuinte)
>
> Filtros: `Município`, `Tipo de Operação`, `Valor acumulado` (R$ 0,00 a R$ 4.852,00); Filtrar, Limpar. Colunas: Município, Tipo de Operação, Valor Acumulado (R$). Linhas: Crédito R$ 6.000,00; Débito R$ 800,00 (município apagado; ícone de ver). "Total de 2 registros".

O valor total de créditos e débitos do contribuinte em cada município aparece na coluna “Valor Acumulado (R$)”. Para consultar e detalhar os créditos ou débitos existentes, clicar na ação “Detalhar” (👁). Será exibida uma tela de detalhamento referente ao crédito ou débito selecionado, conforme as imagens abaixo.

<!-- figura f7f5139a2263 -->

> **[Figura, página 45, descrita em texto a partir da imagem]**
>
> Tela: Detalhamento de crédito (contribuinte)
>
> Cabeçalho: Contribuinte (dado de exemplo), Município, Tipo de Operação Crédito, Data da Consulta 07/09/2025, Valor Disponível R$ 6.000,00. Filtros: `Identificador`, `Data início`, `Data fim`, `Registro`; Filtrar, Limpar. Identificadores: dado de exemplo.
>
> | Data do Registro | Situação | Valor do Registro | Valor Disponível |
> |---|---|---|---|
> | 07/09/2025 | Reserva | R$ 200,00 | R$ 4.852,50 |
> | 07/09/2025 | Reserva | R$ 50,00 | R$ 5.052,50 |
> | 07/09/2025 | Reserva | R$ 100,00 | R$ 5.102,50 |
> | 07/09/2025 | Reserva | R$ 175,00 | R$ 5.202,50 |
> | 06/09/2025 | Reserva | R$ 50,00 | R$ 5.377,50 |
> | 03/09/2025 | Inclusão | R$ 1.000,00 | R$ 5.427,50 |
> | 11/07/2025 | Reserva | R$ 152,50 | R$ 4.427,50 |
> | 11/07/2025 | Utilização | R$ 150,00 | - |
>
> Botão Fechar.

45


<!-- página 46 -->

<!-- figura 1a5cfa4d6f39 -->

> **[Figura, página 46, descrita em texto a partir da imagem]**
>
> Tela: Detalhamento de débito (contribuinte)
>
> Cabeçalho: Contribuinte (dado de exemplo), Município, Tipo de Operação Débito, Data da Consulta 07/09/2025, Valor total de débitos já pago R$ 0,00, Valor total de débitos a pagar R$ 800,00. Filtros: `Identificador`, `Tipo de débito`, `Competência - De` 01-2025, `Competência - Até` 09-2025, `Valor de débitos` (R$ 0,00 a R$ 500,00); Situação do débito: Pré-apurados, Apurados, Aguardando confirmação de pagamento, Pagos, Excluídos; Filtrar, Limpar. Colunas: Identificador, Tipo de Débito (ícone), Competência, Valor do Débito, Situação (quatro ícones), Ações. Linhas: 08-2025 R$ 200,00; 01-2025 R$ 500,00; 09-2025 R$ 100,00. Botão Fechar.

46
