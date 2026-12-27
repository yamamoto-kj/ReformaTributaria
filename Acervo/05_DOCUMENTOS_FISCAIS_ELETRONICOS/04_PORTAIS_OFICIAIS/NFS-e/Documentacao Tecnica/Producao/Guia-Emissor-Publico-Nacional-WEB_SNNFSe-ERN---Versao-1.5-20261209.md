# Guia-Emissor-Publico-Nacional-WEB_SNNFSe-ERN---Versao-1.5-20261209

> Conversão automática do PDF original `Guia-Emissor-Publico-Nacional-WEB_SNNFSe-ERN---Versao-1.5-20261209.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Na conversão, linhas de tabela se partiram ou células se juntaram (páginas 90 e 127): a linha com o código pode trazer só o começo da regra, e a exceção, a condição ou o valor fica nas linhas de baixo, sem o código. Célula mesclada, com o código ou a UF só na primeira linha: páginas 8 e 11. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->

Sistema Nacional Nota Fiscal de Serviço

Guia do Emissor Público Nacional Web da NFS-e


<!-- página 2 -->

HISTÓRICO DE VERSÕES

| Versão | Data | Alterações da Versão |
| --- | --- | --- |
| 1.0 |  |  |
| 1.1 | 23/09/2025 | Inclusão dos itens 4.3, 4.3.1, 4.3.2, 4.3.3 e 4.3.4 referentes a Emissão de NFS-e por decisão administrativa/judicial. |
| 1.2 | 27/07/2026 | Adequação do guia aos novos campos de IBS/CBS. |
| 1.3 | 31/10/2026 | Inclusão do item 11. “Alternância de Perfis e Procurações” e atualização dos itens 1.1.3 e 10.6.3. |
| 1.4 | 24/11/2026 | Inclusão da possibilidade de emissão de NFS-e pelo tomador/intermediário; e atualização dos itens 4.1.1, 4.1.2 e 4.1.3 referentes, principalmente, à inclusão de novos campos e atualizações do grupo de informações sobre transações entre residentes ou domiciliados no Brasil com residentes ou domiciliados no exterior; |
| 1.5 | 09/12/2026 | Inclusão do item 4.4 referente à emissão de NFS-e para novas operações. |

Resumo do Documento

| Descrição: |  |  | Este documento é um roteiro para auxiliar os emitentes da Nota Fiscal de Serviço eletrônica – NFS-e a usarem o emissor web do sistema da NFS-e. |
| --- | --- | --- | --- |
|  | Destinação: |  | Emitentes de NFS-e. |


<!-- página 3 -->

SUMÁRIO

1. INTRODUÇÃO .................................................................................................................................................... 6

1.1. ACESSO AO EMISSOR PÚBLICO NACIONAL DA NFS-E. .............................................................................................. 7 1.1.1. Acesso com Usuário/Senha ................................................................................................................ 7 1.1.2. Acesso com Certificado Digital ........................................................................................................ 15 1.1.3. Acesso com GOV.BR ............................................................................................................................ 16

2. PAINEL PRINCIPAL.......................................................................................................................................... 17

2.1. MENU....................................................................................................................................................................... 18 2.2. PAINÉIS GERENCIAIS ................................................................................................................................................ 18

3. CONFIGURAÇÕES ........................................................................................................................................... 18

4. EMITINDO A NOTA FISCAL............................................................................................................................ 20

4.1. EMISSÃO DE NFS-E COMPLETA (TODOS CONTRIBUINTES) .......................................................................................... 20 4.1.1. PASSO 1 – Pessoas .............................................................................................................................. 21 4.1.2. PASSO 2 – Serviço ............................................................................................................................... 43 4.1.3. PASSO 3 – Valores ............................................................................................................................... 67 4.1.4. PASSO 4 – Emitir NFS-e .................................................................................................................... 83 4.1.5. NFS-e gerada com sucesso .............................................................................................................. 85 4.2. EMISSÃO DE NFS-E SIMPLIFICADA (CONTRIBUINTES MEI) ...................................................................................... 86 4.2.1. Configuração do sistema para emissão da NFS-e simplificada. ......................................... 86 4.2.2. Configurações no menu “Meu Perfil”: ........................................................................................... 87 4.2.3. Criando serviços favoritos ................................................................................................................. 87 4.2.4. Emitir NFS-e ........................................................................................................................................... 89 4.2.5. NFS-e gerada com sucesso .............................................................................................................. 95 4.3. EMISSÃO POR DECISÃO ADMINISTRATIVA OU JUDICIAL ............................................................................................. 95 4.3.1. Inclusão de NFS-e por decisão administrativa/judicial .......................................................... 96 4.3.2. Consulta de NFS-e emitida por decisão administrativa / judicial ...................................... 97 4.3.3. Cancelar NFS-e emitidas por decisão administrativa / judicial .......................................... 97 4.3.4. Substituir NFS-e emitida por decisão administrativa / judicial........................................... 98 4.4. EMISSÃO DE NFS-E PARA NOVAS OPERAÇÕES ...................................................................................................... 99 4.4.1. PASSO 1 – Pessoas ............................................................................................................................ 100 4.4.2. PASSO 2 – Operação......................................................................................................................... 101 4.4.3. PASSO 3 – Valores ............................................................................................................................. 116 4.4.4. PASSO 4 – Emitir NFS-e .................................................................................................................. 121 4.4.5. NFS-e Gerada com sucesso ............................................................................................................ 123

5. CONSULTAS NFS-E EMITIDAS.................................................................................................................... 123

5.1. VISUALIZAR NFS-E E EVENTOS VINCULADOS ........................................................................................................ 124 5.2. SUBSTITUIÇÃO DE NFS-E ...................................................................................................................................... 126 5.3. CANCELAMENTO DE NFS-E E SOLICITAÇÃO DE CANCELAMENTO POR ANÁLISE FISCAL ........................................ 127 5.4. DOWNLOAD XML .................................................................................................................................................. 129 5.5. DOWNLOAD DANFSE ........................................................................................................................................... 130

6. CONSULTA NFS-E RECEBIDAS .................................................................................................................. 131

6.1. VISUALIZAR NFS-E RECEBIDA ................................................................................................................................ 131 6.2. DOWNLOAD XML .................................................................................................................................................. 132 6.3. DOWNLOAD DANFSE ........................................................................................................................................... 132 6.4. MANIFESTAÇÃO DE NFS-E .................................................................................................................................... 132 6.4.1. Confirmar uma NFS-e ....................................................................................................................... 133 6.4.2. Rejeitar uma NFS-e ........................................................................................................................... 134

7. RASCUNHO DPS ............................................................................................................................................ 136

7.1. EDITAR DPS .......................................................................................................................................................... 137 7.2. EXCLUIR DPS ........................................................................................................................................................ 137

8. SERVIÇOS FAVORITOS ................................................................................................................................ 138


<!-- página 4 -->

9. CONSULTA PÚBLICA DE UMA NFS-E ........................................................................................................ 139

9.1. CONSULTA USANDO A CHAVE DE ACESSO DA NFS-E ............................................................................................ 140 9.2. CONSULTA INFORMANDO OS DADOS DA DPS ....................................................................................................... 141

10. CONTROLE DE ACESSO AO SISTEMA NACIONAL NFS-E – CONTRIBUINTES ................................... 142

10.1. GERENCIAMENTO DE PERFIS E NÍVEIS DE ACESSO ............................................................................................. 142 10.2. CONTROLE DE PRIMEIRO ACESSO (EMITENTES / NÃO EMITENTES DE NFS-E) .................................................. 142 10.3. REALIZAR PRIMEIRO ACESSO AO SISTEMA NACIONAL NFS-E ............................................................................ 142 10.4. RECUPERAR SENHA DO USUÁRIO ....................................................................................................................... 145 10.5. CONFIRMAÇÃO DO CADASTRAMENTO PRESENCIAL AO USUÁRIO ...................................................................... 147 10.6. CONTROLE DE ACESSO AO SISTEMA NACIONAL NFS-E PARA O EMISSOR WEB ............................................... 147 10.6.1. Controle de Acesso por Usuário/Senha ..................................................................................... 147 10.6.2. Controle de Acesso por Certificado Digital ............................................................................... 147 10.6.3. Controle de Acesso ao Sistema Nacional NFS-e via GOV.BR ............................................ 148

11. ALTERNÂNCIA DE PERFIS E PROCURAÇÕES .......................................................................................... 149

11.1. TIPOS DE REPRESENTAÇÃO ............................................................................................................................... 149 11.1.1. Procuração Eletrônica ....................................................................................................................... 149 11.1.2. Integração com a Base CNPJ ......................................................................................................... 150 11.1.3. Como Alternar Perfis no Emissor Web ....................................................................................... 151


<!-- página 5 -->

SIGLAS UTILIZADAS:

ABRASF - Associação Brasileira de Secretários e Dirigentes das Finanças dos Municípios das Capitais

ATM - Administração Tributária Municipal

ADN – Ambiente de Dados Nacional

CNC – Cadastro Nacional de Contribuintes

CNM - Confederação Nacional dos Municípios

DNA – Documento Nacional de Arrecadação GMP - Gestor Municipal Principal

DPS – Declaração da Prestação de Serviços Sefin Nacional – Secretaria de Finanças Nacional CGNFS-e - Comitê Gestor da NFS-e

MAN – Módulo de Apuração Nacional

NFS-e - Nota Fiscal de Serviço Eletrônica Nacional

RFB - Receita Federal do Brasil

SEBRAE - Serviço Brasileiro de Apoio às Micro e Pequenas Empresas

SERPRO - Serviço Federal de Processamento de Dados


<!-- página 6 -->

Emissor Público Nacional NFS-e

A emissão da NFS-e Nacional é feita através de um sistema público de emissão, disponível

para acesso via Web, Mobile ou API.

• Emissão Web: sistema para gerenciamento por parte do contribuinte, onde ele

poderá se cadastrar, emitir, consultar e cancelar as NFS-e emitidas.

• Emissão Mobile: permitirá a emissão de NFS-e simplificada, visando atender

especificamente aos contribuintes dos municípios que utilizam a Sefin Nacional,

comunicando-se somente com o Sistema Nacional da NFS-e.

• Emissão via API: funciona como uma Secretária de Finanças Municipal (SEFIN

Nacional NFS-e) com objetivo de recepcionar e validar as Declarações de Prestação de

Serviços (DPS) dos contribuintes de municípios conveniados ao SN NFS-e – sejam

estas DPS enviadas diretamente para API ou emitidas nos emissores públicos

nacionais Web e APP. O município que não possuir um ambiente computacional para

validar as DPS de seus contribuintes poderá se conveniar ao sistema nacional para

utilização da Sefin Nacional NFS-e pelos seus contribuintes de ISSQN (Imposto Sobre

Serviços de Qualquer Natureza).

Mais informações sobre os emissores encontram-se na Portal da Nota Fiscal de Serviço

eletrônica.

Emissor Público Nacional NFS-e – Web

1. Introdução

Este módulo consiste em um sistema para gerenciamento de NFS-e do contribuinte. Está

basicamente estruturado nas funcionalidades para:

• Configuração do emissor;

• Emissão de NFS-e;

• Consultas NFS-e emitidas;

• Consultas NFS-e recebidas;

• Cancelamento de NFS-e;

• Substituição de NFS-e;

• Apuração Nacional – MAN (por ora, apenas em ambiente de Prod. Restrita);

• Registro de serviços mais realizados pelo emitente (favoritos); e

• Gravação de rascunhos.

Além destas funcionalidades, o Emissor Público Nacional NFS-e – Web realiza diversas

integrações com outras bases de dados: Tabelas de convênios dos Municípios (Painel Administrativo


<!-- página 7 -->

Nacional), Tabelas Parametrizadas pelos Municípios (Painel Administrativo Municipal), Cadastros

CNPJ, CPF, Simples Nacional, TOM e Cadastro Nacional de Contribuinte (CNC NFS-e).

O painel está disponível no endereço: https://www.nfse.gov.br/EmissorNacional.

Obs.: para maiores informações sobre o Módulo de Apuração Nacional - MAN, acesse: Guia

para Utilização do Módulo de Apuração Nacional.

1.1. Acesso ao Emissor Público Nacional da NFS-e.

O contribuinte deverá acessar o Portal de Gestão NFS-e - Contribuinte.

O acesso ao Portal se dá de 3 formas:

a) Acesso com usuário e senha;

b) Acesso com certificado digital;

c) Acesso via GOV.BR.

<!-- figura 1a794bb1d194 -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Tela: login do Portal de Gestão NFS-e - Contribuinte
>
> Três formas de acesso:
> - **ACESSO COM USUÁRIO/SENHA**: campos `CPF/CNPJ` e `Senha`; botão `Entrar`; links `Fazer primeiro acesso` e `Esqueci a minha senha`.
> - **ACESSO COM CERTIFICADO DIGITAL**: "Se você já possui certificado digital, clique na imagem abaixo" (ícone Certificado Digital); link `Saiba como obter o certificado digital`.
> - **ACESSO VIA GOVBR**: "O GovBR é um serviço online de identificação e autenticação digital do cidadão em único meio, para acesso aos diversos serviços públicos digitais."; botão `Entrar com gov.br`; link `Saiba mais sobre GOV.BR`.
>
> Rodapé: Receita Federal, SEBRAE, CNM, ABRASF, SECEX.

1.1.1. Acesso com Usuário/Senha

Para realizar este acesso, é necessário, incialmente, fazer um cadastro para o emissor (CPF ou

CNPJ). Para isto deve-se clicar em: “Fazer primeiro acesso”.


<!-- página 8 -->

<!-- figura 0935a27742ce -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Tela: login do Portal de Gestão NFS-e - Contribuinte
>
> Três formas de acesso:
> - **ACESSO COM USUÁRIO/SENHA**: campos `CPF/CNPJ` e `Senha`; botão `Entrar`; links `Fazer primeiro acesso` e `Esqueci a minha senha`.
> - **ACESSO COM CERTIFICADO DIGITAL**: "Se você já possui certificado digital, clique na imagem abaixo" (ícone Certificado Digital); link `Saiba como obter o certificado digital`.
> - **ACESSO VIA GOVBR**: "O GovBR é um serviço online de identificação e autenticação digital do cidadão em único meio, para acesso aos diversos serviços públicos digitais."; botão `Entrar com gov.br`; link `Saiba mais sobre GOV.BR`.
>
> Rodapé: Receita Federal, SEBRAE, CNM, ABRASF, SECEX.

Na próxima tela serão solicitadas as informações conforme o tipo de contribuinte: Pessoa Física

ou Jurídica.

a) Pessoa Física:

<!-- figura cfa66af52ccb -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso - identificação (opção CPF)
>
> **PRIMEIRO ACESSO - IDENTIFICAÇÃO**: "Para acessar o Sistema Nacional NFS-e sem a utilização de um certificado digital é necessária a criação de uma senha pessoal. Preencha os campos ao lado para iniciar a criação desta senha. É necessário que você possua uma conta de e-mail válida para concluir este procedimento."
>
> Seleção `CPF` (marcada, destacada em vermelho) ou `CNPJ`; campos `CPF*`, `Data de nascimento*`; botões `Avançar`, `Cancelar`.

Marcar a opção . O sistema abrirá os campos: “CPF” e “Data de nascimento”.

Preencher os dois campos e clicar em .

|  | Erro | Mensagem |
| --- | --- | --- |
|  | CPF não existente | “Não foi possível recuperar informações do Contribuinte.” |
|  | CPF informado para o emitente da NFS-e é inválido (verificar DV). | “Informe um CPF válido” |


<!-- página 9 -->

|  | A data de nascimento diferente da informada no cadastro CPF. | “A data de nascimento informada não corresponde ao CPF informado.” |
| --- | --- | --- |

A tela seguinte solicitará o número do título de eleitor para o CPF informado. Preencher o campo

<!-- figura d29efbaf2691 -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso - validação por título de eleitor
>
> **PRIMEIRO ACESSO - VALIDAÇÃO**: "Por favor informe o número do seu título de eleitor. Esta informação é necessária para aumentar a segurança deste procedimento, evitando que pessoas não autorizadas tenham acesso ao Sistema Nacional NFS-e em seu nome."
>
> Campo `Título de Eleitor*`; botões `Avançar`, `Cancelar`.

e clicar em .

Caso o emissor tenha declarado imposto de renda pessoa física, será necessário informar os

números dos recibos das declarações de renda dos dois últimos anos, se for o caso. Preencher os

<!-- figura de06fbbbfff2 -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso - validação por recibos do IRPF
>
> **PRIMEIRO ACESSO - VALIDAÇÃO**: "Por favor informe os números de recibo do IRPF (sem os dígitos validadores) nos anos indicados. Estas informações são necessárias para aumentar a segurança deste procedimento, evitando que pessoas não autorizadas tenham acesso ao Sistema Nacional NFS-e em seu nome."
>
> Campos `Recibo IRPF 2026*`, `Recibo IRPF 2025*`; botões `Avançar`, `Cancelar`.

campos e clicar em .

Na próxima tela, deverá ser informado um e-mail e criada uma senha de acesso. Preencher

todo os campos e clicar em .


<!-- página 10 -->

<!-- figura 2fe2b437b9ae -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso - e-mail e senha
>
> **PRIMEIRO ACESSO - E-MAIL E SENHA**: "Informe ao lado um e-mail válido e uma senha de acesso.
> A senha deve seguir as seguintes regras:
> - Deve conter entre 8 e 15 caracteres;
> - Deve conter pelo menos um número;
> - Deve conter pelo menos uma letra maiúscula;
> - Deve conter pelo menos uma letra minúscula;"
>
> Campos (apontados por mãos vermelhas): `E-mail*`, `Confirme o e-mail*`, `Senha*`, `Confirme a senha*`; botões `Avançar`, `Cancelar`.

Será enviado um “código de segurança” no e-mail cadastrado. Deve-se acessar o e-mail e

verificar o “código de segurança” enviado. Informar o código no campo correspondente e clicar em

<!-- figura f5866770071d -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso - confirmação por código (imagem desfocada)
>
> Emissor Nacional NFS-e, **PRIMEIRO ACESSO - CONFIRMAÇÃO**: "Informe ao lado o código numérico de 6 posições que acabamos de enviar para o seu e-mail. Verifique sua caixa de entrada e também a área de spam. Caso nenhuma mensagem chegue nos próximos minutos, utilize a opção 'Reenviar código'." [?]
>
> Campo `Código numérico*` (destacado em vermelho); botões `Avançar` (destacado), `Reenviar código`, `Cancelar`.

.

A etapa para o primeiro acesso de Pessoa Física está finalizada.

b) Pessoa Jurídica:

Marcar a opção . O sistema abrirá os campos: “CNPJ”, “CPF do responsável” e “Data

de nascimento”(do responsável). Preencher os três campos e clicar em .


<!-- página 11 -->

<!-- figura c72b2abb038d -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso - identificação (opção CNPJ)
>
> **PRIMEIRO ACESSO - IDENTIFICAÇÃO**: "Para acessar o Sistema Nacional NFS-e sem a utilização de um certificado digital é necessária a criação de uma senha pessoal. Preencha os campos ao lado para iniciar a criação desta senha. É necessário que você possua uma conta de e-mail válida para concluir este procedimento."
>
> Seleção `CPF` ou `CNPJ` (marcada, destacada em vermelho); campos `CNPJ*`, `CPF do responsável*`, `Data de nascimento*`; botões `Avançar`, `Cancelar`.

|  | Erro | Mensagem |
| --- | --- | --- |
|  | CNPJ não existente | “Não foi possível recuperar informações do Contribuinte.” |
|  | CPF do responsável diferente do informado no Cadastro CNPJ | “O CPF informado não corresponde ao CPF responsável pelo CNPJ informado.” |
|  | A data de nascimento do responsável é diferente da cadastrada no cadastro CPF | “A data de nascimento informada não corresponde ao CPF informado.” |

A tela seguinte solicitará o número do título de eleitor do responsável pelo CNPJ informado.

Preencher o campo e clicar em .


<!-- página 12 -->

<!-- figura 0337b0b17d1c -->

> **[Figura, página 12, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso - validação por título de eleitor
>
> **PRIMEIRO ACESSO - VALIDAÇÃO**: "Por favor informe o número do seu título de eleitor. Esta informação é necessária para aumentar a segurança deste procedimento, evitando que pessoas não autorizadas tenham acesso ao Sistema Nacional NFS-e em seu nome."
>
> Campo `Título de Eleitor*`; botões `Avançar`, `Cancelar`.

Caso o responsável pelo CNPJ tenha declarado imposto de renda pessoa física, será necessário

informar os números dos recibos das declarações de renda dos dois últimos anos, se for o caso.

<!-- figura f2745d952854 -->

> **[Figura, página 12, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso - validação por recibos do IRPF
>
> **PRIMEIRO ACESSO - VALIDAÇÃO**: "Por favor informe os números de recibo do IRPF (sem os dígitos validadores) nos anos indicados. Estas informações são necessárias para aumentar a segurança deste procedimento, evitando que pessoas não autorizadas tenham acesso ao Sistema Nacional NFS-e em seu nome."
>
> Campos `Recibo IRPF 2026*`, `Recibo IRPF 2025*`; botões `Avançar`, `Cancelar`.

Preencher os campos e clicar em .

Na próxima tela, deverá ser informado um e-mail e criada uma senha de acesso. Preencher

todo os campos e clicar em .


<!-- página 13 -->

<!-- figura 87432fb20424 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso - e-mail e senha
>
> **PRIMEIRO ACESSO - E-MAIL E SENHA**: "Informe ao lado um e-mail válido e uma senha de acesso.
> A senha deve seguir as seguintes regras:
> - Deve conter entre 8 e 15 caracteres;
> - Deve conter pelo menos um número;
> - Deve conter pelo menos uma letra maiúscula;
> - Deve conter pelo menos uma letra minúscula;"
>
> Campos (apontados por mãos vermelhas): `E-mail*`, `Confirme o e-mail*`, `Senha*`, `Confirme a senha*`; botões `Avançar`, `Cancelar`.

Será enviado um “código de segurança” no e-mail cadastrado. Deve-se acessar o e-mail e

verificar o “código de segurança” enviado. Informar o código no campo correspondente e clicar em

<!-- figura f5866770071d -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso - confirmação por código (imagem desfocada)
>
> Emissor Nacional NFS-e, **PRIMEIRO ACESSO - CONFIRMAÇÃO**: "Informe ao lado o código numérico de 6 posições que acabamos de enviar para o seu e-mail. Verifique sua caixa de entrada e também a área de spam. Caso nenhuma mensagem chegue nos próximos minutos, utilize a opção 'Reenviar código'." [?]
>
> Campo `Código numérico*` (destacado em vermelho); botões `Avançar` (destacado), `Reenviar código`, `Cancelar`.

.

A etapa para o primeiro acesso de Pessoa Jurídica está finalizada.

Em ambos os casos, ao finalizar o cadastro de Usuário/Senha, será exibida a página inicial do

Portal onde deve ser informado o usuário (CPF/CNPJ) e a senha previamente cadastrados.

Preencher ambos os campos e clicar em .


<!-- página 14 -->

<!-- figura cde319785e51 -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Tela: login do Portal de Gestão NFS-e - Contribuinte
>
> Três formas de acesso:
> - **ACESSO COM USUÁRIO/SENHA**: campos `CPF/CNPJ` e `Senha`; botão `Entrar`; links `Fazer primeiro acesso` e `Esqueci a minha senha`.
> - **ACESSO COM CERTIFICADO DIGITAL**: "Se você já possui certificado digital, clique na imagem abaixo" (ícone Certificado Digital); link `Saiba como obter o certificado digital`.
> - **ACESSO VIA GOVBR**: "O GovBR é um serviço online de identificação e autenticação digital do cidadão em único meio, para acesso aos diversos serviços públicos digitais."; botão `Entrar com gov.br`; link `Saiba mais sobre GOV.BR`.
>
> Rodapé: Receita Federal, SEBRAE, CNM, ABRASF, SECEX.

1) Não foi possível criar seu usuário

<!-- figura 7b1377da9942 -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Tela: aviso de falha na criação do usuário
>
> "**NÃO FOI POSSÍVEL CRIAR SEU USUÁRIO**
> Os dados digitados não puderam ser validados
> Por favor, verifique:
> - se o usuário é um MEI que pretende emitir a NFS-e, favor utilizar o "ACESSO VIA GOVBR" Importante: o acesso pelo Gov.Br ocorrerá por seu CPF, porém a emissão será pelo CNPJ vinculado ao CPF do Microeemprendedor Individual;
> - se o usuário não for MEI, favor veja se o Município de sua localização realizou a adesão à NFS-e Nacional e o autorizou a gerar a nota pelo Emissor Nacional."
>
> Botão `Fazer login`.


<!-- página 15 -->

1.1.2. Acesso com Certificado Digital

Outra forma de acesso é com o uso do certificado digital. Clicar sobre o ícone do certificado e o

sistema abrirá a janela para selecionar o certificado.

<!-- figura 7038349af866 -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Tela: login do Portal de Gestão NFS-e - Contribuinte, com seta no link do certificado
>
> Três formas de acesso:
> - **ACESSO COM USUÁRIO/SENHA**: `CPF/CNPJ`, `Senha`, botão `Entrar`, links `Fazer primeiro acesso`, `Esqueci a minha senha`.
> - **ACESSO COM CERTIFICADO DIGITAL**: "Se você já possui certificado digital, clique na imagem abaixo"; link `Saiba como obter o certificado digital` (apontado por seta vermelha).
> - **ACESSO VIA GOVBR**: texto sobre o GovBR; botão `Entrar com gov.br`; link `Saiba mais sobre GOV.BR`.

Selecione o certificado a ser usado e informe a senha na janela seguinte.

<!-- figura 6fa4e7266b8b -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Tela: caixa do navegador "Selecionar um certificado para autenticação"
>
> "O site certificado.nfse.gov.br:443 precisa de suas credenciais:" lista com um item "Autoridade Certificadora" (destacado em vermelho); link `Informações sobre o certificado`; botões `OK`, `Cancelar`.

<!-- figura bc6bd49ee78a -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Tela: Logon do Token (SafeNet Authentication Client, gemalto)
>
> "Introduza a PIN do token". Campos `Nome do Token`, `PIN do token`; "Idioma atual: PT"; botões `OK`, `Cancel`.

Obs.: Certificados digitais do tipo A1, instalados diretamente no computador do usuário, não

exigem senha ao utilizá-los.


<!-- página 16 -->

1.1.3. Acesso com GOV.BR

Uma terceira forma de acesso é com o uso do serviço GOV.BR. Clicar sobre o ícone

e o sistema abrirá a janela de login do GOV.BR. Realizar o login, conforme as

orientações do site.

Três observações importantes em relação ao acesso a partir dessa integração:

1) Apenas as contas com selo de confiabilidade Prata ou Ouro do GOV.BR serão

aceitas;

2) Nesse mecanismo, o usuário se logará com o seu CPF. Caso o usuário queira

alternar o perfil para um CNPJ de sua responsabilidade ou representação, ele

deve se utilizar do mecanismo de Alternância de Perfis descrito em tópico

específico deste guia;

3) Para os Microempreendedores Individuais - MEI, há uma exceção em relação à

observação “2)”, acima: por padrão, caso o CPF utilizado para o login via GOV.BR

seja responsável legal de um CNPJ na condição de MEI, o usuário se logará no

perfil desse CNPJ e não do seu CPF.

<!-- figura 33e16c24d74a -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Tela: login do Portal de Gestão NFS-e - Contribuinte, com seta no link do certificado
>
> Três formas de acesso:
> - **ACESSO COM USUÁRIO/SENHA**: `CPF/CNPJ`, `Senha`, botão `Entrar`, links `Fazer primeiro acesso`, `Esqueci a minha senha`.
> - **ACESSO COM CERTIFICADO DIGITAL**: "Se você já possui certificado digital, clique na imagem abaixo"; link `Saiba como obter o certificado digital` (apontado por seta vermelha).
> - **ACESSO VIA GOVBR**: texto sobre o GovBR; botão `Entrar com gov.br`; link `Saiba mais sobre GOV.BR`.


<!-- página 17 -->

<!-- figura b24b75b99b91 -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Tela: entrada pelo gov.br
>
> - Título: "Identifique-se no gov.br com:".
> - Número do CPF: "Digite seu CPF para criar ou acessar sua conta gov.br"; campo CPF; botão Continuar.
> - Outras opções de identificação: Login com seu banco (sua conta será prata); Login com QR code; Seu certificado digital; Seu certificado digital em nuvem.
> - Links: "Está com dúvidas e precisa de ajuda?"; "Termo de Uso e Aviso de Privacidade".
> - No alto: Alto Contraste e VLibras.

2. Painel Principal

Ao realizar o login por uma das formas descritas no item 1, o sistema exibirá o painel principal

do módulo Emissor Público Nacional NFS-e. Este painel possui diversas consultas realizadas na base

de dados do Emissor Web para o usuário que está acessando o sistema.

Estas informações consolidadas são apresentadas no painel principal em pequenos dashboards

(painéis) de acordo com o perfil do usuário logado. Estas informações podem não ser apresentadas

dependendo do usuário que estiver acessando o sistema, pois o objetivo principal desses

dashboards é auxiliar a interação do usuário emitente de NFS-e com o Emissor Web. Assim, um

usuário não emitente, por exemplo, não possui rascunhos ou últimas NFS-e emitidas para serem

apresentadas.

<!-- figura a63e523c7d96 -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Tela: página inicial (Home) do Portal Contribuinte da NFS-e
>
> Menu superior de ícones (início, nova NFS-e, NFS-e, perfil) e "Tempo restante da sessão: 18:47".
> Painéis:
> - **Rascunhos**: "A emissão de uma nova NFS-e é dividida em 4 passos: Pessoas, Serviço, Valores e Revisão/Emissão. Durante cada emissão, ao passar para o próximo passo, as informações preenchidas até o momento serão salvas e listadas aqui. Todos os rascunhos poderão ser acessados a qualquer momento até que a NFS-e seja emitida."
> - **Últimas NFS-e emitidas nos últimos 30 dias**: "Até o momento nenhuma NFS-e foi emitida."
> - **Meus dados**: CPF, Nome, E-mail, Telefone.
> - **Acesso Rápido**: seis ícones.


<!-- página 18 -->

O Painel Principal apresenta um menu com os módulos do sistema e o painel gerencial, tratados

a seguir.

2.1. Menu

<!-- figura e45fee690402 -->

> **[Figura, página 18, descrita em texto a partir da imagem]**
>
> Tela: barra de menu do portal
>
> Quatro ícones: início (casa), nova NFS-e (documento com +, com submenu), NFS-e (documentos, com submenu) e perfil (pessoa, com submenu à direita).

• Página inicial;

• Tipos de emissão: Completa, Para Novas Operações, Simplificada e Por Decisão

Administrativa/Judicial;

• Consultas: NFS-e emitidas, NFS-e recebidas e Rascunhos;

• Módulo de Apuração Nacional – MAN (por ora, apenas em ambiente de Prod. Restrita);

• Meu Perfil: Procuração/Representação, Configurações e Serviços Favoritos;

2.2. Painéis gerenciais

São apresentados, no Painel Principal, os painéis gerenciais:

• Rascunhos;

• Dados do usuário que acessou o Emissor Web;

• Últimas NFS-e emitidas;

• Painel para acesso rápido a algumas funcionalidades;

3. Configurações

<!-- figura fb527e1aac7e -->

> **[Figura, página 18, descrita em texto a partir da imagem]**
>
> Tela: menu do perfil aberto
>
> Itens: `Meu perfil:`, `Procuração/Representação`, `Configurações` (destacado em vermelho), `Serviços Favoritos`, `Sair com segurança`.

Este módulo deve ser o primeiro a ser acessado. Ele contempla as funcionalidades de

complemento das informações do emitente da NFS-e.


<!-- página 19 -->

<!-- figura f56ec48a4edf -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Tela: Configurações (informações pessoais e valor aproximado dos tributos)
>
> Trilha: Home :: Configurações.
>
> **INFORMAÇÕES PESSOAIS**
> Aviso: "O e-mail e o telefone informados abaixo podem ser diferentes das informações cadastradas no município e/ou nas bases de dados da RFB. Por este motivo, para cada NFS-e emitida pelo Emissor Nacional Web, eles serão utilizados no grupo de informações da DPS conforme o tipo de emitente (prestador, tomador ou intermediário) e serão impressos na DANFSe somente quando forem ausentes nas fontes cadastrais oficiais."
> Campos `E-mail`, `Telefone`.
>
> **VALOR APROXIMADO DOS TRIBUTOS**
> Campo somente leitura `Opção atual no Simples Nacional*`.
> "* A informação acima foi obtida na base do Simples Nacional na data atual (14/07/2026). Esta informação pode variar conforme alterações na base do Simples Nacional."
> "As opções configuráveis para os valores aproximados dos tributos variam de acordo com a opção atual do Estabelecimento no Simples Nacional."
> "Selecione abaixo a opção que melhor atende ao seu perfil. Para cada emissão de NFS-e, a opção selecionada abaixo influenciará no cálculo/exibição dos valores totais dos tributos Federais, Estaduais e Municipais."
> Opções: `Preencher os valores monetários em cada NFS-e emitida`; `Configurar os valores percentuais correspondentes`; `Informar alíquota do Simples Nacional`.
>
> Botão `Salvar`.

|  | O e-mail e o telefone informados podem ser diferentes das informações cadastradas no município e/ou nas bases de dados da RFB. Por este motivo, para cada NFS-e emitida pelo Emissor Nacional Web, eles serão utilizados no grupo de informações da DPS conforme o tipo de emitente (Prestador/Fornecedor, Tomador/Adquirente ou Intermediário) e serão impressos no DANFSe somente quando forem ausentes nas fontes cadastrais oficiais. |
| --- | --- |

|  | Campo |  |  | Descrição |  |  | Tipo |  |  | Ocorrência |  |  | Ação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E-mail |  |  | Endereço do e-mail |  |  | Endereço de e- mail |  |  | Opcional |  |  | Informar um endereço de e- mail |  |
| Telefone |  |  | Telefone para contato |  |  | Número |  |  | Opcional |  |  | Incluir um telefone |  |
| Opção atual no Simples Nacional |  |  | Informação sobre a opção atual no Simples Nacional do emitente. |  |  | Texto |  |  | Obrigatório |  |  | Este campo é recuperado dos cadastros RFB. |  |
| Valor aproximado dos tributos – marcar a opção que melhor atende ao perfil do emitente. Para cada emissão de NFS-e, a opção selecionada abaixo influenciará no cálculo/exibição dos valores totais dos tributos Federais, Estaduais e Municipais. A opção “Informar alíquota do Simples Nacional” será exibida somente para os optantes desse |  |  |  |  |  |  |  |  |  |  |  |  |  |

<!-- figura f9e27744cb00 -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Tela: opções do valor aproximado dos tributos
>
> Opções (nenhuma marcada): `Preencher os valores monetários em cada NFS-e emitida`; `Configurar os valores percentuais correspondentes`; `Informar alíquota do Simples Nacional`.


<!-- página 20 -->

regime. Nesse caso, a ME/EPP informará a alíquota nominal a qual está sujeita nos termos do

referido regime, conforme o art. 9º, do Decreto 8.264/2014, que regulamenta a Lei

12.741/2012.

Se esta for a opção marcada, nenhum preenchimento será necessário.

<!-- figura c9c51f91c994 -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tela: opção "Configurar os valores percentuais correspondentes" marcada
>
> Campos em %: `Federal*`, `Estadual*`, `Municipal*`.

Se esta for a opção marcada, deve-se preencher os percentuais “Federal”, “Estadual” e

“Municipal”.

<!-- figura 6a7fdd8566fb -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tela: opção "Informar alíquota do Simples Nacional" marcada
>
> Campo em %: `Alíquota do Simples Nacional*`.

Se esta for a opção marcada, deve-se preencher a alíquota nominal do Simples Nacional aplicável

ao emitente.

Após essa configuração, a emissão da nota fiscal de serviços eletrônica poderá ser feita.

4. Emitindo a Nota Fiscal

Para emitir a nota fiscal pelo Emissor Web, deve-se selecionar o ícone do menu marcado com o

sinal de + na imagem abaixo e selecionar se deseja utilizar a Emissão Completa, Emissão Para

Novas Operações, Emissão Simplificada e Emissão por Decisão Administrativa/Judicial; ou,

selecionar o mesmo ícone no painel de acesso rápido, que direcionará para a Emissão Completa. A

Emissão Simplificada é disponível apenas para o MEI.

<!-- figura c1cce0423f4e -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tela: Portal Contribuinte da NFS-e, página inicial, com o menu "Tipos de emissão" aberto
>
> - Cabeçalho: ícones de início, emissão de NFS-e (com o sinal de mais), NFS-e, guias ($) e usuário; aviso "Tempo restante da sessão: 07:32".
> - Quadros da página: Rascunhos; Meus dados; um quadro encoberto pelo menu, do qual se lê "(úl)timos 30 dias".
> - Menu "Tipos de emissão": Emissão completa; Emissão para novas operações; Emissão simplificada; Emissão por decisão administrativa/judicial.
> - Atalhos embaixo: seis ícones, o primeiro é o de emitir NFS-e.
>
> Em destaque (círculos vermelhos): o ícone de emissão no cabeçalho e o atalho de emitir NFS-e, os dois caminhos para emitir.

4.1. Emissão de NFS-e Completa (Todos Contribuintes)

A Emissão Completa é obrigatória para alguns tipos de prestação de serviço, como exportação

e serviços cujo ISSQN é devido no local do tomador/adquirente.


<!-- página 21 -->

Para emitir a nota fiscal de modo completo pelo portal web, basta clicar no ícone marcado na

imagem abaixo e selecionar a opção “Emissão Completa”; ou no painel de “Acesso Rápido”:

<!-- figura 1703c63c8af5 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tela: Portal Contribuinte da NFS-e, página inicial, com o menu "Tipos de emissão" aberto
>
> - Cabeçalho: ícones de início, emissão de NFS-e (com o sinal de mais), NFS-e, guias ($) e usuário; aviso "Tempo restante da sessão: 07:32".
> - Quadros da página: Rascunhos; Meus dados; um quadro encoberto pelo menu, do qual se lê "(úl)timos 30 dias".
> - Menu "Tipos de emissão": Emissão completa; Emissão para novas operações; Emissão simplificada; Emissão por decisão administrativa/judicial.
> - Atalhos embaixo: seis ícones, o primeiro é o de emitir NFS-e.
>
> Em destaque: o ícone de emissão no cabeçalho e o atalho de emitir NFS-e (círculos) e a opção "Emissão completa" (seta).

Para preencher e emitir uma NFS-e serão consideradas regras de acordo com as opções de cada

conjunto de informações solicitadas como Pessoas, Serviço, Valores e Emitir NFS-e.

Na tabela abaixo estão explicitadas a maioria das informações que poderão ser necessárias.

A obrigatoriedade dos campos, bem como as regras de negócio aplicadas para cada um deles,

estão dispostas nas planilhas de leiaute DPS e RN DPS (ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe).

4.1.1. PASSO 1 – Pessoas

<!-- figura 7d543ef9b75d -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas da emissão
>
> Etapas `Pessoas` (atual), `Serviço`, `Valores`, `Emitir NFS-e`.

Nesta tela é feito o preenchimento dos dados dos participantes da NFS-e, quais sejam, emitente,

prestador/fornecedor, tomador/adquirente e destinatário.

Além disso, informações gerais da DPS também são preenchidas nesta tela, tais como: data de

competência, número e série da DPS, opção pelo preenchimento das informações de IBS/CBS e a

informação de que a operação se trata de uma compra governamental.

A obrigatoriedade dos campos da tabela, bem como as regras de negócio aplicadas para cada

um deles, estão dispostas na planilha de leiaute DPS e RN DPS descrita abaixo. Após o

preenchimento dos campos, conforme indicado, clicar em .

<!-- figura 91d256a73afc -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tela: emissão, etapa Pessoas - informações gerais
>
> Etapas: Pessoas, Serviço, Valores, Emitir NFS-e.
> **INFORMAÇÕES GERAIS**
> - `Data de Competência*`
> - `Você irá emitir esta NFS-e como?*`: Prestador/Fornecedor; Tomador/Adquirente; Intermediário
> - Caixa `Informar série e número da DPS`


<!-- página 22 -->

<!-- figura a3a525d3ca23 -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Tela: seção EMITENTE DA NFS-E
>
> Campos `Município*` (lista, "Selecione..."), `Indicador Municipal`, `CPF`, `Nome` (desabilitados); botão `Exibir detalhes do emitente`.

<!-- figura 281ee5ac25e3 -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Tela: seções COMPRAS GOVERNAMENTAIS e TOMADOR/ADQUIRENTE DO SERVIÇO
>
> - "A operação se trata de uma compra governamental?": Sim; Não.
> - "Onde está localizado o estabelecimento/domicílio?*": Brasil; Exterior; Tomador/Adquirente não informado (marcada).

<!-- figura adce6d0d545f -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Tela: seções DESTINATÁRIO DO SERVIÇO e INTERMEDIÁRIO DO SERVIÇO
>
> - "Para fins de apuração do IBS/CBS, o destinatário é o próprio adquirente?": Sim; Não.
> - "Onde está localizado o estabelecimento/domicílio?*": Brasil; Exterior; Intermediário não informado (marcada).

|  | Campo |  |  | Descrição |  |  | Tipo |  |  | Ocorrência |  |  |  | Ação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| INFORMAÇÕES GERAIS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Não obstante o disposto no Ato Conjunto RFB/GBIS nº 4/2026, que estabelece as datas de início da obrigatoriedade de emissão dos documentos fiscais eletrônicos de que trata o art. 112 dos regulamentos do Imposto sobre Bens e Serviços - IBS e da Contribuição sobre Bens e Serviços – CBS, somente a partir de 01 de janeiro de 2027 passarão a ser observadas as regras de validação quanto à obrigatoriedade de preenchimento das informações relativas ao IBS e à CBS. Ressalta-se que a ausência ou omissão das informações relativas ao IBS e à CBS na NFS-e até 31 de dezembro de 2026 não acarretará a rejeição do documento fiscal pelo sistema nacional. Contudo, a falta dessas informações evidenciará a desconformidade do documento fiscal, sujeitando o emitente às sanções e aos prazos definidos no Ato Conjunto RFB/CGIBS nº 4/2026, conforme a categoria em que se enquadre. |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Data de Competência |  |  | Data em que o serviço foi prestado |  |  | Data |  |  | Obrigatório |  | Incluir a data da competência ou clicar no ícone do calendário e navegar até a data definida. |  |  |  |  |


<!-- página 23 -->

| Caso seja informada uma data de competência anterior a 01/01/2027, o sistema habilitará a seguinte opção, para preenchimento das informações relativas ao IBS/CBS: |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Podem ser informadas 3 opções de emitente: Prestador/Fornecedor, Tomador/Adquirente ou Intermediário. A depender da opção feita, os campos para preenchimento vão sendo ajustados. |  |  |  |  |  |
|  | Campo para informação de quem será o emitente da NFS- e: Prestador /Fornecedor, Tomador/Adquiren te ou Intermediário. | CheckBox | Obrigatório |  | Selecionar uma das 3 opções para o emitente: o Prestador /Fornecedor o Tomador/Adquirente o Intermediário |
| DPS (Declaração de Prestação de Serviço) é um documento de posse e responsabilidade do contribuinte, que deverá ser gerado manualmente ou por alguma aplicação adquirida, possuindo uma numeração sequencial crescente e devendo ser convertido em NFS-e no prazo estipulado pela legislação tributária municipal. Este documento atende também àqueles contribuintes que, porventura, não dispõem de infraestrutura de conectividade em tempo integral, podendo gerar os documentos e enviá-los, em lote, para processamento e geração das respectivas NFS-e. Para que as DPS possam fazer parte de um lote a ser enviado para geração das NFS-e correspondentes, é necessário que o contribuinte possua uma aplicação instalada em seus computadores (desenvolvida particularmente seguindo as especificações disponibilizadas pelo Comitê Gestor da NFS-e). Mais informações sobre DPS podem ser consultadas diretamente no site O que é DPS? — Portal da Nota Fiscal de Serviço eletrônica. |  |  |  |  |  |
| ou | O número e a série da DPS são campos | Checkbox | Opcional | Clicar se a opção for informar a DPS. |  |

<!-- figura 2a6f0a17e9cd -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Tela: opção de preencher as informações IBS/CBS
>
> Aviso: "O Sistema Nacional da NFS-e **permite** preencher as informações de IBS/CBS na emissão de NFS-e cuja **data de competência seja igual ou posterior à 01/01/2026**.
> **É obrigatório** preencher as informações de IBS/CBS na emissão de NFS-e cuja **data de competência seja igual ou posterior à 31/08/2026**."
>
> `Preencher as informações IBS/CBS?*`: Sim (marcada); Não.

<!-- figura 02be699cbaf3 -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Tela: pergunta sobre o papel do emitente
>
> `Você irá emitir esta NFS-e como?*`: Prestador/Fornecedor; Tomador/Adquirente; Intermediário.

<!-- figura 02be699cbaf3 -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Tela: pergunta sobre o papel do emitente
>
> `Você irá emitir esta NFS-e como?*`: Prestador/Fornecedor; Tomador/Adquirente; Intermediário.


<!-- página 24 -->

|  | obrigatórios de controle da DPS que ajudam a identificar unicamente uma DPS. Em geral, campos são gerados automaticamente pelo sistema para cada emitente de NFS-e. No entanto, existem situações em que o emitente ainda necessita controlá-los ou deverá informá- los manualmente. O sistema emissor permite que o emitente possa informar o número de série (transcrever o número de série) que foi repassado ao não emitente da NFS-e. |  |  |  |
| --- | --- | --- | --- | --- |
| Série | Informação sobre a série da DPS. | Numérico | Obrigatório | Incluir a série da DPS. Deve ser um número entre 80.000 e 89.999, de acordo com a regra “Faixas de utilização da série da DPS”, descrita no ANEXO_I-SEFIN_ADN- DPS_NFSe-SNNFSe-v1.01- 20260209 |
| Número da DPS | Número da DPS | Numérico | Obrigatório | Incluir o número da DPS |


<!-- página 25 -->

| EMITENTE DA NFS-E |  |  |  |  |
| --- | --- | --- | --- | --- |
| CPF/CNPJ | Informação do NI (CPF/CNPJ) do emitente | Numérico | Obrigatório | Este campo é recuperado dos cadastros RFB ou CNC conforme convênio do município |
| Nome | Informação sobre o nome ou Razão Social do emitente | Texto | Obrigatório | Este campo é recuperado dos cadastros RFB ou CNC conforme convênio do município |
| Município | Informação sobre o nome do município do emitente | Combo | Obrigatório | Este campo é recuperado dos cadastros RFB ou CNC conforme convênio do município. O município do emitente da NFS-e será preenchido automaticamente, e corresponde ao código do município emissor (cLocEmi) informado na NFS-e. De acordo com as regras de negócio. |
| Indicador Municipal | Informação do indicador (inscrição) Municipal do emitente | Combo | Obrigatório | Caso haja, este campo é recuperado do cadastro CNC, conforme convênio do município. |
| Opção no Simples Nacional | Informa se o contribuinte emitente é ou não optante pelo Simples Nacional | Texto | De acordo com as regras de negócio | Este campo é recuperado dos cadastros RFB. |
| Regime de Apuração dos Tributos no Simples Nacional (para optantes do Simples Nacional) |  |  |  |  |


<!-- página 26 -->

| A depender da opção realizada neste campo, os campos da Tributação Municipal (ISSQN) serão ou não habilitados para preenchimento. |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | Informação se o regime de apuração dos tributos federais e municipal serão realizados pelo SN ou pela NFS-e | Combo | De acordo com as regras de negócio | Selecionar o regime de apuração dos tributos federais e municipal, conforme o enquadramento do emitente. |
| Telefone | Informação do número do telefone do emitente. | Número | Opcional | Este campo é recuperado dos cadastros RFB ou CNC conforme convênio do município. Quando ausente nos cadastros oficiais, este campo é recuperado das informações complementares do emitente, preenchidas no menu Configurações |
| E-mail | Informação do endereço do e- mail do emitente. | Endereço de e-mail | Opcional | Este campo é recuperado dos cadastros RFB ou CNC conforme convênio do município. Quando ausente nos cadastros oficiais, este campo é recuperado das informações complementares do emitente, preenchidas no menu Configurações |
| CEP | Informação do número do CEP | Número | Obrigatório | Este campo é recuperado dos cadastros RFB ou CNC |

<!-- figura e8726e7f38ff -->

> **[Figura, página 26, descrita em texto a partir da imagem]**
>
> Tela: lista "Regime de Apuração dos Tributos no Simples Nacional*"
>
> Valor exibido: "Regime de apuração dos tributos federais e municipal pela NFS-e conforme respectivas legislações federal e municipal de cada tributo". Opções:
> - Selecione...
> - Regime de apuração dos tributos federais e municipal pelo Simples Nacional
> - Regime de apuração dos tributos federais pelo Simples Nacional e o ISSQN pela NFS-e conforme respectiva legislação municipal do tributo
> - Regime de apuração dos tributos federais e municipal pela NFS-e conforme respectivas legislações federal e municipal de cada tributo


<!-- página 27 -->

|  |  |  |  | conforme convênio do município |
| --- | --- | --- | --- | --- |
| Logradouro | Informação do nome do logradouro | Texto | Obrigatório | Este campo é recuperado dos cadastros RFB ou CNC conforme convênio do município |
| Número | Informação do número do logradouro | Texto | Obrigatório | Este campo é recuperado dos cadastros RFB ou CNC conforme convênio do município |
| Complemento | Preencher com o complemento do logradouro | Texto | Opcional | - |
| Bairro | Preencher com o nome do bairro | Texto | Obrigatório | Este campo é recuperado dos cadastros RFB ou CNC conforme convênio do município |
| COMPRAS GOVERNAMENTAIS – Deve-se informar se a prestação/fornecimento de serviço se trata de uma compra governamental. Para emissões com destaque de IBS/CBS, as informações referentes a compras governamentais devem ser preenchidas. Quando informado “Sim”, o endereço do Tomador/Adquirente será configurado para “Brasil” obrigatoriamente. |  |  |  |  |
| Compras Governamentais | Campo para informação de se a operação se trata de uma compra governamental | CheckBox | Obrigatório | Selecionar uma das 2 opções para o emitente: o Sim o Não |
|  | Selecionando “Sim”, deve-se informar o tipo de ente governamental | Combo | Obrigatório | Selecionar o ente governamental, dentre as opções: o União o Estado o Distrito Federal |

<!-- figura 7e92f0d6ea05 -->

> **[Figura, página 27, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, seção "Compras Governamentais"
>
> - "A operação se trata de uma compra governamental?" (ícone de ajuda): Sim / Não (marcado: **Não**)

<!-- figura a874c67f13f4 -->

> **[Figura, página 27, descrita em texto a partir da imagem]**
>
> Tela: compra governamental e tipo de ente
>
> "A operação se trata de uma compra governamental?": Sim (marcada); Não. Lista `Tipo de ente governamental`: Selecione..., União, Estado, Distrito Federal, Município.


<!-- página 28 -->

|  |  |  |  | o Município |
| --- | --- | --- | --- | --- |
| TOMADOR/ADQUIRENTE DO SERVIÇO - Podem ser informadas 3 opções relativas à localização do Tomador/Adquirente: Brasil ou Exterior ou Tomador/Adquirente não informado. A depender da opção feita, os campos para preenchimento vão sendo ajustados. Para determinados Códigos de Tributação Nacional a serem preenchidos no passo 2 (Serviço), o preenchimento do Tomador/Adquirente do serviço é obrigatório, pois define o Local de Incidência do ISSQN (Lei Complementar 116/2003). Verificar a planilha MUN.INCID_INFO.SERV. do AnexoI-LeiautesRN_DPS_NFSe-SNNFSe. Caso o emitente da NFS-e seja o Tomador/Adquirente ou Intermediário, as informações a serem prestadas serão as do PRESTADOR DO SERVIÇO. |  |  |  |  |
|  | Opção para informar onde está localizado o estabelecimento/d omicílio do Tomador/Adquiren te. | CheckBox | Obrigatório | Marcar uma das 3 opções disponíveis. o Brasil o Exterior o Tomador/Adquirente não informado o |
| Tomador/Adquirente não informado - Caso esta opção seja marcada, nenhum campo será exibido para preenchimento posterior. |  |  |  |  |
| Tomador/Adquirente no Brasil – Caso esta opção seja marcada, os campos a serem disponibilizados referem-se a informações de uma pessoa física ou jurídica domiciliada no Brasil. |  |  |  |  |

<!-- figura f224f9c0bfbe -->

> **[Figura, página 28, descrita em texto a partir da imagem]**
>
> Tela: TOMADOR/ADQUIRENTE DO SERVIÇO - localização
>
> "Onde está localizado o estabelecimento/domicílio?*": Brasil (marcada); Exterior; Tomador/Adquirente não informado.

<!-- figura f224f9c0bfbe -->

> **[Figura, página 28, descrita em texto a partir da imagem]**
>
> Tela: TOMADOR/ADQUIRENTE DO SERVIÇO - localização
>
> "Onde está localizado o estabelecimento/domicílio?*": Brasil (marcada); Exterior; Tomador/Adquirente não informado.

<!-- figura d0f1e537db15 -->

> **[Figura, página 28, descrita em texto a partir da imagem]**
>
> Tela: TOMADOR/ADQUIRENTE DO SERVIÇO - localização
>
> "Onde está localizado o estabelecimento/domicílio?*": Brasil (marcada); Exterior; Tomador/Adquirente não informado.


<!-- página 29 -->

| CPF/CNPJ | Informação do CPF/CNPJ do tomador/adquiren te | Numérico | Obrigatório | Incluir o CPF/CNPJ do tomador/adquirente. Pode-se recuperar os dados dos últimos tomadores/ adquirentes clicando em |
| --- | --- | --- | --- | --- |
| Indicador Municipal | Informação do Indicador (Inscrição) Municipal do tomador/adquiren te | Numérico | Obrigatório | Preencher com o indicador (inscrição) municipal do tomador/adquirente, caso haja. |
| Nome/Razão Social | Informação do nome ou Razão Social do tomador/adquiren te | Texto | Obrigatório | Este campo é recuperado dos cadastros RFB conforme convênio do município |
| Telefone | Informação do número do telefone do tomador/adquiren te | Número | Opcional | Incluir número do telefone do tomador/adquirente |
| E-mail | Informação do endereço do e- mail cadastrado como contato no município | Endereço de e-mail | Opcional | Incluir o endereço de e-mail do tomador/adquirente |

<!-- figura 724492418925 -->

> **[Figura, página 29, descrita em texto a partir da imagem]**
>
> Tela: TOMADOR/ADQUIRENTE DO SERVIÇO no Brasil
>
> Opção `Brasil` marcada (Exterior; Tomador/Adquirente não informado). Campos `CPF/CNPJ*` (com botões de busca e de pessoas), `Indicador Municipal`, `Nome/Razão Social*` (desabilitado), `Telefone`, `E-mail`; caixa `Informar endereço`.


<!-- página 30 -->

| Endereço Tomador/Adquirente no Brasil Obs.: As informações dos campos a seguir são recuperadas dos cadastros RFB, quando o tomador/adquirente for um CNPJ, podendo-se alterá-las. |  |  |  |  |
| --- | --- | --- | --- | --- |
| CEP | Informação do número do CEP | Número | Obrigatório | Incluir o CEP do endereço |
| Município | Informação do nome do município ao qual pertence o tomador no Brasil | Texto | Obrigatório | Este campo é recuperado da tabela TOM de acordo com o CEP informado |
| Bairro | Informação do nome do bairro | Texto | Obrigatório | Este campo é recuperado da tabela TOM de acordo com o CEP informado |
| Logradouro | Informação do nome do logradouro | Texto | Obrigatório | Este campo é recuperado da tabela TOM de acordo com o CEP informado |
| Número | Informação do número do logradouro | Texto | Obrigatório | Incluir o número do logradouro |
| Complemento | Informação do complemento do logradouro | Texto | Opcional | Incluir o complemento do logradouro |
| Tomador/Adquirente do Serviço no Exterior - Caso esta opção seja marcada, os campos a serem disponibilizados referem-se a informações específicas de outros países para uma pessoa física ou jurídica domiciliada fora do Brasil. |  |  |  |  |


<!-- página 31 -->

|  | Informação se haverá ou não a informação do NIF (Número de Identificação Fiscal – número fornecido pelo órgão de administração tributária do exterior e que identifica pessoa física ou jurídica externa ao Brasil (equivale ao CPF ou CNPJ, identificando a pessoa física ou jurídica no exterior). | CheckBox | Obrigatório | Selecionar uma das 2 opções disponíveis: o Sim o Não |
| --- | --- | --- | --- | --- |
|  | Opção para o caso de o NIF não ser informado | CheckBox | Obrigatório | Selecionar a opção “Não”. Nesse caso, deve-se informar o motivo da não informação do NIF. |
|  | Informação sobre o motivo da não informação do NIF | Checkbox | Obrigatório | Selecionar uma das duas opções: o Dispensado do NIF ou |

<!-- figura d16aa4b63fab -->

> **[Figura, página 31, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, seção "Tomador/Adquirente do Serviço" (exterior)
>
> - "Onde está localizado o estabelecimento/domicílio?" *: Brasil / **Exterior** (marcado) / Tomador/Adquirente não informado
> - "O NIF será informado?" * (ajuda): Sim / Não
> - Nome/Razão Social *; Telefone; E-mail; Logradouro *; Número *; Complemento; Bairro *; Cidade *; Código de Endereçamento Postal *; Estado, província ou região *; País * (lista, Selecione...)

<!-- figura 11d2eef17732 -->

> **[Figura, página 31, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, pergunta sobre o NIF
>
> - "O NIF será informado?" * (ajuda): Sim / Não (nenhum marcado)

<!-- figura 7ffd858ac36e -->

> **[Figura, página 31, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, NIF não informado e motivo
>
> - "O NIF será informado?" * (ajuda): Sim / Não (marcado: **Não**)
> - "Motivo da não informação do NIF" * (lista aberta):
>   - Selecione...
>   - Dispensado do NIF
>   - Não exigência do NIF


<!-- página 32 -->

|  |  |  |  | o Não exigência do NIF |
| --- | --- | --- | --- | --- |
| NIF | Informação do número de identificação internacional | Numérico | Obrigatório | Incluir o NIF do tomador/adquirente Pode-se recuperar o NIF informado dos últimos tomadores em |
| Nome/Razão Social | Nome ou Razão Social do tomador/adquiren te | Texto | Obrigatório | Preencher com o Nome/Razão Social do tomador/adquirente |
| Telefone | Número do telefone do tomador/adquiren te | Número | Opcional | Preencher com número do telefone do tomador/adquirente |
| E-mail | Endereço do e- mail cadastrado como contato no município | Endereço de e-mail | Opcional | Preencher com o endereço de e-mail do tomador/adquirente |
| Endereço do Tomador/Adquirente no Exterior |  |  |  |  |
| Logradouro | Informação do nome do logradouro no exterior | Texto | Obrigatório | Preencher com o logradouro no exterior |
| Número | Informação do número do logradouro no exterior | Texto | Obrigatório | Preencher com o número do logradouro no exterior |
| Complemento | Informação do complemento do logradouro no exterior | Texto | Opcional | Preencher com o complemento do logradouro no exterior |
| Bairro | Informação do nome do bairro no | Texto | Obrigatório | Preencher com o bairro no exterior |

<!-- figura 172bd2a1d377 -->

> **[Figura, página 32, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, NIF informado
>
> - "O NIF será informado?" * (ajuda): Sim / Não (marcado: **Sim**)
> - `NIF` * (campo de texto, com botão de ícone de pessoas ao lado)


<!-- página 33 -->

|  | exterior |  |  |  |
| --- | --- | --- | --- | --- |
| Cidade | Informação do nome da cidade no exterior | Texto | Obrigatório | Preencher com o nome da cidade no exterior |
| Código de Endereçamento Postal | Informação do código de endereçamento postal do endereço no exterior | Caracter | Obrigatório | Preencher com o código de endereçamento postal do endereço no exterior |
| Estado, província ou região | Informação do nome do Estado, província ou região no exterior | Texto | Obrigatório | Preencher com o nome do Estado, província ou região no exterior |
| País | Informação do nome do País | Combo | Obrigatório | Selecionar um dos países da lista TAB.PAIS_ISO2 do Anexo_A-Municipio_IBGE- Paises_ISO2-V1.00-Snnfse- 20251210. |
| DESTINATÁRIO DO SERVIÇO – Podem ser informadas 2 opções: “Sim”, para quando o Destinatário do Serviço é o próprio Tomador/Adquirente; ou “Não”, para quando o Destinatário do Serviço é uma pessoa física ou jurídica diversa do Tomador/Adquirente. A depender da opção feita, os campos a serem preenchidos serão disponibilizados na tela. Se a data de competência informada for anterior a 01/01/2027, esta opção somente será habilitada quando selecionado “Sim” na informação geral “Preencher as informações IBS/CBS?” |  |  |  |  |
|  | Opção para o caso de o Destinatário do serviço ser o próprio tomador/adquiren te informado | Combo | Obrigatório | Selecionar a opção “Sim”. Nesse caso, não há campos adicionais para preenchimento. |

<!-- figura 4f4d7511c16c -->

> **[Figura, página 33, descrita em texto a partir da imagem]**
>
> Tela: DESTINATÁRIO DO SERVIÇO
>
> "Para fins de apuração do IBS/CBS, o destinatário é o próprio adquirente?": Sim (marcada); Não.

<!-- figura 5f0733291f76 -->

> **[Figura, página 33, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, seção "Destinatário do Serviço" (destinatário é o adquirente)
>
> - "Para fins de apuração do IBS/CBS, o destinatário é o próprio adquirente?" (ajuda): **Sim** (marcado, com caixa vermelha) / Não


<!-- página 34 -->

|  | Opção para o caso de o Destinatário do serviço não ser o próprio tomador /adquirente informado | Combo | Obrigatório | Caso selecione “Não” na opção anterior, deve-se selecionar uma das 2 opções disponíveis para a localização do Destinatário: o Brasil o Exterior |
| --- | --- | --- | --- | --- |
| Destinatário no Brasil – Caso esta opção seja marcada, os campos a serem disponibilizados referem-se a informações de uma pessoa física ou jurídica domiciliada no Brasil. |  |  |  |  |
| CPF/CNPJ | Informação do CPF/CNPJ do destinatário | Numérico | Obrigatório | Incluir o CPF/CNPJ do destinatário. Pode-se recuperar os dados dos últimos destinatários clicando em |
| Indicador Municipal | Informação do Indicador (Inscrição) Municipal do destinatário | Numérico | Obrigatório | Preencher com o indicador (inscrição) municipal do destinatário |
| Nome/Razão Social | Informação do nome ou Razão Social do destinatário | Texto | Obrigatório | Este campo é recuperado dos cadastros RFB ou CNC conforme convênio do município |
| Telefone | Informação do número do telefone do destinatário | Número | Opcional | Incluir número do telefone do destinatário |
| E-mail | Informação do endereço do e- | Endereço de e-mail | Opcional | Incluir o endereço de e-mail do destinatário |

<!-- figura e86b4d43db0b -->

> **[Figura, página 34, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, seção "Destinatário do Serviço" (destinatário diferente do adquirente)
>
> - "Para fins de apuração do IBS/CBS, o destinatário é o próprio adquirente?" (ajuda): Sim / **Não** (marcado, com caixa vermelha)
> - "Onde está localizado o estabelecimento/domicílio?": Brasil (marcado) / Exterior

<!-- figura 001fc3f286a8 -->

> **[Figura, página 34, descrita em texto a partir da imagem]**
>
> Tela: dados de pessoa no Brasil
>
> "Onde está localizado o estabelecimento/domicílio?": Brasil (marcada); Exterior. Campos `CPF/CNPJ` (botões de busca e de pessoas), `Indicador Municipal`, `Nome/Razão Social` (desabilitado), `Telefone`, `E-mail`; caixa `Informar endereço`.


<!-- página 35 -->

|  | mail cadastrado como contato no município |  |  |  |
| --- | --- | --- | --- | --- |
| Endereço do Destinatário no Brasil Obs.: As informações dos campos a seguir são recuperadas dos cadastros RFB, quando o destinatário for um CNPJ, podendo-se alterá-las. |  |  |  |  |
| CEP | Informação do número do CEP | Número | Obrigatório | Incluir o CEP do endereço |
| Município | Informação do nome do município ao qual pertence o destinatário no Brasil | Texto | Obrigatório | Este campo é recuperado da tabela TOM de acordo com o CEP informado |
| Bairro | Informação do nome do bairro | Texto | Obrigatório | Este campo é recuperado da tabela TOM de acordo com o CEP informado |
| Logradouro | Informação do nome do logradouro | Texto | Obrigatório | Este campo é recuperado da tabela TOM de acordo com o CEP informado |
| Número | Informação do número do logradouro | Texto | Obrigatório | Incluir o número do logradouro |
| Complemento | Informação do complemento do logradouro | Texto | Opcional | Incluir o complemento do logradouro |
| Destinatário do Serviço no Exterior - Caso esta opção seja marcada, os campos a serem disponibilizados referem-se a informações específicas de outros países para uma pessoa física ou jurídica domiciliada fora do Brasil. |  |  |  |  |


<!-- página 36 -->

|  | Opção se haverá ou não a informação do NIF (Número de Identificação Fiscal – número fornecido pelo órgão de administração tributária do exterior e que identifica pessoa física ou jurídica externa ao Brasil (equivale ao CPF ou CNPJ, identificando a pessoa física ou jurídica no exterior). | CheckBox | Obrigatório | Selecionar uma das 2 opções disponíveis: o Sim o Não |
| --- | --- | --- | --- | --- |
|  | Opção para o caso de o NIF não ser informado | CheckBox | Obrigatório | Selecionar a opção “Não”. Nesse caso, deve-se informar o motivo da não informação do NIF. |
|  | Informação sobre o motivo da não informação do NIF | Checkbox | Obrigatório | Selecionar uma das duas opções: o Dispensado do NIF ou o Não exigência do NIF |

<!-- figura acacc4a75f0c -->

> **[Figura, página 36, descrita em texto a partir da imagem]**
>
> Tela: dados de pessoa no exterior
>
> "Onde está localizado o estabelecimento/domicílio?": Brasil; Exterior (marcada). "O NIF será informado?": Sim; Não. Campos `Nome/Razão Social`, `Telefone`, `E-mail`, `Logradouro`, `Número`, `Complemento`, `Bairro`, `Cidade`, `Código de Endereçamento Postal`, `Estado, província ou região`, `País` (lista).

<!-- figura 11d2eef17732 -->

> **[Figura, página 36, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, pergunta sobre o NIF
>
> - "O NIF será informado?" * (ajuda): Sim / Não (nenhum marcado)

<!-- figura 7ffd858ac36e -->

> **[Figura, página 36, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, NIF não informado e motivo
>
> - "O NIF será informado?" * (ajuda): Sim / Não (marcado: **Não**)
> - "Motivo da não informação do NIF" * (lista aberta):
>   - Selecione...
>   - Dispensado do NIF
>   - Não exigência do NIF


<!-- página 37 -->

| NIF | Informação do número de identificação internacional | Numérico | Obrigatório | Incluir o NIF do destinatário Pode-se recuperar o NIF informado dos últimos destinatários em |
| --- | --- | --- | --- | --- |
| Nome/Razão Social | Nome ou Razão Social do destinatário | Texto | Obrigatório | Preencher com o Nome/Razão Social do destinatário |
| Telefone | Número do telefone do destinatário | Número | Opcional | Preencher com número do telefone do destinatário |
| E-mail | Endereço do e- mail cadastrado como contato no município | Endereço de e-mail | Opcional | Preencher com o endereço de e-mail do destinatário |
| Endereço do Destinatário no Exterior |  |  |  |  |
| Logradouro | Informação do nome do logradouro no exterior | Texto | Obrigatório | Preencher com o logradouro no exterior |
| Número | Informação do número do logradouro no exterior | Texto | Obrigatório | Preencher com o número do logradouro no exterior |
| Complemento | Informação do complemento do logradouro no exterior | Texto | Opcional | Preencher com o complemento do logradouro no exterior |
| Bairro | Informação do nome do bairro no exterior | Texto | Obrigatório | Preencher com o bairro no exterior |
| Cidade | Informação do nome da cidade no exterior | Texto | Obrigatório | Preencher com o nome da cidade no exterior |

<!-- figura 172bd2a1d377 -->

> **[Figura, página 37, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, NIF informado
>
> - "O NIF será informado?" * (ajuda): Sim / Não (marcado: **Sim**)
> - `NIF` * (campo de texto, com botão de ícone de pessoas ao lado)


<!-- página 38 -->

| Código de Endereçamento Postal | Informação do código de endereçamento postal do endereço no exterior | Caracter | Obrigatório | Preencher com o código de endereçamento postal do endereço no exterior |
| --- | --- | --- | --- | --- |
| Estado, província ou região | Informação do nome do Estado, província ou região no exterior | Texto | Obrigatório | Preencher com o nome do Estado, província ou região no exterior |
| País | Informação do nome do País | Combo | Obrigatório | Selecionar um dos países da lista TAB.PAIS_ISO2 do Anexo_A-Municipio_IBGE- Paises_ISO2-V1.00-Snnfse- 20251210. |
| INTERMEDIÁRIO DO SERVIÇO – Podem ser informadas 3 opções relativas à localização do Intermediário: Brasil, Exterior ou Intermediário não informado. A depender da opção feita, os campos a serem preenchidos serão disponibilizados na tela. Caso o emitente da NFS-e seja o Intermediário, as informações a serem prestadas serão as do TOMADOR/ADQUIRENTE DO SERVIÇO. |  |  |  |  |
|  | Opção para informar se há um intermediário e onde ele está localizado. | CheckBox | Obrigatório | Deve-se marcar uma das 3 opções. o Brasil o Exterior o Intermediário não informado |
| Intermediário não informado – Caso esta opção seja marcada, nenhum campo será exibido para preenchimento posterior. |  |  |  |  |

<!-- figura eaf1c830fa71 -->

> **[Figura, página 38, descrita em texto a partir da imagem]**
>
> Tela: INTERMEDIÁRIO DO SERVIÇO - localização
>
> "Onde está localizado o estabelecimento/domicílio?*": Brasil; Exterior; Intermediário não informado (marcada).

<!-- figura eaf1c830fa71 -->

> **[Figura, página 38, descrita em texto a partir da imagem]**
>
> Tela: INTERMEDIÁRIO DO SERVIÇO - localização
>
> "Onde está localizado o estabelecimento/domicílio?*": Brasil; Exterior; Intermediário não informado (marcada).


<!-- página 39 -->

| Intermediário no Brasil – Caso esta opção seja marcada, os campos a serem disponibilizados referem-se a informações de uma pessoa física ou jurídica domiciliada no Brasil. |  |  |  |  |
| --- | --- | --- | --- | --- |
| CPF/CNPJ | CPF/CNPJ do intermediário | Numérico | Obrigatório | Preencher com o CPF/CNPJ do intermediário |
| Indicador Municipal | Indicador (Inscrição) Municipal do intermediário | Numérico | Opcional | Preencher com o indicador (inscrição) municipal do intermediário |
| Nome/Razão Social | Nome ou Razão Social do intermediário | Texto | Obrigatório | Este campo é recuperado dos cadastros RFB ou CNC conforme convênio do município |
| Telefone | Número do telefone do intermediário | Número | Opcional | Preencher com número do telefone do intermediário |
| E-mail | Endereço do e- mail cadastrado como contato no município | Endereço de e-mail | Opcional | Preencher com o endereço de e-mail do intermediário |
| Endereço Intermediário no Brasil Obs.: As informações dos campos a seguir são recuperadas dos cadastros RFB, quando o intermediário for um CNPJ, podendo-se alterá-las. |  |  |  |  |

<!-- figura eaf1c830fa71 -->

> **[Figura, página 39, descrita em texto a partir da imagem]**
>
> Tela: INTERMEDIÁRIO DO SERVIÇO - localização
>
> "Onde está localizado o estabelecimento/domicílio?*": Brasil; Exterior; Intermediário não informado (marcada).

<!-- figura a57217cb1f98 -->

> **[Figura, página 39, descrita em texto a partir da imagem]**
>
> Tela: Intermediário do serviço (* obrigatório)
>
> - Onde está localizado o estabelecimento/domicílio? *: Brasil (marcado); Exterior; Intermediário não informado.
> - CPF/CNPJ *, com os botões de pesquisar e de escolher entre pessoas.
> - Indicador Municipal.
> - Nome/Razão Social * (campo desabilitado, em cinza).
> - Telefone.
> - E-mail.
> - Caixa de marcar: Informar endereço.


<!-- página 40 -->

| CEP | Informação do número do CEP | Número | Obrigatório | Preencher com o CEP do endereço |
| --- | --- | --- | --- | --- |
| Município | Informação do nome do município ao qual pertence o intermediário no Brasil | Texto | Obrigatório | Este campo é recuperado da tabela TOM de acordo com o CEP informado |
| Bairro | Informação do nome do bairro | Texto | Obrigatório | Este campo é recuperado da tabela TOM de acordo com o CEP informado |
| Logradouro | Informação do nome do logradouro | Texto | Obrigatório | Este campo é recuperado da tabela TOM de acordo com o CEP informado |
| Número | Informação do número do logradouro | Texto | Obrigatório | Preencher com o número do logradouro |
| Complemento | Informação do complemento do logradouro | Texto | Opcional | Preencher com o complemento do logradouro |
| Intermediário do Serviço no Exterior - Caso esta opção seja marcada, os campos a serem disponibilizados referem-se a informações específicas de outros países para uma pessoa física ou jurídica domiciliada fora do Brasil. |  |  |  |  |

<!-- figura 8ef192cb8b78 -->

> **[Figura, página 40, descrita em texto a partir da imagem]**
>
> Tela: INTERMEDIÁRIO DO SERVIÇO no exterior
>
> Opção `Exterior` marcada (Brasil; Intermediário não informado). "O NIF será informado?*": Sim; Não. Campos `Nome/Razão Social*`, `Telefone`, `E-mail`, `Logradouro*`, `Número*`, `Complemento`, `Bairro*`, `Cidade*`, `Código de Endereçamento Postal*`, `Estado, província ou região*`, `País*` (lista).


<!-- página 41 -->

|  | Opção se haverá ou não a informação do NIF (Número de Identificação Fiscal – número fornecido pelo órgão de administração tributária do exterior e que identifica pessoa física ou jurídica externa ao Brasil (equivale ao CPF ou CNPJ, identificando a pessoa física ou jurídica no exterior). | CheckBox | Obrigatório | Selecionar uma das 2 opções disponíveis: o Sim o Não |
| --- | --- | --- | --- | --- |
|  | Opção para o caso de o NIF não ser informado | CheckBox | Obrigatório | Selecionar a opção “Não”. Nesse caso, deve-se informar o motivo da não informação do NIF. |
|  | Informação sobre o motivo da não informação do NIF | Checkbox | Obrigatório | Selecionar uma das duas opções: o Dispensado do NIF ou o Não exigência do NIF |
| NIF | Informação do número de identificação internacional | Numérico | Obrigatório | Incluir o NIF do tomador/adquirente. Pode recuperar o NIF informado dos últimos Intermediários |
| Nome/Razão Social | Nome ou Razão Social do intermediário | Texto | Obrigatório | Preencher com o Nome/Razão Social do intermediário |

<!-- figura 11d2eef17732 -->

> **[Figura, página 41, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, pergunta sobre o NIF
>
> - "O NIF será informado?" * (ajuda): Sim / Não (nenhum marcado)

<!-- figura 7ffd858ac36e -->

> **[Figura, página 41, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, NIF não informado e motivo
>
> - "O NIF será informado?" * (ajuda): Sim / Não (marcado: **Não**)
> - "Motivo da não informação do NIF" * (lista aberta):
>   - Selecione...
>   - Dispensado do NIF
>   - Não exigência do NIF

<!-- figura 172bd2a1d377 -->

> **[Figura, página 41, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, NIF informado
>
> - "O NIF será informado?" * (ajuda): Sim / Não (marcado: **Sim**)
> - `NIF` * (campo de texto, com botão de ícone de pessoas ao lado)


<!-- página 42 -->

| Telefone | Número do telefone do intermediário | Número | Opcional | Preencher com número do telefone do intermediário |
| --- | --- | --- | --- | --- |
| E-mail | Endereço do e- mail cadastrado como contato no município | Endereço de e-mail | Opcional | Preencher com o endereço de e-mail do intermediário |
| Endereço do Intermediário no Exterior |  |  |  |  |
| Logradouro | Informação do nome do logradouro no exterior. | Texto | Obrigatório | Preencher com o logradouro no exterior |
| Número | Informação do número do logradouro no exterior | Texto | Obrigatório | Preencher com o número do logradouro no exterior |
| Complemento | Informação do complemento do logradouro no exterior | Texto | Opcional | Preencher com o complemento do logradouro no exterior |
| Bairro | Informação do nome do bairro no exterior | Texto | Obrigatório | Preencher com o bairro no exterior |
| Cidade | Informação do nome da cidade no exterior | Texto | Obrigatório | Preencher com o nome da cidade no exterior |
| Código de Endereçamento Postal | Informação do código de endereçamento postal do endereço no exterior | Caracter | Obrigatório | Preencher com o código de endereçamento postal do endereço no exterior |
| Estado, província ou | Informação do nome do Estado, | Texto | Obrigatório | Preencher com o nome do Estado, província ou região |


<!-- página 43 -->

| região | província ou região no exterior |  |  | no exterior |
| --- | --- | --- | --- | --- |
| País | Informação do nome do País | Combo | Obrigatório | Selecionar um dos países da lista TAB.PAIS_ISO2 do Anexo_A-Municipio_IBGE- Paises_ISO2-V1.00-Snnfse- 20251210. |

Após o preenchimento dos campos da etapa “Pessoas”, clicar em .

4.1.2. PASSO 2 – Serviço

<!-- figura d1cd04d062b0 -->

> **[Figura, página 43, descrita em texto a partir da imagem]**
>
> Tela: barra de etapas da emissão
>
> Etapas `Pessoas` (concluída), `Serviço` (atual), `Valores`, `Emitir NFS-e`.

Tela para preenchimento do(s) serviço(s) prestado(s) pela pessoa física ou jurídica emitente da

NFS-e.

A obrigatoriedade dos campos da tabela, bem como as regras de negócio aplicadas para cada

um deles, estão dispostas na planilha de leiaute DPS e RN DPS descrita abaixo. Após o

preenchimento dos campos, clicar em .

<!-- figura 2f37b0a51057 -->

> **[Figura, página 43, descrita em texto a partir da imagem]**
>
> Tela: passo Serviço da emissão (* obrigatório)
>
> Passos: Pessoas (feito); Serviço (atual); Valores; Emitir NFS-e.
>
> Local do fornecimento/prestação do serviço:
>
> - País * (Brasil, desabilitado)
> - Município *
>
> Serviço/fornecimento prestado:
>
> - Código de Tributação Nacional * (desabilitado)
> - O serviço/fornecimento prestado é um caso de: imunidade, exportação de serviço ou não incidência do ISSQN? *: Não; Sim
> - Item da NBS correspondente ao serviço/fornecimento prestado * (desabilitado)


<!-- página 44 -->

<!-- figura b5ed46ca54ae -->

> **[Figura, página 44, descrita em texto a partir da imagem]**
>
> Tela: campos tributários do serviço
>
> `Código de Situação Tributária*`, `Código de Classificação Tributária*`, `Código indicador da operação*` (listas), `Descrição do Serviço/Fornecimento*` (texto).

<!-- figura f39e185a6f69 -->

> **[Figura, página 44, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, seção "Informações Complementares" (documento de referência obrigatório)
>
> - "Número do documento de responsabilidade técnica" (texto)
> - "Documento de referência" * (texto)
> - "Informações complementares" (área de texto; contador "Total de caracteres: 0 / 20[00]", cortado)
> - "Número do Pedido, Ordem de Compra, Ordem de Serviço ou Projeto que autorize a prestação do serviço/fornecimento em operações B2B" (texto)

|  | Campo |  |  | Descrição |  |  | Tipo |  |  | Ocorrência |  |  | Ação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LOCAL DO FORNECIMENTO/PRESTAÇÃO DO SERVIÇO |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| País |  |  | Informação sobre o país onde ocorreu a conclusão do serviço prestado |  |  | Combo |  |  | Obrigatório |  |  | Selecionar um dos países da lista constantes da TAB.PAIS_ISO2 do Anexo_A- Municipio_IBGE- Paises_ISO2-V1.00- Snnfse-20251210. |  |  |
| Município |  |  | Informação sobre o município onde ocorreu a conclusão do serviço prestado, quando o serviço for prestado no Brasil. |  |  | Combo |  |  | Obrigatório |  |  | Caso o país informado para a prestação do serviço seja “Brasil”, selecionar o município (digite pelo menos 3 caracteres para realizar a busca), onde |  |  |


<!-- página 45 -->

|  |  |  |  | ocorreu a conclusão do serviço prestado. |
| --- | --- | --- | --- | --- |
| SERVIÇO/FORNECIMENTO PRESTADO – Alguns campos relativos ao serviço/fornecimento prestado somente serão disponibilizados dependendo do Código de Tributação Nacional informado. Caso o Código de Tributação Nacional seja um dos casos de preenchimento obrigatório do Local da Prestação do serviço, deve-se informar o Tomador/Adquirente do serviço e o sistema exibirá a seguinte mensagem: Informando “Sim”, o sistema exibirá uma tela para inclusão dos dados do Tomador/Adquirente, a ser preenchido conforme explicado no passo anterior (Pessoas): |  |  |  |  |
| Códido de Tributação Nacional | Informação sobre o Código de Tributação Nacional do serviço prestado. | Combo | Obrigatório | Selecionar o Código de Tributação Nacional constante do Anexo_B- Nbs2- Lista_Servico_Nacional- Snnfse-V1.01-20260122 (digite pelo menos 3 caracteres para realizar a busca). |
| Código Complementar do Município (Caso o município tenha criado códigos complementares) | Informação sobre o Código Complementar Municipal do serviço prestado. | Combo | Obrigatório | Selecionar o código complementar dentre as opções listadas. |
| O serviço prestado é um caso de: imunidade, exportação de serviço | Informação se o serviço prestado é um caso de: | Combo | Obrigatório | Marcar uma das opções: |

<!-- figura b73f54dd560d -->

> **[Figura, página 45, descrita em texto a partir da imagem]**
>
> Tela: caixa de confirmação sobre o tomador
>
> "**Confirmação**: O Código de Tributação Nacional selecionado exige que o tomador do serviço seja informado. Deseja incluir as informações do tomador do serviço?" Botões `SIM`, `NÃO`.

<!-- figura dc4b8cc95dfc -->

> **[Figura, página 45, descrita em texto a partir da imagem]**
>
> Tela: janela INCLUIR/EDITAR TOMADOR DO SERVIÇO
>
> "Onde está localizado o estabelecimento/domicílio?*": Brasil; Exterior. Botões `Salvar`, `Cancelar`.


<!-- página 46 -->

| ou não incidência do ISSQN? | imunidade, exportação de serviço ou não incidência do ISSQN? |  |  | o Não o Sim |
| --- | --- | --- | --- | --- |
| Vários campos do terceiro passo (Valores) serão preenchidos a depender das opções feitas neste campo. Se a resposta for “Não”, nenhuma informação adicional será necessária. |  |  |  |  |
| Se a resposta for “sim”, outros campos abrirão para preenchimento. |  |  |  |  |
| Caso se tenha optado por “Sim” no campo anterior, deve-se informar se é um caso de: Imunidade, Exportação de Serviço ou Não incidência do ISSQN: |  |  |  |  |
|  | Informação se é um caso de “Imunidade” de tributação do ISSQN sobre o serviço prestado. | Combo | Obrigatório | Selecionar “Imunidade” caso seja a opção para não tributação do ISSQN sobre o serviço prestado. |
| Selecionar uma das opções do Tipo de Imunidade para não incidência de ISSQN. |  |  |  |  |

<!-- figura a5ae252efdee -->

> **[Figura, página 46, descrita em texto a partir da imagem]**
>
> Tela: pergunta de não tributação do ISSQN, resposta Não
>
> "O serviço prestado é um caso de: imunidade, exportação de serviço ou não incidência do ISSQN?*": Não (marcada); Sim.

<!-- figura eca2422ff12f -->

> **[Figura, página 46, descrita em texto a partir da imagem]**
>
> Tela: pergunta de não tributação do ISSQN, resposta Sim
>
> "O serviço prestado é um caso de: imunidade, exportação de serviço ou não incidência do ISSQN?*": Não; Sim (marcada).

<!-- figura 9fd736a83838 -->

> **[Figura, página 46, descrita em texto a partir da imagem]**
>
> Tela: lista do motivo da não tributação do ISSQN
>
> "Qual o motivo da não tributação do ISSQN sobre o serviço prestado?*": Selecione..., Imunidade, Exportação de Serviço, Não incidência.


<!-- página 47 -->

|  | Informação se é um caso de “Exportação de Serviço” de tributação do ISSQN sobre o serviço prestado. | Combo | Obrigatório | Selecionar “Exportação de Serviço” caso seja a opção para não tributação do ISSQN sobre o serviço prestado. |
| --- | --- | --- | --- | --- |
| O sistema exibirá a seguinte mensagem no painel: |  |  |  |  |
|  | Informação do país em que se verificou o resultado do serviço prestado | Combo | Obrigatório | Selecionar um dos países da lista constantes da TAB.PAIS_ISO2 do Anexo_A- Municipio_IBGE- Paises_ISO2-V1.00- Snnfse-20251210. |
|  | Informação se é um caso de “Não incidência” de tributação do ISSQN sobre o serviço prestado. Esta opção somente é possível se no campo “Código de Tributação Nacional” for informado o código 99.01.01 - Serviço sem incidência de | Combo | Obrigatório | Preenchimento automático quando no campo “Código de Tributação Nacional” for informado o código 99.01.01 - Serviço sem incidência de ISSQN e ICMS ou para códigos de serviço configurados como não incidência de ISSQN no painel municipal do |

<!-- figura f741565b1a90 -->

> **[Figura, página 47, descrita em texto a partir da imagem]**
>
> Tela: lista "Tipo de imunidade*"
>
> Opções visíveis (há barra de rolagem):
> - Selecione...
> - Patrimônio, renda ou serviços, uns dos outros (CF88, Art 150, VI, "a")
> - Templos de qualquer culto (CF88, Art 150, VI, "b")
> - Patrimônio, renda ou serviços dos partidos políticos, inclusive suas fundações, das entidades sindicais dos trabalhadores, das instituições de educação e de assistência social, sem fins lucrativos, atendidos os requisitos da lei (CF88, Art 150, VI, "c")
> - Livros, jornais, periódicos e o papel destinado a sua impressão (CF88, Art 150, VI, "d")

<!-- figura 285ef05f7c7e -->

> **[Figura, página 47, descrita em texto a partir da imagem]**
>
> Texto: quando há exportação de serviço para o ISSQN
>
> "Para efeitos do ISSQN, uma operação pode representar uma exportação de serviço quando:
> a) o serviço foi concluído no exterior; ou,
> b) o resultado dessa prestação é verificado no exterior.
>
> **Importante:** o prestador deverá possuir elementos de prova, a serem exibidos para o Fisco quando solicitado, de que os serviços foram executados de modo a atender uma demanda a ser satisfeita no mercado exterior, em favor do tomador que atue, como tal, naquele outro mercado."


<!-- página 48 -->

|  | ISSQN e ICMS ou para códigos de serviço configurados como não incidência de ISSQN no painel municipal do respectivo município. |  |  | respectivo município. |
| --- | --- | --- | --- | --- |
| IMPORTANTE: Se o “Código de Tributação Nacional” informado não for o 99.01.01 ou algum cadastrado no respectivo município como não incidência, o sistema não permitirá esta seleção e exibirá a seguinte mensagem: |  |  |  |  |
|  | Nome do Município de incidência do imposto. Este campo será exibido a depender do “Código de Tributação Nacional”. Por exemplo: 17.05.01 – Fornecimento de mão-de-obra, mesmo em caráter temporário, inclusive de empregados ou trabalhadores, avulsos ou temporários, contratados pelo prestador/ fornecedor de | Texto | Obrigatório | O Sistema Nacional NFS-e identifica a localidade de incidência do ISSQN conforme regras estabelecidas na LC 116/03. Existem exceções em que o Sistema Nacional NFS-e não identifica a localidade de incidência nem haverá destaque do ISSQN na emissão da NFS-e: 1) Em caso de imunidade não existe localidade de incidência para o ISSQN; 2) Em caso de |

<!-- figura c8f7acb286ec -->

> **[Figura, página 48, descrita em texto a partir da imagem]**
>
> Tela: Mensagem do Sistema sobre Não Incidência
>
> "A opção "Não Incidência" para a tributação do ISSQN somente é válida quando o código de tributação nacional selecionado corresponder ao código de serviço 99.01.01 - Serviço sem incidência de ISSQN e ICMS ou para códigos de serviço configurados como não ocorrência de ISSQN."
>
> Botão `FECHAR`.


<!-- página 49 -->

|  | serviço. |  |  | exportação de serviço não existe localidade de incidência para o ISSQN; 3) Em caso de serviços sem a incidência de ISSQN (cTribNac igual a 990101), não existe localidade de incidência para o ISSQN; 4) Em caso de operação tributável deve existir localidade de incidência para o ISSQN. Inclusive para os serviços prestados para os subitens 03.04 e 22.01, se informado um município específico no local de prestação de serviço, conforme TAB.MUN_IBGE. As exceções para não existir município de incidência do ISSQN nas NFS-e de serviços prestados para os subitens 03.04 e 22.01, respectivamente, são definidos abaixo: a) Em caso de Locação, sublocação, arrendamento, direito de passagem ou permissão de uso, compartilhado ou não, |
| --- | --- | --- | --- | --- |


<!-- página 50 -->

|  |  |  |  | de ferrovia, rodovia, postes, cabos, dutos e condutos de qualquer natureza (subitem 03.04 da lista de serviço do Sistema Nacional NFS-e), se o local de prestação de serviço informado na DPS corresponder à localidade geral definida para este serviço (0000000, conforme TAB.LOC.GERAL), então não é identificada a localidade de incidência para o ISSQN na NFS-e (as informações das localidades de incidência do ISSQN para o serviço 03.04 ocorrerão na solicitação de apuração enviada pelo contribuinte ao MAN); |
| --- | --- | --- | --- | --- |
| Data de Competência | Data da competência da incidência do ISSQN. | Data | Obrigatório | Recupera a data de competência informada na tela inicial (Pessoas) |
| Item da NBS correspondente ao serviço/fornecimento prestado | Informação sobre a NBS - Nomenclatura Brasileira de Serviços | Combo | Obrigatório | Selecionar a NBS correspondente ao serviço prestado |
| Código de Situação | Informação sobre o | Combo | Obrigatório | Selecionar o CST |


<!-- página 51 -->

| Tributária – CST | código de situação tributária aplicável ao serviço/ fornecimento |  |  | aplicável ao serviço/fornecimento |
| --- | --- | --- | --- | --- |
| Código de Classificação Tributária – cClassTrib | Informação sobre o código de classificação aplicável ao serviço/fornecimento | Combo | Obrigatório | Selecionar o cClassTrib aplicável ao serviço/fornecimento. Obs.: a lista de cClassTrib exibida dependerá do CST selecionado previamente |
| Código indicador da operação (Preenchimento obrigatório para emissões com destaque de IBS/CBS) | Informação sobre o Código indicador da operação | Combo | Obrigatório | Selecionar o Código indicador da operação correspondente ao serviço prestado, conforme lista do AnexoVII- IndOp_IBSCBS |
| Descrição do Serviço | Descrição do serviço prestado | Texto | Obrigatório | Incluir uma descrição detalhada do serviço prestado |
| INFORMAÇÕES DO IMÓVEL - Campos que serão exibidos quando o Serviço/Fornecimento prestado forem relacionados a imóveis – Itens 020101, 020201 e 020301 do Código indicador da operação. Obs.: Caso sejam informados os subitens 07.02 e 07.05 do Código de Tributação Nacional, ao |  |  |  |  |

<!-- figura fc747d09bbb0 -->

> **[Figura, página 51, descrita em texto a partir da imagem]**
>
> Tela: lista "Código de Situação Tributária*"
>
> Opções visíveis:
> - 000 - Tributação integral
> - 010 - Tributação com alíquotas uniformes
> - 011 - Tributação com alíquotas uniformes reduzidas
> - 200 - Alíquota reduzida
> - 220 - Alíquota fixa
> - 221 - Alíquota fixa proporcional

<!-- figura 9eb329698f6e -->

> **[Figura, página 51, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, lista de Código de Classificação Tributária
>
> - "Código de Classificação Tributária" * (ajuda), campo com lista aberta:
>   - 000001 - Situações tributadas integralmente pelo IBS e CBS. (destacado)
>   - 000002 - Exploração de via
>   - 000003 - Regime automotivo - projetos incentivados (art. 311)
>   - 000004 - Regime automotivo - projetos incentivados (art. 312)

<!-- figura c876cecb5d59 -->

> **[Figura, página 51, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, campo Código indicador da operação
>
> - "Código indicador da operação" (ajuda) *: campo de texto vazio.

<!-- figura 8d676e48bdc1 -->

> **[Figura, página 51, descrita em texto a partir da imagem]**
>
> Tela: INFORMAÇÕES DO IMÓVEL
>
> "Selecione uma da opções abaixo:*": Código do Cadastro Imobiliário Brasileiro - CIB; Endereço no Brasil; Endereço no exterior. Campo `Inscrição Imobiliária Fiscal`.


<!-- página 52 -->

| invés de o sistema exibir os campos de “INFORMAÇÕES DO IMÓVEL”, serão exibidos os campos relativos a “INFORMAÇÕES PARA OBRA”, que também contemplam as informações de imóveis. |  |  |  |  |
| --- | --- | --- | --- | --- |
| Código do Cadastro Imobiliário Brasileiro CIB - Somente permitido se a opção do Local da Prestação do Serviço for “Brasil” | Código do Cadastro Imobiliário Brasileiro | Texto | Obrigatório | Incluir o CIB |
| Endereço no Brasil - Somente permitido se a opção do Local da Prestação do Serviço for “Brasil” Obs.: O CEP a ser informado para endereço do imóvel deve pertencer ao município que foi informado como local da prestação do serviço. |  |  |  |  |
| CEP | Informação do número do CEP da obra. | Número | Obrigatório | Incluir o CEP da obra |
| Município | Informação do nome do município ao qual pertence a obra no Brasil | Texto | Obrigatório | O sistema recupera as informações de logradouro na tabela TOM com o CEP informado |
| Bairro | Informação do bairro | Texto | Obrigatório | O sistema recupera as informações de logradouro na tabela TOM com o CEP informado |
| Logradouro | Informação do nome do logradouro. | Texto | Obrigatório | O sistema recupera as informações de logradouro na tabela TOM com o CEP |

<!-- figura c2f625d6a2c0 -->

> **[Figura, página 52, descrita em texto a partir da imagem]**
>
> Tela: INFORMAÇÕES DO IMÓVEL - endereço no Brasil
>
> Opção `Endereço no Brasil` marcada (CIB; Endereço no exterior). Campos `CEP*` (com busca), `Município*` (desabilitado), `Bairro*`, `Logradouro*`, `Número*`, `Complemento`.


<!-- página 53 -->

|  |  |  |  | informado |
| --- | --- | --- | --- | --- |
| Número | Informação do número do logradouro, | Texto | Obrigatório | Incluir o número do logradouro |
| Complemento | Informação do complemento do logradouro. | Texto | Opcional | Incluir o complemento do logradouro |
| Endereço no Exterior - Somente permitido se a opção do Local da Prestação do Serviço não for “Brasil” |  |  |  |  |
| Bairro | Informação do bairro no exterior. | Texto | Obrigatório | Informar o bairro no exterior do local da obra. |
| Logradouro | Informação do nome do logradouro no exterior. | Texto | Obrigatório | Informar o logradouro no exterior do local da obra. |
| Número | Informação do número do logradouro | Texto | Obrigatório | Informar o número no exterior do local da obra. |
| Complemento | Informação do complemento do logradouro no exterior. | Texto | Opcional | Informar o complemento no exterior do local da obra. |
| Código de Endereçamento Postal | Informação do número do Código de endereçamento Postal no exterior. | Número | Obrigatório | Informar o código de endereçamento fiscal no exterior do local da obra. |
| Estado, província ou | Informação do | Texto | Obrigatório | Informar o no exterior |

<!-- figura 99e1bd809fd7 -->

> **[Figura, página 53, descrita em texto a partir da imagem]**
>
> Tela: INFORMAÇÕES DO IMÓVEL - endereço no exterior
>
> Opção `Endereço no exterior` marcada (CIB; Endereço no Brasil). Campos `Bairro*`, `Logradouro*`, `Número*`, `Complemento`, `Código de Endereçamento Postal*`, `Estado, província ou região*`, `Cidade*`.


<!-- página 54 -->

| região | Estado, província ou região no exterior. |  |  | Estado, província ou região do local da obra. |
| --- | --- | --- | --- | --- |
| Cidade | Informação da cidade no exterior. | Texto | Obrigatório | Informar a cidade no exterior do local da obra. |
| Inscrição Imobiliária Fiscal | Código de inscrição imobiliária fornecida pela Prefeitura | Texto | Obrigatório | Incluir a inscrição imobiliária fiscal ( código fornecido pela prefeitura para a identificação da obra ou para fins de recolhimento do IPTU). |
| INFORMAÇÕES PARA OBRA - Campos que serão exibidos quando o Serviço/Fornecimento prestado se referir a Obras - Subitens 07.02 e 07.05 do Código de Tributação Nacional. Deve-se marcar uma das opções de informação: |  |  |  |  |
| Código da Obra - Somente permitido se a opção do Local da Prestação do Serviço for Brasil - Somente permitido se a opção do Local da Prestação do Serviço for “Brasil” | Número de identificação da obra | Texto | Obrigatório | Incluir o código de obra |
| Código do Cadastro Imobiliário Brasileiro CIB - Somente | Código do Cadastro Imobiliário Brasileiro | Texto | Obrigatório | Incluir o CIB |

<!-- figura dd5f1d48388e -->

> **[Figura, página 54, descrita em texto a partir da imagem]**
>
> Tela: opções de identificação da obra
>
> "Selecione uma da opções abaixo:*": Código de obra; Código do Cadastro Imobiliário Brasileiro - CIB; Endereço no Brasil; Endereço no exterior.

<!-- figura 3aaf88e0af6d -->

> **[Figura, página 54, descrita em texto a partir da imagem]**
>
> Tela: INFORMAÇÕES PARA OBRA - código de obra
>
> Opção `Código de obra` marcada (CIB; Endereço no Brasil; Endereço no exterior). Campo `Código da Obra*`.


<!-- página 55 -->

| permitido se a opção do Local da Prestação do Serviço for “Brasil” |  |  |  |  |
| --- | --- | --- | --- | --- |
| Endereço no Brasil - Somente permitido se a opção do Local da Prestação do Serviço for “Brasil” Obs.: O CEP a ser informado para endereço do imóvel deve pertencer ao município que foi informado como local da prestação do serviço. |  |  |  |  |
| CEP | Informação do número do CEP da obra. | Número | Obrigatório | Incluir o CEP da obra |
| Município | Informação do nome do município ao qual pertence a obra no Brasil | Texto | Obrigatório | O sistema recupera as informações de logradouro na tabela TOM com o CEP informado |
| Bairro | Informação do bairro | Texto | Obrigatório | O sistema recupera as informações de logradouro na tabela TOM com o CEP informado |
| Logradouro | Informação do nome do logradouro. | Texto | Obrigatório | O sistema recupera as informações de logradouro na tabela TOM com o CEP informado |

<!-- figura 893cf26523e5 -->

> **[Figura, página 55, descrita em texto a partir da imagem]**
>
> Tela: INFORMAÇÕES PARA OBRA - CIB
>
> Opção `Código do Cadastro Imobiliário Brasileiro - CIB` marcada (Código de obra; Endereço no Brasil; Endereço no exterior). Campo `Código do Cadastro Imobiliário Brasileiro*`.

<!-- figura 73436487f1ff -->

> **[Figura, página 55, descrita em texto a partir da imagem]**
>
> Tela: INFORMAÇÕES PARA OBRA - endereço no Brasil
>
> Opção `Endereço no Brasil` marcada (Código de obra; CIB; Endereço no exterior). Campos `CEP*` (com busca), `Município*` (desabilitado), `Bairro*`, `Logradouro*`, `Número*`, `Complemento`.


<!-- página 56 -->

| Número | Informação do número do logradouro, | Texto | Obrigatório | Incluir o número do logradouro |
| --- | --- | --- | --- | --- |
| Complemento | Informação do complemento do logradouro. | Texto | Opcional | Incluir o complemento do logradouro |
| Endereço no Exterior - Somente permitido se a opção do Local da Prestação do Serviço não for “Brasil” |  |  |  |  |
| Bairro | Informação do bairro no exterior. | Texto | Obrigatório | Informar o bairro no exterior do local da obra. |
| Logradouro | Informação do nome do logradouro no exterior. | Texto | Obrigatório | Informar o logradouro no exterior do local da obra. |
| Número | Informação do número do logradouro | Texto | Obrigatório | Informar o número no exterior do local da obra. |
| Complemento | Informação do complemento do logradouro no exterior. | Texto | Opcional | Informar o complemento no exterior do local da obra. |
| Código de Endereçamento Postal | Informação do número do Código de endereçamento Postal no exterior. | Número | Obrigatório | Informar o código de endereçamento fiscal no exterior do local da obra. |
| Estado, província ou região | Informação do Estado, província ou | Texto | Obrigatório | Informar o no exterior Estado, província ou |

<!-- figura 1f89a17e2b5d -->

> **[Figura, página 56, descrita em texto a partir da imagem]**
>
> Tela: INFORMAÇÕES PARA OBRA - endereço no exterior
>
> Opção `Endereço no exterior` marcada (Código de obra; CIB; Endereço no Brasil). Campos `Bairro*`, `Logradouro*`, `Número*`, `Complemento`, `Código de Endereçamento Postal*`, `Estado, província ou região*`, `Cidade*`.


<!-- página 57 -->

|  | região no exterior. |  |  | região do local da obra. |
| --- | --- | --- | --- | --- |
| Cidade | Informação da cidade no exterior. | Texto | Obrigatório | Informar a cidade no exterior do local da obra. |
| Inscrição Imobiliária Fiscal | Código de inscrição imobiliária fornecida pela Prefeitura | Texto | Obrigatório | Incluir a inscrição imobiliária fiscal ( código fornecido pela prefeitura para a identificação da obra ou para fins de recolhimento do IPTU). |
| INFORMAÇÕES PARA ATIVIDADE DE EVENTO - Campos que serão exibidos quando o serviço prestado se refere a atividades de Eventos - Subitens do item 12 ou o subitem 17.10 do Código de Tributação Nacional. |  |  |  |  |
| Data Inicial | Data em que se iniciou a prestação do serviço | Data | Obrigatório | Incluir a data de início do serviço |
| Data Final | Data em que se foi ou será concluída a prestação do serviço | Data | Obrigatório | Incluir a data final do serviço |
| Descrição | Descrição do serviço prestado | Texto | Obrigatório | Incluir descrição do serviço |
| Município da atividade/evento | Informação do nome município no qual a atividade de evento ocorreu | Texto | Obrigatório | Essa informação só deve ser fornecida pelo emitente quando: 1) Forem serviços dos subitens 12.13 e 17.10; e 2) O local do evento for diverso do local da prestação do serviço. |
| Seleção de uma das formas de identificação sobre o serviço prestado: |  |  |  |  |


<!-- página 58 -->

| Identificador - Somente permitido se a opção do Local da Prestação do Serviço for “Brasil” |  |  |  |  |
| --- | --- | --- | --- | --- |
| Identificação | Informação sobre o código identificador da atividade do evento determinado pela Administração Tributária | Código | Opcional | Incluir código de identificação da atividade do evento |
| Endereço no Brasil - Somente permitido se a opção do Local da Prestação do Serviço for “Brasil” Obs.: O CEP a ser informado para endereço do imóvel deve pertencer ao município que foi informado como local da prestação do serviço. |  |  |  |  |
| CEP | Informação do número do CEP da obra. | Número | Obrigatório | Incluir o CEP do local do evento. |
| Município | Informação do nome do município onde ocorreu o evento no Brasil | Texto | Obrigatório | O sistema recupera as informações de logradouro na tabela TOM com o CEP informado |
| Bairro | Informação do bairro | Texto | Obrigatório | O sistema recupera as informações de logradouro na tabela |

<!-- figura 03518ae7b509 -->

> **[Figura, página 58, descrita em texto a partir da imagem]**
>
> Tela: opções de identificação (identificador ou endereço)
>
> "Selecione uma da opções abaixo:*": Identificador; Endereço no Brasil; Endereço no exterior.

<!-- figura ce4d14e122c5 -->

> **[Figura, página 58, descrita em texto a partir da imagem]**
>
> Tela: opção Identificador marcada
>
> `Identificador` marcado (Endereço no Brasil; Endereço no exterior). Campo `Identificação*`.

<!-- figura 70a19fbda453 -->

> **[Figura, página 58, descrita em texto a partir da imagem]**
>
> Tela: opção Endereço no Brasil marcada
>
> (Identificador; `Endereço no Brasil` marcado; Endereço no exterior). Campos `CEP*` (com busca), `Município*` (desabilitado), `Bairro*`, `Logradouro*`, `Número*`, `Complemento`.


<!-- página 59 -->

|  |  |  |  | TOM com o CEP informado |
| --- | --- | --- | --- | --- |
| Logradouro | Informação do nome do logradouro. | Texto | Obrigatório | O sistema recupera as informações de logradouro na tabela TOM com o CEP informado |
| Número | Informação do número do logradouro, | Texto | Obrigatório | Incluir o número do logradouro do local do evento. |
| Complemento | Informação do complemento do logradouro. | Texto | Opcional | Incluir o complemento do logradouro do local do evento. |
| Endereço no Exterior - Somente permitido se a opção do Local da Prestação do Serviço não for “Brasil” |  |  |  |  |
| Bairro | Informação do bairro no exterior. | Texto | Obrigatório | Informar o bairro no exterior do local do evento. |
| Logradouro | Informação do nome do logradouro no exterior. | Texto | Obrigatório | Informar o logradouro no exterior do local do evento. |
| Número | Informação do número do logradouro | Texto | Obrigatório | Informar o número no exterior do local do evento. |
| Complemento | Informação do complemento do logradouro no exterior. | Texto | Opcional | Informar o complemento no exterior do local do evento. |

<!-- figura 1f7e9d6145aa -->

> **[Figura, página 59, descrita em texto a partir da imagem]**
>
> Tela: opção Endereço no exterior marcada
>
> (Identificador; Endereço no Brasil; `Endereço no exterior` marcado). Campos `Bairro*`, `Logradouro*`, `Número*`, `Complemento`, `Código de Endereçamento Postal*`, `Estado, província ou região*`, `Cidade*`.


<!-- página 60 -->

| Código de Endereçamento Postal | Informação do número do Código de endereçamento Postal no exterior. | Número | Obrigatório | Informar o código de endereçamento fiscal no exterior do local do evento. |
| --- | --- | --- | --- | --- |
| Estado, província ou região | Informação do Estado, província ou região no exterior. | Texto | Obrigatório | Informar o no exterior Estado, província ou região do local do evento. |
| Cidade | Informação da cidade no exterior. | Texto | Obrigatório | Informar a cidade no exterior do local do evento. |
| INFORMAÇÕES PARA COMÉRCIO EXTERIOR – Quando o País da Prestação/Fornecimento do serviço é diferente de Brasil, algumas informações adicionais são requisitadas. Para a RFB, a prestação de serviço caracteriza-se como uma operação de comércio exterior quando existe ao menos um dos seguintes itens identificados/localizados no exterior: tomador/adquirente, intermediário ou local da prestação do serviço. Dessa forma, o emitente da DPS deverá prestar informações sobre esse tipo de transação, conforme apresentado a seguir: |  |  |  |  |
| Modo de Prestação | Informação sobre o modo de prestação do serviço, no âmbito do comércio exterior | Combo | Obrigatório | Selecionar uma das opções da lista disponibilizada: o Transfronteiriço o Consumo no Brasil o Movimento Temporário de Pessoas Físicas o Consumo no Exterior |
| Vínculo entre as partes no negócio | Informação sobre o vínculo entre as partes no negócio | Combo | Obrigatório | Selecionar um dos vínculos do serviço prestado da lista disponibilizada. o Sem vínculo com o tomador/prestador o Controlada |

<!-- figura d2da2b4d2a5a -->

> **[Figura, página 60, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, lista Modo de Prestação
>
> - "Modo de Prestação" * (lista aberta):
>   - Selecione...
>   - Transfronteiriço
>   - Consumo no Brasil
>   - Movimento Temporário de Pessoas Físicas
>   - Consumo no Exterior


<!-- página 61 -->

|  |  |  |  | o Controladora o Coligada o Matriz o Outro vínculo o Desconhecido |
| --- | --- | --- | --- | --- |
| Moeda | Identifica a moeda da transação comercial. | Código | Obrigatório | Informar o código da moeda publicado na tabela de moedas do Banco Central do Brasil composto por 3 dígitos numéricos. |
| Número de Identificação da Fatura de Serviços | Número da identificação da fatura de serviços ou do documento que comprove a transação | Numérico | Opcional | Preencher apenas quando exigido documento fiscal para acobertar a importação de serviços |
| Valor Total da Fatura de Serviços | Valor total da fatura de serviços ou do documento que comprove a transação | Valor | Obrigatório | Expresso na moeda identificada como a da transação comercial |
| Mecanismo de apoio/fomento ao Comércio Exterior utilizado pelo prestador do serviço/fornecimento | Descreve o mecanismo de apoio/fomento ao Comércio Exterior utilizado pelo prestador do serviço/fornecimento . | Combo | Obrigatório | Selecionar o mecanismo de apoio/fomento ao Comércio Exterior utilizado pelo prestador/fornecedor do serviço dentre as opções da lista, por exemplo: o Nenhum; o ACC – Adiantamento sobre Contrato de Câmbio – Redução a zero do IR e do IOF; |

<!-- figura f2a394d46e11 -->

> **[Figura, página 61, descrita em texto a partir da imagem]**
>
> Tela: lista "Vínculo entre as partes no negócio*"
>
> Opções: Selecione...; Sem vínculo com o tomador/ Prestador; Controlada; Controladora; Coligada; Matriz.

<!-- figura bd161e74f03d -->

> **[Figura, página 61, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, mecanismo de apoio ao comércio exterior (prestador)
>
> - "Mecanismo de apoio/fomento ao Comércio Exterior utilizado pelo prestador do serviço/fornecimento" * (lista aberta, com barra de rolagem):
>   - Selecione...
>   - Nenhum
>   - ACC - Adiantamento sobre Contrato de Câmbio – Redução a Zero do IR e do IOF
>   - ACE – Adiantamento sobre Cambiais Entregues - Redução a Zero do IR e do IOF
>   - BNDES-Exim Pós-Embarque – Serviços
>   - BNDES-Exim Pré-Embarque - Serviços


<!-- página 62 -->

|  |  |  |  | o ACE – Adiantamento sobre Cambiais Entregues – Redução a Zero do IR e do IOF; o BNDES-Exim Pós- Embarque – Serviços; o BNDES-Exim Pré- Embarque – Serviços. o FGE – Fundo de Garantia à Exportação o PROEX – Equalização o PROEX - Financiamento |
| --- | --- | --- | --- | --- |
| Mecanismo de apoio/fomento ao Comércio Exterior utilizado pelo tomador do serviço/fornecimento | Mecanismo de apoio/fomento ao Comércio Exterior utilizado pelo tomador do serviço/fornecimento | Combo | Obrigatório | Selecionar o mecanismo de apoio/fomento ao Comércio Exterior utilizado pelo tomador/adquirente do serviço/fornecimento dentre as opções da lista, por exemplo: o Nenhum; o Adm. Pública e Repr. Internacional; o Aluguéis e Arrend. Mercantil de máquinas, equip., embarc. E aeronaves; o Arrendamento mercantil de |

<!-- figura bd5a9e4e1e22 -->

> **[Figura, página 62, descrita em texto a partir da imagem]**
>
> Tela: lista aberta do campo "Mecanismo de apoio/fomento ao Comércio Exterior utilizado pelo tomador do serviço" *
>
> Opções visíveis (a lista continua, com rolagem):
>
> - Selecione...
> - Nenhum
> - Adm.Pública e Repr.Internacional
> - Alugueis e Arrend.Mercantil de maquinas, equip., embarc.e aeronaves
> - Arrendamento Mercantil de aeronave para empresa de transporte aéreo público
> - Comissão a agentes externos na exportação


<!-- página 63 -->

|  |  |  |  | aeronave para empresa de transporte aéreo público; o Comissão a agentes externos na exportação. o Despesas de armazenagem, mov. e transporte de carga no exterior o Eventos FIFA (subsidiária) o Eventos FIFA o Fretes, arrendamentos de embarcações ou aeronaves e outros o Material Aeronáutico o Promoção de Bens no Exterior o Promoção de Dest. Turísticos Brasileiros o Promoção do Brasil no Exterior o Promoção Serviços no Exterior o RECINE o RECOPA o Registro e Manutenção de marcas, patentes e cultivares o REICOMP o REIDI o REPENEC o REPES |
| --- | --- | --- | --- | --- |


<!-- página 64 -->

|  |  |  |  | o RETAERO o RETID o Royalties, Assistência Técnica, Científica e Assemelhados o Serviços de avaliação da conformidade vinculados aos Acordos da OMC o ZPE |
| --- | --- | --- | --- | --- |
| Existe vínculo da operação à movimentação temporária de bens? | Informação se Existe vínculo da operação à movimentação temporária de bens. | Combo | Obrigatório | Selecionar a opção do vínculo dentre a lista disponibilizada: o Não; o Vinculada – Declaração de Importação; o Vinculada – Declaração de Exportação. |
| Se a opção acima for Vinculada - Declaração Única de Importação, preencher o Número da Declaração Única de Importação (DUIMP) |  |  |  |  |
| Se a opção acima for vinculada – Declaração Única de Exportação, preencher o Número da Declaração Única de Exportação (DU-E) |  |  |  |  |
| Deseja compartilhar a NFS-e que será gerada desta DPS com o MDIC? | Informação sobre o compartilhamento da NFS-e que será gerada a partir desta | Combo | Obrigatório | Selecionar uma das opções: o Sim |

<!-- figura d91181fe0008 -->

> **[Figura, página 64, descrita em texto a partir da imagem]**
>
> Tela: lista de vínculo com movimentação temporária de bens
>
> "Existe vínculo da operação à movimentação temporária de bens?*": Selecione...; Não; Vinculada - Declaração de Importação; Vinculada - Declaração de Exportação.

<!-- figura 5dd9b28e0714 -->

> **[Figura, página 64, descrita em texto a partir da imagem]**
>
> Tela: movimentação temporária vinculada à importação
>
> "Existe vínculo da operação à movimentação temporária de bens?*": `Vinculada - Declaração de Importação`. Campo `Número da Declaração Única de Importação (DUIMP)*`.

<!-- figura 69da9a5919c8 -->

> **[Figura, página 64, descrita em texto a partir da imagem]**
>
> Tela: movimentação temporária vinculada à exportação
>
> "Existe vínculo da operação à movimentação temporária de bens?*": `Vinculada - Declaração de Exportação`. Campo `Número da Declaração Única de Exportação (DU-E)*`.


<!-- página 65 -->

|  | DPS com o MDIC. |  |  | o Não |
| --- | --- | --- | --- | --- |
| Número da identificação do contrato | Número da identificação do contrato de câmbio ou do documento que comprove o pagamento | Numérico | Opcional |  |
| TIPO DE OPERAÇÃO - Esse campo é exigido para os casos de compras governamentais ou algum dos serviços dispostos no art. 254 da LC 214/2025 (subitens 25.05, 15.09, 17.12 e 10.05, da lista de serviços). |  |  |  |  |
| Tipo de Operação | Informação sobre Tipo de operação com entes governamentais ou outros serviços sobre bens imóveis | Combo | Obrigatório | Selecionar uma das opções da lista: 1. Fornecimento com pagamento posterior 2. Recebimento do pagamento com fornecimento já realizado 3. Fornecimento com pagamento já realizado 4. Recebimento do pagamento com fornecimento posterior 5. Fornecimento e recebimento do pagamento concomitantes |
| Chave da NFS-e | Informação da Chave de acesso da NFS-e com fornecimento ou recebimento do pagamento realizado | Valor | Obrigatório | Informar a chave de acesso da NFS-e que acobertou o fornecimento ou recebimento do |

<!-- figura 62b655d3e3ae -->

> **[Figura, página 65, descrita em texto a partir da imagem]**
>
> Tela: seção TIPO DE OPERAÇÃO
>
> Aviso: "Esse campo é exigido para os casos de compras governamentais ou algum dos serviços do art. 254 da LC 214/2025 (25.05, 15.09, 17.12 e 10.05)."
>
> Lista `Selecione o tipo de operação*`.

<!-- figura f2ff06eab968 -->

> **[Figura, página 65, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, Tipo de Operação
>
> Título "TIPO DE OPERAÇÃO". Aviso: "Esse campo é exigido para os casos de compras governamentais ou algum dos serviços do art. 254 da LC 214/2025 (25.05, 15.09, 17.12 e 10.05)."[?]
>
> - "Selecione o tipo de operação" * (lista aberta; selecionado o 1):
>   - 1 - Fornecimento com pagamento posterior
>   - 2 - Recebimento do pagamento com fornecimento já realizado
>   - 3 - Fornecimento com pagamento já realizado
>   - 4 - Recebimento do pagamento com fornecimento posterior
>   - 5 - Fornecimento e recebimento do pagamento concomitantes


<!-- página 66 -->

|  | (Opções 2 ou 3 do Tipo de Operação) |  |  | pagamento realizado. Deve-se informar uma chave de acesso válida, com 50 caracteres alfanuméricos. Caso seja informada uma chave de acesso inválida, o sistema exibirá a seguinte mensagem |
| --- | --- | --- | --- | --- |
| INFORMAÇÕES COMPLEMENTARES |  |  |  |  |
| Número do documento de responsabilidade técnica | Informação sobre o número do documento de responsabilidade técnica | Texto | Opcional | Incluir o número do documento de responsabilidade técnica. |
| Documento de referência | Informação sobre documentos referenciados | Texto | Opcional | Incluir dados sobre o documento de responsabilidade técnica. |
| Informações Complementares | Descrição de informações complementares | Texto | Opcional | Incluir informações complementares sobre o serviço. |
| Número do Pedido, Ordem de Compra, | Informação sobre número do pedido, | Texto | Opcional | Incluir as referidas informações. |

<!-- figura 0f6590896122 -->

> **[Figura, página 66, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, seção "Informações Complementares"
>
> - "Número do documento de responsabilidade técnica" (texto)
> - "Documento de referência" (texto)
> - "Informações complementares" (área de texto; "Total de caracteres: 0 / 2000")
> - "Número do Pedido, Ordem de Compra, Ordem de Serviço ou Projeto que autorize a prestação do serviço/fornecimento em operações B2B" (texto)


<!-- página 67 -->

| Ordem de Serviço ou Projeto que autorize a prestação do serviço/fornecimento em operações B2B | ordem de compra etc. |  |  | Será habilitado o botão para identificação de itens a serem incluídos no pedido, ordem de compra etc. |
| --- | --- | --- | --- | --- |
| Incluir Item | Identificação de itens a serem incluídos no Pedido, Ordem de Compra, Ordem de Serviço ou Projeto que autorize a prestação do serviço/ fornecimento em operações B2B. | Texto | Obrigatório | Incluir os itens que compõem as referidas informações de pedidos, ordem de compra etc. |

<!-- figura 25025e671cff -->

> **[Figura, página 67, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, janela "Incluir Item"
>
> Aviso: "Lista de itens a serem incluídos no Pedido, Ordem de Compra, Ordem de Serviço ou Projeto que autorize a prestação do serviço/fornecimento em operações B2B. Informe uma identificação para o item."
>
> - `Item` * (texto)
> - Botões: Incluir, Fechar

Após o preenchimento dos campos da etapa “Serviço”, clicar em .

4.1.3. PASSO 3 – Valores

<!-- figura d2f2c3d96329 -->

> **[Figura, página 67, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, barra de etapas da emissão
>
> Pessoas → Serviço → **Valores** (etapa atual, em azul) → Emitir NFS-e.

Tela para preenchimento dos valores do(s) serviço(s) que originou a emissão da NFSe.

A obrigatoriedade dos campos dessa tela, bem como as regras de negócio aplicadas para cada

um deles, estão na planilha de leiaute DPS e RN DPS descrita abaixo.

Preencher os campos conforme as regras descritas na tabela abaixo e clicar em “Avançar”. A

obrigatoriedade dos campos da tela do passo, bem como as regras de negócio aplicadas para cada

um deles, são dadas para cada campo das planilhas de leiaute DPS e RN DPS (ANEXO_I-

SEFIN_ADN-DPS_NFSe-SNNFSe) que corresponda ao campo na tela.

Alguns campos podem não estar editáveis e serão preenchidos de acordo com as

configurações do contribuinte e/ou do serviço do município em que o contribuinte

está autorizado a emitir notas e de acordo com os indicadores municipais

previamente cadastrados no Painel Municipal.

|  | Campo |  |  | Descrição |  |  | Tipo |  |  | Ocorrência |  |  | Ação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| VALORES DO FORNECIMENTO/SERVIÇO PRESTADO |  |  |  |  |  |  |  |  |  |  |  |  |  |  |


<!-- página 68 -->

| Valor da operação/serviço prestado | Informação sobre o valor total cobrado pelo serviço prestado | Valor | Obrigatório | Incluir o valor total da operação/serviço |
| --- | --- | --- | --- | --- |
| Valor recebido pelo intermediário | Informação sobre o valor pago ao intermediário, caso informado na etapa 1 (pessoas) | Valor | Opcional | Incluir valor recebido pelo intermediário (se houver). |
| Desconto incondicionado | Informação sobre o valor do desconto incondicionado (desconto oferecido sem que haja necessidade de que alguma condição seja cumprida para obtenção do desconto. Ele é concedido por vontade do prestador/ fornecedor sem qualquer imposição e reduzirá o valor do serviço prestado). | Valor | Opcional | Incluir o valor do desconto incondicionado. |
| Desconto condicionado | Informação sobre o valor do desconto condicionado (desconto oferecido desde que alguma condição seja cumprida para obtenção do desconto. Este depende de alguma condição posterior à emissão da NFS-e. A base de cálculo não é | Valor | Opcional | Incluir o valor do desconto condicionado. |


<!-- página 69 -->

|  | reduzida por este desconto). |  |  |  |
| --- | --- | --- | --- | --- |
| TRIBUTAÇÃO MUNICIPAL Alguns campos já estarão preenchidos a depender das opções feitas em etapas anteriores. Por exemplo: não é permitido ao emitente informar alguns campos se se tratar de uma situação de exportação de serviço, conforme a planilha "COMEX - EXPORTAÇÃO DE SERVIÇO". Da mesma forma, para os optantes pelo Simples Nacional, com apuração dos tributos pelo regime do Simples Nacional, alguns campos não serão habilitados para preenchimento e a seguinte mensagem será exibida: |  |  |  |  |
| Tributação do ISSQN sobre o serviço prestado Este campo será pré-preenchido dependendo das opções feitas nas telas anteriores: • Operação tributável; • Imunidade; • Exportação de serviço; • Não Incidência; |  |  |  |  |
| Tributação do ISSQN sobre o serviço prestado | Informação de que a operação é tributável. | Combo | Obrigatório | Preenchimento automático do tipo de exigibilidade do ISSQN seguindo regras conforme preenchimento de campos das telas anteriores. |
| Regime Especial de Tributação | Relaciona os Regimes Especiais de Tributação definidos pelo Município do emitente. Somente disponível quando a operação for tributável. | Combo | Obrigatório | Selecionar umas das opções, por exemplo: o Nenhum; o Ato cooperado; |

<!-- figura 03084a29ee56 -->

> **[Figura, página 69, descrita em texto a partir da imagem]**
>
> Texto: aviso sobre Tributação Municipal no Simples Nacional
>
> "As informações de Tributação Municipal abaixo, exceto retenção, não podem ser alteradas pois o tributo (ISSQN) será apurado pelo Simples Nacional. Para alguns serviços, dedução/redução pode ser alterada. Confira as regras do sistema."

<!-- figura ad1a9893fb77 -->

> **[Figura, página 69, descrita em texto a partir da imagem]**
>
> Tela: campo "Tributação do ISSQN sobre o serviço prestado"
>
> Lista desabilitada, sem valor.

<!-- figura 87bcb4d43adb -->

> **[Figura, página 69, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, Tributação do ISSQN
>
> - "Tributação do ISSQN sobre o serviço prestado": Operação Tributável (campo desabilitado)

<!-- figura ee8d56b33f16 -->

> **[Figura, página 69, descrita em texto a partir da imagem]**
>
> Tela: lista "Regime Especial de Tributação*"
>
> Valor atual `Nenhum`. Opções: Selecione...; Nenhum; Ato Cooperado.


<!-- página 70 -->

| Se a opção for “Nenhum”, alguns campos serão disponibilizados para preenchimento; |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Suspensão da exigibilidade do ISSQN – campos de informação sobre a exigibilidade do imposto. |  |  |  |  |  |
|  | A depender das opções das telas anteriores, alguns campos serão preenchidos automaticamente. |  |  |  |  |
| Se a operação for tributável, alguns campos deverão ser preenchidos. |  |  |  |  |  |
| A exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa? |  | Informação sobre a exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa? | Combo | Obrigatório | Exibe os campos relativos à suspensão da exigibilidade: o Não o Sim |
| Tipo de suspensão |  | Informação sobre o tipo de suspensão: Judicial ou Administrativa | Combo | Obrigatório | Selecionar o tipo da suspensão: o Exigibilidade suspensa por decisão judicial o Exigibilidade suspensa por processo administrativo. |
| Número do processo |  | Informação do número da suspensão da exigibilidade | Valor | Obrigatório | Informar o número do processo da suspensão |
| Retenção do ISSQN – Informação se haverá ou não retenção de ISSQN. |  |  |  |  |  |

<!-- figura 3d2eb775199f -->

> **[Figura, página 70, descrita em texto a partir da imagem]**
>
> Tela: campo "Regime Especial de Tributação*"
>
> Valor selecionado: `Nenhum`.

<!-- figura 7ea3ed4546e1 -->

> **[Figura, página 70, descrita em texto a partir da imagem]**
>
> Tela: pergunta de exigibilidade suspensa
>
> "A exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa?*": Não; Sim.

<!-- figura c0861dafdcca -->

> **[Figura, página 70, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, lista Tipo de suspensão
>
> - "Tipo de suspensão" * (lista aberta):
>   - Selecione...
>   - Exigibilidade Suspensa por decisão judicial
>   - Exigibilidade Suspensa por processo administrativo


<!-- página 71 -->

|  | Nos casos de exigibilidade suspensa não é possível informar retenção do ISSQN, o sistema exibirá uma mensagem de alerta. |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  |  | Informação de que “Não” haverá retenção de ISSQN | Combo | Obrigatório | Marcar “Não”. Neste caso nenhum campo a mais será exibido |
|  |  | Informação de que “Sim” haverá retenção de ISSQN. | Combo | Obrigatório | Marcar “Sim”. Neste caso será aberto o campo “por quem o ISSQN será retido” |
| Opções de retenção do ISSQN |  | Informação se o ISSQN: o Retido pelo Tomador o Retido pelo Intermediário | Botão Radio | Obrigatório | Informar o tipo da retenção do ISSQN. a) Se a opção for “Retido pelo Tomador”, deve ter sido informado o tomador/adquirente de serviço na primeira tela (Pessoas). Se não foi informado, será mostrada a mensagem: Pode ser usado o botão “+Incluir Tomador”; b) Se a opção for “Retido |

<!-- figura 4b846fd82b3c -->

> **[Figura, página 71, descrita em texto a partir da imagem]**
>
> Tela: pergunta de retenção do ISSQN
>
> "Há retenção do ISSQN pelo Tomador ou pelo Intermediário?*": Não; Sim.

<!-- figura d6b968a5952c -->

> **[Figura, página 71, descrita em texto a partir da imagem]**
>
> Tela: Mensagem do Sistema sobre retenção
>
> "A retenção do ISSQN não é permitida quando houver suspensão da exigibilidade do recolhimento do imposto."
>
> Botão `FECHAR`.

<!-- figura e153e61f826f -->

> **[Figura, página 71, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, mensagem de retenção sem tomador
>
> "Mensagem do Sistema": "O tomador do serviço não foi informado para esta DPS. Antes de marcar este tipo de retenção, utilize a opção "Incluir Tomador" para informar um tomador cujo endereço seja no município de incidência do ISSQN."
>
> Botão: FECHAR


<!-- página 72 -->

|  |  |  |  | pelo Intermediário”, deve ter sido informado o intermediário do serviço na primeira tela (Pessoas). Se não foi informado, será mostrada a mensagem : Pode ser usado o botão “+Incluir Intermediário”; |
| --- | --- | --- | --- | --- |
| ou | Incluir/Editar Tomador | Botão | Obrigatório | Informar os dados do tomador/adquirente, caso não tenham sido informados no passo pessoas; ou editá-los, caso tenham sido informados. |
| ou | Incluir/Editar Intermediário | Botão | Obrigatório | Informar os dados do intermediário, caso não tenham sido informados no passo pessoas; ou editá-los, caso tenham sido informados. |
| Para o prestador de serviço ME/EPP com apuração do ISSQN pelo Simples Nacional, é obrigatório informar alíquota do ISSQN quando há indicação de retenção do imposto. |  |  |  |  |
|  | Informação do valor da alíquota de ISSQN para o prestador/ fornecedor optante pelo Simples Nacional | Valor | Obrigatório | Informe o valor da alíquota do ISSQN aplicável. |
| Benefício Municipal - Exibe os campos relativos ao benefício municipal |  |  |  |  |

<!-- figura 446a09155011 -->

> **[Figura, página 72, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, mensagem de retenção sem intermediário
>
> "Mensagem do Sistema": "O intermediário do serviço não foi informado para esta DPS. Antes de marcar este tipo de retenção, utilize a opção "Incluir Intermediário" para informar um intermediário cujo endereço seja no município de incidência do ISSQN."
>
> Botão: FECHAR

<!-- figura bb3664b7cfc4 -->

> **[Figura, página 72, descrita em texto a partir da imagem]**
>
> Tela: alíquota obrigatória em retenção no Simples Nacional
>
> Aviso: "Para o prestador de serviço ME/EPP com apuração do ISSQN pelo simples nacional, é obrigatório informar alíquota quando há indicação de retenção do ISSQN. Neste caso é permitido informar alíquota mínima de 1,8%."
>
> Campo em %: `Informe o valor da alíquota*`.


<!-- página 73 -->

|  | Informação se há amparo de benefício municipal na tributação. | Opção Sim/ Não | Obrigatório | Informar: o “Não”: neste caso nenhum campo a mais será mostrado. o “Sim”: só é possível se o município tiver cadastrado “benefício” para o serviço prestado e/ou prestador/fornecedor do serviço na data de competência informada. (Obs: entrar em contato com o município, se alguma das situações acima ocorrer.). |
| --- | --- | --- | --- | --- |
|  | Informação de “Sim” para amparo de benefício municipal na tributação. | Opção Sim/ Não | Obrigatório | Informar “Sim” para benefício fiscal. Alguns campos obrigatórios deverão ser preenchidos. |
|  | Informação sobre a identificação do BM | Combo | Obrigatório | Selecionar uma das opções configuradas pelo município concedente. Caso o BM cadastrado para o serviço/contribuinte seja do tipo “Redução de Base de Cálculo”, o emitente deverá informar o valor (percentual ou monetário) da redução. |
| Valor/Percentual para | Informação sobre o | Valor | Obrigatório | Informar o percentual/ |

<!-- figura 0c4276de1f56 -->

> **[Figura, página 73, descrita em texto a partir da imagem]**
>
> Tela: pergunta de benefício municipal
>
> "Este serviço prestado está amparado por algum benefício municipal?*": Não; Sim.


<!-- página 74 -->

| redução da BC | valor percentual/ monetário da redução do BM na BC |  |  |  |  |  | valor da redução da BC. |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AJUSTE DA BASE DE CÁLCULO DO ISSQN E/OU IBS/CBS – Exibe campos para o ajuste da base de cálculo do ISSQN, por valores monetário, percentual e/ou por documentos; e do IBS/CBS, por documentos. Ademais, permite o ajuste da base de cálculo do IBS/CBS em operações específicas de Comércio Exterior (Exportação/Importação). Obs.: Para o ISSQN, os tipos de ajuste disponíveis são definidos pela parametrização do Código de Tributação Nacional (cTribNac) informado na NFS-e, cadastrada no painel municipal do município de incidência. |  |  |  |  |  |  |  |  |
| Valor monetário |  | Informação sobre o valor de ajuste monetário da BC |  | Valor |  | Obrigatório |  | Informar o valor monetário a ser utilizado como ajuste da BC. |
|  |  | O valor deve ser menor que o valor do serviço prestado. |  |  |  |  |  |  |
| Valor percentual |  | O valor do ajuste da BC será calculado pelo percentual informado |  | Valor |  | Obrigatório |  | Informar o valor percentual a ser utilizado como ajuste da BC. |

<!-- figura affc0d0485d4 -->

> **[Figura, página 74, descrita em texto a partir da imagem]**
>
> Tela: seção AJUSTE DA BASE DE CÁLCULO DO ISSQN E/OU IBS/CBS
>
> "Será aplicado algum tipo de ajuste à base de cálculo do ISSQN e/ou IBS/CBS?": Não (marcada); Sim.

<!-- figura 6f1d0f66f4da -->

> **[Figura, página 74, descrita em texto a partir da imagem]**
>
> Tela: ajuste da base de cálculo com "Sim" marcado
>
> **AJUSTE DA BASE DE CÁLCULO DO ISSQN E/OU IBS/CBS**
> "Será aplicado algum tipo de ajuste à base de cálculo do ISSQN e/ou IBS/CBS?": Não; Sim (marcada).
> "Selecione abaixo um dos tipos disponíveis": Valor monetário; Valor percentual; `Documentos` (caixa marcada).
> Botão `+ Incluir Documento`. Campo desabilitado em R$: `Valor do Ajuste da BC IBS/CBS Comércio Exterior`.

<!-- figura 950962a9de0b -->

> **[Figura, página 74, descrita em texto a partir da imagem]**
>
> Tela: Mensagem do Sistema sobre o valor mínimo do serviço
>
> "O valor do serviço deve ser maior ou igual ao somatório dos valores informados para Desconto Incondicionado, Desconto Condicionado, Deduções/Reduções, Benefício Municipal, valores de tributos devidos (CP, IRRF, CSLL), e valores dos tributos se retidos (PIS, COFINS, ISSQN)."
>
> Botão `FECHAR`.


<!-- página 75 -->

| Caso seja informado que será aplicado o tipo “Documentos”, será necessário informar os documentos utilizados para o ajuste: |  |  |  |  |
| --- | --- | --- | --- | --- |
| Ao clicar em , o painel abrirá a tela para inclusão das informações referentes aos documentos vinculados ao ajuste. |  |  |  |  |
|  | Informação do tipo de ajuste a ser informado. | Combo | Obrigatório | Selecionar da lista: o Materiais o Repasse consorciado o Repasse plano de saúde o Serviços o Subempreitada de mão de obra o Profissional parceiro o Outras deduções exclusivas do ISSQN o Repasse de remuneração por intermediação de |

<!-- figura 6f1d0f66f4da -->

> **[Figura, página 75, descrita em texto a partir da imagem]**
>
> Tela: ajuste da base de cálculo com "Sim" marcado
>
> **AJUSTE DA BASE DE CÁLCULO DO ISSQN E/OU IBS/CBS**
> "Será aplicado algum tipo de ajuste à base de cálculo do ISSQN e/ou IBS/CBS?": Não; Sim (marcada).
> "Selecione abaixo um dos tipos disponíveis": Valor monetário; Valor percentual; `Documentos` (caixa marcada).
> Botão `+ Incluir Documento`. Campo desabilitado em R$: `Valor do Ajuste da BC IBS/CBS Comércio Exterior`.

<!-- figura e0cdae1a68e0 -->

> **[Figura, página 75, descrita em texto a partir da imagem]**
>
> Tela: janela INCLUIR DOCUMENTO
>
> Campos: `Tipo de Ajuste da Base de Cálculo*` (lista), `Tipo de documento*` (lista), `Data da emissão`, `Data de competência`, `Valor Total do Documento*` (R$), `Valor para Ajuste da Base de Cálculo*` (R$), caixa `Identificar fornecedor`. Botões `Incluir`, `Fechar`.

<!-- figura d7a219bebfbf -->

> **[Figura, página 75, descrita em texto a partir da imagem]**
>
> Tela: lista "Tipo de Ajuste da Base de Cálculo*"
>
> Opções visíveis: Selecione...; 2 - Materiais; 5 - Repasse consorciado; 6 - Repasse plano de saúde; 7 - Serviços; 8 - Subempreitada de mão de obra.


<!-- página 76 -->

|  |  |  |  | imóveis a demais corretores envolvidos na operação o Repasse de valores a fornecedor relativo a fornecimento intermediado por agência de turismo o Reembolso ou ressarcimento recebido por agência de propaganda e publicidade por valores pagos relativos a serviços de produção externa por conta e ordem de terceiro o Reembolso ou ressarcimento recebido por agência de propaganda e publicidade por valores pagos relativos a serviços de mídia por conta e ordem de terceiro o Glosa de Serviços de Saúde o Outros reembolsos ou ressarcimentos recebidos por valores pagos relativos a operações por conta e ordem de terceiro A depender do tipo de ajuste informado, o painel exibirá os campos com as informações a serem preenchidas. |
| --- | --- | --- | --- | --- |


<!-- página 77 -->

|  | Tipo de documento | Combo | Obrigatório | Selecionar da lista: o Documento Fiscal Eletrônico Nacional – DF-e o Documento Fiscal Eletrônico ou Não o Documento Não Fiscal A depender do tipo de documento informado, o painel exibirá os campos com as informações a serem preenchidas. |
| --- | --- | --- | --- | --- |
| Data da emissão | Informar a data de emissão do documento | Data | Obrigatório | Deve ser igual ou posterior à data de competência |
| Data da competência | Informar a data de competência do documento | Data | Obrigatório | Deve ser igual ou anterior à data de emissão |
| Valor Total do Documento | Valor monetário total do documento informado (R$) | Valor | Obrigatório | Valor total no documento informado que é passível de ajuste de base de cálculo |
| Valor para Ajuste da Base de Cálculo | Valor monetário efetivamente utilizado para ajuste de base de cálculo do valor do serviço | Valor | Obrigatório | Deve ser menor ou igual ao valor total do documento |
|  | Salvo exceções previstas na legislação, o ISSQN não pode ser objeto de ajuste de base de cálculo que resulte em carga tributária menor que a decorrente da aplicação da alíquota mínima de 2,0% do valor do serviço. O sistema exibirá a seguinte mensagem de alerta, para que, se for o caso, sejam feitas as correções devidas: |  |  |  |

<!-- figura 896c5c50948d -->

> **[Figura, página 77, descrita em texto a partir da imagem]**
>
> Tela: lista "Tipo de documento*"
>
> Opções: Selecione...; Documento Fiscal Eletrônico Nacional - DF-e; Documento Fiscal Eletrônico ou Não; Documento Não Fiscal.


<!-- página 78 -->

| Após a inclusão, os documentos serão listados na tela, podendo-se editá-los ou excluí-los: |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  |  | Opção de edição do documento informado para ajuste da BC | Opção | Opcional | Selecionar “Editar documento” e editar os campos necessários |
|  |  | Opção de exclusão do documento informado para ajuste da BC | Opção | Opcional | Selecionar “Excluir documento” e confirmar a mensagem do sistema: |
| Valor do Ajuste da BC IBS/CBS Comércio Exterior |  | Informação sobre o valor de ajuste monetário da BC do IBS/CBS em operações de comércio exterior. O valor pode ser positivo ou negativo. | Valor | Obrigatório | Informar o valor monetário a ser utilizado como ajuste da BC em operações de comércio exterior (Exportação/ Importação). |
| Os campos Alíquota, BC ISSQN e Valor ISSQN, demonstrados a seguir, serão exibidos quando for escolhida a opção “Emissão por decisão administrativa/judicial”. |  |  |  |  |  |
| Alíquota |  | Informação do percentual do imposto efetivo | Valor | Conforme Regra de Negócio | Recuperado do valor percentual informado na tela “Serviço” para o |

<!-- figura 44e981d7444f -->

> **[Figura, página 78, descrita em texto a partir da imagem]**
>
> Tela: Mensagem do Sistema sobre alíquota mínima de 2,0%
>
> "O ISSQN não pode ser objeto de redução de base de cálculo que resulte em carga tributária menor que a decorrente da aplicação da alíquota mínima de 2,0% do valor do serviço, exceto para os serviços a que se referem aos subitens 042201, 042301, 050901, 070201, 070202, 070501, 070502, 090201, 090202, 100101, 100102, 100103, 100104, 100105, 100201, 100202, 100301, 100401, 100402, 100403, 100501, 100502, 100601, 100701, 100801, 100901, 101001, 150101, 150102, 150103, 150104, 150105, 151001, 151002, 151003, 151004, 151005, 160101, 160102, 160103, 160104, 160201, 170501, 170601, 171001, 171002, 171101, 171102, 171201, 210101, 250301, da lista de serviços nacional do Sistema Nacional NFS-e."
>
> Botão `FECHAR`.

<!-- figura 61edd387e4ed -->

> **[Figura, página 78, descrita em texto a partir da imagem]**
>
> Tela: grade de documentos de ajuste da base de cálculo
>
> | # | Identificação | Tipo Documento | Data emissão | Valor para Ajuste de BC | Valor Total do Documento |
> |---|---|---|---|---|---|
> | 1 | 199 - Outros reembolsos ou ressarcimentos recebidos por valores pagos relativos a operações por conta e ordem de terceiro | Documento Fiscal Eletrônico Nacional - DF-e | - | R$ 10,00 | R$ 100,00 |
>
> Total Ajuste de BC: R$ 10,00. Total Documento: R$ 100,00. Cada linha tem ícones de editar e excluir.

<!-- figura ec03691bfb19 -->

> **[Figura, página 78, descrita em texto a partir da imagem]**
>
> Tela: ícone de editar documento
>
> Seta vermelha no ícone de lápis, com a dica "Editar documento". Valor Total do Documento R$ 100,00; Total Documento R$ 100,00.

<!-- figura a0a153be3e81 -->

> **[Figura, página 78, descrita em texto a partir da imagem]**
>
> Tela: ícone de excluir documento
>
> Seta vermelha no ícone X, com a dica "Excluir documento". Valor Total do Documento R$ 100,00; Total Documento R$ 100,00.


<!-- página 79 -->

|  |  | aplicado ao valor da base de cálculo |  |  | cálculo do ISSQN |
| --- | --- | --- | --- | --- | --- |
| BC ISSQN |  | Informação sobre a base de cálculo do ISSQN. | Valor | Conforme Regra de Negócio | Recuperado do valor total do serviço reduzido o valor total das deduções e do valor do desconto incondicionado |
| Valor ISSQN |  | Valor do imposto a ser recolhido | Valor | Conforme Regra de Negócio | Calculado automaticamente, sendo o valor do imposto a ser recolhido para pagamento ao município. |
| OUTROS TRIBUTOS |  |  |  |  |  |
|  | Quando o emitente tem os tributos relacionados apurados pelo Simples Nacional, as informações de Tributação Federal já estarão preenchidas e não podem ser alteradas. |  |  |  |  |
| PIS/COFINS – Os campos a serem preenchidos dependem da opção da “Situação Tributária do PIS/COFINS” selecionada. |  |  |  |  |  |
| Situação Tributária do PIS/COFINS |  | Informação sobre s tipo de situação tributária do PIS/COFINS | Combo | Opcional | Selecionar dentre os tipos de situação tributária da lista disponibilizada, por exemplo: o 00 – Nenhum o 01 – Operação Tributável com Alíquota Básica |

<!-- figura 0947bf4b5599 -->

> **[Figura, página 79, descrita em texto a partir da imagem]**
>
> Tela: seção OUTROS TRIBUTOS
>
> `Situação Tributária do PIS/COFINS`: 00 - Nenhum. `Tipo de retenção do PIS/COFINS/CSLL`: 0 - PIS/COFINS/CSLL Não Retidos. Campos em R$: `IRRF`, `Contribuições Sociais - Retidas` (desabilitado), `Contribuição Previdenciária - Retida`.

<!-- figura 84f1365a61a3 -->

> **[Figura, página 79, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, Situação Tributária do PIS/COFINS
>
> - "Situação Tributária do PIS/COFINS": lista (Selecione...)


<!-- página 80 -->

| BC PIS/COFINS | Total do valor da base de cálculo para PIS/COFINS | Valor | Conforme Regra de Negócio | Incluir o valor informado |
| --- | --- | --- | --- | --- |
| PIS - Alíquota | Valor do percentual a ser aplicado | Valor percentual | Conforme Regra de Negócio | Incluir percentual informado |
| PIS - Débito Apuração Própria | Valor calculado do imposto pela alíquota informada | Valor | Conforme Regra de Negócio | Calculado automaticamente, conforme BC e Alíquota informadas. |
| COFINS - Alíquota | Valor do percentual a ser aplicado | Valor percentual | Conforme Regra de Negócio | Incluir percentual informado |
| COFINS - Débito Apuração Própria | Valor calculado do imposto pela alíquota informada | Valor | Conforme Regra de Negócio | Calculado automaticamente, conforme BC e Alíquota informadas. |
| Tipo retenção do PIS/COFINS/CSLL | Informação sobre o tipo de retenção de PIS/COFINS e CSLL | Combo | Obrigatório | Informar o tipo de retenção de PIS/COFINS e CSLL, conforme lista disponibilizada, por exemplo: o 0 – PIS/COFINS/CSLL Não Retidos o 3 – PIS/COFINS/CSLL Retidos |
| Outros Tributos Federais |  |  |  |  |
| IRRF | Valor do IRRF retido, conforme legislação | Valor | Opcional | Incluir o valor do IRRF, se aplicável |

<!-- figura 16e96315a18b -->

> **[Figura, página 80, descrita em texto a partir da imagem]**
>
> Tela: seção TRIBUTAÇÃO FEDERAL
>
> `Situação Tributária do PIS/COFINS`: 01 - Operação Tributável com Alíquota Básica. Campos: `BC PIS/COFINS` (R$), `PIS - Alíquota` (%), `PIS - Débito Apuração Própria` (R$, desabilitado), `COFINS - Alíquota` (%), `COFINS - Débito Apuração Própria` (R$, desabilitado).

<!-- figura b4511be8ae32 -->

> **[Figura, página 80, descrita em texto a partir da imagem]**
>
> Tela: lista "Tipo de retenção do PIS/COFINS/CSLL"
>
> Opções:
> - Selecione...
> - 0 - PIS/COFINS/CSLL Não Retidos
> - 3 - PIS/COFINS/CSLL Retidos
> - 4 - PIS/COFINS Retidos, CSLL Não Retido
> - 5 - PIS Retido, COFINS/CSLL Não Retido
> - 6 - COFINS Retido, PIS/CSLL Não Retido


<!-- página 81 -->

|  | própria |  |  |  |
| --- | --- | --- | --- | --- |
| Contribuições Sociais - Retidas | Valor de PIS/COFINS e CSLL retidos, conforme legislação própria | Valor | Opcional | Incluir o valor de PIS/COFINS e CSLL retidos, se aplicável |
| Contribuição Previdenciária - Retida | Valor da Contribuição Previdenciária Patronal retida, conforme legislação própria | Valor | Opcional | Incluir o valor da Contribuição Previdenciária Patronal, se aplicável |
| VALOR APROXIMADO DOS TRIBUTOS As informações dos valores aproximados dos tributos podem ser pré-configuradas, agilizando a emissão da NFS-e. Para isto, acesse a opção "Configurações" no menu “Meu Perfil”. Deve-se selecionar uma das opções e preencher os campos exibidos. A opção “Informar alíquota do Simples Nacional” será exibida somente para os optantes desse regime. Nesse caso, a ME/EPP informará a alíquota nominal a qual está sujeita nos termos do referido regime, conforme o art. 9º, do Decreto 8.264/2014, que regulamenta a Lei 12.741/2012. |  |  |  |  |
| Valores monetários totais para os tributos Federal, Estadual e Municipal |  |  |  |  |
| Federal | Informação sobre o valor monetário total para os tributos Federais da NFS-e em relação ao valor do serviço. | Valor | Obrigatório | Preencher com o valor monetário total para os tributos Federais da NFS- e em relação ao valor do serviço. |
| Estadual | Informação sobre o valor monetário total para os tributos Estaduais da NFS-e | Valor | Obrigatório | Preencher com o valor monetário total para os tributos estaduais da NFS- e em relação ao valor do |

<!-- figura f9e27744cb00 -->

> **[Figura, página 81, descrita em texto a partir da imagem]**
>
> Tela: opções do valor aproximado dos tributos
>
> Opções (nenhuma marcada): `Preencher os valores monetários em cada NFS-e emitida`; `Configurar os valores percentuais correspondentes`; `Informar alíquota do Simples Nacional`.

<!-- figura 665f986df685 -->

> **[Figura, página 81, descrita em texto a partir da imagem]**
>
> Tela: opção "Preencher os valores monetários em cada NFS-e emitida" marcada (* obrigatório)
>
> - Federal * (R$)
> - Estadual * (R$)
> - Municipal * (R$)


<!-- página 82 -->

|  | em relação ao valor do serviço. |  |  | serviço. |
| --- | --- | --- | --- | --- |
| Municipal | Informação sobre o valor monetário total para o imposto municipal da NFS-e em relação ao valor do serviço. | Valor | Obrigatório | Preencher com o valor monetário total para o imposto municipal da NFS-e em relação ao valor do serviço. |
| Valores percentuais totais para os tributos Federal, Estadual e Municipal |  |  |  |  |
| Federal | Informação dos valores percentuais totais para os tributos Federais. | Valor | Obrigatório | Informar o valor percentual total de impostos federais da NFS- e em relação ao valor total do serviço. |
| Estadual | Informação dos valores percentuais totais para os tributos estaduais. | Valor | Obrigatório | Informar o valor percentual total de impostos estaduais da NFS-e em relação ao valor total do serviço. |
| Municipal | Informação dos valores percentuais totais para o imposto municipal. | Valor | Obrigatório | Informar o valor percentual total do imposto municipal da NFS-e em relação ao valor total do serviço. |
| Valor da alíquota para o regime do Simples Nacional |  |  |  |  |
| Alíquota no Simples Nacional | Informação da alíquota nominal do Simples Nacional | Valor | Obrigatório | Informar o valor da alíquota nominal do Simples Nacional aplicável ao emitente |

<!-- figura ac45978e13cb -->

> **[Figura, página 82, descrita em texto a partir da imagem]**
>
> Tela: opção "Configurar os valores percentuais correspondentes" marcada (* obrigatório)
>
> - Federal * (%)
> - Estadual * (%)
> - Municipal * (%)

<!-- figura e2a6c8d016b1 -->

> **[Figura, página 82, descrita em texto a partir da imagem]**
>
> Tela: opção "Informar alíquota do Simples Nacional" marcada
>
> Campo em %: `Alíquota no Simples Nacional*`.


<!-- página 83 -->

Após o preenchimento dos campos da etapa “Valores”, clicar em .

4.1.4. PASSO 4 – Emitir NFS-e

<!-- figura 34e6cb40baec -->

> **[Figura, página 83, descrita em texto a partir da imagem]**
>
> Tela: etapa "Emitir NFS-e"
>
> Etapas Pessoas, Serviço, Valores concluídas; `Emitir NFS-e` atual. Aviso: "Por favor, revise sua Declaração de Prestação de Serviço (DPS) e confira o cálculo prévio do imposto devido. Se necessário, altere as informações prestadas nos passos anteriores. Em seguida, emita a sua Nota Fiscal de Serviço Eletrônica (NFS-e)."

Será apresentado um resumo dos itens informados em cada um dos passos de preenchimento

da NFS-e. Neste momento o usuário tem a possibilidade de retornar e alterar as informações

prestadas antes de solicitar a emissão da NFS-e.

Neste passo é importante que se revise a Declaração de Prestação de Serviço (DPS) e confira o

cálculo prévio dos tributos devidos. Se necessário, é possível a alteração das informações prestadas

nos passos anteriores.

O acionamento do comando “Emitir NFS-e” da tela envia o XML da DPS que foi formado pelo

preenchimento das informações nos passos anteriores para o Serviço de Geração de NFS-e da Sefin

Nacional NFS-e. Este serviço valida a DPS conforme regras do ANEXO_I-SEFIN_ADN-DPS_NFSe-

SNNFSe e retorna o XML da NFS-e gerada.

4.1.4.1. Editar Pessoas

O usuário deve conferir os dados das pessoas envolvidas na emissão do documento. Caso

alguma informação não esteja correta, deve clicar em “Editar Pessoas”, fazer as alterações

necessárias e clicar em “Avançar”.

<!-- figura 91da292e0317 -->

> **[Figura, página 83, descrita em texto a partir da imagem]**
>
> Tela: revisão da DPS - PESSOAS
>
> - **Informações Gerais**: Data de Competência; Preencher as informações IBS/CBS: SIM; Para fins de apuração do IBS/CBS, o destinatário é o próprio adquirente: SIM.
> - **Informações do Emitente**: Você irá emitir esta NFS-e como: PRESTADOR/FORNECEDOR; CNPJ; Nome/Razão Social (dado de exemplo).
> - **Tomador/Adquirente do Serviço**: CNPJ; Nome/Razão Social (dado de exemplo); CEP; Município: CUBATÃO/SP; Bairro; Logradouro; Número.
>
> Botão `Editar Pessoas` (destacado em vermelho).


<!-- página 84 -->

4.1.4.2. Editar Serviço

O usuário deve conferir os dados do serviço informado na emissão do documento. Caso alguma

informação não esteja correta, deve clicar em “Editar Serviço”, fazer as alterações necessárias e

clicar em “Avançar”.

<!-- figura 3367975f64e9 -->

> **[Figura, página 84, descrita em texto a partir da imagem]**
>
> Tela: revisão da DPS - SERVIÇO
>
> **Serviço Prestado**
> - Código completo do serviço: 14.01.01.000
> - Descrição do serviço: Lubrificação, limpeza, lustração, revisão, carga e recarga, conserto, restauração, blindagem, manutenção e conservação de máquinas, veículos, aparelhos, equipamentos, motores, elevadores ou de qualquer objeto (exceto peças e partes empregadas, que ficam sujeitas ao ICMS).
> - Item da NBS correspondente ao serviço/fornecimento prestado: 120013110 - Serviços de manutenção e reparação de veículos rodoviários motorizados
> - Código indicador da operação: 030101 - Serviço prestado fisicamente sobre a pessoa ou fruído presencialmente por pessoa física - Estabelecimento do fornecedor como local da prestação
> - Local do Fornecimento/Prestação do Serviço: CUBATÃO/SP
> - Local de Incidência do ISSQN: CUBATÃO/SP
> - Descrição do Serviço/Fornecimento: Teste
>
> Botão `Editar Serviço` (destacado em vermelho).

4.1.4.3. Editar Valores

Os valores serão recuperados conforme os dados preenchidos nas etapas anteriores; e o usuário

deve conferir os valores retornados para a emissão do documento. Caso alguma informação não

esteja correta, deve clicar em “Editar Tributação”, fazer as alterações necessárias e clicar em

“Avançar”.

<!-- figura becf445c87fd -->

> **[Figura, página 84, descrita em texto a partir da imagem]**
>
> Tela: revisão da DPS - VALORES
>
> - **Valores do Serviço Prestado**: Valor da operação/serviço prestado: R$ 100,00.
> - **Tributação Municipal**: Tributação do ISSQN sobre o serviço prestado: Operação Tributável; Regime Especial de Tributação: Nenhum; A exigibilidade do recolhimento do ISSQN devido nesta operação está suspensa? Não; Há retenção do ISSQN pelo Tomador ou pelo Intermediário? Não; Este serviço prestado está amparado por algum benefício municipal? Não; Será aplicado algum tipo de Dedução/Redução à base de cálculo do ISSQN? Não.
> - **Tributação Federal**: Situação Tributária do PIS/COFINS/CSLL: 00 - Nenhum; Descrição Contribuições Sociais PIS/COFINS/CSLL: 0 - PIS/COFINS/CSLL Não Retidos.
> - **IBS/CBS**: Código de Situação Tributária: 000 - Tributação integral; Código de Classificação Tributária: 000001 - Situações tributadas integralmente pelo IBS e CBS.
>
> Botão `Editar Tributação` (destacado em vermelho).

Para conferência, é exibida a tela dos valores da NFS-e:


<!-- página 85 -->

<!-- figura 163acc8d8dda -->

> **[Figura, página 85, descrita em texto a partir da imagem]**
>
> Tela: PRÉVIA DOS VALORES DA NFS-E
>
> | Grupo | Item | Valor |
> |---|---|---|
> | ISSQN calculado | Serviço prestado | R$ 100,00 |
> | ISSQN calculado | Base de cálculo | R$ 100,00 |
> | ISSQN calculado | Alíquota aplicada | 2,00% |
> | ISSQN calculado | ISSQN | R$ 2,00 |
> | Tributação federal | PIS - Débito Apuração Própria | R$ 0,00 |
> | Tributação federal | COFINS - Débito Apuração Própria | R$ 0,00 |
> | Tributação federal | Imposto de Renda Retido na Fonte (IRRF) | R$ 0,00 |
> | Tributação federal | Contribuições Sociais - Retidas | R$ 0,00 |
> | Tributação federal | Contribuição Previdenciária - Retida | R$ 0,00 |
> | Valor líquido da NFS-e | Serviço prestado | R$ 100,00 |
> | Valor líquido da NFS-e | Valor total de tributos retidos | R$ 0,00 |
> | Valor líquido da NFS-e | Valor líquido da NFS-e | R$ 100,00 |
> | IBS/CBS | Base de Cálculo IBS/CBS | R$ 98,00 |
> | IBS/CBS | Valor IBS Total | R$ 0,10 |
> | IBS/CBS | Valor CBS Total | R$ 0,88 |
> | IBS/CBS | Alíquota Efetiva CBS | 0,90% |
> | IBS/CBS | Valor IBS Estadual | R$ 0,10 |
> | IBS/CBS | Alíquota Efetiva IBS Estadual | 0,10% |
> | IBS/CBS | Valor IBS Municipal | R$ 0,00 |
> | IBS/CBS | Alíquota Efetiva IBS Municipal | 0,00% |
>
> "Operação de consumo com enquadramento legal em LC 214/2025, tributada conforme Tributação integral. A base de cálculo utilizada é de R$ 98., com alíquota de 0.90%."

4.1.5. NFS-e gerada com sucesso

Após conferir todos os dados informados, o usuário deve clicar em . Será

apresentado um resumo da NFS-e gerada, incluindo a chave de acesso à mesma.

<!-- figura fda8156c7e42 -->

> **[Figura, página 85, descrita em texto a partir da imagem]**
>
> Tela: NFS-e gerada com sucesso
>
> Aviso: "A NFS-e foi gerada com sucesso".
> - Chave de Acesso: (dado de exemplo)
> - Município Gerador da NFS-e: Cubatão/SP
> - Data de Competência
> - Emitente: (dado de exemplo)
> - Tomador: (dado de exemplo)
> - Intermediário: Não informado
> - Serviço prestado: Lubrificação, limpeza, lustração, revisão, carga e recarga, conserto, restauração, blindagem, manutenção e conservação de máquinas, veículos, aparelhos, equipamentos, motores, elevadores ou de qualquer objeto (exceto peças e partes empregadas, que ficam sujeitas ao ICMS).
> - NBS: 120013110 - Serviços de manutenção e reparação de veículos rodoviários motorizados
> - Valor do Serviço: R$ 100,00
> - Tritubação do ISSQN: Operação Tributável
> - Município de Incidência do ISSQN: Cubatão/SP
> - Valor total das deduções: R$ 0,00
> - Valor da base de cálculo: R$ 100,00
> - Alíquota aplicada: 2,00%
> - Valor do ISSQN: R$ 2,00
> - Valor do IBS: R$ 0,10
> - Valor do CBS: R$ 0,88
> - Valor líquido: R$ 100,00
>
> Botões `Baixar XML`, `Baixar DANFSe`, `Visualizar NFS-e`, `NFS-e emitidas`, `Nova NFS-e`.

Após a geração da NFS-e, o Emissor Web permite as seguintes ações:

• Baixar o XML da NFS-e;

• Baixar o DANFSe (Documento Auxiliar de Nota Fiscal de Serviço eletrônica - representação

gráfica da NFS-e com informações resumidas da nota) em formato PDF;

• Visualizar NFS-e (visualização no navegador do emitente em formato web);

• NFS-e emitidas (direciona para a funcionalidade que exibe as NFS-e emitidas pelo usuário);


<!-- página 86 -->

• Nova NFS-e (recomeça o preenchimento da DPS para a geração de uma nova NFS-e);

4.2. Emissão de NFS-e Simplificada (Contribuintes MEI)

<!-- figura 1dddb94711dc -->

> **[Figura, página 86, descrita em texto a partir da imagem]**
>
> Tela: Portal Contribuinte da NFS-e, página inicial, com o menu "Tipos de emissão" aberto
>
> - Cabeçalho: ícones de início, emissão de NFS-e (com o sinal de mais), NFS-e, guias ($) e usuário; aviso "Tempo restante da sessão: 07:32".
> - Quadros da página: Rascunhos; Meus dados; um quadro encoberto pelo menu, do qual se lê "(úl)timos 30 dias".
> - Menu "Tipos de emissão": Emissão completa; Emissão para novas operações; Emissão simplificada; Emissão por decisão administrativa/judicial.
> - Atalhos embaixo: seis ícones, o primeiro é o de emitir NFS-e.
>
> Em destaque (seta): a opção "Emissão simplificada".

Os contribuintes enquadrados como MEI podem emitir uma versão simplificada da NFS-e, ou

seja, o preenchimento de um grupo menor de informações é suficiente para emitir a NFS-e.

Ao final do preenchimento o Emissor Público Nacional NFS-e emite uma NFS-e com o mesmo

leiaute especificado no ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe. A maioria dos campos

necessários e obrigatórios pelo leiaute já foram obtidos através do cadastro do contribuinte.

A obrigatoriedade dos campos, bem como as regras de negócio aplicadas para cada um deles,

são dispostas nas planilhas de leiaute DPS e RN DPS (ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe).

4.2.1. Configuração do sistema para emissão da NFS-e simplificada.

Para a emissão da NFSs-e simplificada, é necessário realizar algumas configurações no sistema.

Acesse as opções "Configurações" e "Serviços Favoritos" no menu superior, preencha as

informações de "Valor aproximado dos Tributos" e crie os serviços favoritos, respectivamente.

Se o usuário acessar a “Emissão Simplificada” e não tiver feito as configurações previamente,

o sistema exibirá a seguinte tela:

<!-- figura 355d56e673ac -->

> **[Figura, página 86, descrita em texto a partir da imagem]**
>
> Tela: aviso de configuração necessária para a emissão simplificada
>
> "**É necessário configurar algumas informações antes de utilizar a emissão simplificada de NFS-e**
> A emissão simplificada necessita de algumas informações pré-configuradas que não foram encontradas para o seu usuário.
> Para acessar estas configurações, acesse as opções "Configurações" e "Serviços Favoritos" no menu superior e preencha as informações de "Valor aproximado dos Tributos" e crie ao menos um serviço favorito, respectivamente.
> Observação importante: A opção "Preencher os valores monetários em cada NFS-e emitida" disponível para o campo "Valor aproximado dos Tributos" na página de "Configurações" não é compatível com a emissão simplificada. Por favor, certifique-se de selecionar uma das outras opções disponíveis."


<!-- página 87 -->

4.2.2. Configurações no menu “Meu Perfil”:

<!-- figura fb527e1aac7e -->

> **[Figura, página 87, descrita em texto a partir da imagem]**
>
> Tela: menu do perfil aberto
>
> Itens: `Meu perfil:`, `Procuração/Representação`, `Configurações` (destacado em vermelho), `Serviços Favoritos`, `Sair com segurança`.

O sistema exibirá a seguinte tela:

<!-- figura c0a78aa70c3c -->

> **[Figura, página 87, descrita em texto a partir da imagem]**
>
> Tela: Configurações, usuário MEI
>
> **INFORMAÇÕES PESSOAIS**: "O e-mail e o telefone informados abaixo podem ser diferentes das informações cadastradas no município e/ou nas bases de dados da RFB. Por este motivo, para cada NFS-e emitida pelo Emissor Nacional Web, eles serão utilizados no grupo de informações da DPS conforme o tipo de emitente (prestador, tomador ou intermediário) e serão impressos na DANFSe somente quando forem ausentes nas fontes cadastrais oficiais." Campos `E-mail`, `Telefone`.
>
> **VALOR APROXIMADO DOS TRIBUTOS**: `Opção atual no Simples Nacional*`: Optante - Microempreendedor Individual (MEI). "* A informação acima foi obtida na base do Simples Nacional na data atual (26/05/2025). Esta informação pode variar conforme alterações na base do Simples Nacional." "As opções configuráveis para os valores aproximados dos tributos variam de acordo com a opção atual do Estabelecimento no Simples Nacional." "Selecione abaixo a opção que melhor atende ao seu perfil. Para cada emissão de NFS-e, a opção selecionada abaixo influenciará no cálculo/exibição dos valores totais dos tributos Federais, Estaduais e Municipais."
> Opções: Preencher os valores monetários em cada NFS-e emitida; Configurar os valores percentuais correspondentes; Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014).
>
> Botão `Salvar`.

Informar o e-mail e telefone e marcar a opção para os cálculos/exibição dos valores totais dos

tributos Federais, Estaduais e Municipais.

Clicar em e voltar para a emissão simplificada.

4.2.3. Criando serviços favoritos

<!-- figura 329e435902b6 -->

> **[Figura, página 87, descrita em texto a partir da imagem]**
>
> Tela: menu do perfil com "Serviços Favoritos" indicado
>
> Menu: Meu perfil:; Procuração/Representação; Configurações; `Serviços Favoritos` (seta vermelha); Sair com segurança. Ao fundo, a Home do portal.


<!-- página 88 -->

O sistema exibirá a tela abaixo para inclusão de

<!-- figura 3c0d411903e0 -->

> **[Figura, página 88, descrita em texto a partir da imagem]**
>
> Tela: apresentação dos Serviços Favoritos
>
> Trilha: Home :: Serviços Favoritos.
> "**Indique os serviços prestados com maior frequência e simplifique a emissão das NFS-e.**
> Esta funcionalidade permite que você selecione até 10 dos serviços da lista de serviços municipal e vincule informações personalizadas individualmente à eles. No momento da emissão da NFS-e, ao selecionar um dos serviços favoritos cadastrados, o Sistema Nacional da NFS-e irá importar as informações e preencher automaticamente os campos relacionados, agilizando o processo de emissão.
> O cadastramento de pelo menos um serviço favorito é um dos pré-requisitos para utilização do aplicativo móvel de emissão de NFS-e e também da funcionalidade "Emissão Simplificada" disponível no Portal do Contribuinte (WEB)."
>
> Botão `+ Novo Serviço Favorito`.

Preencher os campos:

1) Apelido (termo que ajudará o emissor, posteriormente, a identificar o serviço pré-

configurado dentro do Sistema Nacional da NFS-e. Deve ter no máximo 50 caracteres).

2) Código de Tributação Nacional – selecionar dentre os códigos da lista;

3) Item da NBS correspondente ao serviço prestado. A Nomenclatura Brasileira de Serviços

Intangíveis e Outras Operações que Produzam Variações no Patrimônio (NBS) é o

classificador nacional para a identificação dos serviços e viabiliza adequadamente a

elaboração fiscalização e avaliação de políticas públicas de forma integrada. Selecionar

dentre os valores cadastrados.

4) Descrição do serviço.

<!-- figura 86d580b1e235 -->

> **[Figura, página 88, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, "Cadastrar serviço favorito"
>
> - "Municípios" * (desabilitado: Petrolina/PE)
> - "Apelido" * (ajuda)
> - "Código de Tributação Nacional" * (lista, Selecione...)
> - "Item da NBS correspondente ao serviço prestado" (ajuda; lista, Selecione...)
> - "Descrição do Serviço" * (área de texto, "Total de caracteres: 0 / 2000")
> - Botões: Salvar, Cancelar
>
> Texto abaixo: "[...] o preenchimento de todos os campos, clicar em [botão Salvar]."

Após o preenchimento de todos os campos, clicar em .

O serviço cadastrado será exibido na tela inicial, onde será possível editá-lo ou excluí-lo; ou,

ainda, cadastrar um novo serviço favorito.


<!-- página 89 -->

<!-- figura d51ad7a71131 -->

> **[Figura, página 89, descrita em texto a partir da imagem]**
>
> Tela: lista de Serviços favoritos após cadastro
>
> Aviso: "O serviço favorito foi cadastrado com sucesso". Botão `+ Novo Serviço Favorito` (destacado), botão de atualizar, busca "Pesquisa por apelido e/ou descrição". Colunas `Código Serviço`, `Apelido`; linha: 01.01.01.000, serviço de tecnologia. Menu da linha (destacado): `Editar`, `Excluir`. "Total de 1 registro".

4.2.4. Emitir NFS-e

Após as configurações feitas acima, para os serviços cadastrados como “favoritos”, é possível a

Emissão Simplificada da NFS-e.

<!-- figura 1dddb94711dc -->

> **[Figura, página 89, descrita em texto a partir da imagem]**
>
> Tela: Portal Contribuinte da NFS-e, página inicial, com o menu "Tipos de emissão" aberto
>
> - Cabeçalho: ícones de início, emissão de NFS-e (com o sinal de mais), NFS-e, guias ($) e usuário; aviso "Tempo restante da sessão: 07:32".
> - Quadros da página: Rascunhos; Meus dados; um quadro encoberto pelo menu, do qual se lê "(úl)timos 30 dias".
> - Menu "Tipos de emissão": Emissão completa; Emissão para novas operações; Emissão simplificada; Emissão por decisão administrativa/judicial.
> - Atalhos embaixo: seis ícones, o primeiro é o de emitir NFS-e.
>
> Em destaque (seta): a opção "Emissão simplificada".

Será apresentado um formulário simplificado para preenchimento de três informações:

Identificador do cliente (o tomador/adquirente do serviço), Serviço prestado (o Código de

Tributação Nacional do serviço, mas que será apresentado na lista conforme apelido dos “Serviços

Favoritos” previamente cadastrados) e Valor do serviço prestado.

<!-- figura 6a4242c7f1f6 -->

> **[Figura, página 89, descrita em texto a partir da imagem]**
>
> Tela: emissão simplificada - INFORMAÇÕES DA DPS
>
> Campos `CPF/CNPJ do Cliente` (busca e pessoas), `Nome/Razão Social do Cliente` (desabilitado), `Serviço prestado*` (lista, com botão de editar), `Valor do serviço prestado*` (R$). Botão `Emitir NFS-e`.

Para quase todos os serviços prestados, estes campos serão suficientes para a

emissão simplificada para contribuintes MEI.

Caso o serviço prestado seja uma obra ou atividade de evento, o sistema solicitará

informações adicionais de preenchimento que identificarão a obra ou seu local de execução para

obras; e datas inicial/final e o identificador ou seu local de execução no caso de atividade de evento.


<!-- página 90 -->

| Campo |  | Descrição |  | Tipo |  | Ocorrênci |  | Ação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  | a |  |  |
| CPF/CNPJ do Cliente | Informação sobre o CPF/CNPJ do tomador/adquirente |  | Numérico |  | Obrigatório |  |  | Incluir o CPF/CNPJ do tomador/adquirente. Pode-se recuperar os dados dos últimos tomadores/ adquirentes clicando em |
| Nome/Razão Social do Cliente | Informação sobre o Nome/Razão Social do Cliente |  | Texto |  | Obrigatório |  |  | Preenchimento automático pelo sistema com busca no cadastro CPF/CNPJ |
| Serviço Prestado | Informação sobre o serviço prestado. A lista exibe os serviços favoritos previamente cadastrados. Obs: caso deseje-se adicionar algum serviço à lista, basta cadastrar “novo serviço” na funcionalidade de “Serviços Favoritos”, item 4.2.3. acima. |  | Combo |  | Obrigatório |  |  | Selecionar um serviço prestado da lista |
| Descrição do Serviço | Campo acionado se clicar no editar (canto direito) do campo “Serviço Prestado”. O texto informado neste campo será utilizado somente na |  | Texto |  | Opcional |  |  | Editar ou complementar o texto salvo na descrição do serviço quando cadastrado como “Serviço Favorito” |


<!-- página 91 -->

|  | emissão da NFS-e que está sendo emitida. Não altera o texto cadastrado no “Serviço Favorito”. |  |  |  |
| --- | --- | --- | --- | --- |
| Valor do serviço prestado | Informação sobre o valor total cobrado pelo serviço prestado, em moeda nacional. | Valor | Obrigatório | Incluir valor total do serviço, em reais. |
| Serviço – Informações para Obra (Subitens 7.02 e 7.05) Quando a emissão da NFS-e refere-se a serviço de obra, alguns campos adicionais devem ser informados. O primeiro deles é marcar a opção se vai ser informado o Código de obra ou Endereço no Brasil. Conforme a opção marcada, o sistema exibirá campos diferentes a serem preenchidos. |  |  |  |  |
| Opção: Código de Obra |  |  |  |  |
| Código da Obra | Informação sobre o número de | Texto | Obrigatório | Incluir o código da obra |

<!-- figura 57399eb65a4d -->

> **[Figura, página 91, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, serviço prestado
>
> - "Serviço prestado" * (ajuda): lista; ao lado, botão de lápis destacado com caixa vermelha.
> - "Descrição do serviço" (ajuda): área de texto, "Total de caracteres: 0 / 2000".

<!-- figura 92dc36087e38 -->

> **[Figura, página 91, descrita em texto a partir da imagem]**
>
> Tela: INFORMAÇÕES PARA OBRA na emissão simplificada
>
> "Informe uma da opções abaixo*": Código de obra; Endereço no Brasil.

<!-- figura a8f2c735c99d -->

> **[Figura, página 91, descrita em texto a partir da imagem]**
>
> Tela: obra identificada por código
>
> "Informe uma da opções abaixo*": `Código de obra` (marcada); Endereço no Brasil. Campos `Código da Obra*` e `Selecione o município onde o serviço foi prestado:*` (lista).


<!-- página 92 -->

|  | identificação da obra |  |  |  |
| --- | --- | --- | --- | --- |
| Município onde o serviço foi prestado | Informação do nome do município ao qual pertence a obra no Brasil | Texto | Obrigatório | Selecionar um dos municípios disponibilizados na lista |
| Opção: Endereço no Brasil |  |  |  |  |
| CEP | Informação do Código de endereçamento postal no Brasil | Numérico | Obrigatório | Informar o CEP do local da obra. |
| Município | Informação do nome do município ao qual pertence a obra no Brasil | Texto | Obrigatório | Recupera as informações de Município na tabela TOM com o CEP informado |
| Bairro | Informação do nome do bairro | Texto | Obrigatório | Recupera as informações de logradouro na tabela TOM com o CEP informado |
| Logradouro | Informação do nome do logradouro | Texto | Obrigatório | Recupera as informações de logradouro na tabela TOM com o CEP informado |
| Número | Informação do número do logradouro | Texto | Obrigatório | Incluir o número do logradouro |

<!-- figura 7f6ee2232b80 -->

> **[Figura, página 92, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, dados da obra
>
> - "Informe uma da opções abaixo" *: **Código de obra** (marcado) / Endereço no Brasil
> - "Código da Obra" * (texto)

<!-- figura 0320ab752a5f -->

> **[Figura, página 92, descrita em texto a partir da imagem]**
>
> Tela: obra identificada por endereço no Brasil
>
> "Informe uma da opções abaixo*": Código de obra; `Endereço no Brasil` (marcada). Campos `CEP*` (busca), `Município*` (desabilitado), `Bairro*`, `Logradouro*`, `Número*`, `Complemento`.


<!-- página 93 -->

| Complemento | Informação do complemento do logradouro | Texto | Opcional | Incluir o complemento do logradouro |
| --- | --- | --- | --- | --- |
| Serviço – Informações para Atividades de Eventos (Subitens do item 12 ou o subitem 17.10 do Código de Tributação Nacional) Quando o serviço favorito cadastrado é um serviço constante dos subitens do item 12 ou subitem 17.10 do código de tributação nacional, serão exibidos alguns campos sobre o endereço do evento. |  |  |  |  |
| Data Inicial | Data em que se iniciou a prestação do serviço | Data | Obrigatório | Incluir a data de início do serviço |
| Data Final | Data em que se foi ou será concluída a prestação do serviço | Data | Obrigatório | Incluir a data final do serviço |
| Opção: Identificador |  |  |  |  |
| Identificador do Evento | Código identificador da atividade do evento determinado pela Administração Tributária | Código | Opcional | Incluir código de identificação da atividade do evento |

<!-- figura 02008d8c883a -->

> **[Figura, página 93, descrita em texto a partir da imagem]**
>
> Tela: INFORMAÇÕES PARA ATIVIDADE DE EVENTO
>
> Campos `Data Inicial*`, `Data Final*`, `Descrição*` ("Total de caracteres: 0 / 255"), `Município da atividade/evento` (lista). "Selecione uma da opções abaixo:*": Identificador; Endereço no Brasil; Endereço no exterior.

<!-- figura 66271b0adbdf -->

> **[Figura, página 93, descrita em texto a partir da imagem]**
>
> Tela: evento por identificador, com município
>
> "Informe uma da opções abaixo*": `Identificador` (marcado); Endereço no Brasil. Campos `Identificador do Evento*` e `Selecione o município onde o serviço foi prestado:*` (lista).

<!-- figura 40a1874aa3fd -->

> **[Figura, página 93, descrita em texto a partir da imagem]**
>
> Tela: evento por identificador
>
> "Informe uma da opções abaixo*": `Identificador` (marcado); Endereço no Brasil. Campo `Identificador do Evento*`.


<!-- página 94 -->

| Município da atividade/evento | Informação do nome município no qual a atividade de evento ocorreu | Texto | Obrigatório | Essa informação só deve ser fornecida pelo emitente quando: 1) Forem serviços dos subitens 12.13 e 17.10; e 2) O local do evento for diverso do local da prestação do serviço. |
| --- | --- | --- | --- | --- |
| Opção: Endereço no Brasil |  |  |  |  |
| CEP | Informação do Código de endereçamento postal no Brasil | Numérico | Obrigatório | Informar o CEP do local do evento |
| Município | Informação do nome do município ao qual pertence a obra no Brasil | Texto | Obrigatório | Recupera as informações de Município na tabela TOM com o CEP informado |
| Bairro | Informação do nome do bairro | Texto | Obrigatório | Recupera as informações de logradouro na tabela TOM com o CEP informado |
| Logradouro | Informação do nome do logradouro | Texto | Obrigatório | Recupera as informações de logradouro na tabela TOM com o CEP informado |

<!-- figura ca6f7ea59b5f -->

> **[Figura, página 94, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, identificador ou endereço
>
> "Informe uma da opções abaixo" *: Identificador / **Endereço no Brasil** (marcado). Campos: CEP * (com botão de busca); Município * (desabilitado); Bairro *; Logradouro *; Número *; Complemento.


<!-- página 95 -->

| Número | Informação do número do logradouro | Texto | Obrigatório | Incluir o número do logradouro |
| --- | --- | --- | --- | --- |
| Complemento | Informação do complemento do logradouro | Texto | Opcional | Incluir o complemento do logradouro |

Após o preenchimento dos dados obrigatórios, conforme o serviço prestado, deve-se clicar no

ícone .

4.2.5. NFS-e gerada com sucesso

Será apresentado um resumo da NFS-e gerada, incluindo a chave de acesso à mesma.

<!-- figura 5b990ae171d9 -->

> **[Figura, página 95, descrita em texto a partir da imagem]**
>
> Tela: NFS-e emitida pela emissão simplificada
>
> Trilha: Home :: Emissão Simplificada. Aviso: "A NFS-e foi emitida com sucesso".
> - Chave de Acesso: (dado de exemplo)
> - Município Gerador da NFS-e: Cubatão/SP
> - Município de Incidência do ISSQN: Cubatão/SP
> - Data de Competência: 24/07/2026
> - Data da geração: 24/07/2026
> - Emitente: (dado de exemplo)
> - Tomador: (dado de exemplo)
> - Serviço prestado: Programação.
> - Valor da base de cálculo: -
> - Alíquota aplicada: -
> - Valor do ISSQN: -
> - Valor líquido: R$ 100,00
>
> Botões `Baixar XML`, `Baixar DANFSe`, `Visualizar NFS-e`, `NFS-e emitidas`, `Nova NFS-e`.

Após a NFS-e gerada com sucesso o Emissor Web permite ações:

• Baixar o XML da NFS-e;

• Baixar o DANFSe (Documento Auxiliar de Nota Fiscal de Serviço eletrônica - representação

gráfica da NFS-e com informações resumidas da nota) em formato PDF;

• Visualizar NFS-e (visualização no navegador do emitente em formato web);

• NFS-e emitidas (direciona para a funcionalidade que exibe as NFS-e emitidas pelo usuário);

• Nova NFS-e (recomeça o preenchimento da DPS para a geração de uma nova NFS-e);

4.3. Emissão por decisão administrativa ou judicial

A emissão de notas pelo fluxo de decisão administrativa ou judicial possibilita a geração dos

documentos fiscais sem a necessidade de validação completa das regras de negócio aplicáveis ao

processo padrão de emissão, conforme estabelecido no ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe,

na planilha RN_DPS_NFS-e, coluna “L”.

Essa funcionalidade tem como objetivo atender às determinações estabelecidas por tais

decisões, sendo importante ressaltar que o contribuinte deve estar devidamente vinculado a uma

decisão reconhecida pelo município.


<!-- página 96 -->

4.3.1. Inclusão de NFS-e por decisão administrativa/judicial

Para inclusão de uma nota referente a decisão administrativa ou judicial, deve-se clicar na

opção “Emissão por decisão administrativa/judicial” existente no menu “Tipos de emissão”:

<!-- figura 52993434aaf5 -->

> **[Figura, página 96, descrita em texto a partir da imagem]**
>
> Tela: Portal Contribuinte da NFS-e, página inicial, com o menu "Tipos de emissão" aberto
>
> - Cabeçalho: ícones de início, emissão de NFS-e (com o sinal de mais), NFS-e, guias ($) e usuário; aviso "Tempo restante da sessão: 07:32".
> - Quadros da página: Rascunhos; Meus dados; um quadro encoberto pelo menu, do qual se lê "(úl)timos 30 dias".
> - Menu "Tipos de emissão": Emissão completa; Emissão para novas operações; Emissão simplificada; Emissão por decisão administrativa/judicial.
> - Atalhos embaixo: seis ícones, o primeiro é o de emitir NFS-e.
>
> Em destaque (seta): a opção "Emissão por decisão administrativa/judicial".

Caso o contribuinte não esteja vinculado a nenhuma decisão administrativa/judicial em nenhum

município conveniado, será apresentada a tela a seguir:

<!-- figura ee3f7c229af7 -->

> **[Figura, página 96, descrita em texto a partir da imagem]**
>
> Tela: emissão por decisão administrativa/judicial não permitida
>
> "**A emissão de NFS-e por decisão administrativa/judicial não está disponível para seu usuário.**
> O Sistema Nacional da NFS-e permite que determinados contribuintes em determinadas prestações de serviços possam realizar as suas emissões sem obedecerem aos ditames/regras da Lei Complementar 116/2003. Essa realidade se impõe nas administrações tributárias uma vez que, via decisões administrativas e/ou judiciais, há compreensões/interpretações distintas do que preconizam os mandamentos legais.
> Para ter acesso à este tipo de emissão, é necessário que o município conveniado ao Sistema Nacional da NFS-e realize o devido registro da decisão administrativa/judicial, informando o(s) contribuinte(s) e serviço(s) envolvido(s).
> No momento, o Sistema Nacional da NFS-e não possui nenhum registro para este tipo de emissão vinculado ao seu CNPJ/CPF."

Caso contrário, se o usuário estiver vinculado a qualquer decisão administrativa/judicial, será

exibida a tela abaixo para inclusão das informações:

<!-- figura 2523c647a3af -->

> **[Figura, página 96, descrita em texto a partir da imagem]**
>
> Tela: emissão por decisão administrativa/judicial, etapa Pessoas
>
> Aviso: "A emissão de NFS-e por decisão administrativa/judicial permite que determinados contribuintes em determinadas prestações de serviços possam realizar as suas emissões sem obedecerem aos ditames/regras da Lei Complementar 116/2003. Todas as informações prestadas neste tipo de emissão são de total responsabilidade do emitente da NFS-e. O Sistema Nacional da NFS-e realiza apenas validações mínimas de integridade do documento."
> **INFORMAÇÕES GERAIS**: `Preencher as informações IBS/CBS?*` (Sim; Não); `Data de Competência*`; caixa `Informar série e número da DPS`.
> **EMITENTE DA NFS-E**: `Você irá emitir esta NFS-e como?*`: Prestador/Fornecedor (marcado); Tomador/Adquirente; Intermediário.

A prestação das informações segue o mesmo fluxo de uma emissão normal, com algumas

particularidades:

No passo “Pessoas”:

• Informar a data de competência, observando o início de vigência do cadastro da decisão


<!-- página 97 -->

administrativa/judicial pelo município de emissão que autorizou o usuário a emitir uma

NFS-e por decisão administrativa/judicial;

• Informar os demais campos da tela, atentando para a possibilidade de informar o mesmo

CPF/CNPJ do emitente como tomador/adquirente, destinatário e intermediário do

serviço.

Para o passo “Serviço”:

• Informar os campos obrigatórios na tela, atentando para a seleção do município de

incidência, que neste caso não é recuperado automaticamente pelo sistema;

• Com relação ao “Código de Tributação Nacional“, serão exibidos apenas os serviços

cadastrados pelo município de emissão como parte de uma decisão

administrativa/judicial favorável ao emitente desta NFS-e.

• O preenchimento dos grupos obra/imóvel, atividade de evento e comércio exterior é

opcional.

Finalmente, no passo “Valores”:

• É necessário informar todos os campos de valores, entre os quais: alíquota, base de

cálculo e valor do ISSQN, tendo em vista que os cálculos automáticos não são realizados;

• Também é necessário informar os valores da NFS-e, p. ex. “Valor Líquido da NFS-e”, que

no fluxo normal são calculados automaticamente.

Após o preenchimento das informações nos passos anteriores, basta clicar em “Emitir NFS-e”

para finalizar o processo.

4.3.2. Consulta de NFS-e emitida por decisão administrativa / judicial

Para identificar as NFS-e emitidas pelo fluxo de decisão administrativa/judicial, basta acessar a

opção “NFS-e Emitidas” no menu “Consultas” e localizar as notas emitidas que possuem a

identificação abaixo (ícone com detalhe azul - ):

<!-- figura e499f6ae208e -->

> **[Figura, página 97, descrita em texto a partir da imagem]**
>
> Tela: Notas emitidas, com marcação de decisão administrativa/judicial
>
> Trilha: Home :: NFS-e :: Emitidas. Botão `+ Nova NFS-e`, atualizar, busca "Pesquisar pessoa física ou jurídica". Colunas `Emissão`, `Emitida para`, `Competência`, `Município Emissor`, `Preço Serviço`. Linhas (todas "Tomador e Intermediário não identificados"):
> - 18/09/2025 | 01/2025 | 20,00
> - 15/05/2025 | 05/2025 | 100.000,00
> - 15/05/2025 | 05/2025 | 10.000.000,00
> - 09/04/2025 | 04/2025 | 100.000,00
>
> Ícones de situação destacados em vermelho (três primeiras linhas), com a dica "NFS-e emitida via decisão administrativa/judicial".

4.3.3. Cancelar NFS-e emitidas por decisão administrativa / judicial

Para cancelar uma nota emitida pelo fluxo de decisão administrativa/judicial, deve-se acessar

a opção “NFS-e Emitidas” no menu “Consultas” e identificar a nota que deseja cancelar.

No menu lateral da nota desejada, selecionar a opção “Cancelar NFS-e” conforme a tela abaixo:


<!-- página 98 -->

<!-- figura 2ac26afe2e51 -->

> **[Figura, página 98, descrita em texto a partir da imagem]**
>
> Tela: menu de ações de uma nota emitida
>
> Menu (botão de três pontos destacado): Visualizar; Substituir; Cancelar NFS-e; Download XML; Download DANFS-e. Coluna Município: Belo Horizonte/MG.

Preencher as informações da janela aberta e clicar em “Cancelar NFS-e”. A nota cancelada terá

seu status alterado conforme a tela abaixo:

<!-- figura 0151d0fcc65b -->

> **[Figura, página 98, descrita em texto a partir da imagem]**
>
> Tela: coluna Situação com nota marcada
>
> Colunas `Município`, `Valor (R$)`, `Situação`; linhas de Belo Horizonte/MG com 2.000,00; 5.000,00; 3.000,00; 5.000,00; 5.000,00; 5.000,00. Destacado em vermelho o ícone de situação com X na linha de 5.000,00 (a segunda).

4.3.4. Substituir NFS-e emitida por decisão administrativa / judicial

Para substituir uma nota emitida por decisão administrativa/judicial, deve-se acessar a opção

“NFS-e Emitidas” no menu “Consultas” e identificar a nota que deseja substituir.

No menu lateral, selecionar a opção “Substituir”:

<!-- figura 758cdff72ec4 -->

> **[Figura, página 98, descrita em texto a partir da imagem]**
>
> Tela: menu de ações com "Substituir" destacado
>
> Itens: Visualizar; `Substituir` (destacado em vermelho); Cancelar NFS-e; Download XML; Download DANFS-e. Colunas ao fundo: `Preço Serviço (R$)`, `Situação`.

O sistema verificará se a nota selecionada pode ser substituída por outra emitida tanto pelo

fluxo padrão quanto pelo fluxo de decisão administrativa ou judicial. Caso essa substituição seja

possível, será exibida uma janela para que o emitente escolha qual fluxo deseja utilizar:


<!-- página 99 -->

<!-- figura 2855de828258 -->

> **[Figura, página 99, descrita em texto a partir da imagem]**
>
> Tela: janela SUBSTITUIÇÃO DE NFS-E
>
> Aviso: "O Sistema Nacional da NFS-e identificou uma decisão administrativa/judicial cadastrada em favor do emitente da NFS-e selecionada no município de emissão e data de competência correspondente. Esta NFS-e pode ser substituída utilizando o fluxo de emissão normal o utilizando o fluxo de emissão por decisão administrativa/judicial."
> "Selecione abaixo a opção desejada e clique em "Confirmar" para iniciar a substituição da NFS-e:"
> - Emitir nova NFS-e em substituição à NFS-e selecionada
> - Emitir nova NFS-e por decisão administrativa/judicial em substituição à NFS-e selecionada (marcada)
>
> Botões `Confirmar`, `Fechar`.

Após selecionar o fluxo desejado e clicar em “Confirmar”, o sistema irá direcionar para o fluxo

de emissão por substituição.

4.4. Emissão de NFS-e Para Novas Operações

A Emissão Para Novas Operações contempla operações a serem formalizadas por NFS-e e que

são enquadradas como novos fatos geradores, no campo de incidência do IBS e da CBS, mas que

não eram operações formalizadas por documento fiscal.

Os novos fatos geradores devem ser formalizados a partir da informação dos novos códigos:

|  | Código |  |  | Descrição |  |
| --- | --- | --- | --- | --- | --- |
| 99.02.01 |  |  | Operações com Bens Imateriais Não Classificados em Itens Anteriores |  |  |
| 99.03.01 |  |  | Locação de Bens Imóveis |  |  |
| 99.03.02 |  |  | Cessão Onerosa de Bens Imóveis |  |  |
| 99.03.03 |  |  | Arrendamento de Bens Imóveis |  |  |
| 99.03.04 |  |  | Servidão, Cessão de Uso ou de Espaço de Bens Imóveis (quando não caracterizem operações tributáveis pelo ISSQN) |  |  |
| 99.03.05 |  |  | Permissão de Uso ou Direito de Passagem de Bens Imóveis (quando não caracterizem operações tributáveis pelo ISSQN) |  |  |
| 99.04.01 |  |  | Locação de Bens Móveis |  |  |
| 99.05.01 |  |  | Operações Condominiais (taxas e demais valores cobrados pelo condomínio edilício, desde que não caracterizem operações enquadradas em outros códigos de tributação nacional da NFS-e) |  |  |

Por padrão da plataforma NFS-e, os itens de serviço 99 não destacam ISSQN no documento

fiscal.


<!-- página 100 -->

O código 99.01.01 - Outros serviços sem a incidência de ISSQN e ICMS deve ser utilizado

somente quando houver operação eventualmente sujeita à incidência do IBS ou da CBS, mas não

do ISSQN, e que não se enquadre em nenhum dos casos descritos na tabela acima.

Para os serviços do subitem 99.03, deve-se utilizar o código NBS 1.1002.10.00 quando o

objeto da operação for um imóvel residencial ou 1.1002.20.00 quando for não residencial.

O código 99.05.01 deve ser utilizado para a emissão do documento fiscal para formalização

das operações de condomínios relacionadas ao tratamento das informações decorrentes dos rateios

condominiais previstos na legislação tributária vigente.

Os documentos fiscais dos novos fatos geradores deverão ser autorizados exclusiva e

diretamente pelos Emissores Públicos Nacionais (Sefin Nacional) via API, Emissor Web ou emissor

para dispositivos móveis (APP). Esses documentos não deverão ser autorizados nos sistemas

próprios dos municípios para posterior compartilhamento com o repositório nacional. Caso os

municípios autorizem esses documentos fiscais em seus sistemas próprios, eles serão rejeitados ao

serem compartilhados com o ADN (repositório nacional) da NFS-e.

Como os documentos que formalizam as operações consideradas novos fatos geradores são

autorizados no ambiente nacional, inicialmente, todo CPF e todo CNPJ será autorizado a utilizar os

emissores públicos nacionais disponíveis (API, Web ou APP), mesmo que o seu Município de

domicílio/estabelecimento tenha optado por não utilizar os emissores públicos nacionais, conforme

parametrização no Painel Administrativo Municipal.

Para emitir a nota fiscal, basta clicar no ícone marcado na imagem abaixo e selecionar a

opção “Emissão para novas operações”:

<!-- figura 98c8fbcf55eb -->

> **[Figura, página 100, descrita em texto a partir da imagem]**
>
> Tela: Portal Contribuinte da NFS-e, página inicial, com o menu "Tipos de emissão" aberto
>
> - Cabeçalho: ícones de início, emissão de NFS-e (com o sinal de mais), NFS-e, guias ($) e usuário; aviso "Tempo restante da sessão: 07:32".
> - Quadros da página: Rascunhos; Meus dados; um quadro encoberto pelo menu, do qual se lê "(úl)timos 30 dias".
> - Menu "Tipos de emissão": Emissão completa; Emissão para novas operações; Emissão simplificada; Emissão por decisão administrativa/judicial.
> - Atalhos embaixo: seis ícones, o primeiro é o de emitir NFS-e.
>
> Em destaque (seta): a opção "Emissão para novas operações".

Para preencher a NFS-e, serão consideradas regras de acordo com as opções de cada

conjunto de informações solicitadas nas etapas Pessoas, Operação, Valores e Emitir NFS-e.

A obrigatoriedade dos campos, bem como as regras de negócio aplicadas a cada um deles,

estão dispostas nas planilhas de leiaute DPS e RN DPS (ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe).

4.4.1. PASSO 1 – Pessoas

Nesta tela, é feito o preenchimento dos dados dos participantes da NFS-e, quais sejam,

emitente, prestador/fornecedor, tomador/adquirente e destinatário.

Também são preenchidas nesta tela a data de competência e a informação sobre a operação se

tratar ou não de uma compra governamental.


<!-- página 101 -->

A obrigatoriedade dos campos, bem como as regras de negócio aplicadas a cada um deles, são

as mesmas aplicáveis à emissão completa e estão dispostas na tabela do título 4.1.1.

<!-- figura b02f677d1c43 -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Fluxo: passos da emissão para novas operações
>
> 1. Pessoas
> 2. Operação
> 3. Valores
> 4. Emitir NFS-e
>
> Passo atual em destaque: Pessoas. Os demais ainda não foram feitos.

<!-- figura 0894ad0a0cb8 -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Tela: Informações gerais (* obrigatório)
>
> - Data de Competência *, com calendário.
> - Você irá emitir esta NFS-e como? *: Prestador/Fornecedor; Tomador/Adquirente; Intermediário.
> - Caixa de marcar: Informar série e número da DPS.

<!-- figura a3a525d3ca23 -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Tela: seção EMITENTE DA NFS-E
>
> Campos `Município*` (lista, "Selecione..."), `Indicador Municipal`, `CPF`, `Nome` (desabilitados); botão `Exibir detalhes do emitente`.

<!-- figura 281ee5ac25e3 -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Tela: seções COMPRAS GOVERNAMENTAIS e TOMADOR/ADQUIRENTE DO SERVIÇO
>
> - "A operação se trata de uma compra governamental?": Sim; Não.
> - "Onde está localizado o estabelecimento/domicílio?*": Brasil; Exterior; Tomador/Adquirente não informado (marcada).

<!-- figura adce6d0d545f -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Tela: seções DESTINATÁRIO DO SERVIÇO e INTERMEDIÁRIO DO SERVIÇO
>
> - "Para fins de apuração do IBS/CBS, o destinatário é o próprio adquirente?": Sim; Não.
> - "Onde está localizado o estabelecimento/domicílio?*": Brasil; Exterior; Intermediário não informado (marcada).

Após o preenchimento dos campos da etapa “Pessoas”, clicar em .

4.4.2. PASSO 2 – Operação

<!-- figura 71c54b6505e9 -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Fluxo: passos da emissão para novas operações
>
> 1. Pessoas
> 2. Operação
> 3. Valores
> 4. Emitir NFS-e
>
> Passo atual em destaque: Operação. Pessoas e Valores aparecem em verde, como já feitos; Emitir NFS-e ainda não.

Nesta tela, é feito o preenchimento da operação realizada pela pessoa física ou jurídica

emitente da NFS-e.


<!-- página 102 -->

A obrigatoriedade dos campos, bem como as regras de negócio aplicadas para cada um deles,

estão dispostas nas planilhas de leiaute DPS e RN DPS (ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe).

<!-- figura 8b0d8cffc519 -->

> **[Figura, página 102, descrita em texto a partir da imagem]**
>
> Tela: passo Operação (* obrigatório)
>
> Local da operação/entrega ou disponibilização do bem móvel/bem imaterial:
>
> - País * (Brasil)
> - Município *
>
> Detalhes da operação (campos desabilitados até escolher o local):
>
> - Código da Operação *
> - Item da NBS correspondente ao serviço/fornecimento prestado *
> - Código de Situação Tributária *
> - Código de Classificação Tributária *
> - Código indicador da operação *
> - Descrição da Operação (até 2000 caracteres)

<!-- figura 7e8be3d638c5 -->

> **[Figura, página 102, descrita em texto a partir da imagem]**
>
> Tela: Informações complementares
>
> - Número do documento de responsabilidade técnica
> - Documento de referência
> - Informações complementares (até 2000 caracteres)
> - Número do Pedido, Ordem de Compra, Ordem de Serviço ou Projeto que autorize a prestação do serviço/fornecimento em operações B2B
>
> Botões: Voltar; Avançar.

|  | Campo |  |  | Descrição |  |  | Tipo |  |  | Ocorrência |  |  | Ação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LOCAL DA OPERAÇÃO/ENTREGA OU DISPONIBILIZAÇÃO DO BEM MÓVEL/BEM IMATERIAL |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| País |  |  | País onde ocorreu a operação ou disponibilização. |  |  | Combo |  |  | Obrigatório |  |  | Selecionar um dos países da lista constantes da TAB.PAIS_ISO2 do Anexo_A- |  |  |


<!-- página 103 -->

|  |  |  |  | Municipio_IBGE- Paises_ISO2-V1.00- Snnfse-20251210. |
| --- | --- | --- | --- | --- |
| Município | Município onde ocorreu a operação ou disponibilização, quando ocorrerem no Brasil. | Combo | Obrigatório | Caso o país informado para a prestação do serviço seja o Brasil, selecionar o município onde ocorreu a operação ou disponibilização (digitar pelo menos 3 caracteres para realizar a busca). |
| DETALHES DA OPERAÇÃO |  |  |  |  |
| Código da Operação | Código de Tributação Nacional da operação | Combo | Obrigatório | Selecionar o Código de Tributação Nacional conforme o Anexo_B- Nbs2- Lista_Servico_Naciona l-Snnfse-V1.01- 20260122: |
| Item da NBS correspondente ao serviço/fornecimento prestado | Informação sobre a NBS - Nomenclatura Brasileira de Serviços | Combo | Obrigatório | Selecionar a NBS correspondente ao serviço prestado |
| Código de Situação Tributária | Informação sobre o código de situação tributária aplicável | Combo | Obrigatório | Selecionar o CST aplicável: |

<!-- figura bea77cb1a3f4 -->

> **[Figura, página 103, descrita em texto a partir da imagem]**
>
> Tela: lista aberta do campo "Código da Operação" *
>
> | Código | Operação |
> |---|---|
> | 99.02.01 | Operações com bens imateriais não classificadas em itens anteriores |
> | 99.03.01 | Locação de bens imóveis |
> | 99.03.02 | Cessão onerosa de bens imóveis |
> | 99.03.03 | Arrendamento de bens imóveis |
> | 99.03.04 | Servidão, cessão de uso ou de espaço de bens imóveis |
> | 99.03.05 | Permissão de uso ou direito de passagem de bens imóveis |
> | 99.04.01 | Locação de bens móveis |
> | 99.05.01 | Operações condominiais |


<!-- página 104 -->

| Código de Classificação Tributária | Informação sobre o código de classificação tributária aplicável | Combo | Obrigatório | Selecionar o código de classificação tributária aplicável. Obs.: a lista de códigos exibida dependerá do CST selecionado anteriormente |
| --- | --- | --- | --- | --- |
| Código indicador da operação | Informação sobre o código indicador da operação | Combo | Obrigatório | Selecionar o código indicador da operação correspondente, conforme lista do AnexoVII- IndOp_IBSCBS |
| Descrição da Operação | Descrição da operação realizada | Texto | Obrigatório | Incluir uma descrição detalhada da operação realizada |
| Mais campos deverão ser preenchidos a depender do Código de Tributação Nacional selecionado. |  |  |  |  |
| INFORMAÇÕES DO IMÓVEL Para os códigos de operação 99.03.01, 99.03.02, 99.03.03, 99.03.04 e 99.03.05, o campo INFORMAÇÕES DO IMÓVEL abrirá para preenchimento. |  |  |  |  |
| Município | Município de localização do imóvel | Combo | Obrigatório | Selecionar o município (digitar pelo menos 3 |

<!-- figura fc747d09bbb0 -->

> **[Figura, página 104, descrita em texto a partir da imagem]**
>
> Tela: lista "Código de Situação Tributária*"
>
> Opções visíveis:
> - 000 - Tributação integral
> - 010 - Tributação com alíquotas uniformes
> - 011 - Tributação com alíquotas uniformes reduzidas
> - 200 - Alíquota reduzida
> - 220 - Alíquota fixa
> - 221 - Alíquota fixa proporcional

<!-- figura 34e45d603a75 -->

> **[Figura, página 104, descrita em texto a partir da imagem]**
>
> Tela: Informações do imóvel (* obrigatório)
>
> - Município do Imóvel *
> - Botões: Incluir Grupo Locação; Incluir Unidade Imobiliária; Incluir Parcelas Não Integrante BC.


<!-- página 105 -->

|  |  |  |  | caracteres para realizar a busca) |
| --- | --- | --- | --- | --- |
| INCLUIR GRUPO LOCAÇÃO |  |  |  |  |
| Valor total da operação com bem imóvel | Informar o valor total da operação | Valor | Obrigatório | Informar o valor total da operação de locação, cessão onerosa ou arrendamento de bens imóveis associado ao aluguel renda ou equivalente, conforme art. 255 da LC 214/2025. Não deverá ser inserido neste campo o valor proporcional do coproprietário. |
| Percentual de Copropriedade | Informar o percentual de copropriedade | Valor | Obrigatório | Caso só haja um locador, cedente ou arrendador, informar 100% |
| Valor Total do Desconto Incondicionado | Informar o valor total do desconto incondicionado (desconto oferecido sem que haja necessidade de que alguma condição seja cumprida para sua obtenção. É concedido por | Valor | Opcional | Informar o valor total do desconto incondicionado na operação de locação, cessão onerosa ou arrendamento de bens imóveis |

<!-- figura 14d812a1edcc -->

> **[Figura, página 105, descrita em texto a partir da imagem]**
>
> Tela: Incluir grupo locação (* obrigatório)
>
> - Valor total da operação com bem imóvel * (R$)
> - Percentual de Copropriedade * (%)
> - Valor total do Desconto Incondicionado (R$)
> - Valor total do Desconto Condicionado (R$)
> - Data de Vencimento Original, com calendário


<!-- página 106 -->

|  | vontade do prestador/ fornecedor sem qualquer imposição e reduzirá o valor do serviço prestado). |  |  |  |
| --- | --- | --- | --- | --- |
| Valor Total do Desconto Condicionado | Informar o valor total do desconto condicionado (desconto oferecido desde que alguma condição seja cumprida para sua obtenção. Depende de condição posterior à emissão da NFS-e. A base de cálculo não é reduzida por este desconto). | Valor | Opcional | Informar o valor total do desconto condicionado na operação de locação, cessão onerosa ou arrendamento de bens imóveis |
| Data de Vencimento Original | Informar a data de vencimento | Data | Opcional | Informar a data de vencimento original do aluguel, renda ou equivalente na operação de locação, cessão onerosa ou arrendamento de bens imóveis |
| INCLUIR UNIDADE IMOBILIÁRIA Caso a opção selecionada seja Código do Cadastro Imobiliário Brasileiro – CIB, deverá ser informado o código de identificação único e nacional do imóvel: |  |  |  |  |

<!-- figura 6436d1f22c0a -->

> **[Figura, página 106, descrita em texto a partir da imagem]**
>
> Tela: Incluir unidade imobiliária (* obrigatório)
>
> - Selecione uma da opções abaixo *: Código do Cadastro Imobiliário Brasileiro - CIB; Endereço no Brasil.
> - Inscrição Imobiliária Fiscal


<!-- página 107 -->

| Caso a opção selecionada seja Endereço no Brasil, deverá ser informado o endereço completo: A Inscrição Imobiliária Fiscal é o código fornecido pela prefeitura para a identificação da obra ou para fins de recolhimento do IPTU: Devem ser incluídas todas as unidades imobiliárias que compõem a mesma operação e elas devem, obrigatoriamente, estar localizadas no mesmo município. |  |  |  |  |
| --- | --- | --- | --- | --- |
| INCLUIR PARCELAS NÃO INTEGRANTE BC Para cada unidade imobiliária incluída, pode ser incluído grupo de informações relativas a valores de ajuste (dedução/redução) da base de cálculo do IBS e da CBS referentes às operações de locação, cessão onerosa ou arrendamento de bens imóveis. |  |  |  |  |
| Tipo de Parcela | Informar o tipo de parcela não integrante da base de cálculo do IBS e da CBS | Combo | Obrigatório | Selecionar o tipo de parcela não integrante da base de cálculo do IBS e da CBS: 01 - Tributos inclusos no aluguel ou equivalente (Ex.: IPTU, Contribuição de melhoria) - apenas para NBS 1.1002.10.00 ou |

<!-- figura b36b1a29170a -->

> **[Figura, página 107, descrita em texto a partir da imagem]**
>
> Tela: unidade imobiliária pelo CIB (* obrigatório)
>
> - Selecione uma da opções abaixo *: Código do Cadastro Imobiliário Brasileiro - CIB (marcado); Endereço no Brasil.
> - Código do Cadastro Imobiliário Brasileiro *

<!-- figura 7947acb3d745 -->

> **[Figura, página 107, descrita em texto a partir da imagem]**
>
> Tela: unidade imobiliária pelo endereço (* obrigatório)
>
> - Selecione uma da opções abaixo *: Código do Cadastro Imobiliário Brasileiro - CIB; Endereço no Brasil (marcado).
> - CEP *, com o botão de pesquisar
> - Município * (desabilitado)
> - Bairro *
> - Logradouro *
> - Número *
> - Complemento

<!-- figura 36c89f3e8187 -->

> **[Figura, página 107, descrita em texto a partir da imagem]**
>
> Tela: campo Inscrição Imobiliária Fiscal, não obrigatório.

<!-- figura 14473b5e5cb0 -->

> **[Figura, página 107, descrita em texto a partir da imagem]**
>
> Tela: Incluir parcelas não integrante BC (* obrigatório)
>
> - Unidade imobiliária selecionada * (lista)
> - Tipo de parcela * (lista)
> - Valor da parcela * (R$)


<!-- página 108 -->

|  |  |  |  | 1.1002.20.00 02 - Emolumento incluso no aluguel ou equivalente - apenas para NBS 1.1002.10.00 ou 1.1002.20.00 03 - Condomínio incluso no aluguel ou equivalente - apenas para NBS 1.1002.10.00 ou 1.1002.20.00 04 - Redutor Social - apenas para a NBS 1.1002.10.00 99 - Outras parcelas inclusas no aluguel ou equivalente |
| --- | --- | --- | --- | --- |
| Descrição do tipo de parcela | Descrever o tipo de parcela | Texto | Obrigatório | Descrição do tipo de parcela não integrante da base de cálculo do IBS e da CBS quando a opção de Tipo de Parcela for 99. |
| Valor da parcela | Informar o valor não incluso na base de cálculo do IBS e da CBS | Valor | Obrigatório | Valor monetário utilizado para não inclusão na base de cálculo do IBS e da CBS da NFS-e que está sendo emitida. Não deve ser inserido o valor proporcional do coproprietário. |


<!-- página 109 -->

| BENS MÓVEIS Para o código 99.04.01, o campo BENS MÓVEIS deverá ser preenchido: |  |  |  |  |
| --- | --- | --- | --- | --- |
| Código NCM do bem móvel | Informar o código da Nomenclatura Comum do Mercosul (NCM) do bem móvel objeto da locação. | Combo | Obrigatório | Selecionar o código da NCM (digitar pelo menos 3 caracteres para realizar a busca) |
| Descrição do bem móvel | Descrição do bem móvel objeto da locação. | Texto | Obrigatório | Descrição da NCM. |
| Quantidade | Quantidade de bens móveis objeto da locação. | Valor | Obrigatório | Informar a quantidade de bens móveis objeto da locação. |
| INFORMAÇÕES DO IMÓVEL Para o código 99.05.01, o campo INFORMAÇÕES DO IMÓVEL deverá ser preenchido: |  |  |  |  |
| Município | Município de localização do imóvel | Combo | Obrigatório | Selecionar o município (digitar pelo menos 3 caracteres para realizar a busca) |

<!-- figura f9d86a9945d0 -->

> **[Figura, página 109, descrita em texto a partir da imagem]**
>
> Tela: Novo bem móvel (* obrigatório)
>
> - Código NCM do bem móvel * (lista)
> - Descrição do bem móvel (desabilitado)
> - Quantidade *

<!-- figura 11a435e35225 -->

> **[Figura, página 109, descrita em texto a partir da imagem]**
>
> Tela: imóvel e condomínio (* obrigatório)
>
> Informações do imóvel:
>
> - Município do Imóvel *
> - Botão: Incluir Unidade Imobiliária
>
> Condomínios:
>
> - Data de vencimento *, com calendário
> - Botões: Nova Cobrança; Novo Detalhamento Cobrança; Novo Desconto


<!-- página 110 -->

| Caso a opção selecionada seja Código do Cadastro Imobiliário Brasileiro – CIB, deverá ser informado o código de identificação único e nacional do imóvel: Caso a opção selecionada seja Endereço no Brasil, deverá ser informado o endereço completo: A Inscrição Imobiliária Fiscal é o código fornecido pela prefeitura para a identificação da obra ou para fins de recolhimento do IPTU: |  |  |  |  |
| --- | --- | --- | --- | --- |
| Data de vencimento | Data de vencimento original das taxas e demais valores condominiais cobrados do condômino. | Data | Obrigatório | Informar a data de vencimento original das taxas e demais valores condominiais cobrados do condômino |
| Tipo de cobrança | Informações das cobranças das taxas e demais valores | Combo | Obrigatório | Selecionar o tipo de cobrança: |

<!-- figura 72971aaeca6f -->

> **[Figura, página 110, descrita em texto a partir da imagem]**
>
> Tela: Incluir unidade imobiliária (* obrigatório)
>
> - Selecione uma da opções abaixo *: Código do Cadastro Imobiliário Brasileiro - CIB; Endereço no Brasil.
> - Inscrição Imobiliária Fiscal

<!-- figura b36b1a29170a -->

> **[Figura, página 110, descrita em texto a partir da imagem]**
>
> Tela: unidade imobiliária pelo CIB (* obrigatório)
>
> - Selecione uma da opções abaixo *: Código do Cadastro Imobiliário Brasileiro - CIB (marcado); Endereço no Brasil.
> - Código do Cadastro Imobiliário Brasileiro *

<!-- figura 7947acb3d745 -->

> **[Figura, página 110, descrita em texto a partir da imagem]**
>
> Tela: unidade imobiliária pelo endereço (* obrigatório)
>
> - Selecione uma da opções abaixo *: Código do Cadastro Imobiliário Brasileiro - CIB; Endereço no Brasil (marcado).
> - CEP *, com o botão de pesquisar
> - Município * (desabilitado)
> - Bairro *
> - Logradouro *
> - Número *
> - Complemento

<!-- figura 36c89f3e8187 -->

> **[Figura, página 110, descrita em texto a partir da imagem]**
>
> Tela: campo Inscrição Imobiliária Fiscal, não obrigatório.

<!-- figura 1dc7091adc62 -->

> **[Figura, página 110, descrita em texto a partir da imagem]**
>
> Tela: Nova cobrança (* obrigatório)
>
> - Tipo de cobrança * (lista)
> - Valor da cobrança * (R$)


<!-- página 111 -->

|  | condominiais cobrados do condômino |  |  | 01 - Condomínio Ordinário 02 - Condomínio Privativo 03 - Fundo De Promoção E Propaganda (FPP) 04 - Impostos e Taxas 05 - Fundo de Reserva 99 - Outra Cobrança |
| --- | --- | --- | --- | --- |
| Valor da cobrança | Valor das cobranças das taxas e demais valores condominiais cobrados do condômino | Valor | Obrigatório | Informar o valor das cobranças das taxas e demais valores condominiais cobrados do condômino |
| Cobrança selecionada | Tipo de cobrança informado anteriormente | Combo | Obrigatório | Selecionar a cobrança informada anteriormente. |
| Tipo do detalhamento de cobrança | Informações relativas ao detalhamento das cobranças | Combo | Obrigatório | Selecionar: 001 - Cond. Comum CRD 002 - Cond. Comum M2 003 - Cond. Comum Fixo 004 - Cond. Comum |

<!-- figura 2bafff3fba92 -->

> **[Figura, página 111, descrita em texto a partir da imagem]**
>
> Tela: Novo detalhamento cobrança (* obrigatório)
>
> - Cobrança selecionada * (lista)
> - Tipo do detalhamento de cobrança * (lista, desabilitada até escolher a cobrança)
> - Descrição do tipo de detalhamento de cobrança (até 150 caracteres)
> - Valor do detalhamento de cobrança * (R$)


<!-- página 112 -->

|  |  |  |  | Fração 005 - Cond. Comum Percentual 006 - Condomínio CMM 007 - Energia Elétrica 008 - Água 009 - Ar-Condicionado 010 - Telefone 011 - Internet 012 - Controle de Pragas 013 - Exaustão 014 - Gás 015 - IPTU 016 - Taxa Área 017 - Manutenção 018 - Multa 019 - Seguro 020 - Taxa Bombeiro 021 - Taxa Administração 022 - Taxa Foro 023 - Limpeza 024 - Taxa de Lixo 025 - Tapume 026 - Instalação Alarme 027 - Segurança 028 - Fundo de Promoção e Propaganda |
| --- | --- | --- | --- | --- |


<!-- página 113 -->

|  |  |  |  | 029 - Análise de Projeto 030 - Fundo de Reserva 031 - Laudos e Vistorias 032 - Detecção de Fumaça 033 - Reanálise de Projeto 034 - Taxa Extra 035 - Área Vaga 036 - Condomínio Irrecuperável 999 - Outro A informação do grupo de informações de detalhamento das cobranças é facultativa. Contudo, caso seja informada, deve ter correlação com o tipo de cobrança: - Tipo de cobrança 01, detalhamento da cobrança 001, 002, 003, 004, 005, 006, 018, 0035, 036 ou 999 - Tipo de cobrança 02, detalhamento da cobrança 007, 008, 009, 010, 011, 012, 013, 014, 017, 018, 019, 023, 025, |
| --- | --- | --- | --- | --- |


<!-- página 114 -->

|  |  |  |  | 026, 027, 029, 031, 032, 033, 034 ou 999 - Tipo de cobrança 03, detalhamento da cobrança 018, 028 ou 999 - Tipo de cobrança 04, detalhamento da cobrança 015, 016, 020, 021, 022, 024 ou 999 - Tipo de cobrança 05, detalhamento da cobrança 018, 030 ou 999 - Tipo de cobrança 99, detalhamento da cobrança qualquer valor |
| --- | --- | --- | --- | --- |
| Descrição do tipo de detalhamento da cobrança | Descrição do tipo de detalhamento da cobrança | Texto | Obrigatório | Somente deve ser informado quando o detalhamento da cobrança for 999. |
| Valor do detalhamento de cobrança | Valor detalhado da cobrança que irá compor o valor de cobrança | Valor | Obrigatório | Informar o valor detalhado da cobrança que irá compor o valor de cobrança |
| Tipo de desconto | Tipo de desconto | Combo | Obrigatório | 1 - Desconto Incondicionado |

<!-- figura 256e04952f10 -->

> **[Figura, página 114, descrita em texto a partir da imagem]**
>
> Tela: Novo desconto (* obrigatório)
>
> - Tipo de desconto * (lista)
> - Descrição do tipo de desconto (até 150 caracteres)
> - Valor do desconto * (R$)


<!-- página 115 -->

|  |  |  |  | (desconto oferecido sem que haja necessidade de que alguma condição seja cumprida para sua obtenção. É concedido por vontade do prestador/ fornecedor sem qualquer imposição e reduz o valor do serviço prestado) 2 - Desconto Condicionado (desconto oferecido desde que alguma condição seja cumprida para sua obtenção. Depende de condição posterior à emissão da NFS-e. A base de cálculo não é reduzida por este desconto) |
| --- | --- | --- | --- | --- |
| Descrição do tipo de desconto | Descrição do tipo do desconto aplicado pelo condomínio | Texto | Opcional | Descrever o tipo do desconto aplicado pelo condomínio. |
| Valor do desconto | Valor do desconto | Valor | Obrigatório | Os valores informados devem corresponder aos valores de desconto incondicional e de desconto condicional, conforme o tipo de desconto informado. |

Após o preenchimento dos campos da etapa “Operação”, clicar em .


<!-- página 116 -->

4.4.3. PASSO 3 – Valores

<!-- figura 41e6f862e650 -->

> **[Figura, página 116, descrita em texto a partir da imagem]**
>
> Fluxo: passos da emissão para novas operações
>
> 1. Pessoas
> 2. Operação
> 3. Valores
> 4. Emitir NFS-e
>
> Passo atual em destaque: Valores. Pessoas e Operação aparecem em verde, como já feitos; Emitir NFS-e ainda não.

Nesta tela, deverão ser preenchidos os valores do fornecimento ou serviço prestado que

originou a emissão da NFS-e.

A obrigatoriedade dos campos dessa tela, bem como as regras de negócio aplicadas para cada

um deles, estão nas planilhas de leiaute DPS e RN DPS (ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe).

| VALORES DO FORNECIMENTO/SERVIÇO PRESTADO e IBS/CBS Para os códigos de operação 99.02.01 e 99.04.01, deve ser preenchido o valor da operação/serviço prestado. Para os demais códigos de operação, o preenchimento ocorre automaticamente a partir das informações prestadas na tela “Operação”. |  |  |  |  |
| --- | --- | --- | --- | --- |
| AJUSTE DA BASE DE CÁLCULO DO ISSQN E/OU IBS/CBS Exibe campos para o ajuste da base de cálculo do IBS/CBS: |  |  |  |  |
| Valor monetário | Valor de ajuste | Valor | Obrigatório | Informar o valor |

<!-- figura 6b4da1d673ac -->

> **[Figura, página 116, descrita em texto a partir da imagem]**
>
> Tela: passo Valores (campos desabilitados, com os valores cobertos na imagem; * obrigatório)
>
> Valores do fornecimento/serviço prestado:
>
> - Valor da operação/serviço prestado * (R$)
> - Desconto incondicionado (R$)
> - Desconto condicionado (R$)
>
> IBS/CBS:
>
> - Código de Situação Tributária
> - Código de Classificação Tributária

<!-- figura affc0d0485d4 -->

> **[Figura, página 116, descrita em texto a partir da imagem]**
>
> Tela: seção AJUSTE DA BASE DE CÁLCULO DO ISSQN E/OU IBS/CBS
>
> "Será aplicado algum tipo de ajuste à base de cálculo do ISSQN e/ou IBS/CBS?": Não (marcada); Sim.

<!-- figura 6f1d0f66f4da -->

> **[Figura, página 116, descrita em texto a partir da imagem]**
>
> Tela: ajuste da base de cálculo com "Sim" marcado
>
> **AJUSTE DA BASE DE CÁLCULO DO ISSQN E/OU IBS/CBS**
> "Será aplicado algum tipo de ajuste à base de cálculo do ISSQN e/ou IBS/CBS?": Não; Sim (marcada).
> "Selecione abaixo um dos tipos disponíveis": Valor monetário; Valor percentual; `Documentos` (caixa marcada).
> Botão `+ Incluir Documento`. Campo desabilitado em R$: `Valor do Ajuste da BC IBS/CBS Comércio Exterior`.


<!-- página 117 -->

|  | monetário da base de cálculo |  |  | monetário a ser utilizado como ajuste da base de cálculo. O valor deve ser menor do que o valor da operação ou serviço prestado. |
| --- | --- | --- | --- | --- |
| Valor percentual | O valor do ajuste da base de cálculo será calculado pelo percentual informado | Valor | Obrigatório | Informar o valor percentual a ser utilizado como ajuste da base de cálculo. |
| Case existam documentos a serem incluídos, será necessário incluir as informações relativas a eles: |  |  |  |  |
| Ao clicar em , abrirá a tela para inclusão das informações referentes aos documentos vinculados ao ajuste: |  |  |  |  |
| OUTROS TRIBUTOS |  |  |  |  |

<!-- figura 6f1d0f66f4da -->

> **[Figura, página 117, descrita em texto a partir da imagem]**
>
> Tela: ajuste da base de cálculo com "Sim" marcado
>
> **AJUSTE DA BASE DE CÁLCULO DO ISSQN E/OU IBS/CBS**
> "Será aplicado algum tipo de ajuste à base de cálculo do ISSQN e/ou IBS/CBS?": Não; Sim (marcada).
> "Selecione abaixo um dos tipos disponíveis": Valor monetário; Valor percentual; `Documentos` (caixa marcada).
> Botão `+ Incluir Documento`. Campo desabilitado em R$: `Valor do Ajuste da BC IBS/CBS Comércio Exterior`.

<!-- figura e0cdae1a68e0 -->

> **[Figura, página 117, descrita em texto a partir da imagem]**
>
> Tela: janela INCLUIR DOCUMENTO
>
> Campos: `Tipo de Ajuste da Base de Cálculo*` (lista), `Tipo de documento*` (lista), `Data da emissão`, `Data de competência`, `Valor Total do Documento*` (R$), `Valor para Ajuste da Base de Cálculo*` (R$), caixa `Identificar fornecedor`. Botões `Incluir`, `Fechar`.


<!-- página 118 -->

|  | Quando o emitente tem os tributos relacionados apurados pelo Simples Nacional, as informações de Tributação Federal já estarão preenchidas e não podem ser alteradas. |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| PIS/COFINS – Os campos a serem preenchidos dependem da opção da “Situação Tributária do PIS/COFINS” selecionada. |  |  |  |  |  |
| Situação Tributária do PIS/COFINS |  | Informação sobre o tipo de situação tributária do PIS/COFINS | Combo | Opcional | Selecionar dentre os tipos de situação tributária da lista disponibilizada. |
| BC PIS/COFINS |  | Total do valor da base de cálculo para PIS/COFINS | Valor | Conforme Regra de Negócio | Incluir o valor informado |
| PIS - Alíquota |  | Valor do percentual a ser aplicado | Valor percentual | Conforme Regra de Negócio | Incluir percentual informado |
| PIS - Débito Apuração Própria |  | Valor calculado do imposto pela alíquota informada | Valor | Conforme Regra de Negócio | Calculado automaticamente, conforme BC e alíquota informadas. |
| COFINS - Alíquota |  | Valor do percentual a ser aplicado | Valor percentual | Conforme Regra de Negócio | Incluir percentual informado |
| COFINS - Débito Apuração Própria |  | Valor calculado do imposto pela alíquota informada | Valor | Conforme Regra de Negócio | Calculado automaticamente, conforme BC e alíquota informadas. |
| Tipo retenção do |  | Informação sobre o | Combo | Obrigatório | Informar o tipo de |

<!-- figura 0947bf4b5599 -->

> **[Figura, página 118, descrita em texto a partir da imagem]**
>
> Tela: seção OUTROS TRIBUTOS
>
> `Situação Tributária do PIS/COFINS`: 00 - Nenhum. `Tipo de retenção do PIS/COFINS/CSLL`: 0 - PIS/COFINS/CSLL Não Retidos. Campos em R$: `IRRF`, `Contribuições Sociais - Retidas` (desabilitado), `Contribuição Previdenciária - Retida`.

<!-- figura 84f1365a61a3 -->

> **[Figura, página 118, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, Situação Tributária do PIS/COFINS
>
> - "Situação Tributária do PIS/COFINS": lista (Selecione...)


<!-- página 119 -->

| PIS/COFINS/CSLL | tipo de retenção de PIS/COFINS e CSLL |  |  | retenção de PIS/COFINS e CSLL, conforme lista disponibilizada. |
| --- | --- | --- | --- | --- |
| Outros Tributos Federais |  |  |  |  |
| IRRF | Valor do IRRF retido, conforme legislação própria | Valor | Opcional | Incluir o valor do IRRF, se aplicável |
| Contribuições Sociais - Retidas | Valor de PIS/COFINS e CSLL retidos, conforme legislação própria | Valor | Opcional | Incluir o valor de PIS/COFINS e CSLL retidos, se aplicável |
| Contribuição Previdenciária - Retida | Valor da Contribuição Previdenciária Patronal retida, conforme legislação própria | Valor | Opcional | Incluir o valor da Contribuição Previdenciária Patronal, se aplicável |
| VALOR APROXIMADO DOS TRIBUTOS Para isto, acesse a opção "Configurações" no menu “Meu Perfil”. Selecionar uma das opções e preencher os campos exibidos. A opção “Informar alíquota do Simples Nacional” será exibida somente para os optantes desse regime. Nesse caso, a ME/EPP informará a alíquota nominal à qual está sujeita nos termos do |  |  |  |  |

<!-- figura b4511be8ae32 -->

> **[Figura, página 119, descrita em texto a partir da imagem]**
>
> Tela: lista "Tipo de retenção do PIS/COFINS/CSLL"
>
> Opções:
> - Selecione...
> - 0 - PIS/COFINS/CSLL Não Retidos
> - 3 - PIS/COFINS/CSLL Retidos
> - 4 - PIS/COFINS Retidos, CSLL Não Retido
> - 5 - PIS Retido, COFINS/CSLL Não Retido
> - 6 - COFINS Retido, PIS/CSLL Não Retido

<!-- figura d85e1e345eb8 -->

> **[Figura, página 119, descrita em texto a partir da imagem]**
>
> Tela: valores aproximados dos tributos (* obrigatório)
>
> Aviso: "As informações dos valores aproximados dos tributos podem ser pré-configuradas, agilizando a emissão da NFS-e. Para isto, acesse a opção "Configurações" no menu principal."
>
> Selecione abaixo uma das opções disponíveis *:
>
> - Preencher os valores monetários em cada NFS-e emitida
> - Configurar os valores percentuais correspondentes

<!-- figura f9e27744cb00 -->

> **[Figura, página 119, descrita em texto a partir da imagem]**
>
> Tela: opções do valor aproximado dos tributos
>
> Opções (nenhuma marcada): `Preencher os valores monetários em cada NFS-e emitida`; `Configurar os valores percentuais correspondentes`; `Informar alíquota do Simples Nacional`.


<!-- página 120 -->

| referido regime, conforme o art. 9º, do Decreto 8.264/2014, que regulamenta a Lei 12.741/2012. |  |  |  |  |
| --- | --- | --- | --- | --- |
| Federal | Informação sobre o valor monetário total para os tributos Federais da NFS-e em relação ao valor do serviço. | Valor | Obrigatório | Preencher com o valor monetário total para os tributos Federais da NFS- e em relação ao valor do serviço. |
| Estadual | Informação sobre o valor monetário total para os tributos Estaduais da NFS-e em relação ao valor do serviço. | Valor | Obrigatório | Preencher com o valor monetário total para os tributos estaduais da NFS- e em relação ao valor do serviço. |
| Municipal | Informação sobre o valor monetário total para o imposto municipal da NFS-e em relação ao valor do serviço. | Valor | Obrigatório | Preencher com o valor monetário total para o imposto municipal da NFS-e em relação ao valor do serviço. |
| Federal | Informação dos valores percentuais totais para os tributos Federais. | Valor | Obrigatório | Informar o valor percentual total de impostos federais da NFS- e em relação ao valor total do serviço. |
| Estadual | Informação dos valores percentuais totais para os tributos estaduais. | Valor | Obrigatório | Informar o valor percentual total de impostos estaduais da NFS-e em relação ao valor total do serviço. |
| Municipal | Informação dos valores percentuais | Valor | Obrigatório | Informar o valor percentual total do |

<!-- figura 665f986df685 -->

> **[Figura, página 120, descrita em texto a partir da imagem]**
>
> Tela: opção "Preencher os valores monetários em cada NFS-e emitida" marcada (* obrigatório)
>
> - Federal * (R$)
> - Estadual * (R$)
> - Municipal * (R$)

<!-- figura ac45978e13cb -->

> **[Figura, página 120, descrita em texto a partir da imagem]**
>
> Tela: opção "Configurar os valores percentuais correspondentes" marcada (* obrigatório)
>
> - Federal * (%)
> - Estadual * (%)
> - Municipal * (%)


<!-- página 121 -->

|  | totais para o imposto municipal. |  |  | imposto municipal da NFS-e em relação ao valor total do serviço. |
| --- | --- | --- | --- | --- |

Após o preenchimento dos campos da etapa “Valores”, clicar em .

4.4.4. PASSO 4 – Emitir NFS-e

<!-- figura 0bd884242666 -->

> **[Figura, página 121, descrita em texto a partir da imagem]**
>
> Fluxo: passos da emissão para novas operações
>
> 1. Pessoas
> 2. Operação
> 3. Valores
> 4. Emitir NFS-e
>
> Passo atual em destaque: Emitir NFS-e. Os três anteriores aparecem em verde, como já feitos.
>
> Aviso: "Por favor, revise sua Declaração de Prestação de Serviço (DPS) e confira o cálculo prévio do imposto devido. Se necessário, altere as informações prestadas nos passos anteriores. Em seguida, emita a sua Nota Fiscal de Serviço Eletrônica (NFS-e)."

Será apresentado um resumo dos itens informados em cada um dos passos de preenchimento

da NFS-e. Neste momento, o usuário tem a possibilidade de retornar e alterar as informações

prestadas antes de solicitar a emissão da NFS-e.

Neste passo, é importante que se confira o cálculo prévio dos tributos devidos. Se necessário,

é possível a alteração das informações prestadas nos passos anteriores.

O acionamento do comando “Emitir NFS-e” envia as informações preenchidas nos passos

anteriores para o Serviço de Geração de NFS-e da Sefin Nacional NFS-e, o qual retorna o XML da

NFS-e gerada.

4.4.4.1. PESSOAS

O usuário deve conferir os dados das pessoas envolvidas na emissão do documento. Caso

alguma informação não esteja correta, clicar em “Editar Pessoas”, fazer as alterações necessárias

e clicar em “Avançar”.

<!-- figura 49a0f09ce8b1 -->

> **[Figura, página 121, descrita em texto a partir da imagem]**
>
> Tela: revisão, quadro Pessoas (valores cobertos na imagem)
>
> - Informações Gerais: Data de Competência; Preencher as informações IBS/CBS; Para fins de apuração do IBS/CBS, o destinatário é o próprio adquirente.
> - Informações do Emitente: Você irá emitir esta NFS-e como; CNPJ; Indicador Municipal; Nome/Razão Social; Telefone; E-mail.
> - Tomador/Adquirente do Serviço: CNPJ; Nome/Razão Social; CEP; Município; Bairro; Logradouro; Número.
>
> Em destaque: botão Editar Pessoas.


<!-- página 122 -->

4.4.4.2. OPERAÇÃO

O usuário deve conferir os dados da operação informada no preenchimento do documento. Caso

alguma informação não esteja correta, clicar em “Editar Operação”, fazer as alterações necessárias

e clicar em “Avançar”.

<!-- figura 56206ca0c31f -->

> **[Figura, página 122, descrita em texto a partir da imagem]**
>
> Tela: revisão, quadro Operação (valores cobertos na imagem)
>
> - Operação Prestada: Código da Operação; Item da NBS correspondente ao serviço/fornecimento prestado; Código indicador da operação; Local do Fornecimento/Prestação do Serviço; Descrição do Serviço/Fornecimento.
>
> Em destaque: botão Editar Operação.

4.4.4.3. VALORES

Os valores serão recuperados conforme os dados preenchidos nas etapas anteriores. O usuário

deve conferir os valores retornados para a emissão do documento. Caso alguma informação não

esteja correta, clicar em “Editar Tributação”, fazer as alterações necessárias e clicar em “Avançar”.

<!-- figura 565b3d87e223 -->

> **[Figura, página 122, descrita em texto a partir da imagem]**
>
> Tela: revisão, quadro Valores (valores cobertos na imagem)
>
> - Valores da Operação Prestada: Valor da operação/serviço prestado.
> - IBS/CBS: Código de Situação Tributária; Código de Classificação Tributária.
>
> Em destaque: botão Editar Tributação.

Para conferência, é exibida a tela dos valores da NFS-e:

<!-- figura f7be4d9db258 -->

> **[Figura, página 122, descrita em texto a partir da imagem]**
>
> Tela: Prévia dos valores da NFS-e (valores de exemplo da imagem)
>
> | Quadro | Linha | Valor |
> |---|---|---|
> | Outros Tributos | PIS - Débito Apuração Própria | R$ 0,00 |
> | Outros Tributos | COFINS - Débito Apuração Própria | R$ 0,00 |
> | Outros Tributos | Imposto de Renda Retido na Fonte (IRRF) | R$ 0,00 |
> | Outros Tributos | Contribuições Sociais - Retidas | R$ 0,00 |
> | Outros Tributos | Contribuição Previdenciária - Retida | R$ 0,00 |
> | Valor líquido da NFS-e | Serviço prestado | R$ 2.000,00 |
> | Valor líquido da NFS-e | Valor total de tributos retidos | R$ 0,00 |
> | Valor líquido da NFS-e | Valor líquido da NFS-e | R$ 2.000,00 |
> | IBS/CBS | Base de Cálculo IBS/CBS | R$ 2.000,00 |
> | IBS/CBS | Valor IBS Total | R$ 2,00 |
> | IBS/CBS | Valor CBS Total | R$ 224,00 |
> | IBS/CBS | Alíquota Efetiva CBS | 11,20% |
> | IBS/CBS | Valor IBS Estadual | R$ 1,00 |
> | IBS/CBS | Alíquota Efetiva IBS Estadual | 0,05% |
> | IBS/CBS | Valor IBS Municipal | R$ 1,00 |
> | IBS/CBS | Alíquota Efetiva IBS Municipal | 0,05% |


<!-- página 123 -->

4.4.5. NFS-e Gerada com sucesso

Após conferir todos os dados informados, o usuário deve emitir a NFS-e clicando em:

Será apresentado um resumo da NFS-e gerada, incluindo a chave de acesso à mesma:

<!-- figura 5387a2789008 -->

> **[Figura, página 123, descrita em texto a partir da imagem]**
>
> Tela: "A NFS-e foi gerada com sucesso" (valores cobertos na imagem)
>
> - Campos: Chave de Acesso; Município Gerador da NFS-e; Data de Competência; Emitente; Tomador; Intermediário; Serviço prestado; NBS; Valor do Serviço; Tritubação do ISSQN (assim na tela); Valor total do Ajuste de Base de Cálculo; Valor da base de cálculo; Valor do IBS; Valor do CBS; Valor líquido.
> - Botões: Baixar XML; Baixar DANFSe; Visualizar NFS-e; NFS-e emitidas; Nova NFS-e.

Após a geração da NFS-e, o Emissor Web permite as seguintes ações:

• Baixar o XML da NFS-e;

• Baixar o DANFSe (Documento Auxiliar de Nota Fiscal de Serviço eletrônica - representação

gráfica da NFS-e com informações resumidas da nota) em formato PDF;

• Visualizar NFS-e (visualização no navegador do emitente em formato web);

• NFS-e emitidas (direciona para a funcionalidade que exibe as NFS-e emitidas pelo usuário);

• Nova NFS-e (recomeça o preenchimento para a geração de uma nova NFS-e).

5. Consultas NFS-e Emitidas

<!-- figura f5e7c06b1282 -->

> **[Figura, página 123, descrita em texto a partir da imagem]**
>
> Tela: menu de consultas com "NFS-e Emitidas" indicada
>
> Menu "Consultas:" `NFS-e Emitidas` (seta vermelha); NFS-e Recebidas; Rascunhos. "Tempo restante da sessão: 13:15".

Ao clicar no ícone “NFS-e emitidas” no menu “Consultas”, o usuário consulta as NFS-e emitidas.

Na tela serão exibidos alguns campos de cada uma das NFS-e (Emissão, Emitida para,

Competência, Município Emissor, Preço Serviço (R$), Situação):


<!-- página 124 -->

<!-- figura 356522c14bcd -->

> **[Figura, página 124, descrita em texto a partir da imagem]**
>
> Tela: Notas emitidas com menu de ações aberto
>
> Botão `+ Nova NFS-e`, atualizar, busca. Colunas `Emissão`, `Emitida para`, `Competência`, `Município Emissor`, `Preço S[...]`. Linhas (todas "Tomador e Intermediário não identificados"): 10/04/2025 (04/2025); 10/12/2024 (12/2024), três vezes, a última com 22.000,00. "Total de 4 registros". Menu: Visualizar; Substituir; Cancelar NFS-e; Download XML; Download DANFS-e.

A partir da listagem das NFS-e emitidas o emitente pode filtrar as notas conforme filtros

descritos no campo de pesquisa da aplicação. O sistema deve totalizar o quantitativo de registros

que atendem aos critérios de buscas (Total NFS-e emitidas) e exibir na tela o campo totalizador

das NFS-e emitidas, desde o início de utilização do sistema até a data presente de visualização da

consulta pelo emitente. Para atender aos requisitos de performance e usabilidade do sistema o

resultado da consulta é retornado por páginas na tela.

Outras ações podem ser realizadas para cada uma das notas listadas, acessando em

cada uma das linhas:

<!-- figura 53949a368722 -->

> **[Figura, página 124, descrita em texto a partir da imagem]**
>
> Tela: menu de ações da NFS-e
>
> Itens: Visualizar; Substituir; Cancelar NFS-e; Download XML; Download DANFS-e.

• Visualizar NFS-e (visualização no navegador do emitente em formato web);

• Substituir NFS-e (recarrega as informações da DPS da NFS-e para que o emitente possa

alterar informações de alguns campos possíveis e reenviar a DPS para gerar uma NFS-e

substituta à NFS-e original);

• Cancelar NFS-e (realiza a ação para o cancelamento da NFS-e selecionada);

• Download do XML da NFS-e (baixa o arquivo XML da NFS-e);

• Download do DANFSe (Documento Auxiliar de Nota Fiscal de Serviço eletrônica -

representação gráfica da NFS-e com informações resumidas da nota) em formato PDF;

Se o usuário clicar em ,iniciará o preenchimento da DPS para a geração de uma

nova NFS-e.

5.1. Visualizar NFS-e e Eventos Vinculados


<!-- página 125 -->

<!-- figura c968dee27d12 -->

> **[Figura, página 125, descrita em texto a partir da imagem]**
>
> Tela: menu de ações com "Visualizar" destacado
>
> Itens: `Visualizar` (caixa preta); Substituir; Cancelar NFS-e; Download XML; Download DANFS-e.

Permite visualizar as informações da NFS-e, além da opção de download da mesma nos

formatos HTML (Transformação do XML com XSLT), XML e PDF. A visualização retorna, além das

informações da NFS-e, também dos eventos vinculados à NFS-e. Estes últimos, estão disponíveis

somente no formato HTML (Transformação do XML com XSLT).

<!-- figura 10659cbfab83 -->

> **[Figura, página 125, descrita em texto a partir da imagem]**
>
> Tela: botões da visualização da NFS-e
>
> Botões: `+ Nova NFS-e`, `Voltar`, `<>` (XML), `PDF`, `Imprimir`, `NFS-e Emitidas`.

<!-- figura b6e35bd5e8bd -->

> **[Figura, página 125, descrita em texto a partir da imagem]**
>
> Tela: visualização da NFS-e (aba NFS-e)
>
> **Identificação da NFS-e**: Chave de acesso (dado de exemplo); Data de geração 22/07/2026 às 15:33:18-03:00; Versão 1.01; Chave de acesso da NFS-e substituída (dado de exemplo); Motivo da substituição (vazio).
> **Identificação do DPS**: Número 434; Série 70000; Data de emissão 22/07/2026 às 15:33:18-03:00; Versão 1.01.
> Abas: `NFS-e` (ativa), Pessoas, Serviço, Outros Tributos.
> - **Emitente**: Razão Social; CNPJ; Inscrição Municipal: -; Situação Perante o Simples Nacional: Não Optante; Regime Especial de Tributação: Nenhum; Endereço do Estabelecimento/Domicílio (dado de exemplo), Cubatão/SP; Telefone (00)00000-0000; Email.
> - **Tributação Municipal**: Tributação do ISSQN: 1 - Operação Tributável; País Resultado da Prestação de Serviço: -; Município de Incidência: Cubatão/SP; Tipo de Imunidade: -; Suspensão do ISSQN: -; Número processo suspensão: -; Benefício Municipal - BM: -; Valor do Serviço R$ 300,00; Desconto incondicionado R$ 0,00; Total Deduções/Reduções R$ 0,00; Total Benefício Municipal R$ 0,00; Base de Cálculo R$ 300,00; Alíquota 2,00 %; Valor do ISSQN R$ 6,00; Retenção: 1 - Não Retido.
> - **Outras Informações**: Versão da Aplicação; Ambiente Gerador: 2 - Sefin Nacional NFS-e; Situação da NFS-e.


<!-- página 126 -->

5.2. Substituição de NFS-e

<!-- figura 9565a48ebe0e -->

> **[Figura, página 126, descrita em texto a partir da imagem]**
>
> Tela: menu de ações com "Substituir" destacado
>
> Itens: Visualizar; `Substituir` (caixa preta); Cancelar NFS-e; Download XML; Download DANFS-e.

O processo de substituição de uma NFS-e é o processo de emissão de uma DPS com alteração

de uma ou mais informações de uma DPS já emitida com NFS-e gerada, com a informação da chave

de acesso da NFS-e existente na nova DPS, para que o sistema entenda que este envio de DPS se

trata de uma substituição de NFS-e e realize todas as validações necessárias para realizar a

substituição da NFS-e original pela NFS-e substituta.

<!-- figura bd7deec9719f -->

> **[Figura, página 126, descrita em texto a partir da imagem]**
>
> Tela: seção SUBSTITUIÇÃO DE NFS-E
>
> Campos desabilitados: `Chave de acesso da NFS-e substituída` (dado de exemplo, com botão de abrir), `Data de competência`, `Valor do serviço` (R$).

Este processo realiza o cancelamento da NFS-e original através da geração e vinculação de um

Evento de Cancelamento por Substituição de NFS-e. O cancelamento por substituição de uma NFS-e

segue as regras de validação para cancelamento de NFS-e conforme ANEXO_I-SEFIN_ADN-

DPS_NFSe-SNNFSe.

Todos estes documentos fiscais eletrônicos ficam vinculados mantendo a rastreabilidade entre

eles. O processo de substituição pelo Emissor Web é realizado prestando as mesmas informações

da emissão da DPS. Ao final é exibido um comparativo entre as informações da NFS-e original e da

NFS-e substituta, por exemplo:

<!-- figura 34b11074f682 -->

> **[Figura, página 126, descrita em texto a partir da imagem]**
>
> Tela: prévia comparativa na substituição
>
> PRÉVIA DOS VALORES DA NFS-E. Itens que mudaram aparecem em vermelho com ícone de alerta.
>
> | Grupo | Item | NFS-e original | NFS-e substituta | Destacado |
> |---|---|---|---|---|
> | ISSQN calculado | Serviço Prestado | R$ 300,00 | R$ 500,00 | sim |
> | ISSQN calculado | Base de cálculo | R$ 300,00 | R$ 500,00 | sim |
> | ISSQN calculado | Alíquota aplicada | 2,00% | 2,00% | não |
> | ISSQN calculado | ISSQN | R$ 6,00 | R$ 10,00 | sim |
> | Tributação federal | PIS - Débito Apuração Própria | R$ 0,30 | R$ 0,50 | sim |
> | Tributação federal | COFINS - Débito Apuração Própria | R$ 0,30 | R$ 0,50 | sim |
> | Tributação federal | Imposto de Renda Retido na Fonte (IRRF) | R$ 0,00 | R$ 0,00 | não |
> | Tributação federal | Contribuições Sociais - Retidas | R$ 0,00 | R$ 0,00 | não |
> | Tributação federal | Contribuição Previdenciária - Retida | R$ 0,00 | R$ 0,00 | não |
> | Valor líquido da NFS-e | Serviço prestado | R$ 300,00 | R$ 500,00 | sim |
> | Valor líquido da NFS-e | Valor total dos tributos retidos | R$ 0,00 | R$ 0,00 | não |
> | Valor líquido da NFS-e | Valor líquido da NFS-e | R$ 300,00 | R$ 500,00 | sim |

.


<!-- página 127 -->

Os parâmetros para a substituição de uma NFS-e são cadastradas pelo município vinculado à

emissão da NFS-e. Cada município define os seguintes parâmetros, e as dúvidas em relação a eles

devem ser encaminhadas ao próprio município:

• Se existe um prazo máximo para a substituição de uma NFS-e;

• Qual é o prazo máximo (em dias) para substituição de uma NFS-e;

• Se é permitido substituir uma NFS-e onde os não-emitentes não foram identificados;

• Se é permitido alterar as informações dos não-emitentes na NFS-e substituta.

5.3. Cancelamento de NFS-e e Solicitação de Cancelamento por Análise Fiscal

<!-- figura 17d7cd4cb3fb -->

> **[Figura, página 127, descrita em texto a partir da imagem]**
>
> Tela: menu de ações com "Cancelar NFS-e" destacado
>
> Itens: Visualizar; Substituir; `Cancelar NFS-e` (caixa preta); Download XML; Download DANFS-e.

O processo de cancelamento de uma NFS-e realiza o cancelamento da NFS-e original através

da geração e vinculação de um Evento de Cancelamento de NFS-e. O cancelamento de uma NFS-e

segue as regras de validação para cancelamento de NFS-e dispostas no ANEXO_I-SEFIN_ADN-

DPS_NFSe-SNNFSe.

Todos estes documentos fiscais eletrônicos ficam vinculados, mantendo a rastreabilidade entre

eles.

O processo de cancelamento pelo Emissor Web é realizado prestando as informações permitidas

conforme campos abaixo. Este evento gera um arquivo XML, conforme leiautes dos eventos

definidos no Anexo II, que é processado conforme regras de validação para ser armazenado em

banco de dados e vinculado à NFS-e.

| Campo | Descrição | Tipo |  | Ocorrênci |  | Ação |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | a |  |  |
| Chave de acesso | Informação da chave de acesso que identifica a NFS-e | Texto | Obrigatório |  |  | Recuperado pelo sistema |
| Detalhes da NFS-e |  |  |  |  |  |  |
| Número da DPS | Informação sobre o número da DPS | Numérico | Conforme Regra de Negócio |  |  | Recuperado pelo sistema |


<!-- página 128 -->

| Série da DPS | Informação da série da DPS | Numérico | Conforme Regra de Negócio | Recuperado pelo sistema |
| --- | --- | --- | --- | --- |
| Número da NFS-e | Informação sobre o Número da NFS-e | Numérico | Conforme Regra de Negócio | Recuperado pelo sistema |
| Data da Geração | Informação da data da geração da NFS-e | Data | Obrigatório | Recuperado pelo sistema |
| Valor do serviço | Informação sobre o valor total cobrado pelo serviço prestado | Valor | Obrigatório | Recuperado pelo sistema |
| Município Gerador | Informação sobre o município que gerou a NFS-e | Texto | Obrigatório | Recuperado pelo sistema |
| Emitido para | Informação sobre para quem a NFS-e foi emitida | Texto | Obrigatório | Recuperado pelo sistema |
| Serviço prestado | Informação do código/Descrição do Serviço | Texto | Obrigatório | Recuperado pelo sistema |
| Motivo Cancelamento | Descrição do motivo do cancelamento | Combo | Obrigatório | Incluir o motivo do cancelamento da NFS- e |
| Justificativa | Descrição da justificativa para o cancelamento | Texto | Obrigatório | Incluir a justificativa para o cancelamento |

Caso o cancelamento de NFS-e não seja possível conforme as regras para cancelamento

definidas pelo município vinculado à emissão da NFS-e, o sistema exibirá uma mensagem de alerta:


<!-- página 129 -->

<!-- figura 928b6452e157 -->

> **[Figura, página 129, descrita em texto a partir da imagem]**
>
> Tela: confirmação de análise fiscal para cancelamento
>
> "**Confirmação**: O município onde a NFS-e foi emitida não permite o cancelamento de NFS-e cuja data de emissão seja anterior a 60 dias atrás. Neste caso, a NFS-e poderá ser cancelada apenas mediante análise fiscal do município. Deseja solicitar uma análise fiscal?"
>
> Botões `SIM`, `NÃO`.

Se a resposta for “SIM”, ele permite que esta ação para cancelamento se torne um evento de

Solicitação para Cancelamento de NFS-e por Análise Fiscal.

<!-- figura 66bcdafa36d5 -->

> **[Figura, página 129, descrita em texto a partir da imagem]**
>
> Tela: SOLICITAÇÃO DE ANÁLISE FISCAL PARA CANCELAMENTO DE NFS-E
>
> `Chave de acesso` (desabilitada, dado de exemplo); link `Exibir detalhes da NFS-e`; `Motivo do cancelamento*` (lista, "Selecione..."); `Justificativa*` (texto). Botões `Solicitar Análise Fiscal`, `Fechar`.

Será exibida a tela abaixo, onde deverá ser selecionado o “Motivo do Cancelamento” e a

“Justificativa”.

5.4. Download XML

<!-- figura 3c92ce1573f1 -->

> **[Figura, página 129, descrita em texto a partir da imagem]**
>
> Tela: menu de ações com "Cancelar NFS-e" destacado
>
> Itens: Visualizar; Substituir; `Cancelar NFS-e` (caixa preta); Download XML; Download DANFS-e.

Para fazer o download do arquivo XML da NFS-e emitida, o emitente aciona o comando

“Download XML” para manter uma cópia deste arquivo no seu ambiente computacional. O sistema

baixará o modelo XML com os dados preenchidos da NFS-e.


<!-- página 130 -->

5.5. Download DANFSe

<!-- figura a95316aa551f -->

> **[Figura, página 130, descrita em texto a partir da imagem]**
>
> Tela: NFS-e, menu de ações da nota
>
> Opções: Visualizar; Substituir; Cancelar NFS-e; Download XML; **Download DANFS-e** (destacado com caixa preta).

Para fazer o download do arquivo PDF do DANFSe da NFS-e emitida, o emitente aciona o

comando “Download DANFS-e” para manter uma cópia deste arquivo no seu ambiente

computacional. O sistema baixará o modelo XML com os dados preenchidos da NFS-e.

<!-- figura 97faf1220d3e -->

> **[Figura, página 130, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe v2.0 (exemplo sem validade jurídica)
>
> Blocos de cima para baixo, separados por linhas horizontais.
>
> **Cabeçalho**: logo NFS-e (esquerda); centro "DANFSe v2.0 / Documento Auxiliar da NFS-e / NFS-e SEM VALIDADE JURÍDICA" (última linha em vermelho); direita "Município: Rio de Janeiro - RJ", "Ambiente Gerador: 2", "Tipo de Ambiente: 2".
>
> **Identificação** (QR Code no alto à direita, com o texto "A autenticidade desta NFS-e pode ser verificada pela leitura deste código QR ou pela consulta da chave de acesso no portal nacional da NFS-e"):
> - CHAVE DE ACESSO DA NFS-e: (dado de exemplo)
> - NÚMERO DA NFS-e: 123 | COMPETÊNCIA DA NFS-e: 23/10/2026 | DATA E HORA DA EMISSÃO DA NFS-e: 23/10/2026 16:29:05
> - NÚMERO DA DPS: 561 | SÉRIE DA DPS: 70000 | DATA E HORA DA EMISSÃO DA DPS: 23/10/2026 16:29:05
> - EMITENTE DA NFS-e: Prestador | SITUAÇÃO DA NFS-e: NFS-e Gerada | FINALIDADE: NFS-e regular
>
> **PRESTADOR / FORNECEDOR**: CNPJ / CPF / NIF (dado de exemplo) | Indicador Municipal (Inscrição): - | Telefone: (11) 1234-5678; Nome / Nome Empresarial (empresa de teste) | Município / Sigla UF: Rio de Janeiro / RJ | Código IBGE / CEP: 33.04557 / 20.020-000; Endereço: AVENIDA ERASMO BRAGA, 11, CENTRO | E-mail (dado de exemplo); Simples Nacional na Data de Competência: Não optante | Regime de Apuração Tributária pelo SN: -
>
> **TOMADOR / ADQUIRENTE**: CNPJ / CPF / NIF (dado de exemplo) | Indicador Municipal (Inscrição): - | Telefone: -; Nome / Nome Empresarial (empresa de teste) | Município / Sigla UF: Rio de Janeiro / RJ | Código IBGE / CEP: 33.04557 / 20.020-000; Endereço: ERASMO BRAGA, 11, CENTRO | E-mail: -
>
> **DESTINATÁRIO DA OPERAÇÃO**: CNPJ / CPF / NIF (dado de exemplo) | Telefone: -; Nome / Nome Empresarial (empresa de teste) | Município / Sigla UF: Fortaleza / CE | Código IBGE / CEP: 23.04400 / 60.060-070; Endereço: R RUSSAS, 11, CENTRO | E-mail: -
>
> Faixa centralizada: "INTERMEDIÁRIO DA OPERAÇÃO NÃO IDENTIFICADO NA NFS-e".
>
> **SERVIÇO PRESTADO**: Código de Tributação Nacional/Municipal: 17.05.01 / 002 | Código da NBS: 1.1501.10.00 | Local da Prestação / Sigla UF / País: Belo Horizonte / MG / -; texto "Fornecimento de mão-de-obra, mesmo em caráter temporário, inclusive de empregados ou trabalhadores, avulsos ou temporários, contratados pelo prestador de serviço."; Descrição do Serviço: teste
>
> **TRIBUTAÇÃO MUNICIPAL (ISSQN)**: Tipo de Tributação do ISSQN: Operação Tributável | Município / Sigla UF / País de Incidência do ISSQN: Fortaleza / CE / -; BC ISSQN: R$ 1.000,00 | Alíquota Aplicada: 3,00 % | Retenção do ISSQN: Retido pelo Tomador | ISSQN Apurado: R$ 30,00
>
> **TRIBUTAÇÃO FEDERAL (EXCETO CBS)**: IRRF: - | Contribuição Previdenciária - Retida: - | Contribuições Sociais - Retidas: -; PIS - Débito Apuração Própria: - | COFINS - Débito Apuração Própria: - | Descrição Contrib. Sociais - Retidas: -
>
> **TRIBUTAÇÃO IBS/CBS**: CST / cClassTrib: 000 / 000001 | Indicador de Operação / Código IBGE Incidência / Município Incidência / Sigla UF: 100401 / 2304400 / Fortaleza / CE; Exclusões e Reduções da Base de Cálculo: R$ 30,00 | Base de Cálculo Após Exclusões e Reduções: R$ 970,00 | Red. Alíquota IBS / Red. Alíquota CBS: - / - / - | Alíquota - IBS UF / IBS Mun: 0,10 % / 0,00 %; Alíq. Efetiva Municipal - IBS: 0,00 % | Valor Apurado Municipal - IBS: R$ 0,00 | Alíq. Efetiva Estadual - IBS: 0,10 % | Valor Apurado Estadual - IBS: R$ 0,97; Valor Total Apurado - IBS: R$ 0,97 | Alíquota - CBS: 0,90 % | Alíquota Efetiva - CBS: 0,90 % | Valor Total Apurado - CBS: R$ 8,73
>
> **VALOR TOTAL DA NFS-e**: VALOR DA OPERAÇÃO / SERVIÇO: R$ 1.000,00 | Desconto Incondicionado: - | Desconto Condicionado: -; Total das Retenções (ISSQN / Federais): R$ 30,00 | VALOR LÍQUIDO DA NFS-e: R$ 970,00 | Total do IBS/CBS: R$ 9,70 | VALOR LÍQUIDO DA NFS-e + IBS/CBS: R$ 970,00
>
> **INFORMAÇÕES COMPLEMENTARES**: "Totais aproximados dos Tributos cfe. Lei n° 12.741/2012: Federais: 0,01 %; Estaduais: 0,01 %; Municipais: 0,01 %;"


<!-- página 131 -->

6. Consulta NFS-e Recebidas

<!-- figura 1aa2a9c4e4ef -->

> **[Figura, página 131, descrita em texto a partir da imagem]**
>
> Tela: menu de consultas com "NFS-e Recebidas" indicada
>
> Menu "Consultas:" NFS-e Emitidas; `NFS-e Recebidas` (seta vermelha); Rascunhos. "Tempo restante da sessão: 13:15".

<!-- figura 455376b34851 -->

> **[Figura, página 131, descrita em texto a partir da imagem]**
>
> Tela: Notas recebidas com menu de ações
>
> Trilha: Home :: NFS-e :: Recebidas. Botão `+ Nova NFS-e`, atualizar, busca "Pesquisar por pessoa física ou jurídica". Colunas `Emissão`, `Emitida por` (CNPJ e nome, dado de exemplo, com selo "P"), `Competência`, `Preço S[...]`. Linhas: 27/06/25 10:36 (06/2025); 16/05/25 10:58 (02/2025); 16/05/25 10:53 (02/2025); 15/05/25 15:08 (01/2025, 100,00).
> Menu: Visualizar; Download XML; Download DANFS-e; Confirmar; Rejeitar.

Nesta página é possível realizar a consulta às NFS-e emitidas por outros usuários, onde o

usuário emitente figura como tomador/adquirente ou intermediário. O usuário pode filtrar, de uma

listagem disponibilizada as notas conforme filtros descritos no campo de pesquisa da aplicação.

O sistema vai totalizar o quantitativo de registros que atendem aos critérios de buscas (Total

NFS-e recebidas) e exibir na tela o campo totalizador das NFS-e recebidas, desde o início de

utilização do sistema até a data presente de visualização da consulta pelo usuário.

Outras ações podem ser realizadas para cada uma das notas listadas:

• Visualizar NFS-e (visualização no navegador do emitente em formato web);

• Baixar o XML da NFS-e (baixa o arquivo XML da NFS-e);

• Baixar o DANFSe (Documento Auxiliar de Nota Fiscal de Serviço eletrônica – representação

gráfica da NFS-e com informações resumidas da nota) em formato PDF;

• Confirmar;

• Rejeitar.

• Iniciar uma nova emissão através do botão Nova NFS-e.

6.1. Visualizar NFS-e recebida

<!-- figura 6252faada230 -->

> **[Figura, página 131, descrita em texto a partir da imagem]**
>
> Tela: menu de nota recebida, "Visualizar" destacado
>
> Itens: `Visualizar` (destacado); Download XML; Download DANFS-e; Confirmar; Rejeitar.

Apresentará a NFS-e emitida por outro usuário para o CPF/CNPJ do usuário emitente logado.


<!-- página 132 -->

6.2. Download XML

<!-- figura 79de910deff5 -->

> **[Figura, página 132, descrita em texto a partir da imagem]**
>
> Tela: menu de nota recebida, "Visualizar" destacado
>
> Itens: `Visualizar` (destacado); Download XML; Download DANFS-e; Confirmar; Rejeitar.

Para fazer o download do arquivo XML da NFS-e emitida o, emitente aciona o comando

“Download XML” para manter uma cópia deste arquivo no seu ambiente computacional. O sistema

baixará o modelo XML com os dados preenchidos da NFS-e.

6.3. Download DANFSe

<!-- figura 26c25f6ff14c -->

> **[Figura, página 132, descrita em texto a partir da imagem]**
>
> Tela: menu de nota recebida, "Download DANFS-e" destacado
>
> Itens: Visualizar; Download XML; `Download DANFS-e` (destacado); Confirmar; Rejeitar.

Para fazer o download do arquivo PDF do DANFSe da NFS-e emitida, o emitente aciona o

comando “Download DANFS-e” para manter uma cópia deste arquivo no seu ambiente

computacional. O sistema fará download de um PDF com o DANFSe da NFS-e emitida para o usuário

logado.

6.4. Manifestação de NFS-e

<!-- figura 30998ccea593 -->

> **[Figura, página 132, descrita em texto a partir da imagem]**
>
> Tela: menu de nota recebida, "Visualizar" destacado
>
> Itens: `Visualizar` (destacado); Download XML; Download DANFS-e; Confirmar; Rejeitar.

O emitente da NFS-e logado no sistema poderá manifestar-se a respeito de uma NFS-e que foi

emitida com sua identificação como tomador/adquirente de um serviço de uma NFS-e.


<!-- página 133 -->

O Evento de Manifestação de NFS-e pode ser de Confirmação (onde o não emitente aceita e

concorda com as informações registradas na nota) ou de Rejeição (onde o não emitente não aceita

nem concorda com as informações registradas na nota).

Cada um dos não emitentes indicados na NFS-e pode manifestar-se em relação a uma nota.

Portanto, estão previstos eventos de Confirmação e Rejeição de NFS-e emitidos cada um pelo

Prestador/Fornecedor, Tomador/Adquirente ou Intermediário, a depender de quem seja o emitente

da NFS-e.

Assim, toda nota recebida por um usuário estará na área de Notas Recebidas do

sistema e se poderá acionar os comandos para confirmar ou rejeitar aquela NFS-e. Esta

ação gera um arquivo XML, conforme leiaute definido no ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe

e, que será processado, armazenado e vinculado à NFS-e correspondente.

6.4.1. Confirmar uma NFS-e

<!-- figura 4d05a0d606aa -->

> **[Figura, página 133, descrita em texto a partir da imagem]**
>
> Tela: menu de nota recebida, "Confirmar" destacado
>
> Itens: Visualizar; Download XML; Download DANFS-e; `Confirmar` (destacado); Rejeitar.

Ao consultar a área de Notas Recebidas, o usuário poderá acionar o comando “Confirmar” do

menu disponibilizado caso reconheça a NFS-e emitida para ele como tomador/adquirente de serviço

de um outro emitente. Esta ação gera um arquivo XML (evento de manifestação), conforme leiaute

definido no ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe e, que será processado, armazenado e

vincula à NFS-e correspondente.

Ao clicar em “Confirmar”, o sistema exibirá uma tela com um resumo da NFS-e emitida,

conforme modelo abaixo:


<!-- página 134 -->

<!-- figura a669b1ad8b22 -->

> **[Figura, página 134, descrita em texto a partir da imagem]**
>
> Tela: MANIFESTAÇÃO DE NFS-E (CONFIRMAÇÃO DO TOMADOR)
>
> Campos somente leitura: Chave de Acesso (dado de exemplo); Número da DPS 8; Série da DPS 50001; Número da NFS-e 6; Data da Geração 27/06/2025; Valor do Serviço R$ 0,20; Município de Emissão São Paulo/SP; Emitido para (dado de exemplo); Serviço prestado 01.02.01 - Programação.
> Botões `Confirmar NFS-e`, `Fechar`.

Caso o usuário reconheça a NFS-e emitida para ele, deve clicar no botão .

6.4.2. Rejeitar uma NFS-e

Ao consultar a área de Notas Recebidas, o usuário poderá acionar o comando “Rejeitar” do

menu disponibilizado caso reconheça a NFS-e emitida para ele como tomador/adquirente de serviço

de um outro emitente. Esta ação gera um arquivo XML (evento de manifestação), conforme leiaute

definido no ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe, que será processado, armazenado e

vinculado à NFS-e correspondente.

Ao clicar em “Rejeitar”, o sistema exibirá uma tela com um resumo da NFS-e emitida, conforme

modelo abaixo:


<!-- página 135 -->

<!-- figura 73043cc131c8 -->

> **[Figura, página 135, descrita em texto a partir da imagem]**
>
> Tela: MANIFESTAÇÃO DE NFS-E (REJEIÇÃO DO TOMADOR)
>
> Campos somente leitura: Chave de Acesso (dado de exemplo); Número da DPS 8; Série da DPS 50001; Número da NFS-e 6; Data da Geração 27/06/2025; Valor do Serviço R$ 0,20; Município de Emissão São Paulo/SP; Emitido para (dado de exemplo); Serviço prestado 01.02.01 - Programação.
> `Motivo da Rejeição*` (campo cortado, com rolagem). Botões `Rejeitar NFS-e`, `Fechar`.

<!-- figura 9ba6af6c5750 -->

> **[Figura, página 135, descrita em texto a partir da imagem]**
>
> Tela: rejeição do tomador, parte inferior da janela
>
> MANIFESTAÇÃO DE NFS-E (REJEIÇÃO DO TOMADOR): Data da Geração 27/06/2025; Valor do Serviço R$ 0,20; Município São Paulo/SP; Emitido para (dado de exemplo); Serviço prestado 01.02.01 - Programação.; `Motivo da Rejeição*` (lista, "Selecione..."); `Justificativa*` (texto).
> Botões `Rejeitar NFS-e`, `Fechar`.

Deve-se selecionador no campo “Motivo da Rejeição” uma das opções:

• NFS-e em duplicidade;

• NFS-e emitida pelo tomador;

• Não ocorrência do fato gerador;

• Erro quanto à responsabilidade tributária;

• Erro quanto ao valor do serviço, valor das deduções ou serviço prestado ou data do fato

gerador;


<!-- página 136 -->

• Outros.

Deve-se preencher também o campo da “Justificativa”.

Após o preenchimento deve-se clicar no botão .

7. Rascunho DPS

<!-- figura 1711ceda1970 -->

> **[Figura, página 136, descrita em texto a partir da imagem]**
>
> Tela: menu de consultas com "NFS-e Emitidas" indicada
>
> Menu "Consultas:" `NFS-e Emitidas` (seta vermelha); NFS-e Recebidas; Rascunhos. "Tempo restante da sessão: 13:15".

Esta funcionalidade permite que o emitente possa concluir o preenchimento e enviar a DPS para

a geração da NFS-e em um momento posterior.

O principal uso desta funcionalidade é devido à perda de conexão do link de internet com o

Emissor Web. O sistema “salva o rascunho” automaticamente a cada 5 segundos, contendo as

informações da DPS que estão sendo preenchidas, para que o emitente possa retornar em outro

momento e, do ponto onde parou, continuar o preenchimento conforme demonstrado na coluna

passo da tela abaixo.

|  | Campo |  |  | Descrição |  |  | Tipo |  |  | Ocorrência |  |  | Ação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Atualização |  |  | Informação da data da última atualização do rascunho |  |  | Data |  |  | Obrigatório |  |  | Recuperado pelo sistema |  |  |
| Competência |  |  | Informação da data da competência da NFS-e |  |  | Data |  |  | Obrigatório |  |  | Recuperado pelo sistema |  |  |
| Emitida para |  |  | Identificação sobre para quem foi emitida a NFS-e |  |  | Texto |  |  | Obrigatório |  |  | Recuperado pelo sistema |  |  |
| Valor |  |  | Informação sobre o valor total da NFS-e emitida |  |  | Valor |  |  | Obrigatório |  |  | Recuperado pelo sistema |  |  |
| Passo |  |  | Identificação em qual passo de emissão a DPS está |  |  | Ícone |  |  | Obrigatório |  |  | Recuperado pelo sistema |  |  |
| Ações no registro |  |  | Informação sobre as |  |  | Ícone |  |  | Obrigatório |  |  | Direcionar para ação |  |  |


<!-- página 137 -->

|  | possíveis ações para o rascunho da DPS |  |  | selecionada: • Editar • Excluir |
| --- | --- | --- | --- | --- |

7.1. Editar DPS

<!-- figura 2e2bb6d01d7b -->

> **[Figura, página 137, descrita em texto a partir da imagem]**
>
> Tela: Rascunhos, "Editar" destacado
>
> Colunas `Atualização`, `Competência`, `Emitida para`, `Valor (R$)`, `Passo`. Linha: 16/05/25 11:10 | 06/05/2025 | Tomador e Intermediário não informados | 12,34. Menu: `Editar` (destacado), `Excluir`. "Total de 1 registro".

A partir do registro do rascunho listado, o emitente pode continuar a edição da DPS acionando

o comando “Editar”. O sistema irá retomar o preenchimento da DPS do passo em que o

rascunho está, p. ex.: serviço.

A edição de uma DPS permite a alteração de todos os campos da DPS seguindo os mesmos

passos para a emissão de NFS-e demonstradas neste documento de regras de negócio.

7.2. Excluir DPS

<!-- figura 24629c10ef34 -->

> **[Figura, página 137, descrita em texto a partir da imagem]**
>
> Tela: Rascunhos, "Excluir" destacado
>
> Colunas `Atualização`, `Competência`, `Emitida para`, `Valor (R$)`, `Passo`. Linha: 16/05/25 11:10 | 06/05/2025 | Tomador e Intermediário não informados | 12,34. Menu: `Editar`, `Excluir` (destacado). "Total de 1 registro".

A partir do registro do rascunho listado, o emitente pode deletar fisicamente o rascunho

acionando o comando “Excluir”.


<!-- página 138 -->

8. Serviços Favoritos

<!-- figura 329e435902b6 -->

> **[Figura, página 138, descrita em texto a partir da imagem]**
>
> Tela: menu do perfil com "Serviços Favoritos" indicado
>
> Menu: Meu perfil:; Procuração/Representação; Configurações; `Serviços Favoritos` (seta vermelha); Sair com segurança. Ao fundo, a Home do portal.

Esta funcionalidade permite ao emitente gravar informações conforme tela abaixo para facilitar

o preenchimento dos campos no passo 2 do Emissor Web. Estes registros servem também ao

Emissor Móvel, que os utiliza para o preenchimento de informações na DPS simplificada.

<!-- figura c49c47411ab3 -->

> **[Figura, página 138, descrita em texto a partir da imagem]**
>
> Tela: lista de Serviços favoritos
>
> Botão `+ Novo Serviço Favorito`, atualizar, busca "Pesquisa por apelido e/ou descrição". Colunas `Código Serviço`, `Apelido`: 01.01.01.000 serviço de tecnologia; 07.02.01.000 obra.

Ao clicar o botão , o sistema exibirá a tela para o preenchimento dos seguintes

campos:

1) Apelido (termo que ajudará o emissor, posteriormente, a identificar o serviço pré-

configurado dentro do Sistema Nacional da NFS-e. Deve ter no máximo 50 caracteres).

2) Código de Tributação Nacional – selecionar dentre os códigos da lista;

3) Item da NBS correspondente ao serviço prestado. A Nomenclatura Brasileira de Serviços

Intangíveis e Outras Operações que Produzam Variações no Patrimônio (NBS) é o

classificador nacional para a identificação dos serviços e viabiliza adequadamente a

elaboração fiscalização e avaliação de políticas públicas de forma integrada. Selecionar

dentre os valores cadastrados.

4) Descrição do serviço.

<!-- figura 29361ef9eeb2 -->

> **[Figura, página 138, descrita em texto a partir da imagem]**
>
> Tela: Cadastrar serviço favorito
>
> Campos: `Municípios*` (Petrolina/PE, desabilitado); `Apelido*`; `Código de Tributação Nacional*` (lista); `Item da NBS correspondente ao serviço prestado` (lista); `Descrição do Serviço*` ("Total de caracteres: 0 / 2000"). Botões `Salvar`, `Cancelar`.

Após o preenchimento de todos os campos, clicar em .


<!-- página 139 -->

O serviço cadastrado será exibido na tela inicial, onde será possível editá-lo ou excluí-lo; ou,

ainda, cadastrar um novo serviço favorito.

<!-- figura d51ad7a71131 -->

> **[Figura, página 139, descrita em texto a partir da imagem]**
>
> Tela: lista de Serviços favoritos após cadastro
>
> Aviso: "O serviço favorito foi cadastrado com sucesso". Botão `+ Novo Serviço Favorito` (destacado), botão de atualizar, busca "Pesquisa por apelido e/ou descrição". Colunas `Código Serviço`, `Apelido`; linha: 01.01.01.000, serviço de tecnologia. Menu da linha (destacado): `Editar`, `Excluir`. "Total de 1 registro".

|  | Campo |  |  | Descrição |  |  | Tipo |  |  | Ocorrência |  |  | Ação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Municípios |  |  | Informação sobre o município para o qual será criado o serviço favorito |  |  | Texto |  |  | Obrigatório |  |  | Recupera dos cadastros RFB ou CNC conforme convênio do município |  |  |
| Apelido |  |  | Termo para identificar posteriormente o serviço pré- cadastrado no sistema da NFS-e |  |  | Texto |  |  | Obrigatório |  |  | Incluir apelido para o serviço |  |  |
| Código de Tributação Nacional |  |  | Informação do Código de Tributação Nacional |  |  | Combo |  |  | Obrigatório |  |  | Selecionar o código de tributação nacional aplicável ao serviço da lista |  |  |
| Item da NBS correspondente ao serviço selecionado |  |  | Informação da Nomenclatura Brasileira de Serviços |  |  | Combo |  |  | Obrigatório |  |  | Selecionar a NBS aplicável ao serviço da lista |  |  |
| Descrição do serviço |  |  | Descrição do serviço prestado |  |  | Texto |  |  | Obrigatório |  |  | Incluir a descrição do serviço prestado |  |  |

9. Consulta Pública de uma NFS-e

Com a unificação dos sistemas de NFS-e no Brasil, a chave de acesso nacional ajuda a

padronizar o processo de emissão e controle de notas fiscais, eliminando as diferenças regionais

que dificultavam a integração de sistemas entre municípios e empresas de diferentes localidades.

A consulta pública é disponibilizada a todos os envolvidos no processo fiscal (prestadores,


<!-- página 140 -->

tomadores e órgãos fiscalizadores) para que realizem consultas e validações do documento em

plataformas digitais que tiverem os dados de emissão.

A consulta a uma NFS-e é possível através do site NFS-e | Consulta Pública de NFS-e, onde será

exigido o preenchimento de alguns parâmetros.

9.1. Consulta usando a chave de acesso da NFS-e

<!-- figura 6496ff9bf2dd -->

> **[Figura, página 140, descrita em texto a partir da imagem]**
>
> Tela: Consulta Pública da NFS-e
>
> "Como deseja consultar?*": Por Chave de Acesso (marcada); Por Dados da DPS. Campos `Chave de acesso da NFS-e*`, `CPF/CNPJ do Emitente*`, `Série da DPS*`, `Número da DPS*`, `Município de emissão*` (os quatro últimos desabilitados). Caixa hCaptcha "Sou humano". Botões `Consultar`, `Limpar`. Rodapé com logotipos (Receita Federal, SEBRAE, CNM, ABRASF, SECEX).

A chave de acesso da NFS-e serve como um “código de identificação” da nota fiscal,

permitindo que os envolvidos no processo fiscal façam as suas consultas.

A chave de acesso é composta por 50 caracteres alfanuméricos, sendo que cada dígito ou

conjunto de dígito representa uma informação sobre a nota fiscal e a empresa emitente do

documento.

Exemplo de uma Chave de Acesso e sua composição:

31062001251235800000112230000000173023019580208160

<!-- figura 01328b08d68b -->

> **[Figura, página 140, descrita em texto a partir da imagem]**
>
> Tabela: composição da chave de acesso da NFS-e
>
> | | Código do Município | Ambiente gerador | Tipo Inscrição Federal | Inscrição Federal | Número da NFSe | Ano/Mês Emissão | Código Numérico | Dígito Verificador |
> |---|---|---|---|---|---|---|---|---|
> | Quantidade caracteres | 7 | 1 | 1 | 14 | 13 | 4 | 9 | 1 |
> | Chave acesso exemplo | 3106200 | 1 | 2 | (dado de exemplo) | 2300000001730 | 2301 | 958020816 | 0 |

• Código do Município: Código do município do endereço do emitente. Para consultar o

nome do município através do código, acesse: Códigos dos municípios IBGE

• Ambiente gerador: Ambiente gerador da NFS-e: 1- Sistema Próprio do Município, 2- Sefin

Nacional NFS-e.

• Tipo Inscrição Federal: 1-CPF, 2-CNPJ

• Inscrição Federal: Se for CPF completar com 000 à esquerda.


<!-- página 141 -->

• Número da NFSe: Número da NFS-e (Sequencial pelo emitente)

• Ano/Mês Emissão: Ano e mês que a nota foi emitida.

• Código Numérico: Código numérico de 9 posições, aleatório, gerado automaticamente

pelo sistema gerador da NFS-e.

• Dígito Verificador: Dígito verificador do código numérico.

Deve-se preencher a chave de acesso, preencher o hCaptcha e clicar em .

9.2. Consulta informando os dados da DPS

<!-- figura 74b4f0856cc2 -->

> **[Figura, página 141, descrita em texto a partir da imagem]**
>
> Tela: Consulta Pública da NFS-e com erro de HCaptcha
>
> Aviso: "Não foi possível validar o HCaptcha. Por favor, tente novamente clicando em "Sou humano"."
> "Como deseja consultar?*": Por Chave de Acesso; Por Dados da DPS (marcada). Campos `Chave de acesso da NFS-e*` (desabilitado), `CPF/CNPJ do Emitente*`, `Série da DPS*`, `Número da DPS*`, `Município de emissão*`. hCaptcha "Sou humano"; botões `Consultar`, `Limpar`.

A Declaração de Prestação de Serviço (DPS) é um documento de posse e responsabilidade do

contribuinte, que deverá ser gerado manualmente ou por alguma aplicação adquirida, possuindo

uma numeração sequencial crescente e devendo ser convertido em NFS-e no prazo estipulado pela

legislação tributária municipal.

Neste caso deve-se, obrigatoriamente, preencher os seguintes dados:

• CPF/CNPJ do Emitente;

• Série da DPS (a série da DPS na NFS-e nacional é um código sequencial utilizado para

identificar a ordem de emissão das DPS, que são documentos preparatórios para a emissão

da Nota Fiscal de Serviço eletrônica. A série pode ser numérica ou alfabética, dependendo

da prefeitura ou do sistema utilizado. A série da DPS pode ser encontrada no próprio

documento eletrônico ou PDF da NFS-e, geralmente em um campo específico com a

nomenclatura "Série da DPS" ou similar. No arquivo XML da NFS-e, as informações da série

também podem ser encontradas nas tags correspondentes.)

• Número da DPS;


<!-- página 142 -->

• Município de emissão (selecionar dentre aqueles disponíveis na lista).

Após o preenchimento dos campos obrigatórios, preencher o hCaptcha e clicar em

10. Controle de Acesso ao Sistema Nacional NFS-e – Contribuintes

10.1. Gerenciamento de Perfis e Níveis de Acesso

Gerencia Níveis e Perfis de Acesso do Usuário (Emitentes / Não Emitentes de NFS-e)

Existem três níveis de acesso definidos para o Sistema Nacional NFS-e:

• Nível 1 - acesso por usuário/senha;

• Nível 2 - acesso por usuário/senha com validação e cadastro prévio presencial pelo município

do emitente;

• Nível 3 - acesso por certificado digital;

10.2. Controle de Primeiro Acesso (Emitentes / Não Emitentes de NFS-e)

O controle de primeiro acesso dos perfis Emitentes e Não Emitentes de NFS-e é composto por

processos que são descritos abaixo, desde a funcionalidade para primeiro acesso ao sistema até o

controle de níveis de acesso a funcionalidades disponíveis. Segue abaixo a descrição deste

gerenciamento que verifica o cadastramento do emitente de DF-e pelo município no Sistema

Nacional NFS-e

10.3. Realizar primeiro acesso ao Sistema Nacional NFS-e

O Cadastramento de Login/Senha no Sistema Nacional da NFS-e será realizada pelo próprio

usuário no Portal Nacional NFS-e.

Para utilizar esta funcionalidade o usuário deve possuir os números de recibos das Declarações

do Imposto de renda Pessoa Física (DIRPF) dos últimos 2 anos. Durante o processo de

cadastramento será solicitado os números dos recibos de entrega das Declarações do Imposto de

renda Pessoa Física (DIRPF) dos exercícios referentes às declarações ativas (últimas entregues)

das quais o CPF do contribuinte seja titular.

Se a geração de senha for para um CNPJ, os números de recibo das DIRPF que devem ser

informados são os do CPF que seja responsável legal pelo CNPJ.

Em caso de existência de registro de declaração de somente um dos últimos exercícios, será

obrigatório que o contribuinte informe o número do recibo referente à declaração ativa (última

entrega) deste ano.

Caso o usuário não tenha nenhum recibo da DIRPF será utilizado o título de eleitor para o

cadastramento do Login/Senha, obtido do cadastro CPF da RFB.


<!-- página 143 -->

Caso não possua título de eleitor, não será possível criação de usuário/senha e o

usuário será instruído a comparecer presencialmente ao município em que seja emitente

para ser cadastrado no sistema. Outra opção sem a necessidade de comparecimento presencial

poderá ser o acesso ao sistema por certificado digital.

Ao final, o processo de primeiro acesso realizado é registrado na tabela de log do sistema.

<!-- figura a7d1f97aa6fd -->

> **[Figura, página 143, descrita em texto a partir da imagem]**
>
> Tela: Emissor Nacional - primeiro acesso, identificação por CPF
>
> **PRIMEIRO ACESSO - IDENTIFICAÇÃO**: "Para acessar o Sistema Nacional da NFS-e sem a utilização de um certificado digital é necessária a criação de uma senha pessoal. Preencha os campos ao lado para iniciar a criação desta senha. É necessário que você possua uma conta de e-mail válida para concluir este procedimento."
> CPF (marcado) ou CNPJ; campos `CPF*`, `Data de nascimento*`; botão `Avançar`.

<!-- figura ef57d15d95a1 -->

> **[Figura, página 143, descrita em texto a partir da imagem]**
>
> Tela: Emissor Nacional NFS-e, "Primeiro acesso - Identificação" (* obrigatório)
>
> - Texto: "Para acessar o Sistema Nacional da NFS-e sem a utilização de um certificado digital é necessária a criação de uma senha pessoal. Preencha os campos ao lado para iniciar a criação desta senha. É necessário que você possua uma conta de e-mail válida para concluir este procedimento."
> - Escolha: CPF; CNPJ (marcado).
> - CNPJ *
> - CPF do responsável *
> - Data de nascimento *, com calendário
> - Botão: Avançar


<!-- página 144 -->

<!-- figura f7f45258a193 -->

> **[Figura, página 144, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso, confirmação por recibos do IRPF
>
> **PRIMEIRO ACESSO - CONFIRMAÇÃO**: "Por favor informe os números de recibo do IRPF (sem os dígitos validadores) nos anos indicados. Estas informações são necessárias para aumentar a segurança deste procedimento, evitando que pessoas não autorizadas tenham acesso ao Sistema em seu nome."
> Campos `Recibo IRPF 2018*`, `Recibo IRPF 2017*`; botão `Avançar`.

<!-- figura e548a45cde1b -->

> **[Figura, página 144, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso, confirmação por título de eleitor
>
> **PRIMEIRO ACESSO - CONFIRMAÇÃO**: "Por favor informe o número do seu título de eleitor. Esta informação é necessária para aumentar a segurança deste procedimento, evitando que pessoas não autorizadas tenham acesso ao Sistema em seu nome."
> Campo `Título de Eleitor*`; botão `Avançar`.

<!-- figura 3ddba0488d3b -->

> **[Figura, página 144, descrita em texto a partir da imagem]**
>
> Tela: Emissor Nacional NFS-e, "Primeiro acesso - Confirmação" (* obrigatório)
>
> - Texto: "Informe ao lado um e-mail válido e defina uma senha de acesso. A senha deve seguir as seguintes regras: deve conter entre 6 e 10 caracteres; são permitidos números e letras; maiúsculas e minúsculas são diferenciadas."
> - E-mail *
> - Repita o e-mail *
> - Senha *
> - Repita a senha *
> - Botão: Avançar


<!-- página 145 -->

<!-- figura 822c7c1168b2 -->

> **[Figura, página 145, descrita em texto a partir da imagem]**
>
> Tela: primeiro acesso, código por e-mail
>
> **PRIMEIRO ACESSO - CONFIRMAÇÃO**: "Informe ao lado o código numérico de 6 posições que acabamos de enviar para o seu e-mail. Verifique sua caixa de entrada e também a área de spam. Caso nenhuma mensagem chegue nos próximos minutos, utilize a opção "Reenviar código"."
> Campo `Código numérico*`; botões `Avançar`, `Reenviar código`.

10.4. Recuperar senha do usuário

O processo para recuperação de senha, caso o usuário já tenha se cadastrado, segue

praticamente o mesmo fluxo realizado no primeiro acesso, exceto pelo início do processo em que

o usuário já poderá acionar a recuperação de senha desde o início, sem realizar o primeiro acesso

pois este fluxo já foi realizado. Segue abaixo as telas para melhor entendimento.

<!-- figura 3e387aae7abd -->

> **[Figura, página 145, descrita em texto a partir da imagem]**
>
> Tela: login do Emissor Nacional NFS-e
>
> **ACESSO COM USUÁRIO/SENHA**: `CPF/CNPJ`, `Senha`, botão `Entrar`, links `Fazer primeiro acesso`, `Esqueci a minha senha`. **ACESSO COM CERTIFICADO DIGITAL**: "Se você já possui certificado digital, clique na imagem abaixo"; link `Saiba como obter o certificado digital`.

<!-- figura 95c486190a1c -->

> **[Figura, página 145, descrita em texto a partir da imagem]**
>
> Tela: REDEFINIR SENHA - IDENTIFICAÇÃO
>
> "Preencha os campos ao lado para iniciar a criação desta senha. É necessário que você possua uma conta de e-mail válida para concluir este procedimento."
> CPF (marcado) ou CNPJ; campos `CPF*`, `Data de nascimento*`; botão `Avançar`.


<!-- página 146 -->

Caso o CPF ou CNPJ digitados não sejam encontrados no Sistema Nacional NFS-e, o sistema

apresenta a tela a seguir para que o usuário opte por realizar o login com um CPF/CNPJ reconhecido

pelo sistema ou que possa realizar todo o processo de primeiro acesso, conforme telas do item

“Realizar primeiro acesso ao Sistema Nacional NFS-e” deste documento.

<!-- figura cf42595f20d0 -->

> **[Figura, página 146, descrita em texto a partir da imagem]**
>
> Tela: aviso de login inexistente
>
> "**LOGIN INEXISTENTE**
> Verificamos que não existe no Sistema Nacional da NFS-e um login/senha vinculado ao CPF/CNPJ informado.
> Em caso de dúvidas, entre em contato com a prefeitura do município onde você reside."
> Botões `Fazer login`, `Fazer primeiro acesso`.

Durante os processos de primeiro acesso e recuperação de senha de usuário, a existência dos

CNPJ ou CPF informados pelo usuário, os números da última ou das duas últimas declarações de

imposto de renda pessoa física e o título de eleitor do CPF informado ou do CPF responsável pelo

CNPJ são verificados nos respectivos cadastros da RFB.

Caso o CPF ou CNPJ sejam encontrados, ou seja, o usuário já tenha realizado o primeiro acesso

ao sistema, o Sistema Nacional NFS-e exibe os e-mails cadastrados vinculados ao CPF ou CNPJ

para que o usuário possa escolher qual e-mail deseja que o sistema envie o link para redefinição

de senha.

<!-- figura aa9f09b0055d -->

> **[Figura, página 146, descrita em texto a partir da imagem]**
>
> Tela: Emissor Nacional NFS-e, "Redefinir senha - Confirmação" (* obrigatório)
>
> - Texto: "Os e-mails exibidos ao lado foram encontrados no Cadastro Nacional de Contribuintes (CNC) vinculados ao CPF/CNPJ informado. Selecione um deles e defina uma senha para continuar. Por segurança, apenas uma parte dos e-mails é exibida sendo que os asteriscos apresentados não correspondem à quantidade de caracteres ofuscados."
> - Selecione um dos e-mails abaixo *: dois e-mails, com parte dos caracteres trocada por asteriscos.
> - Senha *
> - Repita a senha *
> - Botão: Avançar

Ao final, o processo de recuperação de senha realizada é registrado na tabela de log do sistema.


<!-- página 147 -->

10.5. Confirmação do Cadastramento Presencial ao Usuário

A realização do cadastro inicial de autorização para emissão de NFS-e, bem como a

regularização da situação cadastral de emitentes de NFS-e serão realizadas no serviço de

atendimento presencial do município do emitente

Mediante a apresentação e conferência da documentação necessária exigida pelo município, o

Gestor Atendente Municipal realiza acesso à funcionalidade disponível no Painel Administrativo

Municipal e realiza o cadastramento inicial ou a regularização do emitente diretamente no CNC

NFS-e.

O emitente deverá cadastrar uma senha. No primeiro acesso, o Sistema Nacional NFS-e

identificará o usuário e solicitará que sua senha seja alterada.

10.6. Controle de Acesso ao Sistema Nacional NFS-e para o Emissor Web

10.6.1. Controle de Acesso por Usuário/Senha

O acesso pelo usuário CNPJ ou CPF e pela senha gerada no Sistema Nacional da NFS-e

disponibiliza as funcionalidades conforme definição dos níveis de acesso para o tipo de acesso

realizado do Sistema Nacional da NFS-e, sem a necessidade de certificado digital.

Se o emitente estiver apenas cadastrado, mas não estiver habilitado, ou seja, estiver bloqueado

para emissão, o sistema permitirá acesso à funcionalidade para emissão de NFS-e, mas indicará

por mensagem ao emitente a sua situação de bloqueio no CNC.

Ao final, o controle de acesso por usuário/senha realizado é registrado na tabela de log do

sistema.

<!-- figura cf2863980c30 -->

> **[Figura, página 147, descrita em texto a partir da imagem]**
>
> Tela: login do Emissor Nacional NFS-e
>
> **ACESSO COM USUÁRIO/SENHA**: `CPF/CNPJ`, `Senha`, botão `Entrar`, links `Fazer primeiro acesso`, `Esqueci a minha senha`. **ACESSO COM CERTIFICADO DIGITAL**: "Se você já possui certificado digital, clique na imagem abaixo"; link `Saiba como obter o certificado digital`.

10.6.2. Controle de Acesso por Certificado Digital

O acesso por certificado digital disponibiliza as funcionalidades de consultas e emissão de NFS-

e do Sistema Nacional da NFS-e.


<!-- página 148 -->

Ao final, o controle de acesso por certificado digital realizado é registrado na tabela de log do

sistema.

<!-- figura 9ae9e5768c34 -->

> **[Figura, página 148, descrita em texto a partir da imagem]**
>
> Tela: seleção de certificado no navegador
>
> "Selecione um certificado para se autenticar no hom.nfse.fazenda.gov.br:443". Colunas `Assunto` (tarjado), `Emissor` (Autoridade Certificador...), `Serial` (dois certificados). Botões `Informações do certificado`, `OK`, `Cancelar`. Ao fundo, o login do Emissor Nacional NFS-e.

10.6.3. Controle de Acesso ao Sistema Nacional NFS-e via GOV.BR

A integração com GOV.BR pode ser utilizada para autenticação e acesso ao Emissor Web da

NFS-e. A partir da implantação, em ambiente de produção, da evolução que permite alternar perfis

no Emissor Web (próximo tópico deste guia), o acesso pelo GOV.BR passou a ser possível para

todos os contribuintes, não apenas para o MEI.

a. Níveis de Acesso GOV.BR aceitos pelo Emissor Web

Serão aceitos os níveis prata e ouro do GOV.BR para acesso ao Emissor Web da NFS-e por

pessoas físicas. O nível bronze foi considerado insuficiente para os padrões mínimos de

segurança exigidos pelo sistema.

Importante observar que a forma de acesso ao emissor Web via login e senha também é

possível para todos os prestadores/fornecedores (para a criação da senha de acesso, o

cadastramento, “Fazer primeiro acesso”, continuará sendo necessário), sendo o GOV.BR apenas

mais uma opção de acesso a ser oferecida (sem a necessidade de cadastramento prévio no Emissor

Web).

Não há qualquer restrição ao acesso em relação à forma utilizada pelo usuário (login e senha,

certificado digital, etc.) desde que tenha os níveis prata ou ouro.

b. Acesso ao GOV.BR

O acesso por meio do GOV.BR é vinculado à pessoa física (CPF). Assim, ao realizar o login, a


<!-- página 149 -->

sessão será iniciada no perfil correspondente ao CPF utilizado na autenticação.

Na página inicial, na seção “Meus Dados”, serão apresentadas as informações cadastrais desse

CPF. Nesse perfil, o usuário poderá consultar as notas fiscais recebidas e, caso esteja cadastrado

como contribuinte no Cadastro Nacional de Contribuintes (CNC) de algum município, também

poderá emitir documentos fiscais em seu próprio nome.

Após iniciar a sessão, caso deseje atuar em nome de uma pessoa jurídica, o usuário poderá

alternar para o perfil de um CNPJ do qual seja responsável legal ou para o qual possua procuração

eletrônica válida. Para isso, deverá utilizar a funcionalidade de alternância de perfis descrita no

tópico seguinte.

c. Exceção para o MEI

Caso o CPF utilizado no login via GOV.BR seja o responsável legal por um CNPJ enquadrado

como MEI, o acesso ao Emissor Web será realizado diretamente no perfil do respectivo CNPJ, e não

no perfil da pessoa física (CPF). Trata-se de um comportamento específico para essa situação,

distinto da regra geral descrita no item “b”.

Essa exceção foi mantida para preservar a experiência já conhecida pelos usuários MEI. Isso

ocorre porque, até a disponibilização da funcionalidade de alternância de perfis, o acesso por meio

do GOV.BR era exclusivo para MEIs. Assim, por razões de continuidade e previsibilidade, optou-se

por manter o mesmo comportamento de acesso já adotado e esperado por esses usuários.

11. Alternância de Perfis e Procurações

Pelo Emissor Web, após o login (estabelecimento de sessão), também é possível alternar

perfis a partir de integrações com a base CNPJ ou com o Procurações Eletrônicas.

11.1. Tipos de Representação

11.1.1. Procuração Eletrônica

A gestão de procurações eletrônicas relacionadas à NFS-e é realizada por meio do Portal de

Serviços da Receita Federal, disponível em: https://servicos.receitafederal.gov.br/

Foi disponibilizado um serviço específico para a NFS-e, por meio do qual uma pessoa física (CPF)

ou pessoa jurídica (CNPJ) pode conceder poderes a outra pessoa física ou jurídica para atuar em

seu nome nos serviços da NFS-e.

Para cadastrar uma nova procuração, o usuário deve acessar o Portal de Serviços e selecionar

a opção “Nova Autorização”, conforme imagem abaixo. Em seguida, deverá informar o CPF ou CNPJ

do procurador (pessoa que receberá os poderes) e definir o período de vigência da autorização.


<!-- página 150 -->

<!-- figura f5dc477ee664 -->

> **[Figura, página 150, descrita em texto a partir da imagem]**
>
> Tela: Minhas Autorizações de Acesso
>
> Título "Minhas Autorizações de Acesso"; botão `+ Nova Autorização` (destacado em vermelho). "Consulte nas abas abaixo as autorizações de acesso que você concedeu e recebeu de outras pessoas. Para conceder novas autorizações, pressione o botão + Nova Autorização."

Após informar os dados do procurador e a vigência da procuração, o usuário deverá selecionar

o serviço específico da NFS-e na relação de serviços disponíveis, conforme demonstrado na imagem

a seguir. Concluída a seleção, basta confirmar e assinar eletronicamente a autorização.

<!-- figura 79ff6ea6b79d -->

> **[Figura, página 150, descrita em texto a partir da imagem]**
>
> Tela: Selecionar Serviços
>
> Busca "NFS-e"; item com caixa de marcação "NFS-e - Nota Fiscal de Serviços Eletrônica", Cód. 00233. Botões `Cancelar`, `Confirmar`.

Uma vez concedida a procuração, o procurador poderá atuar em nome do outorgante (pessoa

que concedeu os poderes) nos limites da autorização concedida. Entre as funcionalidades

disponíveis estão:

• Utilizar os serviços da NFS-e por meio das integrações via API (emissão e

distribuição), conforme previsto na documentação técnica;

• Acessar o Emissor Web da NFS-e em nome do outorgante.

11.1.2. Integração com a Base CNPJ

O sistema permite a alternância entre perfis de acesso com base nos vínculos existentes no

cadastro do CNPJ perante a Receita Federal do Brasil.

As seguintes situações são permitidas:

• Responsável Legal para Pessoa Jurídica: quando o CPF utilizado no acesso estiver

cadastrado como Responsável Legal de uma empresa, o usuário poderá alternar sua

sessão para o CNPJ dessa empresa, passando a operar em nome da pessoa jurídica;

• Pessoa Jurídica para outra Pessoa Jurídica com a mesma raiz de CNPJ:

quando houver empresas vinculadas à mesma raiz de CNPJ (os 8 primeiros dígitos do

CNPJ), o perfil de uma empresa poderá ser alternado para o perfil de outra empresa

pertencente ao mesmo grupo empresarial, observadas as permissões e os vínculos

cadastrais existentes.

Exemplo: Supondo que o usuário acesse o sistema com um CPF cadastrado como Responsável

Legal da empresa 12.345.678/0001-90, ele poderá:

• Alternar do perfil da pessoa física (CPF) para o perfil da empresa


<!-- página 151 -->

12.345.678/0001-90;

• Caso existam outros estabelecimentos ou empresas com a mesma raiz de CNPJ,

como 12.345.678/0002-70 ou 12.345.678/0003-50, poderá alternar entre esses

perfis diretamente pelo sistema.

Importante: a disponibilidade dos perfis para alternância depende dos vínculos cadastrais

existentes no cadastro do CNPJ e das permissões identificadas pelo sistema no momento do acesso.

11.1.3. Como Alternar Perfis no Emissor Web

Após realizar o login no Emissor Nacional da NFS-e por uma das formas de autenticação

disponíveis (Login e Senha, Certificado Digital ou GOV.BR), as informações do usuário serão

exibidas no canto superior direito da tela, conforme ilustrado abaixo (também foi incluído um timer

regressivo com a informação do tempo restante da sessão que foi estabelecida).

<!-- figura 7969b02c0192 -->

> **[Figura, página 151, descrita em texto a partir da imagem]**
>
> Tela: barra de menu com usuário identificado
>
> Ícones de início, nova NFS-e, NFS-e e perfil; nome e CPF tarjados. "Tempo restante da sessão: 19:51".

Para acessar a funcionalidade de representação, clique na seta localizada à direita da

identificação do usuário. Em seguida, selecione a opção "Procuração/Representação" no menu de

perfil, conforme demonstrado na imagem abaixo.

<!-- figura 40ea88878a39 -->

> **[Figura, página 151, descrita em texto a partir da imagem]**
>
> Tela: menu do perfil com "Procuração/Representação" destacado
>
> Menu: Meu perfil:; `Procuração/Representação` (destacado em vermelho); Configurações; Serviços Favoritos; Sair com segurança. Nome e CPF tarjados.


<!-- página 152 -->

Ao selecionar a opção "Procuração/Representação", será exibida a seguinte janela:

<!-- figura f81efb25d49b -->

> **[Figura, página 152, descrita em texto a partir da imagem]**
>
> Tela: janela PROCURAÇÃO/REPRESENTAÇÃO
>
> "Representar:" aviso: "Se você possui autorização para utilizar o Sistema Nacional da NFS-e em nome de outra pessoa física ou jurídica (através de procuração eletrônica ou representação legal), informe abaixo o CPF ou CNPJ e clique em "Representar"."
> Campo `Informe o CPF/CNPJ que deseja representar:*` (destacado em vermelho); botão `Representar`; "Representações recentes:" (destacado em verde) com um nome e documento (dado de exemplo); botão `Cancelar`.

No campo destacado em vermelho, o procurador ou representante deverá informar o CPF ou

CNPJ da pessoa física ou jurídica que deseja representar, observadas as regras de autorização

descritas nos tópicos “Procuração Eletrônica” e “Integração com a Base CNPJ”. Após informar o

CPF/CNPJ que deseja representar, clique no botão "Representar".

O sistema também disponibiliza o quadro "Representações Recentes", destacado em verde na

imagem acima. Nesse quadro são exibidas as representações anteriormente realizadas pelo

usuário. Para acessar novamente uma dessas representações, basta clicar no ícone de seta

localizado à direita do respectivo registro, sem a necessidade de informar novamente o CPF ou

CNPJ.

Caso o CPF ou CNPJ informado não possua vínculo de representação válido de acordo com as

regras descritas nos tópicos “Procuração Eletrônica” e “Integração com a Base CNPJ”, o sistema

exibirá uma mensagem de erro semelhante à apresentada abaixo:


<!-- página 153 -->

<!-- figura 216332c02ef2 -->

> **[Figura, página 153, descrita em texto a partir da imagem]**
>
> Tela: Procuração/Representação sem procuração encontrada
>
> Aviso: "Não foi encontrada procuração para o CPF/CNPJ 99..." (restante tarjado). "Representar:" aviso: "Se você possui autorização para utilizar o Sistema Nacional da NFS-e em nome de outra pessoa física ou jurídica (através de procuração eletrônica ou representação legal), informe abaixo o CPF ou CNPJ e clique em "Representar"."
> Campo `Informe o CPF/CNPJ que deseja representar:*`; botão `Representar`; "Representações recentes:" (dado de exemplo); botão `Cancelar`.

Quando a representação for validada com sucesso, o sistema realizará automaticamente a

alteração do perfil ativo.

No canto superior direito da tela serão exibidos:

• o nome e o CPF ou CNPJ da pessoa física ou jurídica representada;

• a identificação do procurador ou representante que está realizando o acesso;

• um aviso em destaque informando que o usuário está atuando em nome de terceiros.

<!-- figura 512b952a2569 -->

> **[Figura, página 153, descrita em texto a partir da imagem]**
>
> Tela: Portal Contribuinte representando outra pessoa
>
> Cabeçalho com nome do representado, CPF e "Representado por:" (dados de exemplo, tarjados em parte). Aviso: "Você está representando (dado de exemplo)". "Tempo restante da sessão: 19:43".

A partir desse momento, o procurador ou representante poderá utilizar as funcionalidades

disponíveis no Emissor Nacional da NFS-e em nome da pessoa física ou jurídica representada,

observadas as autorizações e os limites definidos para a representação.

OBSERVAÇÃO: De forma análoga ao Emissor Web, também será possível acessar as APIs de

Emissão (https://sefin.nfse.gov.br/SefinNacional/docs/index#operation/NFSe_Post) e de

Distribuição (https://adn.nfse.gov.br/contribuintes/docs/index.html#tag/DistribuicaoContribuinte)

com base no serviço NFS-e criado no Procurações Eletrônicas ou nas integrações com a base

cadastral CNPJ. As validações se darão a partir do certificado digital utilizado nas conexões com as

APIs e as assinaturas dos emitentes dos documentos.
