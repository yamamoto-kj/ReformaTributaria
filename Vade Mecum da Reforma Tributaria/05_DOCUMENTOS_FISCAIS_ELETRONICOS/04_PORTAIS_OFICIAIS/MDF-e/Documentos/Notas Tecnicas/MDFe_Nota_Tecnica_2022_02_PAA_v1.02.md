# MDFe_Nota_Tecnica_2022_02_PAA_v1.02

> Conversão automática do PDF original `MDFe_Nota_Tecnica_2022_02_PAA_v1.02.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.


<!-- página 1 -->

Projeto Manifesto Eletrônico de Documentos Fiscais  Nota Técnica 2022.002

Versão 1.02 – abril 2026


<!-- página 2 -->

Projeto Manifesto de Documentos Fiscais Eletrônicos NT 2022.002 PAA

Sumário

Histórico de Alterações / Cronograma .................................................................................................. 3

1 Provedor de Assinatura e Autorização .......................................................................................... 4

2 Geração de XML com envio ao Ambiente de Autorização ............................................................. 4

3 Padrão de Certificado Digital para Assinatura Avançada ............................................................... 4

1. Chave Privada RSA (PrivateKey): .............................................................................................. 5

2. Chave Pública RSA (PublicKey): ............................................................................................... 5

4 Assinatura RSA e Geração do DFe pelo PAA ............................................................................... 5

5 Credenciamento de contribuintes .................................................................................................. 6

6 Série de emissão dos documentos. ............................................................................................... 6

7 Estrutura das informações do PAA no XML dos DFe .................................................................... 6

8 Fluxo simplificado de funcionamento do PAA ................................................................................ 7

9 Regras de Validação ..................................................................................................................... 8

Validações da Assinatura Digital do DFe .......................................................................................... 8

Validações do MDFe ......................................................................................................................... 8

Validações do Registro de Eventos (parte geral) .............................................................................. 8

Validações do PAA (Sempre que informado infPAA em MDFe e Evento) ......................................... 8

2


<!-- página 3 -->

Projeto Manifesto de Documentos Fiscais Eletrônicos NT 2022.002 PAA

Histórico de Alterações / Cronograma

Implantação

Versão Histórico de atualizações Implantação Homologação

Produção

|  | 1.01 |  |  |  Consolidação das Regras de Validação relacionadas ao PAA |  |  | 07/2026 |  |  | 08/2026 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

3


<!-- página 4 -->

Projeto Manifesto de Documentos Fiscais Eletrônicos NT 2022.002 PAA

1 Provedor de Assinatura e Autorização

O contribuinte emitente de Documento Fiscal Eletrônico poderá utilizar os serviços de um Provedor de

Assinatura e Autorização de Documentos Fiscais Eletrônicos - PAA com a finalidade de realizar

comunicações com os sistemas de autorização de uso de documentos fiscais eletrônicos providos pelas

administrações tributárias, em nome do contribuinte.

O ambiente de autorização das Administrações Tributárias através do Portal Nacional dos Documentos

Fiscais Eletrônicos irá permitir a vinculação entre contribuintes que se enquadrarem nesse perfil

(devidamente identificados na plataforma gov.br do governo federal) com Provedores de Assinatura e

Autorização previamente homologados pela Coordenação do ENCAT.

O contribuinte deverá utilizar ferramenta de emissão de documento fiscal fornecida pelo PAA,

preferencialmente na internet e com identificação do usuário.

2 Geração de XML com envio ao Ambiente de Autorização

O PAA receberá o pedido de emissão no formato que seu software estiver construído e providenciará

a geração do XML do documento fiscal eletrônico preenchendo o grupo infPAA. Neste grupo será

alimentada a tag SignaturaValue assinando o atributo Id do DFe com a chave criptográfica no padrão

RSA fornecida pela administração tributária. O DFe também deverá receber a assinatura digital

qualificada com certificado ICP-Brasil do PAA.

O PAA deverá transmitir o XML do DFe para o ambiente de autorização onde será submetido a todas

as regras de validação estabelecidas no MOC. O documento poderá ser autorizado ou rejeitado,

devendo o PAA guardar o protocolo de autorização e atuar nos casos em que houver rejeição.

3 Padrão de Certificado Digital para Assinatura Avançada

O certificado digital utilizado para assinatura avançada das mensagens seguirá padrão RSA (com par

de chaves) gerados pela Plataforma de Emissão Simplificada para o usuário contribuinte que efetuar

seu credenciamento e vinculação com o Provedor de Assinatura e Autorização no portal da SEFAZ

Virtual RS identificando-se pelo usuário e senha da plataforma gov.br.

O PAA poderá obter o par de chaves pública e privada do seu usuário de forma automatizada

acessando o serviço DFeDistPAA descrito no Manual de Orientações do PAA (MOPAA).

4


<!-- página 5 -->

Projeto Manifesto de Documentos Fiscais Eletrônicos NT 2022.002 PAA

Os certificados seguirão a especificação OpenSSL e serão gerados de forma única para a relação de

cada PAA com o contribuinte vinculado no portal. A especificação produz um par de chaves (pública e

privada) no formato PEM RSA 1024 bits.

As chaves são transformadas na estrutura RSA para assinatura digital XML com a seguinte definição:

1. Chave Privada RSA (PrivateKey):  # Campo Ele Pai Tipo Ocor. Descrição/Observação

|  | # |  |  | Campo |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocor. |  |  | Descrição/Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Priv01 RSAKeyValue G Raiz - 1-1 Chave Privada RSA |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Priv02 Modulus E Priv01 Base64 1-1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Priv03 Exponent E Priv01 C 1-1 Informar “AQAB” |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Priv04 P E Priv01 Base64 1-1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Priv05 Q E Priv01 Base64 1-1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Priv06 DP E Priv01 Base64 1-1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Priv07 DQ E Priv01 Base64 1-1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Priv08 InverseQ E Priv01 Base64 1-1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Priv09 D E Priv01 Base64 1-1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

2. Chave Pública RSA (PublicKey):  # Campo Ele Pai Tipo Ocor. Descrição/Observação

|  | # |  |  | Campo |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocor. |  |  | Descrição/Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Pub01 RSAKeyValue G Raiz - 1-1 Chave Pública RSA |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Pub02 Modulus E Pub01 Base64 1-1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Pub03 Exponent E Pub01 C 1-1 Informar “AQAB” |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

4 Assinatura RSA e Geração do DFe pelo PAA

A empresa emitente usuária do serviço de Provedor de Assinatura e Autorização deverá solicitar o

vínculo a um Provedor homologado no portal da SEFAZ Virtual RS, o resultado dessa solicitação

entregará um par de chaves RSA (chave pública e chave privada) para o emitente.

Com a chave privada, a aplicação do PAA deverá assinar o conteúdo do atributo Id do MDFe / Evento

(convertido para array de bytes) com padrão de assinatura assimétrica RSA SHA1 originando um

SignatureValue no formato base64.

A chave pública deverá ser informada no grupo RSAKeyValue no padrão XML Signature para chaves RSA. Passos a executar:

| Responsável | Descrição |
| --- | --- |
| Emitente | Responsável pela empresa deverá acessar o portal DFe da SVRS com seu CPF (login plataforma gov.br) |
| Emitente | Solicitar o vínculo com o Provedor de Assinatura e Autorização disponibilizado pelo portal. |
| PAA | Obter via WS o par de chaves RSA (chave privada e chave pública) do Emitente |
| Emitente | Emitir seus documentos fiscais no software fornecido pelo PAA |
| PAA | Gerar o arquivo XML do DFe a partir das informações comerciais fornecida pelo Emitente no SW disponibilizado |
| PAA | Assinar o conteúdo da tag Id do DFe com a chave RSA (SHA1 base64) |
| PAA | Informar a chave pública no padrão XML Signature no grupo RSAKeyValue |
| PAA | Assinar o DFe com certificado X509 padrão ICP-Brasil do PAA |
| PAA | Transmitir o DFe para o serviço de autorização da SVRS |
| PAA | Tratar o retorno do serviço de autorização e fornecer o feedback para o emitente |

A qualquer tempo o Emitente poderá solicitar o término do vínculo e utilização do PAA acessando o

portal da SVRS. A administração tributária e o PAA também poderão comandar o encerramento do

vínculo.

5


<!-- página 6 -->

Projeto Manifesto de Documentos Fiscais Eletrônicos NT 2022.002 PAA

5 Credenciamento de contribuintes

Para o credenciamento, o portal do PAA irá consultar o cadastro de emissores de DFe para validar se

existe alguma restrição e se o contribuinte está habilitado para emissão de documentos fiscais.

Se o contribuinte não estiver habilitado, o portal do PAA irá direcionar o contribuinte para que este faça

o credenciamento na sua UF de origem. Se houver alguma restrição, o contribuinte será informado que

há restrição de emissão na sua UF de origem. Após a habilitação para emissão de DFe, estará

disponível a utilização de PAA para este emitente.

Até o final de 2026, ou assim que operacional e tempestivamente disponíveis, serão utilizadas na

solução do PAA, as informações cadastrais disponibilizadas pelo ambiente nacional de dados previsto

no Art. 59 da LC 214/2025.

6 Série de emissão dos documentos.

Visando viabilizar a utilização de software emissor próprio e a emissão via PAA ou até mais de um PAA

pelo contribuinte, é necessário fazer o controle da utilização da série do documento a fim de evitar

duplicidade de documentos com mesma série e número.

Desta maneira, ao estabelecer o vínculo do PAA, o portal da SVRS irá atribuir àquele vínculo uma série

específica que será utilizada pelo PAA para emitir os documentos daquele contribuinte.

A faixa de séries destinadas ao uso da emissão pelo PAA por emitentes Transportadores Autônomos

de Carga (TAC identificado por CPF) está designada entre 970 e 979 e série com faixa entre 980 e 989

para MEI (identificado por CNPJ), lembrando que cada série permitirá a emissão de até 999.999.999

documentos fiscais eletrônicos.

7 Estrutura das informações do PAA no XML dos DFe

|  | Grupo/Elemento |  |  |  | Pai | Descrição | Elem | Tipo | Ocorr | Tam. | Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| infPAA | nfPAA |  |  |  | infMDFe | Grupo de Informação do Provedor de | G |  | 0 - 1 |  |  |
|  |  |  |  |  |  | Assinatura e Autorização |  |  |  |  |  |
|  |  | CNPJPAA |  |  | infPAA | CNPJ do Provedor de Assinatura e Autorização | E | C | 1 - 1 | 14 |  |
| PAASignature |  | PAASignature |  |  | infPAA | Assinatura RSA do Emitente para DFe gerados | G |  | 1 - 1 |  |  |
|  |  |  |  |  |  | por PAA |  |  |  |  |  |
| SignatureValue |  |  | SignatureValue |  | PAASignature | Assinatura digital padrão RSA | E | C | 1 - 1 |  | Converter o atributo Id |
|  |  |  |  |  |  |  |  |  |  |  | do DFe para array de |
|  |  |  |  |  |  |  |  |  |  |  | bytes e assinar com a |
|  |  |  |  |  |  |  |  |  |  |  | chave privada do RSA |
|  |  |  |  |  |  |  |  |  |  |  | com algoritmo SHA1 |
|  |  |  |  |  |  |  |  |  |  |  | gerando um valor no |
|  |  |  |  |  |  |  |  |  |  |  | formato base64. |
| RSAKeyValue |  |  |  |  | PAASignature | Chave Pública no padrão XML RSA Key | G |  | 1 - 1 |  |  |
|  |  |  |  | Modulus | RSAKeyValue |  | E | C | 1 - 1 |  |  |
|  |  |  |  | Exponent | RSAKeyValue |  | E | C | 1 - 1 |  |  |

RSAKeyValue PAASignature Chave Pública no padrão XML RSA Key G 1 - 1 Modulus RSAKeyValue E C 1 - 1 Exponent RSAKeyValue E C 1 - 1

6


<!-- página 7 -->

Projeto Manifesto de Documentos Fiscais Eletrônicos NT 2022.002 PAA

Esquema gráfico do leiaute contemplando o PAA.

Esquema gráfico do leiaute do evento contemplando o PAA.

8 Fluxo simplificado de funcionamento do PAA

7


<!-- página 8 -->

Projeto Manifesto de Documentos Fiscais Eletrônicos NT 2022.002 PAA

9 Regras de Validação

| # | Regra de Validação | Aplic. | cStat | Efeito | Mensagem |
| --- | --- | --- | --- | --- | --- |
| F03 Se Certificado conter CNPJ do emitente: Obrig. 213 Rej. Rejeição: CNPJ-Base do Emitente difere do CNPJ-Base do Emitente difere do CNPJ-Base do CNPJ-Base do Certificado Digital Certificado Digital Exceção: Se a forma de emissão do MDFe for Regime Especial da Nota Fiscal Fácil, o CNPJ de assinatura será o e-CNPJ da SVRS para o serviço de recepção ou para os eventos do emitente (por exemplo: Cancelamento e encerramento) Exceção 2: Se o MDFe / Evento possuir indicação de uso do Provedor de Assinatura e Autorização (grupo: infPAA) esta regra não será aplicada. |  |  |  |  |  |

Validações do MDFe Regra de Validação Aplic. cStat Efeito Mensagem

| Regra de Validação | Aplic. | cStat | Efeito | Mensagem |
| --- | --- | --- | --- | --- |
| Se o grupo de informações do Provedor de Assinatura e Obrig. 910 Rej. Rejeição: processo de emissão incompatível com PAA Autorização estiver informado (grupo: infPAA), o Processo de emissão (tag:ide/procEmi) deve ser 4 - emissão de MDFe por Provedor de Assinatura e Autorização – PAA |  |  |  |  |
| Se o grupo de informações do Provedor de Assinatura e Obrig. 911 Rej. Rejeição: processo de emissão inválido para o MDFe Autorização NÃO estiver informado (grupo: infPAA), o Processo de emissão (tag:ide/procEmi) deve ser DIFERENTE de 4- emissão de MDFe por Provedor de Assinatura e Autorização – PAA |  |  |  |  |
| Se o grupo de informações do Provedor de Assinatura e Obrig. 912 Rej. Rejeição: Emissão por PAA com série inválida Autorização e estiver informado (grupo: infPAA): A série de emissão do MDFe deverá estar na faixa 970-979 para emitente CPF ou 980-989 para emitente CNPJ; atribuída ao vínculo entre o PAA e o emitente do MDFe |  |  |  |  |
| IE Emitente deve ser informada (zeros ou nulo) Obrig. 229 Rej. Rejeição: IE do emitente não informada Exceção: A IE não será informada se a forma de emissão (tpEmis) do MDFe for Regime Especial da Nota Fiscal Fácil (3) Exceção 2: Se MDFe gerado por PAA (grupo: infPAA) com procEmi =4, a IE do Emitente é opcional (MEI não inscrito na UF ou TAC Pessoa Física) |  |  |  |  |

Validações do Registro de Eventos (parte geral) Regra de Validação Aplic. cStat Efeito Mensagem

| Regra de Validação | Aplic. | cStat | Efeito | Mensagem |
| --- | --- | --- | --- | --- |
| O Processo de emissão do MDFe relacionado ao evento Obrig. 910 Rej. Rejeição: processo de emissão incompatível com PAA deve ser 4- emissão de MDFe por Provedor de Assinatura e Autorização – PAA |  |  |  |  |
| Se o grupo de informações do Provedor de Assinatura e Obrig. 912 Rej. Rejeição: Emissão por PAA com série inválida Autorização estiver informado (grupo: infPAA): A série de emissão do MDFe deverá estar na faixa 970-979 para emitente CPF ou 980-989 para emitente CNPJ; atribuída ao vínculo entre o PAA e o emitente do MDFe |  |  |  |  |

Validações do PAA (Sempre que informado infPAA em MDFe e Evento)

| # |  | Regra de Validação |  |  | Aplic. |  |  | cStat |  |  | Efeito |  |  | Mensagem |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PAA01 Se o grupo de informações do Provedor de Assinatura e Obrig. 914 Rej. Rejeição: CNPJ do PAA inválido Autorização estiver informado (grupo: infPAA), o CNPJ do PAA dever ser válido (zeros, DV) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| PAA02 Se o grupo de informações do Provedor de Assinatura e Obrig 915 Rej. Rejeição: Provedor de Assinatura e Autorização estiver informado (grupo: infPAA): Autorização não existe na base da SEFAZ Verificar se o CNPJ do PAA (tag: CNPJPAA) existe na relação de Provedores de Autorização e Assinatura homologados pelo ENCAT |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

8


<!-- página 9 -->

Projeto Manifesto de Documentos Fiscais Eletrônicos NT 2022.002 PAA

Obrig. 916 Rej. Rejeição: Emitente não associado ao PAA

PAA03 Se o grupo de informações do Provedor de Assinatura e Autorização estiver informado (grupo: infPAA): Verificar se o Emitente (tag: CNPJ/CPF grupo emit) possui vínculo com o PAA (tag: CNPJPAA)  Observação: no serviço de recepção de MDFe o vínculo deve estar em situação ativo, para o caso de evento, essa condição não será exigida

Obrig. 917 Rej. Rejeição: Emissão por PAA deve ser assinada pelo CNPJ do Provedor de Assinatura

PAA04 Se o grupo de informações do Provedor de Assinatura e Autorização estiver informado (grupo: infPAA): O CNPJ-base do certificado de assinatura DEVE ser igual ao CNPJ-base do PAA

Obrig. 959 Rej. Rejeição: Assinatura RSA inválida

PAA05 Se o grupo de informações do Provedor de Assinatura e Autorização estiver informado (grupo: infPAA):  Validar assinatura RSA (tag:SignatureValue) com a chave pública do emitente (grupo: RSAKeyValue)

9
