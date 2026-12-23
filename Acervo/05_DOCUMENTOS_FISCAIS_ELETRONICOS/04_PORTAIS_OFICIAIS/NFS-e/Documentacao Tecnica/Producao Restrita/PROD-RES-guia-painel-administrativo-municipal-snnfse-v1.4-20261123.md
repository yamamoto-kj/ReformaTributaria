# PROD-RES-guia-painel-administrativo-municipal-snnfse-v1.4-20261123

> Conversão automática do PDF original `PROD-RES-guia-painel-administrativo-municipal-snnfse-v1.4-20261123.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.


<!-- página 1 -->

Sistema Nacional Nota Fiscal de

Serviço

Guia do Painel Municipal da NFS-e

Versão 1.4

Novembro 2026


<!-- página 2 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

HISTÓRICO DE VERSÕES

| Versão | Data | Alterações da Versão |
| --- | --- | --- |
| 1.1 | 23/09/2025 | Inclusão dos itens 3.10, 3.10.1 e 3.10.2 referentes a parametrização de decisões administrativas e judiciais |
| 1.2 | 01/10/2025 | Inclusão da alteração na Configuração do Convênio – Adoção Faseada |
| 1.3 | 29/09/2026 | Inclusão da possibilidade de autorização de utilização dos emissores nacionais aos Optantes do Simples Nacional |
| 1.4 | 23/11/2026 | Atualização do item 5.2.6 “Editar Retenções” com a inclusão da funcionalidade “Exceções às regras de retenções” |

Resumo do Documento

| Descrição: |  |  | Este documento é um roteiro para auxiliar os Municípios brasileiros na parametrização no Painel Municipal do sistema da Nota fiscal de Serviços Eletrônica. |
| --- | --- | --- | --- |
|  | Destinação |  | Aos gestores municipais na parametrização do Painel Municipal da NFS-e |

2


<!-- página 3 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Sumário 1. Arquitetura do Painel Administrativo Municipal NFS-e................................................. 14

1.1. Ativação do Município no Sistema Nacional NFS-e .......................................... 14

1.2. Ambientes disponíveis ..................................................................................... 14

1.3. Primeiro acesso municipal ao Sistema da NFS-e .............................................. 15

1.4. As Duas Etapas do Painel Administrativo Municipal .......................................... 17

2. Parametrização por Gestores Municipais .................................................................... 18

2.1. Consulta de Gestores Municipais ..................................................................... 19

2.2. Inclusão de Gestores Municipais ..................................................................... 20

2.3. Alteração das Informações do Gestor Municipal ............................................... 22

3. Primeira Etapa – Definição das Parametrizações e Ativação do Município ................ 25

3.1. Informações do Município .................................................................................... 29

3.2. Legislação para o ISSQN ..................................................................................... 32

3.2.1. Consultar Legislação ..................................................................................... 33

3.2.2. Incluir Legislação ....................................................................................... 33

3.3. Configuração do Convênio .............................................................................. 37

3.3.1. Ambiente de Dados Nacional (ADN NFS-e) .................................................... 39

3.3.2. Emissores Públicos Nacionais (web, mobile, API) ........................................... 39

3.4. Parametrização de Eventos ............................................................................. 40

3.4.1. Cancelamento de NFS-e ............................................................................ 41

3.4.2. Substituição de NFS-e ................................................................................... 43

3.5. Parametrização dos Serviços........................................................................... 47

3.5.1. Lista de Serviços – Conceitos e Modelagem .................................................. 47

3.5.2. Parametrização na página da web .................................................................. 52

3.5.3. Parametrização de Serviços através do Upload de um arquivo ....................... 67

3.5.4. Download da lista de serviços ........................................................................ 72

3.5.5. Listagem de Pendências ................................................................................ 74

3.6. Cadastro de Contribuintes (CNC) .................................................................... 75

3.6.1. Cadastrar um Contribuinte Local na página Web ........................................ 78

3.6.2. Upload de Arquivo de Contribuintes do Município ...................................... 82

3.6.3. Editar Informações de um Contribuinte ...................................................... 85

3


<!-- página 4 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.6.4. Visualizar Histórico de Alterações de Informações do Contribuinte ............. 86

3.6.5. Desabilitar Emissão de NFS-e .................................................................... 86

3.7. Regimes Especiais de Tributação .................................................................... 88

3.7.1. Configuração de Regimes Especiais de Tributação no painel ..................... 89

3.7.2. Vincular Contribuinte ao Regime Especial de Tributação selecionado ......... 93

3.8. Retenções do ISSQN ...................................................................................... 97

3.8.1. Configuração de Retenções ........................................................................... 98

3.8.2. Upload de Arquivo dos contribuintes vinculados às Retenções do ISSQN ..... 106

3.9. Benefícios Municipais ..................................................................................... 108

3.9.1. Vinculação individual de contribuinte ao benefício ......................................... 113

3.9.2. Upload de Arquivo de contribuintes vinculados ao Benefício Municipal .......... 113

3.10. Parametrização Decisões Administrativas / Judiciais .................................... 115

3.10.1 Encerramento de data de vigência ............................................................... 117

3.10.2. Criar nova vigência de serviço ou contribuinte ............................................ 121

4. Segunda Etapa – Alteração das Parametrizações Municipais Após Ativação ........... 127

5. Painel Municipal Principal ...................................................................................... 128

5.1. Página Inicial .................................................................................................. 128

5.2. Parametrização .............................................................................................. 128

5.2.1. Informações do Convênio ......................................................................... 130

5.2.2. Dados do Município .................................................................................. 131

5.2.3. Alterações da “Legislação para o ISSQN” ................................................. 133

5.2.4. Alterações da “Lista de Serviços” ............................................................. 136

5.2.5. Alteração Regime Especial de Tributação ................................................. 142

5.2.6. Editar Retenções do ISSQN ...................................................................... 143

5.2.7. Eventos – Cancelamento de NFS-e ........................................................... 151

5.2.8. Eventos – Substituição de NFS-e .............................................................. 151

5.3. Verificar Pendências ...................................................................................... 152

5.4. Consulta NFS-e .............................................................................................. 156

5.4.1. Visualizar NFS-e e Eventos Vinculados ......................................................... 158

5.4.2. Cancelamento por Ofício .............................................................................. 161

5.5. Gestores Municipais ....................................................................................... 163

4


<!-- página 5 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5.5.1. Editar ....................................................................................................... 163

5.5.2. Histórico ................................................................................................... 164

5.5.3. Inativar ..................................................................................................... 165

5.6. Cadastro Nacional de Contribuintes (CNC NFS-e) .......................................... 167

5.6.1. Visão Geral ............................................................................................... 167

5.6.2. Contribuintes locais .................................................................................. 169

5.6.3. Cadastrar um Contribuinte Local .............................................................. 173

5.6.4. Consulta Nacional..................................................................................... 174

5.6.5. Upload de cadastro .................................................................................. 175

5.6.6. Upload Arquivo Autorização de Emissão ................................................... 176

6. Controle de Acesso ao Sistema Nacional NFS-e – Municípios ................................. 179

6.1. Gerenciamento de Perfis e Níveis de Acesso ..................................................... 179

6.1.1. Gerenciar Níveis e Perfis de Acesso dos Gestores Municipais ...................... 179

5


<!-- página 6 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Siglas utilizadas:

ABRASF - Associação Brasileira de Secretários e Dirigentes das Finanças dos Municípios das Capitais

ATM - Administração Tributária Municipal

ADN – Ambiente de Dados Nacional

CNC – Cadastro Nacional de Contribuintes

CNM - Confederação Nacional dos Municípios

DNA – Documento Nacional de Arrecadação GMP - Gestor Municipal Principal

DPS – Declaração da Prestação de Serviços Sefin Nacional – Secretaria de Finanças Nacional CGNFS-e -

Comitê Gestor da NFS-e

MAN – Módulo de Apuração Nacional

NFS-e - Nota Fiscal de Serviço Eletrônica Nacional

RFB - Receita Federal do Brasil

SEBRAE - Serviço Brasileiro de Apoio às Micro e Pequenas Empresas

SERPRO - Serviço Federal de Processamento de Dados

6


<!-- página 7 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Alterações desta versão

Item 5.2.6 Editar Retenções do ISSQN

Inclusão de nova funcionalidade, permitindo cadastrar “Exceções às Regras de Retenção”:

<!-- figura cad11c5cf8b1 -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Tela: menu Parametrização do Painel Administrativo Municipal
>
> Itens: Benefícios Municipais; Dados do Município; Decisões Administrativas/Judiciais; Eventos de NFS-e; Informações do Convênio; Legislação para o ISSQN; Lista de Serviços; Regimes Especiais de Tributação; `Retenção do ISSQN` (destacado), com submenu: Exceções às Regras de Retenção; Regras de Retenção.

Atualização da tela de inclusão de regras de retenção relacionada as restrições à regra de

retenção municipal do ISSQN:

<!-- figura 2dbf5382a2f6 -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Tela: RESTRIÇÕES À REGRA DE RETENÇÃO MUNICIPAL DO ISSQN
>
> "Em relação aos contribuintes (Prestadores de Serviço), o sistema deve:"
> - [ ] Não aplicar esta regra de retenção em relação a prestadores não optantes pelo Simples Nacional localizados no município na data de competência da emissão da NFS-e.
> - [ ] Não aplicar esta regra de retenção em relação a prestadores ME/EPP optante(s) do Simples Nacional localizados no município na data de competência da emissão da NFS-e.
>
> "Em relação aos responsáveis tributários (Tomador e Intermediário do Serviço), o sistema deve:"
> - [ ] Não aplicar esta regra de retenção em relação a tomador(es)/intermediário(s) ME/EPP optante(s) do Simples Nacional localizados no Município na data de competência da emissão da NFS-e.
> - [ ] Não aplicar esta regra de retenção em relação a tomador(es)/intermediário(s) localizado(s) em outro Município na data de competência da emissão da NFS-e.
>
> Campo em R$: "Não aplicar esta regra de retenção para NFS-e com valor do serviço inferior a:". Botões `Salvar`, `Cancelar`.

Item 3.3. - Configuração do Convênio – pág. 37

Inclusão do texto e alteração da figura:

No Painel Municipal da NFS-e, foi alterado parâmetro do grupo "EMISSORES PÚBLICOS NACIONAIS

(WEB, MOBILE, API)" para que possa ser autorizado antecipadamente o uso dos Emissores Públicos

7


<!-- página 8 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Nacionais por todos os contribuintes optantes pelo Simples Nacional estabelecidos no território, com base nas

informações cadastrais do CNPJ:

1)

<!-- figura 7c9d386cbd19 -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Tela: pergunta sobre a situação padrão de emissão
>
> "A situação padrão de emissão se aplica à todos os contribuintes ou apenas aos contribuintes do Simples Nacional (ME/EPP)?*": Todos os Contribuintes; Apenas enquadrados no Simples Nacional (ME/EPP) (marcada).

Para os municípios que já utilizam os Emissores Nacionais para todos os seus contribuintes, não há

qualquer alteração.

A alteração busca garantir a continuidade e evitar dúvidas e possíveis dificuldades operacionais na

emissão de notas fiscais a partir de 1º de novembro de 2026, quando todas as empresas optantes pelo Simples

Nacional passarão a emitir suas Notas Fiscais de Serviços eletrônicas (NFS-e) exclusivamente por meio do

Emissor Nacional, seja pelo portal web, aplicativo móvel ou API.

Item 3.6. Cadastro de Contribuintes – pág. 74

Inclusão do texto e alteração da figura:

Caso o município habilite a opção pelos emissores públicos nacionais como situação padrão para os

contribuintes com endereço em seu território de acordo com o cadastro RFB, deverá ser informado se a

situação padrão de emissão se aplica a todos os contribuintes ou apenas aos contribuintes do Simples

Nacional, pois é possível que seja autorizado antecipadamente o uso dos emissores públicos nacionais apenas

para contribuintes optantes pelo Simples Nacional para evitar dúvidas e possíveis dificuldades operacionais

na emissão de notas fiscais a partir de 1º de novembro de 2026, quando todas as empresas optantes pelo

Simples Nacional passarão a emitir suas Notas Fiscais de Serviços eletrônicas (NFS-e) exclusivamente por

meio do Emissor Nacional, seja pelo portal web, aplicativo móvel ou API.

Caso marquem a opção “Não Habilitado”, só serão autorizados a emitir pelo Emissor Nacional aqueles

cadastrados no CNC deste município.

<!-- figura 6539baa7a99d -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Tela: seção EMISSORES PÚBLICOS NACIONAIS (WEB, MOBILE, API)
>
> Aviso: "Os Emissores Públicos Nacionais são: 1. Sefin Nacional NFS-e - Módulo composto por várias API de consulta, recepção, validação e autorização dos DF-e enviados pelos contribuintes; 2. Emissor Público Nacional NFS-e - Web - Módulo para web que realiza a emissão de NFS-e, Consulta NFS-e emitidas e recebidas, emissão de Eventos de NFS-e, dentre outras funcionalidades; 3. Emissor Público Nacional NFS-e - Mobile - Versão móvel do Emissor Público Nacional NFS-e que permite a emissão de NFS-e simplificada via dispositivos móveis."
> - `O município irá utilizar os Emissores Públicos Nacionais (API, Móvel e Web)?*`: Sim (marcada); Não.
> - `Qual é a situação padrão para emissão dos contribuintes, com endereço no município, do cadastro CNPJ da RFB?*`: Habilitado (marcada); Não Habilitado.
> - `A situação padrão de emissão se aplica à todos os contribuintes ou apenas aos contribuintes do Simples Nacional (ME/EPP)?*`: Todos os Contribuintes; Apenas enquadrados no Simples Nacional (ME/EPP) (marcada).

Figura – Configuração do Convênio

8


<!-- página 9 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Poderão ser realizadas alterações no CNC para que sejam informados contribuintes enquadrados no

Simples Nacional para os quais o município não deseje conceder permissão para a emissão pelos Emissores

Nacionais.

Item 5.2.1. Informações do Convênio – pág. 129

Alteração da figura:

<!-- figura a4c2d5e54c3a -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Tela: Configuração do Convênio
>
> **AMBIENTE DE DADOS NACIONAL (ADN NFS-E)**
> Aviso: "O Módulo Ambiente de Dados Nacional NFS-e (ADN) funciona como um repositório nacional de documentos fiscais eletrônicos – DF-e (NFS-e nacional e Eventos de NFS-e, Créditos, Débitos e Apuração). O ADN fornece a API para recepção dos DF-e compartilhados pelos municípios conveniados ao SN NFS-e e também a API para distribuição destes documentos para os respectivos municípios de interesse. A utilização deste módulo é obrigatória para todos os convênios."
> - "O município irá utilizar o Módulo Ambiente de Dados Nacional?*": Sim (marcada); Não (desabilitada).
>
> **EMISSORES PÚBLICOS NACIONAIS (WEB, MOBILE, API)**
> Aviso: "Os Emissores Públicos Nacionais são: 1. Sefin Nacional NFS-e - Módulo composto por várias API de consulta, recepção, validação e autorização dos DF-e enviados pelos contribuintes; 2. Emissor Público Nacional NFS-e - Web - Módulo para web que realiza a emissão de NFS-e, Consulta NFS-e emitidas e recebidas, emissão de Eventos de NFS-e, dentre outras funcionalidades; 3. Emissor Público Nacional NFS-e - Mobile - Versão móvel do Emissor Público Nacional NFS-e que permite a emissão de NFS-e simplificada via dispositivos móveis."
> - "O município irá utilizar os Emissores Públicos Nacionais (API, Móvel e Web)?*": Sim (marcada); Não.
> - "Qual é a situação padrão para emissão dos contribuintes, com endereço no município, do cadastro CNPJ da RFB?*": Habilitado (marcada); Não Habilitado.
> - "A situação padrão de emissão se aplica à todos os contribuintes ou apenas aos contribuintes do Simples Nacional (ME/EPP)?*": Todos os Contribuintes; Apenas enquadrados no Simples Nacional (ME/EPP) (marcada).
>
> **MÓDULO DE APURAÇÃO NACIONAL - MAN NFS-E**
> - "O município irá utilizar o Módulo de Apuração Nacional?*": Sim (marcada); Não.
> - "O município permite aproveitamento de Créditos disponíveis no Painel de Créditos?*": Sim (marcada); Não.
>
> Botão `Salvar`.

Figura 148 – Tela de Configuração do Convênio.

9


<!-- página 10 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Painel Administrativo Municipal NFS-e – Web

1. Objetivo

O presente documento tem por objetivo principal guiar as Administrações Tributárias Municipais

(ATM’s) aderentes à Nota Fiscal de Serviço Eletrônica Nacional (NFS-e) quanto à utilização do Painel Municipal

no Sistema Nacional.

Espera-se que com a leitura deste guia, os representantes das ATM’s sejam capazes de realizar todas

as configurações necessárias para permitir que o sistema nacional funcione com sua capacidade de

automatização e validação de dados da forma em que foi idealizado e seus contribuintes emitam a NFS-e

Nacional.

2. O que é a NFS-e Nacional

A NFS-e Nacional consiste na criação de um leiaute único de documento fiscal, de forma a padronizar

todos os modelos de notas fiscais de serviço existentes no país. Os objetivos principais da adoção de um

padrão para o adimplemento das obrigações acessórias no setor de serviços consistem não só na melhoria

do ambiente de negócios no país, mas, também, em uma maior integração entre as administrações tributárias

das esferas municipal, distrital e federal, gerando a racionalização de recursos governamentais, maior

eficiência na atividade fiscal, culminando no fornecimento de melhores serviços aos cidadãos.

Esta integração entre diferentes esferas das administrações tributárias e a parametrização do Sistema

Nacional – objeto deste manual permitirão que os contribuintes não tenham que fornecer ao fisco informações

que ele já disponha. Se farão necessárias apenas informações relativas ao serviço prestado.

3. Processo de emissão da NFS-e Nacional

A premissa principal da construção da NFS-e Nacional é que o Fisco não deve solicitar ao contribuinte

informações que já possui na sua base de dados. A partir dessa premissa foi possível criar uma ferramenta

que simplificasse de sobremaneira todo o processo de emissão da NFS-e Nacional por parte do contribuinte.

Este processo se baseia em três passos:

1) Preenchimento e envio da Declaração de Prestação de Serviço (DPS)

O contribuinte fornece ao Fisco informações básicas a respeito do serviço prestado na DPS e as envia

à Secretaria de Finanças Nacional (Sefin Nacional - Ambiente computacional que funciona como uma

Secretaria de Finanças/Fazenda Municipal, validando as Declarações de Prestação de Serviços (DPS) que são

enviadas pelos contribuintes, gerando, autorizando e assinando as NFS-e correspondentes).

2) Validação e emissão da NFS-e

A Sefin Nacional recepciona as informações prestadas pelo contribuinte, realiza diversas validações

com os dados que já possui na Base de Dados Nacional (BDN), complementa os dados da NFS-e e realiza a

emissão da NFS-e Nacional.

10


<!-- página 11 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3) Recepção da NFS-e Nacional

Uma vez emitida a NFS-e Nacional, o emissor recepciona o documento fiscal, que engloba então os

dois blocos de informações: o primeiro fornecido pelo contribuinte e o segundo pela Sefin Nacional.

<!-- figura 66821a93a740 -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Fluxo: Projeto NFS-e - Modelo Integrado
>
> Participantes: Emissor e Sefin Nacional.
> 1. Emissor: preenchimento e envio da DPS.
> 2. Sefin Nacional: validação e emissão da NFS-e.
> 3. Emissor: recepção da NFS-e.
>
> Abaixo, a composição: `DPS` + `Base de Dados Nacional` = `NFS-e` (que contém a DPS e a Base de Dados Nacional).
> Rodapé: NFS-e, Receita Federal, Ministério da Economia, Pátria Amada Brasil.

Figura 1 - Passos na emissão da NFS-e Nacional.

Módulo Painel Administrativo Municipal NFS-e

Este módulo do Sistema Nacional NFS-e disponibiliza funcionalidades de uso pela administração

tributária municipal do município conveniado ao sistema nacional. É neste módulo do sistema que o município

reflete os aspectos próprios de sua legislação tributária referentes ao ISSQN. O objetivo do módulo é uma

interface para que o município insira informações, parâmetros, alíquotas e especificidades próprias de sua

legislação, como benefícios fiscais.

Todos os municípios, a partir da LEI COMPLEMENTAR Nº 214, DE 16 DE JANEIRO DE 2025, são

obrigados a adaptar os seus sistemas autorizadores e aplicativos de emissão simplificada de documentos

fiscais eletrônicos vigentes para utilização de leiaute padronizado, que permita aos contribuintes informar os

dados relativos ao IBS e à CBS, necessários à apuração desses tributos; e

II - compartilhar os documentos fiscais eletrônicos, após a recepção, validação e autorização, com o ambiente

nacional de uso comum do Comitê Gestor do IBS e das administrações tributárias da União, dos Estados, do

Distrito Federal e dos Municípios.

§ 1º Para fins do disposto no caput deste artigo, os Municípios e o Distrito Federal ficam obrigados, a partir de

1º de janeiro de 2026, a:

11


<!-- página 12 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

I - autorizar seus contribuintes a emitir a Nota Fiscal de Serviços Eletrônica de padrão nacional (NFS-e) no

ambiente nacional ou, na hipótese de possuir emissor próprio, compartilhar os documentos fiscais eletrônicos

gerados, conforme leiaute padronizado, para o ambiente de dados nacional da NFS-e; e

II - compartilhar o conteúdo de outras modalidades de declaração eletrônica, conforme leiaute padronizado

definido no regulamento, para o ambiente de dados nacional da NFS-e.

§ 2º O disposto no § 1º deste artigo aplica-se até 31 de dezembro de 2032.

§ 3º Os dados do ambiente centralizador nacional da NFS-e deverão ser imediatamente compartilhados em

ambiente nacional nos termos do inciso II do § 1º deste artigo.

§ 4º O padrão e o leiaute a que se referem os incisos I e II do § 1º deste artigo são aqueles definidos em

convênio firmado entre a administração tributária da União, do Distrito Federal e dos Municípios que tiver

instituído a NFS-e, desenvolvidos e geridos pelo Comitê Gestor da Nota Fiscal de Serviços Eletrônica de

padrão nacional (CGNFS-e).

§ 5º O ambiente de dados nacional da NFS-e é o repositório que assegura a integridade e a disponibilidade

das informações constantes dos documentos fiscais compartilhados.

§ 6º O Comitê Gestor do IBS e a RFB poderão definir soluções alternativas à plataforma NFS-e, respeitada a

adoção do leiaute do padrão nacional da NFS-e para fins de compartilhamento em ambiente nacional.

§ 7º O não atendimento ao disposto no caput deste artigo implicará a suspensão temporária das transferências

voluntárias.

O Painel Administrativo Municipal NFS-e fornece funcionalidades para que o município conveniado se

“parametrize” no sistema nacional.

______________________________________________________________________________________________

Dentre os aspectos principais que o município conveniado deve parametrizar estão:

• possibilidade de criação de códigos tributários municipais (serviços da listagem municipal);

• indicação de atributos dos serviços (formas de dedução/redução, regimes especiais de tributação e

alíquotas) para validação da DPS e emissão de NFS-e;

• habilitação e manutenção da situação cadastral do contribuinte no Cadastro Nacional de

Contribuintes;

• gerenciamento de regras próprias referentes a Retenções do ISSQN e a Benefícios Municipais da

legislação municipal; e

• consultas de documentos fiscais eletrônicos (DF-e) em que esteja envolvido.

______________________________________________________________________________________________

A funcionalidade de parametrização de atributos municipais deve ser criteriosamente gerenciada pelos gestores municipais, pois é necessária para a correta emissão de uma NFS-e pelo contribuinte que utilize o Sistema Nacional da NFS-e (exemplos: alíquotas que podem variar entre 2% e 5% para os diversos tipos de

12


<!-- página 13 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

serviços, prazos para cancelamento e substituição de NFS-e) bem como para a correta validação da DPS e emissão de uma NFS-e.

Não serão criados atributos de parametrização restritos para um município ou outro especificamente.

Os atributos possíveis de parametrização são aqueles comuns ao negócio do ISSQN para todos os municípios,

cuja informação do atributo varia segundo a legislação interna de cada município.

________________________________________________________________________________________________

Não existem atributos de parametrização particulares para um município especificamente.

________________________________________________________________________________________________

O próprio módulo Painel Administrativo Municipal NFS-e gerencia o que deve ser parametrizado, para

que o usuário (gestor municipal) não deixe de parametrizar informações que são necessárias para o correto

funcionamento do sistema nacional de forma integrada

As informações de parametrizações da legislação municipal do município serão utilizadas para

validações em diversas regras quando da emissão da NFS-e. A depender da regra de negócio, as informações

recuperadas serão do município emissor da NFS-e (município em que o emitente possui estabelecimento ou

domicílio e que está habilitado a emitir NFS-e) ou podem ser recuperadas do município de incidência do

ISSQN.

Fazem parte desta aplicação as funcionalidades:

1. Cadastros dos gestores municipais;

2. Cadastro de contribuintes municipais:

• Upload de arquivo com contribuintes municipais;

• Gestão individualizada de contribuintes municipais;

3. Parametrizações municipais:

• Lista de Serviços

o Código de Tributação Municipal

o Alíquota

o Dedução/Redução

• Retenções;

• Outros Benefícios;

• Regime Especial de Tributação;

• Eventos de NFS-e.

13


<!-- página 14 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

1. Arquitetura do Painel Administrativo Municipal NFS-e

1.1. Ativação do Município no Sistema Nacional NFS-e

Ao assinar o convênio de adesão ao Sistema Nacional NFS-e, o município é cadastrado pelo Gestor

Nacional do sistema através de funcionalidade específica, conforme descrito no Manual de Uso do Painel

Administrativo Nacional.

Este cadastro insere o município conveniado ao sistema nacional inicialmente com a situação “Inativo”.

Uma vez inserido, o gestor municipal principal do município inicia o processo de parametrização do município

no sistema, conforme as regras do manual acima citado. Somente após a conclusão do preenchimento de

todos os parâmetros é que o município poderá acionar um comando para mudar a situação do município para

“Ativo”, ou seja, as regras da legislação municipal, que são os parâmetros no painel municipal, passam a ser

reconhecidas pelo sistema nacional.

Toda DPS emitida por um contribuinte do município (se for o caso do município se conveniar utilizando

os emissores públicos) são validadas também conforme estas parametrizações. Ainda, outras DPS emitidas

por contribuintes de outros municípios, cuja incidência do ISSQN se dê no município “Ativo”, utilizam as

parametrizações para validar regras que forem pertinentes ao município de incidência do imposto.

1.2. Ambientes disponíveis

O sistema NFSe possui dois ambientes disponíveis:

• Ambiente de produção restrita: é um ambiente de testes, limitado, criado para que os municípios e

contribuintes possam realizar testes funcionais; os dados recebidos não têm validade jurídica; os

eventos gerados devem ter a informação de identificação do ambiente; e, após os testes, os

contribuintes podem remover todos os eventos enviados ao ambiente de produção restrita. Ou seja,

o ambiente de Produção Restrita é uma infraestrutura criada no âmbito no Sistema NFSe para viabilizar

a realização de testes pelos municípios e pelas empresas, sem qualquer efeito jurídico.

• Ambiente de produção: é o ambiente onde o sistema NFSe é executado e utilizado pelos usuários

finais, ou seja, é o ambiente ao vivo onde o sistema está sendo executado e é acessado por usuários

ou clientes reais.

A Produção Restrita terá a mesma versão do sistema NFSe que será disponibilizada em ambiente

de produção, o que traz toda a garantia na validade dos dados informados ...

________________________________________________________________________________________________

O Painel Municipal do ambiente de testes (produção restrita) e de produção devem, após a parametrização

final do ambiente de produção, devem estar idênticos. Desta forma, o contribuinte poderá usar o ambiente de

testes de forma fidedigna ao ambiente real para testar os sistemas deles.

________________________________________________________________________________________________

14


<!-- página 15 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

1.3. Primeiro acesso municipal ao Sistema da NFS-e

O responsável pelo Município deverá acessar o endereço

https://www.nfse.gov.br/PainelMunicipal/ com o seu certificado digital e realizar o login no sistema.

<!-- figura 5dda7ca2f201 -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Texto: aviso de atenção sobre o primeiro acesso
>
> **Atenção:** "É obrigatório que este primeiro acesso seja realizado pelo responsável pelo Município, pois é ele quem vai definir os gestores municipais para o sistema."

Para acessar o Painel Municipal deve-se usar o endereço:

a) Ambiente de testes - Produção Restrita

https://www.producaorestrita.nfse.gov.br/PainelMunicipal/Login?ReturnUrl=%2fPainelMunicipal%2f

b) Ambiente de Produção

https://www.nfse.gov.br/PainelMunicipal/Login?ReturnUrl=%2fPainelMunicipal .

Para acessar os Painéis é necessário o uso de certificado digital.

<!-- figura 88455779cf25 -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Tela: login do Portal de Gestão NFS-e - Administração Municipal
>
> "O Portal de Gestão NFS-e - Administração Municipal é de uso restrito dos gestores municipais previamente cadastrados pelos municípios conveniados ao Sistema Nacional da NFS-e e necessita de autenticação com certificado digital para acesso. Clique na imagem abaixo e em seguida selecione o seu e-CPF." Ícone Certificado Digital; link `Saiba como obter o certificado digital`. Rodapé: "Versão 1.3.0.0".

1) Clicar em para inserir a autenticação com certificado digital;

Figura 2: Página de autenticação para entrada no Painel Administrativo municipal

O Painel Administrativo Municipal NFS-e fornece funcionalidades para que o município conveniado se

“parametrize” no sistema nacional.

15


<!-- página 16 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

________________________________________________________________________________________________

Dentre os aspectos principais que o município conveniado deve parametrizar estão:

• possibilidade de criação de códigos tributários municipais (serviços da listagem municipal);

• indicação de atributos dos serviços (formas de dedução/redução, regimes especiais de tributação e

alíquotas) para validação da DPS e emissão de NFS-e;

• habilitação e manutenção da situação cadastral do contribuinte no Cadastro Nacional de

Contribuintes;

• gerenciamento de regras próprias referentes a Retenções do ISSQN e a Benefícios Municipais da

legislação municipal; e

• consultas de documentos fiscais eletrônicos (DF-e) em que esteja envolvido.

________________________________________________________________________________________________

A funcionalidade de parametrização de atributos municipais deve ser criteriosamente gerenciada pelos

gestores municipais, pois é necessária para a correta emissão de uma NFS-e pelo contribuinte que utilize o

Sistema Nacional da NFS-e (exemplos: alíquotas que podem variar entre 2% e 5% para os diversos tipos de

serviços, prazos para cancelamento e substituição de NFS-e) bem como para a correta validação da DPS e

emissão de uma NFS-e.

Não serão criados atributos de parametrização restritos para um município ou outro especificamente.

Os atributos passíveis de parametrização são aqueles comuns ao negócio do ISSQN para todos os municípios,

cuja informação do atributo varia segundo a legislação interna de cada município.

________________________________________________________________________________________________

Não existem atributos de parametrização particulares para um município especificamente.

________________________________________________________________________________________________

O próprio módulo Painel Administrativo Municipal NFS-e gerencia o que deve ser parametrizado, para

que o usuário (gestor municipal) não deixe de parametrizar informações que são necessárias para o correto

funcionamento do sistema nacional de forma integrada

As informações de parametrizações da legislação municipal do município serão utilizadas para

validações em diversas regras quando da emissão da NFS-e. A depender da regra de negócio, as informações

recuperadas serão do município emissor da NFS-e (município em que o emitente possui estabelecimento ou

domicílio e que está habilitado a emitir NFS-e) ou podem ser recuperadas do município de incidência do

ISSQN.

Fazem parte desta aplicação as funcionalidades:

1. Cadastros dos gestores municipais;

2. Cadastro de contribuintes municipais:

16


<!-- página 17 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

• Upload de arquivo com contribuintes municipais;

• Gestão individualizada de contribuintes municipais;

3. Parametrizações municipais:

• Lista de Serviços

o Código de Tributação Municipal

o Alíquota

o Dedução/Redução

• Retenções;

• Outros Benefícios;

• Regime Especial de Tributação;

• Eventos de NFS-e.

1.4. As Duas Etapas do Painel Administrativo Municipal

Existem duas etapas de uso do Painel Administrativo Municipal: a etapa anterior à ativação do município

no sistema nacional e a etapa após a ativação. Estas duas etapas se distinguem nos seguintes aspectos: a)

antes da ativação o gestor municipal possui maior flexibilidade para mudar os valores dos parâmetros, pois

não são registrados históricos de alteração destes valores. b) após a ativação qualquer mudança de valores

dos parâmetros é considerada uma alteração “controlada” e é registrada no histórico de alterações dos

parâmetros com as datas inicial e final de vigência, pois a emissão de documentos fiscais é afetada pelo

período de vigência conforme a data de competência da DPS (da qual irá ser gerada a NFS-e).

17


<!-- página 18 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

2. Parametrização por Gestores Municipais

Após o cadastro do município no Sistema Nacional NFS-e, para o primeiro momento do município

no Painel Administrativo Municipal, somente o Gestor Municipal Principal (Responsável pelo CNPJ do

Município) terá acesso a ele. O Gestor Municipal Principal (Responsável pelo CNPJ do Município) acessará

o Painel Administrativo Municipal NFSe e dará início à ativação ao Sistema Nacional da NFS-e através da

assinatura eletrônica.

Este gestor poderá realizar pessoalmente a tarefa de parametrização e ativação do município ou

cadastrar um ou mais Gestores Auditores Municipais para realizarem as parametrizações e ativação do

município no Sistema Nacional NFS-e.

Poderá ainda incluir outros atores da gestão municipal, conforme descrito no item Cadastro de

Gestores Municipais deste manual, sendo eles:

1) o Gestor Municipal Parametrizador, que tem permissão para realizar todo e qualquer parâmetro disponível

para administração pelo município no Painel Administrativo Municipal;

2) o Gestor Municipal Atendente, que não tem permissão para realizar nenhum tipo de parametrização do

município no painel municipal, apenas lhe é permitido realizar a administração via web do Cadastro Nacional

de Contribuintes NFS-e, conforme regras municipais próprias e caso o município utilize o cadastro próprio de

contribuintes no sistema nacional (CNC NFS-e – Web).

O responsável pela parametrização do município no sistema nacional deve realizar a parametrização do município no sistema nacional e acionar o comando de conclusão da parametrização.

________________________________________________________________________________________________

A ativação somente é possível se o Gestor Municipal competente para esta tarefa informar todos os parâmetros

exigidos pelo painel municipal. O próprio sistema realiza o controle do que é obrigatório parametrizar e o que

é opcional.

________________________________________________________________________________________________

Definição dos Gestores Municipais

A funcionalidade de cadastro de gestores municipais permite o gerenciamento das pessoas que

pertencem à gestão municipal aptas a realizarem as funcionalidades disponíveis no painel municipal do

Sistema Nacional NFS-e. A funcionalidade de gerenciamento dos gestores municipais permite Consultar,

Incluir, Alterar e Excluir as informações de cada um dos registros do cadastro mantendo seu histórico de

atividades no sistema. Segue abaixo as telas do gerenciamento do cadastro.

Após a entrada no painel, a primeira etapa a ser realizada deve ser a inclusão dos gestores do

município.

18


<!-- página 19 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Clicando no ícone Gestores Municipais é possível a inclusão de novos gestores e o perfil de cada um

deles.

<!-- figura 6bd886b44834 -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Tela: Painel Municipal - boas-vindas do Assistente de Parametrização
>
> Topo: "ASSISTENTE DE PARAMETRIZAÇÃO", Município de, "Expectativa para início de vigência: 04/07/2023"; seta verde aponta o ícone "Gestores Municipais".
> "**Bem-vindo ao Assistente de Parametrização do Sistema Nacional da NFS-e.**
> O convênio entre município de São José do Brejo do Cruz/PB e o Sistema Nacional da NFS-e foi criado em 05/04/2023 e a data de expectativa para entrada em vigor deste convênio é 04/07/2023.
> Para ativar o convênio, é necessário que a administração municipal parametrize o Sistema Nacional da NFS-e de acordo com o seu código tributário. Informações como alíquotas, regras de retenção, regras para dedução/redução da base de cálculo do ISSQN e outras configurações em geral deverão ser fornecidas pela administração tributária municipal.
> Este assistente de parametrização foi criado com o intuito de auxiliar os gestores municipais na realização desta parametrização. O assistente está organizado em um passo-a-passo que direciona o gestor municipal por todos os elementos parametrizáveis disponíveis do Sistema. Só é permitido acessar o passo seguinte do assistente se todas as regras mínimas de consistência do passo atual forem atendidas.
> A qualquer momento do processo de ativação é possível criar novos gestores municipais acessando o menu superior do assistente. Todos os gestores municipais cadastrados terão acesso a este assistente e poderão realizar as parametrizações necessárias."
> Botão `Iniciar Parametrização >`.

Figura 3: Página inicial do Painel Municipal antes da parametrização. 2.1. Consulta de Gestores Municipais

Na página inicial de “Gestores Municipais” há uma lista paginada com a relação de todos os gestores

já cadastrados o Perfil, a data da atualização e a situação (Ativo ou Inativo) de cada um deles. Pode-se

pesquisar um gestor pelo nome ou pelo CPF. Há ainda a opção para incluir um novo gestor.

<!-- figura abbb60f67740 -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Tela: Gestores Municipais
>
> Botão `+ Novo Gestor`, atualizar, busca "Pesquisar por nome ou CPF (apenas números)". Colunas `CPF`, `Nome`, `Perfil`, `Atualização`, `Situação`. Linhas: Auditor, 14/03/25 16:01; Principal, 06/04/23 09:02 (CPF e nome apagados). "Total de 2 registros". Botão `Ir para o passo atual do Assistente >`.

Figura 4: Página de administração dos Gestores Municipais.

Além disso, ao clicar nos 3 pontos ao final da linha, é possível editar, obter histórico ou inativar um

gestor já cadastrado.

19


<!-- página 20 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura f49c7ff766f7 -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tela: Gestores Municipais com menu de ações
>
> Mesma lista (Auditor 14/03/25 16:01; Principal 06/04/23 09:02). Menu da linha: `Editar`, `Histórico`, `Inativar`. "Total de 2 registros".

Figura 5: Página de administração dos Gestores Municipais mostrando o menu lateral.

2.2. Inclusão de Gestores Municipais

<!-- figura e5eb761e6a3f -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tela: Gestores Municipais, seta no "Novo Gestor"
>
> Seta azul apontando o botão `+ Novo Gestor`. Colunas CPF, Nome, Perfil, Atualização, Situação; linhas Auditor (14/03/25 16:01) e Principal (06/04/23 09:02). "Total de 2 registros"; botão `Ir para o passo atual do Assistente >`.

Nesta tela é possível a inserção de um novo gestor, clicando em :. .

Figura 6: Página de administração dos Gestores Municipais.

Com a inserção de um CPF, a ação de pesquisa busca pelo CPF informado no cadastro de pessoas

físicas da RFB, recuperando o nome da pessoa. As demais informações devem ser preenchidas pelo

cadastrador.

20


<!-- página 21 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura bf63d67e1a4f -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tela: Cadastro de Gestor Municipal
>
> Campos `CPF*`, `Nome` (desabilitado), `Tipo de gestor*` (lista), `E-mail*`, `Telefone`. Botões `Cadastrar`, `Cancelar`.

Figura 7 - Informações solicitadas para o cadastramento de um novo Gestor Municipal

Cada gestor será cadastrado com um perfil específico (Principal, Auditor, Atendente ou

Parametrizador). Podem ser cadastrados vários gestores para cada um dos perfis, exceto o perfil Principal.

<!-- figura 3f19c67aeec5 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tela: Cadastro de Gestor Municipal com a lista de tipos
>
> Campos `CPF*`, `Nome`, `Tipo de gestor*`, `E-mail*`, `Telefone`. Opções do tipo: Selecione...; Principal; Auditor; Atendente; Parametrizador.

Figura 8- Opções disponíveis para o tipo de gestor a ser cadastrado.

Níveis de Acesso às Funcionalidades para Gestores Municipais

Gestor Principal Municipal – O perfil deste gestor tem acesso e permissão para executar todas as

funcionalidades disponíveis no painel municipal, inclusive a funcionalidade de cadastramento dos demais

perfis de gestores municipais além da sua própria substituição por outro Gestor Principal do Município.

Gestor Auditor Municipal – O perfil deste gestor tem acesso e permissão para executar todas as

funcionalidades disponíveis no Painel Administrativo Municipal.

Gestor Parametrizador Municipal – O perfil deste gestor tem acesso e permissão para parametrizar as

funcionalidades disponíveis no painel municipal.

Gestor Atendente Municipal – O perfil deste gestor tem acesso e permissão para executar apenas as

funcionalidades de gerenciamento do cadastro de contribuintes do município, disponíveis no painel municipal.

21


<!-- página 22 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Um mesmo gestor municipal pode ser vinculado a mais de um município, desde que seu cadastro esteja ativo

em apenas um município por vez em um mesmo período.

Ao final clicar em para prosseguir.

2.3. Alteração das Informações do Gestor Municipal

Os gestores municipais cadastrados poderão ter seus perfis alterados quanto as seguintes informações:

Tipo de gestor, e-mail e telefone. Para acessar esta funcionalidade, o gestor municipal deverá acessar a lista

de gestores municipais cadastrados, identificar o perfil que deseja alterar e selecionar o ícone no canto

direito da linha correspondente. Em seguida, a opção “Editar” deverá ser selecionada. As informações

alteradas são registradas em uma tabela de Histórico.

<!-- figura 61a1f593ce1c -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Tela: Gestores Municipais, "Editar" destacado
>
> Lista (Auditor 14/03/25 16:01; Principal 06/04/23 09:02). Menu: `Editar` (caixa preta), `Histórico`, `Inativar`.

Figura 9 - Lista de gestores cadastrados para o município e menu para administração de cada gestor.

A seguinte página será exibida:

<!-- figura f5e5f55c94ac -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Tela: Edição de Gestor Municipal
>
> Campos `CPF`, `Nome` (desabilitados), `Tipo de gestor*`: Auditor; `E-mail*`: a@b.com; `Telefone`: (99)99999-9999; `Situação atual`: ATIVO; `Última atualização`: 14/03/25 16:01. Botões `Salvar`, `Cancelar`, `Ver histórico`.

Figura 10 - Tela de edição das informações do gestor municipal.

22


<!-- página 23 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

As alterações deverão ser realizadas e depois salvas, clicando-se no botão .

Uma mensagem de confirmação das alterações é gerada na parte superior da página.

<!-- figura 658b9e233209 -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Tela: confirmação de atualização do gestor
>
> Aviso: "O gestor municipal foi atualizado com sucesso". Abaixo, "Gestores Municipais", botão `+ Novo Gestor` e busca por nome ou CPF.

Figura 11 - Mensagem de confirmação das alterações realizadas.

Desativação/Reativação Gestor Municipal

O Sistema da NFS-e Nacional não permite o descadastramento de um gestor, mas tão somente a

inativação do perfil desejado.

Para ativar ou inativar um perfil, deve-se acessar a lista de gestores cadastrados e acessar o ícone

e marcar a opção desejada (inativar ou reativar). Em seguida é exibida uma tela de confirmação da

ativação/ inativação solicitada: para confirmar a operação, o botão “Sim” deverá ser selecionado.

<!-- figura 6db5ed40e40d -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Tela: Gestores Municipais, "Editar" destacado
>
> Lista (Auditor 14/03/25 16:01; Principal 06/04/23 09:02). Menu: `Editar` (caixa preta), `Histórico`, `Inativar`.

Figura 12 - Página de administração dos Gestores Municipais com a opção “Inativar”

23


<!-- página 24 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 7db944e2e546 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Tela: confirmação de inativação de gestor
>
> Caixa "Confirmação": "Deseja inativar este Gestor Municipal?" Botões `SIM`, `NÃO`. Ao fundo, a lista de Gestores Municipais.

Figura 13 - Tela para confirmação da inativação de um gestor municipal.

24


<!-- página 25 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3. Primeira Etapa – Definição das Parametrizações e Ativação do Município

O gestor do município recém conveniado e cadastrado no Sistema Nacional NFS-e deve acessar o Painel

Administrativo Municipal NFS-e, realizar a parametrização do município no sistema nacional e acionar o

comando de conclusão da parametrização. A ativação somente é possível se o Gestor Municipal competente

para esta tarefa informar todos os parâmetros exigidos pelo painel municipal. O próprio sistema realiza o

controle do que é obrigatório parametrizar e o que é opcional.

A parametrização contém informações que fazem parte da legislação tributária municipal referente ao

ISSQN instituído no município, conforme dito anteriormente, que são minimamente necessárias para a ativação

do convênio de um município no Sistema Nacional NFS-e. Uma vez ativo, é possível ao Sistema Nacional NFS-

e realizar as validações necessárias à DPS e gerar a NFS-e adequadamente de forma padronizada e

consistente com as regras das legislações federais e municipais, de forma a automatizar a utilização do sistema

para os contribuintes ao mesmo tempo que atribui corretude e integridade às informações dos documentos

fiscais.

O controle de preenchimento dos parâmetros municipais no sistema nacional é realizado através do

assistente de parametrização que é exibida enquanto o convênio municipal não estiver ativo e auxilia a

administração municipal a identificar as pendências para a conclusão da parametrização. A exibição dos

elementos que devem ser configurados/parametrizados e sua respectiva situação atual permite ao gestor

municipal identificar itens pendentes de parametrização. Ao clicar sobre esses elementos o sistema

redireciona para a respectiva tela onde se poderá realizar as devidas parametrizações.

________________________________________________________________________________________________

A realização dos itens de parametrização obrigatórios no Painel Administrativo Nacional NFS-e é exigida para

todos os municípios conveniados ao Sistema Nacional NFS-e, independentemente do tipo ou opções de uso

de módulos do sistema nacional, informados na configuração de seu convênio.

________________________________________________________________________________________

Na primeira entrada no Painel com o certificado digital, dar-se-á início ao Assistente de Parametrização do

Sistema Nacional da NFS-e deve-se clicar em

25


<!-- página 26 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 94555eaa0618 -->

> **[Figura, página 26, descrita em texto a partir da imagem]**
>
> Tela: boas-vindas do Assistente de Parametrização (retorno)
>
> "Expectativa para início de vigência: 19/02/2025".
> "**Bem-vindo ao Assistente de Parametrização do Sistema Nacional da NFS-e.**
> O convênio entre município de Bonfim/RR e o Sistema Nacional da NFS-e foi criado em 15/09/2022 e a data de expectativa para entrada em vigor deste convênio é 19/02/2025.
> Para ativar o convênio, é necessário que a administração municipal parametrize o Sistema Nacional da NFS-e de acordo com o seu código tributário. Informações como alíquotas, regras de retenção, regras para dedução/redução da base de cálculo do ISSQN e outras configurações em geral deverão ser fornecidas pela administração tributária municipal.
> Este assistente de parametrização foi criado com o intuito de auxiliar os gestores municipais na realização desta parametrização. O assistente está organizado em um passo-a-passo que direciona o gestor municipal por todos os elementos parametrizáveis disponíveis do Sistema. Só é permitido acessar o passo seguinte do assistente se todas as regras mínimas de consistência do passo atual forem atendidas.
> A qualquer momento do processo de ativação é possível criar novos gestores municipais acessando o menu superior do assistente. Todos os gestores municipais cadastrados terão acesso a este assistente e poderão realizar as parametrizações necessárias."
> Botão `Continuar Parametrização >`.

Figura 14 - Página inicial do Painel Municipal antes da parametrização.

O painel exibirá a primeira tela para a inclusão dos Informações do Município. Também, é possível ver

um menu com todas as parametrizações a serem feitas.

<!-- figura 5d07e995db0c -->

> **[Figura, página 26, descrita em texto a partir da imagem]**
>
> Tela: assistente, passo Dados do Município
>
> Etapas: Informações do Município (atual), Legislação para o ISSQN, Configuração do Convênio, Parametrização de Eventos, Parametrização dos Serviços, Cadastro de Contribuintes, Regimes Especiais de Tributação, Retenções do ISSQN, Benefícios Municipais, Conclusão da Parametrização.
> **IDENTIFICAÇÃO**: `Nome*`, `Complemento`.
> **ENDEREÇO**: "O endereço abaixo é referente ao local de atendimento presencial do município para os assuntos referentes ao ISSQN e à Nota Fiscal de Serviços Eletrônica. Os campos Logradouro, Número, Complemento e Bairro são exibidos no cabeçalho das DANFSE emitidas pelo município." Campos `CEP`, `Município`, `Logradouro`, `Bairro`, `Número`, `Complemento`.
> **CONTATO E INFORMAÇÕES**: "Informe nos campos abaixo um e-mail, um telefone e um website pelos quais os contribuintes locais possam tirar suas dúvidas relacionadas ao ISSQN e à Nota Fiscal de Serviços Eletrônica." Campos `E-mail`, `Telefone`.

Figura 15 – Página inicial da parametrização

26


<!-- página 27 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

O comando para "Concluir Parametrização" será habilitado somente quando não houver nenhuma

pendência em todos os elementos, exceto os não obrigatórios, que serão explicitados mais adiante neste

manual.

As situações que os itens de parametrização podem assumir, são:

1. Não há pendências;

2. Existem pendências;

3. Informações não obrigatórias;

4. Elemento bloqueado (depende do preenchimento de algum item);

Ao longo da parametrização, o painel exibirá todos os itens que serão necessários para a finalização da

parametrização.

Abaixo segue uma figura ilustrativa dos passos e suas respectivas ordenações no Fluxo de

Parametrização Inicial do Painel Administrativo Municipal.

<!-- figura b99d446b746a -->

> **[Figura, página 27, descrita em texto a partir da imagem]**
>
> Fluxo: passos do Assistente de Parametrização
>
> 1. `LOGIN` → `ASSISTENTE DE PARAMETRIZAÇÃO`.
> 2. Do assistente, ligação pontilhada (opcional) → `GESTORES MUNICIPAIS`.
> 3. Assistente → (1) Informações do Município → (2) Legislação Municipal → (3) Configuração do Convênio → (4) Parametrização dos Eventos → (5) Lista de Serviços → (6) Cadastro de Contribuintes → (7) Regimes Especiais de Tributação → (8) Retenção → (9) Benefícios → (10) Concluir Parametrição para Ativação.

As situações de cada um dos itens de parametrização:

a) Gestores Municipais – Item de parametrização não obrigatório pois o Gestor Municipal Principal que

já vem cadastrado do painel nacional possui todas as atribuições para executar todas as

funcionalidades existentes no painel municipal realizando todas as parametrizações possíveis para o

município. No entanto já neste momento inicial é possível cadastrar outros gestores municipais

(auditores, parametrizadores e atendentes) para delegação de tarefas do município pertinentes à

parametrização do município no Sistema Nacional NFS-e;

b) Informações do Município – Informações do município que são utilizadas quando da impressão da

DANFSe (Documento Auxiliar de Nota Fiscal de Serviço Eletrônica);

c) Legislação para o ISSQN – Itens da legislação referente ao ISSQN que serão utilizados como

informação obrigatória de todos os demais itens do painel municipal;

27


<!-- página 28 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

d) Configuração do Convênio – Verifica se as informações obrigatórias para a configuração do convênio

foram preenchidas;

e) Parametrização de Eventos – Parametrização relativa aos Eventos de NFS-e, Eventos do MAN e outros

que necessitarem de parametrização de acordo com a legislação municipal.

f) Cancelamento de NFS-e – Verifica se as informações obrigatórias para o evento de cancelamento de

NFS-e do município foram preenchidas;

g) Substituição de NFS-e – Verifica se as informações obrigatórias para a substituição de NFS-e do

município foram preenchidas;

h) Parametrização dos Serviços – A lista de Serviços Nacional deve ser administrada nos subitens que

estão previamente definidos ou em códigos de serviços municipais de parametrização opcional,

somente para casos em que o município possua códigos de serviços próprios em sua legislação

municipal, pois o município pode estar aderente à lista de serviço nacional, que é a lista de serviço

mínima e comum para todos os municípios. Para cada código de serviço administrado deverá ser

atribuído alíquota e as informações de Dedução/Redução.

i) Cadastro de Contribuintes – Depende da configuração do convênio para ser obrigatório informar ao

menos um contribuinte do município ou se é um item de parametrização municipal opcional;

j) Regimes Especiais de Tributação – Verifica se para cada serviço existente no município foram

definidas as regras para cada um dos regimes especiais de tributação disponíveis na legislação do

município;

k) Retenções do ISSQN – Verifica se os critérios para possibilidade de retenções do valor de ISSQN para

recolhimento pelo tomador ou intermediário foram preenchidas. Critérios específicos do município

para ocorrência da retenção do ISSQN podem não vigorar na legislação municipal e, portanto, este

município segue os critérios para retenção descritos nos incisos do Art 6º, § 2o da Lei Complementar

116/2003;

l) Benefícios Municipais – Verifica se os critérios para possibilidade de benefícios municipais configuram

pelo menos uma redução de base de cálculo, isenção ou alíquota diferenciadas para serviços

baseados nas leis municipais relativos ao cálculo do ISSQN devido. Assim como as retenções do

imposto, critérios específicos do município para ocorrência de benefício municipal podem não vigorar

na legislação municipal. Por isso, a parametrização de benefícios municipais é opcional.

O Painel exibe um menu com todos os parâmetros disponíveis, deve-se acessar cada um deles e

preencher conforme indicado neste Guia.

<!-- figura 6694c419ba08 -->

> **[Figura, página 28, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas do assistente (todas marcadas)
>
> Informações do Município (atual); Legislação para o ISSQN; Configuração do Convênio; Parametrização de Eventos; Parametrização dos Serviços; Cadastro de Contribuintes; Regimes Especiais de Tributação; Retenções do ISSQN; Benefícios Municipais; Conclusão da Parametrização.

28


<!-- página 29 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

O comando para "Concluir Parametrização" será habilitado somente quando

não houver nenhuma pendência em todos os elementos, exceto os não obrigatórios, que serão explicitados

mais adiante neste manual.

<!-- figura 90e0eafa1dc5 -->

> **[Figura, página 29, descrita em texto a partir da imagem]**
>
> Tela: assistente, Conclusão da Parametrização
>
> Todas as etapas marcadas. "**Conclusão da Parametrização**
> A data de início de vigência prevista para o convênio é 19/02/2025.
> A partir desta data o Sistema Nacional NFS-e irá utilizar as informações configuradas e parametrizadas pela administração tributária municipal para o processamento dos DPS e geração de NFS-e, cuja incidência do ISSQN se dê no município de Bonfim/RR.
> A partir da ativação do convênio do município:
> 1. Todos os contribuintes do município que estiverem cadastrados no CNC NFS-e com permissão para emissão de NFS-e poderão emitir DPS para geração de NFS-e no Sistema Nacional NFS-e, desde que o município faça utilização do Emissores Públicos Nacionais.
> 2. O Painel Administrativo Municipal deixará de exibir o assistente de ativação do convênio e exibirá "painéis" para acompanhamento das informações e gestão pela administração fiscal do município;
> 3. O Painel Administrativo Municipal passará a manter histórico de todas as mudanças realizadas nas parametrizações municipais;
> 4. As funcionalidades "Excluir alíquota" e "Remover Código de Tributação Municipal", que estão disponíveis durante o processo de ativação do convênio, não serão mais exibidas. Com o convênio ativado, ao invés de excluir uma alíquota, o gestor municipal deverá definir uma data final de vigência para a mesma, devendo fazer o mesmo procedimento para os códigos de tributação municipal.
> Após a conclusão da parametrização, o Sistema Nacional NFS-e irá aguardar a chegada da data de expectativa informada para ativação automática do convênio. Até um dia antes desta data, será possível editar/atualizar os parâmetros, caso seja necessário."
> Aviso: "A data de expectativa para o início de vigência deste convênio é inferior à data atual. Para conclusão da parametrização, esta data deve ser igual ou superior à data atual. Entre em contato com o Comitê Gestor do Sistema Nacional NFS-e para solicitar a alteração desta data de expectativa para início de vigência do convênio."
>
> Botão `Concluir Parametrização` (desabilitado).

Figura 16 – Página final da parametrização

3.1. Informações do Município

<!-- figura 363ef57f2c19 -->

> **[Figura, página 29, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas do assistente
>
> Todas marcadas, atual Informações do Município: Informações do Município; Legislação para o ISSQN; Configuração do Convênio; Parametrização de Eventos; Parametrização dos Serviços; Cadastro de Contribuintes; Regimes Especiais de Tributação; Retenções do ISSQN; Benefícios Municipais; Conclusão da Parametrização.

O sistema será direcionado para a tela que contém as informações básicas relativas ao município

como:

• Identificação (Nome e Complemento) - este campo é exibido no cabeçalho do DANFS-e, para

identificação do Município. O tamanho máximo que pode assumir é de 56 caracteres e

normalmente é preenchido com “Prefeitura Municipal de XXX”;

• Complemento - neste campo, pode ser inserido para exibição no DANFS-e o nome do

departamento responsável pela administração do ISSQN no município. O tamanho máximo que

pode assumir é de 32 caracteres;

29


<!-- página 30 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

• Endereço - caso seja interesse da ATM, o endereço para atendimentos relativos ao ISSQN e

à NFS-e no município poderá ser informado e exibido no DANFS-e. Neste caso, a ATM deverá

preencher os campos relativos são endereço: CEP, logradouro, número, complemento e bairro;

• Contato e Informações - poderão ser inseridos os dados relativos ao e-mail institucional, ao

telefone e ao website que são disponibilizados aos contribuintes para entrarem em contato com a

ATM para tirar dúvidas quanto ao ISSQN e à NFS-e; e

• Brasão - caso deseje, a ATM poderá inserir o brasão da prefeitura para exibição no DANFS-e.

Para isso deverá selecionar a imagem do brasão através tela exibida quando da seleção do ícone

.

• Preencher todas as informações requisitadas e, ao final, .

<!-- figura 5662aee61fa6 -->

> **[Figura, página 30, descrita em texto a partir da imagem]**
>
> Tela: Dados do Município com endereço preenchido
>
> **IDENTIFICAÇÃO**: `Nome*`, `Complemento`.
> **ENDEREÇO**: "O endereço abaixo é referente ao local de atendimento presencial do município para os assuntos referentes ao ISSQN e à Nota Fiscal de Serviços Eletrônica. Os campos Logradouro, Número, Complemento e Bairro são exibidos no cabeçalho das DANFSE emitidas pelo município." `CEP`: 35.450-000; `Município`; `Logradouro`: AVENIDA QUEIROZ JUNIOR; `Bairro`: PRAIA; `Número`: 635; `Complemento`.

Figura 16 – Informações sobre o município, que serão exibidas na NFS-e.

30


<!-- página 31 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 6d3bb8cfcec4 -->

> **[Figura, página 31, descrita em texto a partir da imagem]**
>
> Tela: contato e brasão do município
>
> **CONTATO E INFORMAÇÕES**: "Informe nos campos abaixo um e-mail, um telefone e um website pelos quais os contribuintes locais possam tirar suas dúvidas relacionadas ao ISSQN e à Nota Fiscal de Serviços Eletrônica." Campos `E-mail` (dado de exemplo), `Telefone`, `Website`.
> **BRASÃO** (imagem da Prefeitura de Divinópolis): "O brasão informado neste campo aparecerá em todos os DANFSe emitidos pelo Sistema Nacional da NFS-e cujo município de emissão seja Divinópolis/MG. Para um melhor aproveitamento do espaço reservado para o brasão no DANFSe e otimizar a sua exibição, observe as seguintes orientações:
> 1. A imagem deve conter uma das seguintes extensões: ".jpg", ".jpeg", ".gif", ".png";
> 2. O tamanho ideal da imagem é de 192x192 pixels (utilizar a mesma proporção para evitar distorções);
> 3. O arquivo informado deve ter no máximo 60 Kb;
> 4. Dê preferência para imagens com fundo branco ou transparente."
> Campo `Novo brasão` ("Selecione uma imagem e em seguida clique em Salvar..."); caixa `Excluir o brasão atual`.

Figura 17- Informações de contato e inserção do brasão da prefeitura no sistema.

<!-- figura e73121e1aa00 -->

> **[Figura, página 31, descrita em texto a partir da imagem]**
>
> Texto: requisitos do arquivo do brasão
>
> **Atenção:** "Só será permitida a seleção de arquivos que satisfaçam os seguintes requisitos:
> - A imagem deverá estar em algum dos seguintes formatos: ".jpg", ".jpeg", ".gif", ".png";
> - O tamanho ideal da imagem é de 192x192 pixels;
> O arquivo informado deve ter no máximo 60 Kb."

Caso a ATM deseje apenas excluir o brasão atual, deverá selecionar a caixa “Excluir o brasão atual”.

Estas informações municipais serão utilizadas para compor a DANFSe (Documento Auxiliar de Nota

Fiscal de Serviço Eletrônica), junto com as informações das NFS-e em que o município for emissor.

Uma vez realizadas todas as alterações, o botão “Salvar e continuar” disponibilizado ao final da página

deverá ser selecionado. Será então exibida uma mensagem de confirmação das alterações e a página é

atualizada.

<!-- figura 08b678d002a9 -->

> **[Figura, página 31, descrita em texto a partir da imagem]**
>
> Texto: avisos sobre campos obrigatórios e ajuda
>
> **Atenção:** "Todos os itens de preenchimento obrigatório são sinalizados com * ."
>
> **Atenção:** "Caso haja alguma dúvida a respeito de um item a ser preenchido o ícone (?) deverá ser selecionado e o sistema abrirá a descrição/orientação disponibilizada Todos os itens de preenchimento obrigatório são sinalizados com."

31


<!-- página 32 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.2. Legislação para o ISSQN

<!-- figura 1a9740ceeaf1 -->

> **[Figura, página 32, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas, "Legislação para o ISSQN" atual
>
> Etapas (todas marcadas): Informações do Município; `Legislação para o ISSQN`; Configuração do Convênio; Parametrização de Eventos; Parametrização dos Serviços; Cadastro de Contribuintes; Regimes Especiais de Tributação; Retenções do ISSQN; Benefícios Municipais; Conclusão da Parametrização.

O cadastro de legislação possibilita ao município registrar sua legislação, que fundamenta todas as

definições/alterações de parâmetros do convênio municipal. Sempre que uma manutenção nos parâmetros

for realizada, será necessário informar qual a legislação que a sustenta.

<!-- figura 781d5de2ce03 -->

> **[Figura, página 32, descrita em texto a partir da imagem]**
>
> Tela: Legislação para o ISSQN (Município de Itabirito/MG)
>
> "Expectativa para início de vigência: 27/01/2022". Aviso: "O cadastro de legislação possibilita ao município registrar sua legislação, que fundamenta todas definições/alterações de parâmetros do convênio municipal. Sempre que uma manutenção nos parâmetros for realizada, será necessário informar qual a legislação que a sustenta. A Lei Complementar 116/2003 está cadastrada por padrão para todos municípios, mas para maior detalhamento e organização das informações dos parâmetros municipais no Sistema Nacional NFS-e, é adequado que haja o cadastro da legislação local do município, pertinente ao negócio de que trata o convênio."
> Botão `+ Novo`, busca "Pesquisa por número da lei, ano ou descrição".
>
> | Identificador | Tipo | Número | Ano | Descrição | Início vigência | Fim vigência |
> |---|---|---|---|---|---|---|
> | 31319010100001 | Lei Complementar | 116 | 2003 | Dispõe sobre o Imposto Sobre Serviços de Qualquer Natureza, de competência dos Municípios ... | 31/07/2003 | - |
>
> "Total de 1 registro".

Figura 18 - Tela de informações a respeito da Legislação do ISSQN.

Esta funcionalidade permite que o parametrizador registre e catalogue a legislação tributária referente

ao ISSQN. Por padrão o assistente de parametrização do painel municipal já vem com a LC 116/03 cadastrada

para todo município conveniado.

O gestor municipal pode adicionar cada uma das suas normas tributárias locais referentes ao ISSQN

em que estão descritos os itens de parâmetros que serão registrados na parametrização do painel municipal.

O sistema não realiza nenhuma consistência das informações acerca da legislação que for incluída no

painel municipal bem como a correta utilização nos parâmetros que forem realizados pelo gestor municipal. A

integridade e exatidão dos dados inseridos das legislações e o uso delas no registro dos parâmetros é

responsabilidade do município.

Cada norma incluída no cadastro tem um identificador único. O identificador tem a seguinte regra de

formação: 7 dígitos para o código do município, 2 dígitos para o tipo de parâmetro e 5 dígitos sequenciais

únicos por município/parâmetro;

________________________________________________________________________________________________

Sempre que uma manutenção nos parâmetros for realizada, será necessário informar qual a legislação

pertinente.

________________________________________________________________________________________________

32


<!-- página 33 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.2.1. Consultar Legislação

Na tela inicial da “Legislação para o ISSQN” há a lista paginada com a relação de todas as legislações

já cadastradas anteriormente. Há ainda a opção para incluir uma nova legislação.

É possível realizar consultas sobre a legislação já cadastrada, informando, na barra de busca, o número, o

ano ou a descrição da legislação e clicando na lupa .

<!-- figura 9905703f6d95 -->

> **[Figura, página 33, descrita em texto a partir da imagem]**
>
> Tela: Legislação para o ISSQN com menu da linha
>
> Aviso sobre o cadastro de legislação (LC 116/2003 cadastrada por padrão). Botão `+ Novo`, busca. Linha: 14001590100002 [?] | Decreto | 1 | 2022 | Decreto municipal para implantação da NFS-e | 16/09/20[..]. Menu: `Editar`, `Excluir`, `Ver vínculos`. Botões `< Voltar`, `Avançar >`.

Figura 19 - Tela de informações a respeito da Legislação do ISSQN com menu ”Editar”, “Excluir” e “Ver

Vínculos”.

3.2.2. Incluir Legislação

Para iniciar a inclusão da legislação municipal ou uma nova legislação a qualquer momento, deve-se

clicar em . A Lei Complementar 116/2003 está cadastrada por padrão para todos os municípios, mas

para maior detalhamento e organização das informações dos parâmetros municipais no Sistema Nacional

NFS-e, é adequado que haja o cadastro da legislação local do município, pertinente ao negócio de que trata

o convênio.

<!-- figura b95a113ca6c5 -->

> **[Figura, página 33, descrita em texto a partir da imagem]**
>
> Tela: Legislação para o ISSQN - cabeçalho
>
> Aviso: "O cadastro de legislação possibilita ao município registrar sua legislação, que fundamenta todas definições/alterações de parâmetros do convênio municipal. Sempre que uma manutenção nos parâmetros for realizada, será necessário informar qual a legislação que a sustenta. A Lei Complementar 116/2003 está cadastrada por padrão para todos municípios, mas para maior detalhamento e organização das informações dos parâmetros municipais no Sistema Nacional NFS-e, é adequado que haja o cadastro da legislação local do município, pertinente ao negócio de que trata o convênio."
> Botão `+ Novo`, busca por número da lei, ano ou descrição.

Figura 20 - Tela de informações a respeito da Legislação do ISSQN

33


<!-- página 34 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Abrirá a página para o Cadastro de Legislação Municipal.

<!-- figura 6532a11ff07a -->

> **[Figura, página 34, descrita em texto a partir da imagem]**
>
> Tela: Cadastro de Legislação Municipal
>
> **IDENTIFICAÇÃO**: `Tipo*` (lista), `Número*`, `Ano*`, `Data da publicação*`, `Descrição*` ("Total de caracteres: 0 / 500"), `Link`.
> **PERÍODO DE VIGÊNCIA**: `Data de início da vigência*`, `Data do fim da vigência`.
> Botões `Cadastrar`, `Cancelar`.

Figura 21 - Página de cadastro de um novo ato normativo.

A) Tipo:

Ao selecionar esse campo, é disponibilizada uma lista de possíveis tipos de atos normativos a serem

cadastrados. A ATM deverá selecionar o que deseja inserir no sistema.

<!-- figura eb82379defe1 -->

> **[Figura, página 34, descrita em texto a partir da imagem]**
>
> Tela: lista "Tipo*" da legislação
>
> Opções (há barra de rolagem): Selecione...; Lei Complementar; Lei Ordinária; Decreto; Portaria; Resolução.

Figura 22 - Tipos de atos normativos disponíveis para seleção.

B) Número

Uma vez selecionado o tipo do ato normativo, deverá ser inserido o seu número identificador. Por exemplo: ao

cadastrar a Lei 9.430, o tipo selecionado deverá ser “Lei Ordinária” e o número, “9430”.

34


<!-- página 35 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 8c0acbd3d7a1 -->

> **[Figura, página 35, descrita em texto a partir da imagem]**
>
> Texto: aviso de campo numérico
>
> **Atenção:** "Esse campo só admite a inserção de números."

C) Ano:

Além do número, o ano do ato deverá também ser editado para a sua correta identificação.

D) Data da Publicação

Nesse campo deverá ser inserida a data da publicação do ato nos meios de publicação oficiais do município.

E) Descrição

Nesse campo deverá ser inserida uma breve descrição sobre o assunto a que se destina o ato normativo. São

essas informações que ficarão visíveis e permitirão a correta identificação do ato pela ATM e pelos

contribuintes.

F) Link

Nesse campo poderá (campo não obrigatório) ser inserido o link para ter acesso à página na internet para

acesso ao ato normativo que está sendo cadastrado.

G) Data de início da vigência

Nesse campo deverá ser inserida a data da efetiva entrada em vigor do ato normativo.

<!-- figura 591fd2fa25aa -->

> **[Figura, página 35, descrita em texto a partir da imagem]**
>
> Texto: aviso sobre a data de vigência
>
> **Atenção:** "A data inserida neste campo deverá ser igual ou superior à data da publicação, descrita no item D."

Para finalizar o cadastro, o botão deverá ser selecionado no final da página. Será então

exibida uma mensagem de confirmação do cadastramento do ato e este já poderá ser visualizado na página

de Legislação.

O painel retornará a página da Legislação para o ISSQN, clicar em para ir para a

Configuração do Convênio, ou clique em qualquer uma das opções da lista de parâmetros.

O sistema, por padrão, adotará um número identificador para cada legislação cadastrada, o qual será

utilizado nas demais funcionalidades do sistema.

35


<!-- página 36 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura a139eb84eb1f -->

> **[Figura, página 36, descrita em texto a partir da imagem]**
>
> Tela: legislação cadastrada com sucesso
>
> Aviso: "A nova legislação municipal foi cadastrada com sucesso." Texto explicativo do cadastro de legislação (LC 116/2003 por padrão). Linha: 25146510100001 | Lei Ordinária | 3131 | 2025 | Lei de implementação do ISS | Início vigência 01/01/2025 | Fim vigência -. "Total de 1 registro". Botões `< Voltar`, `Avançar >`.

Figura 23 - Mensagem de confirmação do cadastramento do ato normativo e visualização da lista da Legislação

cadastrada.

36


<!-- página 37 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.3. Configuração do Convênio

<!-- figura a0ebfdaa0a2c -->

> **[Figura, página 37, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas, "Configuração do Convênio" atual
>
> Etapas (todas marcadas): Informações do Município; Legislação para o ISSQN; `Configuração do Convênio`; Parametrização de Eventos; Parametrização dos Serviços; Cadastro de Contribuintes; Regimes Especiais de Tributação; Retenções do ISSQN; Benefícios Municipais; Conclusão da Parametrização.

As configurações do convênio municipal são relativas à aderência aos Módulos do Sistema Nacional da

NFS-e, ou seja, o município irá informar sobre o uso do Sistema Nacional, informando:

• Se o município irá utilizar o Módulo Ambiente de Dados Nacional?

• Se o município irá utilizar os Emissores Públicos Nacionais (API, Móvel e Web)?

• Qual origem das informações dos contribuintes o município irá utilizar - base de contribuintes

(CNC ou Cadastros CPF/CNPJ da RFB)?

• Se o município irá utilizar o Módulo de Apuração Nacional?

• Se o município permite aproveitamento de Créditos disponíveis no Painel de Créditos?

Caso opte por não utilizar todos os módulos do sistema nacional ofertados, o município pode escolher

alguns deles para uso, conforme possibilidades definidas no painel administrativo.

Se a opção for pelos cadastros RFB, somente os contribuintes cujos endereços estejam registrados

no próprio município, nos cadastros CPF ou CNPJ, poderão emitir NFS-e pelo município.

Na primeira versão, os municípios podiam adotar o Sistema Nacional da NFS-e de duas formas:

1. Sistema próprio do município: emite a NFS-e localmente, converte para o layout nacional e

compartilha com o Ambiente de Dados Nacional (ADN).

2. Emissor Nacional: emite diretamente no sistema nacional, com os dados sendo recebidos pelo ADN.

Até então, não era permitido o uso simultâneo dos dois sistemas para uma mesma competência por um

município, o que impedia uma migração gradual. Essa limitação técnica havia sido definida para evitar

conflitos na emissão de documentos fiscais.

Como consequência:

• Municípios não podiam migrar aos poucos para o Emissor Nacional.

• Isso poderia gerar dificuldades operacionais, dúvidas e sobrecarga de suporte.

• Também não era possível manter o compartilhamento de NFS-e anteriores à migração.

Diante disso, surgiu a necessidade de permitir uma adoção faseada, por grupos de contribuintes,

mantendo o compartilhamento das NFS-e anteriores e reduzindo os impactos da mudança.

Uma nova funcionalidade foi criada para permitir que os municípios controlem quais contribuintes

devem emitir a NFS-e em cada sistema (próprio ou nacional), em momentos distintos. Isso possibilita uma

migração gradual e planejada, por fases, reduzindo impactos para os contribuintes e para a administração

municipal.

37


<!-- página 38 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Como cada município pode adotar estratégias diferentes, serão apresentadas propostas específicas

para cada cenário.

Poderão ser realizadas alterações na Configuração do Convênio e no cadastro de contribuinte local (ver

item 3.6. Cadastro de Contribuintes).

No Painel Municipal da NFS-e, foi alterado parâmetro do grupo "EMISSORES PÚBLICOS NACIONAIS

(WEB, MOBILE, API)" para que possa ser autorizado antecipadamente o uso dos Emissores Públicos

Nacionais por todos os contribuintes optantes pelo Simples Nacional estabelecidos no território, com base nas

informações cadastrais do CNPJ:

2)

<!-- figura 7c9d386cbd19 -->

> **[Figura, página 38, descrita em texto a partir da imagem]**
>
> Tela: pergunta sobre a situação padrão de emissão
>
> "A situação padrão de emissão se aplica à todos os contribuintes ou apenas aos contribuintes do Simples Nacional (ME/EPP)?*": Todos os Contribuintes; Apenas enquadrados no Simples Nacional (ME/EPP) (marcada).

Para os municípios que já utilizam os Emissores Nacionais para todos os seus contribuintes, não há

qualquer alteração.

A alteração busca garantir a continuidade e evitar dúvidas e possíveis dificuldades operacionais na

emissão de notas fiscais a partir de 1º de novembro de 2026, quando todas as empresas optantes pelo Simples

Nacional passarão a emitir suas Notas Fiscais de Serviços eletrônicas (NFS-e) exclusivamente por meio do

Emissor Nacional, seja pelo portal web, aplicativo móvel ou API.

Poderão ser realizadas alterações no cadastro de contribuinte local para que sejam informados

contribuintes enquadrados no Simples Nacional para os quais o município não deseje conceder permissão

para a emissão pelos Emissores Nacionais (ver item 3.6. Cadastro de Contribuintes).

<!-- figura 95807d5d5e45 -->

> **[Figura, página 38, descrita em texto a partir da imagem]**
>
> Tela: Configuração do Convênio (ADN e Emissores Públicos)
>
> **AMBIENTE DE DADOS NACIONAL (ADN NFS-E)**: "O Módulo Ambiente de Dados Nacional NFS-e (ADN) funciona como um repositório nacional de documentos fiscais eletrônicos – DF-e (NFS-e nacional e Eventos de NFS-e, Créditos, Débitos e Apuração). O ADN fornece a API para recepção dos DF-e compartilhados pelos municípios conveniados ao SN NFS-e e também a API para distribuição destes documentos para os respectivos municípios de interesse. A utilização deste módulo é obrigatória para todos os convênios."
> - "O município irá utilizar o Módulo Ambiente de Dados Nacional?*": Sim (marcada); Não (desabilitada).
>
> **EMISSORES PÚBLICOS NACIONAIS (WEB, MOBILE, API)**: "Os Emissores Públicos Nacionais são: 1. Sefin Nacional NFS-e - Módulo composto por várias API de consulta, recepção, validação e autorização dos DF-e enviados pelos contribuintes; 2. Emissor Público Nacional NFS-e - Web - Módulo para web que realiza a emissão de NFS-e, Consulta NFS-e emitidas e recebidas, emissão de Eventos de NFS-e, dentre outras funcionalidades; 3. Emissor Público Nacional NFS-e - Mobile - Versão móvel do Emissor Público Nacional NFS-e que permite a emissão de NFS-e simplificada via dispositivos móveis."
> - "O município irá utilizar os Emissores Públicos Nacionais (API, Móvel e Web)?*": Sim (marcada); Não.
> - "Qual é a situação padrão para emissão dos contribuintes, com endereço no município, do cadastro CNPJ da RFB?*": Habilitado (marcada); Não Habilitado.
> - "A situação padrão de emissão se aplica à todos os contribuintes ou apenas aos contribuintes do Simples Nacional (ME/EPP)?*": Todos os Contribuintes; Apenas enquadrados no Simples Nacional (ME/EPP) (marcada).

38


<!-- página 39 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Figura 24 – Versão 1.2 - Página de configuração das informações a respeito do convênio municipal com a

NFS-e.

Mais informações sobre cada campo podem ser encontradas colocando o cursor do mouse no ponto

de interrogação (?).

3.3.1. Ambiente de Dados Nacional (ADN NFS-e)

Ambiente de Dados Nacional da NFS-e (ADN/NFS-e) é o repositório que assegura a integridade e a

disponibilidade das informações constantes nos documentos fiscais. Atua na distribuição e compartilhamento

dos documentos entre os Municípios e contribuintes.

A adesão municipal ao ADN é obrigatória na assinatura do termo de adesão ao convênio. O ADN

destina-se ao compartilhamento das informações das NFS-e emitidas pelo Município em seus emissores

próprios ou fazendo uso dos emissores públicos nacionais (Web, Mobile, API).

3.3.2. Emissores Públicos Nacionais (web, mobile, API)

Nesse campo o representante municipal deverá informar se o Município irá utilizar os emissores públicos

disponibilizados pelo Sistema Nacional da NFS-e: versão web, aplicativo de dispositivos móveis e Application

Programming Interface (API).

<!-- figura a6360f609935 -->

> **[Figura, página 39, descrita em texto a partir da imagem]**
>
> Texto: avisos sobre uso dos emissores públicos e MEI
>
> **Atenção:** "Caso o Município decida pela utilização dos emissores públicos, não poderá utilizar seus emissores próprios. Contudo, **futuramente**, os Municípios, que utilizam emissores próprios, poderão direcionar determinados contribuintes para utilizar o emissor nacional, de modo exclusivo. Ou seja, não se admitirá que um mesmo contribuinte utilize simultaneamente emissor próprio e nacional."
>
> **Atenção:** "Para o MEI, segundo a Resolução CGSN 169/2022, a partir de janeiro de 2023 será obrigatória a utilização do emissor nacional, independentemente da escolha do Município pelo seu emissor próprio. Essa disposição não será configurável pelo Painel Administrativo Municipal."

Deve-se ler com atenção cada uma das informações requisitadas e marcar todos os campos

obrigatórios. O sistema verifica se as informações obrigatórias para a configuração do convênio foram

preenchidas;

Feitas as devidas opções, basta selecionar o botão no canto inferior direito da página.

39


<!-- página 40 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.4. Parametrização de Eventos

<!-- figura bc975a2a1319 -->

> **[Figura, página 40, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas, "Parametrização de Eventos" atual
>
> Etapas (todas marcadas): Informações do Município; Legislação para o ISSQN; Configuração do Convênio; `Parametrização de Eventos`; Parametrização dos Serviços; Cadastro de Contribuintes; Regimes Especiais de Tributação; Retenções do ISSQN; Benefícios Municipais; Conclusão da Parametrização.

Esta página é dedicada à parametrização de Eventos de Cancelamento de NFS-e e Substituição de

NFS-e.

<!-- figura 84a2437562bf -->

> **[Figura, página 40, descrita em texto a partir da imagem]**
>
> Tela: assistente, Parametrização de Eventos - Cancelamento de NFS-e
>
> Menu "Eventos": `Cancelamento de NFS-e`, `Substituição de NFS-e`.
> **Cancelamento de NFS-e**
> - "Existe um prazo máximo para o cancelamento de uma NFS-e?*": Sim; Não.
> - "Existe restrição de valor para o cancelamento de uma NFS-e?*": Sim; Não.
> - "É permitido cancelar uma NFS-e onde o Tomador não foi identificado?*": Sim; Não.
> - Aviso: "A opção abaixo está ligada ao Módulo de Apuração Nacional (MAN), que não está disponível na versão atual do Sistema Nacional NFS-e."
> - "É permitido cancelar uma NFS-e com tributos recolhidos?": Sim (desabilitada); Não (marcada).

Figura 25 - Configuração de eventos da NFS-e de Nacional.

A definição da parametrização de Eventos de NFS-e no painel municipal insere as regras da legislação

municipal no que se refere ao “ciclo de vida” da NFS-e. Uma NFS-e pode ser cancelada ou substituída de

acordo com a legislação municipal.

Todos os municípios conveniados deverão parametrizar os Eventos de Cancelamento de NFS-e no

Sistema Nacional NFS-e.

Uma NFS-e que seja cancelada ou substituída no sistema próprio do município, para ser refletido este

cancelamento no sistema nacional, deverá ter o cancelamento ou substituição transcritos para o leiaute de

eventos padrão nacional e depois compartilhado com o ambiente de dados nacional. Este evento

compartilhado pelo município reflete um aspecto do ciclo de vida da nota fiscal de serviço que ocorreu no

município e foi, de alguma forma, aceito por ele. Cabe ao sistema nacional aceitar este documento realizando

validações estruturais e de negócio conforme as parametrizações do município para o documento

compartilhado. Uma vez validado o sistema irá consistir e refletir o cancelamento da NFS-e no sistema nacional

para que a informação esteja de acordo com a realidade da legislação municipal parametrizada no sistema

nacional. Caso a parametrização não esteja de acordo com os fatos ocorridos acerca do cancelamento da

NFS-e ou o sistema próprio do município está permitindo o cancelamento em desacordo com sua própria

legislação ou o município parametrizou equivocamente em relação à sua legislação. Será preciso analisar e

40


<!-- página 41 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

realizar os ajustes necessários para que o documento seja novamente compartilhado e validado para ser

consistido no ADN NFS-e, ou seja, o Evento de Cancelamento de NFS-e que for compartilhado por um

município será rejeito pelo sistema nacional se estiver em desacordo com a parametrização vigente deste

evento no momento do compartilhamento.

3.4.1. Cancelamento de NFS-e

A ATM deverá parametrizar no sistema todas as situações em que aceitará um pedido de

cancelamento da NFS-e Nacional. Caso o pedido esteja de acordo com essa parametrização, a nota poderá

ser cancelada de forma automatizada, via sistema.

Para as situações em que os parâmetros não sejam atendidos (exemplo: o prazo para solicitar foi

ultrapassado), a nota não será cancelada automaticamente, sendo que o emitente deverá submeter um pedido

de evento de análise fiscal para seu cancelamento. Por sua vez, se a ATM avaliar que é correto o pedido,

poderá deferir o cancelamento a nota.

<!-- figura 696adf32ec16 -->

> **[Figura, página 41, descrita em texto a partir da imagem]**
>
> Tela: assistente, Parametrização de Eventos - Cancelamento de NFS-e
>
> Menu "Eventos": `Cancelamento de NFS-e`, `Substituição de NFS-e`.
> **Cancelamento de NFS-e**
> - "Existe um prazo máximo para o cancelamento de uma NFS-e?*": Sim; Não.
> - "Existe restrição de valor para o cancelamento de uma NFS-e?*": Sim; Não.
> - "É permitido cancelar uma NFS-e onde o Tomador não foi identificado?*": Sim; Não.
> - Aviso: "A opção abaixo está ligada ao Módulo de Apuração Nacional (MAN), que não está disponível na versão atual do Sistema Nacional NFS-e."
> - "É permitido cancelar uma NFS-e com tributos recolhidos?": Sim (desabilitada); Não (marcada).

Figura 26 - Opções de parametrização sobre o cancelamento da NFS-e Nacional.

As parametrizações variam conforme a opção do município e devem ser definidas conforme abaixo:

1) Existe um prazo máximo para o cancelamento de uma NFS-e?

Se a ATM determinar um prazo máximo a partir da emissão da NFS-e em que ela possa ser cancelada,

deverá selecionar a opção “Sim” e em seguida inserir o prazo, em dias.

41


<!-- página 42 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura f0b33be3c176 -->

> **[Figura, página 42, descrita em texto a partir da imagem]**
>
> Tela: prazo máximo de cancelamento
>
> "Existe um prazo máximo para o cancelamento de uma NFS-e?*": Sim (marcada); Não. "Qual é o prazo máximo (em dias) para cancelamento de uma NFS-e?*": 45.

Figura 27 - Inserção do prazo máximo admitido para o cancelamento da NFS-e Nacional.

|  |  | O prazo máximo admitido pelo sistema para o cancelamento da NFS-e é de 2 (dois) anos, |  |
| --- | --- | --- | --- |
|  |  | ou seja, 730 dias. Se a ATM não estipular um prazo máximo para o cancelamento da NFS-e |  |
|  |  | Nacional, deverá selecionar a opção “Não”. Se a ATM não estipular um prazo máximo para |  |
|  |  | o cancelamento do documento fiscal, este passará a ser o limite máximo admitido pelo |  |
|  |  | sistema, qual seja, 2 (dois) anos, ou 730 dias. |  |

2) Existe restrição de valor para o cancelamento de uma NFS-e?

Neste campo a ATM deverá indicar se aceita o cancelamento da NFS-e até determinado valor, ou

seja, poderá inserir um valor máximo para o documento fiscal em que será aceito de modo automatizado o

pedido de seu cancelamento.

<!-- figura fdfdb5be82a4 -->

> **[Figura, página 42, descrita em texto a partir da imagem]**
>
> Tela: restrição de valor para cancelamento
>
> "Existe restrição de valor para o cancelamento de uma NFS-e?*": Sim (marcada); Não. "Qual é o valor máximo do serviço das NFS-e que podem ser canceladas?*": R$ 10.000,00.

Figura 28 - Determinação do valor máximo da NFS-e em que se aceita o cancelamento.

Se a ATM não estabelecer um valor máximo para o cancelamento da NFS-e, qualquer valor será aceito

pelo sistema, desde que as outras condições parametrizadas sejam respeitadas.

3) É permitido cancelar uma NFS-e onde o Tomador não foi identificado?

Em determinadas condições, uma nota pode ser emitida sem a identificação do tomador dos serviços.

No campo em análise, a ATM deverá indicar se aceitará o cancelamento das notas sem a identificação do

Tomador do Serviço (deverá selecionar “Sim” caso aceite este tipo de cancelamento e “Não”, em caso

contrário)

42


<!-- página 43 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 6f9ccd5578a8 -->

> **[Figura, página 43, descrita em texto a partir da imagem]**
>
> Tela: cancelamento sem tomador identificado
>
> "É permitido cancelar uma NFS-e onde o Tomador não foi identificado?": Sim (marcada); Não.

Figura 30 - Opção de cancelamento da NFS-e sem identificação do Tomador.

4) É permitido cancelar uma NFS-e com tributos recolhidos?

A ATM deverá indicar também se aceita o cancelamento de uma NFS-e em que os tributos declarados

tenham sido pagos e recolhidos ao Fisco, podendo gerar restituições e compensações por parte da ATM.

Se a ATM aceitar o cancelamento supra descrito, a opção “Sim” deverá ser selecionada. Caso contrário,

seleciona-se a opção “Não”.

<!-- figura 8f4cef249bfb -->

> **[Figura, página 43, descrita em texto a partir da imagem]**
>
> Tela: cancelamento com tributos recolhidos
>
> "É permitido cancelar uma NFS-e com tributos recolhidos?": Sim (marcada); Não.

Figura 31 - Opção de cancelamento da NFS-e com tributos recolhidos.

Existem regras comuns e obrigatórias para todos os municípios relativas ao evento cancelamento de

NFS-e.

1. Não é possível cancelar uma NFS-e que esteja marcada com bloqueio de cancelamento;

2. Não há restrição para cancelamento de ofício de NFS-e;

Ao completar a etapa, clicar em . .

3.4.2. Substituição de NFS-e

Assim como nas configurações sobre cancelamento, a ATM deverá indicar as situações que aceitará

a substituição da NFS-e Nacional.

A substituição de nota ocorre com a ação de substituição de NFS-e pelo envio de nova DPS indicando

uma chave de acesso de NFS-e já existente no sistema. Ao receber uma DPS contendo uma chave de acesso

a ser substituída, o sistema cancela a NFS-e existente e gera uma nota substituta, vinculando os documentos

envolvidos (notas substituída e substituta).

Quando um contribuinte realiza a substituição de uma NFS-e, ocorrem duas ações por parte do

Sistema da NFS-e Nacional: a NFS-e antiga é cancelada e substituída pela nova enviada ao sistema.

Além das configurações parametrizadas por cada Município, o sistema possui regras gerais, comuns a todos

os conveniados:

43


<!-- página 44 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

1. É permitida a substituição nos casos de enquadramento/desenquadramento do Simples Nacional, sem

limite de prazo;

2. Não é permitida a substituição das NFS-e que estejam canceladas (por qualquer motivo);

3. Não é permitida a substituição das NFS-e que estejam bloqueadas pela administração municipal.

A modelagem de substituição de NFS-e no sistema nacional ocorre em dois processos, a primeira é a

substituição da NFS-e existente por uma substituta e a segunda o cancelamento da NFS-e substituída.

Um processo não existe sem o outro e as regras para substituição de NFS-e são a causa da realização

ou não de um evento de cancelamento de NFS-e por substituição.

Dessa forma, as regras do município existentes para a substituição de NFS-e devem ser definidas para

a substituição de NFS-e, que somente é concluída com o cancelamento por substituição de NFS-e, tratado

como um evento no sistema nacional. Assim, amplia-se o conceito de substituição de NFS-e como um evento

dentro do sistema nacional e o município deve definir suas regras na parametrização de eventos do painel

municipal, conforme abaixo.

Uma vez acessada a página de configuração das regras sobre substituição as seguintes opções são

mostradas na tela:

<!-- figura 18442de7b8a7 -->

> **[Figura, página 44, descrita em texto a partir da imagem]**
>
> Tela: assistente, Parametrização de Eventos - Substituição de NFS-e
>
> Menu "Eventos": Cancelamento de NFS-e; `Substituição de NFS-e` (destacado).
> **Substituição de NFS-e**
> - "Existe um prazo máximo para a substituição de uma NFS-e?*": Sim; Não (marcada).
> - "É permitido substituir uma NFS-e onde os não-emitentes não foram identificados?*": Sim; Não (marcada).
> - "É permitido alterar as informações dos não-emitentes na NFS-e substituta?*": Sim; Não (marcada).
> - Aviso: "A opção abaixo está ligada ao Módulo de Apuração Nacional (MAN), que não está disponível na versão atual do Sistema Nacional NFS-e."
> - "É permitido substituir uma NFS-e com tributos recolhidos?": Sim (desabilitada); Não (marcada).
>
> Botões `< Voltar`, `Salvar e Avançar >`.

Figura 32 - Informações exigidas a respeito da substituição da NFS-e.

1. Existe um prazo máximo para a substituição de uma NFS-e?

Se a ATM determinar um prazo máximo a partir da emissão da NFS-e em que ela possa ser

substituída, deverá selecionar a opção “Sim” e em seguida inserir o prazo, em dias.

44


<!-- página 45 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 483b5e4001fa -->

> **[Figura, página 45, descrita em texto a partir da imagem]**
>
> Tela: prazo máximo de substituição
>
> Título "Substituição". "Existe um prazo máximo para a substituição de uma NFS-e?*": Sim (marcada); Não. "Qual é o prazo máximo (em dias) para substituição de uma NFS-e?*": 30.

Figura 33 - Parametrização do prazo admitido para a substituição de uma NFS-e.

<!-- figura 391521a89fea -->

> **[Figura, página 45, descrita em texto a partir da imagem]**
>
> Texto: limite do prazo de substituição
>
> **Atenção:** "O prazo máximo admitido pelo sistema para a substituição da NFS-e é de 2 (dois) anos, ou seja, 730 dias. Se a ATM não estipular um prazo máximo para a substituição da NFS-e, deverá selecionar a opção "Não". Nesse caso, o prazo será o limite máximo admitido pelo sistema, qual seja, 2 (dois) anos, ou 730 dias."

2. É permitido substituir uma NFS-e onde os não-emitentes não foram identificados?

Neste item a ATM deverá indicar se permitirá a substituição de documentos fiscais em que os não emitentes

não são identificados.

Por exemplo, a ATM permitirá a substituição de uma NFS-e emitida pelo prestador em que o

Tomador/intermediário não foram identificados? Se a resposta for positiva, a opção “Sim” deverá ser

selecionada, caso contrário, “Não”.

<!-- figura 3903730261cc -->

> **[Figura, página 45, descrita em texto a partir da imagem]**
>
> Tela: substituição sem não emitentes identificados
>
> "É permitido substituir uma NFS-e onde os não emitentes não foram identificados?": Sim (marcada); Não.

Figura 34 - Opções sobre a substituição de NFS-e em que os não emitentes não foram identificados.

3. É permitido alterar as informações dos não-emitentes na NFS-e substituta?

A ATM deverá indicar se permite que as informações relativas aos não emitentes da NFS-e sejam

alteradas. Em caso positivo, a opção “Sim” deverá ser selecionada e viabilizará que determinadas

informações sejam alteradas.

Caso não deseje permitir tais alterações, a ATM deverá selecionar a opção “Não”.

<!-- figura 1f9d406dc8f5 -->

> **[Figura, página 45, descrita em texto a partir da imagem]**
>
> Tela: alteração dos não emitentes na substituta
>
> "É permitido alterar as informações dos não emitentes na NFS-e substituta?": Sim; Não (marcada).

Figura 35 - Opções de alteração das informações dos não emitentes da NFS-e.

45


<!-- página 46 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

4. É permitido substituir uma NFS-e com tributos recolhidos?

Neste item a ATM deverá indicar se permite a substituição de NFS-e cujos tributos já tenham sido pagos e

recolhidos. Caso tal evento seja permitido, deverá selecionar a opção “Sim” e caso contrário, “Não”.

<!-- figura 97b717bf8c59 -->

> **[Figura, página 46, descrita em texto a partir da imagem]**
>
> Tela: substituição com tributos recolhidos
>
> "É permitido substituir uma NFS-e com tributos recolhidos?": Sim; Não (marcada).

Figura 36 - Opções de substituição de uma NFS-e com tributos recolhidos.

<!-- figura 91af3d597500 -->

> **[Figura, página 46, descrita em texto a partir da imagem]**
>
> Texto: efeito da opção "Sim"
>
> **Atenção:** "Ao selecionar a opção "Sim", a ATM aceita a possibilidade de gerar um valor a restituir ou a compensar ao contribuinte."

Uma vez marcadas todas as opções, o botão deverá ser acionado no final da página.

46


<!-- página 47 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.5. Parametrização dos Serviços

<!-- figura 159ed1727c00 -->

> **[Figura, página 47, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas, "Parametrização dos Serviços" atual
>
> Etapas (todas marcadas): Informações do Município; Legislação para o ISSQN; Configuração do Convênio; Parametrização de Eventos; `Parametrização dos Serviços`; Cadastro de Contribuintes; Regimes Especiais de Tributação; Retenções do ISSQN; Benefícios Municipais; Conclusão da Parametrização.

Esta página possui a Lista de Serviços do Sistema Nacional NFS-e, organizada pelos itens da LC116/03

e subitens (que são os próprios subitens da LC116/03 na íntegra ou desdobrados em um ou mais para melhor

administração do município no Sistema Nacional NFS-e). Os parâmetros municipais devem ser administrados

diretamente nos subitens da lista ou, se o município assim optar, em códigos municipais de tributação criados

pelo próprio município abaixo dos subitens da lista de serviços nacionais.

Na tela de parametrização dos serviços, os representantes municipais poderão parametrizar

informações como alíquota, dedução/redução ou até mesmo acrescentar um código de tributação municipal

na lista de serviços.

Para avançar ao próximo passo do assistente de parametrização é necessário administrar todos os

subitens da lista ou códigos de tributação municipal que tenham sido criados pelo município.

<!-- figura 266b54304b83 -->

> **[Figura, página 47, descrita em texto a partir da imagem]**
>
> Tela: Parametrização de Serviços
>
> Aviso: "Logo abaixo, à esquerda, temos a Lista de Serviços do Sistema Nacional NFS-e, organizada pelos itens da LC116/03 e subitens (que são os próprios subitens da LC116/03 na íntegra ou desdobrados em um ou mais para melhor administração do município no Sistema Nacional NFS-e). Os parâmetros municipais devem ser administrados diretamente nos subitens da lista ou, se o município assim optar, em códigos municipais de tributação criados pelo próprio município abaixo dos subitens da lista de serviços nacionais.
> Ao clicar sobre os itens da lista de serviços, o painel do lado direito é atualizado com as informações do elemento selecionado.
> Para avançar ao próximo passo do assistente de parametrização é necessário administrar todos os subitens da lista ou códigos de tributação municipal que tenham sido criados pelo município."
>
> Botões `Upload de Serviços`, `Download lista de Serviços`, `Listar Pendências`.
> Árvore "Todos os Serviços": 01 - Serviços de Informática e congêneres; 02 - Serviços de pesquisas e desenvolvimento de qualquer natureza; 03 - Serviços prestados mediante locação, cessão de direito de uso e congêneres; 04 - Serviços de saúde, assistência médica e congêneres; 05 - Serviços de medicina e assistência veterinária e congêneres.
> Painel "Configuração da lista de serviços municipais": "Através da lista ao lado a administração municipal poderá gerenciar/parametrizar no Sistema Nacional da NFS-e todos os serviços existentes em sua legislação. A lista básica de serviços (comum a todos os municípios) contém todos os Itens e Subitens da LC 116/03, sendo que alguns destes Subitens foram especializados gerando o que no Sistema Nacional da NFS-e é denominado "desdobramento nacional". A junção dos Itens e Subitens da LC 116/03 com os desdobramentos nacionais formam o "Código de Tributação Nacional". A administração municipal pode optar por criar mais especializações para cada um dos [cortado]".

Figura 37 - Tela de Parametrização dos Serviços.

Ao parametrizar a lista de serviços, o representante municipal poderá preencher as informações na

web, na própria página de parametrização ou, caso prefira, poderá fazer o download do arquivo da lista de

serviços (ver item 3.5.4), preencher as informações exigidas, e posteriormente fazer o upload do arquivo na

web.

3.5.1. Lista de Serviços – Conceitos e Modelagem

O Sistema Nacional NFS-e utiliza uma lista de serviços com subitens “desdobrados” dos subitens da lista

de serviços anexa à LC 116/03, ou seja, o “desdobro” é um subitem que corresponde exatamente ou se deriva

47


<!-- página 48 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

de um subitem da lista de serviços anexa à LC 116/03. Através da lista disponibilizada, a administração

municipal poderá gerenciar/parametrizar no Sistema Nacional da NFS-e todos os serviços existentes em sua

legislação.

a) Conceito dos Subitens “Desdobrados” para o Sistema Nacional NFS-e

O Sistema Nacional NFS-e utiliza uma lista de serviços com subitens “desdobrados” dos subitens da

lista de serviços anexa à LC 116/03, ou seja, o “desdobro” é um subitem que corresponde exatamente ou se

deriva de um subitem da lista de serviços anexa à LC 116/03. Deve-se dizer que a lista de serviços do sistema

nacional é exatamente a lista de serviços anexa à LC 116/03 em todo seu conteúdo adicionada à lista nacional

o código “990101 - Serviços sem a incidência de ISSQN e ICMS”. Apenas usou-se um artifício de

desdobramento, desmembramento de alguns subitens que são mais extensos ou conjugam uma ou mais

atividades com intuito de haver uma maior flexibilização para os municípios conveniados.

Como exemplos, a lista de serviços anexa à LC 116/03 possui o subitem 1.06 – Assessoria e consultoria

em informática. Na lista de serviços utilizada no Sistema Nacional NFS-e, que consta no AnexoB-

ListasServNac_NBS-SNNFSe_v0.2.xlsx (anexo que tem a lista de serviços “desdobrada” utilizada pelo Sistema

Nacional NFS-e), este subitem que também é considerado um desdobro, foi derivado da lista anexa à LC 116

e corresponde exatamente ao mesmo subitem 1.06 existente nesta listagem.

Já o subitem 7.02 – Execução, por administração, empreitada ou subempreitada, de obras de

construção civil, hidráulica ou elétrica e de outras obras semelhantes, inclusive sondagem, perfuração de

poços, escavação, drenagem e irrigação, terraplanagem, pavimentação, concretagem e a instalação e

montagem de produtos, peças e equipamentos (exceto o fornecimento de mercadorias produzidas pelo

prestador de serviços fora do local da prestação dos serviços, que fica sujeito ao ICMS) da LC 116, foi

“desdobrada” em dois subitens de serviços que constam no AnexoB-ListasServNac_NBS-SNNFSe_v0.2.xlsx,

ou seja, o subitem 7.02 da LC 116/03 foi subdividido para contemplar separadamente em um subitem a

atividade de Execução por Administração e no outro subitem a atividade de Execução por Empreitada ou

Subempreitada, ambas as atividade sendo realizadas para os mesmos tipos de serviços descritos no subitem

original. Abaixo segue a descrição dos dois subitens “desdobrados” derivados do subitem 7.02 da lista de

serviços anexa à LC 116/03 para exemplificar a explicação dada.

7.02.01 – Execução, por administração, de obras de construção civil, hidráulica ou elétrica e de outras obras

semelhantes, inclusive sondagem, perfuração de poços, escavação, drenagem e irrigação, terraplanagem,

pavimentação, concretagem e a instalação e montagem de produtos, peças e equipamentos (exceto o

fornecimento de mercadorias produzidas pelo prestador de serviços fora do local da prestação dos serviços,

que fica sujeito ao ICMS).

7.02.02 – Execução, por empreitada ou subempreitada, de obras de construção civil, hidráulica ou elétrica e

de outras obras semelhantes, inclusive sondagem, perfuração de poços, escavação, drenagem e irrigação,

terraplanagem, pavimentação, concretagem e a instalação e montagem de produtos, peças e equipamentos

48


<!-- página 49 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

(exceto o fornecimento de mercadorias produzidas pelo prestador de serviços fora do local da prestação dos

serviços, que fica sujeito ao ICMS).

Dessa forma, a lista de serviços da LC 116/03 não é modificada semanticamente, contudo a lista de

serviços “desdobrados” se torna a lista de serviços de abrangência nacional utilizada minimamente por todos

os municípios conveniados ao Sistema Nacional NFS-e.

b) Conceito do Código de Tributação Nacional

Dito isto, entende-se que não houve nenhuma modificação no conteúdo da lista de serviços anexa à LC

116/03 e sim apenas um desmembramento de alguns subitens da lista para melhor acomodar as atividades

dos subitens e flexibilizar seu uso pelos municípios conveniados ao sistema nacional em seu dia a dia.

Para não descaracterizarmos a lista anexa à LC 116/03, acrescentou-se mais dois dígitos após os dígitos

do subitem original para que o sistema nacional contemplasse a LC 116/03 original com alguns subitens

“desdobrados”, mantendo dessa forma uma única lista de serviços que pudesse contemplar todos os

municípios brasileiros, desde os menores aos maiores que possuem atividades de serviço com aspectos

legislativos mais diferenciados para atividades diferentes que estão contempladas originalmente no mesmo

subitem da LC 116/03.

O subitem 07.02 original da LC 116/03 passa a corresponder aos subitens 07.02.01 e 07.02.02 da lista de serviços “desdobrados”, ou seja, no nível nacional, válido para todos os municípios conveniados ao sistema nacional, os subitens da lista nacional possuem 6 dígitos em seus códigos. Até mesmo subitens que não foram efetivamente desdobrados como o 2.01 da LC 116/03 passam a ter a codificação com 6 dígitos: 02.01.01. Assim padronizamos toda a lista e não há diferença de entendimento do formato dos subitens para os usuários.

c) Conceito do Código de Tributação Municipal

Entendendo ainda que as variadas atividades de serviço podem ter diferentes aspectos que, por

diversos motivos, tem algum tipo de tratamento diferenciado pelo município, o sistema nacional permite ainda

uma possibilidade de flexibilização para o município criar atividades de serviços de forma vertical, ou seja,

definição do código de tributação municipal criada abaixo de algum “desdobro” da lista de serviço nacional,

disposta no anexo AnexoB-ListasServNac_NBS-SNNFSe.xlsx.

Assim temos, possibilidades de atividades de serviços especializadas que possuem cada qual um

código de tributação municipal. Estas atividades são específicas para cada município que as criou e seguem,

obrigatoriamente, as mesmas “regras gerais” do código de tributação nacional do qual é “filho”, pois os

códigos de tributação nacionais (desdobrado) são os serviços listados na LC 116/03 e, portanto, seguem as

“regras gerais”, que mencionamos acima, como por exemplo, as regras de incidência do ISSQN definidas pela

lei complementar.

Então vejamos, o subitem 07.02 original da LC 116/03 passou a corresponder aos subitens 07.02.01 e

07.02.02 da lista de serviços “desdobrados”, ou seja, temos 6 dígitos em seus códigos no nível nacional. Caso

o município necessite criar uma atividade específica somente poderá fazê-lo abaixo de um código nacional e,

49


<!-- página 50 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

portanto, devemos ter uma numeração específica para possibilitar esta flexibilização. Dessa maneira, aos

códigos nacionais serão acrescentados 3 dígitos diferentes de 000 para indicar o código de tributação

municipal que representa uma atividade específica criada pelo município

d) Conceito do Código de Tributação 99.01.01

A lista de serviços nacional utilizada no Sistema Nacional NFS-e é a lista de serviços anexa a LC 116/03

com alguns subitens desdobrados, como explicado anteriormente. Foi incluído um subitem ao final da lista

com o código 99.01.01 - Serviços sem a incidência de ISSQN e ICMS. Este código, conforme sua própria

descrição informa, serve para as prestações de serviços com não incidência de ISS e ICMS, que tenham a

necessidade de emissão de uma NFS-e.

Como exemplo, empresas fazem a emissão da NFS-e utilizando subitem de serviço Vetado e nesses

casos o município teria que utilizar o código da lista nacional, 99.01.01 - Serviços sem a incidência de ISSQN

e ICMS.

Este código não recebe nenhum tipo de parâmetro, ou seja, não é possível vincular nenhum tipo de

parâmetro a este código como deve ser realizado nos demais códigos da lista de serviços.

e) Modelagem da Parametrização dos Subitens da Lista de Serviços

Realizado o entendimento da estrutura da lista de serviços do Sistema Nacional NFS-e, passamos agora

a compreender como devemos parametrizar os subitens da lista de serviços.

É importante compreender que os parâmetros informados na lista de serviços são vinculados a cada

subitem da lista, ou seja, é o subitem que agrega as informações de parametrização, pois quando um

contribuinte emite uma DPS ele indica o subitem da lista de serviço que prestou e, portanto, é este subitem

que deve conter os parâmetros que automatizarão a prestação de informações pelo contribuinte, além de

permitir que as informações inseridas no documento fiscal estejam corretas e precisas, de acordo com a

informação do próprio município.

Isso deve ser dito para tornar claro que, quando o gestor municipal estiver realizando as

parametrizações, ele encontrará algumas facilidades para realizá-las, como por exemplo incluir uma mesma

alíquota para todos os subitens, ou para todos os subitens de um item da lista de serviços em apenas um

passo da funcionalidade do painel municipal, ou seja, não seria obrigatório ao gestor municipal incluir uma

alíquota subitem a subitem da lista de serviço. Basta ao gestor municipal escolher a raiz dos subitens que

deseja incluir uma alíquota por exemplo que o sistema automaticamente inclui a alíquota que for informada

para todos os subitens “filhos” daquele ponto.

Por exemplo, se um município A tem somente uma alíquota de 2% para todos os subitens de seu ISSQN,

então basta ele selecionar o topo da lista apresentada “Todos os Serviços” e informar 2% para o parâmetro

alíquota. O sistema automaticamente incluirá 2% como alíquota em todos os subitens da lista deste município

A. Ainda neste exemplo, se apenas os subitens do item 17 tem uma alíquota de 5% e todos os demais são 2%,

então ele pode realizar o primeiro passo informando 2% para todos os subitens e depois selecionar apenas o

50


<!-- página 51 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

item 17 e redefinir de 2% (que foi definido no 1º passo) para 5%. O sistema irá redefinir a alíquota de 5%

somente para os subitens do item 17.

Este processo pode ser realizado conforme convier ao gestor municipal de forma a ser mais otimizado

seu processo de parametrização da lista de serviço. Até mesmo, se lhe convier, pode realizar subitem a

subitem, não importando a ordem de subitens que se faça.

O importante é entender que é no subitem que estão administrados os parâmetros da lista de serviços

e que todos os subitens devem ser completamente parametrizados.

A lista de serviços possui quatro tipos de parâmetros a saber:

1. Código de Tributação Municipal;

2. Alíquota;

3. Dedução/Redução;

4. Código original do município;

No Portal, para facilitar a manutenção e navegação entre os serviços do município, a lista é exibida de

forma hierárquica. Ao clicar sobre qualquer elemento da lista com o ícone é possível ver todos os

elementos vinculados a ele. Os elementos com o ícone indicam o último nível da hierarquia.

Todos os elementos da lista de serviços possuem um botão de seleção ( ) que quando acionado

exibirá automaticamente no painel de detalhamento (existente no lado direito da página) as informações e

possíveis ações referentes ao elemento selecionado. O Sistema Nacional da NFS-e permite que as

parametrizações dos serviços sejam feitas individualmente ou em grupo, ou seja, ao selecionar um elemento

que contenha outros elementos vinculados, as ações realizadas serão aplicadas em todos estes elementos

vinculados.

51


<!-- página 52 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 482f3da5d737 -->

> **[Figura, página 52, descrita em texto a partir da imagem]**
>
> Tela: Parametrização de Serviços com a árvore expandida
>
> Mesmo aviso e botões (`Upload de Serviços`, `Download lista de Serviços`, `Listar Pendências`).
> Árvore "Todos os Serviços":
> - 01 - Serviços de Informática e congêneres.
>   - 01.01 - Análise e desenvolvimento de sistemas.
>     - 01.01.01 - Análise e desenvolvimento de sistemas.
>   - 01.02 - Programação.
>     - 01.02.01 - Programação.
>   - 01.03 - Processamento, armazenamento ou hospedagem de dados, textos, imagens, vídeos, páginas eletrônicas, aplicativos e sistemas de informação, entre outros formatos, e congêneres.
>     - 01.03.01 - Processamento de dados, textos, imagens, vídeos, páginas eletrônicas, aplicativos e sistemas de informação, entre outros formatos, e congêneres.
>     - 01.03.02 - Armazenamento ou hospedagem de dados, textos, imagens, vídeos, páginas eletrônicas, aplicativos e sistemas de informação, entre outros formatos, e congêneres.
>   - 01.04 - Elaboração de programas de computadores, inclusive de jogos eletrônicos, independentemente da arquitetura construtiva da máquina em que o programa será executado, incluindo tablets, smartphones e congêneres.
>     - 01.04.01 - (mesma descrição de 01.04)
>   - 01.05 - Licenciamento ou cessão de direito de uso de programas de computação.
>   - 01.06 - Assessoria e consultoria em informática.
>   - 01.07 - Suporte técnico em informática, inclusive instalação, configuração e manutenção de programas de computação e bancos de dados.
>   - 01.08 - Planejamento, confecção, manutenção e atualização de páginas eletrônicas.
>   - 01.09 - Disponibilização, sem cessão definitiva, de conteúdos de áudio, vídeo, imagem e texto por meio da internet, respeitada a imunidade de livros, jornais e periódicos (exceto a distribuição de conteúdos pelas prestadoras de Serviço de Acesso Condicionado, de que trata a Lei nº [cortado]
>
> Painel "Configuração da lista de serviços municipais": "Através da lista ao lado a administração municipal poderá gerenciar/parametrizar no Sistema Nacional da NFS-e todos os serviços existentes em sua legislação. A lista básica de serviços (comum a todos os municípios) contém todos os Itens e Subitens da LC 116/03, sendo que alguns destes Subitens foram especializados gerando o que no Sistema Nacional da NFS-e é denominado "desdobramento nacional". A junção dos Itens e Subitens da LC 116/03 com os desdobramentos nacionais formam o "Código de Tributação Nacional". A administração municipal pode optar por criar mais especializações para cada um dos desdobramentos nacionais existentes. Estas especializações são denominadas "Código de Tributação Municipal" e são particulares de cada município. Para facilitar a manutenção e navegação entre os serviços do município, a lista é exibida de forma hierárquica. Ao clicar sobre qualquer elemento da lista com o ícone (+) é possível ver todos os elementos vinculados a ele. Os elementos com o ícone (círculo) indicam o último nível da hierarquia. Todos os elementos da lista de serviços possuem um botão de seleção (seta) que quando acionado exibirá automaticamente no painel de detalhamento (existente no lado direito da página) as informações e possíveis ações referentes ao elemento selecionado. O Sistema Nacional da NFS-e permite que as parametrizações dos serviços sejam feitas individualmente ou em grupo, ou seja, ao selecionar um elemento que contenha outros elementos vinculados, as ações realizadas serão aplicadas em todos estes elementos vinculados."

Figura 38 - Tela de Parametrização dos Serviços.

3.5.2. Parametrização na página da web

O Sistema Nacional da NFS-e permite que as parametrizações dos serviços sejam realizadas na página

da web, conforme será explicado a seguir.

Através da lista de serviços a ATM poderá gerenciar/parametrizar no Sistema da NFSNacional todos os

serviços existentes em sua legislação.

A lista básica de serviços, comum a todos os municípios conveniados, contém todos os Itens e Subitens

da Lei Complementar 116 de 31 de julho de 2003 mais alguns outros desdobramentos derivados da

especialização desses subitens, compondo assim o "Código de Tributação Nacional".

Se o código de serviço utilizado atualmente pelo Município for compatível com os códigos de tributação

do Sistema Nacional, basta configurar as alíquotas de acordo com o item “19.3.2. Definição da alíquota” e a

possibilidade de eventuais deduções ou reduções de base de cálculo conforme item “19.3.3.

Dedução/Redução”, ambos deste manual.

52


<!-- página 53 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Entretanto, se o Município utiliza maiores desdobramentos para identificar determinados serviços de

um mesmo subitem da lista, poderá então complementar a parametrização de serviços com a configuração

do Código de Tributação Municipal conforme item a seguir.

3.5.2.1. Configuração do Código Original do Município

A administração municipal pode optar por criar mais especializações para cada um dos

desdobramentos nacionais existentes. Estas especializações formam o "Código de Tributação Municipal" e

são específicas de cada Município.

Para facilitar o gerenciamento e navegação entre os serviços do município, a lista de serviços é exibida

de forma hierárquica. Ao clicar sobre qualquer elemento da lista com o ícone é possível ver todos os

elementos vinculados a ele. Os elementos com o ícone indicam o último nível da hierarquia. É neste ponto

que é permitido a criação de um “Código de Tributação Municipal”.

<!-- figura f647f073b72b -->

> **[Figura, página 53, descrita em texto a partir da imagem]**
>
> Texto: quando criar especialização de serviço
>
> **Atenção:** "A configuração de uma especialização de um serviço deve ser realizada antes da definição das alíquotas e só é permitida quando selecionado o último nível hierárquico de um item do Código de Tributação Nacional."

Ao clicar no elemento com o ícone será apresentada tela com opção para definir a alíquota e a

opção para criar Código de Tributação Municipal.

Todos os elementos da lista de serviços possuem um botão de seleção ( ) que quando acionado

exibirá automaticamente no painel de detalhamento (existente no lado direito da página) as informações e

possíveis ações referentes ao elemento selecionado.

<!-- figura 2f9ad9ccdf72 -->

> **[Figura, página 53, descrita em texto a partir da imagem]**
>
> Texto: quando criar especialização de serviço
>
> **Atenção:** "A configuração de uma especialização de um serviço deve ser realizada antes da definição das alíquotas e só é permitida quando selecionado o último nível hierárquico de um item do Código de Tributação Nacional."

Nesta etapa é possível criar ou editar os Códigos Originais no Município e alterar a

alíquota

1. Para criar um item especializado, selecionar o botão “Especializar serviço” &gt; “Criar novos serviços

especializados”.

53


<!-- página 54 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 67b0379a12e6 -->

> **[Figura, página 54, descrita em texto a partir da imagem]**
>
> Tela: serviço selecionado e ações do grupo
>
> Árvore com `01.02.01 - Programação` selecionado. "Grupo selecionado": Código: 01.02.01; Tipo: Desdobramento Nacional; Descrição: Programação. "Estatísticas": "Nenhum serviço foi configurado para a seleção atual". "Ações para o grupo selecionado": botões `Definir alíquota`, `Criar Código de Tributação Municipal`.

Figura 39 - Seleção de um serviço da lista para especialização.

O sistema então irá exibir a tela abaixo com três campos a serem preenchidos.

<!-- figura 6c05076780ac -->

> **[Figura, página 54, descrita em texto a partir da imagem]**
>
> Tela: Novo Código de Tributação Municipal - Identificação
>
> `Código de desdobramento nacional vinculado`: 01.02.01 - Programação. `Identificação no Sistema Nacional*`: 001. `Código original no município`: 256. `Descrição*`: Programação em C++. Botões `Cancelar`, `Avançar >`.

Figura 40 - Configuração do código e do nome da especialização do serviço.

O primeiro campo a ser preenchido diz respeito à Identificação do Serviço no Sistema Nacional. Nesse

espaço deverá ser digitado um código de três dígitos, exceto "000", que corresponderá ao Código Tributário

Municipal.

Em seguida, passa-se à configuração do código original do serviço no município, nesse campo pede-

se que a ATM insira no campo o código correspondente do serviço no município. Esse item poderá ser

preenchido com letras e números e não tem uma quantidade de caracteres pré-determinada, apenas deverá

ser preenchido no sistema, para torná-lo obrigatório.

No campo descrição deverá ser inserida a forma como o serviço definido nesse desdobramento deverá

ser identificado na Lista Código de Serviços.

Uma vez realizada a configuração dos três campos explicados acima, deverá ser selecionado o botão

“Avançar”. O novo desdobramento será mostrado na nova página do sistema carregada.

54


<!-- página 55 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura e53d68ce8c50 -->

> **[Figura, página 55, descrita em texto a partir da imagem]**
>
> Texto: edição ou exclusão de desdobramento municipal
>
> **Atenção:** "A edição ou exclusão de um desdobramento de serviço por meio de Código de Tributação Municipal, só será possível enquanto não for finalizada a parametrização dos serviços e ativado o convênio. Após ativação do convênio via painel, esse código não mais poderá ser excluído, porém poderá ter sua vigência encerrada, ou seja, ele será mantido no histórico e poderá ser utilizado apenas nas emissões de NFS-e com competência dentro do período em que esteve vigente."

<!-- figura 16157954553e -->

> **[Figura, página 55, descrita em texto a partir da imagem]**
>
> Tela: Novo Código de Tributação Municipal - Alíquota inicial
>
> `Código completo - Descrição`: 01.02.01.001 - Programação em C++. Aviso: "A data considerada para o início de vigência desta alíquota será a data de ativação do convênio." `Alíquota*`: 2,00 %. Botões `Cancelar`, `Avançar >`.

Figura 41 - Tela de configuração da alíquota da especialização do serviço a ser criada.

Uma nova tela é exibida, para a configuração da alíquota do código de serviço a ser criado. Nesse

campo são respeitadas as mesmas regras para a definição das alíquotas, descritas no item 16 - Parametrização

dos Serviços deste Manual.

As telas que são mostradas abaixo se referem às configurações de Dedução/Redução da Base de

cálculo do ISSQN e dos Regimes Especiais de Tributação admitidos. Para a configuração desses campos,

sugere-se a pesquisa dos itens 16 - Parametrização dos Serviços e 18 - Regimes Especiais de Tributação

deste Manual.

55


<!-- página 56 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 18e99a9a8cc3 -->

> **[Figura, página 56, descrita em texto a partir da imagem]**
>
> Tela: Novo Código de Tributação Municipal - Redução da BC
>
> `Código completo - Descrição`: 01.02.01.001 - Programação em C++. "Este serviço permite a redução da base de cálculo do ISSQN?*": Sim (marcada); Não. "Selecione abaixo pelo menos um dos tipos de redução permitidos:*": Valor monetário; Valor percentual (marcada); Documentos (NF-e, NFS-e, NFS, dentre outros). Botões `Cancelar`, `Avançar >`.

Figura 42 - Tela de configuração de Dedução/Redução da base de cálculo para a especialização do serviço.

<!-- figura 5292bcf3323f -->

> **[Figura, página 56, descrita em texto a partir da imagem]**
>
> Tela: Regimes Especiais de Tributação do serviço
>
> `Serviço(s) selecionado(s)`: 01.02.01.001 - Programação em C++. Coluna `Nome`, cada item com "Não admitido" (marcado) / "Admitido": Ato Cooperado; Estimativa; Microempresa Municipal; Notário ou Registrador; (há mais itens abaixo, cortados). Botões `Salvar`, `Cancelar`.

Figura 43 - Tela de configuração dos Regimes Especiais de Tributação admitidos para a especialização do

serviço criada.

Uma vez preenchidos todos os campos solicitados, deve-se salvar as configurações realizadas.

O sistema então irá mostrar a lista de serviços atualizada com o Código Tributário Municipal devidamente

inserido e com as informações gerais referentes às alíquotas e opções de configuração.

56


<!-- página 57 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 8cfbcf49392d -->

> **[Figura, página 57, descrita em texto a partir da imagem]**
>
> Tela: código de tributação municipal criado
>
> Aviso: "O código de tributação municipal 01.02.01.002 foi criado com sucesso". Árvore com 01.02.01 - Programação (destacado), 01.02.01.001 - Programação em C++, 01.02.01.002 - Programação em Java.
> "Grupo selecionado": Código 01.02.01; Tipo Desdobramento Nacional; Descrição Programação. "Estatísticas do Grupo": Total serviços 2; Serviços ativos 2; Maior alíquota 3,50%; Menor alíquota 2,00%. Ações: `Definir alíquota`, `Remover alíquotas`, `Alterar Dedução/Redução`, `Alterar Regimes Especiais`, `Criar Código de Tributação Municipal`.

Figura 44 - Lista de Serviços atualizada com o Código de Tributação Municipal.

O Sistema Nacional da NFS-e permite que as parametrizações dos serviços sejam realizadas

individualmente ou em grupo, ou seja, ao selecionar um elemento que contenha outros elementos

subordinados a ele, as ações realizadas serão aplicadas em todos estes elementos vinculados.

<!-- figura e940d2fcc202 -->

> **[Figura, página 57, descrita em texto a partir da imagem]**
>
> Tela: Parametrização de Serviços com serviço selecionado
>
> Faixa "AMBIENTE DE PRODUÇÃO RESTRITA". Árvore com `01.01.01 - Análise e desenvolvimento de sistemas` destacado (caixa preta, inclusive no botão de seleção).
> "Serviço selecionado": Código 01.01.01.000; Tipo Desdobramento Nacional; Código original no município: Não informado; Descrição Análise e desenvolvimento de sistemas; "Incidência: Ocorre incidência de ISSQN para o serviço selecionado?" Sim (marcada) / Não.
> Ações: `Editar Código Original no Município`, `Excluir Parametrização`. "Alíquota de ISSQN": Valor 2,00%; Início vigência 04/07/2023; Fim vigência -; botão `Alterar alíquota`. "Redução da BC do ISSQN": "Informações ainda não parametrizadas para este serviço."; botão `Configurar`.

Figura 45 - Seleção de todos os serviços para parametrização.

57


<!-- página 58 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 67b5eada83da -->

> **[Figura, página 58, descrita em texto a partir da imagem]**
>
> Texto: destaque do item selecionado
>
> **Atenção:** "Ao selecionar um item da lista, o nome do grupo ficará destacado na cor verde. Assim, sempre dá para confirmar para qual grupo/serviço a configuração será realizada."

O código Original do Município pode ser editado usando o ícone “Editar Código Original do Município”.

<!-- figura 88838bc27279 -->

> **[Figura, página 58, descrita em texto a partir da imagem]**
>
> Tela: Edição Código Original no Município
>
> Aviso: "O padrão de código de serviço criado para o Sistema Nacional da NFS-e é diferente do padrão adotado pelos municípios que possuem sistema próprio de emissão. O campo "código original no município" serve para estabelecer uma relação entre o código de serviço no Sistema Nacional e o código existente para o mesmo serviço no sistema próprio do município. O Sistema Nacional considera sempre o código de serviço no padrão nacional, sendo o "código original no município" meramente informativo."
> `Desdobramento Nacional selecionado`: 01.01.01.000 - Análise e desenvolvimento de sistemas. `Código original no município*`. Botões `Salvar`, `Cancelar`.

Figura 46 – Tela para edição do código Original do Município.

<!-- figura fa3d85ada66e -->

> **[Figura, página 58, descrita em texto a partir da imagem]**
>
> Texto: edição ou exclusão de desdobramento municipal
>
> **Atenção:** "A edição ou exclusão de um desdobramento de serviço por meio de Código de Tributação Municipal, só será possível enquanto não for finalizada a parametrização dos serviços e ativado o convênio. Após ativação do convênio via painel, esse código não mais poderá ser excluído, porém poderá ter sua vigência encerrada, ou seja, ele será mantido no histórico e poderá ser utilizado apenas nas emissões de NFS-e com competência dentro do período em que esteve vigente."

3.5.2.2. Definição de alíquotas para os serviços

O Sistema Nacional da NFS-e permite que as parametrizações dos serviços sejam realizadas

individualmente ou em grupo, ou seja, ao selecionar um elemento que contenha outros elementos

subordinados a ele, as ações realizadas serão aplicadas em todos estes elementos vinculados.

As alíquotas dos serviços existentes em um município conveniado ao sistema nacional devem ser

definidas, assim como todas as demais parametrizações obrigatórias exigidas para a “Ativação” do município

e o correto funcionamento do sistema. A alíquota pertence ao “desdobro” do subitem da lista de serviço

nacional. O conceito de desdobro do subitem foi explicado anteriormente neste manual.

Através desta lista a administração municipal poderá gerenciar/parametrizar no Sistema Nacional da

NFS-e todos os serviços existentes em sua legislação.

A lista básica de serviços (comum a todos os municípios) contém todos os Itens e Subitens da lista

anexa à LC 116/03, sendo que alguns destes subitens foram especializados gerando o que no Sistema

Nacional da NFS-e é denominado "desdobramento nacional" ou “desdobro” do subitem. A junção dos itens e

58


<!-- página 59 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

subitens originais da LC 116/03 com os desdobramentos nacionais formam o "Código de Tributação Nacional"

(como pode ser observado no leiaute DPS).

A administração municipal pode optar por criar mais especializações para cada um dos

desdobramentos nacionais existentes. Estas especializações são denominadas "Código de Tributação

Municipal" e são particulares de cada município (também pode ser observado no leiaute DPS).

Para facilitar o gerenciamento e navegação entre os serviços do município, a lista é exibida de forma

hierárquica. Ao clicar sobre qualquer elemento da lista com o ícone é possível ver todos os elementos

vinculados a ele. Os elementos com o ícone indicam o último nível da hierarquia.

Todos os elementos da lista de serviços possuem um botão de seleção ( ) que quando acionado

exibirá automaticamente no painel de detalhamento (existente no lado direito da página) as informações e

possíveis ações referentes ao elemento selecionado. O Sistema Nacional NFS-e permite que as

parametrizações dos serviços sejam feitas individualmente ou em grupo, ou seja, ao selecionar um elemento

que contenha outros elementos vinculados, as ações realizadas serão aplicadas em todos estes elementos

vinculados.

Para definir a alíquota para um determinado serviço, deve-se clicar na seta ( ) no final da linha

descritiva de cada grupo/subgrupo:

<!-- figura 356cf56dd0cc -->

> **[Figura, página 59, descrita em texto a partir da imagem]**
>
> Tela: Parametrização de Serviços, botão de seleção destacado
>
> Botão "Selecionar" do item 01 circulado em preto. Botões `Upload de Serviços`, `Download lista de Serviços`, `Listar Pendências`; painel "Configuração da lista de serviços municipais" (mesmo texto explicativo sobre Código de Tributação Nacional e Municipal).
> Árvore "Todos os Serviços": 01 - Serviços de Informática e congêneres; 02 - pesquisas e desenvolvimento de qualquer natureza; 03 - locação, cessão de direito de uso e congêneres; 04 - saúde, assistência médica e congêneres; 05 - medicina e assistência veterinária; 06 - cuidados pessoais, estética, atividades físicas; 07 - engenharia, arquitetura, geologia, urbanismo, construção civil, manutenção, limpeza, meio ambiente, saneamento; 08 - educação, ensino, orientação pedagógica e educacional, instrução, treinamento e avaliação pessoal; 09 - hospedagem, turismo, viagens; 10 - intermediação; 11 - guarda, estacionamento, armazenamento, vigilância; 12 - diversões, lazer, entretenimento; 13 - fonografia, fotografia, cinematografia e reprografia; 14 - bens de terceiros; 15 - setor bancário ou financeiro, inclusive os prestados por instituições financeiras autorizadas a funcionar pela União ou por quem de direito; 16 - transporte de natureza municipal; 17 - apoio técnico, administrativo, jurídico, contábil, comercial; 18 - regulação de sinistros vinculados a contratos de seguros; inspeção e avaliação de [cortado].

Figura 47 - Seleção de todos os serviços para parametrização.

Ao selecionar um grupo/subgrupo, uma janela com os detalhes do serviço selecionado será exibida

no lado direito da tela para que sejam definidos: se ocorre incidência de ISSQN para os serviços do grupo

selecionado, a definição da alíquota, se há Dedução/redução ou excluir Parametrizações.

59


<!-- página 60 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 6d25ec8e7a80 -->

> **[Figura, página 60, descrita em texto a partir da imagem]**
>
> Texto: destaque do item selecionado
>
> **Atenção:** "Ao selecionar um item da lista, o nome do grupo ficará destacado na cor verde. Assim, sempre dá para confirmar para qual grupo/serviço a configuração será realizada."

<!-- figura 095c9b2a400b -->

> **[Figura, página 60, descrita em texto a partir da imagem]**
>
> Tela: ações para um grupo de serviços
>
> Grupo `01 - Serviços de Informática e congêneres` selecionado: Código 01; Tipo Item da LC 116; "Incidência: Ocorre incidência de ISSQN para os serviços do grupo selecionado?" Sim / Não. Estatísticas: Total serviços 0; ativos 0; Maior alíquota 0%; Menor 0%. Ações circuladas: `Definir alíquota`, `Definir Dedução/Redução`, `Excluir Parametrizações`.

Figura 48 – Alteração dos parâmetros de todos os serviços as lista selecionada..

Ao selecionar o botão a seguinte tela é exibida:

<!-- figura eb2e629acb92 -->

> **[Figura, página 60, descrita em texto a partir da imagem]**
>
> Tela: Definição de alíquota inicial de ISSQN
>
> `Item da LC 116 selecionado`: 01 - Serviços de Informática e congêneres. `Legislação*` (lista). Aviso: "Durante a ativação do convênio, não é possível alterar a data de início de vigência da alíquota. O Sistema Nacional considera esta data como sendo a mesma data definida para o início de vigência do convênio." `Alíquota*` (%); `Início da vigência`: 04/07/2023. Botões `Salvar`, `Cancelar`.

Figura 49 - Tela de definição da alíquota aplicável a todos os serviços da lista.

No campo “Legislação” deverá ser escolhida a legislação que determina a alíquota aplicável ao serviço

selecionado. Essa Lei deverá ser previamente cadastrada no passo “Legislação para o ISSQN”.

A alíquota então deverá ser inserida no campo de mesmo nome. Como a mensagem exibida na tela

orienta, durante a ativação do convênio não é possível alterar a data de início de vigência da alíquota, pois o

sistema considerará a mesma data de início de vigência do convênio.

60


<!-- página 61 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Uma vez preenchido o campo da alíquota, basta selecionar o botão “Salvar”. Será então exibida uma

tela demonstrando as informações salvas.

<!-- figura 191446d1b9df -->

> **[Figura, página 61, descrita em texto a partir da imagem]**
>
> Texto: limites da alíquota do ISSQN
>
> **Atenção:** "Conforme estabelecido pela Lei Complementar 116/2003, o valor da alíquota tem que ser maior ou igual a 2% e menor ou igual a 5%, com exceção dos subitens 07.02, 07.05 e 16.01, casos em que poderão ser aceitos valores maiores que 0 e menores ou iguais a 5%, como determina a LC 116/2003."

O sistema se comporta da mesma maneira quando um grupo menor de serviços é selecionado.

<!-- figura d9b8aeb11b20 -->

> **[Figura, página 61, descrita em texto a partir da imagem]**
>
> Tela: alíquota atualizada para todos os serviços
>
> Aviso: "A atualização da alíquota foi registrada com sucesso". "Grupo selecionado": Descrição: Todos os serviços do município com alíquota vigente na data atual. Estatísticas: Total serviços 338; Serviços ativos 338; Maior alíquota 2,00%; Menor alíquota 2,00%.

Figura 50 - Tela de confirmação das alterações referentes à alíquota.

<!-- figura d5b9528f0982 -->

> **[Figura, página 61, descrita em texto a partir da imagem]**
>
> Tela: estatísticas do grupo 01
>
> Grupo selecionado: Código 01; Tipo Item da LC 116; Descrição Serviços de Informática e congêneres. Total serviços 11; ativos 11; Maior alíquota 2,00%; Menor alíquota 2,00%. À esquerda, árvore com 01.01, 01.01.01, 01.02, 01.03, 01.04.

Figura 51 - Seleção de um grupo para definição da alíquota

<!-- figura de7a9b1bf6c0 -->

> **[Figura, página 61, descrita em texto a partir da imagem]**
>
> Texto: alíquota por grupo
>
> **Atenção:** "Quando uma alíquota é definida para todos os serviços ou para um grupo de serviços, todos os subitens receberão a mesma parametrização. Entretanto, posteriormente é possível alterar a alíquota individual de um serviço dentro desse grupo. É o que evidencia as figuras abaixo."

61


<!-- página 62 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 002b5193853f -->

> **[Figura, página 62, descrita em texto a partir da imagem]**
>
> Tela: Definição de alíquota inicial de ISSQN para um grupo
>
> Aviso: "Durante a ativação do convênio, não é possível alterar a data de início de vigência da alíquota. O Sistema Nacional considera esta data como sendo a mesma data definida para o início de vigência do convênio. A alíquota informada abaixo será aplicada em todos os serviços existentes dentro do grupo selecionado."
> `Item da LC 116 selecionado`: 01 - Serviços de Informática e congêneres. `Alíquota*`: 2,50 %. `Início da vigência`: 03/01/2020. Botões `Salvar`, `Cancelar`.

Figura 52- Tela de alteração da alíquota do grupo selecionado

<!-- figura 4f721344d80f -->

> **[Figura, página 62, descrita em texto a partir da imagem]**
>
> Tela: alteração de alíquota de um serviço
>
> Título "Definição de alíquota inicial de ISSQN". `Serviço selecionado`: 01.01.01 - Análise e desenvolvimento de sistemas. `Legislação*`: Lei Complementar 116/2003 - Dispõe sobre o Imposto Sobre Serviços de Qualquer Natureza, de competência dos Municípios e do Distrito Federal, e dá outras providências. `Alíquota atual`: 2,50 %; `Alíquota*`: 3,00 %; `Início da vigência`: 27/01/2022. Botões `Salvar`, `Cancelar`.

Figura 53 - Tela de alteração da alíquota do item selecionado.

62


<!-- página 63 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura e0cac8adbb4b -->

> **[Figura, página 63, descrita em texto a partir da imagem]**
>
> Tela: serviço 01.01.01 selecionado
>
> Botão "Selecionar" no item 01.01.01. "Serviço selecionado": Código 01.01.01.000; Tipo Desdobramento Nacional; Descrição Análise e desenvolvimento de sistemas. Ação `Excluir alíquota`. "Alíquota de ISSQN": Valor 2,50%; Início vigência 03/01/2020; Fim vigência -; botão `Alterar alíquota`.

Figura 54 - Seleção de um subitem da lista para definição de alíquota.

<!-- figura 996a34ba3df0 -->

> **[Figura, página 63, descrita em texto a partir da imagem]**
>
> Tela: alíquota registrada no grupo 01
>
> Aviso: "A atualização da alíquota foi registrada com sucesso". Grupo selecionado: Código 01; Tipo Item da LC 116; Descrição Serviços de Informática e congêneres. Total serviços 11; ativos 11; Maior alíquota 2,50%; Menor alíquota 2,50%.

Figura 55 - Confirmação da alteração da alíquota para todo o grupo selecionado.

<!-- figura f3ed541a7b7f -->

> **[Figura, página 63, descrita em texto a partir da imagem]**
>
> Tela: alíquota individual registrada
>
> Aviso: "A atualização da alíquota foi registrada com sucesso". Serviço selecionado: Código 01.01.01.000; Tipo Desdobramento Nacional; Descrição Análise e desenvolvimento de sistemas. Ação `Excluir alíquota`. Alíquota de ISSQN: Valor 3,00%; Início vigência 03/01/2020; Fim vigência -.

Figura 56 - Confirmação da alteração da alíquota para o item selecionado.

O Sistema da NFS-e Nacional permite ainda que se possa verificar as informações gerais das

configurações até então realizadas. Ao selecionar “Todos os serviços” ou um grupo de serviços, o sistema

mostra qual é a menor e a maior alíquota configurada, bem como a quantidade de serviços ativos.

63


<!-- página 64 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 34ca11692b0e -->

> **[Figura, página 64, descrita em texto a partir da imagem]**
>
> Tela: estatísticas de todos os serviços
>
> "Todos os Serviços" selecionado. Grupo selecionado: Descrição: Todos os serviços do município com alíquota vigente na data atual. Total serviços 334; ativos 334; Maior alíquota 2,80%; Menor alíquota 2,50%. Ações: `Definir alíquota`, `Excluir Parametrizações`, `Definir Dedução/Redução`. Botões `< Voltar`, `Avançar >`.

Figura 57 - Tela que evidencia visão geral dos serviços parametrizados.

3.5.2.3. Definição de Dedução / Redução

A definição de Dedução/Redução no caso refere-se a uma possibilidade de diminuição da base de cálculo para aferição do ISSQN. Os conceitos são idênticos, mas a terminologia é diferente para os subitens da lista de serviços.

O termo “Dedução” é utilizado para os grupos de serviços 07.02, 07.05, e seus desdobramentos, pois são alterações na base de cálculo permitidas pela Lei Complementar 116/2003. Já o termo “Redução” é utilizado para os demais serviços e caracterizam uma renúncia fiscal por parte do município.

A Dedução / Redução somente pode ser definidas após a definição da alíquota para um “desdobro”

da lista.

Ao selecionar “Todos os serviços” ou um grupo de serviços, todas as configurações realizadas serão

aplicadas aos itens subordinados hierarquicamente a eles. No exemplo abaixo, foi selecionado o grupo de

serviços vinculados aos “Serviços de Informática e congêneres”.

<!-- figura 90856ac9ad0d -->

> **[Figura, página 64, descrita em texto a partir da imagem]**
>
> Tela: estatísticas do grupo 01
>
> Grupo: Código 01; Tipo Item da LC 116; Descrição Serviços de Informática e congêneres. Total serviços 11; ativos 11; Maior alíquota 3,00%; Menor alíquota 2,50%. Ações: `Definir alíquota`, `Excluir Parametrizações`, `Definir Dedução/Redução`. Árvore à esquerda com os itens 01 a 11.

Figura 58 – Exemplo de Grupo de serviços vinculados

64


<!-- página 65 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Para definir se haverá dedução/redução, deve-se clicar em e preencher os campos

requeridos conforme indicado abaixo:

<!-- figura 18d93d7fad64 -->

> **[Figura, página 65, descrita em texto a partir da imagem]**
>
> Tela: Redução da base de cálculo do ISSQN
>
> `Serviço(s) selecionado(s)`: 01 - Serviços de Informática e congêneres. `Legislação*` (lista). Itens, cada um com opções "Admitido" / "Não admitido" (nenhuma marcada): Valor monetário; Valor percentual; Documentos. Botões `Salvar`, `Cancelar`.

Figura 59 - Opção do tipo de dedução/redução permitidos para os serviços selecionados.

A tela acima é então exibida e deverá ser selecionada a legislação que suporta a dedução/redução da

base de cálculo do ISSQN.

O município poderá então selecionar as seguintes opções:

● Valor monetário: dedução/redução por valor expresso em moeda;

● Valor percentual: dedução/redução por um valor percentual aplicado sobre a base de cálculo do

imposto;

• Documentos: dedução/redução permitidos através de documentos anexados à

NFS-e a ser emitida.

Poderão ser selecionadas uma ou mais destas três opções disponíveis. Finalizada essa configuração,

deve-se clicar no botão “Salvar”.

As configurações realizadas poderão ser conferidas ao selecionar cada serviço. No exemplo do grupo

“Serviços de Informática e congêneres”, ao selecionar o item “01.01.01 – Análise e desenvolvimento de

sistemas”, último nível hierárquico do grupo, as configurações aparecem salvas.

65


<!-- página 66 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 6e0834ba15cc -->

> **[Figura, página 66, descrita em texto a partir da imagem]**
>
> Tela: serviço com alíquota e redução configuradas
>
> Serviço 01.01.01 selecionado; árvore mostra o código municipal 01.02.01.122 - Programação de sistemas educacionais. "Alíquota de ISSQN": Valor 2,80%; Início vigência 27/01/2022; Fim vigência -; botão `Alterar alíquota`.
> "Redução da BC do ISSQN":
>
> | Tipo | Situação | Início vigência |
> |---|---|---|
> | Documentos | Admitido | 27/01/2022 |
> | Valor monetário | Admitido | 27/01/2022 |
> | Valor percentual | Admitido | 27/01/2022 |
>
> Botões `Editar Redução`, `< Voltar`, `Avançar >`.

Figura 60 - Informações de dedução e redução salvas para o serviço selecionado.

<!-- figura d8a8b30c462a -->

> **[Figura, página 66, descrita em texto a partir da imagem]**
>
> Texto: precedência das configurações por grupo
>
> **Atenção:** "As alterações realizadas para todos os serviços ou para um grupo de serviços de nível hierárquico superior sempre prevalecerão em todas as configurações. Portanto, deve-se tomar cuidado para que, ao fazer uma alteração mais abrangente não se desfaça as configurações realizadas para um serviço específico. Exemplo: No caso acima demonstrado, foi feita a configuração para o grupo de serviços "01 – Serviços de Informática e congêneres", se posteriormente a essa configuração for realizada uma configuração para todos os serviços, as informações de dedução/redução desse grupo serão alteradas."

Uma vez realizadas todas as parametrizações na lista de serviços, o botão “Avançar” no canto inferior

direito deverá ser acionado.

3. Se houver necessidade de excluir as parametrizações feitas anteriormente, deve-se clicar em abrirá

uma janela para confirmação da exclusão.

<!-- figura dbf74eddf28c -->

> **[Figura, página 66, descrita em texto a partir da imagem]**
>
> Tela: confirmação de exclusão de parametrizações
>
> "**Confirmação**: Esta ação irá excluir do Sistema todas as parametrizações (alíquotas e informações de dedução/redução) vinculadas aos serviços existentes atualmente sobre o item selecionado. Os códigos de tributação municipal que porventura sejam afetados não serão removidos da lista de serviços atual. Deseja continuar?" Botões `SIM`, `NÃO`.

Figura 61 – Tela de confirmação de exclusão das parametrizações.

66


<!-- página 67 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.5.3. Parametrização de Serviços através do Upload de um arquivo

Esta funcionalidade permite atualizar e parametrizar a lista de serviços do município através do upload

de um arquivo. Ou seja, o gestor municipal poderá inserir um ou mais códigos de tributação municipal na lista

de serviços nacional. É possível criar Códigos de Tributação Municipal e administrar os parâmetros de todos

os serviços (alíquotas e dedução/redução). Cada registro do arquivo é processado individualmente na ordem

em que eles forem posicionados. O processamento do arquivo não sobrescreve as informações já existentes

na lista de serviços. Caso seja necessário, deve-se utilizar as funcionalidades de exclusão individual disponíveis

na lista de serviços.

Ao acionar o botão “Upload de Serviços” na página de parametrização de serviços, uma nova página

será aberta.

<!-- figura 9364720130a6 -->

> **[Figura, página 67, descrita em texto a partir da imagem]**
>
> Tela: Upload da Parametrização de Serviços
>
> Aviso: "Esta funcionalidade permite atualizar e parametrizar a lista de serviços do município. É possível criar novos Códigos de Tributação Municipal e administrar os parâmetros de todos os serviços (alíquotas e dedução/redução). Cada registro do arquivo é processado individualmente na ordem em que eles forem posicionados. O processamento do arquivo não sobrescreve as informações já existentes na lista de serviços. Caso seja necessário, utilize as funcionalidades de exclusão individual disponíveis na lista de serviços."
> Campo "Clique para selecionar um arquivo..."; botões `Upload`, `Leiaute do arquivo`.
> "**Informações sobre o arquivo:**
> 1. A extensão do arquivo obrigatoriamente deve ser .CSV;
> 2. O arquivo deve estar com a codificação UTF-8;
> 3. O tamanho do arquivo deve ser de até 300 Kb;
> 4. O arquivo deve conter um Serviço por linha;
> 5. Os campos que compõem cada linha devem ser separados por **pipe ( \| )**;
> 6. Para informações detalhadas sobre cada um dos campos, consulte o leiaute do arquivo disponível acima."
>
> Botão `< Lista de Serviços`.

Figura 62 - Página de upload da planilha de serviços

Ao acionar o botão de “Leiaute do arquivo”, é aberta uma tela informando como as informações

deverão ser formatadas no arquivo para upload de forma que o sistema reconheça corretamente todos os

dados.

67


<!-- página 68 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 5bfcf0c2a562 -->

> **[Figura, página 68, descrita em texto a partir da imagem]**
>
> Tela: Descrição dos campos do arquivo de upload de serviços
>
> **Formação da linha**: "Cada linha do arquivo .csv deve conter exatamente 7 pipes ( \| ), que é o caracter reservado da funcionalidade para separar os 8 campos existentes para cada serviço (linha do arquivo)."
>
> Ex 1: Serviço com todas as informações descritas
> ```
> 07.02.01.001|Serviço qualquer de obra existente no meu Município|1046|20094|4,00|2|1|1
> ```
> Ex 2: Serviço sem o código original do Município
> ```
> 07.02.01.002|Outro serviço qualquer de obra existente no meu Município||457|2,54|1|2|1
> ```
> **Definição dos campos**
> 1. Código Completo do Serviço - Tipo: String \| Tamanho: 12 \| Obrigatório: Sim. Descrição: Código completo do Código de Tributação Municipal. Formato: Campo formado com a seguinte estrutura: 99.99.99.999 - (Item da LC 116).(SubItem da LC 116).(Desdobramento Nacional).(Código no município)
> 2. Descrição do Serviço (conteúdo cortado)
>
> Botão `Fechar`.

Figura 63 - Tela informativa sobre leiaute para upload das informações.

As informações disponibilizadas para o upload do arquivo de parametrização de serviços são as

seguintes:

1. A extensão do arquivo obrigatoriamente deve ser .CSV;

2. O arquivo deve estar com a codificação UTF-8;

3. O tamanho do arquivo deve ser de até 300 Kb;

4. O arquivo deve conter um Serviço por linha;

5. Os campos que compõem cada linha devem ser separados por pipe ( | );

6. Para informações detalhadas sobre cada um dos campos, consulte o leiaute do arquivo disponível acima.

Descrição dos campos do arquivo de upload

Formação da linha

Cada linha do arquivo .csv deve conter exatamente 8 pipes ( | ), que é o caracter reservado da

funcionalidade para separar os 9 campos existentes para cada serviço (linha do arquivo), ou 4 pipes ( | ) se o

serviço não possuir incidência de ISSQN, deixando os últimos 4 campos em branco.

68


<!-- página 69 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Ex 1: Serviço com todas as informações descritas

07.02.01.001|Serviço qualquer de obra existente no meu Município|1046|20094|1|4,00|2|1|1

Ex 2: Serviço sem o código original do Município

07.02.01.002|Outro serviço qualquer de obra existente no meu Município||457|1|2,54|1|2|1

Ex 3: Serviço com ISSQN não incidente

14.02.01.000|Assistência técnica||31005000100001|2

Definição dos campos

1 Código Completo do Serviço

Tipo: String | Tamanho: 12 | Obrigatório: Sim

Descrição: Código completo do Código de Tributação Municipal

Formato: Campo formado com a seguinte estrutura: 99.99.99.999 - (Item da LC 116).(SubItem da LC

116).(Desdobramento Nacional).(Código no município)

2 Descrição do Serviço

Tipo: String | Tamanho: 500 | Obrigatório: Sim

Descrição: Descrição completa do Código de Tributação Municipal

Formato: Texto livre de até 500 caracteres

3 Código Original no Município

Tipo: String | Tamanho: 50 | Obrigatório: Não

Descrição: Código utilizado no município para identificar este mesmo serviço

Formato: Texto livre

Importante: Campo utilizado apenas para rastrear e vincular os códigos existentes no municipio aos códigos

criados no Sistema Nacional da NFS-e

4 Identificador da Legislação

Tipo: Número | Tamanho: 18 | Obrigatório: Sim

Descrição: Identificador único da legislação vinculada à criação do serviço

Formato: Número de até 18 dígitos

Importante: Utilizar ID exibido para cada uma das legislações listadas na tela de legislações

5 Incidência de ISSQN

Tipo: Número | Tamanho: 1 | Obrigatório: Sim

Descrição: Determina se o serviço é ou não incidente do Imposto Sobre Serviços de Qualquer Natureza

(ISSQN)

Formato: 1 - Incidente; 2 - Não Incidente

69


<!-- página 70 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Importante: Os demais 4 campos abaixo, "Alíquota do serviço" e "Dedução/Redução" devem ser

preenchidos caso o serviço seja configurado como Incidente (1). Caso seja configurado como Não-Incidente

(2), os 4 campos abaixo não precisam ser informados.

6 Alíquota do serviço

Tipo: Número | Tamanho: 3 | Obrigatório: Não

Descrição: Valor da alíquota definida para o serviço

Formato: Número entre 2,00 e 5,00 com até 2 casas decimais

Importante: As casas decimais devem ser informadas (quando existirem) utilizando vírgula como separador

7 Dedução/Redução - Valor monetário

Tipo: Número | Tamanho: 1 | Obrigatório: Não

Descrição: Determina se o serviço admite ou não a dedução/redução da Base de Cálculo do ISS utilizando

valor monetário

Formato: 1 - Não admite; 2 - Admite

8 Dedução/Redução - Valor percentual

Tipo: Número | Tamanho: 1 | Obrigatório: Não

Descrição: Determina se o serviço admite ou não a dedução/redução da Base de Cálculo do ISS utilizando

valor percentual

Formato: 1 - Não admite; 2 - Admite

9 Dedução/Redução - Documentos

Tipo: Número | Tamanho: 1 | Obrigatório: Não

Descrição: Determina se o serviço admite ou não a dedução/redução da Base de Cálculo do ISS utilizando

documentos

Formato: 1 - Não admite; 2 - Admite

Segue abaixo exemplos da formação da linha em um arquivo para upload de serviços.

Cada linha do arquivo .csv deve conter exatamente 8 pipes ( | ), que é o caracter reservado da

funcionalidade para separar os 9 campos existentes para cada serviço (linha do arquivo).

As informações deverão fazer parte de uma mesma célula na planilha, tendo as informações

separadas por pipe (|). A sequência de informações a serem inseridas é a seguinte:

70


<!-- página 71 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura ef59e17db0e9 -->

> **[Figura, página 71, descrita em texto a partir da imagem]**
>
> Diagrama: campos de uma linha do arquivo CSV de serviços
>
> Linha de exemplo, com números apontando cada parte:
> ```
> 07.02.01.001|Serviço qualquer de obra existente no meu Município|1046|20094|4,00|2|1|1
> ```
> - 1: `07.02.01`
> - 2: `001`
> - 3: `Serviço qualquer de obra existente no meu Município`
> - 4: `1046`
> - 5: `20094`
> - 6: `4,00`
> - 7, 8 e 9: `2`, `1`, `1`

1) Código Nacional de Serviços separado por ponto a cada dois dígitos.

2) Três dígitos que correspondem ao código municipal para identificação do serviço no Sistema Nacional da

NFS-e. Caso não seja um serviço desdobrado pelo município esses dígitos deverão ser “000”.

3) Descrição Completa do Serviço. Caso haja desdobramento municipal o campo deve ser preenchido com

a descrição que será utilizada para identificar o desdobramento do código.

4) Código original do serviço no município. Consiste no código de identificação do serviço no município,

antes da NFS-e Nacional.

5) Identificador da legislação vinculada à criação do serviço. Corresponde à legislação cadastrada no

sistema da NFS-e (o número pode ser consultado na Lista Legislação para o ISSQN).

6) Alíquota definida para o serviço.

7) Determina se o serviço admite ou não a dedução/redução da Base de Cálculo do ISS utilizando valor

monetário: 1 - Não admite; 2 – Admite.

8) Determina se o serviço admite ou não a dedução/redução da Base de Cálculo do ISS utilizando valor

percentual: 1 - Não admite; 2 – Admite.

9) Determina se o serviço admite ou não a dedução/redução da Base de Cálculo do ISS utilizando

documentos: 1 - Não admite; 2 – Admite.

<!-- figura 11a44133b6c2 -->

> **[Figura, página 71, descrita em texto a partir da imagem]**
>
> Texto: efeito dos parâmetros de dedução/redução
>
> **Atenção:** "A indicação dos parâmetros de dedução/redução é que vão permitir, ou não, que o emitente indique um valor como serviço e um outro, menor, a título de redução ou dedução. No caso de valor monetário, será aberto apenas o campo de valor no subitem que estiver marcado como "admite". Para percentual, idem. Para a dedução/redução com documentos, apenas se o emitente incluir os dados desses documentos é que será possível a dedução ou redução da base de cálculo (exemplo: notas de aquisição de materiais aplicados na obra, notas de serviços de mão-de-obra tomados como subempreita).
> Finalmente, para a maioria dos casos o sistema ainda faz o batimento da redução ou dedução com a regra da alíquota mínima efetiva de 2% (exceto para construção civil e transporte coletivo municipal de passageiros)."

Ex 1: Serviço com todas as informações descritas

07.02.01.001|Serviço qualquer de obra existente no meu Município|1046|20094|4,00|2|1|1

71


<!-- página 72 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Ex 2: Serviço sem o código original do Município

07.02.01.002|Outro serviço qualquer de obra existente no meu Município||457|2,54|1|2|1

Com o arquivo no formato descrito acima, deve-se clicar na barra de upload ou clicar no ícone

para buscar o arquivo em algum lugar armazenado no computador local:

<!-- figura f70512b534c2 -->

> **[Figura, página 72, descrita em texto a partir da imagem]**
>
> Tela: campo de seleção de arquivo
>
> Campo "Clique para selecionar um arquivo..." com botão de pasta.

Encontrado o caminho do arquivo, deve-se clicar no .

3.5.4. Download da lista de serviços

A ATM poderá realizar o download da lista de serviços através do botão “Download lista de Serviços”.

Isto permite ao gestor municipal verificar a estrutura da lista atual do município. O sistema permite o download

de dois tipos possíveis de formatos:

• Visão simplificada da estrutura da lista de serviços do município que facilita, por exemplo, a

montagem dos códigos de tributação municipal de forma mais ágil. Nesta lista, o arquivo conterá

apenas 3 informações: Código completo (12 posições), Descrição do serviço e Código original

no município (se houver).

• Visão completa, ou seja, a lista com a estrutura dos códigos de tributação atuais com suas

respectivas parametrizações. Nesta lista, o arquivo conterá todas as parametrizações já

realizadas (alíquota e informações de dedução/redução) para cada um dos serviços.

Para fazer o download de todos os serviços cadastrados no sistema na tela ou fazer o download da

<!-- figura 8ee7c17dd5be -->

> **[Figura, página 72, descrita em texto a partir da imagem]**
>
> Tela: Parametrização de Serviços (Município de Bonfim/RR)
>
> "Expectativa para início de vigência: 19/02/2025". Etapa atual Parametrização dos Serviços. Aviso: "Logo abaixo, à esquerda, temos a Lista de Serviços do Sistema Nacional NFS-e, organizada pelos itens da LC116/03 e subitens (que são os próprios subitens da LC116/03 na íntegra ou desdobrados em um ou mais para melhor administração do município no Sistema Nacional NFS-e). Os parâmetros municipais devem ser administrados diretamente nos subitens da lista ou, se o município assim optar, em códigos municipais de tributação criados pelo próprio município abaixo dos subitens da lista de serviços nacionais. Ao clicar sobre os itens da lista de serviços, o painel do lado direito é atualizado com as informações do elemento selecionado. Para avançar ao próximo passo do assistente de parametrização é necessário administrar todos os subitens da lista ou códigos de tributação municipal que tenham sido criados pelo município."
> Botões `Upload de Serviços`, `Download lista de Serviços`, `Listar Pendências`.

lista de serviços (um arquivo .csv) no botão:

Figura 64 - Tela de Parametrização dos Serviços.

Uma nova tela será aberta, com as seguintes opções:

72


<!-- página 73 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 219d2c2f9ea2 -->

> **[Figura, página 73, descrita em texto a partir da imagem]**
>
> Tela: Download de Lista de Serviços
>
> "Selecione abaixo a opção desejada para download. Ambas as opções disponibilizam um arquivo com todos os desdobramentos nacionais e códigos de tributação municipal existentes na lista de serviços do município."
> - **Lista simples**: "Nesta opção o arquivo conterá apenas 3 informações: Código completo (12 posições), Descrição do serviço e Código original no município (se houver)." Botão `Download`.
> - **Lista completa**: "Nesta opção o arquivo conterá todas as parametrizações já realizadas (alíquota e informações de dedução/redução) para cada um dos serviços." Botão `Download`.
>
> Botão `Fechar`.

Figura 65 - Opções de download da lista de serviços.

3.5.4.1. Lista Simples

Nesta opção é disponibilizada a lista de serviços apenas com o código e a descrição do serviço.

<!-- figura 845259d1912a -->

> **[Figura, página 73, descrita em texto a partir da imagem]**
>
> Diagrama: composição do código de serviço
>
> `01.01.01.000`: a parte `01.01.01` é o Código de Tributação Nacional; a parte `000` é o Código de Tributação Municipal.

Ao fazer o download das informações, o arquivo gerado é no formato csv e as informações são

disponibilizadas na seguinte formatação:

<!-- figura 3ee23d127663 -->

> **[Figura, página 73, descrita em texto a partir da imagem]**
>
> Exemplo: arquivo da lista simples aberto em planilha
>
> ```
> 01.01.01.000|Análise e desenvolvimento de sistemas.|
> 01.02.01.000|Programação.|
> 01.03.01.000|Processamento de dados, textos, imagens, vídeos, páginas eletrônicas, aplicativos e sistemas de informação, entre outros formatos, e congêneres.|
> 01.03.02.000|Armazenamento ou hospedagem de dados, textos, imagens, vídeos, páginas eletrônicas, aplicativos e sistemas de informação, entre outros formatos, e congêneres.|
> 01.04.01.000|Elaboração de programas de computadores, inclusive de jogos eletrônicos, independentemente da arquitetura construtiva da máquina em que o programa será executado, incluindo tablets [cortado]
> 01.05.01.000|Licenciamento ou cessão de direito de uso de programas de computação.|
> 01.06.01.000|Assessoria e consultoria em informática.|
> 01.07.01.000|Suporte técnico em informática, inclusive instalação, configuração e manutenção de programas de computação e bancos de dados.|
> 01.08.01.000|Planejamento, confecção, manutenção e atualização de páginas eletrônicas.|
> ```

Figura 66 - Leiaute do arquivo da lista de serviços simples.

3.5.4.2. Lista Completa

É disponibilizada também a lista de serviços completa, contendo todas as parametrizações realizadas

até o momento para o município e a formatação completa para um possível preenchimento pelo município,

para posteriormente, fazer o upload do arquivo no sistema.

73


<!-- página 74 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura da0b224a0919 -->

> **[Figura, página 74, descrita em texto a partir da imagem]**
>
> Exemplo: arquivo da lista simples aberto em planilha
>
> ```
> 01.01.01.000|Análise e desenvolvimento de sistemas.|
> 01.02.01.000|Programação.|
> 01.03.01.000|Processamento de dados, textos, imagens, vídeos, páginas eletrônicas, aplicativos e sistemas de informação, entre outros formatos, e congêneres.|
> 01.03.02.000|Armazenamento ou hospedagem de dados, textos, imagens, vídeos, páginas eletrônicas, aplicativos e sistemas de informação, entre outros formatos, e congêneres.|
> 01.04.01.000|Elaboração de programas de computadores, inclusive de jogos eletrônicos, independentemente da arquitetura construtiva da máquina em que o programa será executado, incluindo tablets [cortado]
> 01.05.01.000|Licenciamento ou cessão de direito de uso de programas de computação.|
> 01.06.01.000|Assessoria e consultoria em informática.|
> 01.07.01.000|Suporte técnico em informática, inclusive instalação, configuração e manutenção de programas de computação e bancos de dados.|
> 01.08.01.000|Planejamento, confecção, manutenção e atualização de páginas eletrônicas.|
> ```

Figura 67 - Leiaute da lista de serviços completa.

Uma vez realizado o download da lista de serviços ficará mais simples o preenchimento de todas as

informações necessárias para o posterior upload do arquivo no sistema.

3.5.5. Listagem de Pendências

O sistema permite ao gestor municipal verificar a ocorrência de “buracos” na parametrização da lista de

serviços, ou seja, se algum item de parametrização da lista (alíquota, dedução/redução) faltou em algum serviço.

O código de tributação municipal é um item da lista a ser administrado, ou seja, ele deve possuir os parâmetros

de alíquota e dedução/redução caso seja criado abaixo de algum subitem da lista de serviços nacional padrão do

sistema. Ao acionar o comando para listar as pendências o sistema exibe uma lista de itens pendentes de alguma

parametrização.

74


<!-- página 75 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.6. Cadastro de Contribuintes (CNC)

<!-- figura ae42eea63e02 -->

> **[Figura, página 75, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas, "Cadastro de Contribuintes" atual
>
> Etapas (todas marcadas): Informações do Município; Legislação para o ISSQN; Configuração do Convênio; Parametrização de Eventos; Parametrização dos Serviços; `Cadastro de Contribuintes`; Regimes Especiais de Tributação; Retenções do ISSQN; Benefícios Municipais; Conclusão da Parametrização.

O Sistema Nacional NFS-e utiliza as bases RFB (CNPJ / CPF) como base principal de informações dos

contribuintes para emissão de NFS-e. O município tem o Cadastro Nacional Complementar (CNC) NFSe, que

é uma base de dados específica do sistema nacional para complementar informações de quaisquer

contribuintes.

O Cadastro Nacional Complementar (CNC) NFS-e:

• É um dos módulos do Sistema Nacional NFS-e e estará disponível para os municípios que

efetivarem convênio com o Sistema Nacional da Nota Fiscal de Serviços Eletrônica – SN NFS-e;

• É uma base de dados nacional de contribuintes do ISSQN, composta por informações de

contribuintes que o município deseje complementar ou utilizar em detrimento às informações

provenientes das bases RFB (CNPJ / CPF);

• É operado no âmbito do Sistema Nacional NFS-e e mantido pelos municípios, sendo cada

município responsável pelo cadastramento e atualização das informações complementares dos

contribuintes que forem registrados;

• Será composto pelas informações cadastrais complementares dos contribuintes que tiverem

dados complementares informados pelos municípios conveniados ao Sistema Nacional NFS-e na

situação “Ativo”, conforme ERNPAINELNACIONAL-SNNFSe.pdf.;

• Facilitará a distribuição de todas as informações cadastrais dos contribuintes que estiverem

registrados no CNC NFS-e. Esta distribuição entre os municípios se faz independentemente do

momento de ativação do convênio do município com o Sistema Nacional NFS-e. Cada município

que estiver ativo no Sistema Nacional NFS-e poderá acessar todas as informações desde o início

de funcionamento deste cadastro complementar;

Para o correto funcionamento do CNC NFS-e é indispensável o atributo de “Indicador Municipal (IM)”

para cada registro de contribuintes CPF e CNPJ. Os valores e formatos atribuídos para os registros são abertos

para que cada município estabeleça sua estrutura de IM, desde que seja formado por até 15 caracteres.

Caso o município habilite a opção pelos emissores públicos nacionais como situação padrão para os

contribuintes com endereço em seu território de acordo com o cadastro RFB, deverá ser informado se a

situação padrão de emissão se aplica a todos os contribuintes ou apenas aos contribuintes do Simples

Nacional, pois é possível que seja autorizado antecipadamente o uso dos emissores públicos nacionais apenas

para contribuintes optantes pelo Simples Nacional para evitar dúvidas e possíveis dificuldades operacionais

na emissão de notas fiscais a partir de 1º de novembro de 2026, quando todas as empresas optantes pelo

75


<!-- página 76 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Simples Nacional passarão a emitir suas Notas Fiscais de Serviços eletrônicas (NFS-e) exclusivamente por

meio do Emissor Nacional, seja pelo portal web, aplicativo móvel ou API.

Caso marquem a opção “Não Habilitado”, só serão autorizados a emitir pelo Emissor Nacional aqueles

cadastrados no CNC deste município.

<!-- figura 6539baa7a99d -->

> **[Figura, página 76, descrita em texto a partir da imagem]**
>
> Tela: seção EMISSORES PÚBLICOS NACIONAIS (WEB, MOBILE, API)
>
> Aviso: "Os Emissores Públicos Nacionais são: 1. Sefin Nacional NFS-e - Módulo composto por várias API de consulta, recepção, validação e autorização dos DF-e enviados pelos contribuintes; 2. Emissor Público Nacional NFS-e - Web - Módulo para web que realiza a emissão de NFS-e, Consulta NFS-e emitidas e recebidas, emissão de Eventos de NFS-e, dentre outras funcionalidades; 3. Emissor Público Nacional NFS-e - Mobile - Versão móvel do Emissor Público Nacional NFS-e que permite a emissão de NFS-e simplificada via dispositivos móveis."
> - `O município irá utilizar os Emissores Públicos Nacionais (API, Móvel e Web)?*`: Sim (marcada); Não.
> - `Qual é a situação padrão para emissão dos contribuintes, com endereço no município, do cadastro CNPJ da RFB?*`: Habilitado (marcada); Não Habilitado.
> - `A situação padrão de emissão se aplica à todos os contribuintes ou apenas aos contribuintes do Simples Nacional (ME/EPP)?*`: Todos os Contribuintes; Apenas enquadrados no Simples Nacional (ME/EPP) (marcada).

Figura – Configuração do Convênio

Poderão ser realizadas alterações no CNC para que sejam informados contribuintes enquadrados no

Simples Nacional para os quais o município não deseje conceder permissão para a emissão pelos Emissores

Nacionais.

No caso de contribuintes pessoa física (CPF), o município tem obrigação de habilitá-los diretamente

no CNC, mesmo que tenha marcado a opção “Habilitado” na situação padrão para emissão, diferentemente

do que ocorre com o CNPJ.

Pelo CNC, o município também pode registrar informações complementares que possibilitem ou

impossibilitem o contribuinte de emitir Notas Fiscais de Serviço eletrônicas (NFS-e) no Sistema Nacional. Por

exemplo, inclusive é possível atribuir um endereço a um contribuinte diverso do endereço do cadastro RFB.

O contribuinte, a partir da informação do "Indicador Municipal" cadastrado no CNC de um município,

poderá realizar a emissão de uma NFS-e pelos Emissores Públicos Nacionais como contribuinte deste

município, mesmo que o seu município de estabelecimento/domicílio (aquele que consta no cadastro RFB)

seja de um município diverso que tenha optado, no Painel Administrativo Municipal, por NÃO utilizar os

Emissores Públicos Nacionais.

• Exemplo:

Contribuinte X:

Município de estabelecimento no cadastro RFB: Rio de Janeiro/RJ

Cadastrado e autorizado no CNC do município de São Paulo/SP com indicador municipal "123"

Se Rio de Janeiro/RJ optou pelo uso dos emissores públicos nacionais, X poderá emitir por Rio de

Janeiro/RJ ou por São Paulo/SP (caso informe o indicador municipal "123" na emissão);

76


<!-- página 77 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Se Rio de Janeiro/RJ NÃO optou pelo uso dos emissores públicos nacionais, X só poderá emitir por

São Paulo/SP informando o indicador municipal "123" na emissão;

Através do Painel Administrativo Municipal o sistema permite que a administração tributária municipal

gerencie seus contribuintes no CNC por duas funcionalidades:

• Gerenciar informações complementares de um contribuinte por vez e;

• Gerenciar informações complementares de um ou mais contribuintes através do Upload de Arquivo

com informações complementares;

Definições do Sistema

• É importante ressaltar que todo o sistema está orientado para usar informações de uma tríade

constituída por Código do Município, CNPJ/CPF e Indicador Municipal (IM) de um estabelecimento,

informados pelo município. Desta maneira, ao longo deste documento, todas referências a tríade

“Município/CNPJ/IM” ou “Município/CPF/IM” devem ser levadas no contexto de que o par CNPJ/IM

ou CPF/IM foi informado por um determinado Município.

• O mesmo CNPJ/CPF pode ser informado por mais de um município e em um mesmo município,

desde que tenha inscrições municipais diferentes.

• O CNC NFS-e possibilita o gerenciamento das informações permitindo a inclusão e alteração de

informações complementares. Uma das informações é a situação cadastral do contribuinte no CNC,

que permite a exclusão lógica do contribuinte do cadastro, finalizando assim as informações

complementares para este contribuinte neste município no CNC.

• Para a emissão de uma NFS-e, de um contribuinte, por um determinado município emissor, que

tenha o registro deste contribuinte no CNC, mas com a informação complementar que representa a

exclusão lógica, como definido anteriormente, serão consideradas as informações básicas

provenientes dos cadastros RFB (CNPJ/CPF).

• O município será responsável pelo envio das informações complementares respeitando as regras do

LEIAUTE_CNC do documento ANEXO_III-CNCSNNFSe.xlsx, para cada tipo de manutenção

(inclusão, alteração).

• Será gerado histórico para cada alteração enviada e realizada no CNC NFS-e.

• Importante ressaltar que todo o Sistema Nacional da NFS-e leva em consideração a vigência das

informações como por exemplo, alíquotas, benefícios, reduções e etc. Para as movimentações de

alteração o mesmo conceito será utilizado.

• A “Exclusão Lógica” (Situação Cadastral no CNC – Ativo/Inativo) não considera períodos de vigência

pois uma vez inativado o registro complementar do contribuinte deixa de existir no CNC e o sistema

passa a utilizar os dados provenientes dos cadastros RFB para um determinado CNPJ/CPF.

77


<!-- página 78 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

• Para o processamento das solicitações de movimentação de um contribuinte o CNC NFS-e irá

considerar a chave única formada pelo código do município, o CNPJ/CPF e a IM do contribuinte

informados.

• É de responsabilidade do município a definição da necessidade de envio das movimentações

relativas aos seus contribuintes. O CNC NFS-e deverá fazer os processamentos das solicitações tão

logo as receba.

O envio do CNC é opcional, porém se o município tiver interesse em cadastrar o

indicador municipal (inscrição municipal, por exemplo) para todos os seus

contribuintes, deverá enviar o CNC para todos eles e realizar as atualizações quando

necessárias.

<!-- figura 979a9569c850 -->

> **[Figura, página 78, descrita em texto a partir da imagem]**
>
> Tela: assistente, Contribuintes locais (vazia)
>
> Botões `+ Novo`, `Upload`, atualizar; busca "Pesquisar por CPF/CNPJ, Nome/Razão Social ou Inscrição Municipal". "Nenhum registro encontrado". Botões `< Voltar`, `Avançar >`.

Figura 68 - Tela de cadastro do CNC quando a opção de Cadastro da RFB é selecionada no passo

“Configuração do convênio”

<!-- figura e12511e71b28 -->

> **[Figura, página 78, descrita em texto a partir da imagem]**
>
> Texto: gestão de contribuintes após o convênio
>
> **Atenção:** "Após a ativação do convênio, o Painel Administrativo Municipal continuará tendo disponível todas as funcionalidades de gestão relativas aos cadastros de contribuinte, compreendendo a inclusão de novos contribuintes, a edição de dados dos contribuintes existentes e a habilitação/desabilitação para emissão de NFS-e."

É possível o cadastro de cada contribuinte individualmente ou o upload de um arquivo com uma lista.

3.6.1. Cadastrar um Contribuinte Local na página Web

Neste item do menu é disponibilizada a possibilidade de cadastrar cada contribuinte individualmente,

por meio da página na internet.

Na tela abaixo, clicar em :

78


<!-- página 79 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 979a9569c850 -->

> **[Figura, página 79, descrita em texto a partir da imagem]**
>
> Tela: assistente, Contribuintes locais (vazia)
>
> Botões `+ Novo`, `Upload`, atualizar; busca "Pesquisar por CPF/CNPJ, Nome/Razão Social ou Inscrição Municipal". "Nenhum registro encontrado". Botões `< Voltar`, `Avançar >`.

Figura 69 - Tela inicial do cadastro de Contribuintes

Ao selecionar essa opção, as seguintes informações são solicitadas pelo sistema:

<!-- figura df75f73335ed -->

> **[Figura, página 79, descrita em texto a partir da imagem]**
>
> Tela: Cadastrar contribuinte local
>
> Campos `CPF/CNPJ*`, `Nome/Razão Social` (desabilitado), `Inscrição Municipal*`, `Data Inscrição Municipal*`. **ENDEREÇO**: `CEP*`, `Município`, `Logradouro*`, `Bairro*`, `Número*`, `Complemento`.

Figura 70 - Campos de preenchimento relativos à identificação do contribuinte e ao seu endereço.

• CPF/CNPJ: neste campo deverão ser digitados os algarismos referentes aos números de registros

perante a Receita Federal do Brasil;

● Nome/Razão Social: este campo é carregado automaticamente pelo sistema quando do

preenchimento do CPF/CNPJ, de acordo com as informações cadastradas na RFB;

● Inscrição Municipal: deverão ser digitados os algarismos da inscrição municipal do contribuinte que

está sendo cadastrado;

● Data da Inscrição Municipal: a data da realização da inscrição municipal deverá ser inserida nesse

campo, no formato DD/MM/AAAA;

● Informações de Endereço do contribuinte: primeiramente deverá ser incluído o número do CEP do

endereço do contribuinte. O sistema automaticamente preencherá o campo “Município” e se

79


<!-- página 80 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

disponíveis, as informações de logradouro e bairro. As demais informações deverão ser completadas

pela ATM: número e complemento (este apenas se houver);

<!-- figura 88f8062274a7 -->

> **[Figura, página 80, descrita em texto a partir da imagem]**
>
> Texto: restrição do CEP do contribuinte
>
> **Atenção:** "O CEP a ser inserido no cadastro dos contribuintes deverá pertencer ao Município."

• Informações de contato: caso deseje, a ATM poderá preencher os campos de telefone e e-mail

para contato com o contribuinte.

<!-- figura daa605ac3162 -->

> **[Figura, página 80, descrita em texto a partir da imagem]**
>
> Tela: contato e situação cadastral do contribuinte
>
> **CONTATO**: `Telefone`, `E-mail`. **SITUAÇÃO CADASTRAL**: `Status para emissão de NFS-e*` (Habilitado; Não Habilitado), `Situação`, `Motivo Situação`.

Figura 71 - Informações relativas ao contato com o contribuinte e à sua situação cadastral perante

o município.

• Informações de situação cadastral: a ATM deverá indicar se o contribuinte está habilitado ou não à

emissão da NFS-e e se desejar, poderá incluir a situação cadastral do contribuinte e o motivo da

situação;

• ● Situação: a ATM poderá indicar neste campo a situação em que se encontra o cadastro do

contribuinte no município (por exemplo, “Atualizado”, etc).

• ● Motivo da situação: caso a situação exija algum esclarecimento, ele poderá ser realizado neste

campo.

<!-- figura 29ef801f48d1 -->

> **[Figura, página 80, descrita em texto a partir da imagem]**
>
> Texto: campos informativos de situação
>
> **Atenção:** "Os campos "Situação" e "Motivo da situação" estão disponíveis apenas para registro de mera informação para uso da própria ATM, não tendo impacto nas funcionalidades do Sistema Nacional NFS-e."

Uma vez realizadas todas as configurações, a ATM deverá as informações. Uma mensagem

de confirmação será exibida no início da página e o contribuinte poderá ser visualizado na lista de contribuintes

locais.

80


<!-- página 81 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 7e1d8c27d1e0 -->

> **[Figura, página 81, descrita em texto a partir da imagem]**
>
> Tela: contribuinte cadastrado no CNC
>
> Aviso: "O contribuinte foi cadastrado com sucesso no CNC". Contribuintes locais: botões `+ Novo`, `Upload`, busca. Colunas `Atualização`, `CPF/CNPJ`, `Inscrição Municipal`, `Nome/Razão Social`, `Emissão NFS-e`. Linha: 11/05/22 16:29, inscrição 128. "Total de 1 registro". Botões `< Voltar`, `Avançar >`.

Figura 72 - Tela de confirmação da inserção do contribuinte.

3.6.1.1 Autorização de uso dos Emissores Públicos

Esta funcionalidade foi desenvolvida para permitir que o município realize uma adoção faseada do

Sistema Nacional da NFS-e, definindo quais contribuintes devem emitir o documento fiscal em cada

sistema (próprio ou nacional), em momentos distintos.

Por meio dessa parametrização, é possível configurar individualmente o contribuinte, indicando qual

sistema de emissão ele utilizará. Isso viabiliza uma migração gradual e planejada, por etapas, reduzindo

os impactos tanto para os contribuintes quanto para a administração municipal.

Informar a data inicial de autorização do contribuinte para emissão de NFS-e nos emissores públicos do

Sistema Nacional NFS-e.

A data informada deve ser igual ou superior à data do indicador municipal, que por sua vez deve ser

maior ou igual a data de cadastro do contribuinte na RFB. Uma vez cadastrada, a data de autorização de uso

dos emissores só poderá ser editada caso a data informada seja posterior a data atual.

<!-- figura ca45479f341d -->

> **[Figura, página 81, descrita em texto a partir da imagem]**
>
> Tela: AUTORIZAÇÃO DE USO DOS EMISSORES PÚBLICOS
>
> Aviso: "Data inicial de autorização do contribuinte para emissão de NFS-e nos emissores públicos do Sistema Nacional NFS-e." Campo `Data de Início*`.

Figura 73 - Tela para inclusão da data da autorização de uso dos emissores públicos.

3.6.1.2. Situação para emissão de NFS-e

Este parâmetro indica se o contribuinte está Autorizado ou Suspenso a emitir NFS-e

81


<!-- página 82 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 294982c59237 -->

> **[Figura, página 82, descrita em texto a partir da imagem]**
>
> Tela: SITUAÇÃO PARA EMISSÃO DE NFS-E
>
> Aviso: "Situação do contribuinte para emissão de NFS-e pelo município em qualquer data de competência." "Qual é a situação para emissão de NFS-e?*": Autorizado; Suspenso.

Figura 74 - Tela para marcar a situação para emissão da NFS-e.

3.6.1.3. Situação cadastral

Este parâmetro mostra a situação do registro do contribuinte no CNC NFS-e pelo município (Ativo ou Inativo). A marcação da situação inativo representa a exclusão lógica do registro no CNC e não poderá ser alterada.

Se Inativo, informar a “descrição e o motivo da situação”.

<!-- figura 393996e92946 -->

> **[Figura, página 82, descrita em texto a partir da imagem]**
>
> Tela: SITUAÇÃO CADASTRAL
>
> Aviso: "Situação do registro do contribuinte no CNC NFS-e pelo município. A situação inativo representa a exclusão lógica do registro no CNC e não poderá ser alterada." "Situação cadastral do contribuinte*": Ativo; Inativo. Campos `Descrição Situação`, `Motivo Situação`.

Figura 75 - Tela para marcar a situação cadastral d contribuinte no CNC.

Ao final do preenchimento, clicar em “Salvar” para confirmar a inclusão do contribuinte.

3.6.2. Upload de Arquivo de Contribuintes do Município

O sistema da NFS-e de Nacional permite que em um único procedimento a ATM inclua as informações

de um ou mais contribuintes.

Para isso deverá ser carregado no sistema um arquivo seguindo o leiaute disponibilizado na página de

upload.

A funcionalidade permite em um único procedimento incluir as informações de um ou mais

contribuintes.

82


<!-- página 83 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 0671bc8f4f21 -->

> **[Figura, página 83, descrita em texto a partir da imagem]**
>
> Tela: Upload de Contribuintes
>
> Campo "Clique para selecionar um arquivo..."; botões `Upload`, `Leiaute do arquivo`, `Arquivo de exemplo`.
> "Observações:
> 1. O upload de arquivos é destinado para cadastramento de novos contribuintes no CNC. **Caso o contribuinte informado no arquivo já exista na base do CNC ele será atualizado obedecendo a regra de limite de atualizações diárias que é de três atualizações.**
> 2. A extensão do arquivo obrigatoriamente deve ser .CSV.
> 3. O arquivo deve conter um contribuinte por linha.
> 4. Os campos que compõem cada linha devem ser separados por **Pipe ( \| )**.
> 5. O tamanho do arquivo deve ser de até 300 Kb (cerca de 2000 contribuintes).
> 6. O resultado do processamento de um arquivo de upload fica disponível para consulta até sete dias após sua realização ou até que um novo upload seja realizado.
> 7. Para informações detalhadas, consulte o leiaute nas opções abaixo."
>
> Botão `Cancelar`.

Figura 76 - Página de upload do arquivo com os contribuintes cadastrados no município.

<!-- figura 7562976356f5 -->

> **[Figura, página 83, descrita em texto a partir da imagem]**
>
> Texto: condições do arquivo de upload de contribuintes
>
> **Atenção:** "O arquivo a ser carregado pelo sistema deverá satisfazer às seguintes condições:
> - O upload de arquivos é destinado para cadastramento de novos contribuintes no CNC. Caso o contribuinte informado no arquivo já exista na base do CNC ele será atualizado obedecendo a regra de limite de atualizações diárias que é de três atualizações.
> - A extensão do arquivo obrigatoriamente deve ser .CSV.
> - O arquivo deve conter um contribuinte por linha.
> - Os campos que compõem cada linha devem ser separados por Pipe ( \| ).
> - O tamanho do arquivo deve ser de até 300 Kb (cerca de 2000 contribuintes).
> - O resultado do processamento de um arquivo de upload fica disponível para consulta até sete dias após sua realização ou até que um novo upload seja realizado."

Os campos não obrigatórios não precisam ser informados, mas o campo deve estar representado na

linha com o conteúdo vazio.

Ao clicar em o sistema mostrará a descrição de todos os campos e a

regra de formação de cada um deles, conforme tela abaixo:

83


<!-- página 84 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 575bfa42a1dd -->

> **[Figura, página 84, descrita em texto a partir da imagem]**
>
> Tela: Leiaute do arquivo CSV para upload de contribuintes
>
> **Formação da linha**: "Cada linha do arquivo .csv deve conter exatamente 15 pipes ( \| ), que é o caracter reservado da funcionalidade para separar os 15 campos possíveis para cada contribuinte (linha do arquivo). O primeiro campo possui apenas o pipe de separação com o segundo campo, conforme leiaute; O último campo possui o pipe indicando a finalização, conforme leiaute; Ex:"
> ```
> CPF ou CNPJ|Indicador Municipal|Data do Indicador Municipal|CEP|Logradouro|Bairro|Número|Complemento|Telefone|E-mail|Situação|Motivo da Situação|Situação Emissão NFS-e|
> ```
> "Os campos não obrigatórios não precisam ser informados, mas o campo deve estar representado na linha com o conteúdo vazio;
> Obs 1: É obrigatório informar o grupo de informações complementares de endereço quando o município do endereço, nos cadastros RFB para o contribuinte informado, for diferente do município que está registrando informações complementares para o contribuinte no CNC NFS-e.
> Obs 2: É opcional o grupo de informações complementares de endereço quando o município do endereço, nos cadastros RFB para o contribuinte informado, for igual do município que está registrando informações complementares para o contribuinte no CNC NFS-e. Os campos do grupo de endereço, que são obrigatórios pelo leiaute (CEP\|Logradouro\|Bairro\|Número\|) e opcional (Complemento\|), podem não ser informados pois pertencem ao grupo endereço, que é opcional conforme regra."
>
> **Definição dos campos**
>
> | # | Campo | Tipo | Tamanho | Obrigatório | Descrição | Formato | Importante |
> |---|---|---|---|---|---|---|---|
> | 1 | CPF/CNPJ | Numérico | 11 ou 14 | Sim | Inscrição Nacional única do contribuinte no cadastro CPF ou cadastro CNPJ. | Para CPF, informar 11 dígitos numéricos. Para CNPJ, informar 14 dígitos numéricos. | Quando necessário, completar com zeros à esquerda para atingir os 11 dígidos (CPF) ou 14 dígitos (CNPJ). |
> | 2 | Indicador Municipal | Numérico | 1-15 | Sim | Número do indicador do contribuinte no município. | De 1 a 15 dígitos numéricos. | O indicador municipal é única. Não é permitido existir mais de um contribuinte com a mesma inscrição. |
> | 3 | Data do Indicador Municipal | Data | 10 | Sim | Data em que foi criada o indicador municipal do contribuinte. | AAAA-MM-DD | Esta data deve ser posterior ou igual à data de inscrição do contribuinte nos cadastros RFB [cortado] [?] |
>
> Botão `Fechar`.

Figura 77 - Descrição de todos os campos exigidos no leiaute do arquivo a ser carregado no sistema NFS-e.

84


<!-- página 85 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Ex:

CPF/CNPJ|IndicadorMunicipal|DatadoIndicadorMunicipal|NomeFantasia|CEP|Bairro|Logradouro|Número|Co

mplemento|Telefone|E-mail|Situação|Motivo da Situação|Situação Emissão NFS-e| Situação Cadastral do

Contribuinte no CNC|Data de Autorização de Uso dos Emissores Públicos

Ao acionar o botão “Arquivo de exemplo” a ATM poderá fazer o download do arquivo configurado

seguindo todas as regras impostas pelo sistema.

Para fazer o upload do arquivo na página, a ATM deverá acionar o botão, selecionar o arquivo desejado

e em seguida “Upload”.

Em seguida é aberta uma página de resultado do upload do arquivo, em que pode ser verificada a

data do upload, a quantidade de registros contidas no arquivo, quantos registros foram realizados com

sucesso, qual o limite de atualização diária de registros e a quantidade de registros não processados.

<!-- figura f4adc448a7c1 -->

> **[Figura, página 85, descrita em texto a partir da imagem]**
>
> Tela: Resultado do Upload de contribuintes
>
> `Nome do arquivo`: ExemploArquivoUploadCNC preenchidp.csv; `Data do upload`: 11/05/22 16:55; `Total de registros`: 1. Quadros: 0 PROCESSADOS COM SUCESSO; 0 LIMITE MÁXIMO DE ATUALIZAÇÃO DIÁRIA; 1 NÃO PROCESSADOS. Botões `Novo upload`, `Voltar Contribuintes`, `Baixar não processados`.

Figura 78 - Tela de resultado do arquivo escolhido para upload.

<!-- figura 0bcdb3a77811 -->

> **[Figura, página 85, descrita em texto a partir da imagem]**
>
> Exemplo: arquivo de exemplo de contribuintes aberto em planilha
>
> Linha 1 (na ordem mostrada, com `Bairro` antes de `Logradouro`):
> ```
> <CPF/CNPJ>|<InscricaoMunicipal>|<DataInscricaoMunicipal>|<Cep>|<Bairro>|<Logradouro>|<Numero>|<Complemento>|<Telefone>|<Email>|<Situacao>|<MotivoSituacao>|<SituacaoEmissaoNFSe>|
> ```

Figura 79 – Modelo de arquivo para upload.

3.6.3. Editar Informações de um Contribuinte

Após a inclusão de um contribuinte, ao clicar nos três pontos, é possível fazer a Edição, visualizar

detalhes, verificar o Histórico ou Desabilitar a emissão de NFS-e.

85


<!-- página 86 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 2bb02ff6393e -->

> **[Figura, página 86, descrita em texto a partir da imagem]**
>
> Tela: Contribuintes locais, "Edição/Detalhes" destacado (imagem desfocada)
>
> Aviso: "O contribuinte foi cadastrado com sucesso no CNC". Colunas `Atualização`, `CPF/CNPJ`, `Inscrição Municipal`, `Nome/Razão Social`; linha 18/03/25 17:46, inscrição 414191291200929 [?]. Menu: `Edição/Detalhes` (destacado), `Histórico`, `Desabilitar emissão de NFS-e`; seta verde no botão do menu.

Figura 80 – Tela com a lista dos contribuintes cadastrados opção “Edição/Detalhes”.

3.6.4. Visualizar Histórico de Alterações de Informações do Contribuinte

Para o contribuinte selecionado será apresentado seu CPF/CNPJ e respectivo Nome/Razão Social e uma

linha do tempo com as alterações efetuadas evidenciando:

• O campo alterado

• A informação anterior e a informação alterada (De “xxx” Para “YYY”)

• Data da alteração

• Usuário responsável pela alteração (CPF)

<!-- figura 4073c8feb760 -->

> **[Figura, página 86, descrita em texto a partir da imagem]**
>
> Tela: Contribuintes locais, "Histórico" destacado (imagem desfocada)
>
> Aviso: "O contribuinte foi cadastrado com sucesso no CNC". Linha 18/03/25 17:46, inscrição 414191291200929 [?]. Menu: `Edição/Detalhes`, `Histórico` (destacado), `Desabilitar emissão de NFS-e`; seta verde no botão do menu.

Figura 81 – Tela com a lista dos contribuintes cadastrados opção “Histórico”.

3.6.5. Desabilitar Emissão de NFS-e

Será apresentada uma janela de confirmação informando que caso seja confirmada a solicitação, o

contribuinte não poderá emitir mais NFS-e até que seja habilitado novamente pelo Gestor do município.

86


<!-- página 87 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura ce1fcf23c810 -->

> **[Figura, página 87, descrita em texto a partir da imagem]**
>
> Tela: Contribuintes locais, "Desabilitar emissão de NFS-e" destacado (imagem desfocada)
>
> Aviso: "O contribuinte foi cadastrado com sucesso no CNC". Linha 18/03/25 17:46, inscrição 414191291200929 [?]. Menu: `Edição/Detalhes`, `Histórico`, `Desabilitar emissão de NFS-e` (destacado); seta verde no botão do menu.

Figura 82 – Tela com a lista dos contribuintes cadastrados opção “Desabilitar emissão de NFS-e”.

<!-- figura 3fc82b658cf9 -->

> **[Figura, página 87, descrita em texto a partir da imagem]**
>
> Tela: confirmação de desabilitação de emissão
>
> "**Confirmação**: Ao realizar esta operação o contribuinte não poderá emitir novas NFS-e no Sistema Nacional até que seja habilitado novamente pela administração municipal. Deseja continuar?" Botões `SIM`, `NÃO`.

Figura 83 – Tela para confirmação da desabilitação da emissão de

NFS-e

87


<!-- página 88 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.7. Regimes Especiais de Tributação

<!-- figura d49c180c1db9 -->

> **[Figura, página 88, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas, "Regimes Especiais de Tributação" atual
>
> Etapas (todas marcadas): Informações do Município; Legislação para o ISSQN; Configuração do Convênio; Parametrização de Eventos; Parametrização dos Serviços; Cadastro de Contribuintes; `Regimes Especiais de Tributação`; Retenções do ISSQN; Benefícios Municipais; Conclusão da Parametrização.

Neste passo da parametrização, serão inseridas no sistema informações a respeito dos regimes

especiais de tributação que são admitidos pela ATM.

Para o Sistema NFS-e, a expressão “regime especial de tributação” se aplica a notas que serão geradas

pelos emitentes indicados sem o cálculo do ISS no documento, uma vez que a eventual base de cálculo do

imposto, nessas situações, pode não ser o preço dos serviços (exemplo: profissionais autônomos pessoa física

e sociedade de profissionais) ou cujo cálculo será realizado por outra via ou método (notário ou estimativa).

Além disso, em relação aos optantes do Simples Nacional, esse regime se sobrepõe aos demais regimes

especiais aqui descritos, ou seja, a opção pelo SN prevalece, não sendo possível indicar um segundo regime

por ocasião da geração da NFS-e, ainda que o mesmo tenha sido cadastrado na parametrização descrita neste

tópico (exceção feita à sociedade de serviços contábeis, por conta da regra do SN que permite recolher o ISS

por fora do regime nacional das ME e EPP, de acordo com a legislação do Município).

Os Regimes Especiais de Tributação somente podem ser definidos após a definição da alíquota para

um “desdobro” da lista. Assim como os outros parâmetros tratados até agora, exceto código de tributação

municipal, a administração destes parâmetros é realizada nos desdobros dos subitens da lista de serviços

nacional.

Importante explicitar que, para os municípios com opção de utilização de informações cadastrais através

da RFB, os regimes especiais de tributação serão definidos por subitens da lista de serviços no momento da

parametrização da lista de serviços.

Para os municípios com opção de cadastrar seus contribuintes pela funcionalidade CNC, os regimes

especiais de tributação deverão ser parametrizados no momento da inclusão dos contribuintes.

Cada regra de parametrização de regimes especiais de tributação incluídas tem um identificador único.

O identificador tem a seguinte regra de formação: 7 dígitos para o código do município, 2 dígitos para o tipo

de parâmetro e 5 dígitos sequenciais únicos por município/parâmetro;

88


<!-- página 89 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 7a9cfd14cb39 -->

> **[Figura, página 89, descrita em texto a partir da imagem]**
>
> Tela: Regimes Especiais de Tributação (sem configuração)
>
> Aviso: "Para avançar para o próximo passo do assistente de parametrização é necessário configurar cada um dos Regimes Especiais de Tributação disponíveis no Sistema Nacional NFS-e. Esta parametrização poderá ser alterada quando o convênio já estiver ativo."
> Colunas `Nome`, `Configuração atual`, `Início de Vigência` (todas "-"): Ato Cooperado; Estimativa; Microempresa Municipal; Notário ou Registrador; Profissional Autônomo; Sociedade de Profissionais. Botões `< Voltar`, `Avançar >`.

Figura 84 - Regimes Especiais de Tributação a serem configurados.

3.7.1. Configuração de Regimes Especiais de Tributação no painel

Ao clicar nos 3 pontos, no final de cada um dos regimes cadastrados, é possível selecionar a opção

“Configurar” para cada uma das opções exibidas na tela:

● Ato Cooperado

● Estimativa

● Microempresa Municipal

● Notário ou Registrador

● Profissional Autônomo

● Sociedades de Profissionais

● Outros

89


<!-- página 90 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 170001dace79 -->

> **[Figura, página 90, descrita em texto a partir da imagem]**
>
> Tela: Regimes Especiais com opção "Configurar"
>
> Mesma lista de seis regimes (Ato Cooperado, Estimativa, Microempresa Municipal, Notário ou Registrador, Profissional Autônomo, Sociedade de Profissionais), sem configuração. Menu da linha Ato Cooperado (destacado): `Configurar`.

Figura 85 - Seleção da configuração de cada item dos Regimes Especiais de Tributação.

Para cada um dos regimes especiais mencionados anteriormente, a ATM deverá preencher:

<!-- figura acd0c7cc9015 -->

> **[Figura, página 90, descrita em texto a partir da imagem]**
>
> Tela: Configuração de Regime Especial de Tributação - Ato Cooperado
>
> **CONFIGURAÇÃO**: "Selecione abaixo a opção mais adequada:*": Não admitido pelo município; Informado na DPS pelo Emitente - Sem verificação; Atribuído para contribuinte(s) específico(s).
> **PERÍODO DE VIGÊNCIA**: "Durante a ativação do convênio, a data de início de vigência deve obrigatoriamente ser igual a data de expectativa para ativação do próprio convênio." `Início da vigência*`: 04/07/2023.
> **LEGISLAÇÃO VINCULADA**: `Legislação*` (lista). Botões `Salvar`, `Cancelar`.

Figura 86 - Configuração dos regimes especiais de tributação.

• Configuração: nesse campo deverá ser selecionado se o município não admite o tipo de regime em

questão, se o admite por meio apenas da informação na DPS pelo emitente (sem verificação) ou se admite

apenas para determinados contribuintes e/ou serviços específicos.

Para a opção “Informado na DPS pelo Emitente – Sem verificação”, o sistema sempre permitirá que

qualquer emitente indique esse tipo de regime especial na emissão de uma NFS-e, ou seja, não haverá

90


<!-- página 91 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

validação por parte do Sistema Nacional da NFS-e em relação ao regime, sendo aceita a declaração do

contribuinte.

Ao selecionar a última opção, no final da página são abertos três campos: identificação, contribuintes

vinculados e serviços vinculados. No primeiro deverá ser inserida uma descrição do Regime para facilitar a

identificação do regime no sistema posteriormente. No campo de contribuintes, ao selecionar o botão

“+Incluir” o sistema abre uma nova janela em que o CPF/CNPJ do contribuinte deverá ser digitado no sistema

e confirmado em seguida.

<!-- figura 3e55eef1ec31 -->

> **[Figura, página 91, descrita em texto a partir da imagem]**
>
> Texto: contribuintes em regimes especiais
>
> **Atenção:** "Caso a ATM tenha optado por utilizar o CNC como fonte de cadastro, os contribuintes inseridos nos regimes especiais de tributação deverão necessariamente ter sido cadastrados previamente no sistema."

<!-- figura 516ba7bb12d5 -->

> **[Figura, página 91, descrita em texto a partir da imagem]**
>
> Tela: Vincular Contribuinte ao Regime Especial de Tributação selecionado
>
> "Informe uma inscrição(CPF/CNPJ) abaixo para consulta no CNC municipal." Campos `CPF/CNPJ*`, `Nome/Razão Social` (desabilitado). Botões `Confirmar`, `Cancelar`.

Figura 87 - Inserção de um contribuinte específico no regime especial configurado.

A configuração também poderá ser realizada por serviço, especificamente. No campo serviços

vinculados o botão “+Incluir” deverá ser selecionado. O sistema abrirá então uma tela com a lista de serviços

para a escolha pela ATM.

<!-- figura 3c760c49882e -->

> **[Figura, página 91, descrita em texto a partir da imagem]**
>
> Texto: aplicação sem serviço selecionado
>
> **Atenção:** "Quando nenhum serviço é selecionado especificamente, as configurações realizadas são aplicadas a todos os serviços cadastrados no sistema."

Período de vigência: Deverá ser indicado quando iniciará a vigência do regime configurado. Enquanto

o convênio não estiver ativado, o início da vigência coincide com a data da expectativa para ativação do

convênio.

● Legislação vinculada: deverá ser selecionada a legislação que permite a aplicação do regime

especial em questão.

Uma vez inseridas todas as informações exigidas no sistema, o botão “Salvar” deverá ser selecionado.

91


<!-- página 92 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 76f260542b51 -->

> **[Figura, página 92, descrita em texto a partir da imagem]**
>
> Tela: regime especial configurado
>
> Aviso: "A configuração do Regime Especial de Tribuação foi realizada com sucesso." Lista: Ato Cooperado - Atribuído para contribuinte(s) específico(s) - 27/01/2022; Estimativa, Microempresa Municipal, Notário ou Registrador, Profissional Autônomo, Sociedade de Profissionais - sem configuração.

Figura 88 - Tela de confirmação da configuração do regime especial de tributação.

Uma vez realizadas as configurações, para cada regime as opções disponibilizadas são:

<!-- figura 21ec301eb7a4 -->

> **[Figura, página 92, descrita em texto a partir da imagem]**
>
> Tela: regimes especiais todos configurados
>
> | Nome | Configuração atual | Início de Vigência |
> |---|---|---|
> | Ato Cooperado | Atribuído para contribuinte(s) específico(s) | |
> | Estimativa | Informado na DPS pelo Emitente - Sem verificação | 27/01/2022 |
> | Microempresa Municipal | Não admitido pelo município | 27/01/2022 |
> | Notário ou Registrador | Informado na DPS pelo Emitente - Sem verificação | 27/01/2022 |
> | Profissional Autônomo | Não admitido pelo município | 27/01/2022 |
> | Sociedade de Profissionais | Atribuído para contribuinte(s) específico(s) | 27/01/2022 |
>
> Menu da linha Ato Cooperado (cobre a data): `Lista de Atribuições`, `Excluir`. Botões `< Voltar`, `Avançar >`.

Figura 89 - Opções disponibilizadas depois de configurados os regimes.

Lista de atribuições: é exibido todo o histórico de configurações realizadas para o regime especial

selecionado.

<!-- figura 588bf5779463 -->

> **[Figura, página 92, descrita em texto a partir da imagem]**
>
> Tela: Atribuições de Regime Especial de Tributação - Ato Cooperado
>
> Botão `+ Nova Atribuição`, atualizar, busca. Colunas `Identificador`, `Descrição`, `Início de Vigência`; linha: 31319010400001, Regime especial para serviço funerário, 27/01/2022. Botão `< Lista de Regimes`.

Figura 90 - Histórico de configurações do regime especial selecionado.

92


<!-- página 93 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Caso a ATM deseje, poderá alterar a configuração do regime especial selecionado acrescentando

contribuintes ou serviços, mas não poderá alterar as demais informações.

● Excluir: enquanto o convênio não é ativado, as configurações realizadas para um determinado regime

especial poderão ser excluídas. Depois da ativação do convênio, um regime não mais poderá ser

excluído, podendo, apenas, finalizar a exigência.

Na hipótese de regimes com controle por contribuinte específico, que sejam criados vários regimes do mesmo tipo, para serviços e contribuintes distintos, ou seja, podem ser criados regimes de sociedade de profissional só para serviços de advocacia, de medicina, de engenharia, e assim por diante, vinculando apenas o código de serviço específico e os CNPJs específicos em cada grupo (nesse cenário, um CNPJ somente poderá gerar a NFS-e com indicação de regime de sociedade de profissionais para o serviço que foi correlacionado para seu CNPJ, se for emitir NFS-e para outro tipo de serviço, ele será calculado conforme o preço do serviço e a alíquota.

Ao finalizar a configuração de todos os regimes especiais, o botão “Avançar” deverá ser acionado no

canto inferior direito da página.

3.7.2. Vincular Contribuinte ao Regime Especial de Tributação selecionado

Ao clicar no botão , o painel exibirá uma janela para inclusão do CPF/CNPJ a ser vinculado.

<!-- figura 7c9bcc204934 -->

> **[Figura, página 93, descrita em texto a partir da imagem]**
>
> Tela: Vincular Contribuinte ao Regime Especial de Tributação selecionado
>
> "Informe uma inscrição(CPF/CNPJ) abaixo para consulta no CNC municipal." Campos `CPF/CNPJ*`, `Nome/Razão Social` (desabilitado). Botões `Confirmar`, `Cancelar`.

Figura 91 – Tela para inclusão de contribuinte em regime de tributação especial.

3.7.2.1. Upload de Arquivo de Regimes Especiais de Tributação

A funcionalidade permite em um único procedimento incluir as informações de um ou mais

contribuintes. As regras gerais estão descritas no site web da funcionalidade.

Ao clicar no botão , o painel exibirá uma janela para o upload do arquivo no formato descrito

abaixo:

93


<!-- página 94 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura bda0c7ad1254 -->

> **[Figura, página 94, descrita em texto a partir da imagem]**
>
> Tela: Importação do arquivo de beneficiários do regime especial de tributação selecionado
>
> Campo de arquivo; botões `Processar arquivo selecionado`, `Resultado do processamento` (desabilitados).
> "**Segue informações do Layout:**
> CPF(11 dígitos)/CNPJ(14 dígitos);
> IndicadorDaManutenção - 0 - Finalizar Vigência; 1 - Iniciar Vigência;
> Data - Formato da data DD/MM/AAAA;
> IdentificadorLegislação- 14 digitos;
> **Exemplo:**
> CPF/CNPJ\|IndicadorDaManutenção\|Data\|IdentificadorLegislação\|
> **Observações:**
> 1. O upload de arquivos é destinado para cadastramento dos beneficiários do benefício municipal.
> 2. A extensão do arquivo obrigatoriamente deve ser .CSV.
> 3. O arquivo deve conter um contribuinte por linha.
> 4. Os campos que compõem cada linha devem ser separados por **Pipe ( \| )**.
> 5. O tamanho do arquivo deve ser de até 150 Kb (cerca de 1200 contribuintes).
> 6. O arquivo CSV com o resultado do processamento ficará disponível para download na mesma tela de upload. Este arquivo conterá as mesmas informações linha a linha acrescidas com a mensagem do resultado do processamento.
> 7. Todos os campos são obrigatórios."
>
> Botões `Arquivo de exemplo`, `Fechar`.

Figura 92 – Tela para inclusão de contribuinte em regime de tributação especial via arquivo

1. Todos os campos do arquivo de entrada do arquivo CSV devem estar preenchidos, conforme leiaute

do arquivo CSV.

&lt;CPF/CNPJ&gt;|&lt;IndicadorDaManutenção&gt;|&lt;Data&gt;|&lt;IdentificadorLegislação&gt;|

a. &lt;CPF/CNPJ&gt; - 14 dígitos (preencher com 000 à esquerda quando se tratar de um CPF);

b. &lt;IndicadorDaManutenção&gt; - 0 - Finalizar Vigência; 1 - Iniciar Vigência;

c. &lt;Data&gt; - Formato da data DD-MM-AAAA;

d. &lt;IdentificadorLegislação&gt; - 14 digitos;

2. O arquivo CSV com o resultado do processamento ficará disponível para download na mesma tela de

upload. Este arquivo conterá as mesmas informações linha a linha acrescidas com a mensagem do resultado

do processamento.

3. A data informada deve ser maior ou igual à data de início da parametrização.

4. Verificar se já existe CPF/CNPJ cadastrado na parametrização. Se não existir é possível cadastrar nova

vigência. Se já existir, deve-se verificar se o registro possui data final de vigência preenchido. Se existir data

final de vigência, então pode-se ser incluída uma nova vigência para o registro. Se não existir data final de

vigência, então pode-se apenas finalizar a vigência do registro nesta parametrização, desde que a data

94


<!-- página 95 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

informada no upload deste registro seja maior que a data de final de vigência do último registro de

parametrização deste CPF/CNPJ.

5. Pode haver mais de um registro por CPF/CNPJ em um mesmo arquivo CSV, ressaltando que o

processamento será realizado na sequência em que os registros forem listados no arquivo.

6. O upload dos beneficiários via CSV deve estar disponível antes e depois da ativação do município no

Painel Municipal.

7. Manutenção da parametrização a ser realizada:

0 - Finalizar Vigência;

1 - Iniciar Vigência;

8. Verificar se o identificador da legislação pertence ao município que está realizando a manutenção da

parametrização. (Verificar se os 7 primeiros dígitos do identificador da legislação correspondem ao código do

município informado).

• A extensão do arquivo obrigatoriamente deve ser .CSV.

• O arquivo deve conter um registro por linha.

• Os campos que compõem cada linha devem ser separados por Pipe ( | ).

• O tamanho do arquivo deve ser de até 300 Kb (cerca de 2000 contribuintes).

• Para informações detalhadas, consulte o leiaute nas opções abaixo.

________________________________________________________________________________________________

Os municípios devem cadastrar os regimes uma única vez e incluir os contribuintes que estão cobertos por

aquele regime.

________________________________________________________________________________________________

Para os regimes Específicos Municipais – a ATM deve instruir que o contribuinte coloque na descrição

do serviço qual o regime que está incluído.

3.7.3.1. Exclusão da configuração dos Regimes Especiais de Tributação.

Nesta etapa, caso algum dos regimes tenha sido configurado com erros, é possível excluir a

configuração feita e refazê-la desde o início.

Ao clicar nos 3 pontos, abre a opção “Excluir”:

95


<!-- página 96 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura bb07ebbeb544 -->

> **[Figura, página 96, descrita em texto a partir da imagem]**
>
> Tela: regimes especiais com opção "Excluir"
>
> Aviso: "A configuração do Regime Especial de Tribuação foi realizada com sucesso." Lista (vigência 04/07/2023): Ato Cooperado - Não admitido pelo município; Estimativa - Informado na DPS pelo Emitente - Sem verificação; Microempresa Municipal, Notário ou Registrador, Profissional Autônomo, Sociedade de Profissionais - Não admitido pelo município. Menu da linha Ato Cooperado (destacado): `Excluir`. Botões `< Voltar`, `Avançar >`.

Figura 93 – Exclusão de contribuinte em regime de tributação especial via arquivo

Ao clicar em excluir, abrirá uma janela para confirmação:

<!-- figura 7ba1824db371 -->

> **[Figura, página 96, descrita em texto a partir da imagem]**
>
> Tela: confirmação de exclusão de regime especial
>
> "**Confirmação**: A exclusão da configuração existente para um Regime Especial de Tributação é uma operação permitida apenas enquanto o convênio ainda não tiver sido ativado. Ao confirmá-la, o Sistema irá remover todas as informações referentes ao Regime Especial selecionado. Deseja continuar?" Botões `SIM`, `NÃO`.

Figura 94 – Tela de confirmação da exclusão de contribuinte em regime de tributação especial.

96


<!-- página 97 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.8. Retenções do ISSQN

<!-- figura d2690953a935 -->

> **[Figura, página 97, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas, "Retenções do ISSQN" atual
>
> Etapas (todas marcadas): Informações do Município; Legislação para o ISSQN; Configuração do Convênio; Parametrização de Eventos; Parametrização dos Serviços; Cadastro de Contribuintes; Regimes Especiais de Tributação; `Retenções do ISSQN`; Benefícios Municipais; Conclusão da Parametrização.

Os parâmetros para retenções definem critérios de quem e/ou para quais serviços o município de

incidência do ISSQN define a ocorrência da retenção do tributo para recolhimento pelo tomador e/ou

intermediário de serviços.

O sistema nacional permite opcionalmente para o município duas possibilidades de parametrização de

retenção do ISSQN:

a) A primeira opção define as regras de retenção do município conforme os casos de retenção do Artigo

6º, §2º, II da LC 116/03;

b) A segunda opção permite ao município definir suas próprias regras de retenção, realizando as

parametrizações conforme os casos de retenção que estiverem descritos em sua própria legislação

municipal, observando que, o sistema não abrange todos os possíveis itens que foram adotados

especificamente por alguns municípios para definir os casos de retenção, que estão descritos nas

diversas legislações municipais dos municípios do país (como área de terreno e valor por exemplo). O

sistema nacional abrange aqueles itens que são utilizados mais comumente nas legislações municipais

para configurar os casos de retenção (subitens da lista de serviço, tomador/intermediário, localidade

do prestador de serviço).

É obrigatório fazer a parametrização da retenção, sendo que o município pode realizar a parametrização

dos dois modos de retenção combinados. Enquanto a retenção definida no Artigo 6º, §2º, II da LC 116/03

estiver vigente, a retenção combinada proveniente de uma legislação municipal pode também estar vigente,

desde que não seja conflitante com as situações de retenção da LC 116/03.

O inverso também é válido. Um município pode realizar primeiramente a parametrização de retenções

previstas na sua legislação municipal. Caso queira realizar os casos de retenção previstos da LC 116/03, não

poderá conflitar com os casos já parametrizados e vigentes de sua legislação local.

Para realizar a alteração entre uma e outra ou as duas combinadas, deve encerrar a vigência dos casos

que sejam conflitantes daquela parametrização que estiver vigente primeiro, para em seguida iniciar a vigência

da outra.

Lembrando que, a opção de parametrização do Artigo 6º, §2º, II da LC 116/03 só pode ser realizado

integralmente. Caso o município tenha somente algumas situações idênticas ao Artigo 6º, §2º, II da LC 116/03,

previstas em sua legislação local, deve optar pela parametrização caso a caso refletindo a sua legislação local.

Cada regra de parametrização de retenções incluídas tem um identificador único. O identificador tem a

97


<!-- página 98 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

seguinte regra de formação: 7 dígitos para o código do município, 2 dígitos para o tipo de parâmetro e 5 dígitos

sequenciais únicos por município/parâmetro;

<!-- figura cc49343a3d23 -->

> **[Figura, página 98, descrita em texto a partir da imagem]**
>
> Tela: assistente, Retenções do ISSQN
>
> Aviso: "A parametrização da Retenção prevista na LC 116/03 e de Retenções Municipais é opcional para o convênio. Esta parametrização poderá ser realizada tanto neste assistente quanto no momento em que o convênio já estiver ativo. Caso não seja necessário realizar nenhum cadastramento agora, clique em "Avançar" para ir ao próximo passo do assistente de parametrização."
> Quadro "LC 116/03 - ART 6º": "Os Municípios e o Distrito Federal, mediante lei, poderão atribuir de modo expresso a responsabilidade pelo crédito tributário a terceira pessoa, vinculada ao fato gerador da respectiva obrigação, excluindo a responsabilidade do contribuinte ou atribuindo-a a este em caráter supletivo do cumprimento total ou parcial da referida obrigação, inclusive no que se refere à multa e aos acréscimos legais." "Situação atual: DESABILITADO"; botão `Detalhes/Edição`.
> Ao lado: `+ Nova Retenção`, busca; "Não há nenhuma retenção municipal registrada no momento". Botões `< Voltar`, `Avançar >`.

Figura 95 - Tela de configuração das retenções.

3.8.1. Configuração de Retenções

3.8.1.1. Retenções estabelecidas na legislação municipal

A ATM poderá configurar no Sistema Nacional da NFS-e as retenções estabelecidas por sua legislação

específica, independentemente da habilitação das retenções permitidas pela LC 116/2003 (item B).

<!-- figura 9a75d6f0df8d -->

> **[Figura, página 98, descrita em texto a partir da imagem]**
>
> Texto: retenções são opcionais no assistente
>
> **Atenção:** "A inserção das informações acerca das retenções é opcional. Portanto, caso não deseje inserir nenhuma informação no sistema nesta página, a ATM poderá avançar para a etapa posterior."

<!-- figura fb94f2806372 -->

> **[Figura, página 98, descrita em texto a partir da imagem]**
>
> Texto: caráter informativo da regra de retenção
>
> **Atenção:** "Operacionalmente, nesse momento inicial do uso do padrão, a regra de retenção consistirá em um dado de consulta, informativo, para busca das regras de retenção de um Município (para utilização na emissão de NFS-e por sistemas próprios de contribuintes (web service) ou de outros Municípios). No emissor público será apresentado um alerta de que o Município de incidência indicou que a operação deve ser objeto de retenção por parte do tomador ou do intermediário, conforme o caso. Assim, a regra não será aplicada de modo a rejeitar uma nota emitida em desacordo, mas, obviamente, vai permitir ao Município identificar os casos em que ela não for cumprida."

Ao clicar em , será aberta uma janela para a inclusão das seguintes informações de uma

retenção municipal:

• Descrição;

98


<!-- página 99 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

• Legislação;

• Início da vigência;

• Configuração da Retenção Municipal

• Selecione o(s) responsável(eis) pela retenção do ISSQN*

o Retido pelo Tomador

o Retido pelo Intermediário

• Serviços vinculados a Retenção Municipal; e

• Responsáveis Tributários vinculados a Retenção Municipal

<!-- figura adf8e0d44243 -->

> **[Figura, página 99, descrita em texto a partir da imagem]**
>
> Tela: Painel Municipal, Retenções do ISSQN - Cadastro (assistente de parametrização)
>
> Formulário de cadastro de retenção municipal. Cabeçalho: "Assistente de parametrização", "Expectativa para início de vigência: 04/07/2023". Barra de passos: Informações do município, Legislação para o ISSQN, Configuração do convênio, Parametrização de eventos, Parametrização dos serviços, Cadastro de contribuintes, Regimes especiais de tributação, Retenções do ISSQN (atual), Benefícios municipais, Conclusão da parametrização.
>
> Blocos:
> - Identificação da retenção municipal: `Descrição *` (contador 0 / 250).
> - Legislação para o ISSQN vinculada à retenção municipal: `Legislação *` (lista "Selecione...").
> - Vigência da retenção municipal: `Início da vigência *` (desabilitado, 04/07/2023).
> - Configuração da retenção municipal: "Selecione o(s) responsável(eis) pela retenção do ISSQN *": caixas "Retido pelo Tomador" e "Retido pelo Intermediario".
> - Serviços vinculados à retenção municipal: botão Incluir, atualizar, pesquisa; "Não há nenhum serviço vinculado a esta retenção".
> - Responsáveis tributários vinculados à retenção municipal: botões Incluir e Importar, pesquisa; "Não há nenhum responsável tributário vinculado à esta retenção".
>
> Botões: Salvar, Cancelar. Rodapé: Portal de Gestão NFS-e - Administração Municipal (versão ilegível na miniatura).

Figura 96 - Tela inclusão das seguintes informações de uma retenção municipal

A primeira informação a ser inserida é a descrição da retenção. Essa informação aparecerá na lista de

retenções e deve ser descrita de modo a ser possível distinguir facilmente cada uma das retenções

cadastradas no sistema da NFS-e Nacional.

99


<!-- página 100 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura e88e6de99ef4 -->

> **[Figura, página 100, descrita em texto a partir da imagem]**
>
> Tela: Identificação da retenção municipal
>
> Campo `Descrição *` preenchido com "Retenção item 03.05.01"; "Total de caracteres: 22 / 250".

Figura 97 - Descrição da retenção a ser cadastrada: esses dados servirão para identificar na lista de retenções

municipais qual é a retenção abrangida.

A próxima informação requisitada é sobre a legislação municipal que estabelece a retenção a ser

cadastrada.

<!-- figura c6c6f6290889 -->

> **[Figura, página 100, descrita em texto a partir da imagem]**
>
> Texto: Atenção, pré-requisito das retenções municipais
>
> **Atenção:** Um pré-requisito para a configuração das retenções estabelecidas pela legislação municipal é a sua inserção no Sistema Nacional da NFS-e, configuração explicada no item 19 deste manual.

Ao selecionar o campo para preenchimento, será mostrada toda a lista da legislação cadastrada para

o município. A ATM deverá então identificar e selecionar o ato correspondente.

<!-- figura 4f99807f4468 -->

> **[Figura, página 100, descrita em texto a partir da imagem]**
>
> Tela: Legislação vinculada à retenção municipal
>
> Bloco "Legislação para o ISSQN vinculada a retenção municipal": lista `Legislação *` com "Selecione...".

Figura 98 - Seleção da legislação que estabelece a retenção no município.

Uma vez selecionada a legislação, o sistema preencherá os campos de início e, se for o caso, o final

da vigência, de acordo com as informações salvas pela ATM na legislação municipal.

Em seguida, será requisitada a informação sobre o início da vigência da retenção municipal no Sistema

Nacional da NFS-e.

<!-- figura 601444a19378 -->

> **[Figura, página 100, descrita em texto a partir da imagem]**
>
> Tela: Vigência da retenção municipal
>
> Bloco "Vigência da retenção municipal": campo de data `Início da vigência *` = 27/01/2022 (desabilitado).

Figura 99 - Inserção da data do início da vigência da retenção municipal.

100


<!-- página 101 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura b3757e608fd7 -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Texto: Atenção, vigência da retenção e do convênio
>
> **Atenção:** A data de início de vigência da retenção deve ser igual ou superior à data de início de vigência do convênio municipal.

<!-- figura 8b037dfec019 -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Texto: Atenção, vigência da retenção e da legislação
>
> **Atenção:** A data de início de vigência da retenção deve ser maior que a data de início de vigência da legislação municipal.

<!-- figura 5b75c795cc69 -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Texto: Atenção, vigência antes da ativação do convênio
>
> **Atenção:** Enquanto não ativado o convênio municipal, a data de vigência da retenção fica definida como a data de início da vigência do convênio.

Em seguida, a ATM deverá indicar quem é o responsável por fazer a retenção a ser cadastrada. O

sistema disponibiliza duas opções:

● O Tomador do serviço;

● O Intermediário da prestação do serviço

<!-- figura c0ec6ca93d7f -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Tela: Configuração da retenção municipal
>
> "Selecione o(s) responsável(eis) pela retenção do ISSQN *": "Retido pelo Tomador" (marcado) e "Retido pelo Intermediario" (desmarcado).

Figura 100 – Configuração da Retenção Municipal.

<!-- figura 8ba5e88c9c34 -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Texto: Atenção, serviços ou responsáveis na retenção
>
> **Atenção:** Para o cadastramento de uma retenção a seleção de serviços na lista e a inserção de responsáveis específicos pela retenção não são campos de preenchimento obrigatório, mas ao menos um dos dois campos deverá ser preenchido.

Uma vez escolhidos os serviços, a seleção deverá ser realizada por meio do botão “Confirmar”.

101


<!-- página 102 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 492da515bfa9 -->

> **[Figura, página 102, descrita em texto a partir da imagem]**
>
> Tela: Seleção de Serviços Municipais (retenção)
>
> Janela em árvore com caixas de seleção. Aviso: "Selecione na lista abaixo todos os serviços que devem ser vinculados à esta retenção municipal."
>
> - Todos os Serviços
>   - 01 - Serviços de Informática e congêneres
>   - 02 - Serviços de pesquisas e desenvolvimento de qualquer natureza
>   - 03 - Serviços prestados mediante locação, cessão de direito de uso e congêneres (expandido)
>     - 03.02 - Cessão de direito de uso de marcas e de sinais de propaganda
>     - 03.03 - Exploração de salões de festas, centro de convenções, escritórios virtuais, stands, quadras esportivas, estádios, ginásios, auditórios, casas de espetáculos, parques de diversões, canchas e congêneres, para realização de eventos ou negócios de qualquer natureza
>     - 03.04 - Locação, sublocação, arrendamento, direito de passagem ou permissão de uso, compartilhado ou não, de ferrovia, rodovia, postes, cabos, dutos e condutos de qualquer natureza
>     - 03.05 - Cessão de andaimes, palcos, coberturas e outras estruturas de uso temporário (marcado)
>       - 03.05.01 - Cessão de andaimes, palcos, coberturas e outras estruturas de uso temporário (marcado)
>   - 04 - Serviços de saúde, assistência médica e congêneres
>
> Botões: Confirmar, Cancelar.

Figura 101 - A lista de serviços é disponibilizada para seleção.

<!-- figura 461cd91da4f3 -->

> **[Figura, página 102, descrita em texto a partir da imagem]**
>
> Tela: Responsáveis tributários da retenção
>
> Bloco "Responsáveis tributários": botão Incluir, atualizar, pesquisa; "Não há nenhum responsável tributário vinculado à esta retenção". Botões: Salvar, Cancelar.

Figura 102 - Seleção da inclusão dos responsáveis tributários.

Outra parametrização disponível é a dos responsáveis tributários específicos pela retenção a serem

cadastrados. Para acessar a tela de inclusão, deve-se selecionar o botão “Incluir”.

<!-- figura 46239d0deb4a -->

> **[Figura, página 102, descrita em texto a partir da imagem]**
>
> Texto: Atenção, efeito de incluir responsáveis tributários
>
> **Atenção:** A inclusão de responsáveis tributários na retenção implica em que apenas os contribuintes discriminados pela ATM nesse cadastramento poderão selecionar a retenção do ISSQN no processo de emissão da NFS-e de Nacional.

O sistema irá solicitar os CPF’s ou CNPJ’s dos contribuintes vinculados à retenção em questão. A ATM

deverá digitar os dados, conferir as informações carregadas na tela e confirmar.

<!-- figura efef1cb2a3ec -->

> **[Figura, página 102, descrita em texto a partir da imagem]**
>
> Texto: Atenção, quem pode ser responsável pela retenção
>
> **Atenção:** Apenas poderão ser inseridos como responsáveis pela retenção, contribuintes cadastrados na jurisdição do Município em questão.

102


<!-- página 103 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 83fad0cb1b11 -->

> **[Figura, página 103, descrita em texto a partir da imagem]**
>
> Tela: Incluir responsável tributário
>
> Janela. Aviso: "Informe uma inscrição(CPF/CNPJ) abaixo para consulta na base da RFB. Apenas contribuintes do município podem ser vinculados à retenção." Campos: `CPF/CNPJ *` (com lupa) e `Nome/Razão Social` (somente leitura). Botões: Confirmar, Cancelar.

Figura 103 - Informações para inclusão dos responsáveis tributários.

Uma vez sendo inseridas todas as informações, estas deverão ser salvas, acessando o botão “Salvar” no

final da página.

A página de retenções é novamente exibida, mostrando a retenção salva.

<!-- figura d1e6b055a552 -->

> **[Figura, página 103, descrita em texto a partir da imagem]**
>
> Tela: Retenções do ISSQN com retenção cadastrada
>
> Passo "Retenções do ISSQN" do assistente. Mensagem: "Cadastro realizado com sucesso." Aviso: "A parametrização da Retenção prevista na LC 116/03 e de Retenções Municipais é opcional para o convênio. Esta parametrização poderá ser realizada tanto neste assistente quanto no momento em que o convênio já estiver ativo. Caso não seja necessário realizar nenhum cadastramento agora, clique em "Avançar" para ir ao próximo passo do assistente de parametrização."
>
> Painel "LC 116/03 - ART 6º": "Os Municípios e o Distrito Federal, mediante lei, poderão atribuir de modo expresso a responsabilidade pelo crédito tributário a terceira pessoa, vinculada ao fato gerador da respectiva obrigação, excluindo a responsabilidade do contribuinte ou atribuindo-a a este em caráter supletivo do cumprimento total ou parcial da referida obrigação, inclusive no que se refere à multa e aos acréscimos legais." Situação atual: DESABILITADO.
>
> Botão Nova Retenção, atualizar, pesquisa. Tabela:
>
> | Identificador | Descrição | Início vigência |
> |---|---|---|
> | 31319010300001 | Teste | 27/01/2022 |

Figura 104 - Confirmação do cadastro da nova retenção

3.8.1.2. Retenções previstas na Lei Complementar 116/2003

Inicialmente o sistema tem as parametrizações de retenção segundo a LC 116/2003 desabilitadas.

Para habilitar a inserção de retenções de acordo com a LC 116/2003, a ATM terá que acessar o botão

“Detalhes/Edição”.

103


<!-- página 104 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura b47a85d7b349 -->

> **[Figura, página 104, descrita em texto a partir da imagem]**
>
> Tela: Retenções sem nenhuma retenção municipal
>
> Tela "Retenções". Painel "LC 116/03 - ART 6º" com o texto do artigo ("Os Municípios e o Distrito Federal, mediante lei, poderão atribuir de modo expresso a responsabilidade pelo crédito tributário a terceira pessoa, vinculada ao fato gerador da respectiva obrigação, excluindo a responsabilidade do contribuinte ou atribuindo-a a este em caráter supletivo do cumprimento total ou parcial da referida obrigação, inclusive no que se refere à multa e aos acréscimos legais."), "Situação atual: DESABILITADO" e botão Detalhes/Edição. À direita: botão Nova Retenção, pesquisa e "Não há nenhuma retenção municipal registrada no momento".

Figura 105 - Página para habilitação das configurações relativas às retenções municipais.

A página de habilitação é então exibida e basta acionar o botão “Habilitar” para ativar as retenções

propostas pela Lei Complementar 116/2003.

<!-- figura 6981e4ac25c6 -->

> **[Figura, página 104, descrita em texto a partir da imagem]**
>
> Tela: Detalhes da retenção da LC 116/03, art. 6º
>
> Painel "LC 116/03 - ART 6º": "Art. 6º - Os Municípios e o Distrito Federal, mediante lei, poderão atribuir de modo expresso a responsabilidade pelo crédito tributário a terceira pessoa, vinculada ao fato gerador da respectiva obrigação, excluindo a responsabilidade do contribuinte ou atribuindo-a a este em caráter supletivo do cumprimento total ou parcial da referida obrigação, inclusive no que se refere à multa e aos acréscimos legais. § 2o Sem prejuízo do disposto no caput e no § 1o deste artigo, são responsáveis: II – a pessoa jurídica, ainda que imune ou isenta, tomadora ou intermediária dos serviços descritos nos subitens **3.05, 7.02, 7.04, 7.05, 7.09, 7.10, 7.12, 7.14, 7.15, 7.16, 7.17, 7.19, 11.02, 17.05 e 17.10** da lista anexa."
>
> "Obs: Os subitens 7.14 e 7.15 foram vetados. A lista anexa está disponível no endereço: http://www.planalto.gov.br/ccivil_03/Leis/LCP/Lcp116.htm"
>
> "Se ao menos um dos subitens listados no inciso II estiver parametrizado previamente em outra retenção vigente do município, então a ativação desta retenção não poderá ser selecionada. Uma vez ativa, para desativá-la deve-se informar a data de fim de vigência. O Sistema armazena o histórico dos períodos de vigência em que esta retenção estiver ativa. Nos períodos de vigência ativa desta retenção prevista na LC 116/03, nenhum dos subitens listados no inciso II poderá ser parametrizado em outra retenção vigente do município."
>
> "Situação atual": "A retenção prevista no Artigo 6º da LC 116/03 atualmente está DESABILITADA para o município de Abadiânia/GO." Botão Habilitar. "Histórico de vigência": "Não há nenhum registro histórico de vigência desta retenção". Botão "Voltar para Retenções".

Figura 106 - Página de habilitação das configurações relativas às retenções municipais

<!-- figura ff79da36a85f -->

> **[Figura, página 104, descrita em texto a partir da imagem]**
>
> Texto: Atenção, LC 116/2003 e retenções municipais
>
> **Atenção:** Caso haja alguma retenção previamente cadastrada para qualquer serviço da lista definida pela Lei Complementar 116/2003, ela deverá ter a sua vigência previamente encerrada. Apesar desta ser uma premissa do sistema, ele não impede que as retenções da LC 116/2003 sejam habilitadas mesmo que haja retenções municipais cadastradas para um mesmo serviço. Dessa forma, cabe à ATM gerenciar as retenções ativas.

Enquanto não ativado o convênio municipal, fica definida como data de início da vigência a data de

início da vigência do convênio. Em seguida o botão “Habilitar” deverá ser acionado.

104


<!-- página 105 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 2740f003087b -->

> **[Figura, página 105, descrita em texto a partir da imagem]**
>
> Tela: Habilitar retenção prevista na Lei Complementar 116/03
>
> Janela. Aviso: "A retenção prevista no Artigo 6º da Lei Complementar 116/03 contempla todos os serviços municipais configurados sob os seguintes subitens: **3.05, 7.02, 7.04, 7.05, 7.09, 7.10, 7.12, 7.14, 7.15, 7.16, 7.17, 7.19, 11.02, 17.05 e 17.10**. Para habilitar esta retenção, todos estes serviços não devem fazer parte de nenhuma outra retenção municipal dentro do período de vigência informado."
>
> Campos: `Legislação *` = "Lei Complementar 116/2003 - Dispõe sobre o Imposto Sobre Serviços de Qualquer Natureza, de competência dos Municípios e do Distrito Federal, e dá outras providências."; `Início da vigência *` = 27/01/2022. Botões: Habilitar, Cancelar.

Figura 107 - Tela de configuração da vigência da retenção prevista pela Lei Complementar 116/2003.

<!-- figura e52431aba1e5 -->

> **[Figura, página 105, descrita em texto a partir da imagem]**
>
> Texto: Atenção, início de vigência após convênio ativado
>
> **Atenção:** Uma vez ativado o convênio, a data de início da vigência inserida deverá ser maior que a data de início do convênio municipal com o Sistema Nacional da NFS-e e maior que a data final da vigência da retenção anterior, caso haja uma.

3.8.1.3. Exclusão de uma retenção

Enquanto não ativado o convênio uma retenção poderá ser excluída. Para excluir uma retenção, a ATM

deverá acessar a página de configuração das retenções e selecionar o ícone na linha da retenção que deseja

realizar o encerramento. E em seguida, selecionar a opção “Excluir”.

<!-- figura a9672ba50311 -->

> **[Figura, página 105, descrita em texto a partir da imagem]**
>
> Tela: Retenções do ISSQN, menu Excluir
>
> Passo "Retenções do ISSQN" com o mesmo aviso de parametrização opcional, painel LC 116/03 - ART 6º com "Situação atual: HABILITADO, com vigência iniciada em 27/01/2022", botão Nova Retenção e a linha 31319010300001 / Teste. Menu da linha com Editar e **Excluir** (destacado por caixa preta).

Figura 108 – Opção de excluir uma retenção cadastrada.

105


<!-- página 106 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 38e241dc928b -->

> **[Figura, página 106, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de exclusão de retenção
>
> "Confirmação": "A exclusão de uma Retenção é uma operação permitida apenas enquanto o convênio ainda não tiver sido ativado. Ao confirmá-la, o Sistema irá remover todas as informações referentes à Retenção selecionada. Deseja continuar?" Botões: SIM, NÃO.

Figura 109 - Mensagem de confirmação da exclusão da retenção selecionada.

3.8.2. Upload de Arquivo dos contribuintes vinculados às Retenções do ISSQN

A ATM poderá então selecionar o(s) serviço(s) na lista ao(s) qual(is) se vincula(m) a retenção. Basta

então selecionar o botão “Incluir” e a lista de serviços será disponibilizada.

A funcionalidade permite em um único procedimento incluir as informações de um ou mais

contribuintes. As regras gerais estão descritas no site web da funcionalidade.

<!-- figura f4aaa60aa61b -->

> **[Figura, página 106, descrita em texto a partir da imagem]**
>
> Tela: Serviços vinculados à retenção
>
> Bloco "Serviços vinculados": botão Incluir, atualizar, pesquisa; "Não há nenhum serviço vinculado a esta retenção".

Figura 110 - Seleção da inclusão de um serviço vinculado à retenção a ser cadastrada.

1. Todos os campos do arquivo de entrada do arquivo CSV devem estar preenchidos, conforme leiaute do arquivo CSV. &lt;CPF/CNPJ&gt;|&lt;IndicadorDaManutenção&gt;|&lt;Data&gt;|&lt;IdentificadorLegislação&gt;|

a. &lt;CPF/CNPJ&gt; - 14 dígitos (preencher com 000 à esquerda quando se tratar de um CPF); b. &lt;IndicadorDaManutenção&gt; - 0 - Finalizar Vigência; 1 - Iniciar Vigência; c. &lt;Data&gt; - Formato da data DD-MM-AAAA; d. &lt;IdentificadorLegislação&gt; - 14 digitos; 2. O arquivo CSV com o resultado do processamento ficará disponível para download na mesma tela de upload. Este arquivo conterá as mesmas informações linha a linha acrescidas com a mensagem do resultado do processamento. 3. A data informada deve ser maior ou igual à data de início da parametrização. 4. Verificar se já existe CPF/CNPJ cadastrado na parametrização. Se não existir é possível cadastrar nova vigência. Se já existir, deve-se verificar se o registro possui data final de vigência preenchido. Se existir data final de vigência, então pode-se ser incluída uma nova vigência para o registro. Se não existir data final de vigência, então pode-se apenas finalizar a vigência do registro nesta parametrização, desde que a data informada no upload deste registro seja maior que a data de final de vigência do último registro de parametrização deste CPF/CNPJ. 5. Pode haver mais de um registro por CPF/CNPJ em um mesmo arquivo CSV, ressaltando que o processamento será realizado na sequência em que os registros forem listados no arquivo. 6. O upload dos beneficiários via CSV deve estar disponível antes e depois da ativação do município no Painel Municipal.

106


<!-- página 107 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

7. Manutenção da parametrização a ser realizada: 0 - Finalizar Vigência; 1 - Iniciar Vigência; 8. Verificar se o identificador da legislação pertence ao município que está realizando a manutenção da parametrização. (Verificar se os 7 primeiros dígitos do identificador da legislação correspondem ao código do município informado). • A extensão do arquivo obrigatoriamente deve ser .CSV. • O arquivo deve conter um registro por linha. • Os campos que compõem cada linha devem ser separados por Pipe ( | ). • O tamanho do arquivo deve ser de até 300 Kb (cerca de 2000 contribuintes). • Para informações detalhadas, consulte o leiaute nas opções abaixo.

107


<!-- página 108 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.9. Benefícios Municipais

<!-- figura d5f398d27d4b -->

> **[Figura, página 108, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, barra de etapas da parametrização municipal (etapa Benefícios Municipais)
>
> Etapas, todas com marca de concluída: Informações do Município; Legislação para o ISSQN; Configuração do Convênio; Parametrização de Eventos; Parametrização dos Serviços; Cadastro de Contribuintes; Regimes Especiais de Tributação; Retenções do ISSQN; **Benefícios Municipais** (etapa atual, em azul); Conclusão da Parametrização.

Os Municípios poderão parametrizar benefícios estabelecidos pela legislação municipal, não previstos

na Lei Complementar 116/2003, mas com ela compatíveis. Para o sistema NFS-e Nacional, uma regra de

isenção resulta em não haver cálculo do ISS para a operação tributável. Em respeito à regra da alíquota mínima

efetiva (art. 8º-A da LC 116/2003), apenas os serviços com códigos equivalentes à construção civil e

transportes coletivos serão passíveis de serem indicados como isentos (subitens 7.02, 07.05 e 16.01 da Lista

Anexa à LC 116/2003, respectivamente).

Para benefícios parciais, deve-se utilizar os benefícios de redução de base de cálculo ou a alíquota

diferenciada. Para eventuais outros benefícios que se traduzam em valores sobre uma possível totalização de

receitas (que não dizem respeito ao cálculo de uma nota em si), poderá ser utilizado, quando disponível, o

MAN, com a inclusão de valores para abatimento de uma totalização de notas selecionadas para pagamento.

Para inclusão de um novo benefício, clicar em :

<!-- figura 8a7a55462dd0 -->

> **[Figura, página 108, descrita em texto a partir da imagem]**
>
> Tela: Assistente de parametrização, Benefícios Municipais
>
> Passo "Benefícios Municipais" do Painel Municipal (expectativa para início de vigência: 04/07/2023; versão 1.3.0.2). Aviso: "A parametrização dos Benefícios Municipais é opcional para o convênio. Esta parametrização poderá ser realizada tanto neste assistente quanto no momento em que o convênio já estiver ativo. Caso não seja necessário realizar nenhum cadastramento agora, clique em "Avançar" para ir ao próximo passo." Botão Novo Benefício, atualizar, pesquisa; "Nenhum registro encontrado". Botões: Voltar, Avançar.

Figura 111 – Tela inicial para parametrização de Benefícios Municipais

Ao clicar em “Novo Benefício”, será uma tela para a inclusão das informações necessárias.

<!-- figura 7e09d7b97626 -->

> **[Figura, página 108, descrita em texto a partir da imagem]**
>
> Tela: Barra de ações dos Benefícios
>
> Título "Benefícios", botão Novo Benefício, botão atualizar e campo "Pesquisar por...".

Figura 112 - Seleção para adicionar um novo benefício municipal.

Serão solicitados diversos campos para preenchimento pela ATM.

108


<!-- página 109 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 1b51b2b81193 -->

> **[Figura, página 109, descrita em texto a partir da imagem]**
>
> Tela: Benefícios Municipais - Cadastro
>
> Formulário (expectativa para início de vigência: 04/07/2023):
> - Identificação: `Descrição *` (contador 0 / 250).
> - Legislação para o ISSQN vinculada ao benefício: `Legislação *` ("Selecione...").
> - Vigência do benefício: aviso "Durante a ativação do convênio, a data de início de vigência dos novos benefícios deve obrigatoriamente ser igual a data de expectativa para ativação do próprio convênio."; `Início da vigência *` = 04/07/2023 (desabilitado).
> - Configuração do benefício: `Tipo de Benefício *`: Isenção de ISSQN; Redução da Base de Cálculo; Alíquota diferenciada.
> - Serviços vinculados ao benefício: botão Incluir, pesquisa; "Não há nenhum serviço vinculado a este benefício".
> - Contribuintes beneficiários vinculados ao benefício: "Este benefício possui algum contribuinte beneficiário específico? *": Sim / Não.
>
> Botões: Salvar, Cancelar.

Figura 113 –Cadastro do benefício municipal

• Descrição: Neste campo é exigida a descrição do benefício. O texto que será exibido na lista dos

benefícios cadastrados e que deverá identificá-lo facilmente.

<!-- figura 50c8b7f1399b -->

> **[Figura, página 109, descrita em texto a partir da imagem]**
>
> Tela: Identificação do benefício
>
> `Descrição *` preenchida com "Benefício para serviço de programação em java."; "Total de caracteres: 46 / 250".

Figura 114 - Campo de descrição do benefício a ser inserido.

• Legislação Municipal: A ATM deverá selecionar na lista da legislação vinculada o ato normativo que

institui o benefício a ser incluído. Este ato deve ser previamente cadastrado no sistema.

109


<!-- página 110 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 691ea2fa0e0a -->

> **[Figura, página 110, descrita em texto a partir da imagem]**
>
> Tela: Legislação municipal vinculada ao benefício
>
> `Legislação municipal *` com a lista aberta. Selecionado: "Lei Ordinária 299/2020 - Beneficio concedido a serviços de programação." Opções: "Selecione...", "Lei Ordinária 299/2020 - Beneficio concedido a serviços de programação.", "Lei Ordinária 1/2020 - Retenção relativa ao item 03.05.01".

Figura 115 - Seleção da legislação municipal que institui o benefício.

• Vigência do Benefício: Enquanto não ativado o convênio municipal, a data de vigência do benefício

será a data de expectativa para a ativação do próprio convênio.

<!-- figura c6e6ad7acf93 -->

> **[Figura, página 110, descrita em texto a partir da imagem]**
>
> Tela: Vigência do benefício
>
> Aviso: "Durante a ativação do convênio, a data de início de vigência dos novos benefícios deve obrigatoriamente ser igual a data de expectativa para ativação do próprio convênio." Campo `Início da vigência *` = 27/01/2022 (desabilitado).

Figura 116 – Data de início da vigência do benefício coincide com a data de expectativa de ativação do

convênio.

• Tipo de Benefício* Neste campo são disponibilizadas três opções de escolha de benefícios:

<!-- figura e4b1b0218a80 -->

> **[Figura, página 110, descrita em texto a partir da imagem]**
>
> Tela: Tipo de benefício
>
> "Configuração do benefício", `Tipo de Benefício *`: Isenção de ISSQN; Redução da Base de Cálculo; Alíquota diferenciada (nenhuma marcada).

Figura 117 – Tipos de benefícios disponíveis

a) Isenção de ISSQN: a seleção desta opção não requer outras configurações;

<!-- figura d6d9bbbd8690 -->

> **[Figura, página 110, descrita em texto a partir da imagem]**
>
> Texto: Atenção, serviços que permitem isenção
>
> **Atenção:** A isenção só é permitida para os serviços constantes dos subitens 7.02, 7.05 e 16.01 da LC 116/2003.

110


<!-- página 111 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

b) Redução da base de cálculo: pode ser por valor percentual ou por valor monetário. Ao escolher

a primeira opção, a ATM deverá estabelecer o limite do percentual aceitável para a redução da base de cálculo. Ao escolher a segunda opção, nenhuma outra configuração é necessária;

<!-- figura cfa536d1455c -->

> **[Figura, página 111, descrita em texto a partir da imagem]**
>
> Tela: Benefício com redução da base de cálculo
>
> "Configuração do benefício":
> - `Tipo de Benefício *`: Isenção de ISSQN; **Redução da Base de Cálculo** (marcada); Alíquota diferenciada.
> - `Tipo de Redução da BC *`: **Redução por valor percentual** (marcada); Redução por valor monetário.
> - `Limite percentual de redução *` (campo com %).

Figura 118 - Configurações da redução da base de cálculo por valor percentual.

<!-- figura 9213a0730acf -->

> **[Figura, página 111, descrita em texto a partir da imagem]**
>
> Texto: Atenção, limite de redução da base de cálculo
>
> **Atenção:** O maior valor percentual admitido pelo sistema para a redução da base de cálculo é de 60%, de modo que a alíquota real aplicada respeite os limites estabelecidos pela Lei Complementar 116/2003.

c) Alíquota diferenciada: a seleção dessa opção requer a configuração da alíquota a ser aplicada.

Esta deverá estar entre 2% e 5%, de acordo com a Lei Complementar 116/2003.

• Serviços vinculados ao Benefício;

<!-- figura 1fef8815c7e5 -->

> **[Figura, página 111, descrita em texto a partir da imagem]**
>
> Tela: Serviços vinculados ao benefício
>
> Bloco "Serviços vinculados": botão Incluir, atualizar, pesquisa; "Não há nenhum serviço vinculado a este benefício".

Figura 119 - Inclusão de serviços vinculados ao benefício.

111


<!-- página 112 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura c7258f328007 -->

> **[Figura, página 112, descrita em texto a partir da imagem]**
>
> Tela: Seleção de Serviços Municipais (benefício)
>
> Janela em árvore com caixas de seleção. Aviso: "Selecione na lista abaixo todos os serviços que devem ser vinculados à este benefício".
>
> - Todos os Serviços
>   - 01 - Serviços de Informática e congêneres
>   - 02 - Serviços de pesquisas e desenvolvimento de qualquer natureza
>   - 03 - Serviços prestados mediante locação, cessão de direito de uso e congêneres
>   - 04 - Serviços de saúde, assistência médica e congêneres
>   - 05 - Serviços de medicina e assistência veterinária e congêneres
>   - 06 - Serviços de cuidados pessoais, estética, atividades físicas e congêneres
>   - 07 - Serviços relativos a engenharia, arquitetura, geologia, urbanismo, construção civil, manutenção, limpeza, meio ambiente, saneamento e congêneres
>   - 08 - Serviços de educação, ensino, orientação pedagógica e educacional, instrução, treinamento e avaliação pessoal de qualquer grau ou natureza
>   - 09 - Serviços relativos a hospedagem, turismo, viagens e congêneres
>
> Botões: Confirmar, Cancelar.

Figura 120 - Seleção dos serviços vinculados ao benefício.

• Contribuintes beneficiários:

A ATM poderá definir contribuintes específicos como beneficiários do benefício fiscal a ser cadastrado.

Para isso deverá selecionar “Sim” no item correspondente na página.

<!-- figura 6ac49d62038c -->

> **[Figura, página 112, descrita em texto a partir da imagem]**
>
> Tela: Contribuintes beneficiários
>
> "Este benefício possui algum contribuinte beneficiário específico? *": Sim (marcado) / Não. "Este benefício é restrito para os prestadores estabelecidos no município de Poté/MG? *": Sim / Não. Botão Incluir, atualizar, pesquisa; "Não há nenhum beneficiário vinculado à este benefício".

Figura 121 - Informações solicitadas para a definição do benefício para contribuintes específicos.

Ao definir o benefício para contribuintes específicos, outros contribuintes não poderão aplicá-lo durante a emissão da NFS-e de Nacional.

Uma vez realizada a opção de determinar contribuintes específicos para o benefício, a ATM deverá

112


<!-- página 113 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

indicar também se o benefício a ser cadastrado é restrito para prestadores de serviços estabelecidos no

município.

<!-- figura c9967e8c8121 -->

> **[Figura, página 113, descrita em texto a partir da imagem]**
>
> Tela: Contribuintes beneficiários vinculados ao benefício
>
> "Este benefício possui algum contribuinte beneficiário específico? *": Sim (marcado) / Não. "Este benefício é restrito para os prestadores estabelecidos no município de São José do Brejo do Cruz/PB? *": Sim (marcado) / Não. Botões Incluir e Importar, atualizar, pesquisa.

Figura 122 - Informações solicitadas para a definição do benefício para contribuintes específicos.

3.9.1. Vinculação individual de contribuinte ao benefício

É possível a vinculação individual de um contribuinte ao benefício selecionado. Clicar em ,

o painel exibirá uma janela para inclusão do CPF/CNPJ. Uma vez digitadas as informações, o botão

“Confirmar” deverá ser selecionado.

<!-- figura 6e78df911c07 -->

> **[Figura, página 113, descrita em texto a partir da imagem]**
>
> Tela: Incluir beneficiário
>
> Janela. Aviso: "Informe uma inscrição(CPF/CNPJ) abaixo para consulta no CNC municipal." Campos: `CPF/CNPJ *` e `Nome/Razão Social` (somente leitura). Botões: Confirmar, Cancelar.

Figura 123 - Inserção do CPF/CNPJ do contribuinte beneficiário.

Mais de um contribuinte poderá ser inserido para um mesmo benefício, basta que os procedimentos

descritos neste subitem sejam repetidos.

3.9.2. Upload de Arquivo de contribuintes vinculados ao Benefício Municipal

A funcionalidade permite em um único procedimento incluir as informações de um ou mais

contribuintes. As regras gerais estão descritas no site web da funcionalidade.

113


<!-- página 114 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Clicar em e fazer p upload do arquivo, conforme as configurações abaixo.

1. Todos os campos do arquivo de entrada do arquivo CSV devem estar preenchidos, conforme leiaute do arquivo CSV. &lt;CPF/CNPJ&gt;|&lt;IndicadorDaManutenção&gt;|&lt;Data&gt;|&lt;IdentificadorLegislação&gt;| a. &lt;CPF/CNPJ&gt; - 14 dígitos (preencher com 000 à esquerda quando se tratar de um CPF); b. &lt;IndicadorDaManutenção&gt; - 0 - Finalizar Vigência; 1 - Iniciar Vigência; c. &lt;Data&gt; - Formato da data DD-MM-AAAA; d. &lt;IdentificadorLegislação&gt; - 14 digitos; 2. O arquivo CSV com o resultado do processamento ficará disponível para download na mesma tela de upload. Este arquivo conterá as mesmas informações linha a linha acrescidas com a mensagem do resultado do processamento. 3. A data informada deve ser maior ou igual à data de início da parametrização. 4. Verificar se já existe CPF/CNPJ cadastrado na parametrização. Se não existir é possível cadastrar nova vigência. Se já existir, deve-se verificar se o registro possui data final de vigência preenchido. Se existir data final de vigência, então pode-se ser incluída uma nova vigência para o registro. Se não existir data final de vigência, então pode-se apenas finalizar a vigência do registro nesta parametrização, desde que a data informada no upload deste registro seja maior que a data de final de vigência do último registro de parametrização deste CPF/CNPJ. 5. Pode haver mais de um registro por CPF/CNPJ em um mesmo arquivo CSV, ressaltando que o processamento será realizado na sequência em que os registros forem listados no arquivo. 6. O upload dos beneficiários via CSV deve estar disponível antes e depois da ativação do município no Painel Municipal. 7. Manutenção da parametrização a ser realizada: 0 - Finalizar Vigência; 1 - Iniciar Vigência; 8. Verificar se o identificador da legislação pertence ao município que está realizando a manutenção da parametrização. (Verificar se os 7 primeiros dígitos do identificador da legislação correspondem ao código do município informado). • A extensão do arquivo obrigatoriamente deve ser .CSV. • O arquivo deve conter um regsitro por linha. • Os campos que compõem cada linha devem ser separados por Pipe ( | ). • O tamanho do arquivo deve ser de até 300 Kb (cerca de 2000 contribuintes). • Para informações detalhadas, consulte o leiaute nas opções abaixo.

114


<!-- página 115 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.10. Parametrização Decisões Administrativas / Judiciais

Foi criado um módulo com o objetivo de tratar um novo fluxo de emissão de documentos na Sefin

Nacional que permita a geração de notas sem a aplicação de algumas regras de validação conforme consta

no ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe na planilha RN_DPS_NFS-e coluna “L”. Esta funcionalidade foi

pensada para tratar as decisões administrativas ou judiciais, que em muitos casos demandam a não validação

de determinadas regras para atender a decisão exarada. A ATM poderá incluir decisões administrativas /

judiciais através do menu “Parametrização -&gt; Decisões Administrativas / Judiciais” e logo em seguida em

“Nova Decisão”, conforme as figuras abaixo:

<!-- figura 0bc19e5ac5d9 -->

> **[Figura, página 115, descrita em texto a partir da imagem]**
>
> Tela: Painel Municipal, menu Parametrização
>
> Home do Painel Municipal com o menu "Parametrização" aberto: Benefícios Municipais, Dados do Município, **Decisões Administrativas/Judiciais** (destacado em vermelho), Eventos de NFS-e, Informações do Convênio, Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, Retenções do ISSQN. Ao fundo: cartão "Dados do Município" (Situação convênio: ATIVO; Início da vigência: 24/08/2021; botão Editar dados do Município), "Pendências (2)" com "Análise Fiscal de Cancelamento" e gráfico "NFS-e por d[...]" cortado.

Figura 124 – Emissão de NFS-e com decisão administrativa ou judicial

<!-- figura e326c18df833 -->

> **[Figura, página 115, descrita em texto a partir da imagem]**
>
> Tela: Decisões Administrativas/Judiciais
>
> Caminho Home :: Parametrização :: Decisões Administrativas/Judiciais (Município: Piumhi/MG). Botão **Nova Decisão** (destacado em vermelho), atualizar, "Pesquisar por...".

Figura 125 – Inclusão de nova decisão.

Na tela seguinte, deve-se incluir as seguintes informações: identificação (descrição),

Processo Administrativo/Judicial (número e descrição), vigência (data de início) e escolher os

serviços e contribuintes vinculados. Para escolher os serviços e contribuintes vinculados,

deve-se informar primeiramente uma data de início de vigência:

115


<!-- página 116 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura b732e125ad0b -->

> **[Figura, página 116, descrita em texto a partir da imagem]**
>
> Tela: Cadastro de decisão administrativa/judicial (parte inferior)
>
> `Data de início *` = 01/01/2025. Aviso: "A data do fim de vigência poderá ser definida após a criação desta decisão administrativa/judicial." Blocos "Serviços vinculados" (Incluir, pesquisa; "Não há nenhum serviço vinculado") e "Contribuintes vinculados" (Incluir, pesquisa; "Não há nenhum contribuinte vinculado").

Figura 126 – Inserção de serviços e contribuintes vinculados.

Para vincular os serviços a decisão cadastrada, clicar no botão Incluir onde será mostrada a seguinte

tela, onde será possível marcar os serviços vinculados a decisão:

<!-- figura fa8e07140302 -->

> **[Figura, página 116, descrita em texto a partir da imagem]**
>
> Tela: Vincular serviço à Decisão Administrativa/Judicial
>
> Janela em árvore com caixas:
> - Todos os Serviços
>   - 01 - Serviços de Informática e congêneres. (marcado)
>   - 02 - Serviços de pesquisas e desenvolvimento de qualquer natureza. (marcado)
>     - 02.01 - Serviços de pesquisas e desenvolvimento de qualquer natureza. (marcado)
>       - 02.01.01 - Serviços de pesquisas e desenvolvimento de qualquer natureza. (marcado)
>   - 03 - Serviços prestados mediante locação, cessão de direito de uso e congêneres.
>   - 04 - Serviços de saúde, assistência médica e congêneres.
>   - 05 - Serviços de medicina e assistência veterinária e congêneres.
>   - 06 - Serviços de cuidados pessoais, estética, atividades físicas e congêneres.
>   - 07 - Serviços relativos a engenharia, arquitetura, geologia, urbanismo, construção civil, manutenção, limpeza, meio ambiente, saneamento e congêneres.
>   - 08 - Serviços de educação, ensino, orientação pedagógica e educacional, instrução, treinamento e avaliação pessoal de qualquer grau ou natureza.
>   - 09 - Serviços relativos a hospedagem, turismo, viagens e congêneres.
>
> Botões: Confirmar, Cancelar.

116


<!-- página 117 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Figura 127 – Escolha de serviços vinculados.

Para inclusão do contribuinte, basta clicar em Incluir e informar na tela seguinte o CPF ou CNPJ:

<!-- figura 05798c2c4fbb -->

> **[Figura, página 117, descrita em texto a partir da imagem]**
>
> Tela: Vincular contribuinte à decisão administrativa/judicial
>
> Janela com `CPF/CNPJ *` (com lupa) e `Nome/Razão Social` (somente leitura). Botões: Confirmar, Cancelar.

Figura 128 – Inserção de contribuinte vinculado.

É possível incluir vários contribuintes, repetindo o passo anterior. Após a inclusão das informações,

deve-se clicar em Salvar. Após salvar as informações, será apresentada a lista de decisões administrativas /

judiciais cadastradas:

<!-- figura 8b4804202859 -->

> **[Figura, página 117, descrita em texto a partir da imagem]**
>
> Tela: Lista de Decisões Administrativas/Judiciais
>
> Botão Nova Decisão, atualizar, pesquisa. Os ícones de lápis (editar) estão destacados em vermelho.
>
> | Identificador | Descrição | Início vigência | Fim vigência |
> |---|---|---|---|
> | 31515030500002 | Decisão 3151503 | 01/01/2025 | - |
> | 31515030500001 | Decisão 14052024 - | 01/04/2025 | 30/05/2025 |

Figura 129 – Lista com as decisões cadastradas pelo município.

3.10.1 Encerramento de data de vigência

Para editar as informações, inclusive para incluir uma data fim de vigência, deve-se clicar nos ícones

conforme destacado em vermelho na figura anterior. Será aberta a tela abaixo, com todas as informações

cadastradas anteriormente:

117


<!-- página 118 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 174c7e4013a5 -->

> **[Figura, página 118, descrita em texto a partir da imagem]**
>
> Tela: Decisões Administrativas/Judiciais - Edição
>
> Bloco "Identificação": `Identificador único no Sistema Nacional` = 31515030500002 (somente leitura); `Descrição *` = "Decisão 3151503" (15 / 250 caracteres). Bloco "Processo administrativo/judicial": `Número *` = 126565989.

Figura 130 – Tela com as informações de decisão cadastrada.

Nesta mesma tela, temos a opção de encerrar a vigência da decisão:

<!-- figura 2bc6eebbe56c -->

> **[Figura, página 118, descrita em texto a partir da imagem]**
>
> Tela: Vigência da decisão administrativa/judicial
>
> Bloco "Vigência": `Data de início *` = 01/01/2025 (desabilitado) e botão **Encerrar vigência** (destacado em vermelho).

Figura 131 – Tela para encerramento de vigência

Após clicar em Encerrar vigência, será aberta a tela seguinte, para preenchimento da data de fim de

vigência e da permissão para o contribuinte emitir novas NFS-e após o encerramento da vigência, desde que

a competência esteja dentro do período de vigência informado. Após o preenchimento, clicar em confirmar

para salvar as informações:

118


<!-- página 119 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura c46ec1e0eb1d -->

> **[Figura, página 119, descrita em texto a partir da imagem]**
>
> Tela: Encerrar vigência da decisão administrativa/judicial
>
> Janela. Aviso: "Informe abaixo uma data de fim de vigência posterior à data de início da vigência. A data informada também deve ser igual ou posterior à maior data de fim de vigência dentre os serviços e contribuintes vinculados."
>
> - `Início da vigência *` = 01/01/2025 (desabilitado); `Fim da vigência *`.
> - Aviso: "O campo abaixo determina se o Sistema Nacional da NFS-e deverá permitir a emissão de novas NFS-e pelos contribuintes vinculados à esta decisão administrativa/judicial. Ao marcar SIM, os contribuintes poderão emitir novas NFS-e desde que a competência esteja dentro do período de vigência. Ao marcar NÃO, o Sistema não permitirá a emissão de novas NFS-e utilizando esta decisão administrativa/judicial (casos em que a lei, decreto, liminar, etc. foram revogados)."
> - "Permitir a emissão de novas NFS-e após o encerramento da vigência? *": Sim / Não.
> - `Observações`.
>
> Botões: **Confirmar** (destacado em vermelho), Cancelar.

Figura 132 – Informação da data de encerramento da vigência.

É possível também encerrar a vigência dos serviços vinculados a decisão, conforme a tela abaixo:

<!-- figura cba745a6c32c -->

> **[Figura, página 119, descrita em texto a partir da imagem]**
>
> Tela: Serviços vinculados à decisão, menu Encerrar vigência
>
> Bloco "Serviços vinculados" (Incluir, pesquisa). Colunas: Código do Serviço, Início vigência, Fim vigência. Linhas: "01.01.01.002 - Serviço análise e desenvolvimento plataforma alta" e "01.02.01.001 - Programação IA" (01/01/2025, -). Menu da primeira linha: **Encerrar vigência** (destacado em vermelho), Histórico de vigência.

Figura 133 – Tela com para iniciar o encerramento de vigência de serviço vinculado a decisão.

Após clicar em Encerrar vigência, será aberta a tela seguinte, onde deve-se informar a data fim da vigência do

serviço escolhido:

119


<!-- página 120 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 7b0e862da208 -->

> **[Figura, página 120, descrita em texto a partir da imagem]**
>
> Tela: Encerrar vigência do vínculo entre o serviço e a decisão administrativa/judicial
>
> Campos: `Descrição do serviço` = "01.01.01.002 - Serviço análise e desenvolvimento plataforma alta"; `Início da vigência *` = 01/01/2025; `Fim da vigência *`; `Observações`. Botões: Confirmar, Cancelar.

Figura 134 – Inserção da data fim de vigência de serviço vinculado a decisão.

Em relação aos contribuintes vinculados a decisão, também é possível encerrar a sua vigência

individualmente, na mesma página onde são apresentadas as informações sobre a decisão, conforme a

figura abaixo:

<!-- figura 1f8f1fa150ac -->

> **[Figura, página 120, descrita em texto a partir da imagem]**
>
> Tela: Contribuintes vinculados, menu Encerrar vigência
>
> Bloco "Contribuintes vinculados" (Incluir, "Pesquisar por código do serviço"). Aviso: "O campo "Nome/Razão Social" da lista de contribuintes abaixo pode estar desatualizado em relação às bases oficiais da RFB. Este campo é recuperado no momento da criação do vínculo entre o contribuinte e a decisão administrativa/judicial e não reflete as possíveis mudanças ocorridas nas bases oficiais após este momento." Colunas: CPF/CNPJ, Nome/Razão Social (valores com tarja preta), Início vigência, Fim vigência. Menu: **Encerrar vigência** (destacado em vermelho), Histórico de vigência. Botões: Salvar, Voltar.

Figura 135 – Tela com para iniciar o encerramento de vigência de contribuinte vinculado a decisão.

Clicando em “Encerrar vigência”, será aberta a tela a seguir, onde deverá ser informada a data fim de

vigência. O campo observações é opcional:

120


<!-- página 121 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura cbf82671a1ba -->

> **[Figura, página 121, descrita em texto a partir da imagem]**
>
> Tela: Encerrar vigência do vínculo entre o contribuinte e a decisão administrativa/judicial
>
> Campos: `CPF/CNPJ` e `Nome/Razão Social` (com tarja preta); `Início da vigência *` = 01/01/2025 (dica "Abrir calendário"); `Fim da vigência *`; `Observações`. Botões: **Confirmar** (destacado em vermelho), Cancelar.

Figura 136 – Inserção da data fim da vigência de contribuinte vinculado a decisão.

3.10.2. Criar nova vigência de serviço ou contribuinte

É possível ativar novamente tanto os serviços como os contribuintes vinculados a decisão. Nos

parágrafos a seguir serão descritos os passos para conclusão da reativação. Primeiramente, deve-se escolher

a decisão em que pretende alterar reativar a vigência do serviço ou contribuinte, clicando nos ícones

destacados em vermelho, desde que a vigência da decisão não tem sido encerrada:

<!-- figura 69e299b88fe6 -->

> **[Figura, página 121, descrita em texto a partir da imagem]**
>
> Tela: Lista de Decisões Administrativas/Judiciais
>
> Botão Nova Decisão, atualizar, pesquisa. Ícones de lápis destacados em vermelho.
>
> | Identificador | Descrição | Início vigência | Fim vigência |
> |---|---|---|---|
> | 31515030500002 | Decisão 3151503 | 01/01/2025 | - |
> | 31515030500001 | Decisão 14052024 - | 01/04/2025 | 30/05/2025 |

Figura 137 – Escolha para criar nova vigência de serviço ou contribuinte.

Neste exemplo, foi selecionado um serviço onde sua vigência foi encerrada, e agora iremos reativá-

lo, clicando nos três pontos ao lado e em seguida criar nova vigência:

121


<!-- página 122 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 6e11252ac72e -->

> **[Figura, página 122, descrita em texto a partir da imagem]**
>
> Tela: Serviços vinculados, menu Criar nova vigência
>
> Bloco "Serviços vinculados" (Incluir, pesquisa). Colunas: Código do Serviço, Início vigência, Fim vigência. Linhas: "01.01.01.002 - Serviço análise e desenvolvimento plataforma alta" e "01.02.01.001 - Programação IA" (01/01/2025, -). Menu da primeira linha: Criar nova vigência, Histórico de vigência.

Figura 138 – Seleção de serviço para criar nova vigência.

Na tela seguinte, deve-se informar a nova data de vigência, lembrando que a data de início da nova

vigência deve ser superior à data de fim da última vigência do serviço selecionado:

<!-- figura acb1fa61cd0a -->

> **[Figura, página 122, descrita em texto a partir da imagem]**
>
> Tela: Criar nova vigência para o vínculo entre o serviço e a decisão administrativa/judicial
>
> Campos: `Descrição do serviço` = "01.01.01.002 - Serviço análise e desenvolvimento plataforma alta"; `Início da vigência *` (destacado em vermelho); `Observações`. Botões: **Confirmar** (destacado), Cancelar.

Figura 139 – Informação do início de vigência.

Para criar nova vigência para contribuinte vinculado a decisão, a sistemática é similar ao que foi

apresentada em relação aos serviços. Neste exemplo, foi selecionado um contribuinte onde sua vigência foi

encerrada, e agora iremos reativá-lo, clicando nos três pontos ao lado e em seguida criar nova vigência:

122


<!-- página 123 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 34d2ffbfb6a9 -->

> **[Figura, página 123, descrita em texto a partir da imagem]**
>
> Tela: Contribuintes vinculados, menu Criar nova vigência
>
> Bloco "Contribuintes vinculados" (Incluir, "Pesquisar por código do serviço"). Aviso: "O campo "Nome/Razão Social" da lista de contribuintes abaixo pode estar desatualizado em relação às bases oficiais da RFB. Este campo é recuperado no momento da criação do vínculo entre o contribuinte e a decisão administrativa/judicial e não reflete as possíveis mudanças ocorridas nas bases oficiais após este momento." Colunas: CPF/CNPJ, Nome/Razão Social (tarja preta), Início vigência (01/01/2025), Fim vigência (-). Menu: **Criar nova vigência** (destacado em vermelho), Histórico de vigência. Botões: Salvar, Voltar.

Figura 140 – Seleção de contribuinte para nova vigência.

Na tela seguinte, basta informar a nova data inicial de vigência, lembrando que a data de início da

nova vigência deve ser superior à data de fim da última vigência informada:

<!-- figura 7e75676ce713 -->

> **[Figura, página 123, descrita em texto a partir da imagem]**
>
> Tela: Criar nova vigência para o vínculo entre o contribuinte e a decisão administrativa/judicial
>
> Campos: `CPF/CNPJ` e `Nome/Razão Social` (tarja preta); `Início da vigência *`; `Observações`. Botões: **Confirmar** (destacado em vermelho), Cancelar.

Figura 141 – Inserção da nova data de vigência.

123


<!-- página 124 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

3.11. Conclusão da Parametrização

<!-- figura 4a713df07a57 -->

> **[Figura, página 124, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, barra de etapas da parametrização municipal (etapa Conclusão)
>
> Etapas, todas com marca de concluída: Informações do Município; Legislação para o ISSQN; Configuração do Convênio; Parametrização de Eventos; Parametrização dos Serviços; Cadastro de Contribuintes; Regimes Especiais de Tributação; Retenções do ISSQN; Benefícios Municipais; **Conclusão da Parametrização** (etapa atual, em azul).

“Ativação” do Município no Sistema Nacional NFS-e

Concluída todas as parametrizações obrigatórias que o município deve realizar antes que possa estar

plenamente ativo no Sistema Nacional NFS-e, o sistema disponibiliza o comando para que o gestor municipal

possa acionar e ativar o município no sistema nacional, ou seja, a partir desta ativação, a emissão de qualquer

NFS-e, emitida através dos emissores públicos nacionais, que necessite de alguma informação que seja

parametrizável pelo município, poderá ser validada com esta informação parametrizada no município ativado.

<!-- figura e985ceeba3ea -->

> **[Figura, página 124, descrita em texto a partir da imagem]**
>
> Tela: Conclusão da Parametrização (assistente)
>
> Último passo do assistente (passos anteriores concluídos). Texto:
>
> "A data de início de vigência prevista para o convênio é **25/05/2022**.
>
> A partir desta data o Sistema Nacional NFS-e irá utilizar as informações configuradas e parametrizadas pela administração tributária municipal para o processamento dos DPS e geração de NFS-e, cuja incidência do ISSQN se dê no município de Itabirito/MG.
>
> A partir da ativação do convênio do município:
>
> 1. Todos os contribuintes do município que estiverem cadastrados no CNC NFS-e com permissão para emissão de NFS-e poderão emitir DPS para geração de NFS-e no Sistema Nacional NFS-e, desde que o município faça utilização do Emissores Públicos Nacionais.
> 2. O Painel Administrativo Municipal deixará de exibir o assistente de ativação do convênio e exibirá "painéis" para acompanhamento das informações e gestão pela administração fiscal do município;
> 3. O Painel Administrativo Municipal passará a manter histórico de todas as mudanças realizadas nas parametrizações municipais;
> 4. As funcionalidades "Excluir alíquota" e "Remover Código de Tributação Municipal", que estão disponíveis durante o processo de ativação do convênio, não serão mais exibidas. Com o convênio ativado, ao invés de excluir uma alíquota, o gestor municipal deverá definir uma data final de vigência para a mesma, devendo fazer o mesmo procedimento para os códigos de tributação municipal.
>
> Após a conclusão da parametrização, o Sistema Nacional NFS-e irá aguardar a chegada da data de expectativa informada para ativação automática do convênio. Até um dia antes desta data, será possível editar/atualizar os parâmetros, caso seja necessário."
>
> Botão: Concluir Parametrização.

Figura 142 – Passo de conclusão da parametrização

Os contribuintes do município ativado no sistema nacional, se emitirem NFS-e utilizando os emissores

públicos nacionais terão otimizados os preenchimentos e cálculos dos valores, além de maior controle nas

informações prestadas pois o sistema está automatizado para otimizar o preenchimento da declaração de

prestação de serviço e emissão da NFS-e com maior precisão, já que as informações preenchidas são

validadas com as parametrizações.

A partir da ativação do convênio do município:

124


<!-- página 125 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

1. Todos os contribuintes do município que estiverem cadastrados no CNC NFS-e com permissão para

emissão de NFS-e poderão emitir DPS para geração de NFS-e no Sistema Nacional NFS-e, desde que o

município faça utilização do Emissores Públicos Nacionais.

2. O Painel Administrativo Municipal deixará de exibir o assistente de ativação do convênio e exibirá "painéis"

para acompanhamento das informações e gestão pela administração fiscal do município;

3. O Painel Administrativo Municipal passará a manter histórico de todas as mudanças realizadas nas

parametrizações municipais;

4. As funcionalidades "Excluir alíquota" e "Remover Código de Tributação Municipal", que estão disponíveis

durante o processo de ativação do convênio, não serão mais exibidas. Com o convênio ativado, ao invés de

excluir uma alíquota, o gestor municipal deverá definir uma data final de vigência para ela, devendo fazer o

mesmo procedimento para os códigos de tributação municipal.

Após a conclusão da parametrização, o Sistema Nacional NFS-e irá aguardar a chegada da data de expectativa

informada para ativação automática do convênio. Até um dia antes desta data, será possível editar/atualizar os

parâmetros, caso seja necessário.

A data de expectativa para o início de vigência deste convênio é inferior à data atual. Para conclusão

da parametrização, esta data deve ser igual ou superior à data atual.

Entre em contato com o Comitê Gestor do Sistema Nacional NFS-e para solicitar a alteração desta data de

expectativa para início de vigência do convênio.

Ao selecionar o botão “Concluir Parametrização” o Sistema NFS-e exibe um aviso sobre a conclusão

da parametrização e as consequências desse passo.

<!-- figura 5538dd309e12 -->

> **[Figura, página 125, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de conclusão da parametrização
>
> "Confirmação": "Ao concluir a parametrização do convênio, o assistente irá executar validações de integridade para todos os parâmetros configurados. Caso não seja encontrada nenhuma inconsistência, o assistente será finalizado e não será mais exibido. O convênio se tornará ATIVO no Sistema Naciona da NFS-e e os documentos fiscais (NFS-e e eventos) serão recepcionados a partir da data de expectativa informada. Deseja continuar?" Botões: SIM, NÃO.

Figura 143 - Aviso sobre as consequências da conclusão da parametrização e a ativação do convênio.

125


<!-- página 126 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 96b18269f1c9 -->

> **[Figura, página 126, descrita em texto a partir da imagem]**
>
> Texto: Atenção, alteração antes da data de ativação
>
> **Atenção:** Enquanto a data da expectativa de ativação do convênio não chegar, será possível alterar as parametrizações. Nesse cenário, ao buscar editar as parametrizações antes da ativação, o sistema retoma o status de "pré-ativação", ou seja, abre-se novamente o assistente de ativação com todos os parâmetros cadastrados, que podem ser alterados (e, até excluídos). Após eventual edição, deve ser repetido o passo final para efetivar a ativação.

Depois da ativação, os parâmetros continuam editáveis, porém, com controle de início e encerramento

de vigência próprios.

Após a parametrização, ao entrar no painel municipal, será exibida a tela inicial com um resumo das

informações do município.

<!-- figura bd6171063841 -->

> **[Figura, página 126, descrita em texto a partir da imagem]**
>
> Tela: Painel Municipal, página inicial com convênio ativo
>
> Versão borrada da home do painel. Cartão "Dados do Município" (Situação convênio: ATIVO; Início da vigência: 11/03/2025; botão Editar dados do Município); "Pendências (1)": "Completar informações de serviços - 01.01.01"; totais 7077 (total de NFS-e), 0 (NFS-e nas últimas 24h), 121 (nº de contribuintes); gráficos "NFS-e por dia da semana" e "NFS-e por horário"; "NFS-e nas últimas 24 horas": "Nenhum registro encontrado".

Figura 144 - Página inicial do Painel Administrativo Municipal após a ativação do convênio.

126


<!-- página 127 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

4. Segunda Etapa – Alteração das Parametrizações Municipais Após Ativação

O gerenciamento das parametrizações após a ativação do convênio é realizado da mesma forma que

foram explicadas até agora.

Uma vez ativado o convênio, para se alterar qualquer parâmetro, o sistema exige o novo valor do

parâmetro, a informação de uma data início de vigência para o novo valor do parâmetro, o motivo da alteração

e a legislação que embasa a alteração realizada. O motivo e a legislação são itens obrigatórios de

preenchimento como forma de registro para auditoria futura que venha a ser necessária.

Para facilitar o preenchimento das informações acerca da legislação que é solicitada em cada

alteração, foi criado um cadastro de legislações onde o município pode cadastrar seu conjunto de

ordenamentos legislativos. No momento da alteração de um parâmetro e preenchimento da informação acerca

da legislação, ele pode simplesmente escolher dentre as legislações previamente cadastradas aquela que está

relacionada à alteração realizada. Caso não tenha a legislação correta no momento da alteração, o sistema

permite que seja cadastrada a legislação antes que se conclua a alteração do parâmetro, sem que para isso o

gestor saia da tela ou perca informações que já foram preenchidas para a alteração do parâmetro.

Desta forma o sistema garante que, para os parâmetros obrigatórios sempre haverá valores de

parâmetros que garantam as validações realizadas sobre a DPS enviada pelos emitentes à Sefin Nacional

pelos Emissores Públicos Nacionais Web e Móvel e pelas aplicações próprias dos contribuintes para as APIs

da Sefin Nacional.

________________________________________________________________________________________________

Para qualquer alteração de parâmetros deve haver uma “data fim de vigência” daquele parâmetro.

________________________________________________________________________________________________

127


<!-- página 128 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5. Painel Municipal Principal

5.1. Página Inicial

<!-- figura c72799a34afa -->

> **[Figura, página 128, descrita em texto a partir da imagem]**
>
> Tela: Barra de ícones do Painel Municipal, Home destacada
>
> Ícones de menu; o ícone de casa (Home) está destacado por caixa preta.

Após ativado o convênio, o Painel Administrativo Municipal passará a exibir na página inicial, além do

Menu principal, algumas informações gerenciais relevantes, como a quantidade de pendências na fila para

análise, a quantidade de NFS-e emitidas por dia da semana e por horário, as NFS-e emitidas nas últimas 24

horas, entre outras informações.

Após a ativação qualquer mudança de valores dos parâmetros é considerada uma alteração

“controlada” e é registrada no histórico de alterações dos parâmetros com as datas inicial e final de vigência,

pois a emissão de documentos fiscais é afetada pelo período de vigência conforme a data de competência da

DPS (da qual irá ser gerada a NFS-e).

<!-- figura 4f53c6f5a196 -->

> **[Figura, página 128, descrita em texto a partir da imagem]**
>
> Tela: Painel Municipal, página inicial (Bonfim/RR)
>
> - Dados do Município: Município Bonfim/RR; Situação convênio ATIVO; Início da vigência 11/03/2025; botão Editar dados do Município.
> - Totais: 7077 "Total de NFS-e"; 0 "NFS-e nas últimas 24h"; 121 "Nº de contribuintes".
> - Pendências (1): "Completar informações de serviços - 01.01.01".
> - Gráficos de barras: "NFS-e por dia da semana" (Domingo a Sábado) e "NFS-e por horário" (8:00 a 17:00 e 21:00).
> - "NFS-e nas últimas 24 horas": "Nenhum registro encontrado".
> - Rodapé com logotipos; versão 1.3.0.2.

Figura 145 - Página inicial do Painel Administrativo Municipal após a ativação do convênio.

5.2. Parametrização

A partir deste momento todas as configurações disponibilizadas quando da ativação do convênio

poderão ser revistas, acessando o menu no canto superior direito da página.

Cada item do menu é detalhado neste manual.

128


<!-- página 129 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 30f6e7a7c559 -->

> **[Figura, página 129, descrita em texto a partir da imagem]**
>
> Tela: Barra de ícones do Painel Municipal, Parametrização destacada
>
> Ícones de menu; o ícone de parametrização (controles deslizantes) está destacado por caixa preta.

Muitos parâmetros cadastrados na etapa 1 podem ser editados, no entanto, para alguns deles isto não

será possível.

Acessando o botão a parametrização municipal poderá ser alterada, respeitando as regras para a

implantação das mudanças realizadas.

Todas as configurações da parametrização foram abordadas no item 3 deste manual.

<!-- figura 89e6d3b95167 -->

> **[Figura, página 129, descrita em texto a partir da imagem]**
>
> Texto: Atenção, parametrização antes e depois da ativação
>
> **Atenção:** O conteúdo da parametrização e seus conceitos são os mesmos no painel, antes ou depois da ativação. Entretanto, após a ativação algumas funções são alteradas, por exemplo, o botão de "exclusão" na parametrização inicial deixa de existir e substituído pelo encerramento de vigência, para o caso de deixar de aplicar um parâmetro já registrado.
>
> Ou seja, o encerramento de um parâmetro implica não mais ser utilizado para datas após o ato; entretanto, para as datas entre o dia de início e a de fim de vigência, uma NFS-e poderá ser emitida com esse parâmetro se sua competência for correspondente ao uma data compreendida dentro desse período.

<!-- figura 82334b6d56b5 -->

> **[Figura, página 129, descrita em texto a partir da imagem]**
>
> Tela: Menu Parametrização, Informações do Convênio
>
> Menu "Parametrização": Benefícios Municipais, Dados do Município, Decisões Administrativas/Judiciais, Eventos de NFS-e (com submenu), **Informações do Convênio** (destacado por caixa preta), Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, Retenções do ISSQN.

Figura 146 - Seleção da Parametrização municipal no menu.

129


<!-- página 130 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5.2.1. Informações do Convênio

Ao acessar o menu “Parametrização” - “Dados do Município” é possível verificar a parametrização feita na etapa inicial de parametrização. Algumas informações são passíveis de serem editadas.

<!-- figura 2170cc398a45 -->

> **[Figura, página 130, descrita em texto a partir da imagem]**
>
> Tela: Menu Parametrização, Informações do Convênio
>
> Menu "Parametrização": Benefícios Municipais, Dados do Município, Decisões Administrativas/Judiciais, Eventos de NFS-e (com submenu), **Informações do Convênio** (destacado por caixa preta), Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, Retenções do ISSQN.

Figura 147 – seleção das “Informações do Convênio”

<!-- figura a4c2d5e54c3a -->

> **[Figura, página 130, descrita em texto a partir da imagem]**
>
> Tela: Configuração do Convênio
>
> **AMBIENTE DE DADOS NACIONAL (ADN NFS-E)**
> Aviso: "O Módulo Ambiente de Dados Nacional NFS-e (ADN) funciona como um repositório nacional de documentos fiscais eletrônicos – DF-e (NFS-e nacional e Eventos de NFS-e, Créditos, Débitos e Apuração). O ADN fornece a API para recepção dos DF-e compartilhados pelos municípios conveniados ao SN NFS-e e também a API para distribuição destes documentos para os respectivos municípios de interesse. A utilização deste módulo é obrigatória para todos os convênios."
> - "O município irá utilizar o Módulo Ambiente de Dados Nacional?*": Sim (marcada); Não (desabilitada).
>
> **EMISSORES PÚBLICOS NACIONAIS (WEB, MOBILE, API)**
> Aviso: "Os Emissores Públicos Nacionais são: 1. Sefin Nacional NFS-e - Módulo composto por várias API de consulta, recepção, validação e autorização dos DF-e enviados pelos contribuintes; 2. Emissor Público Nacional NFS-e - Web - Módulo para web que realiza a emissão de NFS-e, Consulta NFS-e emitidas e recebidas, emissão de Eventos de NFS-e, dentre outras funcionalidades; 3. Emissor Público Nacional NFS-e - Mobile - Versão móvel do Emissor Público Nacional NFS-e que permite a emissão de NFS-e simplificada via dispositivos móveis."
> - "O município irá utilizar os Emissores Públicos Nacionais (API, Móvel e Web)?*": Sim (marcada); Não.
> - "Qual é a situação padrão para emissão dos contribuintes, com endereço no município, do cadastro CNPJ da RFB?*": Habilitado (marcada); Não Habilitado.
> - "A situação padrão de emissão se aplica à todos os contribuintes ou apenas aos contribuintes do Simples Nacional (ME/EPP)?*": Todos os Contribuintes; Apenas enquadrados no Simples Nacional (ME/EPP) (marcada).
>
> **MÓDULO DE APURAÇÃO NACIONAL - MAN NFS-E**
> - "O município irá utilizar o Módulo de Apuração Nacional?*": Sim (marcada); Não.
> - "O município permite aproveitamento de Créditos disponíveis no Painel de Créditos?*": Sim (marcada); Não.
>
> Botão `Salvar`.

Figura 148 – Tela de Configuração do Convênio.

130


<!-- página 131 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5.2.2. Dados do Município

Ao acessar o Menu “Parametrização” ou selecionar o botão “Editar dados do Município” no painel

Municipal o sistema será redirecionado para a página que contém as informações básicas relativas ao

município em questão. De maneira geral, as informações editadas nesta página serão exibidas nas NFS-e

emitidas na sua jurisdição.

<!-- figura a44fc2d6f72a -->

> **[Figura, página 131, descrita em texto a partir da imagem]**
>
> Tela: Cartão Dados do Município
>
> "Dados do Município": Município (em branco); Situação convênio: ATIVO; Início da vigência: 11/03/2025; botão Editar dados do Município.

Figura 149 – Painel inicial com destaque para editar os dados do Município.

<!-- figura 94d6f1ae67f3 -->

> **[Figura, página 131, descrita em texto a partir da imagem]**
>
> Tela: Menu Parametrização, Informações do Convênio
>
> Menu "Parametrização": Benefícios Municipais, Dados do Município, Decisões Administrativas/Judiciais, Eventos de NFS-e (com submenu), **Informações do Convênio** (destacado por caixa preta), Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, Retenções do ISSQN.

Figura 150 – Parametrização dos dados do Município.

131


<!-- página 132 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura fbafadbac4cc -->

> **[Figura, página 132, descrita em texto a partir da imagem]**
>
> Tela: Dados do Município (edição)
>
> - Identificação: `Nome *` = "Prefeitura Municipal de Divinópolis"; `Complemento`.
> - Endereço: "O endereço abaixo é referente ao local de atendimento presencial do município para os assuntos referentes ao ISSQN e à Nota Fiscal de Serviços Eletrônica. Os campos Logradouro, Número, Complemento e Bairro são exibidos no cabeçalho das DANFSE emitidas pelo município." Campos: `CEP` (com lupa), `Logradouro`, `Número`, `Complemento`, `Bairro`.

Figura 151 - Dados básicos relativos ao município, a serem exibidos na NFS-e.

• Nome: este campo é exibido no cabeçalho do DANFS-e, para identificação do município. O tamanho

máximo que pode assumir é de 56 caracteres e normalmente é preenchido com “Prefeitura Municipal

de XXX”;

• Complemento: neste campo, pode ser inserido para exibição no DANFS-e o nome do departamento

responsável pela administração do ISSQN no município. O tamanho máximo que pode assumir é de

32 caracteres;

• Endereço: caso seja interesse da ATM, o endereço para atendimentos relativos ao ISSQN e à NFS-e

no Município poderá ser informado e exibido no DANFS-e. Neste caso, a ATM deverá preencher os

campos relativos ao endereço: CEP, logradouro, número, complemento e bairro

• Contato e informações: poderão ser inseridos os dados relativos ao e-mail institucional, ao telefone e

ao website que são disponibilizados aos contribuintes para entrarem em contato com a ATM para tirar

dúvidas quanto ao ISSQN e à NFS-e.

• Brasão: caso deseje, a ATM poderá inserir o brasão da prefeitura para exibição no DANFS-e. Para

isso deverá selecionar a imagem do brasão através tela exibida quando da seleção do ícone

.

132


<!-- página 133 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 6d3bb8cfcec4 -->

> **[Figura, página 133, descrita em texto a partir da imagem]**
>
> Tela: contato e brasão do município
>
> **CONTATO E INFORMAÇÕES**: "Informe nos campos abaixo um e-mail, um telefone e um website pelos quais os contribuintes locais possam tirar suas dúvidas relacionadas ao ISSQN e à Nota Fiscal de Serviços Eletrônica." Campos `E-mail` (dado de exemplo), `Telefone`, `Website`.
> **BRASÃO** (imagem da Prefeitura de Divinópolis): "O brasão informado neste campo aparecerá em todos os DANFSe emitidos pelo Sistema Nacional da NFS-e cujo município de emissão seja Divinópolis/MG. Para um melhor aproveitamento do espaço reservado para o brasão no DANFSe e otimizar a sua exibição, observe as seguintes orientações:
> 1. A imagem deve conter uma das seguintes extensões: ".jpg", ".jpeg", ".gif", ".png";
> 2. O tamanho ideal da imagem é de 192x192 pixels (utilizar a mesma proporção para evitar distorções);
> 3. O arquivo informado deve ter no máximo 60 Kb;
> 4. Dê preferência para imagens com fundo branco ou transparente."
> Campo `Novo brasão` ("Selecione uma imagem e em seguida clique em Salvar..."); caixa `Excluir o brasão atual`.

Figura 152 - Informações de contato e inserção do brasão da prefeitura no sistema

<!-- figura 6440bb5bbe90 -->

> **[Figura, página 133, descrita em texto a partir da imagem]**
>
> Texto: Atenção, requisitos do arquivo de imagem
>
> **Atenção:** Só será permitida a seleção de arquivos que satisfaçam os seguintes requisitos:
>
> - A imagem deverá estar em algum dos seguintes formatos: ".jpg", ".jpeg", ".gif", ".png";
> - O tamanho ideal da imagem é de 192x192 pixels (não é um requisito, mas uma recomendação);
>
> O arquivo informado deve ter no máximo 60 Kb;.

Caso a ATM deseje apenas excluir o brasão atual, deverá selecionar a caixa “Excluir o brasão atual”.

Uma vez realizadas todas as alterações, o botão “Salvar” disponibilizado ao final da página deverá ser

selecionado. Será então exibida uma mensagem de confirmação das alterações e a página é atualizada.

<!-- figura 88fd4bd80593 -->

> **[Figura, página 133, descrita em texto a partir da imagem]**
>
> Tela: Mensagem de sucesso
>
> "As configurações foram atualizadas com sucesso".

Figura 153 – Confirmação da atualização das informações

5.2.3. Alterações da “Legislação para o ISSQN”

Ao clicar na opção “Legislação para o ISSQN” abrirá uma janela onde será possível, consultar ,

editar e ver vínculos de uma legislação já cadastrada ou, ainda, cadastrar uma nova.

133


<!-- página 134 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 813ef16c6463 -->

> **[Figura, página 134, descrita em texto a partir da imagem]**
>
> Tela: Menu Parametrização, Informações do Convênio
>
> Menu "Parametrização": Benefícios Municipais, Dados do Município, Decisões Administrativas/Judiciais, Eventos de NFS-e (com submenu), **Informações do Convênio** (destacado por caixa preta), Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, Retenções do ISSQN.

Figura 154 – Seleção da alteração da Legislação no botão Parametrização.

5.2.3.1.1. Consultar Legislação

Exibe uma tabela paginada com a relação de toda a legislação já cadastrada com opção para incluir

nova legislação, pesquisar legislação pelo número, o ano ou a descrição da legislação, conforme figura abaixo:

<!-- figura 2b821c61d344 -->

> **[Figura, página 134, descrita em texto a partir da imagem]**
>
> Tela: Legislação para o ISSQN (lista)
>
> Caminho Home :: Parametrização :: Legislação para o ISSQN. Botão Novo, atualizar, "Pesquisa por número da lei, ano ou descrição".
>
> | Identificador | Tipo | Número | Ano | Descrição | Início vigência | Fim vigência |
> |---|---|---|---|---|---|---|
> | 14001590100002 | Decreto | 1 | 2022 | Decreto municipal para implantação da NFS-e | 16/09/2022 | - |
> | 14001590100001 | Lei Complementar | 116 | 2003 | Dispõe sobre o Imposto Sobre Serviços de Qualquer Natureza, de competência dos Municípios e do Distrito Federal, e dá outras ... | 31/07/2003 | - |
>
> "Total de 2 registros". Versão 1.3.0.2.

Figura 155 – Tela inicial da Legislação ISSQN.

134


<!-- página 135 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5.2.3.1.2. Alterar Informações da Legislação

Não é possível alterar informações sobre uma legislação já cadastrada.

Para alterar a legislação, deve-se incluir uma data com o fim da vigência de uma e cadastrar uma nova.

5.2.3.1.3. Encerrar vigência da Legislação

Para informar a “Data do fim da vigência”, deve-se usar a janela de edição que abrirá clicando nos 3

pontos ao final da linha da referida legislação.

<!-- figura 8c9c8601065a -->

> **[Figura, página 135, descrita em texto a partir da imagem]**
>
> Tela: Legislação para o ISSQN, menu Editar
>
> Mesma lista com os registros 14001590100002 (Decreto 1/2022, "Decreto municipal para implantação da NFS-e") e 14001590100001 (Lei Complementar 116/2003). Menu da primeira linha aberto: **Editar** (destacado por caixa preta) e Ver vínculos.

Figura 156 – Opção “editar” na tela inicial da Legislação ISSQN

Abrirá a janela para edição, para inclusão da data do fim de vigência. Deve-se incluir a data e clicar em

.

<!-- figura 83614fe8d48c -->

> **[Figura, página 135, descrita em texto a partir da imagem]**
>
> Tela: Edição de Legislação Municipal
>
> - Identificação (desabilitada): `Identificador` 14001590100002; `Tipo *` Decreto; `Número *` 1; `Ano *` 2022; `Data da publicação *` 16/09/2022; `Descrição *` "Decreto municipal para implantação da NFS-e" (43 / 500); `Link`.
> - Período de vigência: aviso "Definir a data de fim de vigência desta Legislação Municipal NÃO encerra automaticamente a vigência dos parâmetros onde ela é referenciada."; `Data de início da vigência *` 16/09/2022; `Data do fim da vigência`.
>
> Botões: Salvar, Cancelar.

Figura 157 – Tela edição de Legislação Municipal

135


<!-- página 136 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5.2.3.1.4. Incluir Legislação

<!-- figura 6c512b710131 -->

> **[Figura, página 136, descrita em texto a partir da imagem]**
>
> Tela: botões "+ Novo" e "✓ Cadastrar"
>
> Os dois botões aparecem como figura dentro do parágrafo (fundo azul-escuro, letra branca):
>
> - **+ Novo**: é o botão de "Ao clicar no botão [+ Novo] será apresentada uma janela para a inserção das informações".
> - **✓ Cadastrar**: é o botão de "Preencher todas as informações e clicar em [✓ Cadastrar]".

Ao clicar no botão será apresentada uma janela para a inserção das informações (Tipo,

Número, Ano, Data da publicação, Descrição, Link e o período de vigência). Preencher todas as informações

e clicar em . Para mais informações ver no item 3.2. deste manual.

<!-- figura 2b821c61d344 -->

> **[Figura, página 136, descrita em texto a partir da imagem]**
>
> Tela: Legislação para o ISSQN (lista)
>
> Caminho Home :: Parametrização :: Legislação para o ISSQN. Botão Novo, atualizar, "Pesquisa por número da lei, ano ou descrição".
>
> | Identificador | Tipo | Número | Ano | Descrição | Início vigência | Fim vigência |
> |---|---|---|---|---|---|---|
> | 14001590100002 | Decreto | 1 | 2022 | Decreto municipal para implantação da NFS-e | 16/09/2022 | - |
> | 14001590100001 | Lei Complementar | 116 | 2003 | Dispõe sobre o Imposto Sobre Serviços de Qualquer Natureza, de competência dos Municípios e do Distrito Federal, e dá outras ... | 31/07/2003 | - |
>
> "Total de 2 registros". Versão 1.3.0.2.

Figura 158 – Opção “Novo” na tela inicial da Legislação ISSQN

<!-- figura d544e671de3b -->

> **[Figura, página 136, descrita em texto a partir da imagem]**
>
> Tela: Cadastro de Legislação Municipal
>
> - Identificação: `Tipo *` (lista), `Número *`, `Ano *`, `Data da publicação *`, `Descrição *` (0 / 500), `Link`.
> - Período de vigência: `Data de início da vigência *`, `Data do fim da vigência`.
>
> Botões: Cadastrar, Cancelar.

Figura 159 – Tela de Cadastro de Legislação Municipal

5.2.4. Alterações da “Lista de Serviços”

Ao clicar na opção “Lista de Serviços” abrirá a janela de parametrização de Serviços com a lista de

serviços cadastrados pelo Município na primeira etapa.

136


<!-- página 137 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 631bdcc25b84 -->

> **[Figura, página 137, descrita em texto a partir da imagem]**
>
> Tela: Menu Parametrização, Informações do Convênio
>
> Menu "Parametrização": Benefícios Municipais, Dados do Município, Decisões Administrativas/Judiciais, Eventos de NFS-e (com submenu), **Informações do Convênio** (destacado por caixa preta), Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, Retenções do ISSQN.

137


<!-- página 138 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 631bdcc25b84 -->

> **[Figura, página 138, descrita em texto a partir da imagem]**
>
> Tela: Menu Parametrização, Informações do Convênio
>
> Menu "Parametrização": Benefícios Municipais, Dados do Município, Decisões Administrativas/Judiciais, Eventos de NFS-e (com submenu), **Informações do Convênio** (destacado por caixa preta), Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, Retenções do ISSQN.

Figura 160 – Seleção da alteração da Legislação no botão Parametrização.

Como cadastrar novos serviços ou editar os serviços constantes estão contidos no item 3.5. deste

Manual.

5.2.4.1. Alteração Alíquota

Para alterar uma alíquota, deve-se selecionar o serviço a ser editado e a janela para edição será

mostrada do lado direito do painel.

O encerramento de vigência de alíquota poderá se dar pelo processo de Generalização ou

Especialização.

Na Generalização a alteração da alíquota/vigência é feita através do item Pai ou subitem nacional:

A alteração irá expandir para todos os subitens, desdobros nacionais e códigos tributários municipais

criados. Essa alteração só será possível se a nova data de vigência for maior que a data de vigência de todos

os subitens/desdobros nacionais/códigos tributários municipais.

Deve-se considerar a convenção abaixo para melhor entendimento:

AA – item Pai

AA.BB – subitem

AA.BB.CC – desdobro nacional

AA.BB.CC.DDD – Código Tributário Municipal

138


<!-- página 139 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Na Especialização a alteração/encerramento é feita através do Código Tributário Municipal e o efeito

será apenas neste código.

Seja qual for o processo de alteração/encerramento, o gestor municipal deve excluir do serviço

administrado qualquer parametrização de benefícios e/ou retenções. Para admitir um encerramento, o sistema

realiza a rastreabilidade de cada serviço administrado pelo município, benefícios municipais ou retenções,

para garantir que a alteração/encerramento não gere inconsistências.

<!-- figura 52c13cd6ea87 -->

> **[Figura, página 139, descrita em texto a partir da imagem]**
>
> Tela: Parametrização de Serviços (lista de serviços)
>
> À esquerda, árvore "Todos os Serviços" com os itens da LC 116 (01 a 21 visíveis), cada um com ícone de engrenagem (o do item 01 destacado). Itens: 01 Informática; 02 Pesquisas e desenvolvimento (02.01 expandido); 03 Locação, cessão de direito de uso; 04 Saúde; 05 Medicina veterinária; 06 Cuidados pessoais; 07 Engenharia, construção civil; 08 Educação; 09 Hospedagem, turismo; 10 Intermediação; 11 Guarda, vigilância; 12 Diversões; 13 Fonografia, fotografia; 14 Bens de terceiros; 15 Setor bancário ou financeiro; 16 Transporte de natureza municipal; 17 Apoio técnico, administrativo; 18 Regulação de sinistros; 19 Distribuição e venda de bilhetes, loteria; 20 Portuários, aeroportuários, terminais; 21 Registros públicos, cartorários e notariais.
>
> À direita, "Grupo selecionado": Código 01; Tipo: Item da LC 116; Descrição: Serviços de Informática e congêneres; "Incidência: Ocorre incidência de ISSQN para os serviços do grupo selecionado?" Sim (marcado) / Não. "Estatísticas do Grupo": Total serviços 19; Serviços ativos 19; Maior alíquota 2,00%; Menor alíquota 2,00%. "Ações para o grupo selecionado": **Alterar Alíquota** (destacado), Definir Dedução/Redução.

Figura 161 – Tela para edição da parametrização dos serviços.

<!-- figura 6518f997c8e2 -->

> **[Figura, página 139, descrita em texto a partir da imagem]**
>
> Tela: botão "% Alterar Alíquota" e quadro de atenção
>
> - Botão **% Alterar Alíquota** (fundo cinza-azulado): é o botão de "Clicar em [% Alterar Alíquota] e abrirá a janela para a inclusão da alíquota e início da vigência."
> - Quadro de borda vermelha, com o ícone de alerta e o rótulo **Atenção** à esquerda:
>
> > **Atenção:** Para todo item Pai, subitem e desdobro nacional existente na lista de serviços é obrigatório a existência de uma alíquota vigente. Portanto ao alterar uma alíquota a mesma estará em vigor a partir da nova data informada. A alíquota anterior terá como data de encerramento da vigência a nova data informada decrescida de um dia.

Clicar em e abrirá a janela para a inclusão da alíquota e início da vigência.

Para todo item Pai, subitem e desdobro nacional existente na lista de serviços é obrigatório

a existência de uma alíquota vigente. Portanto ao alterar uma alíquota a mesma estará em

vigor a partir da nova data informada. A alíquota anterior terá como data de encerramento

da vigência a nova data informada decrescida de um dia.

A exceção se dá para os Códigos Tributários Nacionais que porventura tenham sido

criados pelo Gerente Municipal e podem ter sua vigência encerrada a critério do

Município. Os Códigos Tributários Municipais com vigência encerrada não poderão mais

ser objeto de geração de uma nota fiscal.

139


<!-- página 140 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Sempre a data de início de vigência do novo valor do parâmetro que se está alterando é futura, do dia seguinte à data atual em diante. Assim o sistema sempre inicia uma nova vigência de valores de parâmetros à 00h da data programada e encerra a vigência do valor do parâmetro que se está alterando às 23h59min59seg do dia anterior à data programada o início de vigência do novo valor do parâmetro.

<!-- figura 1bae2e002c05 -->

> **[Figura, página 140, descrita em texto a partir da imagem]**
>
> Tela: Definição de alíquota inicial de ISSQN
>
> Janela:
> - `Item da LC 116 selecionado`: "01 - Serviços de Informática e congêneres."
> - `Legislação *` (lista).
> - Aviso: "A alteração realizada abaixo será aplicada a todos os serviços existentes sob o grupo selecionado que tenham alíquota vigente na data informada. Para cada um dos serviços afetados, será verificada se a alíquota informada é diferente da atual e também se a data de ínicio de vigência informada é posterior à data de início de vigência da alíquota atual."
> - `Alíquota *` (%), `Início da vigência *`, `Observações`.
>
> Botões: Salvar, Cancelar.

Figura 162 – Tela para definição de nova alíquota e data de vigência para um serviço

140


<!-- página 141 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5.2.4.2. Alteração Dedução/Redução

É possível fazer alterações nas deduções/reduções na janela mostrada a partir do botão

.

<!-- figura 4893b0d8b7b6 -->

> **[Figura, página 141, descrita em texto a partir da imagem]**
>
> Tela: Parametrização de Serviços após atualizar alíquota
>
> Mensagem: "A atualização da alíquota foi registrada com sucesso". Árvore com o item 01 expandido: 01.01 Análise e desenvolvimento de sistemas > 01.01.01 > 01.01.01.100 "Analise e desenvolvimento de sistemas municipais" e 01.01.01.200 "Analise de desenvolvimento de sistemas em inteligência artificial"; 01.02 Programação; 01.03 Processamento, armazenamento ou hospedagem de dados; 01.04 Elaboração de programas de computadores; 01.05 Licenciamento ou cessão de uso de programas; 01.06 Assessoria e consultoria em informática; 01.07 Suporte técnico; 01.08 Planejamento, confecção, manutenção e atualização de páginas eletrônicas; 01.09 Disponibilização, sem cessão definitiva, de conteúdos de áudio, vídeo, imagem e texto pela internet (Lei nº 12.485/2011, ICMS); depois itens 02 a 10.
>
> "Grupo selecionado": Código 01, Item da LC 116, incidência Sim. Estatísticas: Total serviços 20; ativos 20; Maior alíquota 3,00%; Menor alíquota 3,00%. Ações: Alterar Alíquota, **Definir Dedução/Redução** (destacado).

Figura 163 – Tela para parametrização de serviços

<!-- figura adbf1907c458 -->

> **[Figura, página 141, descrita em texto a partir da imagem]**
>
> Tela: Alterar situação de tipo de redução da base de cálculo do ISSQN
>
> Janela. Aviso: "A alteração realizada abaixo será aplicada a todos os serviços vigentes sob o grupo selecionado. Para cada um dos serviços afetados, será verificada se a situação informada é diferente da situação atual e também se a data de ínicio de vigência informada é posterior à data de início de vigência da situação atual." Campos: `Grupo de serviços selecionado` "01 - Serviços de Informática e congêneres."; `Tipo *`; `Nova situação *`; `Início vigência *`; `Legislação *`; `Observações`. Botões: Salvar, Cancelar.

Figura 164– Tela para alterar situação de tipo de redução de base de cálculo do ISSQN.

141


<!-- página 142 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5.2.5. Alteração Regime Especial de Tributação

<!-- figura 2fb146a82a53 -->

> **[Figura, página 142, descrita em texto a partir da imagem]**
>
> Tela: Menu Parametrização, Informações do Convênio
>
> Menu "Parametrização": Benefícios Municipais, Dados do Município, Decisões Administrativas/Judiciais, Eventos de NFS-e (com submenu), **Informações do Convênio** (destacado por caixa preta), Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, Retenções do ISSQN.

Figura 165 – Menu Regimes Especiais de Tributação

É possível editar a configuração dos campos envolvidos do Regime Especial de Tributação clicando

em conforme figura abaixo:

<!-- figura 73ee1bfbb0fd -->

> **[Figura, página 142, descrita em texto a partir da imagem]**
>
> Tela: Regimes Especiais de Tributação
>
> Município: Londrina/PR.
>
> | Nome | Configuração atual | Início de Vigência | Final de Vigência |
> |---|---|---|---|
> | Ato Cooperado | - | - | - |
> | Estimativa | - | - | - |
> | Microempresa Municipal | - | - | |
> | Notário ou Registrador | Não admitido pelo município | 27/01/2026 | |
> | Profissional Autônomo | Não admitido pelo município | 27/01/2026 | |
> | Sociedade de Profissionais | - | - | - |
> | Outros | Não admitido pelo município | 01/01/2026 | - |
>
> (Células vazias estão encobertas pelo menu.) Menu da linha "Notário ou Registrador": Alterar Configuração, Lista de Atribuições, Histórico.

Figura 166 –Regimes Especiais de Tributação

142


<!-- página 143 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Preencher os campos da janela abaixo e clicar em .

<!-- figura a4cf8d24b1a1 -->

> **[Figura, página 143, descrita em texto a partir da imagem]**
>
> Tela: Configuração de Regime Especial de Tributação - Ato Cooperado
>
> - Configuração: aviso "Selecione uma das duas opções disponíveis (diferentes da configuração atual) para atualização do Regime Especial de Tributação". "Selecione abaixo a opção mais adequada: *": "Não admitido pelo município" (desabilitada); "Informado na DPS pelo Emitente - Sem verificação"; "Atribuído para contribuinte(s) específico(s)".
> - Período de vigência: aviso "Informe abaixo a data de início de vigência desta configuração de Regime Especial de Tributação."; `Início da vigência *`.
> - Legislação vinculada: `Legislação *`.
>
> Botões: Salvar, Cancelar.

Figura 167 –Configuração de Regimes Especiais de Tributação – Ato Cooperado

5.2.6. Editar Retenções do ISSQN

No menu Retenção do ISSQN é possível cadastrar exceções às regras de retenção e adicionar

novas regras conforme demonstrado a seguir:

<!-- figura cad11c5cf8b1 -->

> **[Figura, página 143, descrita em texto a partir da imagem]**
>
> Tela: menu Parametrização do Painel Administrativo Municipal
>
> Itens: Benefícios Municipais; Dados do Município; Decisões Administrativas/Judiciais; Eventos de NFS-e; Informações do Convênio; Legislação para o ISSQN; Lista de Serviços; Regimes Especiais de Tributação; `Retenção do ISSQN` (destacado), com submenu: Exceções às Regras de Retenção; Regras de Retenção.

Figura 168 – Menu Retenções do ISSQN

143


<!-- página 144 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura fd97e2be15ec -->

> **[Figura, página 144, descrita em texto a partir da imagem]**
>
> Tela: menu Parametrização do Painel Administrativo Municipal
>
> Itens: Benefícios Municipais; Dados do Município; Decisões Administrativas/Judiciais; Eventos de NFS-e; Informações do Convênio; Legislação para o ISSQN; Lista de Serviços; Regimes Especiais de Tributação; `Retenção do ISSQN` (destacado), com submenu: Exceções às Regras de Retenção; Regras de Retenção.

<!-- figura dad8f5445757 -->

> **[Figura, página 144, descrita em texto a partir da imagem]**
>
> Tela: Exceções às Retenções do ISSQN
>
> Caminho Parametrização :: Retenção do ISSQN :: Exceções às Regras de Retenção do ISSQN (Londrina/PR). Botão **Regras de Exceções** (destacado), Reiniciar lista, pesquisa; "Não há nenhuma retenção municipal registrada no momento".

<!-- figura 54c4159a8dfd -->

> **[Figura, página 144, descrita em texto a partir da imagem]**
>
> Tela: Exceção às Retenções do ISSQN - Cadastro
>
> Campos: Identificação `Descrição *` (0 / 250); `Legislação *` (lista); Vigência `Início da vigência *`.

144


<!-- página 145 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 9f03d6576f53 -->

> **[Figura, página 145, descrita em texto a partir da imagem]**
>
> Tela: Exceção de retenção, configuração e vínculos
>
> - Configuração: "Selecione quanto ao perfil da aplicação desta regra de não sujeição a regra de Retenção Municipal *": Prestador, Tomador, Intermediario (desmarcados).
> - Serviços vinculados: Incluir, Reiniciar lista, pesquisa; "Não há nenhum serviço vinculado a esta exceção à regra de retenção".
> - Contribuintes vinculados: Incluir, Importar, Reiniciar lista, pesquisa; "Não há nenhum contribuinte vinculado a esta exceção à regra de retenção".
>
> Botões: Salvar, Cancelar.

Figura 169 – Exceções às Retenções do ISSQN

Em relação ao cadastro de exceções às retenções do ISSQN, deve-se informar o perfil de aplicação da regra

de não sujeição conforme a tela abaixo, podendo escolher todos os perfis:

<!-- figura 57ffc8cbb5eb -->

> **[Figura, página 145, descrita em texto a partir da imagem]**
>
> Tela: Perfil de aplicação da exceção
>
> "Selecione quanto ao perfil da aplicação desta regra de não sujeição a regra de Retenção Municipal *": Prestador, Tomador e Intermediario, os três marcados.

Após, deve-se informar os serviços e contribuintes vinculados clicando no botão :

145


<!-- página 146 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 5fb104e9090a -->

> **[Figura, página 146, descrita em texto a partir da imagem]**
>
> Tela: Seleção de Serviços Municipais (exceção de retenção)
>
> Aviso: "Selecione na lista abaixo todos os serviços que devem ser vinculados à esta exceção para regras de retenção municipal." Árvore com caixas: Todos os Serviços; 01 - Serviços de Informática e congêneres; 02 - Pesquisas e desenvolvimento de qualquer natureza; 03 - Locação, cessão de direito de uso e congêneres; 04 - Saúde, assistência médica; 05 - Medicina e assistência veterinária; 06 - Cuidados pessoais, estética, atividades físicas; 07 - Engenharia, arquitetura, geologia, urbanismo, construção civil, manutenção, limpeza, meio ambiente, saneamento; 08 - Educação, ensino, instrução, treinamento; 09 - Hospedagem, turismo, viagens; 10 - Intermediação; 11 - Guarda, estacionamento, armazenamento, vigilância; 12 - Diversões, lazer, entretenimento; 13 - Fonografia, fotografia, cinematografia e reprografia; 14 - Bens de terceiros. Botões: Confirmar, Cancelar.

Tela de seleção de serviços vinculados à exceção de retenção.

<!-- figura 6582ee975ba0 -->

> **[Figura, página 146, descrita em texto a partir da imagem]**
>
> Tela: Vincular responsável tributário à exceção para regra de retenção selecionada
>
> Aviso: "Informe uma inscrição(CPF/CNPJ) abaixo para consulta na base da RFB." Campos: `CPF/CNPJ *` (lupa), `Nome/Razão Social`. Botões: Confirmar, Cancelar.

Tela para vincular contribuinte a exceção de retenção.

146


<!-- página 147 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 261b46f1e9fb -->

> **[Figura, página 147, descrita em texto a partir da imagem]**
>
> Tela: Retenções do ISSQN sem retenção municipal
>
> Caminho Parametrização :: Retenções do ISSQN. Painel "LC 116/03 - ART 6º" (texto do artigo), "Situação atual: DESABILITADO", botão Detalhes/Edição; botão Nova Retenção, pesquisa; "Não há nenhuma retenção municipal registrada no momento".

Figura 170 – Configuração de Retenções do ISSQN.

Inclusão de Regras de Retenção:

Para incluir novas regras de retenção, deve-se acessar o menu clicando em Regras de Retenção:

<!-- figura a0320ad79eee -->

> **[Figura, página 147, descrita em texto a partir da imagem]**
>
> Tela: Menu Parametrização, Regras de Retenção
>
> Menu "Parametrização": Benefícios Municipais, Dados do Município, Decisões Administrativas/Judiciais, Eventos de NFS-e, Informações do Convênio, Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, **Retenção do ISSQN** (destacado) com submenu: Exceções às Regras de Retenção e **Regras de Retenção** (destacado).

147


<!-- página 148 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 5563839525cf -->

> **[Figura, página 148, descrita em texto a partir da imagem]**
>
> Tela: NFS-e Painel Municipal, cadastro de Regra de Retenção Municipal do ISSQN
>
> Trilha: Home :: Parametrização :: Retenção do ISSQN :: Regras de Retenção :: Retenção Municipal. Município: Londrina/PR. Título: "Regra de Retenção Municipal do ISSQN - Cadastro". Menu de ícones no topo.
>
> - IDENTIFICAÇÃO: "Descrição" * (ajuda), "Total de caracteres: 0 / 250"
> - LEGISLAÇÃO: "Legislação" * (ajuda), lista (Selecione...)
> - VIGÊNCIA: "Início da vigência" * (data com calendário)

<!-- figura 84aa424580ef -->

> **[Figura, página 148, descrita em texto a partir da imagem]**
>
> Tela: Regra de retenção, responsáveis e vínculos
>
> - Responsáveis tributários: "Selecione o(s) responsável(eis) pela retenção do ISSQN pessoas jurídicas (CNPJ) *": Tomador, Intermediario.
> - Serviços vinculados: Incluir, Reiniciar lista, pesquisa; "Não há nenhum serviço vinculado a esta retenção".
> - Contribuintes vinculados: Incluir, Importar, Reiniciar lista, pesquisa; "Não há nenhum contribuinte vinculado a esta retenção".

<!-- figura 1aefa1128db0 -->

> **[Figura, página 148, descrita em texto a partir da imagem]**
>
> Tela: Regra de retenção, pessoas físicas e restrições
>
> **Contribuintes pessoas físicas (CPF)**
> - [ ] Aplicar esta regra em relação a todas pessoas físicas (CPF), que sejam tomador(es)/intermediário(s).
>
> **Restrições à regra de retenção municipal do ISSQN**
>
> Em relação aos contribuintes (Prestadores de Serviço), o sistema deve:
> - [ ] Não aplicar esta regra de retenção em relação a prestadores não optantes pelo Simples Nacional localizados no município na data de competência da emissão da NFS-e.
> - [ ] Não aplicar esta regra de retenção em relação a prestadores ME/EPP optante(s) do Simples Nacional localizados no município na data de competência da emissão da NFS-e.
>
> Em relação aos responsáveis tributários (Tomador e Intermediário do Serviço), o sistema deve:
> - [ ] Não aplicar esta regra de retenção em relação a tomador(es)/intermediário(s) ME/EPP optante(s) do Simples Nacional localizados no Município na data de competência da emissão da NFS-e.
> - [ ] Não aplicar esta regra de retenção em relação a tomador(es)/intermediário(s) localizado(s) em outro Município na data de competência da emissão da NFS-e.
>
> Campo "Não aplicar esta regra de retenção para NFS-e com valor do serviço inferior a:" (R$). Botões: Salvar, Cancelar.

148


<!-- página 149 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Em relação as opções de restrições a regra de retenção, é importante destacar que marcando a opção não aplicar esta regra na tela abaixo, a retenção vai ser exigida apenas se o prestador ou tomador/intermediário estiver localizado em outro município:

<!-- figura 5cf25f4d85ab -->

> **[Figura, página 149, descrita em texto a partir da imagem]**
>
> Tela: Restrições à regra de retenção, com dica
>
> Mesmas opções do bloco "Restrições à regra de retenção municipal do ISSQN":
>
> Prestadores de Serviço:
> - [ ] Não aplicar esta regra de retenção em relação a prestadores não optantes pelo Simples Nacional localizados no município na data de competência da emissão da NFS-e.
> - [ ] Não aplicar esta regra de retenção em relação a prestadores ME/EPP optante(s) do Simples Nacional localizados no município na data de competência da emissão da NFS-e.
>
> Tomador e Intermediário:
> - [ ] Não aplicar esta regra de retenção em relação a tomador(es)/intermediário(s) ME/EPP optante(s) do Simples Nacional localizados no Município na data de competência da emissão da NFS-e.
> - [ ] Não aplicar esta regra de retenção em relação a tomador(es)/intermediário(s) localizado(s) em outro Município na data de competência da emissão da NFS-e.
>
> Campo R$: "Não aplicar esta regra de retenção para NFS-e com valor do serviço inferior a".
>
> Dica apontada por seta, no ícone de ajuda da primeira opção: "A retenção vai ser exigida apenas se o(s) prestador(s) não optante(s) do Simples Nacional estiver(em) localizado(s) em outro Município".

Edição de Benefícios Municipais

<!-- figura ed4d6becfcf0 -->

> **[Figura, página 149, descrita em texto a partir da imagem]**
>
> Tela: Menu Parametrização, Informações do Convênio
>
> Menu "Parametrização": Benefícios Municipais, Dados do Município, Decisões Administrativas/Judiciais, Eventos de NFS-e (com submenu), **Informações do Convênio** (destacado por caixa preta), Legislação para o ISSQN, Lista de Serviços, Regimes Especiais de Tributação, Retenções do ISSQN.

Figura 171 – Menu Benefícios Municipais

Nesta funcionalidade é possível alterar a legislação, encerrar a vigência do benefício a partir de uma

data, incluir serviço e incluir contribuintes a serem beneficiados em algum benefício fiscal. Deve-se clicar, no

menu principal, em Benefícios Fiscais, conforme figura abaixo.

Então, clicar no final da linha do benefício que se quer editar.

149


<!-- página 150 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 9f1c8fb8a01e -->

> **[Figura, página 150, descrita em texto a partir da imagem]**
>
> Tela: Benefícios Municipais (lista)
>
> Caminho Parametrização :: Benefícios Municipais. Botão Novo Benefício, atualizar, pesquisa. O lápis (Editar) da primeira linha está destacado por caixa preta.
>
> | Identificador | Descrição | Tipo | Início vigência | Fim vigência |
> |---|---|---|---|---|
> | 14001590200004 | Alíquota diferenciada de 2% para (dado de exemplo) para qualquer serviço a partir de 02/11/2023 | Alíquota diferenciada | 11/03/2025 | - |
> | 14001590200003 | Redução de BC por valor monetário para (dado de exemplo) para qualquer serviço do Item 04 a partir de 16/10/2023 | Redução da BC (R$) | 11/03/2025 | - |
> | 14001590200002 | Redução de 50% da BC para (dado de exemplo) para qualquer serviço do Item 03 a partir de 01/11/2023 | Redução da BC (%) | 11/03/2025 | - |
> | 14001590200001 | Isenção para (dado de exemplo) para todos os serviços do SubItem 07.02 a partir de 01/11/2023 | Isenção do ISSQN | 11/03/2025 | - |

Figura 172 – Tela com os Benefícios Municipais cadastrados

É possível alterar a legislação, encerrar a vigência do benefício a partir de uma data, incluir serviço e

incluir contribuintes a serem beneficiados.

150


<!-- página 151 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 7f8a154b8990 -->

> **[Figura, página 151, descrita em texto a partir da imagem]**
>
> Tela: Benefícios Municipais - Edição
>
> - Identificação: `Identificador` 14001590200004; `Descrição *` "Alíquota diferenciada de 2% para (dado de exemplo) para qualquer serviço a partir de 02/11/2023" (96 / 250).
> - Legislação vinculada: "Decreto 1/2022 - Decreto municipal para implantação da NFS-e"; botões Alterar a legislação vinculada e Histórico de legislação vinculada.
> - Vigência: `Início da vigência *` 11/03/2025; botão Encerrar vigência do Benefício.
> - Configuração: `Tipo de Benefício *` Alíquota diferenciada (marcado; demais: Isenção de ISSQN, Redução da Base de Cálculo); `Alíquota *` 2,00 %.
> - Serviços vinculados ao benefício (botão Incluir Serviço, pesquisa), todos com início 11/03/2025 e fim "-":
>   - 06.01.01.000 - Barbearia, cabeleireiros, manicuros, pedicuros e congêneres.
>   - 06.02.01.000 - Esteticistas, tratamento de pele, depilação e congêneres.
>   - 07.02.01.000 - Execução, por administração, de obras de construção civil, hidráulica ou elétrica e de outras obras semelhantes, inclusive sondagem, perfuração de poços, escavação, drenagem e i...
>   - 07.02.02.000 - Execução, por empreitada ou subempreitada, de obras de construção civil, hidráulica ou elétrica e de outras obras semelhantes, inclusive sondagem, perfuração de poços, escavaç...
>   - 07.05.01.000 - Reparação, conservação e reforma de edifícios e congêneres (exceto o fornecimento de mercadorias produzidas pelo prestador dos serviços, fora do local da prestação dos serviç...
>   - 07.05.02.000 - Reparação, conservação e reforma de estradas, pontes, portos e congêneres (exceto o fornecimento de mercadorias produzidas pelo prestador dos serviços, fora do local da prest...
> - Contribuintes beneficiários: "possui algum contribuinte beneficiário específico?" Sim; "restrito para os prestadores estabelecidos no município de Bonfim/RR?" Sim. Botões Incluir, Importar. Tabela (CPF/CNPJ, Nome/Razão Social, Início, Fim): (dado de exemplo), (dado de exemplo), 11/03/2025, -.
>
> Botão: Voltar.

Figura 173 – Benefícios Municipais - edição

5.2.7. Eventos – Cancelamento de NFS-e

A ATM pode alterar a parametrização inicial feita no sistema que envolve todas as situações em que aceitará um pedido de cancelamento da NFS-e Nacional. Caso o pedido esteja de acordo com essa parametrização, a nota poderá ser cancelada de forma automatizada, via sistema. Para mais detalhes

verificar no item 3.4.1 deste Manual.

5.2.8. Eventos – Substituição de NFS-e

Assim como nas configurações sobre cancelamento, a ATM deverá indicar as situações que aceitará a substituição da NFS-e Nacional.

151


<!-- página 152 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

A substituição de nota ocorre com a ação de substituição de NFS-e pelo envio de nova DPS indicando

uma chave de acesso de NFS-e já existente no sistema. Ao receber uma DPS contendo uma chave de acesso

a ser substituída, o sistema cancela a NFS-e existente e gera uma nota substituta, vinculando os documentos

envolvidos (notas substituída e substituta). Para mais detalhes verificar no item 3.4.2 deste Manual.

5.3. Verificar Pendências

<!-- figura 6f6951a211a0 -->

> **[Figura, página 152, descrita em texto a partir da imagem]**
>
> Tela: Barra de ícones, Análise de cancelamentos destacada
>
> Ícones de menu do Painel Municipal; o ícone de exclamação em hexágono está destacado por caixa preta.

Em situações não admitidas pela ATM para o cancelamento automático da NFS-e Nacional (de acordo

com o item 15 deste manual), os contribuintes podem solicitar a análise fiscal.

Esta funcionalidade exibe para o gestor municipal uma lista de Eventos de Solicitação de

Cancelamento de NFS-e por Análise Fiscal emitidos por seus contribuintes que precisam ser analisados para

que o fisco possa deferir ou indeferir o cancelamento de NFS-e solicitado.

Por exemplo, não há possibilidade de o fisco realizar os dois eventos para a mesma solicitação de

cancelamento de uma NFS-e.

A ação de deferir ou indeferir as solicitações gera, respectivamente, os eventos de Cancelamento de

NFS-e Deferido por Análise Fiscal e o Cancelamento de NFS-e Indeferido por Análise Fiscal. Estas ações de

deferimento ou indeferimento geram os respectivos arquivos XML, conforme leiaute definido no anexo II, que

serão processados, armazenados e vinculas à NFS-e correspondente.

Esta solicitação fica disponível para a ATM através do Painel Administrativo Municipal, no ícone

<!-- figura 99f1b2ab7996 -->

> **[Figura, página 152, descrita em texto a partir da imagem]**
>
> Tela: Análise de cancelamentos
>
> Atualizar; "Pesquisar por inscrição (apenas números) ou chave de acesso". Colunas: Data (ordenável), CPF/CNPJ, Chave de acesso.
>
> | Data | CPF/CNPJ | Chave de acesso |
> |---|---|---|
> | 30/03/20 16:18 | (dado de exemplo) | (dado de exemplo) |
> | 18/03/20 15:16 | (dado de exemplo) | (dado de exemplo) |
> | 18/03/20 11:51 | (dado de exemplo) | (dado de exemplo) |

Figura 174 - Lista de pendências de análise fiscal.

Aparecerão na tela todas as solicitações de cancelamento pendentes de análise pela ATM.

Para analisar uma solicitação, a ATM deverá acessar o ícone na mesma linha da solicitação.

152


<!-- página 153 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Serão então exibidas três opções:

<!-- figura 250880ef4e23 -->

> **[Figura, página 153, descrita em texto a partir da imagem]**
>
> Tela: Menu de ações da análise de cancelamento
>
> Opções: Visualizar NFS-e; Deferir solicitação; Indeferir solicitação.

Figura 175 - Opções para análise da pendência pela ATM

• Visualizar NFS-e: nesta opção, a ATM terá acesso a todas as informações da NFS-e a ser analisada,

bem como o motivo alegado pelo contribuinte para a solicitação do cancelamento do documento

fiscal;

<!-- figura 9afafe01951d -->

> **[Figura, página 153, descrita em texto a partir da imagem]**
>
> Tela: Visualização de NFS-e substituta
>
> Botões de ícone: pesquisar, XML, PDF.
> - Identificação da NFS-e: `Chave de acesso` (dado de exemplo); `Data de geração` 24/03/2020 às 12:07:10-03:00; `Versão` 1.00; `Chave de acesso da NFS-e substituída` (dado de exemplo); `Motivo da substituição` 9 - Outros; `Descrição do motivo da substituição` "erro no valor do serviço prestado".
> - Identificação do DPS: `Número` 19; `Série` 900; `Data de emissão` 24/03/2020 às 12:07:09-03:00; `Versão` 1.00.

Figura 176 - Tela de visualização de algumas informações da NFS-e a ser analisada

Nesta opção do menu, a ATM poderá apenas visualizar, realizar o download do xml e do DANFS-e, mas

não poderá deferir/indeferir a solicitação. Para isso, deve retornar à página de pendências e selecionar o item

do menu que desejar: “Deferir solicitação” ou “Indeferir solicitação”.

● Deferir solicitação: ao selecionar essa opção, uma nova tela será exibida e algumas informações básicas

da NFS-e poderão ser exibidas através da opção “Exibir detalhes da NFS-e”, para que sejam reduzidas as

possibilidades de erro por parte da ATM.

153


<!-- página 154 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 68a408b3fed0 -->

> **[Figura, página 154, descrita em texto a partir da imagem]**
>
> Tela: Deferimento de solicitação de cancelamento de NFS-e
>
> Janela. `Chave de acesso da NFS-e` (tarja preta); link "Ocultar detalhes da NFS-e"; `Nº DPS` 19; `Série DPS` 900; `Nº NFS-e` 15; `Data da geração` 24/03/2020; `Valor do Serviço` R$ 50000,00; `Município gerador` Divinópolis/MG; `Emitido para` (tarja preta); `Serviço prestado` "12.13.01 - Produção, mediante ou sem encomenda prévia, de eventos, espetáculos, entrevistas, shows, ballet, danças, desfiles, bailes, teatros, óperas, concertos, recitais, festivais e congêneres".

Figura 177 - As informações básicas são exibidas na tela para conferência

Para que haja o deferimento da solicitação, a ATM poderá inserir em campo próprio (caso exista) o número

do processo administrativo municipal vinculado à solicitação de cancelamento da NFS-e.

Os demais campos são de preenchimento obrigatório pela ATM e deverão demonstrar os motivos pelos

quais a ATM decidiu por acatar o pedido do contribuinte.

<!-- figura 60cd781f9d29 -->

> **[Figura, página 154, descrita em texto a partir da imagem]**
>
> Tela: Deferimento, processo e justificativa
>
> `Número do Processo` 1092020123; `MotivoDeferimento *` "Cancelamento Extemporâneo Deferido"; `Justificativa *` "Contribuinte apresentou provas a respeito do erro cometido." Botões: Confirmar deferimento, Fechar.

Figura 178 - Informações a serem inseridas sobre o deferimento do cancelamento

Uma vez inseridas todas as informações, a ATM deverá confirmar o deferimento da solicitação.

154


<!-- página 155 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Será então exibida uma mensagem de confirmação do deferimento.

● Indeferir solicitação: ao selecionar esta opção, assim como ocorre para o deferimento, uma nova

tela será exibida e algumas informações básicas da NFS-e poderão ser exibidas através da opção

“Exibir detalhes da NFS-e”, para que sejam reduzidas as possibilidades de erro por parte da ATM.

<!-- figura 570f6ea4e840 -->

> **[Figura, página 155, descrita em texto a partir da imagem]**
>
> Tela: Indeferimento de solicitação de cancelamento de NFS-e (topo)
>
> Janela. `Chave de acesso da NFS-e` (dado de exemplo); link "Exibir detalhes da NFS-e".

Figura 179 - Possibilidade de exibição de informações básicas da NFSe para conferência antes do

indeferimento da solicitação.

<!-- figura b4641a93b63b -->

> **[Figura, página 155, descrita em texto a partir da imagem]**
>
> Tela: Indeferimento de solicitação de cancelamento de NFS-e
>
> Janela. `Chave de acesso da NFS-e` (dado de exemplo); link "Exibir detalhes da NFS-e"; `Número do Processo`; `Tipo do indeferimento *` (lista "Selecione..."); `Justificativa *`. Botões: Confirmar indeferimento, Fechar.

Figura 180 - Campos a serem preenchidos para o indeferimento da solicitação de cancelamento.

Para o indeferimento da solicitação, a ATM poderá inserir em campo próprio (caso exista) o número do

processo administrativo municipal vinculado à solicitação de cancelamento da NFS-e.

No campo “Tipo do indeferimento” a ATM deverá selecionar entre “Cancelamento extemporâneo

indeferido” e “Cancelamento extemporâneo indeferido sem análise de mérito”.

Em seguida, a justificativa para o indeferimento deverá ser incluída em campo próprio, para que o

155


<!-- página 156 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

contribuinte saiba as razões que levaram ao não cancelamento do documento fiscal.

Será então exibida uma mensagem de confirmação do indeferimento.

5.4. Consulta NFS-e

<!-- figura 19759ca11e24 -->

> **[Figura, página 156, descrita em texto a partir da imagem]**
>
> Tela: Barra de ícones, Consulta de notas destacada
>
> Ícones de menu; o ícone de documento com lupa está destacado por caixa preta.

A ATM poderá consultar as notas emitidas na sua jurisdição. Para isso deve acessar o ícone do

menu principal.

Poderão ser consultadas as NFS-e emitidas pelos contribuintes cadastrados no município em questão

e aqueles em que o município consta como município de incidência do ISSQN.

De maneira geral, a consulta às NFS-e pode acontecer de duas formas: especificamente, através da

chave da NFS-e ou por filtros de pesquisa mais gerais.

<!-- figura ee4b39ea1486 -->

> **[Figura, página 156, descrita em texto a partir da imagem]**
>
> Tela: Consultar Notas
>
> "Pesquisa por Chave de Acesso". Filtros de pesquisa: `CPF/CNPJ`, `Pesquisar por`, `Situação da NFS-e`, `Inscrição municipal`, "mais filtros", botões Filtrar e Reiniciar. Colunas: Emissão, Emitente (dado de exemplo), Valor (R$), Situação (ícone), menu. Linhas de 22/05/2020 a 30/06/2020 com valores como 2.000,00, 100,00, 250,00, 3.500,00.

Figura 181 - Página de consulta das NFS-e emitidas na jurisdição municipal

Para pesquisar uma NFS-e específica, a sua chave de acesso poderá ser inserida no campo específico

no início da página e em seguida o botão deverá der selecionado. A página com as informações da NFS-

e será exibida, dando a possibilidade de fazer o download do xml ou do DANFS-e ou realizar uma nova

pesquisa através dos ícones disponíveis no canto superior esquerdo da página.

156


<!-- página 157 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Caso deseje, a ATM poderá pesquisar as NFS-e emitidas utilizando outros critérios, tendo a

possibilidade de realizar uma análise mais gerencial dos documentos fiscais emitidos na sua jurisdição. Para

isso deverá utilizar os filtros disponíveis no canto esquerdo da página de consulta e em seguida selecionar o

botão “Filtrar”. As NFS-e que atenderem aos critérios selecionados serão exibidas na página.

Os parâmetros de filtros da consulta são os demonstrados na tela abaixo. Pode-se usar cada um dos filtros

individualmente ou associados.

<!-- figura aaa221b4fe3a -->

> **[Figura, página 157, descrita em texto a partir da imagem]**
>
> Tela: Consultar Notas filtrando substituídas
>
> Filtros: `Pesquisar por` = Prestador; `Situação da NFS-e` = Substituída; `CPF/CNPJ` e `Inscrição municipal` vazios; "mais filtros"; Filtrar, Reiniciar.
>
> | Emissão | Emitente | Valor (R$) |
> |---|---|---|
> | 24/03/2020 | (dado de exemplo) | 500.000,00 |
> | 17/03/2020 | (dado de exemplo) | 350,00 |
> | 17/03/2020 | (dado de exemplo) | 500,00 |

Figura 182 - Exemplo de filtros aplicados para a exibição de NFS-e emitidas por prestadores de serviço e que

foram substituídas.

No exemplo abaixo, a ATM deseja saber a lista de NFS-e emitidas por prestadores de serviço que

foram substituídas. No canto direito de cada linha de pesquisa exibida, são disponibilizadas as seguintes

opções: visualizar a NFS-e, cancelar por ofício, realizar o download do xml ou do DANFS-e para cada uma das

NFS-e emitidas.

<!-- figura 205ddfb486b7 -->

> **[Figura, página 157, descrita em texto a partir da imagem]**
>
> Tela: Consultar Notas, menu de ações da nota
>
> Lista de notas de 19/03/2025 (valores 0,95; emitentes apagados), com os mesmos filtros. Menu da linha: Visualizar NFS-e, Cancelar por Ofício, Download XML, Download DANFS-e.

Figura 183 – Tela inicial de consulta das NFS-e.

157


<!-- página 158 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 561600ea0ace -->

> **[Figura, página 158, descrita em texto a partir da imagem]**
>
> Tela: Menu de ações da NFS-e
>
> Opções: Visualizar NFS-e; Cancelar por Ofício; Download XML; Download DANFS-e.

'

Figura 184 - Opções disponibilizadas na consulta das NFS-e.

O botão disponível abaixo dos filtros de pesquisa limpa todos os filtros de pesquisa e

redireciona o sistema para a página inicial de consulta da NFS-e.

5.4.1. Visualizar NFS-e e Eventos Vinculados

Permite visualizar as informações da NFS-e além da opção de download da mesma nos formatos

HTML (Transformação do XML com XSLT), XML e PDF. A visualização retorna, além das informações da NFS-

e, também, os eventos vinculados à NFS-e. Estes últimos, os eventos, estão disponíveis somente no formato

HTML (Transformação do XML com XSLT).

<!-- figura 1eef0162fc07 -->

> **[Figura, página 158, descrita em texto a partir da imagem]**
>
> Tela: Consultar Notas, opção Visualizar NFS-e
>
> Lista de notas de 19/03/2025 com o menu aberto e **Visualizar NFS-e** destacado por caixa preta.

Figura 185 – Tela Consultar Notas.

158


<!-- página 159 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 2bd892dda656 -->

> **[Figura, página 159, descrita em texto a partir da imagem]**
>
> Tela: Visualização da NFS-e, aba NFS-e
>
> Botões de ícone: pesquisar, XML, PDF.
> - Identificação da NFS-e: `Chave de acesso` (dado de exemplo); `Data de geração` 19/03/2025 às 18:21:14-03:00; `Versão` 1.00.
> - Identificação do DPS: `Número` 77; `Série` 707; `Data de emissão` 19/03/2025 às 18:21:12-03:00; `Versão` 1.00.
> - Abas: **NFS-e**, Pessoas, Serviço, Outros Tributos.
> - Emitente: `Razão Social`, `CNPJ`, `Inscrição Municipal` (apagados); `Situação Perante o Simples Nacional` Não Optante; `Regime Especial de Tributação` Nenhum; `Endereço do Estabelecimento/Domicílio` (dado de exemplo).
> - Tributação Municipal: `Tributação do ISSQN` 1 - Operação Tributável; `País Resultado da Prestação de Serviço` -; `Município de Incidência` (vazio); `Tipo de Imunidade` -; `Suspensão do ISSQN` -; `Número processo suspensão` -; `Benefício Municipal - BM` -; `Valor do Serviço` R$ 0,95; `Desconto incondicionado` R$ 0,00; `Total Deduções/Reduções` R$ 0,00; `Total Benefício Municipal` R$ 0,00; `Base de Cálculo` R$ 0,95; `Alíquota` 5,00 %; `Valor do ISSQN` R$ 0,05; `Retenção` 1 - Não Retido.
> - Outras Informações: `Versão da Aplicação` SefinNac_Pre_1.3.0; `Ambiente Gerador` 2 - Sefin Nacional NFS-e; `Situação da NFS-e` 100 - NFS-e Gerada.

Figura 186 – Tela com dados sobre uma NFS-e.

Na tela de Visualização da NFS-e existem 3 opções (Pesquisar, Download xml

da NFS-e e Download PDF da DANFS-e)

a) Pesquisar:

Ao clicar no ícone “pesquisar”, o sistema retorna à página anterior para realizar uma nova pesquisa.

<!-- figura 7d4393c25832 -->

> **[Figura, página 159, descrita em texto a partir da imagem]**
>
> Tela: Visualização da NFS-e, botão Pesquisar
>
> Topo da visualização com a dica "Pesquisar" no primeiro botão. Identificação da NFS-e (chave: dado de exemplo; geração 19/03/2025 às 18:21:14-03:00; versão 1.00) e do DPS (número 77, série 707, emissão 19/03/2025 às 18:21:12-03:00, versão 1.00); abas NFS-e, Pessoas, Serviço, Outros Tributos.

Figura 187 – Opção pesquisar.

159


<!-- página 160 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

b) Download XML:

Ao clicar no ícone “Download XML”, o sistema fará o download da NFS-e no computador do

usuário.

<!-- figura c92effdca8aa -->

> **[Figura, página 160, descrita em texto a partir da imagem]**
>
> Tela: Visualização da NFS-e, botão Download XML
>
> Mesma tela com a dica "Download XML" no segundo botão. Identificação da NFS-e (chave: dado de exemplo; 19/03/2025 às 18:21:14-03:00; versão 1.00) e do DPS (número 77, série 707, 19/03/2025 às 18:21:12-03:00, versão 1.00).

Figura 188 – Opção Download XML.

Ou:

Pode ser acessado diretamente na tela “Consultar Notas”.

<!-- figura c4a848be73a7 -->

> **[Figura, página 160, descrita em texto a partir da imagem]**
>
> Tela: Consultar Notas, opção Download XML
>
> Lista de notas de 19/03/2025 (valor 0,95) com o menu aberto e **Download XML** destacado por caixa preta.

Figura 189 – Consultar Notas com opção Download XML.

c) Download DANFS-e

160


<!-- página 161 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

d) Ao clicar no ícone “Download DANFS-e”, o sistema fará o download da DANFS-e no

computador do usuário.

<!-- figura 96ff4df6735c -->

> **[Figura, página 161, descrita em texto a partir da imagem]**
>
> Tela: Visualização da NFS-e, botão Download DANFS-e
>
> Mesma tela com a dica "Download DANFS-e" no terceiro botão. Identificação da NFS-e (chave: dado de exemplo; 19/03/2025 às 18:21:14-03:00; versão 1.00) e do DPS (número 77, série 707, 19/03/2025 às 18:21:12-03:00, versão 1.00).

Figura 190 – Opção Download DANFS-e.

Ou:

Pode ser acessado diretamente na tela “Consultar Notas”.

<!-- figura 3cad9c219a20 -->

> **[Figura, página 161, descrita em texto a partir da imagem]**
>
> Tela: Consultar Notas, opção Download DANFS-e
>
> Lista de notas (10/04/2025 a 28/03/2025; emitentes: dado de exemplo; valores 0,95 e 1,00) com o menu aberto e **Download DANFS-e** destacado por caixa preta. Filtros laterais iguais aos das demais consultas.

Figura 191 – Consultar Notas com opção Download DANFS-e.

5.4.2. Cancelamento por Ofício

A Administração Tributária Municipal poderá cancelar por ofício qualquer NFS-e que tenha sido

emitida pelo contribuinte daquele município, ou seja, em que o município seja o município emissor daquela

nota. Esta ação será possível através da funcionalidade disponibilizada nas NFS-e que resultarem (que o

161


<!-- página 162 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

município seja o município emissor) da consulta de NFS-e do Painel Administrativo Municipal.

No painel Consultar Notas, ao clicar nos ao final da linha de cada NFS-e da lista, há a opção

“Cancelar de Ofício”.

<!-- figura 365f0c6d4c4b -->

> **[Figura, página 162, descrita em texto a partir da imagem]**
>
> Tela: Consultar Notas, opção Cancelar por Ofício
>
> Lista de notas de 19/03/2025 com o menu aberto e **Cancelar por Ofício** destacado por caixa preta.

Figura 192 – Consultar Notas com opção Cancelar por Ofício.

Ao clicar em “Cancelar por Ofício”, aparecerá a janela de confirmação do cancelamento. Deverá

informar o Número do Processo Administrativo e a Justificativa e então clicar em

.

<!-- figura 9cf8738f75bf -->

> **[Figura, página 162, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, janela "Cancelamento de NFS-e por ofício"
>
> - "Chave de acesso" (desabilitado; dado de exemplo)
> - Link "Exibir detalhes da NFS-e"
> - "Nº Processo Administrativo" *
> - "Justificativa" * (área de texto)
> - Botões: Confirmar cancelamento por ofício; Fechar

Figura 193 – Confirmação do Cancelamento por Ofício.

162


<!-- página 163 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5.5. Gestores Municipais

<!-- figura 59938dd1da30 -->

> **[Figura, página 163, descrita em texto a partir da imagem]**
>
> Tela: Barra de ícones, Gestores Municipais destacado
>
> Ícones de menu; o ícone de crachá está destacado por caixa preta.

O gerenciamento dos perfis de acesso dos Gestores Municipais contempla as funcionalidades para

cadastramento para o acesso ao Painel Administrativo Municipal. Todas as funcionalidades administrativas

para os gestores municipais do município conveniado estão disponíveis no painel municipal. Ao clicar em

gestores Municipais, o painel exibirá uma lista com todos os gestores cadastrados para o Município, com o

Perfil de cada um, a data da atualização e a situação atual (Ativo ou Inativo).

Acessando o botão disponível no menu, a depender do perfil do usuário do sistema, os perfis

dos gestores municipais poderão ser visualizados e alterados.

<!-- figura 8cbc945a00eb -->

> **[Figura, página 163, descrita em texto a partir da imagem]**
>
> Tela: Gestores Municipais (lista)
>
> Botão Novo Gestor, atualizar, "Pesquisar por nome ou CPF (apenas números)". Colunas: CPF, Nome, Perfil, Atualização, situação (ícone), menu. Perfis listados: Auditor, Parametrizador, Principal; atualizações de 16/09/22 a 20/03/25; "Total de 14 registros". CPF e nomes: dado de exemplo. Menu da linha: Editar, Histórico, Inativar.

Figura 194 – Tela Gestores Municipais.

Ao clicar nos 3 pontos no final da linha com os dados do gestor, e possível editar os seus dado, alterar

a situação de ativo para inativo ou vice-versa e verificar o histórico das alterações.

5.5.1. Editar

Ao selecionar a opção “Editar”, é exibida na tela todas as informações sobre o gestor municipal: CPF,

Nome, Tipo (perfil cadastrado), Telefone, e-mail, situação atual e última atualização. Entretanto, apenas os

campos Tipo, Telefone e e-mail poderão ser editados.

163


<!-- página 164 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 152016a4e244 -->

> **[Figura, página 164, descrita em texto a partir da imagem]**
>
> Tela: Menu do gestor, Editar
>
> Opções **Editar** (destacada), Histórico, Inativar.

Figura 195 – Opção “Editar” de um gestor municipal.

<!-- figura 19d3aaad2b8e -->

> **[Figura, página 164, descrita em texto a partir da imagem]**
>
> Tela: Edição de Gestor Municipal
>
> Campos: `CPF`, `Nome` (dado de exemplo, somente leitura); `Tipo de gestor *` Auditor; `E-mail *` (dado de exemplo); `Telefone` (99)99999-9999; `Situação atual` ATIVO; `Última atualização` 20/03/25 10:39. Botões: Salvar, Cancelar, Ver histórico.

Figura 196 - Edição de gestor municipal.

5.5.2. Histórico

Ao clicar em “Histórico”, o sistema exibirá a tela onde é possível ver o histórico das alterações feitas

em cada um dos gestores, como as ativações e as inativações realizadas para o gestor municipal selecionado.

<!-- figura 4c05f1196859 -->

> **[Figura, página 164, descrita em texto a partir da imagem]**
>
> Tela: Menu do gestor, Histórico
>
> Opções Editar, **Histórico** (destacada), Inativar.

Figura 197 – Opção “Histórico” de um gestor municipal.

164


<!-- página 165 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 55ede9b7f5ec -->

> **[Figura, página 165, descrita em texto a partir da imagem]**
>
> Tela: Histórico de Gestores Municipais
>
> Bloco "Gestor Nacional": `CPF`, `Nome` (dado de exemplo). "Linha do tempo": data da atualização 07/06/24 14:45, usuário responsável (dado de exemplo). Alterações: campo CPF (de "" para dado de exemplo); Nome (idem); Email (de "" para dado de exemplo); Telefone (de "" para (31)99999-9999); Perfil (de Nenhum para Auditor); Situação (de "Inativo" para "Ativo"). "Data de inclusão no cadastro de Gestores Nacionais": 07/06/24 14:45. Botões: Gestores Municipais, Editar.

Figura 198 – Tela “Histórico” de um gestor municipal.

5.5.3. Inativar

A opção “Inativar” ao lado dos gestores municipais com o símbolo , tem como consequência

bloquear o acesso do gestor selecionado ao sistema da NFS-e.

Um Gestor Municipal, uma vez cadastrado, não pode ser excluído. Para que ele não

possa mais realizar acesso ao painel municipal, o ATM deve Inativar a situação do

referido gestor.

<!-- figura 214c6b8a442c -->

> **[Figura, página 165, descrita em texto a partir da imagem]**
>
> Tela: Menu do gestor, Inativar
>
> Opções Editar, Histórico, **Inativar** (destacada).

Figura 199 – Opção “Inativar” um gestor municipal.

Ao clicar em “Inativar”, o sistema exibirá uma janela de confirmação para inativação do gestor.

165


<!-- página 166 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 483bdaab5ca9 -->

> **[Figura, página 166, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de inativação de gestor
>
> "Confirmação": "Deseja inativar este Gestor Municipal?" Botões: SIM, NÃO.

Figura 200 – Tela de confirmação para inativar um gestor municipal.

Uma vez confirmada a inativação, a página é atualizada e o gestor selecionado ficará sinalizado com

na frente.

Para ativar um gestor basta selecionar a opção “Ativar” no menu. Será mostrada uma mensagem de

confirmação na tela e se confirmada a alteração, a página será atualizada e o gestor será sinalizado com

.

166


<!-- página 167 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5.6. Cadastro Nacional de Contribuintes (CNC NFS-e)

<!-- figura f258303c1b3e -->

> **[Figura, página 167, descrita em texto a partir da imagem]**
>
> Tela: Barra de ícones, CNC destacado
>
> Ícones de menu; o ícone de quatro quadrados (Cadastro Nacional de Contribuintes) está destacado por caixa preta.

Após a parametrização inicial do Painel, é possível ter a visão geral do município, visualizar e cadastrar

contribuintes locais, realizar consulta nacional e fazer upload de arquivos de cadastro e de autorização de

emissão.

Permite o gerenciamento das pessoas (físicas e jurídicas) que são contribuintes do ISSQN pelo

município conveniado com o Sistema Nacional NFS-e.

A funcionalidade tem opção para Incluir Novo Contribuinte, Pesquisar, Alterar e Excluir as informações

de cada um dos registros do cadastro mantendo seu histórico de atividades no sistema.

Para cada registro encontrado é possível visualizar os detalhes das informações do contribuinte cadastrado

no município em questão, bem como o histórico de alterações destas informações.

5.6.1. Visão Geral

No menu principal, ao clicar no ícone e ir até “visão Geral” o painel exibirá uma página com

alguns dados e estatísticas a respeito dos contribuintes cadastrados, como: Nº de Contribuintes (Pessoas

Físicas e Pessoas Jurídicas), Aptos a emitir NFS-e, Bloqueados p/ emissão, Regimes Especiais de Tributação,

Status para emissão de NFS-e, Últimos cadastramentos e Últimas atualizações.

<!-- figura 11918183e47e -->

> **[Figura, página 167, descrita em texto a partir da imagem]**
>
> Tela: Menu Cadastro Nacional de Contribuintes
>
> Itens: **Visão geral** (destacado), Contribuintes locais, Cadastrar contribuinte local, Consulta nacional, Upload de cadastro, Upload Arquivo Autorização de Emissão.

Figura 201 – Menu Cadastro Nacional de Contribuintes com destaque para Visão Geral

167


<!-- página 168 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 10570be8f7dc -->

> **[Figura, página 168, descrita em texto a partir da imagem]**
>
> Tela: CNC, Visão geral
>
> Indicadores: 121 Nº de contribuintes; 121 aptos a emitir NFS-e; 0 bloqueados p/ emissão; 13 pessoas físicas; 108 pessoas jurídicas. Painéis "Regimes Especiais de Tributação" (vazio), "Status para emissão de NFS-e" (rosca: Habilitados), "Últimos cadastramentos" (Data, Nome/Razão Social; 14/02/2025, 13/02/2025, 23/04/2024, 08/03/2024, 08/03/2024) e um segundo quadro "Últimas [...]" com as mesmas datas. Nomes: dado de exemplo.

Figura 202 – Visão Geral do Cadastro Nacional de Contribuintes

Para a lista dos “Últimos cadastramentos” e “Últimas atualizações” é possível “visualizar” cada uma

delas clicando no ícone que se encontra do lado direito de cada um dos nomes. Então, se abrirá a

tela onde será possível editar algumas informações relativas àquele contribuinte local. Mais detalhes sobre as

informações a serem preenchidas estão no item 3.6. deste guia.

<!-- figura 91ee828ca44f -->

> **[Figura, página 168, descrita em texto a partir da imagem]**
>
> Tela: Editar contribuinte local
>
> - Identificação: `CPF/CNPJ *`, `Nome/Razão Social` (somente leitura, apagados); `Inscrição Municipal *` 99999999; `Data Inscrição Municipal *` 14/02/2025.
> - Endereço: `CEP *`, `Município`, `Logradouro *`, `Bairro *`, `Número *`, `Complemento` (dados de exemplo).
> - Contato: `Telefone`, `E-mail` (dado de exemplo).
> - Situação: `Situação`, `Motivo Situação`, `Status para emissão de NFS-e *`: Habilitado (marcado) / Não Habilitado.
>
> Botões: Salvar, Ver histórico, Cancelar.

Figura 203 – Edição contribuinte local

168


<!-- página 169 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

5.6.2. Contribuintes locais

No menu principal, ao clicar no ícone e ir até “Contribuintes locais”, este item do menu direciona

para a página em que é possível verificar os contribuintes cadastrados, administrá-los e realizar a inclusão de

novos.

<!-- figura 2b1794e55a2b -->

> **[Figura, página 169, descrita em texto a partir da imagem]**
>
> Tela: Menu Cadastro Nacional de Contribuintes
>
> Itens: **Visão geral** (destacado), Contribuintes locais, Cadastrar contribuinte local, Consulta nacional, Upload de cadastro, Upload Arquivo Autorização de Emissão.

Figura 204 – Menu Cadastro Nacional de Contribuintes com destaque Contribuintes locais.

Permite o gerenciamento das pessoas (físicas e jurídicas) que são contribuintes do ISSQN pelo

município conveniado com o Sistema Nacional NFS-e.

A funcionalidade tem opção para Incluir Novo Contribuinte, Pesquisar, Alterar e Excluir as informações

de cada um dos registros do cadastro mantendo seu histórico de atividades no sistema.

Para cada registro encontrado é possível visualizar os detalhes das informações do contribuinte

cadastrado no município em questão, bem como o histórico de alterações destas informações.

169


<!-- página 170 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 9ae9c5cc90ab -->

> **[Figura, página 170, descrita em texto a partir da imagem]**
>
> Tela: CNC, Contribuintes locais (lista)
>
> Caminho Home :: CNC :: Contribuintes locais. Botões Novo, Upload, atualizar; "Pesquisar por CPF/CNPJ, Nome/Razão Social ou Inscrição Municipal". Colunas: Atualização, CPF/CNPJ, Inscrição Municipal, Nome/Razão Social, Emissão NFS-e (ícone). CPF/CNPJ e nomes apagados; inscrições municipais são dados de exemplo; datas de 23/09/22 a 14/02/25. Paginação 1 a 5, "Total de 121 registros".

Figura 205 – Página de administração dos contribuintes locais cadastrados

Nesta página é possível realizar as seguintes operações acessando o ícone à direita da

linha do contribuinte:

<!-- figura dd4cb3620ff9 -->

> **[Figura, página 170, descrita em texto a partir da imagem]**
>
> Tela: Contribuintes locais, menu de ações
>
> Botão Novo, pesquisa. Uma linha: Atualização 29/10/20 10:47; CPF/CNPJ (dado de exemplo); Inscrição Municipal 123456; Nome/Razão Social (dado de exemplo). Menu: Edição/Detalhes, Histórico, Desabilitar emissão de NFS-e. "Total de 1 registro".

Figura 206 - Opções de administração dos contribuintes cadastrados.

5.6.2.1. Editar/Exibir Informações do Contribuinte

Para editar ou solicitar detalhes das informações sobre um contribuinte, no grid do lado direito do da

linha que contém as informações deverá clicar em editar/detalhes e o painel apresentará uma tela com as

mesmas informações solicitadas quando do cadastramento inicial do contribuinte.

<!-- figura bd1eba734245 -->

> **[Figura, página 170, descrita em texto a partir da imagem]**
>
> Tela: Contribuintes locais, Edição/Detalhes destacado
>
> Mesma lista de contribuintes locais (121 registros) com o menu de uma linha aberto e a primeira opção destacada por caixa preta (Edição/Detalhes); abaixo, Histórico e Desabilitar emissão de NFS-e.

Figura 207 – Opções de administração dos contribuintes cadastrados.

170


<!-- página 171 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 4043773e9266 -->

> **[Figura, página 171, descrita em texto a partir da imagem]**
>
> Tela: Menu do contribuinte, Edição/Detalhes
>
> Opções **Edição/Detalhes** (destacada), Histórico, Desabilitar emissão de NFS-e.

Figura 208 – Escolha da opção "Edição/Detalhes" no menu para administração das informações de um

contribuinte.

Ao clicar na “Edição/detalhes, se abrirá a tela onde será possível editar algumas informações relativas

àquele contribuinte local, conforme mostrado no item anterior. Mais detalhes sobre as informações a serem

preenchidas estão no item 3.6. deste guia.

<!-- figura 91ee828ca44f -->

> **[Figura, página 171, descrita em texto a partir da imagem]**
>
> Tela: Editar contribuinte local
>
> - Identificação: `CPF/CNPJ *`, `Nome/Razão Social` (somente leitura, apagados); `Inscrição Municipal *` 99999999; `Data Inscrição Municipal *` 14/02/2025.
> - Endereço: `CEP *`, `Município`, `Logradouro *`, `Bairro *`, `Número *`, `Complemento` (dados de exemplo).
> - Contato: `Telefone`, `E-mail` (dado de exemplo).
> - Situação: `Situação`, `Motivo Situação`, `Status para emissão de NFS-e *`: Habilitado (marcado) / Não Habilitado.
>
> Botões: Salvar, Ver histórico, Cancelar.

Figura 209 – Informações disponibilizadas para edição relativamente aos contribuintes.

Alterar aquilo que for necessário e .

5.6.2.2. Visualizar Histórico de Alterações de Informações do Contribuinte

Nesta funcionalidade é possível verificar o histórico de alterações cadastrais e situação para a emissão de

NFS-e. Será apresentado, para o contribuinte selecionado, seu CPF/CNPJ e respectivo Nome/Razão Social e

uma linha do tempo com as alterações efetuadas evidenciando:

• O campo alterado

171


<!-- página 172 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

• A informação anterior e a informação alterada (De “xxx” Para “YYY”)

• Data da alteração

• Usuário responsável pela alteração (CPF)

<!-- figura a158cac4f07b -->

> **[Figura, página 172, descrita em texto a partir da imagem]**
>
> Tela: Menu do contribuinte, Histórico
>
> Opções Edição/Detalhes, **Histórico** (destacada), Desabilitar emissão de NFS-e.

Figura 210 – Escolha da opção "Histórico" no menu para administração das informações de um contribuinte.

<!-- figura dbd85f4174cf -->

> **[Figura, página 172, descrita em texto a partir da imagem]**
>
> Tela: Histórico de contribuinte
>
> Bloco "Contribuinte": `CPF/CNPJ`, `Nome/Razão Social`. "Linha do tempo": data da atualização 14/02/25 08:28, usuário responsável (dado de exemplo); alterados os campos Telefone e Email (de "" para dados de exemplo). "Data de inclusão no CNC" 14/02/25 08:28. Botões: Contribuintes Locais, Editar.

Figura 211 – Página que disponibiliza o histórico da situação cadastral do contribuinte selecionado.

5.6.2.3. Desabilitar emissão de NFS-e

Nesta funcionalidade é possível definir que o contribuinte ficará impedido de emitir a NFS-e Nacional.

Uma mensagem de confirmação da operação é exibida na tela.

<!-- figura 1d4e90af20e9 -->

> **[Figura, página 172, descrita em texto a partir da imagem]**
>
> Tela: Menu do contribuinte, Desabilitar emissão
>
> Opções Edição/Detalhes, Histórico, **Desabilitar emissão de NFS-e** (destacada).

Figura 212 – Escolha da opção "Desabilitar emissão de NFS-e" no menu para administração das informações

de um contribuinte.

172


<!-- página 173 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 451e04f01d5d -->

> **[Figura, página 173, descrita em texto a partir da imagem]**
>
> Tela: Confirmação de desabilitar emissão
>
> "Confirmação": "Ao realizar esta operação o contribuinte não poderá emitir novas NFS-e no Sistema Nacional até que seja habilitado novamente pela administração municipal. Deseja continuar?" Botões: SIM, NÃO.

Figura 213 – Mensagem de confirmação da desabilitação do contribuinte.

5.6.3. Cadastrar um Contribuinte Local

Neste item do menu é possível ir diretamente para a tela de inclusão de contribuinte local. Será exibida

a tela para a inclusão de um contribuinte individualmente.

<!-- figura defb0ac19ba1 -->

> **[Figura, página 173, descrita em texto a partir da imagem]**
>
> Tela: Menu Cadastro Nacional de Contribuintes
>
> Itens: **Visão geral** (destacado), Contribuintes locais, Cadastrar contribuinte local, Consulta nacional, Upload de cadastro, Upload Arquivo Autorização de Emissão.

Figura 214 – Menu Cadastrar contribuinte local.

<!-- figura b07d590e8eb2 -->

> **[Figura, página 173, descrita em texto a partir da imagem]**
>
> Tela: Cadastrar contribuinte local
>
> - Identificação: `CPF/CNPJ *`, `Nome/Razão Social`, `Inscrição Municipal *`, `Data Inscrição Municipal *`.
> - Endereço: `CEP *`, `Município`, `Logradouro *`, `Bairro *`, `Número *`, `Complemento`.
> - Contato: `Telefone`, `E-mail`.
> - Situação cadastral: `Status para emissão de NFS-e *` (Habilitado / Não Habilitado), `Situação`, `Motivo Situação`.
>
> Botões: Salvar, Cancelar.

Figura 215 – Tela cadastrar contribuinte local.

173


<!-- página 174 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

O painel exibirá uma tela para a inserção de um CPF ou CNPJ no campo indicado que realiza a busca

pelo registro no cadastro CPF ou CNPJ, recuperando o nome da pessoa física ou a razão social,

respectivamente. O CEP recupera na tabela TOM as informações de logradouro, município e bairro. As demais

informações são preenchidas pelo cadastrador. Mais informações podem ser consultadas no item 3.6. deste

manual.

5.6.4. Consulta Nacional

<!-- figura 55a540f29588 -->

> **[Figura, página 174, descrita em texto a partir da imagem]**
>
> Tela: Menu Cadastro Nacional de Contribuintes
>
> Itens: **Visão geral** (destacado), Contribuintes locais, Cadastrar contribuinte local, Consulta nacional, Upload de cadastro, Upload Arquivo Autorização de Emissão.

Figura 216 – Menu Consulta nacional.

Neste item do menu, a ATM poderá realizar consultas para verificar em quais municípios um

contribuinte está cadastrado, o seu status para emissão de NFS-e em cada município, bem como verificar o

histórico de cada cadastramento e os detalhes de cada cadastro.

A busca poderá ser realizada por diversos critérios, podendo ser utilizados um ou mais deles:

(CPF/CNPJ, Nome/Razão social, Inscrição municipal ou município) e o sistema exibirá uma lista com o

resultado dos parâmetros preenchidos.

<!-- figura 951f4494cf5d -->

> **[Figura, página 174, descrita em texto a partir da imagem]**
>
> Tela: CNC, Consulta Nacional
>
> Filtros: `CPF/CNPJ`, `Nome/Razão social`, `Inscrição municipal`, `Município/UF`; botão Pesquisar. Colunas: CPF/CNPJ, Nome/Razão Social, Município/UF, Emissão NFS-e (ícone), Atualização. Duas linhas com dados apagados (atualização 18/03/25 17:46 e 13/02/25 16:47). "Total de 2 registros".

Figura 217 – Critérios para realização da consulta de cadastros no CNC.

174


<!-- página 175 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura c34623cb2af9 -->

> **[Figura, página 175, descrita em texto a partir da imagem]**
>
> Tela: Consulta Nacional com resultados
>
> Filtros: `Inscrição municipal` 123456; `Município/UF` Belo Horizonte/MG; botão Pesquisar.
>
> | CPF/CNPJ | Nome/Razão Social | Município/UF | Emissão NFS-e | Atualização |
> |---|---|---|---|---|
> | (dado de exemplo) | (dado de exemplo) | Belo Horizonte/MG | habilitada (ícone verde) | 30/09/20 16:08 |
> | (dado de exemplo) | (dado de exemplo) | Belo Horizonte/MG | habilitada (ícone verde) | 05/08/20 17:25 |
> | (dado de exemplo) | (dado de exemplo) | Belo Horizonte/MG | desabilitada (ícone vermelho) | 30/06/20 09:21 |
>
> "Total de 3 registros".

Figura 218 - Exibição dos resultados da busca realizada, segundo os critérios escolhidos.

Os resultados gerados exibirão todos os contribuintes que atendem aos critérios de busca inseridos.

Em cada contribuinte exibido na lista, a ATM poderá verificar os detalhes e o histórico de cada

cadastro, através do ícone em cada linha.

<!-- figura d2994eee1cbd -->

> **[Figura, página 175, descrita em texto a partir da imagem]**
>
> Tela: Menu da consulta nacional
>
> Coluna "Atualização" (30/09/20 16:08, 05/08/20 17:25) e menu com as opções Detalhes e Histórico.

Figura 219 - Opções de informações que poderão ser visualizadas pela ATM para cada resultado da busca.

5.6.5. Upload de cadastro

Esta funcionalidade permite que, em um único procedimento, sejam incluídas as informações de um

ou mais contribuintes. As regras gerais estão descritas no item 3.6. deste manual.

175


<!-- página 176 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 17c6531095d9 -->

> **[Figura, página 176, descrita em texto a partir da imagem]**
>
> Tela: Menu Cadastro Nacional de Contribuintes
>
> Itens: **Visão geral** (destacado), Contribuintes locais, Cadastrar contribuinte local, Consulta nacional, Upload de cadastro, Upload Arquivo Autorização de Emissão.

Figura 220 – Menu Upload de cadastro

É possível realizar o upload na funcionalidade na tela Contribuintes Locais ou no menu principal

contribuintes em “Upload de cadastro” no painel Contribuintes Locais.

<!-- figura 2f5e3bcb41ba -->

> **[Figura, página 176, descrita em texto a partir da imagem]**
>
> Tela: Upload de Contribuintes
>
> Campo "Clique para selecionar um arquivo..."; botões Upload, Leiaute do arquivo, Arquivo de exemplo, Cancelar. Observações:
>
> 1. O upload de arquivos é destinado para cadastramento de novos contribuintes no CNC. **Caso o contribuinte informado no arquivo já exista na base do CNC ele será atualizado obedecendo a regra de limite de atualizações diárias que é de três atualizações.**
> 2. A extensão do arquivo obrigatoriamente deve ser .CSV.
> 3. O arquivo deve conter um contribuinte por linha.
> 4. Os campos que compõem cada linha devem ser separados por Pipe ( \| ).
> 5. O tamanho do arquivo deve ser de até 150 Kb (cerca de 1200 contribuintes).
> 6. O resultado do processamento de um arquivo de upload fica disponível para consulta até sete dias após sua realização ou até que um novo upload seja realizado.
> 7. Para informações detalhadas, consulte o leiaute nas opções abaixo.

Figura 221 – Tela Upload de Contribuintes.

Com relação aos Regimes Especiais de Tributação, estarão disponíveis para inclusão ao contribuinte,

apenas aqueles já parametrizados no momento da adesão.

5.6.6. Upload Arquivo Autorização de Emissão

Esta funcionalidade permite que seja feita a habilitação ou desabilitação para emissão

de NFS-e através do upload de um arquivo para habilitar/desabilitar contribuintes a emitirem

NFS-e para aquele município.

176


<!-- página 177 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Neste caso os contribuintes alterados devem estar previamente cadastrados no

sistema.

Para realizar as alterações desejadas é necessário o upload de um arquivo contendo

três informações, conforme demonstra o leiaute do arquivo.

<!-- figura 5f0599e0c929 -->

> **[Figura, página 177, descrita em texto a partir da imagem]**
>
> Tela: Menu Cadastro Nacional de Contribuintes
>
> Itens: **Visão geral** (destacado), Contribuintes locais, Cadastrar contribuinte local, Consulta nacional, Upload de cadastro, Upload Arquivo Autorização de Emissão.

Figura 222 – Menu Upload Arquivo Autorização de Emissão

Ao clicar em “Upload Arquivo Autorização de Emissão” o sistema exibirá a tela para a inclusão do

arquivo. Deve-se informar a localização do arquivo, clicando no ícone à direita da tela. O

sistema abrirá uma janela para que seja informado a localização do arquivo. Selecionar o arquivo,

clicar em “Abrir “ e posteriormente clicar em “Incluir arquivo”.

<!-- figura bc8e0f4895ac -->

> **[Figura, página 177, descrita em texto a partir da imagem]**
>
> Tela: Upload de Arquivo para Habilitar/Desabilitar Clientes a Emitir NFS-e
>
> Botão Incluir arquivo, seleção de arquivo, botões Leiaute e Baixar arquivo de exemplo. Observações:
>
> 1. O upload de arquivos é destinado a autorizar clientes do CNC para emissão de NFS-e. Caso o contribuinte informado não exista na base do CNC ele não será atualizado.
> 2. A extensão do arquivo obrigatoriamente deve ser .CSV.
> 3. O arquivo deve conter um contribuinte por linha.
> 4. Os campos que compõem cada linha devem ser separados por Pipe ( \| ).
> 5. O tamanho do arquivo deve ser de até 300 Kb (cerca de 8000 contribuintes).
> 6. O resultado do processamento de um arquivo de upload fica disponível para consulta até sete dias após sua realização ou até que um novo upload seja realizado.
> 7. Para informações detalhadas, consulte o leiaute nas opções abaixo.

Figura 223 – Tela Upload de Contribuintes.

Na janela há um quadro com “Observações” informando as definições que o arquivo deve ter:

177


<!-- página 178 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

Na mesma janela, há o botão . Ao clicar neste botão, será exibida uma janela com

o leiaute do arquivo CSV para upload.

<!-- figura 7f0f2ad42e65 -->

> **[Figura, página 178, descrita em texto a partir da imagem]**
>
> Tabela: Leiaute do arquivo CSV para upload (habilitar/desabilitar emissão)
>
> Janela "Leiaute do arquivo CSV para upload".
>
> **Formação da linha:** "Cada linha do arquivo .csv deve conter exatamente 4 pipes ( \| ), que é o caracter reservado da funcionalidade para separar os 3 campos possíveis para cada contribuinte (linha do arquivo). O primeiro campo possui apenas o pipe de separação com o segundo campo, conforme leiaute; O último campo possui apenas o pipe de separação com o décimo terceiro campo, conforme leiaute; Ex: CPF ou CNPJ\|Inscrição Municipal\|Situação Emissão NFS-e\| Todos os campos são obrigatórios;"
>
> **Definição dos campos:**
>
> | # | Nome do campo | Tipo | Tamanho | Obrigatório |
> |---|---|---|---|---|
> | 1 | CPF/CNPJ | Numérico | 11 ou 14 | Sim |
> | 2 | Inscrição Municipal | Numérico | 1-15 | Sim |
> | 3 | Situação Emissão NFS-e | Numérico | 1 | Sim |
>
> Botão: Fechar.

Figura 224 - Leiaute do arquivo de upload de autorização de emissão da NFS-e Nacional.

Além das informações do leiaute do arquivo, na página de upload é disponibilizado um botão de

para download do arquivo de exemplo do leiaute supradescrito.

<!-- figura e2bae6e88b4b -->

> **[Figura, página 178, descrita em texto a partir da imagem]**
>
> Exemplo: Arquivo de upload aberto em planilha
>
> Célula A1 de uma planilha:
>
> ```
> <CPF/CNPJ>|<InscricaoMunicipal>|<SituacaoEmissaoNFSe>|
> ```

Figura 225 - Download do arquivo de exemplo do leiaute de autorização de emissão da NFSe

<!-- figura 2e8d4c0c4c12 -->

> **[Figura, página 178, descrita em texto a partir da imagem]**
>
> Texto: Atenção, valores da situação de emissão
>
> **Atenção:** O campo de situação da emissão da NFS-e deve ser preenchido com "0" para bloquear a emissão da NFS-e pelo contribuinte ou com "1" para liberar.

Por fim, para fazer o upload do arquivo, clicar no botão selecionar o arquivo desejado e em

seguida selecionar “Incluir arquivo”.

178


<!-- página 179 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

<!-- figura 6eb59ea0cf0e -->

> **[Figura, página 179, descrita em texto a partir da imagem]**
>
> Tela: Resultado do Último Upload do Arquivo para Habilitar/Desabilitar Clientes a Emitir NFS-e
>
> `Nome do arquivo` ArquivoExemploUploadAutorizacaoEmissao (2).csv; `Data do upload` 07/07/22 13:20; `Total de registros` 1. Contadores: 0 processados com sucesso; 0 limite máximo de atualização diária; 1 não processados. Botões: Novo upload, Baixar não processados.

Figura 226 - Tela de resultado do upload do arquivo.

<!-- figura 97d4b514cfa1 -->

> **[Figura, página 179, descrita em texto a partir da imagem]**
>
> Texto: Atenção, resultado do upload
>
> **Atenção:** Na tela acima é mostrado o resultado do processamento do upload. O sistema permite que os contribuintes não processados sejam baixados em um arquivo para análise da ATM.

6. Controle de Acesso ao Sistema Nacional NFS-e – Municípios

6.1. Gerenciamento de Perfis e Níveis de Acesso

6.1.1. Gerenciar Níveis e Perfis de Acesso dos Gestores Municipais

O gerenciamento dos perfis de acesso dos Gestores Municipais contempla as funcionalidades de

cadastramento para o acesso ao Painel Administrativo Municipal NFS-e (painel municipal). Todas as

funcionalidades administrativas para os gestores municipais do município conveniado estão disponíveis no

painel municipal. Segue abaixo a descrição deste gerenciamento.

6.1.1.1. Perfis Gestores Municipais

Existem três perfis de gestores no âmbito municipal definidos para o Sistema Nacional NFS-e:

• Gestor Principal do Município;

• Gestor Auditor Municipal;

• Gestor Parametrizador;

• Gestor Atendente Municipal;

6.1.1.2. Cadastramento dos Gestores Municipais

O Gestor Principal do município conveniado é cadastrado inicialmente pelo gerenciamento nacional quando o

município se convenia e é cadastrado no Sistema Nacional NFS-e. Este perfil é único por município e obtido

através de um cadastro já existente no Simples Nacional. Corresponde a figura de um agente ou administrador

público tido como responsável nacional pelo município.

179


<!-- página 180 -->

Guia para preenchimento do Painel Municipal da NFSe – versão 1.4

O Gestor Auditor Municipal e Parametrizador são cadastrados pelo Gestor Principal e por outros Gestores

Auditores. Este perfil é múltiplo por município, mas uma vez cadastrado em um município não pode ter

qualquer perfil gestor em outro município.

Finalmente o Gestor Atendente Municipal é responsável pelo atendimento aos contribuintes do município

conveniado ao Sistema Nacional NFS-e. Este perfil é cadastrado pelos outros dois perfis gestores do município.

Este perfil também é múltiplo por município, e, uma vez cadastrado em um município, não pode ter qualquer

perfil gestor em outro município.

6.1.1.3. Acesso à Área Restrita do Painel Administrativo Municipal

Ocorre somente via certificado digital pelos Gestores Municipais (Principal, Auditor, Parametrizador e

Atendente).

6.1.1.4. Níveis de Acesso às Funcionalidades para Gestores Municipais

Gestor Principal Municipal – O perfil deste gestor tem acesso e permissão para executar todas as

funcionalidades disponíveis no painel municipal, inclusive a funcionalidade de cadastramento dos demais

perfis de gestores municipais além da sua própria substituição por outro Gestor Principal do Município.

Gestor Auditor Municipal – O perfil deste gestor tem acesso e permissão para executar todas as

funcionalidades disponíveis no Painel Administrativo Municipal.

Gestor Parametrizador Municipal – O perfil deste gestor tem acesso e permissão para parametrizar as

funcionalidades disponíveis no painel municipal.

Gestor Atendente Municipal – O perfil deste gestor tem acesso e permissão para executar apenas as

funcionalidades de gerenciamento do cadastro de contribuintes do município, disponíveis no painel municipal.

180
