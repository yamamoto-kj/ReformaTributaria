# NT-008--SE-CGNFSe---DANFSe---20261215---v.-1.03.01

> Conversão automática do PDF original `NT-008--SE-CGNFSe---DANFSe---20261215---v.-1.03.01.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Na conversão, linhas de tabela se partiram ou células se juntaram (páginas 17, 18, 20 a 22, 31 a 33 e 36): a linha com o código pode trazer só o começo da regra, e a exceção, a condição ou o valor fica nas linhas de baixo, sem o código. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->

Especificações Técnicas do DANFSe

Nota Técnica Nº 008 – Versão 1.03

15 de dezembro de 2026

Secretaria-Executiva do Comitê Gestor da Nota Fiscal de Serviço

Eletrônica de Padrão Nacional (SE/CGNFS-e)


<!-- página 2 -->

Lista de Abreviaturas e Siglas API – Application Programming Interface (Interface de Programação de Aplicações)

ATM – Administração Tributária Municipal

BC – Base de Cálculo

BM – Benefício Municipal

CBS – Contribuição Social sobre Bens e Serviços

CEP – Código de Endereçamento Postal

cClassTrib – Código de Classificação Tributária

CNPJ – Cadastro Nacional da Pessoa Jurídica

COFINS – Contribuição para o Financiamento da Seguridade Social

CPF – Cadastro de Pessoas Físicas

CST – Código de Situação Tributária

DANFSe – Documento Auxiliar da Nota Fiscal de Serviço Eletrônica

DPS – Declaração de Prestação de Serviços

ERP – Enterprise Resource Planning (Sistema de Planejamento dos Recursos da Empresa)

IBGE – Instituto Brasileiro de Geografia e Estatística

IBS – Imposto sobre Bens e Serviços

IRRF – Imposto de Renda Retido na Fonte

ISSQN – Imposto Sobre Serviços de Qualquer Natureza

NBS – Nomenclatura Brasileira de Serviços

NIF – Número de Identificação Fiscal

NFS-e – Nota Fiscal de Serviço Eletrônica Nacional

PIS – Programa de Integração Social

SN – Simples Nacional

UF – Unidade da Federação

XML – eXtensible Markup Language (Linguagem de Marcação Extensível)

2


<!-- página 3 -->

Sumário

HISTÓRICO DE VERSÕES ............................................................................................................... 5

Resumo do Documento ........................................................................................................................ 5

1. Introdução ..................................................................................................................................... 6 2. DANFSe ....................................................................................................................................... 6 2.1. Campos do DANFSe ............................................................................................................ 7

2.1.1 Chave de Acesso .................................................................................................. 7

2.1.2 Dados de Identificação da NFS-e......................................................................... 7

2.1.3 Dados do Prestador/Fornecedor ........................................................................... 8

2.1.4 Dados do Tomador/Adquirente ............................................................................ 8

2.1.5 Dados do Destinatário da Operação ..................................................................... 8

2.1.6 Dados do Intermediário da Operação ................................................................... 9

2.1.7 Dados do Serviço Prestado .................................................................................. 9

2.1.8 Dados da Tributação Municipal (ISSQN) .......................................................... 10

2.1.9 Dados da Tributação Federal (Exceto CBS) ...................................................... 10

2.1.10 Dados da Tributação IBS/CBS .......................................................................... 10

2.1.11 Dados do Simples Nacional ............................................................................... 11

2.1.12 Dados do Valor Total da NFS-E ........................................................................ 11

2.1.13 Dados de Informações Complementares ........................................................... 12

2.1.14 Canhoto (Opcional) ........................................................................................... 12

2.2. Formulário .......................................................................................................................... 12

2.2.1 Tamanho do Papel .............................................................................................. 13

2.2.2 Margem Lateral no Formulário .......................................................................... 13

2.2.3 Espessura das Linhas e Sombreamento ............................................................. 13

2.2.4 Modelo de DANFSe Permitido .......................................................................... 13

2.3. Supressões e Modificações Permitidas .............................................................................. 13

2.3.1 Bloco “Tomador/Adquirente da Operação”, “Destinatário da Operação”, “Intermediário da Operação” e “Tributação Municipal (ISSQN)” ............................................. 13

2.3.2 Bloco “Destinatário da Operação” quando o destinatário for o próprio Tomador/Adquirente ................................................................................................................... 14

2.3.3 Bloco “Simples Nacional” quando o Prestador/Fornecedor for Não Optante pelo regime do Simples Nacional. ...................................................................................................... 14

2.3.4 Bloco de Canhoto ............................................................................................... 14

3


<!-- página 4 -->

2.4. Padrões de Caracteres (Tipos de Fontes) ........................................................................... 15

2.4.1 Títulos (labels) dos Blocos de Campos .............................................................. 15

2.4.2 Títulos (labels) dos Campos ............................................................................... 15

2.4.3 Conteúdo do Bloco de Campos de Identificação do Documento ...................... 15

2.4.4 Conteúdo dos Campos dos Demais Blocos........................................................ 16

2.4.5 Tamanho dos Campos ........................................................................................ 17

2.4.5.1 Exemplos .......................................................................................................... 24

2.5. Outros ................................................................................................................................. 25

2.5.1 Cancelamento da NFS-e..................................................................................... 25

2.5.2 Substituição da NFS-e ........................................................................................ 25

2.5.3 Limitações da Impressora .................................................................................. 26

3. DANFSe Especial ....................................................................................................................... 26 3.1. Campos do DANFSe Especial ........................................................................................... 26

3.1.1 Dados da Operação / Fornecimento ................................................................... 27

3.1.2 Dados do(s) Imóvel(is) Objeto da Operação...................................................... 28

3.1.3 Dados do(s) Bem(ns) Móvel(is) Objeto da Operação ........................................ 28

3.1.4 Dados das Operações de Condomínios .............................................................. 28

3.1.5 Dados do Valor Total da NFS-e ......................................................................... 29

3.1.6 Dados de Informações Complementares ............................................................ 29

3.2. Formulário .......................................................................................................................... 29

3.3. Supressões e Modificações ................................................................................................ 30

3.4. Padrões de Caracteres (Tipos de Fontes) ........................................................................... 30

3.4.1 Tamanho dos Campos ........................................................................................ 31

3.4.1.1 Exemplos .......................................................................................................... 38

3.5 Outros ................................................................................................................................. 39

Anexo I – Modelo de DANFSe Padrão ............................................................................................. 40 Anexo II – Modelo de DANFSe Especial .......................................................................................... 42

4


<!-- página 5 -->

HISTÓRICO DE VERSÕES

| Versão | Data | Alterações de Versão |
| --- | --- | --- |
| 1.0 |  |  |
| 1.01 | 30/06/2026 | Alteração da data de suspensão da API de geração do DANFSe. |
| 1.02 | 14/07/2026 | Alteração da data de suspensão da API de geração do DANFSe; Quantidade de caracteres dos campos; Ajuste no tratamento dos campos vPis, vCofins e tpRetPisCofins; Outras correções pontuais. |
| 1.03 | 02/12/2026 | Atualizações no DANFSe Padrão para inclusão de campos próprios do Simples Nacional e outros ajustes pontuais; Especificação do DANFSe Especial, para os Novos Fatos Geradores. |
| 1.03.01 | 15/12/2026 | Correção da fórmula do Total de Ajustes (Deduções/Reduções) para o ISSQN |

Resumo do Documento

| Descrição: | Este documento trata das especificações técnicas do DANFSe. |
| --- | --- |
| Destinação: | Empresas e desenvolvedoras de softwares de emissão de NFS-e, ERPs e sistemas fiscais. |

5


<!-- página 6 -->

1. Introdução

Este documento é parte integrante da Documentação Técnica da Nota Fiscal de Serviço

Eletrônica – NFS-e e tem por objetivo a especificação técnica do Documento Auxiliar da Nota Fiscal

de Serviço Eletrônica – DANFSe.

Esta nota técnica servirá de base para a geração do DANFSe por meio de softwares de emissão

de NFS-e, ERPs e sistemas fiscais, motivo pelo qual, a API de geração do DANFSe

(https://adn.nfse.gov.br/danfse/docs/index.html) foi sobrestada (suspensa) na data de 03 de

agosto de 2026.

Cumpre esclarecer que, em relação às operações que serão formalizadas por NFS-e e que são

enquadradas como novos fatos geradores, no campo de incidência do IBS e da CBS, mas que não

eram operações formalizadas por documento fiscal (seção “3.a)” da Nota Técnica nº 007, de 7 de

fevereiro de 2026), o DANFSe deverá observar as disposições específicas estabelecidas na

Seção 3 dessa Nota Técnica.

2. DANFSe

O DANFSe é o documento auxiliar da NFS-e impresso em papel com os objetivos de:

a) Facilitar a consulta resumida dos dados da NFS-e, provendo a necessidade de

representações impressas previstas na legislação; e

b) Auxiliar os processos administrativos e financeiros do destinatário não credenciado

como emissor de NFS-e.

O DANFSe será impresso:

a) Em condições normais, em qualquer tipo de papel, exceto papel jornal; e

b) Em uma única via, salvo quando houver disposição expressa em outro sentido.

O DANFSe emitido para representar NFS-e gerada para fins de teste em ambiente de produção

restrita (tag &lt;tpAmb&gt; = 2 – Homologação) sempre deverá conter a expressão “NFS-e SEM

VALIDADE JURÍDICA” no cabeçalho, abaixo do título “Documento Auxiliar da NFS-e”,

observando o descrito no item 2.4.3.

Os “TOTAIS APROXIMADOS DE TRIBUTOS” calculados pela empresa, correspondente a

totalidade dos tributos federais, estaduais e municipais, conforme disposto na Lei nº 12.741/2012,

cuja incidência influa na formação do respectivo preço de venda, constará no campo de “Informações

Complementares”.

6


<!-- página 7 -->

2.1. Campos do DANFSe

Os campos do DANFSe deverão representar o conteúdo das respectivas TAG XML da NFS-e

emitida. Não poderão ser impressas informações que não constem do arquivo da NFS-e.

Em alguns casos, o conteúdo dos campos poderá ser impresso em mais de uma linha desde

que a leitura possa ser feita de forma clara.

O item 2.4.5 dessa Nota Técnica traz a sugestão de tamanhos a serem seguidos para cada

campo, que garantem a legibilidade prevista na legislação. Embora os tamanhos descritos no item

2.4.5 não sejam obrigatórios, o DANFSe deverá ser impresso conforme o modelo permitido (previsto

no item 2.2.4) e utilizando-se os tamanhos mínimos de fonte descritos no item 2.4 e seguintes.

No mesmo sentido, a quantidade de caracteres para cada campo sugerida no item 2.4.5 não

tem caráter obrigatório, podendo-se utilizar quantidade diversa, acrescida de reticências (...), quando

o campo não suportar a totalidade de caracteres do texto a ser inserido.

2.1.1 Chave de Acesso

A chave de acesso será impressa em único bloco contendo 50 dígitos.

2.1.2 Dados de Identificação da NFS-e

Deverá conter a identificação da NFS-e, composta, além do cabeçalho descrito no item 2.4.3,

por no mínimo:

• Chave de Acesso da NFS-e;

• Número da NFS-e;

• Competência da NFS-e;

• Data e Hora da emissão da NFS-e;

• Número da DPS;

• Série da DPS;

• Data e Hora da emissão da DPS;

• Emitente da NFS-e;

• Situação da NFS-e; e

• Finalidade.

7


<!-- página 8 -->

2.1.3 Dados do Prestador/Fornecedor

Deverá conter a identificação do prestador/fornecedor do serviço/operação, composta no

mínimo por:

• CNPJ / CPF / NIF;

• Indicador Municipal (Inscrição);

• Telefone;

• Nome / Nome empresarial;

• Município / Sigla UF;

• Código IBGE / CEP

• Endereço (logradouro, número, complemento e bairro)*;

• Email*;

• Informação sobre o Simples Nacional da Data de Competência;

• Regime de Apuração Tributária pelo Simples Nacional; e

• Regime de Apuração pelo Simples Nacional para IBS/CBS.

* Ver nota 1 do item 2.4.5.

2.1.4 Dados do Tomador/Adquirente

Deverá conter a identificação do tomador/adquirente do serviço/operação, composta no

mínimo por:

• CNPJ / CPF / NIF;

• Indicador Municipal (Inscrição);

• Telefone;

• Nome / Nome empresarial;

• Município / Sigla UF;

• Código IBGE / CEP

• Endereço (logradouro, número, complemento e bairro)*; e

• Email*;

* Ver nota 1 do item 2.4.5.

2.1.5 Dados do Destinatário da Operação

Deverá conter a identificação do destinatário da operação, composta no mínimo por:

8


<!-- página 9 -->

• CNPJ / CPF / NIF;

• Telefone;

• Nome / Nome empresarial;

• Município / Sigla UF;

• Código IBGE / CEP

• Endereço (logradouro, número, complemento e bairro)*; e

• Email*;

* Ver nota 1 do item 2.4.5.

2.1.6 Dados do Intermediário da Operação

Deverá conter a identificação do intermediário da operação, composta no mínimo por:

• CNPJ / CPF / NIF;

• Indicador Municipal (Inscrição);

• Telefone;

• Nome / Nome empresarial;

• Município / Sigla UF;

• Código IBGE / CEP

• Endereço (logradouro, número, complemento e bairro)*; e

• Email*;

* Ver nota 1 do item 2.4.5.

2.1.7 Dados do Serviço Prestado

Deverá conter a identificação do serviço prestado, composta no mínimo por:

• Código de Tributação Nacional / Municipal;

• Código da NBS;

• Local da Prestação / Sigla UF / País;

• Descrição do Código de Tributação Nacional / Municipal;

• Descrição do Serviço; e

• Descrição do Código da Atividade do Simples Nacional*.

* Ver nota 6 do item 2.4.5.

9


<!-- página 10 -->

2.1.8 Dados da Tributação Municipal (ISSQN)

Deverá conter os dados da tributação municipal*, compostos no mínimo por:

• Tipo de Tributação do ISSQN;

• Município / Sigla UF / País de Incidência do ISSQN;

• Regime Especial de Tributação do ISSQN**;

• Tipo de Imunidade do ISSQN**;

• Suspensão da Exigibilidade do ISSQN**;

• Número Processo Suspensão**;

• Benefício Municipal**;

• Cálculo do BM**;

• Total de Ajustes (Deduções/Reduções)**;

• Desconto Incondicionado**;

• BC ISSQN;

• Alíquota Aplicada;

• Retenção do ISSQN; e

• ISSQN Apurado;

* Ver nota 4 do item 2.4.5.

** Ver nota 6 do item 2.4.5.

2.1.9 Dados da Tributação Federal (Exceto CBS)

Deverá conter os dados da tributação federal, compostos no mínimo por:

• IRRF;

• Contribuição Previdenciária – Retida;

• Contribuições Sociais – Retidas;

• PIS – Débito Apuração Própria*;

• COFINS – Débito Apuração Própria*; e

• Descrição das Contribuições Sociais – Retidas*;

* Ver nota 7 do item 2.4.5.

2.1.10 Dados da Tributação IBS/CBS

Deverá conter os dados da tributação do IBS/CBS, compostos por:

10


<!-- página 11 -->

• Código da Situação Tributária – CST / Classificação da Situação Tributária –

cClassTrib;

• Indicador de Operação / Código IBGE do município de Incidência / Município de

Incidência / Sigla UF;

• Ajustes da Base de Cálculo;

• Base de Cálculo Após Ajustes;

• Reduções da Alíquota do IBS / Reduções da Alíquota da CBS;

• Alíquota do IBS Estadual / IBS Municipal;

• Alíquota Efetiva do IBS Municipal;

• Valor Apurado do IBS Municipal;

• Alíquota Efetiva do IBS Estadual;

• Valor Apurado do IBS Estadual;

• Valor Total Apurado do IBS;

• Alíquota da CBS;

• Alíquota Efetiva da CBS; e

• Valor Total Apurado da CBS;

2.1.11 Dados do Simples Nacional

Deverá conter os dados do Simples Nacional*, compostos por:

• Receita Bruta no Simples Nacional*;

• Alíquota Total do IBS no Simples Nacional**;

• Valor Apurado do IBS no Simples Nacional**;

• Alíquota da CBS no Simples Nacional**;

• Valor Apurado da CBS no Simples Nacional**;

* Ver nota 5 do item 2.4.5.

** Ver nota 6 do item 2.4.5.

2.1.12 Dados do Valor Total da NFS-E

Deverá conter os dados do valor total da NFS-e, compostos por:

• Valor da Operação / Serviço;

• Desconto Incondicionado;

11


<!-- página 12 -->

• Desconto Condicionado;

• Total das Retenções (ISSQN / Federais);

• Valor Líquido da NFS-e;

• Total do IBS/CBS; e

• Valor Líquido da NFS-e + IBS/CBS;

2.1.13 Dados de Informações Complementares

Deverá conter os dados de informações complementares da NFS-e, compostos, quando

preenchidos, entre outros, por:

• Dados do bloco Imóvel;

• Dados do bloco Obra;

• Dados do bloco Evento;

• Dados do bloco Informações Complementares;

• Informações Complementares de uso da Administração Municipal; e

• Totais Aproximados dos Tributos;

Obs.: Todos os campos de informações complementares, se preenchidos, devem ser exibidos

por completo, salvo o campo "xInfCom", que deve ser abreviado priorizando os demais.

* Ver Nota 12 do item 2.4.5.

2.1.14 Canhoto (Opcional)

Deverá conter os seguintes campos:

• Data de cientificação;

• Identificação e Assinatura;

• Nº da NFS-e / Chave da NFS-e;

2.2. Formulário

Para a impressão do DANFSe poderá ser utilizado qualquer tipo de papel, com exceção de

papel jornal, desde que seja garantido o contraste necessário para assegurar leitura do código de barras

bidimensional (QR Code) sem problemas.

O DANFSe deverá ser impresso, obrigatoriamente, em uma única página.

12


<!-- página 13 -->

2.2.1 Tamanho do Papel

A impressão do DANFSe deverá ser efetuada em modo retrato, utilizando-se formulários de

tamanho mínimo A4 (210 x 297mm).

2.2.2 Margem Lateral no Formulário

As margens entre o corpo impresso do DANFSe e o final do formulário deverão ter, no

mínimo, 0,15cm e no máximo 0,20cm em cada lateral (inclusive nas margens superior e inferior).

2.2.3 Espessura das Linhas e Sombreamento

As linhas divisórias dos blocos de conteúdo do DANFSe deverão ter 0,5 (meio) ponto de

espessura. Além disso, página deverá ter borda de 1 (um) ponto de espessura.

O cabeçalho, os títulos de cada bloco de campos e os campos “Emitente da NFS-e” e “Valor

Líquido da NFS-e + IBS/CBS” devem ter sombreamento (fundo) na cor cinza claro (5% de

densidade), para contraste, mantendo-se o fundo branco (0% de densidade) para os demais

campos/dados.

2.2.4 Modelo de DANFSe Permitido

Deverá ser utilizado o modelo de DANFSe conforme Anexo I, devendo a disposição de

campos obrigatoriamente obedecer ao disposto no respectivo anexo.

2.3. Supressões e Modificações Permitidas

Poderão ser feitas as seguintes supressões/alterações no DANFSe:

2.3.1 Bloco “Tomador/Adquirente da Operação”, “Destinatário da Operação”, “Intermediário da Operação” e “Tributação Municipal (ISSQN)”

Caso não sejam preenchidos ou não se apliquem à operação, pode-se suprimir os campos dos

blocos “Tomador/Adquirente da Operação”, “Destinatário da Operação”, “Intermediário da

Operação” e/ou “Tributação Municipal (ISSQN)” e efetuar os seguintes ajustes:

• Informar, nos respectivos blocos, apenas: "TOMADOR/ADQUIRENTE DA

OPERAÇÃO NÃO IDENTIFICADO NA NFS-e", "DESTINATÁRIO DA

OPERAÇÃO NÃO IDENTIFICADO NA NFS-e", "INTERMEDIÁRIO DA

OPERAÇÃO NÃO IDENTIFICADO NA NFS-e" e/ou “TRIBUTAÇÃO

13


<!-- página 14 -->

MUNICIPAL (ISSQN) - OPERAÇÃO NÃO SUJEITA AO ISSQN”, respectivamente,

observado o tamanho mínimo do bloco, conforme item 2.4.5, notas 2 e 4;

• Aumentar a altura do quadro “Descrição do Serviço” e/ou “Informações

Complementares” no mesmo valor da redução obtida com a redução dos campos dos

referidos blocos.

2.3.2 Bloco “Destinatário da Operação” quando o destinatário for o próprio Tomador/Adquirente

Caso o destinatário da operação seja o próprio tomador/adquirente (tag &lt;indDest&gt; = 0 – O

destinatário é o próprio tomador/adquirente identificado na NFS-e) , pode-se suprimir os campos do

bloco “Destinatário da Operação” e efetuar os seguintes ajustes:

• Informar, no respectivo bloco, apenas: “O DESTINATÁRIO É O PRÓPRIO

TOMADOR/ADQUIRENTE DA OPERAÇÃO”, observado o tamanho mínimo do

bloco, conforme item 2.4.5, nota 3;

• Aumentar a altura do bloco “Descrição do Serviço” e/ou “Informações

Complementares” no mesmo valor da redução obtida com a redução dos campos do

referido bloco.

| 2.3.3 Bloco “Simples Nacional” quando o Prestador/Fornecedor for Não Optante pelo |  |  |
| --- | --- | --- |
|  | regime do Simples Nacional. |  |

Caso o Prestador/Fornecedor seja não optante pelo regime do Simples Nacional (tag

&lt;opSimpNac&gt; = 1 - Não Optante), pode-se suprimir os campos do bloco “Simples Nacional” e efetuar

os seguintes ajustes:

• Aumentar a altura do bloco “Descrição do Serviço” e/ou “Informações

Complementares” no mesmo valor da redução obtida com a redução dos campos do

referido bloco.

2.3.4 Bloco de Canhoto

Caso o emitente opte por não utilizar o bloco de “Canhoto”, poderá aumentar o bloco

“Descrição do Serviço” e/ou “Informações Complementares” suprimindo os campos do referido

bloco e deslocando para baixo os campos seguintes. Os ajustes deverão ser feitos no mesmo valor da

supressão realizada.

14


<!-- página 15 -->

2.4. Padrões de Caracteres (Tipos de Fontes)

Todos os caracteres deverão estar impressos nas fontes Arial para os títulos/labels e Microsoft

Sans Serif para os conteúdos, em preto sólido (K100) e espaçamento normal.

2.4.1 Títulos (labels) dos Blocos de Campos

Deverá ter tamanho de sete (7) pontos, impresso em negrito e caixa alta (maiúsculo),

observada a regra do item 2.4.

2.4.2 Títulos (labels) dos Campos

Deverá ter tamanho de seis (6) pontos, impresso em negrito, com a primeira letra de cada

palavra maiúscula e o restante minúsculo, conforme disposto no item 2.4.

Os títulos (labels) dos campos dispostos no item 2.1.2 (Dados de Identificação da NFS-e)

deverão ter tamanho de sete (7) pontos, impressos em negrito, todos em caixa alta (maiúsculo), nos

termos do item 2.4.

2.4.3 Conteúdo do Bloco de Campos de Identificação do Documento

O conteúdo dos campos de identificação do DANFSe deverá observar:

• o cabeçalho deverá conter:

o no canto esquerdo, a logomarca da NFS-e, disponível em:

https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/logos-da-

nfs-e/Logo%20-%20NFS-e%20-%20Horizontal.png/view;

o ao centro, a descrição “DANFSe v2.1” e, logo abaixo, a identificação

“Documento Auxiliar da NFS-e”, impressas em negrito, com tamanho de

nove (9) pontos e fonte Arial;

o no canto direito, a identificação (nome) do município do emitente, impressa

em formato normal, com tamanho de 8 (oito) pontos; o ambiente gerador

da NFS-e; e o tipo de ambiente do Sistema Nacional NFS-e, impressos em

formato normal, com tamanho de 6 (seis) pontos; todos com fonte

Microsoft Sans Serif.

• o conteúdo dos campos deverá ter tamanho de sete (7) pontos, impresso em

formato normal, observada a regra do item 2.4;

15


<!-- página 16 -->

• à direita dos campos de identificação, dispor código de barras bidimensional (QR

Code), para consulta rápida via dispositivos móveis, indicando o endereço:

“https://www.nfse.gov.br/ConsultaPublica/?tpc=1&amp;chave=”, adicionando, após o

sinal de igual (=), a Chave de Acesso da respectiva NFS-e;

• o QR Code deverá ter dimensões mínimas de 1,52 cm x 1,52 cm; e coordenadas

(X/Y): X: 17,48 cm e Y: 1,67 cm;

• abaixo do QR Code, a descrição complementar: “A autenticidade desta NFS-e

pode ser verificada pela leitura deste código QR ou pela consulta da chave de

acesso no portal nacional da NFS-e”, disposta em 3 (três) linhas, com tamanho de

seis (6) pontos, impressa em formato normal e fonte Microsoft Sans Serif.

Observação: no cabeçalho, apenas no caso de NFS-e gerada para fins de teste em

ambiente de produção restrita (tag &lt;tpAmb&gt; = 2 – Homologação) deve ser incluída a

expressão “NFS-e SEM VALIDADE JURÍDICA”, impressa em negrito, com tamanho de

nove (9) pontos, fonte Arial e em vermelho sólido (M100/Y100), abaixo do título “Documento

Auxiliar da NFS-e”, conforme modelo abaixo:

<!-- figura 32c98f904c4c -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe v2.1, cabeçalho (sem validade jurídica)
>
> Topo, três colunas:
> - Logotipo "NFSe Nota Fiscal de Serviço eletrônica".
> - "DANFSe v2.1" / "Documento Auxiliar da NFS-e" / **"NFS-e SEM VALIDADE JURÍDICA"** (em vermelho).
> - "Município: Cccc Cccc cc Cccccccccc Ccccccccc - CC"; "Ambiente Gerador:"; "Tipo de Ambiente:".
>
> Abaixo de um filete, campos em linhas:
> 1. `CHAVE DE ACESSO DA NFS-e`
> 2. `NÚMERO DA NFS-e` \| `COMPETÊNCIA DA NFS-e` \| `DATA E HORA DA EMISSÃO DA NFS-e`
> 3. `NÚMERO DA DPS` \| `SÉRIE DA DPS` \| `DATA E HORA DA EMISSÃO DA DPS`
> 4. `EMITENTE DA NFS-e` (fundo cinza) \| `SITUAÇÃO DA NFS-e` \| `FINALIDADE`
>
> À direita: QR Code (exemplo) e o texto "A autenticidade desta NFS-e pode ser verificada pela leitura deste código QR ou pela consulta da chave de acesso no portal nacional da NFS-e".

2.4.4 Conteúdo dos Campos dos Demais Blocos

O conteúdo dos campos dos demais blocos do DANFSe deverá observar:

• os títulos (labels) dos campos deverão observar a regra do item 2.4.2;

• o conteúdo dos campos deverá ter tamanho de sete (7) pontos, impresso em formato normal, conforme disposto no item 2.4.

16


<!-- página 17 -->

2.4.5 Tamanho dos Campos

Esta seção apresenta a sugestão de tamanho e posição de cada campo. Todas as medidas estão em

centímetros:

| NOME |  |  |  |  | Caminho no XML |  |  | Campo |  |  | Tamanhos Mínimos |  |  |  |  |  |  | Posição c/ |  |  |  |  | Outros Campos / Observações |  |  | Tam. do Campo |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BLOCO |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | relação à margem |  |  |  |  |  |  |  |  |  |
|  |  |  | CAMPO |  |  |  |  |  |  |  |  | Alt. |  |  | Larg. |  |  | Esq. |  |  | Sup. |  |  |  |  |  |  |
|  | CABEÇALHO |  |  |  |  |  |  |  |  |  |  | 1,16 |  |  | 20,40 |  |  | 0,30 |  |  | 0,30 |  |  |  |  |  |  |
| LOGOMARCA DA NFS-e |  |  |  |  |  |  |  |  |  |  | 0,85 |  |  | 4,00 |  |  | 0,49 |  |  | 0,44 |  |  |  |  |  |  |  |
|  |  |  | QUADRO DA DESCRIÇÃO "DANFSe..." |  |  |  |  |  |  |  |  | 1,16 |  |  | 10,19 |  |  | 5,41 |  |  | 0,30 |  |  | Centralizar o texto no quadro. |  |  |  |
| QUADRO DA IDENT. MUNICÍPIO/AMBIENTE |  |  |  |  |  |  |  |  |  |  | 1,16 |  |  | 5,09 |  |  | 15,62 |  |  | 0,30 |  |  |  |  |  |  |  |
| MUNICÍPIO |  |  |  |  | NFSe/infNFSe/ + NFSe/infNFSe/emi t/enderNac/ |  |  | xLocEmi + UF |  |  | 0,64 |  |  | 5,09 |  |  | 15,62 |  |  | 0,30 |  |  |  | Concatenar os dois campos. Ex. |  | 37 |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Município / UF. Informar |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | "Município: CCCC / CC". |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Obs.: Não exibir, quando o |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | item do cód. de tributação |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | nacional informado for 99. |  |  |  |
| AMBIENTE GERADOR |  |  |  |  |  | NFSe/infNFSe/ |  | ambGer |  |  | 0,24 |  |  | 5,09 |  |  | 15,62 |  |  | 0,97 |  |  |  |  |  | 1 |  |
| TIPO DE AMBIENTE |  |  |  |  |  | NFSe/infNFSe/DPS |  | tpAmb |  |  | 0,24 |  |  | 5,09 |  |  | 15,62 |  |  | 1,22 |  |  |  |  |  | 1 |  |
|  |  |  |  |  |  | /infDPS/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | DADOS DA NFS-e |  |  |  |  |  |  |  |  |  |  | 2,84 |  |  | 20,40 |  |  | 0,30 |  |  | 1,48 |  |  |  |  |  |  |
| CHAVE DE ACESSO DA NFS-E |  |  |  |  | NFSe/infNFSe/ |  |  | id |  |  | 0,77 |  |  | 15,30 |  |  | 0,30 |  |  | 1,48 |  |  | Informar o id da NFS-e sem o prefixo "NFS". |  |  | 50 |  |
|  |  |  | NÚMERO DA NFS-e |  |  | NFSe/infNFSe/ |  |  | nNFSe |  |  | 0,67 |  |  | 5,09 |  |  | 0,30 |  |  | 2,27 |  |  |  |  |  | 13 |
|  |  | COMPETÊNCIA DA NFS-e |  |  |  | NFSe/infNFSe/DPS |  | dCompet |  |  | 0,67 |  |  | 5,09 |  |  | 5,41 |  |  | 2,27 |  |  | DD/MM/AAAA |  |  | 10 |  |
|  |  |  |  |  |  | /infDPS/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | DATA E HORA DA EMISSÃO DA NFS-E |  |  | NFSe/infNFSe/ |  |  | dhProc |  |  | 0,67 |  |  | 5,09 |  |  | 10,51 |  |  | 2,27 |  |  | DD/MM/AAAA hh:mm:ss |  |  | 19 |
|  |  | NÚMERO DA DPS |  |  |  | NFSe/infNFSe/DPS |  | nDPS |  |  | 0,67 |  |  | 5,09 |  |  | 0,30 |  |  | 2,27 |  |  |  |  |  | 15 |  |
|  |  |  |  |  |  | /infDPS/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | SÉRIE DA DPS |  |  |  | NFSe/infNFSe/DPS |  | serie |  |  | 0,67 |  |  | 5,09 |  |  | 5,41 |  |  | 2,96 |  |  |  |  |  | 5 |  |
|  |  |  |  |  |  | /infDPS/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | DATA E HORA DA EMISSÃO DA DPS |  |  |  | NFSe/infNFSe/DPS |  | dhEmi |  |  | 0,67 |  |  | 5,09 |  |  | 10,51 |  |  | 2,96 |  |  | DD/MM/AAAA hh:mm:ss |  |  | 19 |  |
|  |  |  |  |  |  | /infDPS/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | EMITENTE DA NFS-E |  |  | NFSe/infNFSe/DPS /infDPS/ |  |  | tpEmit |  |  | 0,67 |  |  | 5,09 |  |  | 0,30 |  |  | 3,65 |  |  |  | Leiaute prevê 3 opções, que são |  | 13 |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | indicadas pelos números 1 a 3. |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Utilizar a descrição destas opções. |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Ex.: Prestador. |  |  |  |
|  |  | SITUAÇÃO DA NFS-E |  |  | NFSe/infNFSe/ |  |  | cStat |  |  | 0,67 |  |  | 5,09 |  |  | 5,41 |  |  | 3,65 |  |  |  | Utilizar a descrição das opções |  | 40 |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | previstas no leiaute. Preencher |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | com reticências (...), caso a |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | descrição supere 37 caracteres. |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Ex.: NFS-e de Decisão Judicial ou |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Administ... |  |  |  |
|  |  | FINALIDADE |  |  |  |  |  | finNFSe |  |  | 0,67 |  |  | 5,09 |  |  | 10,51 |  |  | 3,65 |  |  |  | Utilizar a descrição das opções |  | 40 |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | previstas no leiaute. Preencher |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | com reticências (...), caso a |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | descrição supere 37 caracteres. |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Ex.: NFS-e regular. |  |  |  |
|  |  |  | QUADRO DO QR CODE |  |  |  |  |  |  |  |  | 1,52 |  |  | 1,52 |  |  | 17,48 |  |  | 1,67 |  |  |  |  |  |  |
|  |  |  | QUADRO COMPLEMENTO QR CODE |  |  |  |  |  |  |  |  | 0,68 |  |  | 4,72 |  |  | 15,80 |  |  | 3,36 |  |  |  |  |  |  |
|  | PRESTADOR / FORNECEDOR |  |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 4,34 |  |  |  |  |  |  |
| CNPJ / CPF / NIF |  |  |  |  | NFSe/infNFSe/DPS /infDPS/prest/ |  |  | CNPJ / CPF / NIF |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 4,34 |  |  | nn.nnn.nnn/nnnn-nn / nnn.nnn.nnn-nn / nnn |  |  | 18 / 14 / 40 |  |
| INDICADOR MUNICIPAL (INSCRIÇÃO) |  |  |  |  | NFSe/infNFSe/DPS /infDPS/prest/ |  |  | IM |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 4,34 |  |  |  |  |  | 15 |  |
| TELEFONE |  |  |  |  | NFSe/infNFSe/DPS /infDPS/prest/ |  |  | fone |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 4,34 |  |  |  |  |  | 20 |  |
| NOME / NOME EMPRESARIAL |  |  |  |  | NFSe/infNFSe/DPS /infDPS/prest/ |  |  | xNome |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 4,99 |  |  | Preencher com reticências (...), caso a descrição supere 77 caracteres. |  |  | 80 |  |
| MUNICÍPIO / SIGLA UF |  |  |  |  | NFSe/infNFSe/DPS /infDPS/prest/end /endNac/ ou NFSe/infNFSe/DPS /infDPS/prest/end /endExt/ |  |  | cMun ou xCidade |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 4,99 |  |  | Leiaute prevê a informação do código do município com 7 dígitos da Tabela do IBGE. Utilizar a descrição destes códigos. Concatenar o nome do município com a respectiva UF. Ex.: Município / UF. |  |  | 37 |  |
| CÓDIGO IBGE / CEP |  |  |  |  | NFSe/infNFSe/DPS /infDPS/prest/end /endNac/ ou NFSe/infNFSe/DPS /infDPS/prest/end /endExt/ |  |  | cMun + CEP ou cEndPost |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 4,99 |  |  | Concatenar os campos. Ex.: nnnnnnn / nn.nnn-nnn ou nnnnnnn / nnnnnnnnnnn (ext) |  |  | 21 |  |
| ENDEREÇO |  |  |  |  | NFSe/infNFSe/DPS /infDPS/prest/end / |  |  | xLgr, nro, xCpl, xBairro |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 5,62 |  |  | Concatenar todos os campos do endereço. Ex.: ccc, ccc, ccc, ccc. Preencher com reticências (...), caso a descrição supere 77 caracteres. Nota 1 |  |  | 80 |  |
|  |  | EMAIL |  |  |  | NFSe/infNFSe/DPS |  | email |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 5,62 |  |  | Nota 1 |  |  | 80 |  |
|  |  |  |  |  |  | /infDPS/prest/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

| NFSe/infNFSe/DPS |  |
| --- | --- |
| /infDPS/ |  |

17


<!-- página 18 -->

| SIMPLES NACIONAL NA DATA DE COMPETÊNCIA |  |  | NFSe/infNFSe/DPS /infDPS/prest/reg Trib/ |  |  | opSimpN ac |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 6,28 |  |  | Leiaute prevê 3 opções, que são indicadas pelos números 1 a 3. Utilizar a descrição destas opções. Preencher com reticências (...), caso a descrição supere 37 caracteres. Ex.: Não Optante. |  |  | 40 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REGIME DE APURAÇÃO TRIBUTÁRIA PELO SN |  |  | NFSe/infNFSe/DPS /infDPS/prest/reg Trib/ |  |  | regApTri bSN |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 6,28 |  |  | Leiaute prevê 3 opções, que são indicadas pelos números 1 a 3. Utilizar a descrição destas opções. Preencher com reticências (...), caso a descrição supere 77 caracteres. Ex.: Regime de apuração dos tributos federais e municipal pelo Simples Nacional. |  |  | 80 |  |  |
| REG. APUR. TRIBUTÁRIA PELO SN PARA IBS/CBS |  |  | NFSe/infNFSe/DPS /infDPS/prest/reg Trib/ |  |  | regApIB SCBSSN |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 6,28 |  |  | Leiaute prevê 3 opções, que são indicadas pelos números 1 a 3. Utilizar a descrição destas opções. Preencher com reticências (...), caso a descrição supere 37 caracteres. Ex.: IBS e CBS apurados pelo SN. |  |  | 40 |  |  |
|  | TOMADOR / ADQUIRENTE |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 6,93 |  |  | Nota 2 |  |  |  |  |
| CNPJ / CPF / NIF |  |  | NFSe/infNFSe/DPS /infDPS/toma/ |  |  | CNPJ / CPF / NIF |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 6,93 |  |  | nn.nnn.nnn/nnnn-nn / nnn.nnn.nnn-nn / nnn |  |  | 18 / 14 / 40 |  |  |
| INDICADOR MUNICIPAL (INSCRIÇÃO) |  |  | NFSe/infNFSe/DPS /infDPS/toma/ |  |  | IM |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 6,93 |  |  |  |  |  | 15 |  |  |
| TELEFONE |  |  | NFSe/infNFSe/DPS /infDPS/toma/ |  |  | fone |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 6,93 |  |  |  |  |  | 20 |  |  |
| NOME / NOME EMPRESARIAL |  |  | NFSe/infNFSe/DPS /infDPS/toma/ |  |  | xNome |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 7,57 |  |  | Preencher com reticências (...), caso a descrição supere 77 caracteres. |  |  | 80 |  |  |
| MUNICÍPIO / SIGLA UF |  |  | NFSe/infNFSe/DPS /infDPS/toma/end /endNac/ ou NFSe/infNFSe/DPS /infDPS/toma/end /endExt/ |  |  | cMun ou xCidade |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 7,57 |  |  | Leiaute prevê a informação do código do município com 7 dígitos da Tabela do IBGE. Utilizar a descrição destes códigos. Concatenar o nome do município com a respectiva UF. Ex.: Município / UF. |  |  | 37 |  |  |
| CÓDIGO IBGE / CEP |  |  | NFSe/infNFSe/DPS /infDPS/toma/end /endNac/ ou NFSe/infNFSe/DPS /infDPS/toma/end /endExt/ |  |  | cMun + CEP ou cEndPost |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 7,57 |  |  | Concatenar os campos. Ex.: nnnnnnn / nn.nnn-nnn ou nnnnnnn / nnnnnnnnnnn (ext) |  |  | 21 |  |  |
| ENDEREÇO |  |  | NFSe/infNFSe/DPS /infDPS/toma/end / |  |  | xLgr, nro, xCpl, xBairro |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 8,22 |  |  | Concatenar todos os campos do endereço. Ex.: ccc, ccc, ccc, ccc. Preencher com reticências (...), caso a descrição supere 77 caracteres. Nota 1 |  |  | 80 |  |  |
| E-MAIL |  |  | NFSe/infNFSe/DPS /infDPS/toma/ |  |  | email |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 8,22 |  |  | Nota 1 |  |  | 80 |  |  |
|  | DESTINATÁRIO DA OPERAÇÃO |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 8,87 |  |  | Nota 2 e Nota 3 |  |  |  |  |
| CNPJ / CPF / NIF |  |  | NFSe/infNFSe/DPS /infDPS/dest/ |  |  | CNPJ / CPF / NIF |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 8,87 |  |  | nn.nnn.nnn/nnnn-nn / nnn.nnn.nnn-nn / nnn |  |  | 18 / 14 / 40 |  |  |
| TELEFONE |  |  |  | NFSe/infNFSe/DPS |  | fone |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 8,87 |  |  |  |  |  | 20 |  |  |
|  |  |  |  | /infDPS/dest/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| NOME / NOME EMPRESARIAL |  |  | NFSe/infNFSe/DPS /infDPS/dest/ |  |  | xNome |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 9,52 |  |  | Preencher com reticências (...), caso a descrição supere 77 caracteres. |  |  | 80 |  |  |
| MUNICÍPIO / SIGLA UF |  |  | NFSe/infNFSe/DPS /infDPS/dest/end/ endNac/ ou NFSe/infNFSe/DPS /infDPS/dest/end/ endExt/ |  |  | cMun ou xCidade |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 9,52 |  |  | Leiaute prevê a informação do código do município com 7 dígitos da Tabela do IBGE. Utilizar a descrição destes códigos. Concatenar o nome do município com a respectiva UF. Ex.: Município / UF. |  |  | 37 |  |  |
| CÓDIGO IBGE / CEP |  |  |  | NFSe/infNFSe/DPS |  | cMun + CEP ou cEndPost |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 9,52 |  |  | Concatenar os campos. Ex.: nnnnnnn / nn.nnn-nnn ou nnnnnnn / nnnnnnnnnnn (ext) |  |  | 21 |  |  |
|  |  |  |  | /infDPS/dest/end/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | endNac/ ou |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | NFSe/infNFSe/DPS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | /infDPS/dest/end/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | endExt/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ENDEREÇO |  |  | NFSe/infNFSe/DPS /infDPS/dest/end/ |  |  | xLgr, nro, xCpl, xBairro |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 10,16 |  |  | Concatenar todos os campos do endereço. Ex.: ccc, ccc, ccc, ccc. Preencher com reticências (...), caso a descrição supere 77 caracteres. Nota 1 |  |  | 80 |  |  |
| E-MAIL |  |  |  | NFSe/infNFSe/DPS |  | email |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 10,16 |  |  | Nota 1 |  |  | 80 |  |  |
|  |  |  |  | /infDPS/dest/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | INTERMEDIÁRIO DA OPERAÇÃO |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 10,82 |  |  | Nota 2 |  |  |  |  |
| CNPJ / CPF / NIF |  |  | NFSe/infNFSe/DPS /infDPS/interm/ |  |  | CNPJ / CPF / NIF |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 10,82 |  |  | nn.nnn.nnn/nnnn-nn / nnn.nnn.nnn-nn / nnn |  |  | 18 / 14 / 40 |  |  |
| INDICADOR MUNICIPAL (INSCRIÇÃO) |  |  | NFSe/infNFSe/DPS /infDPS/interm/ |  |  | IM |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 10,82 |  |  |  |  |  | 15 |  |  |
| TELEFONE |  |  | NFSe/infNFSe/DPS /infDPS/interm/ |  |  | fone |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 10,82 |  |  |  |  |  | 20 |  |  |

18


<!-- página 19 -->

| NOME / NOME EMPRESARIAL |  |  | NFSe/infNFSe/DPS /infDPS/interm/ |  |  | xNome |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 11,46 |  |  | Preencher com reticências (...), caso a descrição supere 77 caracteres. |  |  | 80 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MUNICÍPIO / SIGLA UF |  |  | NFSe/infNFSe/DPS /infDPS/interm/en d/endNac/ ou NFSe/infNFSe/DPS /infDPS/interm/en d/endExt/ |  |  | cMun ou xCidade |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 11,46 |  |  | Leiaute prevê a informação do código do município com 7 dígitos da Tabela do IBGE. Utilizar a descrição destes códigos. Concatenar o nome do município com a respectiva UF. Ex.: Município / UF. |  |  | 37 |  |  |
| CÓDIGO IBGE / CEP |  |  | NFSe/infNFSe/DPS /infDPS/interm/en d/endNac/ ou NFSe/infNFSe/DPS /infDPS/interm/en d/endExt/ |  |  | cMun + CEP ou cEndPost |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 11,46 |  |  | Concatenar os campos. Ex.: nnnnnnn / nn.nnn-nnn ou nnnnnnn / nnnnnnnnnnn (ext) |  |  | 21 |  |  |
| ENDEREÇO |  |  | NFSe/infNFSe/DPS /infDPS/interm/en d/ |  |  | xLgr, nro, xCpl, xBairro |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 12,11 |  |  | Concatenar todos os campos do endereço. Ex.: ccc, ccc, ccc, ccc. Preencher com reticências (...), caso a descrição supere 77 caracteres. Nota 1 |  |  | 80 |  |  |
| E-MAIL |  |  | NFSe/infNFSe/DPS /infDPS/interm/ |  |  | email |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 12,11 |  |  | Nota 1 |  |  | 80 |  |  |
|  | SERVIÇO PRESTADO |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 12,75 |  |  |  |  |  |  |  |
| CÓDIGO DE TRIBUTAÇÃO NACIONAL / MUNICIPAL |  |  | NFSe/infNFSe/DPS /infDPS/serv/cSer v/ + NFSe/infNFSe/ |  |  | cTribNac + cTribMun |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 12,75 |  |  | nn.nn.nn / nnn |  |  | 14 |  |  |
| CÓDIGO DA NBS |  |  | NFSe/infNFSe/DPS /infDPS/serv/cSer v/ |  |  | cNBS |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 12,75 |  |  | n.nnnn.nn.nn |  |  | 9 |  |  |
| LOCAL DA PRESTAÇÃO / SIGLA UF / PAÍS |  |  | NFSe/infNFSe/ + NFSe/infNFSe/DPS /infDPS/serv/locPr est/ |  |  | xLocPres tacao + cPaisPres tacao |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 12,75 |  |  | Concatenar o nome do município, a respectiva UF da Tabela do IBGE e o nome do País. Ex.: Município / UF / País. Com relação ao país, utilizar o código de 2 dígitos, conforme a Tabela de Países ISO. Ex.: BR |  |  | 42 |  |  |
| DESCRIÇÃO DO CÓDIGO DE TRIBUTAÇÃO NACIONAL / MUNICIPAL |  |  | NFSe/infNFSe/DPS /infDPS/serv/cSer v/ + NFSe/infNFSe/ |  |  | xTribNac + xTribMun |  |  | 0,38 |  |  | 20,40 |  |  | 0,30 |  |  | 13,40 |  |  | SE xTribMun &lt;&gt; “” ENTAO Descrição Municipal SENAO Descrição Nacional. Utilizar reticências (...), caso a descrição supere 167 caracteres. Obs.: Não há título (label) deste campo no DANFSe |  |  | 170 |  |  |
| CÓDIGO DA ATIVIDADE DO SIMPLES NACIONAL |  |  | NFSe/infNFSe/DPS /infDPS/serv/cSer v/ |  |  | cAtvSN |  |  | 0,63 |  |  | 20,40 |  |  | 0,30 |  |  | 13,80 |  |  | Leiaute prevê 9 opções, que são indicadas pelos números 07 a 14 e 99. Utilizar a descrição destas opções. Utilizar reticências (...), caso a descrição supere 167 caracteres. Nota 6 |  |  | 170 |  |  |
| DESCRIÇÃO DO SERVIÇO |  |  | NFSe/infNFSe/DPS /infDPS/serv/cSer v/ |  |  | xDescSer v |  |  | 0,63 |  |  | 20,40 |  |  | 0,30 |  |  | 14,46 |  |  | Utilizar reticências (...), caso a descrição supere 1297 caracteres. |  |  | 1300 |  |  |
|  | TRIBUTAÇÃO MUNICIPAL (ISSQN) |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 15,10 |  |  | Nota 4 |  |  |  |  |
| TIPO DE TRIBUTAÇÃO DO ISSQN |  |  | NFSe/infNFSe/DPS /infDPS/valores/tri b/tribMun/ |  |  | tribISSQ N |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 15,10 |  |  | Leiaute prevê 4 opções, que são indicadas pelos números 1 a 4. Utilizar a descrição destas opções. Ex.: Operação Tributável. |  |  | 21 |  |  |
| MUNICÍPIO / SIGLA UF / PAÍS DA INCIDÊNCIA DO ISSQN |  |  | NFSe/infNFSe/ + NFSe/infNFSe/DPS /infDPS/valores/tri b/tribMun/ |  |  | xLocInci d + cPaisRes ult |  |  | 0,63 |  |  | 10,19 |  |  | 5,41 |  |  | 15,10 |  |  | Concatenar o nome do município, a respectiva UF da Tabela do IBGE e o nome do País. Ex.: Município / UF / País. Com relação ao país, utilizar o código de 2 dígitos, conforme a Tabela de Países ISO. Ex.: BR |  |  | 42 |  |  |
| REGIME ESPECIAL DE TRIBUTAÇÃO DO ISSQN |  |  | NFSe/infNFSe/DPS /infDPS/prest/reg Trib/ |  |  | regEspTri b |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 15,10 |  |  | Leiaute prevê 8 opções, que são indicadas pelos números 0 a 6 e 9. Utilizar a descrição destas opções. Ex.: Estimativa. Nota 6 |  |  | 27 |  |  |
| TIPO DE IMUNIDADE DO ISSQN |  |  | NFSe/infNFSe/DPS /infDPS/valores/tri b/tribMun/ |  |  | tpImunid ade |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 15,74 |  |  | Leiaute prevê 5 opções, que são indicadas pelos números 1 a 5. Utilizar a descrição destas opções. Utilizar reticências (...), caso a descrição supere 37 caracteres. Ex.: Livros, jornais, periódicos e o papel... Nota 6 |  |  | 40 |  |  |
| SUSPENSÃO DA EXIGIBILIDADE DO ISSQN |  |  | NFSe/infNFSe/DPS /infDPS/valores/tri b/tribMun/exigSus p/ |  |  | tpSusp |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 15,74 |  |  | Se for o caso, utilizar as seguintes descrições: Exigibilidade Suspensa por Decisão Judicial; Exigibilidade Suspensa por Processo Administrativo. Preencher com reticências (...), caso a descrição supere 37 caracteres. Nota 6 |  |  | 40 |  |  |
| NÚMERO PROCESSO SUSPENSÃO |  |  | NFSe/infNFSe/DPS /infDPS/valores/tri |  |  | nProcess o |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 15,74 |  |  | Nota 6 |  |  | 30 |  |  |

19


<!-- página 20 -->

|  |  |  |  | b/tribMun/exigSus p/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BENEFÍCIO MUNICIPAL |  |  |  | NFSe/infNFSe/valo res/ |  |  | tpBM |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 16,40 |  |  | Leiaute prevê 4 opções, que são indicadas pelos números 1 a 4. Utilizar a descrição destas opções. Ex.: Isenção. Nota 6 |  |  | 40 |  |  |
| CÁLCULO DO BM |  |  |  | NFSe/infNFSe/valo res/ ou NFSe/infNFSe/DPS /infDPS/valores/tri b/tribMun/BM/ |  |  | vCalcBM ou vRedBCB M |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 16,40 |  |  | Nota 6 |  |  | 1-15V2 |  |  |
| TOTAL DE AJUSTES (DEDUÇÕES/REDUÇÕES) |  |  |  |  |  |  | vAjuste BCISSQ N + vCalcAj usteBCI SSQN |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 16,40 |  |  | Nota 6 |  |  | 1-15V2 |  |  |
| DESCONTO INCONDICIONADO |  |  |  | NFSe/infNFSe/DPS /infDPS/valores/v DescCondIncond/ |  |  | vDescInc ond |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 16,40 |  |  | Nota 6 |  |  | 1-15V2 |  |  |
| BC ISSQN |  |  |  | NFSe/infNFSe/valo res/ |  |  | vBC |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 17,04 |  |  |  |  |  | 1-15V2 |  |  |
| ALÍQUOTA APLICADA |  |  |  | NFSe/infNFSe/valo res/ |  |  | pAliqApli c |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 17,04 |  |  |  |  |  | 1-2V2 |  |  |
| RETENÇÃO DO ISSQN |  |  |  | NFSe/infNFSe/DPS /infDPS/valores/tri b/tribMun/ |  |  | tpRetISS QN |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 17,04 |  |  | Leiaute prevê 3 opções, que são indicadas pelos números 1 a 3. Utilizar descrição destas opções. Ex.: Não Retido. |  |  | 25 |  |  |
| ISSQN APURADO |  |  |  | NFSe/infNFSe/valo res/ |  |  | vISSQN |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 17,04 |  |  |  |  |  | 1-15V2 |  |  |
|  | TRIBUTAÇÃO FEDERAL (EXCETO CBS) |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 17,69 |  |  |  |  |  |  |  |
| IRRF |  |  |  |  | NFSe/infNFSe/DPS |  | vRetIRRF |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 17,69 |  |  |  |  |  | 1-15V2 |  |  |
|  |  |  |  |  | /infDPS/valores/tri |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | b/tribFed/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| CONTRIBUIÇÃO PREVIDENCIÁRIA - RETIDA |  |  |  | NFSe/infNFSe/DPS /infDPS/valores/tri b/tribFed/ |  |  | vRetCP |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 17,69 |  |  |  |  |  | 1-15V2 |  |  |
|  |  | CONTRIBUIÇÕES SOCIAIS - RETIDAS |  |  | NFSe/infNFSe/DPS |  | vRetCSL L ou vRetCSL L + vPis + vCofins |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 17,69 |  |  | Quando tpRetPisCofins = 1 (PIS/COFINS Retido), este campo retornará o somatório dos valores informados nos campos vRetCSLL ,vPis e vCofins. Nos demais casos, o campo retornará o valor informado em vRetCSLL. |  |  | 1-15V2 |  |  |
|  |  |  |  |  | /infDPS/valores/tri |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | b/tribFed/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | ou |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | NFSe/infNFSe/DPS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | /infDPS/valores/tri |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | b/tribFed/ + |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | NFSe/infNFSe/DPS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | /infDPS/valores/tri |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | b/tribFed/piscofins |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | / + |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | NFSe/infNFSe/DPS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | /infDPS/valores/tri |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | b/tribFed/piscofins |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | / |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | PIS - DÉBITO APURAÇÃO PRÓPRIA |  | NFSe/infNFSe/DPS /infDPS/valores/tri b/tribFed/piscofins / |  |  | vPis |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 18,34 |  |  |  | Quando tpRetPisCofins = 1 |  | 1-15V2 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | (PIS/COFINS Retido), este campo |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | retornará 0,00 (zero). Nos |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | demais casos, o campo |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | retornará o valor informado |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | em vPis. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Nota 7 |  |  |  |  |
|  |  | COFINS - DÉBITO APURAÇÃO PRÓPRIA |  | NFSe/infNFSe/DPS /infDPS/valores/tri b/tribFed/piscofins / |  |  | vCofins |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 18,34 |  |  |  | Quando tpRetPisCofins = 1 |  | 1-15V2 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | (PIS/COFINS Retido), este campo |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | retornará 0,00 (zero). Nos |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | demais casos, o campo |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | retornará o valor informado |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | em vCofins. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Nota 7 |  |  |  |  |
| DESCRIÇÃO CONTRIB. SOCIAIS - RETIDAS |  |  |  | NFSe/infNFSe/DPS /infDPS/valores/tri b/tribFed/piscofins / |  |  | tpRetPis Cofins |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 18,34 |  |  | Leiaute prevê 10 opções, que são indicadas pelos números 1 a 9. Utilizar a descrição destas opções. Ex.: PIS/COFINS/CSLL Não Retido. Nota 7 |  |  | 35 |  |  |
|  | TRIBUTAÇÃO IBS / CBS |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 18,99 |  |  |  |  |  |  |  |
| CST / CCLASSTRIB |  |  |  |  | NFSe/infNFSe/DPS |  | CST + cClassTri b |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 18,99 |  |  | nnn / nnnnnn |  |  | 12 |  |  |
|  |  |  |  |  | /infDPS/IBSCBS/v |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | alores/trib/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | INDICADOR DE OPERAÇÃO / CÓDIGO IBGE INCIDÊNCIA / MUNICÍPIO INCIDÊNCIA / SIGLA UF |  | NFSe/infNFSe/DPS /infDPS/IBSCBS/ + NFSe/infNFSe/IBS CBS/ + NFSe/infNFSe/IBS CBS/ |  |  |  | cIndOp |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 18,99 |  |  | Concatenar todos os campos: nnnnnn / nnnnnnn / ccc / CC. Concatenar o nome do município com a respectiva UF da Tabela do IBGE. Ex.: Município / UF. |  |  | 56 |  |  |
|  |  |  |  |  |  |  |  | + |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | cLocalida |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | deIncid |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | + |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | xLocalida |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | deIncid |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | + |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

| NFSe/infNFSe/DPS |  |  |
| --- | --- | --- |
| /infDPS/valores/v |  |  |
| AjusteBC/ + |  |  |
| NFSe/infNFSe/valo |  |  |
| res/ |  |  |

20


<!-- página 21 -->

| AJUSTES DA BASE DE CÁLCULO |  |  |  |  | NFSe/infNFSe/DPS /infDPS/valores/v DescCondIncond/ + NFSe/infNFSe/IBS CBS/valores/ + NFSe/infNFSe/valo res/ + NFSe/infNFSe/DPS /infDPS/valores/tri b/tribFed/piscofins / + NFSe/infNFSe/DPS /infDPS/valores/tri b/tribFed/piscofins / + NFSe/infNFSe/D PS/infDPS/valor es/vAjusteBC/ |  |  | vDescInc ond + vCalcAj usteBCI BSCBS + vISSQN + vPIS + vCOFINS + |  |  | 0,63 |  |  | 5,09 |  |  |  | 0,30 |  |  |  | 19,63 |  |  |  | Somatório de todos estes campos. O resultado do somatório dos componentes deste campo poderá ser positivo ou negativo, em decorrência da inclusão da tag "vAjusteBCIBSCBSComExt". No entanto, independentemente de o valor apurado ser positivo ou negativo, deverá ser apresentado no DANFSe sem a respectiva indicação do sinal algébrico. |  |  |  |  | 1-15V2 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BASE DE CÁLCULO APÓS AJUSTES |  |  |  |  | NFSe/infNFSe/IBS CBS/valores/ |  |  | vBC |  |  | 0,63 |  |  | 5,09 |  |  |  | 5,41 |  |  |  | 19,63 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |
|  |  | RED. ALÍQUOTA IBS / RED. ALÍQUOTA CBS |  |  |  | NFSe/infNFSe/IBS |  | pRedAliq UF + pRedAliq Mun + pRedAliq CBS |  |  | 0,63 |  |  | 5,09 |  |  |  | 10,51 |  |  |  | 19,63 |  |  |  | % / % / % |  |  |  |  | 1-2V2 / 1-2V2 / 1-2V2 |  |  |
|  |  |  |  |  |  | CBS/valores/uf/ + |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | NFSe/infNFSe/IBS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | CBS/valores/mun/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | + |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | NFSe/infNFSe/IBS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | CBS/valores/fed/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | ALÍQUOTA - IBS UF / IBS MUN |  |  |  | NFSe/infNFSe/IBS |  | pIBSUF + pIBSMun |  |  | 0,63 |  |  | 5,09 |  |  |  | 15,62 |  |  |  | 19,63 |  |  |  | % / % |  |  |  |  | 1-2V2 / 1-2V2 |  |  |
|  |  |  |  |  |  | CBS/valores/uf/ + |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | NFSe/infNFSe/IBS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | CBS/valores/mun/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ALÍQ. EFETIVA MUNICIPAL - IBS |  |  |  |  | NFSe/infNFSe/IBS CBS/valores/mun/ |  |  | pAliqEfet Mun |  |  | 0,63 |  |  | 5,09 |  |  |  | 0,30 |  |  |  | 20,28 |  |  |  |  |  |  |  |  | 1-2V2 |  |  |
| VALOR APURADO MUNICIPAL - IBS |  |  |  |  | NFSe/infNFSe/IBS CBS/totCIBS/gIBS /gIBSMunTot/ |  |  | vIBSMun |  |  | 0,63 |  |  | 5,09 |  |  |  | 5,41 |  |  |  | 20,28 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |
| ALÍQ. EFETIVA ESTADUAL - IBS |  |  |  |  | NFSe/infNFSe/IBS CBS/valores/uf/ |  |  | pAliqEfet UF |  |  | 0,63 |  |  | 5,09 |  |  |  | 10,51 |  |  |  | 20,28 |  |  |  |  |  |  |  |  | 1-2V2 |  |  |
| VALOR APURADO ESTADUAL - IBS |  |  |  |  | NFSe/infNFSe/IBS CBS/totCIBS/gIBS /gIBSUFTot/ |  |  | vIBSUF |  |  | 0,63 |  |  | 5,09 |  |  |  | 15,62 |  |  |  | 20,28 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |
| VALOR TOTAL APURADO - IBS |  |  |  |  | NFSe/infNFSe/IBS CBS/totCIBS/gIBS / |  |  | vIBSTot |  |  | 0,63 |  |  | 5,09 |  |  |  | 0,30 |  |  |  | 20,93 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |
| ALÍQUOTA - CBS |  |  |  |  | NFSe/infNFSe/IBS CBS/valores/fed/ |  |  | pCBS |  |  | 0,63 |  |  | 5,09 |  |  |  | 5,41 |  |  |  | 20,93 |  |  |  |  |  |  |  |  | 1-2V2 |  |  |
| ALÍQUOTA EFETIVA - CBS |  |  |  |  | NFSe/infNFSe/IBS CBS/valores/fed/ |  |  | pAliqEfet CBS |  |  | 0,63 |  |  | 5,09 |  |  |  | 10,51 |  |  |  | 20,93 |  |  |  |  |  |  |  |  | 1-2V2 |  |  |
| VALOR TOTAL APURADO - CBS |  |  |  |  | NFSe/infNFSe/IBS CBS/totCIBS/gCB S/ |  |  | vCBS |  |  | 0,63 |  |  | 5,09 |  |  |  | 15,62 |  |  |  | 20,93 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |
|  | SIMPLES NACIONAL |  |  |  |  |  |  |  |  |  |  | 0,63 |  |  |  | 5,09 |  |  |  | 0,30 |  |  |  | 21,57 |  |  |  | Nota 5 |  |  |  |  |  |
| RECEITA BRUTA NO SIMPLES NACIONAL |  |  |  |  |  | NFSe/infNFSe/IBS |  |  | vReceita |  | 0,63 |  |  | 5,09 |  |  |  | 5,41 |  |  |  | 21,57 |  |  |  | Nota 5 |  |  |  |  | 1-15V2 |  |  |
|  |  |  |  |  |  | CBS/valores/ |  |  | BrutaSN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ALÍQ. TOTAL DO IBS NO SIMPLES NACIONAL |  |  |  |  |  | NFSe/infNFSe/IBS |  | pIBSSN |  |  | 0,63 |  |  | 5,09 |  |  |  | 0,30 |  |  |  | 22,22 |  |  |  | Nota 5 e Nota 6 |  |  |  |  | 1-2V2 |  |  |
|  |  |  |  |  |  | CBS/totCIBS/gTrib |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | SN/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| VALOR APURADO DO IBS NO SIMPLES NACIONAL |  |  |  |  |  | NFSe/infNFSe/IBS |  | vIBSSN |  |  | 0,63 |  |  | 5,09 |  |  |  | 5,41 |  |  |  | 22,22 |  |  |  | Nota 5 e Nota 6 |  |  |  |  | 1-15V2 |  |  |
|  |  |  |  |  |  | CBS/totCIBS/gTrib |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | SN/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ALÍQ. DA CBS NO SIMPLES NACIONAL |  |  |  |  |  | NFSe/infNFSe/IBS |  | pCBSSN |  |  | 0,63 |  |  | 5,09 |  |  |  | 10,51 |  |  |  | 22,22 |  |  |  | Nota 5 e Nota 6 |  |  |  |  | 1-2V2 |  |  |
|  |  |  |  |  |  | CBS/totCIBS/gTrib |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | SN/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| VALOR APURADO DA CBS NO SIMPLES NACIONAL |  |  |  |  |  | NFSe/infNFSe/IBS |  | vCBSSN |  |  | 0,63 |  |  | 5,09 |  |  |  | 15,62 |  |  |  | 22,22 |  |  |  | Nota 5 e Nota 6 |  |  |  |  | 1-15V2 |  |  |
|  |  |  |  |  |  | CBS/totCIBS/gTrib |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  | SN/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | VALOR TOTAL DA NFS-E |  |  |  |  |  |  |  |  |  |  | 0,67 |  |  | 5,09 |  |  |  | 0,30 |  |  |  | 22,87 |  |  |  |  |  |  |  |  |  |  |
| VALOR DA OPERAÇÃO / SERVIÇO |  |  |  |  | NFSe/infNFSe/DPS /infDPS/valores/v ServPrest/ |  |  | vServ |  |  | 0,67 |  |  | 5,09 |  |  |  | 5,41 |  |  |  | 22,87 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |
| DESCONTO INCONDICIONADO |  |  |  |  | NFSe/infNFSe/DPS /infDPS/valores/v DescCondIncond/ |  |  | vDescInc ond |  |  | 0,67 |  |  | 5,09 |  |  |  | 10,51 |  |  |  | 22,87 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |
| DESCONTO CONDICIONADO |  |  |  |  | NFSe/infNFSe/DPS /infDPS/valores/v DescCondIncond/ |  |  | vDescCo nd |  |  | 0,67 |  |  | 5,09 |  |  |  | 15,62 |  |  |  | 22,87 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |
| TOTAL DAS RETENÇÕES (ISSQN / FEDERAIS) |  |  |  |  | NFSe/infNFSe/valo res/ |  |  | vTotalRe t |  |  | 0,67 |  |  | 5,09 |  |  |  | 0,30 |  |  |  | 23,56 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |
| VALOR LÍQUIDO DA NFS-e |  |  |  |  | NFSe/infNFSe/valo res/ |  |  | vLiq |  |  | 0,67 |  |  | 5,09 |  |  |  | 5,41 |  |  |  | 23,56 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |
| TOTAL DO IBS/CBS |  |  |  |  | NFSe/infNFSe/IBS CBS/totCIBS/gIBS / + NFSe/infNFSe/IBS CBS/totCIBS/gCB S/ |  |  | vIBSTot + vCBS |  |  | 0,67 |  |  | 5,09 |  |  |  | 10,51 |  |  |  | 23,56 |  |  |  |  |  |  |  |  | 1-15V2 |  |  |

| (vAjuste |  |  |
| --- | --- | --- |
| BCIBSC |  |  |
| BSComE |  |  |
|  | xt) |  |

21


<!-- página 22 -->

| VALOR LÍQUIDO DA NFS-e + IBS/CBS |  |  | NFSe/infNFSe/IBS CBS/totCIBS/ |  |  | vTotNF |  |  | 0,67 |  | 5,09 |  |  | 15,62 |  |  | 23,56 |  |  |  |  |  |  |  | 1-15V2 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | INFORMAÇÕES COMPLEMENTARES |  |  |  |  |  |  |  | 0,39 |  |  | 20,40 |  |  | 0,30 |  |  | 24,25 |  |  |  |  |  |  |  |  |  |
| INFORMAÇÕES COMPLEMENTARES |  |  | NFSe/infNFSe/DPS /infDPS/serv/infoC ompl/ + NFSe/infNFSe/DPS /infDPS/subst + NFSe/infNFSe/DPS /infDPS/serv/infoC ompl/ + NFSe/infNFSe/DPS /infDPS/serv/obra / + NFSe/infNFSe/DPS /infDPS/IBSCBS/i movel/ + NFSe/infNFSe/DPS /infDPS/serv/atvE vento/ + NFSe/infNFSe/DPS /infDPS/serv/infoC ompl/ + NFSe/infNFSe/DPS /infDPS/serv/infoC ompl/ + NFSe/infNFSe/DPS /infDPS/serv/infoC ompl/gItemPed/ + NFSe/infNFSe/ + NFSe/infNFSe/DPS /infDPS/valores/tri b/totTrib/vTotTrib / ou NFSe/infNFSe/DPS /infDPS/valores/tri b/totTrib/pTotTrib / ou NFSe/infNFSe/DPS /infDPS/valores/tri b/totTrib/ |  |  | xInfCom p + chSubstd a + docRef + cObra ou cCIB ou CEP ou cEndPost + inscImob Fisc + cCIB ou CEP + inscImob Fisc + idAtvEvt + idDocTec + xPed + xItemPe d + xOutInf + vTotTribF ed, vTotTrib Est e vTotTrib Mun ou pTotTrib Fed, pTotTrib Est e pTotTrib Mun ou pTotTrib SN |  |  | 0,39 |  | 20,40 |  |  | 0,30 |  |  | 24,65 |  |  | União de todos os campos de informações complementares. As informações devem ser descritas e dispostas na seguinte ordem: Inf. Cont.:; NFS-e Subst.: (Nota 8); Doc. Ref.:; Inf. Obra: (Nota 9); Inf. Cod. Evt.: (Nota 11); Doc. Tec.:; Núm. Ped.:; Item Ped.:; Inf. A. T. Mun.:; Obrigatoriamente, deve-se constar a informação de Totais Aproximados dos Tributos As informações devem ser separadas por pipes ( \| ). Todos os campos de informações complementares, se preenchidos, devem ser exibidos por completo, salvo o campo "xInfCom", que deve ser abreviado priorizando os demais. Utilizar reticências (...), caso a descrição supere 1997 caracteres, sem prejuízo à linha de “Totais Aproximados dos Tributos”, que é fixa. |  |  |  |  | 2000 |  |  |
|  | CANHOTO |  |  |  |  |  |  |  | 0,67 |  |  | 20,40 |  |  | 0,30 |  |  | 28,14 |  |  |  | Nota 13 |  |  |  |  |  |
| DATA CIENTIFICAÇÃO |  |  |  |  |  |  |  |  | 0,67 |  | 5,09 |  |  | 0,30 |  |  | 28,14 |  |  |  |  |  |  |  |  |  |  |
| IDENTIFICAÇÃO E ASSINATURA |  |  |  |  |  |  |  |  | 0,67 |  | 5,09 |  |  | 5,41 |  |  | 28,14 |  |  |  |  |  |  |  |  |  |  |
| Nº NFS-E / CHAVE NFS-E |  |  | NFSe/infNFSe/ |  |  |  | nNFSe + |  | 0,67 |  | 10,19 |  |  | 10,51 |  |  | 28,14 |  |  | Informar o id da NFS-e sem o prefixo "NFS". Ex.: nnn / nnn |  |  |  |  | 66 |  |  |
|  |  |  |  |  |  |  | id |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

|  | Se o grupo "IBSCBS" |  |
| --- | --- | --- |
| (NFSe/infNFSe/DPS/infDPS/) não |  |  |
| for informado na DPS, então este |  |  |
| campo do DANFSe refletirá o valor gerado em "vLiq" na NFS-e. |  |  |

| Imóvel: (Nota | 10); | Insc. Imob.: |
| --- | --- | --- |
| (Nota 9 e Nota |  | 10); |

| (Nota | 12). |
| --- | --- |

Notas:

1. Esta linha poderá ser suprimida, ainda que existam dados dos respectivos campos no arquivo

XML;

2. Caso não sejam informados dados de tomador/adquirente, destinatário e/ou intermediário da

operação, informar, nos respectivos blocos, apenas: "TOMADOR/ADQUIRENTE DA OPERAÇÃO

NÃO IDENTIFICADO NA NFS-e", "DESTINATÁRIO DA OPERAÇÃO NÃO IDENTIFICADO NA

NFS-e" e/ou "INTERMEDIÁRIO DA OPERAÇÃO NÃO IDENTIFICADO NA NFS-e",

respectivamente. A altura mínima do bloco é de 0,32cm e a largura mínima é de 20,40cm. As coordenadas

(X/Y) dos blocos devem ser ajustadas conforme as informações preenchidas na NFS-e;

3. Caso o destinatário da operação seja o próprio tomador/adquirente, informar, no bloco do

destinatário da operação, apenas: “O DESTINATÁRIO É O PRÓPRIO TOMADOR/ADQUIRENTE DA

OPERAÇÃO”, observado o disposto no item 2.3.2. A altura mínima do bloco é de 0,32cm e a largura

22


<!-- página 23 -->

mínima é de 20,40cm. As coordenadas (X/Y) dos blocos devem ser ajustadas conforme as informações

preenchidas na NFS-e;

4. Para as operações às quais não haja a incidência do ISSQN, informar, no bloco “Tributação

Municipal (ISSQN)”, apenas: “TRIBUTAÇÃO MUNICIPAL (ISSQN) - OPERAÇÃO NÃO SUJEITA

AO ISSQN”. A altura mínima do bloco é de 0,32cm e a largura mínima é de 20,40cm. As coordenadas

(X/Y) dos blocos devem ser ajustadas conforme as informações preenchidas na NFS-e;

5. Caso o Prestador/Fornecedor não seja optante pelo regime do Simples Nacional, este bloco poderá

ser suprimido, conforme disposto no item 2.3.3;

6. Esta linha poderá ser suprimida caso não existam dados em todos os campos da mesma linha no

arquivo XML;

7. Esta linha será impressa para as NFS-e emitidas com data de competência até o final do

ano-calendário de 2026.

8. Em caso de substituição da NFS-e, deve-se informar, no campo de informações complementares, a

chave de acesso da NFS-e substituída, conforme campo “chSubstda”, do leiaute da DPS/NFS-e. Esta

informação deverá ser disposta da seguinte forma: NFS-e Subst.: + chave de acesso da NFS-e substituída.

9. Nos casos de obrigatoriedade de preenchimento do grupo Obra, deverão constar, no campo de

informações complementares, os dados informados no respectivo grupo do leiaute da DPS. Cada

informação deverá ser apresentada mediante a concatenação do texto "Inf. Obra - " com a descrição do

campo correspondente, seguida de dois-pontos (:) e do respectivo conteúdo. Exemplos: Inf. Obra - Cód.

Obra: "cObra"; Inf. Obra - CIB: "cCIB"; Inf. Obra - CEP: "CEP"; Inf. Obra - CEP Ext.: "cEndPost".

Quando informada, a inscrição imobiliária fiscal deverá ser apresentada no formato: Insc. Imob.:

"inscImobFisc".

10. Nos casos de obrigatoriedade de preenchimento do grupo Imóvel, deverão constar, no campo de

informações complementares, os dados informados no respectivo grupo do leiaute da DPS. Cada

informação deverá ser apresentada mediante a concatenação do texto "Inf. Imóvel - " com a descrição do

campo correspondente, seguida de dois-pontos (:) e do respectivo conteúdo. Exemplos: Inf. Imóvel - CIB:

"cCIB"; Inf. Imóvel - CEP: "CEP". Quando informada, a inscrição imobiliária fiscal deverá ser

apresentada no formato: Insc. Imob.: "inscImobFisc".

11. Nos casos de obrigatoriedade de preenchimento do grupo de Evento, deverá constar, no campo de

informações complementares, a identificação da atividade de evento, conforme campos “idAtvEvt”, do

leiaute da DPS/NFS-e. Esta informação deverá ser disposta da seguinte forma: Cod. Evt.: + respectiva

informação;

23


<!-- página 24 -->

12. Deve-se constar, obrigatoriamente, a informação de totais aproximados de tributos, que pode ser

preenchida com valores monetários ou percentuais, disposta da seguinte forma: "Totais Aproximados

dos Tributos cfe. Lei nº 12.741/2012: Federais: R$ ou % ; Estaduais: R$ ou % ; Municipais: R$ ou %";

ou “Alíquota no Simples Nacional: %”

13. Bloco opcional;

14. Os campos sem informações no XML devem ser preenchidos com um traço (-);

2.4.5.1 Exemplos

Nota 2:

<!-- figura 92dfa8d07cf9 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe, prestador e blocos não identificados
>
> Bloco `PRESTADOR / FORNECEDOR` (título em fundo cinza):
> - `CNPJ / CPF / NIF` \| `Indicador Municipal` \| `Telefone`
> - `Nome / Nome Empresarial` \| `Município / Sigla UF` \| `Código IBGE / CEP`
> - `*Endereço` \| `E-mail`
> - `Simples Nacional na Data de Competência` \| `Regime de Apuração Tributária pelo SN` \| `Reg. Apur. Tributária pelo SN para IBS/CBS`
>
> Três faixas de uma linha, centralizadas, separadas por filetes:
> - "TOMADOR/ADQUIRENTE DA OPERAÇÃO NÃO IDENTIFICADO NA NFS-e"
> - "DESTINATÁRIO DA OPERAÇÃO NÃO IDENTIFICADO NA NFS-e"
> - "INTERMEDIÁRO DA OPERAÇÃO NÃO IDENTIFICADO NA NFS-e" (grafia como na figura)
>
> Início do bloco `SERVIÇO PRESTADO`: `Código de Tributação Nacional / Municipal` \| `Código da NBS` \| `Local da Prestação / Sigla UF / País`.

Nota 3:

<!-- figura 78cdd98a7c67 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe v2.0, destinatário igual ao tomador
>
> `TOMADOR / ADQUIRENTE`: `CNPJ / CPF / NIF` \| `Indicador Municipal` \| `Telefone`; `Nome / Nome Empresarial` \| `Município / Sigla UF` \| `Código IBGE / CEP`; `*Endereço` \| `E-mail`.
>
> Faixa de uma linha centralizada: "O DESTINATÁRIO É O PRÓPRIO TOMADOR/ADQUIRENTE DA OPERAÇÃO".

Nota 4:

<!-- figura 24bd21f58fe7 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe v2.0, operação não sujeita ao ISSQN
>
> - `Descrição do Serviço` (área grande em branco).
> - Faixa centralizada: "TRIBUTAÇÃO MUNICIPAL (ISSQN) - OPERAÇÃO NÃO SUJEITA AO ISSQN".
> - `TRIBUTAÇÃO FEDERAL (EXCETO CBS)`: `IRRF` R$ \| `Contribuição Previdenciária - Retida` R$ \| `Contribuições Sociais – Retidas` R$.

24


<!-- página 25 -->

2.5. Outros 2.5.1 Cancelamento da NFS-e

Quando do cancelamento da NFS-e, deverá constar no DANFSe marca d’água com a

descrição “CANCELADA”.

A marca d’água será disposta na diagonal, impressa em formato normal, com tamanho

mínimo de cinquenta (50) pontos, fonte Arial e em cinza (K35), conforme modelo abaixo:

<!-- figura fa2f48e86691 -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe com marca-d'água CANCELADA
>
> Trecho do DANFSe com "CANCELADA" em marca-d'água diagonal.
>
> - `DESTINATÁRIO DA OPERAÇÃO`: `CNPJ / CPF / NIF`, `Telefone`; `Nome / Nome Empresarial`, `Município / Sigla UF`, `Código IBGE / CEP`; `*Endereço`, `E-mail`.
> - `INTERMEDIÁRIO DA OPERAÇÃO`: `CNPJ / CPF / NIF`, `Indicador Municipal (Inscrição)`, `Telefone`; `Nome / Nome Empresarial`, `Município / Sigla UF`, `Código IBGE / CEP`; `*Endereço`, `E-mail`.
> - `SERVIÇO PRESTADO`: `Código de Tributação Nacional / Municipal`, `Código da NBS`, `Local da Prestação / Sigla UF / País`; em cinza: "Descrição do Código de Tributação Nacional / Municipal: SE xTribMun <> '' ENTAO Descrição Municipal SENAO Descrição Nacional"; `Descrição do Serviço`.
> - `TRIBUTAÇÃO MUNICIPAL (ISSQN)`: `Tipo de Tributação do ISSQN`, `Município / Sigla UF / País de Incidência do ISSQN`; `** Regime Especial de Tributação do ISSQN`, `Tipo de Imunidade do ISSQN`, `Suspenção da Exigibilidade do ISSQN`, `Número Processo Suspensão`; `** Benefício Municipal`, `Cálculo do BM`, `Total de Ajustes (Deduções/Reduções)`, `Desconto Incondicionado`; `BC ISSQN` R$, `Alíquota Aplicada` %, `Retenção do ISSQN`, `ISSQN Apurado` R$.
> - `TRIBUTAÇÃO FEDERAL (EXCETO CBS)`: `IRRF` R$, `Contribuição Previdenciária - Retida` R$, `Contribuições Sociais – Retidas` R$; `*** PIS - Débito Apuração Própria` R$, `COFINS - Débito Apuração Própria` R$, `Descrição Contrib. Sociais – Retidas`.

2.5.2 Substituição da NFS-e

Quando da substituição da NFS-e, deverá constar no DANFSe marca d’água com a

descrição “SUBSTITUÍDA”.

A marca d’água será disposta na diagonal, impressa em formato normal, com tamanho

mínimo de cinquenta (50) pontos, fonte Arial e em cinza (K35), conforme modelo abaixo:

<!-- figura 36c3edf17729 -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe com marca-d'água SUBSTITUÍDA
>
> Mesmo trecho do DANFSe, com "SUBSTITUÍDA" em marca-d'água diagonal.
>
> - `DESTINATÁRIO DA OPERAÇÃO`: `CNPJ / CPF / NIF`, `Telefone`; `Nome / Nome Empresarial`, `Município / Sigla UF`, `Código IBGE / CEP`; `*Endereço`, `E-mail`.
> - `INTERMEDIÁRIO DA OPERAÇÃO`: `CNPJ / CPF / NIF`, `Indicador Municipal (Inscrição)`, `Telefone`; `Nome / Nome Empresarial`, `Município / Sigla UF`, `Código IBGE / CEP`; `*Endereço`, `E-mail`.
> - `SERVIÇO PRESTADO`: `Código de Tributação Nacional / Municipal`, `Código da NBS`, `Local da Prestação / Sigla UF / País`; em cinza: "Descrição do Código de Tributação Nacional / Municipal: SE xTribMun <> '' ENTAO Descrição Municipal SENAO Descrição Nacional"; `Descrição do Serviço`.
> - `TRIBUTAÇÃO MUNICIPAL (ISSQN)`: `Tipo de Tributação do ISSQN`, `Município / Sigla UF / País de Incidência do ISSQN`; `** Regime Especial de Tributação do ISSQN`, `Tipo de Imunidade do ISSQN`, `Suspenção da Exigibilidade do ISSQN`, `Número Processo Suspensão`; `** Benefício Municipal`, `Cálculo do BM`, `Total de Ajustes (Deduções/Reduções)`, `Desconto Incondicionado`; `BC ISSQN` R$, `Alíquota Aplicada` %, `Retenção do ISSQN`, `ISSQN Apurado` R$.
> - `TRIBUTAÇÃO FEDERAL (EXCETO CBS)`: `IRRF` R$, `Contribuição Previdenciária - Retida` R$, `Contribuições Sociais – Retidas` R$; `*** PIS - Débito Apuração Própria` R$, `COFINS - Débito Apuração Própria` R$, `Descrição Contrib. Sociais – Retidas`.

25


<!-- página 26 -->

2.5.3 Limitações da Impressora

Se for necessária a utilização de uma margem superior ou inferior maior, devido às

limitações da impressora, a redução necessária poderá ser feita somente na altura do bloco de

“Informações Complementares” deslocando os campos seguintes para baixo pelo valor desta

redução.

3. DANFSe Especial

Para as operações que serão formalizadas por NFS-e e que são enquadradas como novos

fatos geradores, no campo de incidência do IBS e da CBS, mas que não eram operações

formalizadas por documento fiscal, será utilizado um modelo específico de DANFSe,

denominado DANFSe Especial, a ser especificado a seguir.

3.1. Campos do DANFSe Especial

Os campos do DANFSe Especial deverão representar o conteúdo das respectivas TAG

XML da NFS e emitida. Não poderão ser impressas informações que não constem do arquivo

da NFS-e.

Em alguns casos, o conteúdo dos campos poderá ser impresso em mais de uma linha

desde que a leitura possa ser feita de forma clara.

O item 3.4.1 dessa Nota Técnica traz a sugestão de tamanhos a serem seguidos para cada

campo, que garantem a legibilidade prevista na legislação. Embora os tamanhos descritos no

item 3.4.1 não sejam obrigatórios, o DANFSe Especial deverá ser impresso conforme o modelo

permitido (previsto no item 3.2) e utilizando-se os tamanhos mínimos de fonte descritos no item

3.4.

No mesmo sentido, a quantidade de caracteres para cada campo sugerida no item 3.4.1

não tem caráter obrigatório, podendo-se utilizar quantidade diversa, acrescida de reticências

(...), quando o campo não suportar a totalidade de caracteres do texto a ser inserido.

Os campos a seguir seguirão as disposições dos respectivos itens do DANFSe Padrão:

• Chave de Acesso (2.1.1);

• Identificação da NFS-e (2.1.2);

• Dados do Fornecedor* (2.1.3);

• Dados do Adquirente* (2.1.4)

• Dados do Destinatário da Operação (2.1.5);

26


<!-- página 27 -->

• Dados do Intermediário da Operação (2.1.6);

• Tributação Federal (Exceto CBS) (2.1.9);

• Tributação IBS/CBS (2.1.10);

• Simples Nacional (2.1.11);

• Canhoto (Opcional) (2.1.14);

*No DANFSe Padrão, os referidos campos são denominados Dados do

Prestador/Fornecedor e Dados do Tomador/Adquirente.

Por representar operações não sujeitas ao ISSQN, não será necessária a apresentação

do bloco de dados da Tributação Municipal (ISSQN) no DANFSe Especial. Da mesma

forma, não será exibida a informação "TRIBUTAÇÃO MUNICIPAL (ISSQN) - OPERAÇÃO

NÃO SUJEITA AO ISSQN" no corpo do documento, uma vez que essa condição já estará

identificada no seu cabeçalho, conforme disposto no item 3.4 dessa Nota Técnica.

Adicionalmente, no DANFSe Especial, não será exibida a informação de Indicador

Municipal (Inscrição) para quaisquer dos participantes da NFS-e (Fornecedor, Adquirente, ou

Intermediário da Operação), ainda que essa informação esteja prevista nos respectivos blocos

do DANFSe Padrão.

Especificamente para o DANFSe Especial, serão observadas as seguintes

especificações de campos:

3.1.1 Dados da Operação / Fornecimento

Deverá conter a identificação da operação, composta no mínimo por:

• Código de Tributação Nacional;

• Código da NBS;

• Local da Operação / Sigla UF / País;

• Descrição do Código de Tributação Nacional;

• Descrição do Código da NBS;

• Descrição do Código da Atividade do Simples Nacional*; e

• Descrição da Operação.

* Ver nota 7 do item 3.4.1.

27


<!-- página 28 -->

3.1.2 Dados do(s) Imóvel(is) Objeto da Operação

Deverá conter a identificação do(s) imóvel(is) objeto da operação*, composta no

mínimo por:

• Código IBGE / Município / Sigla UF*;

• Percentual de Copropriedade*;

• Valor Total da Operação com Bem Imóvel*;

• Valor Total do Desconto Incondicionado*;

• Valor Total do Desconto Condicionado*;

• CIB(s) / Endereço(s)**; e

• Inscrição(ões) Imobiliária(s)**;

* Ver Nota 7 do item 3.4.1.

** Ver Nota 5 do item 3.4.1.

3.1.3 Dados do(s) Bem(ns) Móvel(is) Objeto da Operação

Deverá conter a identificação do(s) bem(ns) móvel(is) objeto da operação*, composta

no mínimo por:

• Código NCM do(s) Bem(ns) Móvel (is)**;

• Descrição do(s) Bem(ns) Móvel(is)**;

• Quantidade do(s) Bem(ns) Móvel**;

* Ver Nota 7 do item 3.4.1.

** Ver Nota 6 do item 3.4.1.

3.1.4 Dados das Operações de Condomínios

Deverá conter a identificação das operações de condomínios*, composta no mínimo por:

• Data de Vencimento Original;

• Tipo(s) de Cobrança**;

• Descrição do(s) Tipo(s) de Cobrança**;

• Valor da(s) Cobrança(s)**;

• Tipo(s) de Desconto**;

• Descrição do(s) Tipo(s) de Desconto**;

28


<!-- página 29 -->

• Valor do(s) Desconto(s)**;

* Ver Nota 7 do item 3.4.1.

** Ver Nota 5 do item 3.4.1.

3.1.5 Dados do Valor Total da NFS-e

Deverá conter os dados do valor total da NFS-e, compostos por:

• Valor da Operação / Fornecimento;

• Desconto Incondicionado;

• Desconto Condicionado;

• Total das Retenções Federais;

• Valor Líquido da NFS-e;

• Total do IBS/CBS; e

• Valor Líquido da NFS-e + IBS/CBS;

3.1.6 Dados de Informações Complementares

Deverá conter os dados de informações complementares da NFS-e, compostos, quando

preenchidos, entre outros, por:

• Dados do bloco Informações Complementares;

• Totais Aproximados dos Tributos*;

Obs.: Todos os campos de informações complementares, se preenchidos, devem ser

exibidos por completo, salvo o campo "xInfCom", que deve ser abreviado priorizando os

demais.

* Ver Nota 10 do item 3.4.1.

3.2. Formulário

As especificações quanto ao tamanho do papel, margem lateral no formulário, espessura

das linhas e sombreamentos deverão observar, no geral, o disposto no item 2.2 da presente Nota

Técnica.

Especificamente com relação ao DANFSe Especial, deve ser utilizado o modelo de

DANFSe constante do Anexo II, cuja disposição dos campos deverá, obrigatoriamente,

observar o estabelecido no referido anexo.

29


<!-- página 30 -->

3.3. Supressões e Modificações

Observar, no que couber, as especificações dispostas no item 2.3 dessa Nota Técnica.

3.4. Padrões de Caracteres (Tipos de Fontes)

Quanto aos padrões de caracteres, observar, no que couber, as especificações dispostas

no item 2.4 dessa Nota Técnica.

Especificamente com relação ao DANFSe Especial, o conteúdo do bloco de cabeçalho

deverá observar as seguintes disposições:

• no canto esquerdo, a logomarca da NFS-e, disponível em:

https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/logos-da-nfs-

e/Logo%20-%20NFS-e%20-%20Horizontal.png/view;

• ao centro, a descrição “DANFSe Especial v1.0” e, logo abaixo, a identificação

“Documento Auxiliar da NFS-e”, impressas em negrito, com tamanho de nove

(9) pontos e fonte Arial;

• no canto direito, a expressão “Operação Não Sujeita ao ISSQN”, impressa em

formato normal, com tamanho de 8 (oito) pontos; e o tipo de ambiente do

Sistema Nacional NFS-e, impressos em formato normal, com tamanho de 6

(seis) pontos; todos com fonte Microsoft Sans Serif.

Obs.: no cabeçalho, apenas no caso de NFS-e gerada para fins de teste em ambiente de

produção restrita (tag &lt;tpAmb&gt; = 2 – Homologação) deve ser incluída a expressão “NFS-e

SEM VALIDADE JURÍDICA”, impressa em negrito, com tamanho de nove (9) pontos, fonte

Arial e em vermelho sólido (M100/Y100), abaixo do título “Documento Auxiliar da NFS-e”,

conforme modelo abaixo:

<!-- figura d5c9f4c188f4 -->

> **[Figura, página 30, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe Especial v1.0, cabeçalho (sem validade jurídica)
>
> Topo, três colunas: logotipo NFSe; "DANFSe Especial – v1.0" / "Documento Auxiliar da NFS-e" / **"NFS-e SEM VALIDADE JURÍDICA"** (vermelho); "Operação Não Sujeita ao ISSQN" / "Tipo de Ambiente:".
>
> Campos:
> 1. `CHAVE DE ACESSO DA NFS-e`
> 2. `NÚMERO DA NFS-e` \| `COMPETÊNCIA DA NFS-e` \| `DATA E HORA DA EMISSÃO DA NFS-e`
> 3. `NÚMERO DA DPS` \| `SÉRIE DA DPS` \| `DATA E HORA DA EMISSÃO DA DPS`
> 4. `EMITENTE DA NFS-e` \| `SITUAÇÃO DA NFS-e` \| `FINALIDADE`
>
> À direita, QR Code (exemplo) e "A autenticidade desta NFS-e pode ser verificada pela leitura deste código QR ou pela consulta da chave de acesso no portal nacional da NFS-e".

30


<!-- página 31 -->

3.4.1 Tamanho dos Campos

Esta seção apresenta a sugestão de tamanho e posição de cada campo do DANFSe Especial. Todas

as medidas estão em centímetros:

| NOME |  |  |  |  | Caminho no XML |  |  | Campo |  |  | Tamanhos Mínimos |  |  |  |  |  |  | Posição c/ relação à |  |  |  |  | Outros Campos / Observações |  |  | Tam. do Campo |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | BLOCO CAMPO |  |  |  |  |  |  |  |  |  | Alt. Larg. |  |  |  |  |  |  | margem Esq. Sup. |  |  |  |  |  |  |  |  |  |  |
|  | CABEÇALHO |  |  |  |  |  |  |  |  |  |  | 1,16 |  |  | 20,40 |  |  | 0,30 |  |  | 0,30 |  |  |  |  |  |  |  |
| LOGOMARCA DA NFS-e |  |  |  |  |  |  |  |  |  |  | 0,85 |  |  | 4,00 |  |  | 0,49 |  |  | 0,44 |  |  |  |  |  |  |  |  |
|  |  |  | QUADRO DA DESCRIÇÃO "DANFSe..." |  |  |  |  |  |  |  |  | 1,16 |  |  | 10,19 |  |  | 5,41 |  |  | 0,30 |  |  | Centralizar o texto no quadro. |  |  |  |  |
| QUADRO "OPERAÇÃO NÃO SUJEITA..." |  |  |  |  |  |  |  |  |  |  | 0,57 |  |  | 5,09 |  |  | 15,62 |  |  | 0,30 |  |  |  |  |  |  |  |  |
| TIPO DE AMBIENTE |  |  |  |  | NFSe/infNFSe/DPS/ infDPS/ |  |  | tpAmb |  |  | 0,57 |  |  | 5,09 |  |  | 15,62 |  |  | 0,90 |  |  |  |  |  | 1 |  |  |
|  | DADOS DA NFS-e |  |  |  |  |  |  |  |  |  |  | 2,84 |  |  | 20,40 |  |  | 0,30 |  |  | 1,48 |  |  |  |  |  |  |  |
| CHAVE DE ACESSO DA NFS-E |  |  |  |  | NFSe/infNFSe/ |  |  | id |  |  | 0,77 |  |  | 15,30 |  |  | 0,30 |  |  | 1,48 |  |  | Informar o id da NFS-e sem o prefixo "NFS". |  |  | 50 |  |  |
|  |  |  | NÚMERO DA NFS-e |  |  | NFSe/infNFSe/ |  |  | nNFSe |  |  | 0,67 |  |  | 5,09 |  |  | 0,30 |  |  | 2,27 |  |  |  |  |  | 13 |  |
|  |  | COMPETÊNCIA DA NFS-e |  |  |  | NFSe/infNFSe/DPS/ |  | dCompet |  |  | 0,67 |  |  | 5,09 |  |  | 5,41 |  |  | 2,27 |  |  | DD/MM/AAAA |  |  | 10 |  |  |
|  |  |  |  |  |  | infDPS/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | DATA E HORA DA EMISSÃO DA NFS-E |  |  | NFSe/infNFSe/ |  |  | dhProc |  |  | 0,67 |  |  | 5,09 |  |  | 10,51 |  |  | 2,27 |  |  | DD/MM/AAAA hh:mm:ss |  |  | 19 |  |
|  |  | NÚMERO DA DPS |  |  |  | NFSe/infNFSe/DPS/ |  | nDPS |  |  | 0,67 |  |  | 5,09 |  |  | 0,30 |  |  | 2,96 |  |  |  |  |  | 15 |  |  |
|  |  |  |  |  |  | infDPS/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | SÉRIE DA DPS |  |  |  | NFSe/infNFSe/DPS/ |  | serie |  |  | 0,67 |  |  | 5,09 |  |  | 5,41 |  |  | 2,96 |  |  |  |  |  | 5 |  |  |
|  |  |  |  |  |  | infDPS/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | DATA E HORA DA EMISSÃO DA DPS |  |  |  | NFSe/infNFSe/DPS/ |  | dhEmi |  |  | 0,67 |  |  | 5,09 |  |  | 10,51 |  |  | 2,96 |  |  | DD/MM/AAAA hh:mm:ss |  |  | 19 |  |  |
|  |  |  |  |  |  | infDPS/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | EMITENTE DA NFS-E |  |  | NFSe/infNFSe/DPS/ infDPS/ |  |  | tpEmit |  |  | 0,67 |  |  | 5,09 |  |  | 0,30 |  |  | 3,65 |  |  |  | Leiaute prevê 3 opções, que são |  | 13 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | indicadas pelos números 1 a 3. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Utilizar a descrição destas opções. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Ex.: Prestador. |  |  |  |  |
|  |  | SITUAÇÃO DA NFS-E |  |  | NFSe/infNFSe/ |  |  | cStat |  |  | 0,67 |  |  | 5,09 |  |  | 5,41 |  |  | 3,65 |  |  |  | Utilizar a descrição das opções |  | 40 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | previstas no leiaute. Preencher |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | com reticências (...), caso a |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | descrição supere 37 caracteres. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Ex.: NFS-e de Decisão Judicial ou |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Administ... |  |  |  |  |
|  |  | FINALIDADE |  |  | NFSe/infNFSe/DPS/ infDPS/ |  |  | finNFSe |  |  | 0,67 |  |  | 5,09 |  |  | 10,51 |  |  | 3,65 |  |  |  | Utilizar a descrição das opções |  | 40 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | previstas no leiaute. Preencher |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | com reticências (...), caso a |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | descrição supere 37 caracteres. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Ex.: NFS-e regular. |  |  |  |  |
|  |  |  | QUADRO DO QR CODE |  |  |  |  |  |  |  |  | 1,52 |  |  | 1,52 |  |  | 17,48 |  |  | 1,67 |  |  |  |  |  |  |  |
|  |  |  | QUADRO COMPLEMENTO QR CODE |  |  |  |  |  |  |  |  | 0,68 |  |  | 4,72 |  |  | 15,80 |  |  | 3,36 |  |  |  |  |  |  |  |
|  | FORNECEDOR |  |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 4,34 |  |  |  |  |  |  |  |
| CNPJ / CPF / NIF |  |  |  |  | NFSe/infNFSe/DPS/ infDPS/prest/ |  |  | CNPJ / CPF / NIF |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 4,34 |  |  | nn.nnn.nnn/nnnn-nn / nnn.nnn.nnn-nn / nnn |  |  | 18 / 14 / 40 |  |  |
| TELEFONE |  |  |  |  | NFSe/infNFSe/DPS/ infDPS/prest/ |  |  | fone |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 4,34 |  |  |  |  |  | 20 |  |  |
| NOME / NOME EMPRESARIAL |  |  |  |  | NFSe/infNFSe/DPS/ infDPS/prest/ |  |  | xNome |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 4,99 |  |  |  | Preencher com reticências (...), |  | 80 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caso a descrição supere 77 |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caracteres. |  |  |  |  |
| MUNICÍPIO / SIGLA UF |  |  |  |  | NFSe/infNFSe/DPS/ infDPS/prest/end/e ndNac/ ou NFSe/infNFSe/DPS/ infDPS/prest/end/e ndExt/ |  |  | cMun ou xCidade |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 4,99 |  |  |  | Leiaute prevê a informação do |  | 37 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | código do município com 7 dígitos |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | da Tabela do IBGE. Utilizar a |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | descrição destes códigos. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Concatenar o nome do município |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | com a respectiva UF. Ex.: |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Município / UF. |  |  |  |  |
| CÓDIGO IBGE / CEP |  |  |  |  | NFSe/infNFSe/DPS/ infDPS/prest/end/e ndNac/ ou NFSe/infNFSe/DPS/ infDPS/prest/end/e ndExt/ |  |  | cMun + CEP ou cEndPost |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 4,99 |  |  | Concatenar os campos. Ex.: nnnnnnn / nn.nnn-nnn ou nnnnnnn / nnnnnnnnnnn (ext) |  |  | 21 |  |  |
| ENDEREÇO |  |  |  |  | NFSe/infNFSe/DPS/ infDPS/prest/end/ |  |  | xLgr, nro, xCpl, xBairro |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 5,63 |  |  |  | Concatenar todos os campos do |  | 80 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | endereço. Ex.: ccc, ccc, ccc, ccc. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Preencher com reticências (...), |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caso a descrição supere 77 |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caracteres. Nota 1 |  |  |  |  |
|  |  | EMAIL |  |  |  | NFSe/infNFSe/DPS/ |  | email |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 5,63 |  |  | Nota 1 |  |  | 80 |  |  |
|  |  |  |  |  |  | infDPS/prest/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| SIMPLES NACIONAL NA DATA DE COMPETÊNCIA |  |  |  |  | NFSe/infNFSe/DPS/ infDPS/prest/regTri b/ |  |  | opSimpN ac |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 6,28 |  |  |  | Leiaute prevê 3 opções, que são |  | 40 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | indicadas pelos números 1 a 3. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Utilizar a descrição destas opções. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Preencher com reticências (...), |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caso a descrição supere 37 |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caracteres. Ex.: Não Optante. |  |  |  |  |

31


<!-- página 32 -->

| REGIME DE APURAÇÃO TRIBUTÁRIA PELO SN |  |  |  | NFSe/infNFSe/DPS/ infDPS/prest/regTri b/ |  |  | regApTri bSN |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 6,28 |  |  |  | Leiaute prevê 3 opções, que são |  | 80 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | indicadas pelos números 1 a 3. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Utilizar a descrição destas opções. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Preencher com reticências (...), |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caso a descrição supere 77 |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caracteres. Ex.: Regime de |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | apuração dos tributos federais e |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | municipal pelo Simples Nacional. |  |  |  |  |
| REG. APUR. TRIBUTÁRIA PELO SN PARA IBS/CBS |  |  |  | NFSe/infNFSe/DPS/ infDPS/prest/regTri b/ |  |  | regApIB SCBSSN |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 6,28 |  |  | Leiaute prevê 3 opções, que são indicadas pelos números 1 a 3. Utilizar a descrição destas opções. Preencher com reticências (...), caso a descrição supere 37 caracteres. Ex.: IBS e CBS apurados pelo SN. |  |  | 40 |  |  |
|  | ADQUIRENTE |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 6,93 |  |  | Nota 2 |  |  |  |  |
| CNPJ / CPF / NIF |  |  |  | NFSe/infNFSe/DPS/ infDPS/toma/ |  |  | CNPJ / CPF / NIF |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 6,93 |  |  | nn.nnn.nnn/nnnn-nn / nnn.nnn.nnn-nn / nnn |  |  | 18 / 14 / 40 |  |  |
| TELEFONE |  |  |  | NFSe/infNFSe/DPS/ infDPS/toma/ |  |  | fone |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 6,93 |  |  |  |  |  | 20 |  |  |
| NOME / NOME EMPRESARIAL |  |  |  | NFSe/infNFSe/DPS/ infDPS/toma/ |  |  | xNome |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 6,93 |  |  |  | Preencher com reticências (...), |  | 80 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caso a descrição supere 77 |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caracteres. |  |  |  |  |
| MUNICÍPIO / SIGLA UF |  |  |  | NFSe/infNFSe/DPS/ infDPS/toma/end/e ndNac/ ou NFSe/infNFSe/DPS/ infDPS/toma/end/e ndExt/ |  |  | cMun ou xCidade |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 7,57 |  |  |  | Leiaute prevê a informação do |  | 37 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | código do município com 7 dígitos |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | da Tabela do IBGE. Utilizar a |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | descrição destes códigos. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Concatenar o nome do município |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | com a respectiva UF. Ex.: |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Município / UF. |  |  |  |  |
| CÓDIGO IBGE / CEP |  |  |  | NFSe/infNFSe/DPS/ infDPS/toma/end/e ndNac/ ou NFSe/infNFSe/DPS/ infDPS/toma/end/e ndExt/ |  |  | cMun + CEP ou cEndPost |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 7,57 |  |  | Concatenar os campos. Ex.: nnnnnnn / nn.nnn-nnn ou nnnnnnn / nnnnnnnnnnn (ext) |  |  | 21 |  |  |
| ENDEREÇO |  |  |  | NFSe/infNFSe/DPS/ infDPS/toma/end/ |  |  | xLgr, nro, xCpl, xBairro |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 7,57 |  |  |  | Concatenar todos os campos do |  | 80 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | endereço. Ex.: ccc, ccc, ccc, ccc. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Preencher com reticências (...), |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caso a descrição supere 77 |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caracteres. Nota 1 |  |  |  |  |
| E-MAIL |  |  |  | NFSe/infNFSe/DPS/ infDPS/toma/ |  |  | email |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 8,22 |  |  | Nota 1 |  |  | 80 |  |  |
|  | DESTINATÁRIO DA OPERAÇÃO |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 8,87 |  |  | Nota 2 e Nota 3 |  |  |  |  |
|  |  | CNPJ / CPF / NIF |  | NFSe/infNFSe/DPS/ infDPS/dest/ |  |  |  | CNPJ / |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 8,87 |  |  | nn.nnn.nnn/nnnn-nn / nnn.nnn.nnn-nn / nnn |  |  | 18 / 14 / 40 |  |  |
|  |  |  |  |  |  |  |  | CPF / |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | NIF |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | TELEFONE |  |  | NFSe/infNFSe/DPS/ |  | fone |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 8,87 |  |  |  |  |  | 20 |  |  |
|  |  |  |  |  | infDPS/dest/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | NOME / NOME EMPRESARIAL |  | NFSe/infNFSe/DPS/ infDPS/dest/ |  |  | xNome |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 9,52 |  |  |  | Preencher com reticências (...), |  | 80 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caso a descrição supere 77 |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caracteres. |  |  |  |  |
|  |  | MUNICÍPIO / SIGLA UF |  | NFSe/infNFSe/DPS/ infDPS/dest/end/en dNac/ ou NFSe/infNFSe/DPS/ infDPS/dest/end/en dExt/ |  |  | cMun ou xCidade |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 9,52 |  |  |  | Leiaute prevê a informação do |  | 37 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | código do município com 7 dígitos |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | da Tabela do IBGE. Utilizar a |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | descrição destes códigos. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Concatenar o nome do município |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | com a respectiva UF. Ex.: |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Município / UF. |  |  |  |  |
|  |  | CÓDIGO IBGE / CEP |  |  | NFSe/infNFSe/DPS/ |  | cMun + CEP ou cEndPost |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 9,52 |  |  | Concatenar os campos. Ex.: nnnnnnn / nn.nnn-nnn ou nnnnnnn / nnnnnnnnnnn (ext) |  |  | 21 |  |  |
|  |  |  |  |  | infDPS/dest/end/en |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | dNac/ ou |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | NFSe/infNFSe/DPS/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | infDPS/dest/end/en |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  | dExt/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | ENDEREÇO |  | NFSe/infNFSe/DPS/ infDPS/dest/end/ |  |  | xLgr, nro, xCpl, xBairro |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 10,16 |  |  |  | Concatenar todos os campos do |  | 80 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | endereço. Ex.: ccc, ccc, ccc, ccc. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Preencher com reticências (...), |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caso a descrição supere 77 |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caracteres. Nota 1 |  |  |  |  |
|  |  | E-MAIL |  |  | NFSe/infNFSe/DPS/ |  | email |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 10,16 |  |  | Nota 1 |  |  | 80 |  |  |
|  |  |  |  |  | infDPS/dest/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | INTERMEDIÁRIO DA OPERAÇÃO |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 10,82 |  |  | Nota 2 |  |  |  |  |
| CNPJ / CPF / NIF |  |  |  | NFSe/infNFSe/DPS/ infDPS/interm/ |  |  | CNPJ / CPF / NIF |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 10,82 |  |  | nn.nnn.nnn/nnnn-nn / nnn.nnn.nnn-nn / nnn |  |  | 18 / 14 / 40 |  |  |
| TELEFONE |  |  |  | NFSe/infNFSe/DPS/ infDPS/interm/ |  |  | fone |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 10,82 |  |  |  |  |  | 20 |  |  |
| NOME / NOME EMPRESARIAL |  |  |  | NFSe/infNFSe/DPS/ infDPS/interm/ |  |  | xNome |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 10,82 |  |  |  | Preencher com reticências (...), |  | 80 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caso a descrição supere 77 |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caracteres. |  |  |  |  |
| MUNICÍPIO / SIGLA UF |  |  |  | NFSe/infNFSe/DPS/ infDPS/interm/end/ endNac/ ou NFSe/infNFSe/DPS/ infDPS/interm/end/ endExt/ |  |  | cMun ou xCidade |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 11,46 |  |  | Leiaute prevê a informação do código do município com 7 dígitos da Tabela do IBGE. Utilizar a descrição destes códigos. Concatenar o nome do município |  |  | 37 |  |  |

32


<!-- página 33 -->

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | com a respectiva UF. Ex.: Município / UF. |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CÓDIGO IBGE / CEP |  |  |  | NFSe/infNFSe/DPS/ infDPS/interm/end/ endNac/ ou NFSe/infNFSe/DPS/ infDPS/interm/end/ endExt/ |  |  | cMun + CEP ou cEndPost |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 11,46 |  |  | Concatenar os campos. Ex.: nnnnnnn / nn.nnn-nnn ou nnnnnnn / nnnnnnnnnnn (ext) |  |  | 21 |  |  |
|  |  | ENDEREÇO |  | NFSe/infNFSe/DPS/ infDPS/interm/end/ |  |  | xLgr, nro, xCpl, xBairro |  |  | 0,63 |  |  | 10,19 |  |  | 0,30 |  |  | 11,46 |  |  |  | Concatenar todos os campos do |  | 80 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | endereço. Ex.: ccc, ccc, ccc, ccc. |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Preencher com reticências (...), |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caso a descrição supere 77 |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | caracteres. Nota 1 |  |  |  |  |
|  |  | E-MAIL |  |  | NFSe/infNFSe/DPS/ |  | email |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 12,11 |  |  | Nota 1 |  |  | 80 |  |  |
|  |  |  |  |  | infDPS/interm/ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | OPERAÇÃO / FORNECIMENTO |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 12,75 |  |  |  |  |  |  |  |
| CÓDIGO DE TRIBUTAÇÃO NACIONAL |  |  |  | NFSe/infNFSe/DPS/ infDPS/serv/cServ/ |  |  | cTribNac |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 12,75 |  |  | nn.nn.nn |  |  | 14 |  |  |
| CÓDIGO DA NBS |  |  |  | NFSe/infNFSe/DPS/ infDPS/serv/cServ/ |  |  | cNBS |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 12,75 |  |  | n.nnnn.nn.nn |  |  | 9 |  |  |
| LOCAL DA PRESTAÇÃO / SIGLA UF / PAÍS |  |  |  | NFSe/infNFSe/ + NFSe/infNFSe/DPS/ infDPS/serv/locPres t/ |  |  | xLocPres tacao + cPaisPres tacao |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 12,75 |  |  | Concatenar o nome do município, a respectiva UF da Tabela do IBGE e o nome do País. Ex.: Município / UF / País. Com relação ao país, utilizar o código de 2 dígitos, conforme a Tabela de Países ISO. Ex.: BR |  |  | 42 |  |  |
| DESCRIÇÃO DO CÓDIGO DE TRIBUTAÇÃO NACIONAL |  |  |  | NFSe/infNFSe/DPS/ infDPS/serv/cServ/ |  |  | xTribNac |  |  | 0,38 |  |  | 10,19 |  |  | 0,30 |  |  | 13,40 |  |  | Utilizar reticências (...), caso a descrição supere 77 caracteres. Obs.: Não há título (label) deste campo no DANFSe |  |  | 80 |  |  |
| DESCRIÇÃO DA NBS |  |  |  | NFSe/infNFSe/ |  |  | xNBS |  |  | 0,38 |  |  | 10,19 |  |  | 10,51 |  |  | 13,40 |  |  | Utilizar reticências (...), caso a descrição supere 77 caracteres. Obs.: Não há título (label) deste campo no DANFSe |  |  | 80 |  |  |
| CÓDIGO DA ATIVIDADE DO SIMPLES NACIONAL |  |  |  | NFSe/infNFSe/DPS/ infDPS/serv/cServ/ |  |  | cAtvSN |  |  | 0,63 |  |  | 20,40 |  |  | 0,30 |  |  | 13,80 |  |  | Leiaute prevê 9 opções, que são indicadas pelos números 07 a 14 e 99. Utilizar a descrição destas opções. Utilizar reticências (...), caso a descrição supere 167 caracteres. Nota 7 |  |  | 170 |  |  |
| DESCRIÇÃO DA OPERAÇÃO |  |  |  | NFSe/infNFSe/DPS/ infDPS/serv/cServ/ |  |  | xDescSer v |  |  | 0,63 |  |  | 20,40 |  |  | 0,30 |  |  | 14,46 |  |  |  | Utilizar reticências (...), caso a |  | 1300 |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | descrição supere 1297 caracteres. |  |  |  |  |
|  | IMÓVEIS OBJETO DA OPERAÇÃO |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 15,10 |  |  | Nota 7 |  |  |  |  |
| CÓDIGO IBGE / MUNICÍPIO / SIGLA UF |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/imo vel/ |  |  | cMun |  |  | 0,63 |  |  | 10,19 |  |  | 5,41 |  |  | 15,10 |  |  | Concatenar o código do município (nnnnnnn), o nome do município e a respectiva UF da Tabela do IBGE. Ex.: 1234567 / Município / UF. Nota 7 |  |  | 46 |  |  |
| DATA DE VENCIMENTO ORIGINAL |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/imo vel/gLocacao/ |  |  | dVencOri g |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 15,10 |  |  | DD/MM/AAAA Nota 7 |  |  | 10 |  |  |
| PERCENTUAL DE COPROPRIEDADE |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/imo vel/gLocacao/ |  |  | pCopropr iedade |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 15,10 |  |  | nnn,nn% Nota 7 |  |  | 1-3V2 |  |  |
| VALOR TOTAL DA OPERAÇÃO COM BEM IMÓVEL |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/imo vel/gLocacao/ |  |  | vTotOper |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 15,75 |  |  | Nota 7 |  |  | 1-15V2 |  |  |
| VALOR TOTAL DO DESCONTO INCONDICIONADO |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/imo vel/gLocacao/ |  |  | vDescInc ondTot |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 15,75 |  |  | Nota 7 |  |  | 1-15V2 |  |  |
| VALOR TOTAL DO DESCONTO CONDICIONADO |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/imo vel/gLocacao/ |  |  | vDescCo ndTot |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 15,75 |  |  | Nota 7 |  |  | 1-15V2 |  |  |
| CIB(S) / ENDEREÇO(S) |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/imo vel/gUnidImob/ ou NFSe/infNFSe/DPS/ infDPS/IBSCBS/imo vel/gUnidImob/end / |  |  | cCIB ou xLgr, nro, xCpl, xBairro, CEP |  |  | 0,63 |  |  | 15,28 |  |  | 0,30 |  |  | 15,75 |  |  | Concatenar todos os campos do endereço. Ex.: ccc, ccc, ccc, ccc, "CEP" nn.nnn-nnn. Preencher com reticências (...), caso a descrição supere 77 caracteres. Nota 5 e Nota 7 |  |  | 80 |  |  |
| INSCRIÇÃO(ÕES) IMOBILIÁRIA(S) |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/imo vel/gUnidImob/ |  |  | inscImob Fisc |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 16,40 |  |  | Nota 5 e Nota 7 |  |  | 40 |  |  |
|  | BENS MÓVEIS OBJETO DA OPERAÇÃO |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 20,40 |  |  | 0,30 |  |  | 17,05 |  |  | Nota 7 |  |  |  |  |
| CÓDIGO NCM DO(S) BEM(NS) MÓVEL(IS) |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/ben sMoveis/ |  |  | cNCMBe mMovel |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 17,69 |  |  | nnnn.nn.nn Nota 6 e Nota 7 |  |  | 8 |  |  |
| DESCRIÇÃO DO(S) BEM(NS) MÓVEL(IS) |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/ben sMoveis/ |  |  | xNCMBe mMovel |  |  | 0,63 |  |  | 10,19 |  |  | 5,41 |  |  | 17,69 |  |  | Utilizar reticências (...), caso a descrição supere 77 caracteres. Nota 6 e Nota 7 |  |  | 80 |  |  |

33


<!-- página 34 -->

| QUANTIDADE DO(S) BEM(NS) MÓVEL(IS) |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/ben sMoveis/ |  |  | qtdNCMB emMovel |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 17,69 |  |  | Nota 6 e Nota 7 |  |  | 3 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OPERAÇÕES DE CONDOMÍNIOS |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 15,28 |  |  | 0,30 |  |  | 18,34 |  |  | Nota 7 |  |  |  |  |  |
| DATA DE VENCIMENTO ORIGINAL |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/con dominios/ |  |  | dVencOri g |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 18,34 |  |  | DD/MM/AAAA Nota 7 |  |  | 8 |  |  |
| TIPO(S) DE COBRANÇA |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/con dominios/gCobranc a/ |  |  | tpCobran ca |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 18,99 |  |  | Nota 5 e Nota 7 |  |  | 40 |  |  |
| DESCRIÇÃO DO(S) TIPO(S) DE COBRANÇA |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/con dominios/gCobranc a/ |  |  | xTpCobr anca |  |  | 0,63 |  |  | 10,19 |  |  | 5,41 |  |  | 18,99 |  |  | Utilizar reticências (...), caso a descrição supere 77 caracteres. Nota 5 e Nota 7 |  |  | 80 |  |  |
| VALOR DA(S) COBRANÇA(S) |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/con dominios/gCobranc a/ |  |  | vCobranc a |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 18,99 |  |  | Nota 5 e Nota 7 |  |  | 1-15V2 |  |  |
| TIPO(S) DE DESCONTO |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/con dominios/gDescont o/ |  |  | tpDescon to |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 19,64 |  |  | Nota 5 e Nota 7 |  |  | 40 |  |  |
| DESCRIÇÃO DO(S) TIPO(S) DE DESCONTO |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/con dominios/gDescont o/ |  |  | xTpDesc onto |  |  | 0,63 |  |  | 10,19 |  |  | 5,41 |  |  | 19,64 |  |  | Utilizar reticências (...), caso a descrição supere 77 caracteres. Nota 5 e Nota 7 |  |  | 80 |  |  |
| VALOR DO(S) DESCONTO(S) |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/con dominios/gDescont o/ |  |  | vDescont o |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 19,64 |  |  | Nota 5 e Nota 7 |  |  | 1-15V2 |  |  |
|  | TRIBUTAÇÃO FEDERAL (EXCETO CBS) |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 20,28 |  |  |  |  |  |  |  |
| IRRF |  |  |  | NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/ |  |  | vRetIRRF |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 20,28 |  |  |  |  |  | 1-15V2 |  |  |
| CONTRIBUIÇÃO PREVIDENCIÁRIA - RETIDA |  |  |  | NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/ |  |  | vRetCP |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 20,28 |  |  |  |  |  | 1-15V2 |  |  |
| CONTRIBUIÇÕES SOCIAIS - RETIDAS |  |  |  | NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/ ou NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/ + NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/piscofins/ + NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/piscofins/ |  |  | vRetCSL L ou vRetCSL L + vPis + vCofins |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 20,28 |  |  | Quando tpRetPisCofins = 1 (PIS/COFINS Retido), este campo retornará o somatório dos valores informados nos campos vRetCSLL ,vPis e vCofins. Nos demais casos, o campo retornará o valor informado em vRetCSLL. |  |  | 1-15V2 |  |  |
| PIS - DÉBITO APURAÇÃO PRÓPRIA |  |  |  | NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/piscofins/ |  |  | vPis |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 20,94 |  |  | Quando tpRetPisCofins = 1 (PIS/COFINS Retido), este campo retornará 0,00 (zero). Nos demais casos, o campo retornará o valor informado em vPis. Nota 8 |  |  | 1-15V2 |  |  |
| COFINS - DÉBITO APURAÇÃO PRÓPRIA |  |  |  | NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/piscofins/ |  |  | vCofins |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 20,94 |  |  | Quando tpRetPisCofins = 1 (PIS/COFINS Retido), este campo retornará 0,00 (zero). Nos demais casos, o campo retornará o valor informado em vPis. Nota 8 |  |  | 1-15V2 |  |  |
| DESCRIÇÃO CONTRIB. SOCIAIS - RETIDAS |  |  |  | NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/piscofins/ |  |  | tpRetPis Cofins |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 20,94 |  |  | Leiaute prevê 10 opções, que são indicadas pelos números 1 a 9. Utilizar a descrição destas opções. Ex.: PIS/COFINS/CSLL Não Retido. Nota 8 |  |  | 35 |  |  |
|  | TRIBUTAÇÃO IBS / CBS |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 21,58 |  |  |  |  |  |  |  |
| CST / CCLASSTRIB |  |  |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/val ores/trib/ |  |  | CST + cClassTri b |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 21,58 |  |  | nnn / nnnnnn |  |  | 12 |  |  |
|  |  | INDICADOR DE OPERAÇÃO / CÓDIGO IBGE INCIDÊNCIA / MUNICÍPIO INCIDÊNCIA / SIGLA UF |  | NFSe/infNFSe/DPS/ infDPS/IBSCBS/ + NFSe/infNFSe/IBSC BS/ + NFSe/infNFSe/IBSC BS/ |  |  | cIndOp + cLocalida deIncid + xLocalida deIncid + |  |  | 0,63 |  |  | 10,19 |  |  | 10,51 |  |  | 21,58 |  |  | Concatenar todos os campos: nnnnnn / nnnnnnn / ccc / CC. Concatenar o nome do município com a respectiva UF da Tabela do IBGE. Ex.: Município / UF. |  |  | 56 |  |  |

34


<!-- página 35 -->

| AJUSTES DA BASE DE CÁLCULO |  |  |  | NFSe/infNFSe/DPS/ infDPS/valores/vDe scCondIncond/ + NFSe/infNFSe/IBSC BS/valores/ + NFSe/infNFSe/IB SCBS/valores/ + NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/piscofins/ + NFSe/infNFSe/DPS/ infDPS/valores/trib/ tribFed/piscofins/ + NFSe/infNFSe/D PS/infDPS/valor es/vAjusteBC/ |  |  | vDescInc ond + vCalcAju steBCIBS CBS + vCalcAj usteBCL ocImov eis + vPIS + vCOFINS + (vAjuste BCIBSC BSComE xt) |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 22,22 |  |  | Somatório de todos estes campos. O resultado do somatório dos componentes deste campo poderá ser positivo ou negativo, em decorrência da inclusão da tag "vAjusteBCIBSCBSComExt". No entanto, independentemente de o valor apurado ser positivo ou negativo, deverá ser apresentado no DANFSe sem a respectiva indicação do sinal algébrico. |  |  | 1-15V2 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BASE DE CÁLCULO APÓS AJUSTES |  |  |  | NFSe/infNFSe/IBSC BS/valores/ |  |  | vBC |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 22,22 |  |  |  |  |  | 1-15V2 |  |  |
|  |  | RED. ALÍQUOTA IBS / RED. ALÍQUOTA CBS |  | NFSe/infNFSe/IBSC BS/valores/uf/ + NFSe/infNFSe/IBSC BS/valores/mun/ + NFSe/infNFSe/IBSC BS/valores/fed/ |  |  | pRedAliq UF + pRedAliq Mun + pRedAliq CBS |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 22,22 |  |  | % / % / % |  |  | 1-2V2 / 1-2V2 / 1-2V2 |  |  |
|  |  | ALÍQUOTA - IBS UF / IBS MUN |  | NFSe/infNFSe/IBSC BS/valores/uf/ + NFSe/infNFSe/IBSC BS/valores/mun/ |  |  | pIBSUF + pIBSMun |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 22,22 |  |  | % / % |  |  | 1-2V2 / 1-2V2 |  |  |
| ALÍQ. EFETIVA MUNICIPAL - IBS |  |  |  | NFSe/infNFSe/IBSC BS/valores/mun/ |  |  | pAliqEfet Mun |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 22,87 |  |  |  |  |  | 1-2V2 |  |  |
| VALOR APURADO MUNICIPAL - IBS |  |  |  | NFSe/infNFSe/IBSC BS/totCIBS/gIBS/g IBSMunTot/ |  |  | vIBSMun |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 22,87 |  |  |  |  |  | 1-15V2 |  |  |
| ALÍQ. EFETIVA ESTADUAL - IBS |  |  |  | NFSe/infNFSe/IBSC BS/valores/uf/ |  |  | pAliqEfet UF |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 22,87 |  |  |  |  |  | 1-2V2 |  |  |
| VALOR APURADO ESTADUAL - IBS |  |  |  | NFSe/infNFSe/IBSC BS/totCIBS/gIBS/g IBSUFTot/ |  |  | vIBSUF |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 22,87 |  |  |  |  |  | 1-15V2 |  |  |
| VALOR TOTAL APURADO - IBS |  |  |  | NFSe/infNFSe/IBSC BS/totCIBS/gIBS/ |  |  | vIBSTot |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 23,52 |  |  |  |  |  | 1-15V2 |  |  |
| ALÍQUOTA - CBS |  |  |  | NFSe/infNFSe/IBSC BS/valores/fed/ |  |  | pCBS |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 23,52 |  |  |  |  |  | 1-2V2 |  |  |
| ALÍQUOTA EFETIVA - CBS |  |  |  | NFSe/infNFSe/IBSC BS/valores/fed/ |  |  | pAliqEfet CBS |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 23,52 |  |  |  |  |  | 1-2V2 |  |  |
| VALOR TOTAL APURADO - CBS |  |  |  | NFSe/infNFSe/IBSC BS/totCIBS/gCBS/ |  |  | vCBS |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 23,52 |  |  |  |  |  | 1-15V2 |  |  |
|  | SIMPLES NACIONAL |  |  |  |  |  |  |  |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 24,17 |  |  | Nota 4 |  |  |  |  |
| RECEITA BRUTA NO SIMPLES NACIONAL |  |  |  | NFSe/infNFSe/IBSC BS/valores/ |  |  | vReceita BrutaSN |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 24,17 |  |  | Nota 4 |  |  | 1-15V2 |  |  |
| ALÍQ. TOTAL DO IBS NO SIMPLES NACIONAL |  |  |  | NFSe/infNFSe/IBSC BS/totCIBS/gTribS N/ |  |  | pIBSSN |  |  | 0,63 |  |  | 5,09 |  |  | 0,30 |  |  | 24,82 |  |  | Nota 4 e Nota 7 |  |  | 1-2V2 |  |  |
| VALOR APURADO DO IBS NO SIMPLES NACIONAL |  |  |  | NFSe/infNFSe/IBSC BS/totCIBS/gTribS N/ |  |  | vIBSSN |  |  | 0,63 |  |  | 5,09 |  |  | 5,41 |  |  | 24,82 |  |  | Nota 4 e Nota 7 |  |  | 1-15V2 |  |  |
| ALÍQ. DA CBS NO SIMPLES NACIONAL |  |  |  | NFSe/infNFSe/IBSC BS/totCIBS/gTribS N/ |  |  | pCBSSN |  |  | 0,63 |  |  | 5,09 |  |  | 10,51 |  |  | 24,82 |  |  | Nota 4 e Nota 7 |  |  | 1-2V2 |  |  |
| VALOR APURADO DA CBS NO SIMPLES NACIONAL |  |  |  | NFSe/infNFSe/IBSC BS/totCIBS/gTribS N/ |  |  | vCBSSN |  |  | 0,63 |  |  | 5,09 |  |  | 15,62 |  |  | 24,82 |  |  | Nota 4 e Nota 7 |  |  | 1-15V2 |  |  |
|  | VALOR TOTAL DA NFS-E |  |  |  |  |  |  |  |  |  | 0,67 |  |  | 5,09 |  |  | 0,30 |  |  | 25,47 |  |  |  |  |  |  |  |
| VALOR DA OPER. / FORNECIMENTO |  |  |  | NFSe/infNFSe/DPS/ infDPS/valores/vSe rvPrest/ |  |  | vServ |  |  | 0,67 |  |  | 5,09 |  |  | 5,41 |  |  | 25,47 |  |  |  |  |  | 1-15V2 |  |  |
| DESCONTO INCONDICIONADO |  |  |  | NFSe/infNFSe/DPS/ infDPS/valores/vDe scCondIncond/ |  |  | vDescInc ond |  |  | 0,67 |  |  | 5,09 |  |  | 10,51 |  |  | 25,47 |  |  |  |  |  | 1-15V2 |  |  |
| DESCONTO CONDICIONADO |  |  |  | NFSe/infNFSe/DPS/ infDPS/valores/vDe scCondIncond/ |  |  | vDescCo nd |  |  | 0,67 |  |  | 5,09 |  |  | 15,62 |  |  | 25,47 |  |  |  |  |  | 1-15V2 |  |  |
| TOTAL DAS RETENÇÕES FEDERAIS |  |  |  | NFSe/infNFSe/valor es/ |  |  | vTotalRe t |  |  | 0,67 |  |  | 5,09 |  |  | 0,30 |  |  | 26,15 |  |  |  |  |  | 1-15V2 |  |  |
| VALOR LÍQUIDO DA NFS-e |  |  |  | NFSe/infNFSe/valor es/ |  |  | vLiq |  |  | 0,67 |  |  | 5,09 |  |  | 5,41 |  |  | 26,15 |  |  |  |  |  | 1-15V2 |  |  |
| TOTAL DO IBS/CBS |  |  |  | NFSe/infNFSe/IBSC BS/totCIBS/gIBS/ + NFSe/infNFSe/IBSC BS/totCIBS/gCBS/ |  |  | vIBSTot + vCBS |  |  | 0,67 |  |  | 5,09 |  |  | 10,51 |  |  | 26,15 |  |  |  |  |  |  |  |  |
| VALOR LÍQUIDO DA NFS-E + IBS/CBS |  |  |  | NFSe/infNFSe/IBSC BS/totCIBS/ |  |  | vTotNF |  |  | 0,67 |  |  | 5,09 |  |  | 15,62 |  |  | 26,15 |  |  |  |  |  | 1-15V2 |  |  |
|  | INFORMAÇÕES COMPLEMENTARES |  |  |  |  |  |  |  |  |  | 0,39 |  |  | 20,40 |  |  | 0,30 |  |  | 26,84 |  |  |  |  |  |  |  |

35


<!-- página 36 -->

União de todos os campos de informações complementares.

NFSe/infNFSe/DPS/ infDPS/serv/infoCo mpl/ + NFSe/infNFSe/DPS/ infDPS/subst + NFSe/infNFSe/DPS/ infDPS/serv/infoCo mpl/ + NFSe/infNFSe/DPS/ infDPS/serv/infoCo mpl/ + NFSe/infNFSe/DPS/ infDPS/serv/infoCo mpl/ + NFSe/infNFSe/DPS/ infDPS/serv/infoCo mpl/gItemPed/ + NFSe/infNFSe/DPS/ infDPS/valores/trib/ totTrib/vTotTrib/ ou NFSe/infNFSe/DPS/ infDPS/valores/trib/ totTrib/pTotTrib/ ou NFSe/infNFSe/DPS/ infDPS/valores/trib/ totTrib/

xInfCom

As informações devem ser descritas e dispostas na seguinte

p + chSubstd

ordem: Inf. Cont.:; NFS-e Subst.: (Nota 9); Doc. Ref.:; Doc. Tec.:; Núm. Ped.:; Item

a + docRef + idDocTec

Ped.:;

+ xPed + xItemPe

Obrigatoriamente, deve-se constar a informação de Totais

d +

Aproximados dos Tributos

(Nota 10).

vTotTribF

INFORMAÇÕES COMPLEMENTARES

ed, vTotTrib

0,39 20,40 0,30 27,25

As informações devem ser

2000

separadas por pipes ( | ).

Est e vTotTrib

Todos os campos de informações complementares,

Mun ou pTotTrib

se preenchidos, devem ser exibidos por completo, salvo o

Fed, pTotTrib

campo "xInfCom", que deve ser abreviado priorizando os

Est e pTotTrib

demais.

Mun ou pTotTrib

Utilizar reticências (...), caso a descrição supere 1997 caracteres, sem prejuízo à linha de “Totais

SN

Aproximados dos Tributos”,

que é fixa.

|  | CANHOTO |  |  |  |  |  |  |  |  | 0,67 |  |  | 20,40 |  |  | 0,30 |  |  | 28,14 |  |  | Nota 11 |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DATA CIENTIFICAÇÃO |  |  |  |  |  |  |  |  | 0,67 |  |  | 5,09 |  |  | 0,30 |  |  |  | 28,14 |  |  |  |  |  |  |  |
| IDENTIFICAÇÃO E ASSINATURA |  |  |  |  |  |  |  |  | 0,67 |  |  | 5,09 |  |  | 5,41 |  |  |  | 28,14 |  |  |  |  |  |  |  |
| Nº NFS-E / CHAVE NFS-E |  |  | NFSe/infNFSe/ |  |  |  | nNFSe + |  | 0,67 |  |  | 10,19 |  |  | 10,51 |  |  | 28,14 |  |  | Informar o id da NFS-e sem o prefixo "NFS". Ex.: nnn / nnn |  |  | 66 |  |  |
|  |  |  |  |  |  |  | id |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

36


<!-- página 37 -->

Notas:

1. Esta linha poderá ser suprimida, ainda que existam dados dos respectivos campos no

arquivo XML;

2. Caso não sejam informados dados de tomador/adquirente, destinatário e/ou intermediário

da operação, informar, nos respectivos blocos, apenas: "TOMADOR/ADQUIRENTE DA

OPERAÇÃO NÃO IDENTIFICADO NA NFS-e", "DESTINATÁRIO DA OPERAÇÃO NÃO

IDENTIFICADO NA NFS-e" e/ou "INTERMEDIÁRIO DA OPERAÇÃO NÃO

IDENTIFICADO NA NFS-e", respectivamente. A altura mínima do bloco é de 0,32cm e a largura

mínima é de 20,40cm. As coordenadas (X/Y) dos blocos devem ser ajustadas conforme as

informações preenchidas na NFS-e;

3. Caso o destinatário da operação seja o próprio tomador/adquirente, informar, no bloco do

destinatário da operação, apenas: “O DESTINATÁRIO É O PRÓPRIO

TOMADOR/ADQUIRENTE DA OPERAÇÃO”. A altura mínima do bloco é de 0,32cm e a

largura mínima é de 20,40cm. As coordenadas (X/Y) dos blocos devem ser ajustadas conforme

as informações preenchidas na NFS-e;

4. Caso o Prestador/Fornecedor não seja optante pelo regime do Simples Nacional, este bloco

poderá ser suprimido, conforme disposto no item 2.3.3;

5. O campo permite a inclusão de até 5 (cinco) registros, devendo cada registro ser apresentado

em uma linha distinta. Caso existam mais de 5 (cinco) registros, deverão ser exibidos apenas os

cinco primeiros e, na linha imediatamente subsequente, a indicação "(...)", sinalizando a existência

de informações adicionais;

6. O campo permite a inclusão de até 10 (dez) registros, devendo cada registro ser apresentado

em uma linha distinta. Caso existam mais de 10 (dez) registros, deverão ser exibidos apenas os

dez primeiros e, na linha imediatamente subsequente, a indicação "(...)", sinalizando a existência

de informações adicionais;

7. Esta linha poderá ser suprimida caso não existam dados em todos os campos da mesma

linha no arquivo XML;

8. Esta linha será impressa para as NFS-e emitidas com data de competência até o final do

ano-calendário de 2026;

9. Em caso de substituição da NFS-e, deve-se informar, no campo de informações

complementares, a chave de acesso da NFS-e substituída, conforme campo “chSubstda”, do

leiaute da DPS/NFS-e. Esta informação deverá ser disposta da seguinte forma: NFS-e Subst.: +

chave de acesso da NFS-e substituída;

37


<!-- página 38 -->

10. Deve-se constar, obrigatoriamente, a informação de totais aproximados de tributos, que

pode ser preenchida com valores monetários ou percentuais, disposta da seguinte forma: "Totais

Aproximados dos Tributos cfe. Lei nº 12.741/2012: Federais: R$ ou % ; Estaduais: R$ ou % ;

Municipais: R$ ou %"; ou “Alíquota no Simples Nacional: %”;

11. Bloco opcional;

12. Os campos sem informações no XML devem ser preenchidos com um traço (-).

3.4.1.1 Exemplos

Observar, no que couber, os exemplos dispostos no item 2.4.5.1 dessa Nota Técnica.

Exemplos específicos para o DANFSe Especial:

Nota 5:

a) Bloco “Imóveis Objeto da Operação”

<!-- figura 1f2bc993a4b1 -->

> **[Figura, página 38, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe, bloco Imóveis objeto da operação (preenchido)
>
> Título `IMÓVEIS OBJETO DA OPERAÇÃO`.
> - `Código IBGE / Município / Sigla UF`: 3304557 / Rio de Janeiro / RJ; `Data de Vencimento Original`: 06/11/2026.
> - `Percentual de Copropriedade`: 100,00%; `Valor Total da Operação com Bem Imóvel`: R$ 1.000,00; `Valor Total do Desconto Incondicionado`: R$ 100,00; `Valor Total do Desconto Condicionado`: -.
>
> | CIB(s) / Endereço(s) | Inscrição(ões) Imobliária(s) |
> |---|---|
> | 12345678 | 583920174618502937461850293746 |
> | 90123456 | - |
> | Avenida Erasmo Braga, 11-A, Centro, CEP 12.345-578 | 917405826391740582639174058263 |
> | Avenida Erasmo Braga, 11-B, Centro, CEP 12.345-578 | 240896531742089653174208965317 |
> | Avenida Erasmo Braga, 11-C, Centro, CEP 12.345-578 | 768154920376815492037681549203 |
> | (...) | (...) |

b) Bloco “Imóveis Objeto da Operação” c/c “Operações de Condomínios”

<!-- figura 9a42ada79d61 -->

> **[Figura, página 38, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe, blocos Imóveis e Operações de Condomínios (preenchidos)
>
> `IMÓVEIS OBJETO DA OPERAÇÃO`: `Código IBGE / Município / Sigla UF` 3304557 / Rio de Janeiro / RJ; `Data de Vencimento Original` -.
>
> | CIB(s) / Endereço(s) | Inscrição(ões) Imobliária(s) |
> |---|---|
> | 12345678 | 583920174618502937461850293746 |
> | 90123456 | - |
> | Avenida Erasmo Braga, 11-A, Centro, CEP 12.345-578 | 917405826391740582639174058263 |
> | Avenida Erasmo Braga, 11-B, Centro, CEP 12.345-578 | 240896531742089653174208965317 |
> | Avenida Erasmo Braga, 11-C, Centro, CEP 12.345-578 | 768154920376815492037681549203 |
> | (...) | (...) |
>
> `OPERAÇÕES DE CONDOMÍNIOS`: `Data de Vencimento` 10/11/2026.
>
> | Tipo(s) de Cobrança | Descrição do(s) Tipo(s) de Cobrança | Valor da(s) Cobrança(s) |
> |---|---|---|
> | Condomínio Ordinário | - | R$ 1.000,00 |
> | Condomínio Privativo | - | R$ 1.000,00 |
> | Impostos e Taxas | - | R$ 1.000,00 |
> | Fundo de Reserva | - | R$ 1.000,00 |
> | Outra Cobrança | Exemplo de Outra Cobrança | R$ 1.000,00 |
> | (...) | (...) | (...) |
>
> | Tipo(s) de Desconto | Descrição do(s) Tipo(s) de Desconto | Valor do(s) Desconto(s) |
> |---|---|---|
> | Desconto Incondicionado | Exemplo de Desconto Incondicionado 1 | R$ 100,00 |
> | Desconto Incondicionado | Exemplo de Desconto Incondicionado 2 | R$ 100,00 |
> | Desconto Incondicionado | Exemplo de Desconto Incondicionado 3 | R$ 100,00 |
> | Desconto Condicionado | Exemplo de Desconto Condicionado 1 | R$ 100,00 |
> | Desconto Condicionado | Exemplo de Desconto Condicionado 2 | R$ 100,00 |
> | (...) | (...) | (...) |

Obs.: Nesse exemplo, a linha com as informações de percentual de copropriedade e

valores da operação foi suprimida, uma vez que, para operações de condomínios

(“cTribNac” 99.05), os campos relacionados ao grupo “gLocacao” não são preenchidos

na DPS.

38


<!-- página 39 -->

Nota 6:

<!-- figura 9104b222fcd4 -->

> **[Figura, página 39, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe, bloco Bens Móveis objeto da operação (preenchido)
>
> Título `BENS MÓVEIS OBJETO DA OPERAÇÃO`.
>
> | Código NCM do(s) Bem(ns) Móvel(is) | Descrição do(s) Bem(ns) Móvel(is) | Quantidade do(s) Bem(ns) Móvel(is) |
> |---|---|---|
> | 8471.30.00 | Plataforma móvel para apoio logístico temporário, fabricante x, modelo y, cap... | 5 |
> | 8517.62.00 | Descrição 2 | 10 |
> | 8459.70.00 | Descrição 3 | 15 |
> | 8472.90.10 | Descrição 4 | 20 |
> | 8471.41.90 | Descrição 5 | 25 |
> | 8479.89.99 | Descrição 6 | 30 |
> | 8423.82.10 | Descrição 7 | 35 |
> | 8471.60.00 | Descrição 8 | 40 |
> | 8471.80.00 | Descrição 9 | 45 |
> | 8479.82.00 | Descrição 10 | 50 |
> | (...) | (...) | (...) |

3.5 Outros

As especificações para o DANFSe Especial quanto ao cancelamento da NFS-e, substituição

da NFS-e e as limitações da impressora observarão o disposto no item 2.5 dessa nota técnica.

CARLOS EDUARDO BURKLE Auditor Fiscal de Tributos – Londrina/PR Secretário-Executivo da Secretaria-Executiva do Comitê Gestor da Nota Fiscal de Serviço

Eletrônica de Padrão Nacional (SE/CGNFS-e)

39


<!-- página 40 -->

Anexo I – Modelo de DANFSe Padrão

<!-- figura ea22b96127ea -->

> **[Figura, página 40, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe v2.1 completo (leiaute em branco)
>
> Página em retrato com moldura; blocos separados por filetes; grade de quatro colunas; títulos de bloco em negrito sobre fundo cinza na 1ª coluna.
>
> **Cabeçalho:** logotipo NFSe \| "DANFSe v2.1 / Documento Auxiliar da NFS-e" \| "Município: Cccc Cccc cc Cccccccccc Ccccccccc - CC", "Ambiente Gerador:", "Tipo de Ambiente:".
>
> **Identificação** (QR Code à direita com "A autenticidade desta NFS-e pode ser verificada pela leitura deste código QR ou pela consulta da chave de acesso no portal nacional da NFS-e"):
> - CHAVE DE ACESSO DA NFS-e
> - NÚMERO DA NFS-e \| COMPETÊNCIA DA NFS-e \| DATA E HORA DA EMISSÃO DA NFS-e
> - NÚMERO DA DPS \| SÉRIE DA DPS \| DATA E HORA DA EMISSÃO DA DPS
> - EMITENTE DA NFS-e \| SITUAÇÃO DA NFS-e \| FINALIDADE
>
> **PRESTADOR / FORNECEDOR:** CNPJ / CPF / NIF \| Indicador Municipal (Inscrição) \| Telefone; Nome / Nome Empresarial \| Município / Sigla UF \| Código IBGE / CEP; *Endereço \| E-mail; Simples Nacional na Data de Competência \| Regime de Apuração Tributária pelo SN \| Reg. Apur. Tributária pelo SN para IBS/CBS.
>
> **TOMADOR / ADQUIRENTE:** CNPJ / CPF / NIF \| Indicador Municipal (Inscrição) \| Telefone; Nome / Nome Empresarial \| Município / Sigla UF \| Código IBGE / CEP; *Endereço \| E-mail.
>
> **DESTINATÁRIO DA OPERAÇÃO:** CNPJ / CPF / NIF \| Telefone; Nome / Nome Empresarial \| Município / Sigla UF \| Código IBGE / CEP; *Endereço \| E-mail.
>
> **INTERMEDIÁRIO DA OPERAÇÃO:** CNPJ / CPF / NIF \| Indicador Municipal (Inscrição) \| Telefone; Nome / Nome Empresarial \| Município / Sigla UF \| Código IBGE / CEP; *Endereço \| E-mail.
>
> **SERVIÇO PRESTADO:** Código de Tributação Nacional / Municipal \| Código da NBS \| Local da Prestação / Sigla UF / País; em cinza: "Descrição do Código de Tributação Nacional / Municipal: SE xTribMun <> "" ENTAO Descrição Municipal SENAO Descrição Nacional"; **Código da Atividade do Simples Nacional; Descrição do Serviço.
>
> **TRIBUTAÇÃO MUNICIPAL (ISSQN):**
> - Tipo de Tributação do ISSQN \| Município / Sigla UF / País de Incidência do ISSQN
> - **Regime Especial de Tributação do ISSQN \| Tipo de Imunidade do ISSQN \| Suspensão da Exigibilidade do ISSQN \| Número Processo Suspensão
> - **Benefício Municipal \| Cálculo do BM \| Total de Ajustes (Deduções/Reduções) R$ \| Desconto Incondicionado
> - BC ISSQN R$ \| Alíquota Aplicada % \| Retenção do ISSQN \| ISSQN Apurado R$
>
> **TRIBUTAÇÃO FEDERAL (EXCETO CBS):** IRRF R$ \| Contribuição Previdenciária - Retida R$ \| Contribuições Sociais – Retidas R$; ***PIS - Débito Apuração Própria R$ \| COFINS - Débito Apuração Própria R$ \| Descrição Contrib. Sociais – Retidas.
>
> **TRIBUTAÇÃO IBS / CBS:**
> - CST / cClassTrib \| Indicador de Operação / Código IBGE Incidência / Município Incidência / Sigla UF
> - Ajustes da Base de Cálculo R$ \| Base de Cálculo Após Ajustes R$ \| Red. Alíquota IBS / Red. Alíquota CBS (% / % / %) \| Alíquota – IBS UF / IBS Mun (% / %)
> - Alíq. Efetiva Municipal – IBS % \| Valor Apurado Municipal – IBS R$ \| Alíq. Efetiva Estadual – IBS % \| Valor Apurado Estadual – IBS R$
> - Valor Total Apurado – IBS R$ \| Alíquota - CBS % \| Alíquota Efetiva – CBS % \| Valor Total Apurado – CBS R$
>
> **SIMPLES NACIONAL:** Receita Bruta no Simples Nacional R$; **Alíq. Total do IBS no Simples Nacional % \| Valor Apurado do IBS no Simples Nacional R$ \| Alíq. da CBS no Simples Nacional % \| Valor Apurado da CBS no Simples Nacional R$.
>
> **VALOR TOTAL DA NFS-e:** VALOR DA OPERAÇÃO / SERVIÇO R$ \| Desconto Incondicionado R$ \| Desconto Condicionado R$; Total das Retenções (ISSQN / Federais) R$ \| VALOR LÍQUIDO DA NFS-e R$ \| Total do IBS/CBS R$ \| VALOR LÍQUIDO DA NFS-e + IBS/CBS R$ (destacado em cinza).
>
> **INFORMAÇÕES COMPLEMENTARES:**
> - Imóvel (Dados do bloco do Imóvel);
> - Obra (Dados do bloco Obra);
> - Evento (Dados do bloco do Evento);
> - Informações complementares do contribuinte (Dados do bloco InfoCompl);
> - Informações específicas para dados adicionais do município quando emitido pelo município com base em leiaute próprio;
> - Totais Aproximados dos Tributos cfe. Lei nº12.741/2012: Federais: R$ ou %; Estaduais: R$ ou %; Municipais: R$ ou %; **ou** "Alíquota no Simples Nacional:"
>
> **Rodapé** (quadro de três células): ****DATA CIENTIFICAÇÃO \| IDENTIFICAÇÃO E ASSINATURA \| Nº NFS-e / CHAVE NFS-e (nnnnnnnnnnnnn / nnnn..., só "n").

OBS: Não imprimir os asteriscos. Eles são somente indicadores das notas abaixo.

* Esta linha poderá ser suprimida, ainda que existam dados dos respectivos campos no arquivo

XML.

40


<!-- página 41 -->

** Esta linha poderá ser suprimida caso não existam dados em todos os campos da mesma

linha no arquivo XML

*** Esta linha será impressa para as NFS-e emitidas com data de competência até o final do

ano-calendário de 2026.

**** Bloco de Canhoto. Opcional.

41


<!-- página 42 -->

Anexo II – Modelo de DANFSe Especial

<!-- figura 3359610f1d4c -->

> **[Figura, página 42, descrita em texto a partir da imagem]**
>
> Modelo: DANFSe Especial v1.0 completo, operação não sujeita ao ISSQN
>
> Página em retrato com moldura, grade de quatro colunas.
>
> **Cabeçalho:** logotipo NFSe \| "DANFSe Especial – v1.0 / Documento Auxiliar da NFS-e" \| "Operação Não Sujeita ao ISSQN", "Tipo de Ambiente:".
>
> **Identificação** (QR Code à direita com o texto de autenticidade: "A autenticidade desta NFS-e pode ser verificada pela leitura deste código QR ou pela consulta da chave de acesso no portal nacional da NFS-e"):
> - CHAVE DE ACESSO DA NFS-e
> - NÚMERO DA NFS-e \| COMPETÊNCIA DA NFS-e \| DATA E HORA DA EMISSÃO DA NFS-e
> - NÚMERO DA DPS \| SÉRIE DA DPS \| DATA E HORA DA EMISSÃO DA DPS
> - EMITENTE DA NFS-e \| SITUAÇÃO DA NFS-e \| FINALIDADE
>
> **FORNECEDOR:** CNPJ / CPF / NIF \| Telefone; Nome / Nome Empresarial \| Município / Sigla UF \| Código IBGE / CEP; *Endereço \| E-mail; Simples Nacional na Data de Competência \| Regime de Apuração Tributária pelo SN \| Reg. Apur. Tributária pelo SN para IBS/CBS.
>
> **ADQUIRENTE**, **DESTINATÁRIO DA OPERAÇÃO** e **INTERMEDIÁRIO DA OPERAÇÃO** (cada um): CNPJ / CPF / NIF \| Telefone; Nome / Nome Empresarial \| Município / Sigla UF \| Código IBGE / CEP; *Endereço \| E-mail.
>
> **OPERAÇÃO / FORNECIMENTO:** Código de Tributação Nacional \| Código da NBS \| Local da Operação / Sigla UF / País; em cinza: "Descrição do Código de Tributação Nacional" e "Descrição da NBS"; **Código da Atividade do Simples Nacional; Descrição da Operação.
>
> **\*\*IMÓVEIS OBJETO DA OPERAÇÃO:** Código IBGE / Município / Sigla UF \| Data de Vencimento Original; **Percentual de Copropriedade % \| Valor Total da Operação com Bem Imóvel R$ \| Valor Total do Desconto Incondicionado R$ \| Valor Total do Desconto Condicionado R$; **CIB(s) / Endereço(s) \| Inscrição(ões) Imobiliária(s).
>
> **\*\*BENS MÓVEIS OBJETO DA OPERAÇÃO:** **Código NCM do(s) Bem(ns) Móvel(is) \| Descrição do(s) Bem(ns) Móvel(is) \| Quantidade do(s) Bem(ns) Móvel(is).
>
> **\*\*OPERAÇÕES DE CONDOMÍNIOS:** Data de Vencimento Original; **Tipo(s) de Cobrança \| Descrição do(s) Tipo(s) de Cobrança \| Valor da(s) Cobrança(s); **Tipo(s) de Desconto \| Descrição do(s) Tipo(s) de Desconto \| Valor do(s) Desconto(s).
>
> **TRIBUTAÇÃO FEDERAL (EXCETO CBS):** IRRF R$ \| Contribuição Previdenciária - Retida R$ \| Contribuições Sociais – Retidas R$; ***PIS - Débito Apuração Própria R$ \| COFINS - Débito Apuração Própria R$ \| Descrição Contrib. Sociais – Retidas.
>
> **TRIBUTAÇÃO IBS / CBS:**
> - CST / cClassTrib \| Indicador de Operação / Código IBGE Incidência / Município Incidência / Sigla UF
> - Ajustes da Base de Cálculo R$ \| Base de Cálculo Após Ajustes R$ \| Red. alíquota IBS / Red. alíquota CBS % \| Alíquota – IBS UF / IBS Mun %
> - Alíq. Efetiva Municipal – IBS % \| Valor Apurado Municipal – IBS R$ \| Alíq. Efetiva Estadual – IBS % \| Valor Apurado Estadual – IBS R$
> - Valor Total Apurado – IBS R$ \| Alíquota - CBS % \| Alíquota Efetiva – CBS % \| Valor Total Apurado – CBS R$
>
> **\*\*SIMPLES NACIONAL:** Receita Bruta no Simples Nacional R$; **Alíq. Total do IBS no Simples Nacional % \| Valor Apurado do IBS no Simples Nacional R$ \| Alíq. da CBS no Simples Nacional % \| Valor Apurado da CBS no Simples Nacional R$.
>
> **VALOR TOTAL DA NFS-e:** VALOR DA OPER. / FORNECIMENTO R$ \| Desconto Incondicionado R$ \| Desconto Condicionado R$; Total das Retenções Federais R$ \| VALOR LÍQUIDO DA NFS-e R$ \| Total do IBS/CBS R$ \| VALOR LÍQUIDO DA NFS-e + IBS/CBS R$.
>
> **INFORMAÇÕES COMPLEMENTARES:** Informações complementares do contribuinte (Dados do bloco InfoCompl); Totais Aproximados dos Tributos cfe. Lei nº12.741/2012: "Federais: R$ ou %; Estaduais: R$ ou %; Municipais: R$ ou %"; **ou** "Alíquota no Simples Nacional:".
>
> **Rodapé:** DATA CIENTIFICAÇÃO \| IDENTIFICAÇÃO E ASSINATURA \| Nº NFS-e / CHAVE NFS-e (só "n").

OBS: Não imprimir os asteriscos. Eles são somente indicadores das notas abaixo.

* Esta linha poderá ser suprimida, ainda que existam dados dos respectivos campos no arquivo

XML.

42


<!-- página 43 -->

** Esta linha poderá ser suprimida caso não existam dados em todos os campos da mesma

linha no arquivo XML

*** Esta linha será impressa para as NFS-e emitidas com data de competência até o final do

ano-calendário de 2026.

**** Bloco de Canhoto. Opcional.

43
