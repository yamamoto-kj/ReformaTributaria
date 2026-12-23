# manual_de_integracao_contribuinte_versao_110-2006-01-26

> Conversão automática do PDF original `manual_de_integracao_contribuinte_versao_110-2006-01-26.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.


<!-- página 1 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Projeto Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Padrões Técnicos de Comunicação

Versão 1.1.0 Janeiro 2006

Documento Homologado pelos Estados de BA, GO, MA, SC, SP e RS e pelas

empresas do projeto piloto em 26/01/2006

Pág. 1 / 64


<!-- página 2 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Controle de Versões

|  | Versão |  |  | Data |  |
| --- | --- | --- | --- | --- | --- |

0.1.0 16/12/2005 – SC 1.0.0 06/01/2006 – SP 1.0.1 11/01/2006 – GO 1.0.2 19/01/2006 – SP 1.1.0 26/01/2006 – SP Índice 1. Introdução......................................................................................................................3 2. Considerações Iniciais ...................................................................................................3 2.1 Objetivos do Projeto ...............................................................................................3 2.2 Conceito da NF-e ...................................................................................................3 2.3 Descrição Simplificada do Modelo Operacional......................................................3 3. Arquitetura de Comunicação com Contribuinte ..............................................................4 3.1 Modelo Conceitual..................................................................................................4 3.2 Padrões Técnicos...................................................................................................5 3.2.1 Padrão de Comunicação ................................................................................5 3.2.2 Padrão de Certificado Digital ..........................................................................6 3.2.3 Padrão de Assinatura Digital ..........................................................................6 3.2.4 Validação de Assinatura Digital pela Secretaria de Fazenda Estadual ...........8 3.2.5 Resumo dos Padrões Técnicos ......................................................................8 3.3 Modelo operacional ................................................................................................9 3.3.1 Serviços síncronos ....................................................................................... 10 3.3.2 Serviços assíncronos.................................................................................... 10 3.3.3 Filas e Mensagens........................................................................................ 11 4. Web Services............................................................................................................... 12 4.1 Web Service - NfeRecepcao ................................................................................ 13 4.2 Web Service - NfeRetRecepcao........................................................................... 18 4.3 Web Service - NfeCancelamento.......................................................................... 21 4.4 Web Service - NfeInutilizacao............................................................................... 24 4.5 Web Service - NfeConsulta .................................................................................. 27 4.6 Web Service - NfeStatusServico .......................................................................... 29 4.7 Tabela de códigos e descrições de mensagens ................................................... 31 4.8 Padrão de nomes para os arquivos...................................................................... 32 4.9 Tratamento de caracteres especiais no texto de XML .......................................... 33 5. Código de Barra Bidimensional.................................................................................... 33 6. DANFE......................................................................................................................... 33 7. Contingência................................................................................................................ 34 8. Ambiente de Homologação / Produção........................................................................ 34 9. Relação das Empresas Integrantes do Piloto............................................................... 34 10. Anexo I..................................................................................................................... 36 11. Anexo II.................................................................................................................... 48 12. Anexo III................................................................................................................... 51 13. Anexo IV .................................................................................................................. 54 13.1 Web Service: NfeRecepcao.................................................................................. 54 13.2 Web Service: NfeRetRecepcao ............................................................................ 55 13.3 Web Service: NfeCancelamento........................................................................... 56 13.4 Web Service: NfeIutilizacao.................................................................................. 57 13.5 Web Service: NfeConsulta.................................................................................... 58 13.6 Web Service: NfeStatusServico............................................................................ 59 14. Anexo V ................................................................................................................... 60

Pág. 2 / 64


<!-- página 3 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

1. Introdução Este documento tem por objetivo a definição das especificações e critérios técnicos necessários para a integração entre os Portais das Secretarias de Fazendas dos Estados da Bahia, Goiás, Maranhão, Rio Grande do Sul, Santa Catarina e São Paulo e os sistemas de informações utilizados pelas 20 empresas integrantes da fase piloto de implantação do Projeto da Nota Fiscal Eletrônica (NF-e). Em vista da complexidade do projeto, esclarecemos aos usuários deste manual (equipes fiscal e de TI das empresas integrantes do piloto), que a legislação aprovada, conceitos e especificações contidas neste manual podem sofrer ajustes que venham a ser demandados a partir do aprofundamento das discussões e experiências adquiridas durante a fase de implantação do piloto.

2. Considerações Iniciais O Projeto Nota Fiscal Eletrônica (NF-e) está sendo desenvolvido, de forma integrada, pelas Secretarias de Fazenda dos Estados e Receita Federal, a partir da assinatura do Protocolo ENAT 03/2005 (27/08/2005), que atribui ao Encontro Nacional de Coordenadores e Administradores Tributários Estaduais (ENCAT) a coordenação e a responsabilidade pelo desenvolvimento e implantação do Projeto NF-e. Para harmonizar a legislação sobre a NF-e, foi celebrado o Ajuste SINIEF 07/05, pelos Estados, Distrito Federal e Ministério da Fazenda, juntamente com a legislação complementar contida no Ato COTEPE 72/05, de 22/12/2005. Ressaltamos que este manual poderá conter eventuais divergências com a legislação citada, em conseqüência da evolução do projeto piloto, a qual será atualizada após a fase final de implantação do piloto.

2.1 Objetivos do Projeto O Projeto NF-e tem como objetivo a implantação de um modelo nacional de documento fiscal eletrônico que venha substituir a sistemática atual de emissão do documento fiscal em papel, modelos 1 e 1A, com validade jurídica garantida pela assinatura digital do remetente, simplificando as obrigações acessórias dos contribuintes e permitindo, ao mesmo tempo, o acompanhamento em tempo real das operações comerciais pelo Fisco.

2.2 Conceito da NF-e Podemos conceituar a Nota Fiscal Eletrônica (NF-e) como sendo um documento de existência exclusivamente digital, emitido e armazenado eletronicamente, com o intuito de documentar uma operação de circulação de mercadorias ou prestação de serviços, cuja validade jurídica é garantida pela assinatura digital do emitente e a Autorização de Uso fornecida pela administração tributária do domicílio do contribuinte.

2.3 Descrição Simplificada do Modelo Operacional De maneira simplificada, a empresa emissora de NF-e gerará um arquivo eletrônico contendo as informações fiscais da operação comercial, o qual deverá ser assinado

Pág. 3 / 64


<!-- página 4 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

digitalmente, de maneira a garantir a integridade dos dados e a autoria do emissor. Este arquivo eletrônico, que corresponderá à Nota Fiscal Eletrônica (NF-e), será então transmitido, pela Internet, para a Secretaria de Fazenda Estadual de jurisdição do contribuinte emitente, que fará uma pré-validação do arquivo e devolverá uma Autorização de Uso, sem o qual não poderá haver o trânsito da mercadoria. Após o recebimento da NF-e, a Secretaria de Fazenda Estadual disponibilizará consulta, através Internet, para o destinatário e outros legítimos interessados, que detenham a chave de acesso do documento eletrônico. Este mesmo arquivo da NF-e será ainda transmitido, pela Secretaria de Fazenda Estadual, para a Receita Federal, que será repositório nacional de todas as NF-e emitidas e, no caso de uma operação interestadual, para a Secretaria de Fazenda Estadual de destino da operação. Para acobertar o trânsito da mercadoria será impressa uma representação gráfica simplificada da Nota Fiscal Eletrônica, intitulado DANFE (Documento Auxiliar da Nota Fiscal Eletrônica), em papel comum, e única via, que conterá impressa, em destaque, a chave de acesso para consulta da NF-e na Internet e um código de barras bi-dimensional que facilitará a captura e a confirmação de informações da NF-e pelos Postos Fiscais. O DANFE não é uma nota fiscal, nem a substitui, servindo apenas como instrumento auxiliar para consulta da NF-e, pois contém a chave de acesso da NF-e, que permite ao detentor desse documento confirmar a efetiva existência da NF-e, através do site da Secretaria de Fazenda Estadual na Internet. Apesar disto, no primeiro momento de implantação do projeto, o contribuinte destinatário, não emissor de NF-e, poderá escriturar este documento, sendo que sua validade ficará vinculada à efetiva existência da NF-e nos arquivos das administrações tributárias envolvidas no processo.

3. Arquitetura de Comunicação com Contribuinte

3.1 Modelo Conceitual Os Portais das Secretarias de Fazenda Estaduais irão disponibilizar os seguintes serviços:

a) Recepção de NF-e;

1) Recepção de Lote; 2) Consulta Processamento de Lote; b) Cancelamento de NF-e; c) Inutilização de numeração de NF-e; d) Consulta da situação atual da NF-e; e) Consulta do status do serviço. Para cada serviço oferecido existirá um Web Service específico. O fluxo de comunicação é sempre iniciado pelo aplicativo do contribuinte através do envio de uma mensagem ao Web Service com a solicitação do serviço desejado. O Web Service sempre devolve uma mensagem de resposta confirmando o recebimento da solicitação de serviço ao aplicativo do contribuinte na mesma conexão.

Pág. 4 / 64


<!-- página 5 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A solicitação de serviço poderá ser atendida na mesma conexão ou ser armazenada em filas de processamento nos serviços mais críticos para um melhor aproveitamento dos recursos de comunicação e de processamento das Secretarias de Fazenda Estaduais. Os serviços podem ser síncronos ou assíncronos em função da forma de processamento da solicitação de serviços:

a) Serviços síncronos – o processamento da solicitação de serviço é concluído na

mesma conexão, com a devolução de uma mensagem com o resultado do processamento do serviço solicitado; b) Serviços assíncronos – o processamento da solicitação de serviço não é concluído

na mesma conexão, havendo a devolução de uma mensagem de resposta com um recibo que apenas confirma o recebimento da solicitação de serviço. O aplicativo do contribuinte deverá realizar uma nova conexão para consultar o resultado do processamento do serviço solicitado anteriormente. O diagrama a seguir ilustra o fluxo conceitual de comunicação entre o aplicativo do contribuinte e o Portal da Secretaria de Fazenda Estadual:

Arquitetura de Comunicação – Visão Conceitual

<!-- figura 9623dde05ec1 -->

> **[Figura, página 5, descrita em texto a partir da imagem]**
>
> Diagrama: Arquitetura de Comunicação (NF-e)
>
> - **Contribuinte** (contorno tracejado):
>   - Client NFe (ERP ou software específico)
>   - base de dados "Notas Fiscais"
>   - Aplicativo de Faturamento (ERP ou software específico)
> - **Fluxo de Comunicação** por `HTTPs`: seta larga do Contribuinte para a Secretaria de Fazenda Estadual.
> - **Secretaria de Fazenda Estadual** (contorno tracejado):
>   - Web Services, Serviços Síncronos (três pontos de entrada): seta dupla ("Transações") com a Aplicação NFE
>   - Web Services, Serviços Assíncronos (três pontos de entrada): ligados à Aplicação NFE por "Filas de Msgs", uma fila de ida (Serviços Assíncronos → fila → Aplicação NFE) e outra de volta (Aplicação NFE → fila → Serviços Assíncronos)
>   - Aplicação NFE, ligada por seta dupla à base de dados `NFEs`

Contribuinte Secretaria de Fazenda Estadual

Web Services Transações

| HTTPs |  |
| --- | --- |

Serviços Síncronos

Client NFe (ERP ou software específico)

Fluxo de Comunicação

Aplicação NFE

Serviços Assíncronos

Notas Fiscais

Filas de Msgs

Aplicativo de Faturamento (ERP ou software específico)

NFEs

3.2 Padrões Técnicos

3.2.1 Padrão de Comunicação A comunicação entre o contribuinte e a Secretaria de Fazenda Estadual será baseada em Web Services disponibilizados nos Portais das respectivas Secretarias de Fazenda da circunscrição do contribuinte. O meio físico de comunicação utilizado será a Internet, com o uso do protocolo SSL, que além de garantir um duto de comunicação seguro na Internet, permite a identificação do servidor e do cliente através de certificados digitais, eliminando a necessidade de identificação do usuário através de nome ou código de usuário e senha. O modelo de comunicação segue o padrão de Web Services definido pelo WS-I Basic Profile.

Pág. 5 / 64


<!-- página 6 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A troca de mensagens entre os Web Services do Portal da Secretaria de Fazenda Estadual e o aplicativo do contribuinte será realizada no padrão SOAP, com troca de mensagens XML no padrão Style/Enconding: Document/Literal. Segue abaixo um exemplo de uma mensagem dentro do SOAP:

&lt;?xml version='1.0' encoding='UTF-8'?&gt; &lt;SOAP-ENV:Envelope xmlns:SOAP-ENV="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema"&gt; &lt;SOAP-ENV:Body&gt; &lt;ns1:sendDocument xmlns:ns1="urn:processa-teste"&gt; &lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;TagPrincipal&gt; &lt;TagIntermediaria&gt; ... &lt;/ TagIntermediaria&gt; &lt;ds:Signature&gt; ... &lt;/ds:Signature&gt; &lt;/TagPrincipal&gt; &lt;/ns1:sendDocument&gt; &lt;/SOAP-ENV:Body&gt; &lt;/SOAP-ENV:Envelope&gt;

3.2.2 Padrão de Certificado Digital O certificado digital utilizado no Projeto Nota Fiscal eletrônica será emitido por Autoridade Certificadora credenciada pela Infra-estrutura de Chaves Públicas Brasileira – ICP-Brasil, tipo A1 ou A3, devendo conter o CNPJ do proprietário do certificado digital. Os certificados digitais serão exigidos em 2 (dois) momentos distintos para o projeto:

a) Assinatura de Mensagens: O certificado digital utilizado para essa função deverá

conter o CNPJ do estabelecimento emissor da NF-e. Por mensagens, entenda-se: o Pedido de Concessão de Autorização de Uso (Arquivo NF-e), o Pedido de Cancelamento de NF-e, o Pedido de Inutilização de Numeração de NF-e, o Pedido de Consulta de Status do Serviço (ver página 28) e demais arquivos XML que necessitem de assinatura. O certificado digital deverá ter o “uso da chave” previsto para a função de assinatura digital, respeitando a Política do Certificado. b) Autenticação (durante a transmissão das mensagens entre os servidores do

contribuinte e do Portal da Secretaria de Fazenda Estadual): O certificado digital utilizado para identificação do aplicativo do contribuinte deverá conter o CNPJ do responsável pela transmissão das mensagens, mas não necessita ser o mesmo CNPJ do estabelecimento emissor da NF-e. Não pode ser utilizado certificado de equipamento.

3.2.3 Padrão de Assinatura Digital As mensagens enviadas ao Portal da Secretaria de Fazenda Estadual são documentos eletrônicos elaborados no padrão XML e devem ser assinados digitalmente com um certificado digital que contenha o CNPJ do estabelecimento emissor da NF-e objeto do pedido.

Pág. 6 / 64


<!-- página 7 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Para garantir minimamente a integridade das informações prestadas e a correta formação dos arquivos XML, o contribuinte deverá submeter o arquivo da NF-e e as demais mensagens XML para validação pela linguagem de Schema do XML (XSD – XML Schema Definition), disponibilizada pela Secretaria de Fazenda Estadual antes de seu envio. Os elementos abaixo estão presentes dentro do Certificado do contribuinte tornando desnecessária a sua representação individualizada no arquivo XML. Portanto, o arquivo XML não deve conter os elementos:

&lt;X509SubjectName&gt; &lt;X509IssuerSerial&gt; &lt;X509IssuerName&gt; &lt;X509SerialNumber&gt; &lt;X509SKI&gt; Deve-se evitar o uso das TAGs abaixo, pois as informações serão obtidas a partir do Certificado do emitente:

&lt;KeyValue&gt; &lt;RSAKeyValue&gt; &lt;Modulus&gt; &lt;Exponent&gt; A assinatura do Contribuinte será feita na TAG &lt;infNFe&gt; identificada pelo atributo Id, cujo conteúdo deverá ser um identificador único (chave de acesso) para cada NF-e conforme leiaute descrito no Anexo I. Para as demais mensagens a serem assinadas, o processo é o mesmo (verificar leiaute da mensagem a ser assinada) mantendo sempre um identificador único para o atributo Id na TAG a ser assinada. Segue abaixo um exemplo:

&lt;NFe&gt; &lt;infNFe Id=”Identificador Único”&gt; ... &lt;/infNFe&gt; &lt;ds:Signature&gt; ... &lt;/ds:Signature&gt; &lt;/NFe&gt;

Para o processo de assinatura, o contribuinte não deve fornecer a Lista de Certificados Revogados, já que a mesma será montada e validada por cada Portal da Secretaria de Fazenda Estadual. Na geração do arquivo XML da NF-e não deverão ser incluídas as TAGs dos campos opcionais com valor nulo. Para efeito desta orientação, entende-se também como "valor nulo", o valor de "espaço" para campos alfanuméricos e "zeros" para campos numéricos. Para reduzir o tamanho final do arquivo XML da NF-e alguns cuidados de programação deverão ser assumidos:

• não incluir "zeros não significativos" para campos numéricos; • não incluir "espaços" no final de campos alfanuméricos; • não incluir comentários no arquivo XML; • não incluir anotação e documentação no arquivo XML (TAG annotation e TAG documentation); • não incluir caracteres de formatação no arquivo XML ("line-feed", "carriage return", "tab", caractere de "espaço" entre as TAGs).

Pág. 7 / 64


<!-- página 8 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A assinatura digital do documento eletrônico deverá atender aos seguintes padrões adotados:

a) Padrão de assinatura: “XML Digital Signature”, utilizando o formato “Enveloped”

(http://www.w3c.org/TR/xmldsig-core/); b) Certificado digital: Emitido por AC credenciada no ICP-Brasil (http://www.w3c.org/2000/09/xmldsig#X509Data); c) Cadeia de Certificação: EndCertOnly (Incluir na assinatura apenas o certificado do

usuário final); d) Tipo do certificado: A1 ou A3 (o uso de HSM é recomendado); e) Tamanho da Chave Criptográfica: Compatível com os certificados A1 e A3 (1024

bits); f) Função criptográfica assimétrica: RSA (http://www.w3c.org/2000/09/xmldsig#rsa-

sha1); g) Função de “message digest”: SHA-1 (http://www.w3c.org/2000/09/xmldsig#sha1); h) Codificação: Base64 (http://www.w3c.org/2000/09/xmldsig#base64); i) Transformações exigidas: Útil para realizar a canonicalização do XML enviado para

realizar a validação correta da Assinatura Digital. São elas:

(1) Enveloped (http://www.w3c.org/2000/09/xmldsig#enveloped-signature) (2) C14N (http://www.w3c.org/TR/2001/REC-xml-c14n-20010315)

3.2.4 Validação de Assinatura Digital pela Secretaria de Fazenda Estadual Para a validação da assinatura digital, seguem as regras que serão adotadas pelas Secretarias de Fazenda Estaduais:

(1) Extrair a chave pública do certificado digital e não utilizar a chave indicada na tag

XML (ds:KeyValue); (2) Verificar o prazo de validade do certificado utilizado; (3) Montar e validar a cadeia de confiança dos certificados validando também a LCR

(Lista de Certificados Revogados) de cada certificado da cadeia; (4) Validar o uso da chave utilizada (Assinatura Digital) de tal forma a aceitar

certificados somente do tipo A (não serão aceitos certificados do tipo S); (5) Garantir que o certificado utilizado é de um usuário final e não de uma Autoridade

Certificadora; (6) Adotar as regras definidas pelo RFC 3280 para LCRs e cadeia de confiança; (7) Validar a integridade de todas as LCR utilizadas pelo sistema; (8) Prazo de validade de cada LCR utilizada (verificar data inicial e final) A forma de conferência da LCR fica a critério de cada Secretaria de Fazenda Estadual, podendo ser feita de 2 (duas) maneiras: On-line ou Download periódico. As assinaturas digitais das mensagens serão verificadas considerando o horário fornecido pelo Observatório Nacional.

3.2.5 Resumo dos Padrões Técnicos A tabela a seguir resume os principais padrões de tecnologia utilizados:

|  | Característica |  |  | Descrição |  |
| --- | --- | --- | --- | --- | --- |
| Web Services |  |  | Padrão definido pelo WS-I Basic Profile 1.1 (http://www.ws-i.org/Profiles/BasicProfile-1.1-2004-08- 24.html). |  |  |

Pág. 8 / 64


<!-- página 9 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| Meio lógico de comunicação | Web Services, disponibilizados pelo Portal da Secretaria de Fazenda Estadual. |
| --- | --- |
| Meio físico de comunicação | Internet |
| Protocolo Internet | SSL versão 3.0, com autenticação mútua através de certificados digitais. |
| Padrão de troca de mensagens | SOAP versão 1.2. |
| Padrão da mensagem | XML no padrão Style/Encoding: Document/Literal. |
| Padrão de certificado digital | X.509 versão 3, emitido por Autoridade Certificadora credenciada pela Infra-estrutura de Chaves Públicas Brasileira – ICP-Brasil, do tipo A1 ou A3, devendo conter o CNPJ do proprietário do certificado digital, emitido para equipamento ou aplicação. Para assinatura de mensagens, utilizar o certificado digital do estabelecimento emissor da NF-e. Para autenticação, utilizar o certificado digital do responsável pela transmissão. |
| Padrão de assinatura digital | XML Digital Signature, Enveloped, com certificado digital X.509 versão 3, com chave privada de 1024 bits, com padrões de criptografia assimétrica RSA, algoritmo message digest SHA-1 e utilização das transformações Enveloped e C14N. |
| Validação de assinatura digital | Será validado além da integridade e autoria, a cadeia de confiança com a validação das LCRs. |
| Padrões de preenchimento XML | • Campos não obrigatórios do Schema que não possuam conteúdo terão suas tags suprimidas no arquivo XML. • Máscara de números decimais e datas estão definidas no Schema XML. • Nos campos numéricos inteiro, não incluir a vírgula ou ponto decimal. • Nos campos numéricos com casas decimais, utilizar o “ponto decimal” na separação da parte inteira. |

3.3 Modelo operacional A forma de processamento das solicitações de serviços no projeto Nota Fiscal Eletrônica pode ser síncrona, caso o atendimento da solicitação de serviço seja realizada na mesma conexão ou assíncrona, quando o processamento do serviço solicitado não é atendido na mesma conexão, nesta situação torna-se necessária a realização de mais uma conexão para a obtenção do resultado do processamento. As solicitações de serviços que exigem processamento intenso serão executadas de forma assíncrona e as demais solicitações de serviços de forma síncrona. Assim, os serviços da NF-e serão implementados da seguinte forma:

|  | Serviço |  |  | Implementação |  |
| --- | --- | --- | --- | --- | --- |
| Recepção de NF-e |  |  | Assíncrona |  |  |
| Cancelamento de NF-e |  |  | Síncrona |  |  |
| Inutilização de Numeração de NF-e |  |  | Síncrona |  |  |

Pág. 9 / 64


<!-- página 10 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| Consulta da situação atual da NF-e | Síncrona |
| --- | --- |
| Consulta do status do serviço | Síncrona |

3.3.1 Serviços síncronos As solicitações de serviços de implementação síncrona são processadas imediatamente e o resultado do processamento é obtido em uma única conexão. Abaixo, o fluxo simplificado de funcionamento:

<!-- figura b4bb0a76cb94 -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Fluxo: serviço de implementação síncrona
>
> Participantes: **Contribuinte** (Aplicativo Client) e **Secretaria de Fazenda Estadual** (Web Services, Processamento de Serviços).
>
> 1. Aplicativo Client → Web Services: (1) Solicitação de serviço.
> 2. Web Services → Processamento de Serviços: (2) Solicitação de serviço.
> 3. Processamento de Serviços → Web Services: (3) Resultado processamento.
> 4. Web Services → Aplicativo Client: (4) Resultado processamento.

Etapas do processo ideal:

(1) O aplicativo do contribuinte inicia a conexão enviando uma mensagem de solicitação

de serviço para o Web Service; (2) O Web Service recebe a mensagem de solicitação de serviço e encaminha ao

aplicativo da NF-e que irá processar o serviço solicitado; (3) O aplicativo da NF-e recebe a mensagem de solicitação de serviços e realiza o

processamento, devolvendo uma mensagem de resultado do processamento ao Web Service; (4) O Web Service recebe a mensagem de resultado do processamento e o encaminha

ao aplicativo do contribuinte; (5) O aplicativo do contribuinte recebe a mensagem de resultado do processamento e

caso não exista outra mensagem, encerra a conexão.

3.3.2 Serviços assíncronos As solicitações de serviços de implementação assíncrona são processadas de forma distribuída por vários processos e o resultado do processamento somente é obtido na segunda conexão. Abaixo, o fluxo simplificado de funcionamento:

Pág. 10 / 64


<!-- página 11 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 709684bd7cac -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Fluxo: Serviço de implementação assíncrona
>
> Participantes: Contribuinte e Secretaria de Fazenda Estadual.
>
> 1. (1) Envio de solicitação de Serviços → Web Services "Recebe Solicitação de Serviços": solicitação de serviço.
> 2. (2) Web Services → Fila de serviços solicitados: solicitação de serviço.
> 3. (3) Web Services → Envio de solicitação: recibo.
> 4. (4) Envio de solicitação → Fila de recibo.
> 5. (5) Fila de serviços solicitados → Processamento de Serviços.
> 6. (6) Processamento de Serviços → Fila de serviços processados.
> 7. (7) Fila de recibo → Consulta Recibo.
> 8. (8) Consulta Recibo → Web Services "Consulta recibo": consulta recibo.
> 9. (9) Fila de serviços processados → Web Services "Consulta recibo": resultado processamento.
> 10. (10) Web Services → Consulta Recibo: resultado processamento.

Etapas do processo ideal:

(1) O aplicativo do contribuinte inicia a conexão enviando uma mensagem de solicitação de serviço para o Web Service de recepção de solicitação de serviços; (2) O Web Service de recepção de solicitação de serviços recebe a mensagem de solicitação de serviço e a coloca na fila de serviços solicitados, acrescentando o CNPJ do transmissor obtido do certificado digital do transmissor; (3) O Web Service de recepção de solicitação de serviços retorna o recibo da solicitação de serviço e a data e hora de gravação na fila de serviços solicitados ao aplicativo do contribuinte; (4) O aplicativo do contribuinte recebe o recibo e o coloca na fila de recibos de serviços solicitados e ainda não processados e, caso não exista outra mensagem, encerra a conexão; (5) Na Secretaria de Fazenda Estadual a solicitação de serviços é retirada da fila de serviços solicitados pelo aplicativo da NF-e; (6) O serviço solicitado é processado pelo aplicativo da NF-e e o resultado do processamento é colocado na fila de serviços processados; (7) O aplicativo do contribuinte retira um recibo da fila de recibos de serviços solicitados; (8) O aplicativo do contribuinte envia uma consulta de recibo, iniciando uma conexão com o Web Service “Consulta Recibo”; (9) O Web Service “Consulta Recibo” recebe a mensagem de consulta recibo e localiza o resultado de processamento da solicitação de serviço; (10) O Web Service “Consulta Recibo” devolve o resultado do processamento ao

aplicativo contribuinte; (11) O aplicativo do contribuinte recebe a mensagem de resultado do processamento e,

caso não exista outra mensagem, encerra a conexão.

3.3.3 Filas e Mensagens As filas de mensagens de solicitação de serviços são necessárias para a implementação do processamento assíncrono das solicitações de serviços. As mensagens de solicitações de serviços no processamento assíncrono são armazenadas em uma fila de entrada.

Pág. 11 / 64


<!-- página 12 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Para ilustrar como as filas armazenam as informações, observe o diagrama a seguir:

<!-- figura ce343d1a0f1b -->

> **[Figura, página 12, descrita em texto a partir da imagem]**
>
> Diagrama: Estrutura de um item da fila
>
> Cada item da fila tem:
>
> - **Área de controle:** `CNPJ do transmissor`, `Número do Recibo`, `data e hora recebimento`.
> - **Área de detalhe da Mensagem:** `XML`.

A estrutura de um item é composta pelas área de controle (identificador) e área de detalhe. As seguintes informações são adotadas como atributos de controle:

• CNPJ do transmissor: CNPJ da empresa que enviou a mensagem que não necessita estar vinculado ao CNPJ do estabelecimento emissor da NF-e. Somente o transmissor da mensagem terá acesso ao resultado do processamento das mensagens de solicitação de serviços; • Recibo de entrega: Número seqüencial único atribuído para mensagem pela Secretaria de Fazenda Estadual. Este atributo é relevante para a implementação, pois é ele quem identifica a mensagem de solicitação de serviços na fila de mensagem; • Data e hora de recebimento da mensagem: Data e hora local do instante de recebimento da mensagem atribuída pela Secretaria de Fazenda Estadual. Este atributo é importante como parâmetro de desempenho do sistema, eliminação de mensagens, adoção do regime de contingência, etc.; A área de detalhe da mensagem contém a mensagem em formato XML. Para processar as mensagens de solicitações de serviços, a aplicação da NF-e irá retirar a mensagem da fila de entrada de acordo com a ordem de chegada, devendo armazenar o resultado do processamento da solicitação de serviço em uma fila de saída. A fila de saída terá a mesma estrutura da fila de entrada, a única diferença será no conteúdo do detalhe da mensagem que contém o resultado do processamento da solicitação de serviço em formato XML. O termo fila é utilizado apenas para designar um repositório de recibos emitidos. A implementação da fila poderá ser feita através de Banco de Dados ou qualquer outra forma, sendo transparente ao contribuinte que realizará a consulta do processamento efetuado (processos assíncronos).

4. Web Services Os Web Services disponibilizam os serviços que serão utilizados pelos aplicativos dos contribuintes. O mecanismo de utilização dos Web Services segue as seguintes premissas:

a) Será disponibilizado um Web Service por serviço, existindo um método para cada tipo de serviço. Essa diferenciação ocorre também na definição das mensagens, conforme será visto adiante; b) Para os serviços assíncronos, o método de envio retorna uma mensagem de confirmação de recebimento da solicitação de serviço com o recibo e a data e hora local de recebimento da solicitação ou retorna uma mensagem de erro.

Pág. 12 / 64


<!-- página 13 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

As Secretarias de Fazenda Estaduais se comprometem a processar os lotes de notas fiscais recebidas em até 3 minutos em no mínimo 95% do total do volume recebido no período de 24 horas. Este indicador de performance será constantemente avaliado e aperfeiçoado pelo Comitê Gestor e os contribuintes integrantes do piloto. A qualquer momento as empresas poderão verificar a performance do serviço de processamento dos lotes, verificando o tempo médio de resposta do serviço nos últimos 5 minutos. Se para a empresa o tempo de resposta não for aceitável (mais de 3 minutos), esta poderá optar por entrar em contingência, ou seja, emitir nota fiscal em papel. No recibo de recepção do lote, também será informado o tempo médio de resposta do serviço nos últimos 5 minutos. Cada Portal de Secretaria de Fazenda Estadual disponibilizará o resultado do processamento do lote por um período mínimo de 24 horas (nfeRetRecepcao). Após o término do processamento, a informação da situação atual de cada nota será disponibilizada para consulta individual (nfeConsultaNF). c) Para os serviços síncronos, o envio da solicitação e a obtenção do retorno serão realizados na mesma conexão através de um único método. d) Os arquivos WSDL encontram-se no Anexo IV deste manual.

4.1 Web Service - NfeRecepcao

Transmissão de Lote de NF-e

<!-- figura aab774a2ec34 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Fluxo: Envio do lote de NF-e (NfeRecepcao)
>
> Participantes: **Contribuinte** (Client NFe) e **Secretaria de Fazenda Estadual** (Web Service `NfeRecepcao`, método `nfeRecepcaoLote`, Filas de Entrada e Aplicação NF-e, com o bloco "Processamento").
>
> 1. Client NFe → Web Service `NfeRecepcao`, método `nfeRecepcaoLote`: Envio do lote de NF-e
> 2. Web Service → Client NFe: Recibo
> 3. Web Service → Filas de Entrada: `msgs` (com um documento)
> 4. Filas de Entrada → Aplicação NF-e, bloco "Processamento": `Proc.`

Contribuinte

Secretaria de Fazenda Estadual

Web Service: NfeRecepcao

Filas de Entrada.

|  | Envio do lote de NF-e |  |
| --- | --- | --- |
|  | Recibo |  |

|  | Processamento |
| --- | --- |

nfeRecepcaoLote

msgs Proc.

Client NFe

Aplicação NF-e

Função: serviço destinado à recepção de mensagens de lote de NF-e. Processo: assíncrono. Método: nfeRecepcaoLote

Diagrama:

Pág. 13 / 64


<!-- página 14 -->

Nota Fiscal Eletrônica

<!-- figura f397b3928b65 -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Fluxo: ad Receber NF-e (recebimento de lote)
>
> Participantes: **Transmissor** e **Secretaria de Fazenda Estadual**.
>
> - Entrada: Transmissor → Secretaria de Fazenda Estadual: "Transmite / Envia Lote de NF-e". Nota: "A conexão deve possuir um certificado digital, através do qual é possivel identificar o CNPJ do transmissor".
> - Saída: Secretaria de Fazenda Estadual → Transmissor: "RECIBO" ou "Mensagem de Erro".
>
> Processamento na Secretaria de Fazenda Estadual:
>
> 1. Inicio do processo de Recebimento → Identificar o CNPJ do transmissor na conexão (através do certificado digital da mesma).
> 2. Decisão: "Valida que o lote obedece aos padrões de tamanho estabelecidos."
>    - **Não** → Mensagem que o lote ultrapassou o tamanho estabelecido e envia para o Transmissor → Fim.
>    - **Sim** → passo 3.
> 3. Gerar um Nº de Recibo para o lote de NF-e. Daqui saem duas setas:
>    - para a «datastore»: "Armazenar o Nº de recibo, o CNPJ do Transmissor, Data e Hora do recebimento";
>    - para o passo 4.
> 4. Obter Tempo Médio de Resposta dos últimos 5 minutos.
> 5. Gerar um RECIBO. Daqui saem duas setas:
>    - Enviar o RECIBO para o Transmissor → Fim;
>    - Enviar o lote para a fila de entrada juntamente com seu nº de Recibo gerado, data e hora do recebimento e CNPJ do transmissor → Fim.
>
> Conteúdo do RECIBO (nota ligada a "Gerar um RECIBO"):
>
> - Nº do Recibo
> - Data e hora do recebimento
> - Tempo médio de resposta dos últimos 5 minutos
> - Código da mensagem do serviço
> - Literal do status do serviço

Manual de Integração - Contribuinte

ad Receber NF-e

Inicio do processo de Recebimento Identificar o CNPJ do transmissor na conexão

(através do certificado

digital da mesma)

Transmite / Envia Lote

de NF-e

Transmissor Secretaria de Fazenda

Estadual

Valida que o lote obedece aos padrões de tamanho estabelecidos. Mensagem que o lote ultrapassou o tamanho estabelecido e envia para

Sim Não

A conexão deve possuir um certificado digital , através do qual é possivel identificar o CNPJ do transmissor

o Transmissor

Gerar um Nº de de Recibo

para o lote de NF-e

RECIBO - Nº do Recibo - Data e hora do recebimento - Tempo médio de resposta dos últimos 5 minutos - Código da mensagem do serviço - Literal do status do serviço

Obter Tempo Médio de Resposta dos últimos 5

minutos

«datastore»

Armazenar o Nº de

recibo, o CNPJ do Transmissor, Data e Hora do recebimento

Gerar um RECIBO

Enviar o lote para a fila

de entrada juntamente

Enviar o RECIBO para o

com seu nº de Recibo gerado. data e hora do recebimento e CNPJ do

RECIBO

Transmissor

transmissor.

Mensagem de

:Secretaria de Fazenda Estadual :Transmissor

Erro

Fim

Entrada:

• Estrutura XML com as notas fiscais enviadas:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| Identificação de lote |  |  |  |  |  |
| 2 | idLote | Id de controle de Lote | 15 | N | Identificador de controle do envio do lote. Número seqüencial auto-incremental, de controle correspondente ao identificador único do lote enviado. A responsabilidade de gerar e controlar esse número é do próprio contribuinte. |
| Conjunto de NF-e |  |  |  |  |  |
| 3 | NFe* | Conjunto de NF-e |  | XML | Conjunto de NF-e transmitidas. (máximo de 50 NF-e) |

* O detalhamento da NF-e será fornecido em documento a parte (Anexo I). Retorno:

• Estrutura XML com a mensagem do resultado da transmissão.

Pág. 14 / 64


<!-- página 15 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

As mensagens recebidas com erro geram uma mensagem de erro. Nas demais hipóteses será retornado um recibo com número, data, hora local de recebimento e tempo médio de resposta do serviço nos últimos 5 minutos.

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| Resultado da mensagem de envio de lote |  |  |  |  |  |
| 2 | cStat | Código da mensagem enviada | 3 | N | Código do status da mensagem enviada |
| 3 | xMotivo | Descrição do status da mensagem enviada |  | C | Descrição literal do status da mensagem enviada |
| 4 | infRec |  | xxx | xxx |  |
| Recibo do Lote (só é gerado se o lote for aceito) |  |  |  |  |  |
| 5 | nRec | Número do Recibo | 15 | N | Número gerado pelo Portal da Secretaria de Fazenda Estadual, composto por: duas posições com código da UF onde foi entregue o lote, codificação de UF do IBGE, e treze posições numéricas seqüenciais. |
| 6 | dhRecbto | Data e hora de recebimento |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchido com data e hora da gravação no Banco de Dados em caso de Confirmação. |
| 7 | tMed* | Tempo médio de resposta | 4 | N | Tempo médio de resposta do serviço (em segundos) dos últimos 5 minutos. |

* Caso o tempo médio de resposta fique abaixo de 1 (um) segundo, o tempo será informado como 1 segundo. Para os casos em que o tempo tenha frações de segundos, o tempo será arredondado para cima. O número do recibo gerado pelo Portal da Secretaria de Fazenda Estadual será a chave de acesso do serviço de consulta ao resultado do processamento do lote. Descrição do Processo de Recepção de Lotes de NF-e: Este método será responsável por receber as mensagens de envio de lotes de NF-e e colocá-las na fila de entrada. A mensagem será descartada se o tamanho exceder o limite previsto (500 KB) A aplicação do contribuinte não poderá permitir a geração de lotes com tamanho superior a 500 KB. Caso isto ocorra, a conexão será interrompida sem mensagem de erro. Após a gravação da mensagem na fila de entrada será retornada uma mensagem de confirmação de recebimento para o transmissor, contendo um recibo com o número, data, hora local de recebimento da mensagem e tempo médio de resposta do serviço de processamento dos lotes nos últimos 5 minutos. Descrição do Processamento do Lote de NF-e: A mensagem é retirada pela aplicação do Portal da Secretaria de Fazenda Estadual para validação do esquema XML da mensagem de envio de lote e da quantidade máxima de NF-e do lote, que se encontra definida no esquema XML (50 NF-e). Caso ocorra algum erro de validação, o processamento da mensagem será encerrado e disponibilizada uma mensagem contendo o código e a descrição do erro na fila de saída.

Pág. 15 / 64


<!-- página 16 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A seguir são extraídas todas NF-e das mensagens de envio de lote e validadas as seguintes regras de negócio para cada NF-e:

• Contribuinte é autorizado a emitir a NF-e; • Assinatura digital do emitente; • Validação do CNPJ do emitente; • Dígito verificador para CNPJ e IE; • Data de emissão da NF-e; • Duplicidade da NF-e no Portal da Secretaria de Fazenda Estadual: para fins desta validação serão considerados os seguintes campos: ano de emissão, CNPJ do emitente, modelo, série e número da NF-e; considerando-se as NF-e autorizadas, canceladas, denegadas e inutilizadas • Regularidade Fiscal do emitente; • Regularidade Fiscal do destinatário (a critério da UF). A validação da NF-e poderá resultar em:

• Autorização de uso – a NF-e será armazenada no Banco de Dados; • Rejeição – a NF-e não será gravada no Banco de Dados podendo ser corrigida e novamente transmitida; • Denegação de uso – a NF-e será armazenada no Banco de Dados com esse status nos casos de irregularidade fiscal do emitente ou do destinatário.

Ou seja:

| Validação |  |  | Conseqüência |  |  |
| --- | --- | --- | --- | --- | --- |
| NF-e | Emitente | Destinatário (a critério da UF) | Situação da NF-e | Para o contribuinte | Banco de Dados |
| Inválida | Irrelevante | Irrelevante | Rejeição | Corrigir NF-e | Não gravar |
| Válida | Irregular | Irregular | Denegação de uso | A operação não poderá ser realizada | Gravar |
| Válida | Regular | Regular | Autorização de uso | A operação poderá ser realizada | Gravar |

O resultado do processamento do lote será disponibilizado na fila de saída e conterá o resultado da validação de cada NF-e contida no lote. Abaixo o diagrama que ilustra as situações apresentadas acima:

Pág. 16 / 64


<!-- página 17 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 6e5cf4129c1c -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Fluxo: Processar NF-e (diagrama de atividades "cd Processar NF-e")
>
> Cabeçalho da página: "Manual de Integração - Contribuinte".
>
> 1. Início: Sistema recupera da fila de entrada o lote, Nº do RECIBO, data e hora do recebimento.
> 2. Decisão "Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato)":
>    - Não → "Rejeição do Lote - Não grava na Base"
>    - Sim → "INICIO DO PROC. DAS NF-E DO LOTE: Para cada NF-e dentro do lote"
> 3. "Assinatura e integridade da NF-e são válidas?" Não → "Rejeição da NF-e / Não grava na base". Sim ↓
> 4. "Emitente é autorizado?" Não → rejeição da NF-e. Sim ↓
> 5. "NF-e é assinada pelo CNPJ do emitente?" Não → rejeição da NF-e. Sim ↓
> 6. "Dígito Verificador do CNPJ (Emitente e Destinatário) e da IE são válidos": Não → rejeição da NF-e. Sim ↓
> 7. "Data de Emissão da NF-e é menor ou igual a data de recepção da NF-e pela Secretaria de Fazenda Estadual." NÃO → ":Rejeição da NF-e / Não grava na base". Sim ↓
> 8. "Duplicidade (Para fins de verificação consideram-se os seguintes campos: Ano de emissão, CNPJ do emitente, Modelo, Série, Número)": Sim → ":Rejeição da NF-e / Não grava na base". Não ↓
> 9. "Contribuinte Emitente é Regular (Regularidade Fiscal)": Não → "Denegação de autorização de uso". Sim ↓
> 10. "Contribuinte Destinatário está regular? (Regularidade Fiscal)" (quadro pontilhado: "Opcional e a critério de cada UF"): Não → "Denegação de autorização de uso". Sim → "Autorização de Uso"
> 11. Denegação e Autorização gravam na «datastore» Base de Dados e seguem para "FIM DO PROCESSAMENTO DO LOTE"; a rejeição da NF-e e a ":Rejeição do Lote - Não grava na Base" também levam ao fim do processamento.
> 12. FIM DO PROCESSAMENTO DO LOTE → Fila de Saída → fim: "O resultado do processamento é disponibilizado na fila de saída por 24h."
>
> Nota ligada à Fila de Saída: "Monta-se um lote de resposta - Data e hora do fim do processamento do lote; - Nº do Recibo do lote - CNPJ do transmissor - Lote de resposta (contém a resposta de processamento para cada NF-e do lote)"

cd Processar NF-e

Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato)

Sim

Sistema recupera da fila de entrada o lote, Nº do RECIBO , data e hora do recebimento

Não

INICIO DO PROC. DAS NF-E DO LOTE: Para cada

Rejeição do Lote - Não

grava na Base

NF-e dentro do lote

Rejeição da NF-e / Não

grava na base

Não

Não

Não

Não

Sim Sim

Emitente é autorizado? NF-e é assinada pelo CNPJ do emitente?

Sim

Assinatura e integridade da NF-e são válidas?

Digito Verificador do CNPJ (Emitente e Destinatário) e da IE são validos

Opcional e a critério de cada UF

Duplicidade (Para fins de verificação consideram-se os seguintes campos: Ano de emissão, CNPJ do emitente, Modelo, Série, Número)

Sim

Contribuinte Emitente é Regular (Regularidade Fiscal)

Contribuinte Destinatário está regular? (Regularidade Fiscal)

Data de Emissão da NF-e é menor ou igual a data de recepção da NF-e pela Secretaria de Fazenda Estadual.

Não

Sim

Sim

Sim

Sim

Não

Não

NÃO

:Rejeição da NF- e / Não grava na

base

Denegação de autorização de uso Autorização de Uso

«datastore»

Monta-se um lote de resposta - Data e hora do fim do processamento do lote; - Nº do Recibo do lote - CNPJ do transmissor - Lote de resposta (contém a resposta de processamento para cada NF-e do lote)

Base de Dados

FIM DO PROCESSAMENTO

DO LOTE

Fila de Saída

:Rejeição do Lote - Não grava

na Base

O resultado do processamento é disponibilizado na fila de saída por 24h.

Pág. 17 / 64


<!-- página 18 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.2 Web Service - NfeRetRecepcao

Consulta Processamento de Lote de NF-e

Secretaria de Fazenda Estadual

<!-- figura dff988be0875 -->

> **[Figura, página 18, descrita em texto a partir da imagem]**
>
> Fluxo: Consulta Processamento de Lote de NF-e (NfeRetRecepcao)
>
> Participantes: **Contribuinte** (Client NFe) e **Secretaria de Fazenda Estadual** (Web Service `NfeRetRecepcao`, método `nfeRetRecepcao`, e Aplicação NF-e, com o bloco "Consulta Processamento").
>
> 1. Client NFe → Web Service `NfeRetRecepcao`, método `nfeRetRecepcao`: Consulta Lote de Nota Fiscal
> 2. Web Service → Aplicação NF-e, bloco "Consulta Processamento": `Proc.` (com um documento de entrada)
> 3. Aplicação NF-e → Web Service: `Ret` (com um documento de retorno)
> 4. Web Service → Client NFe: Retorno

Contribuinte

Web Service: NfeRetRecepcao

|  | Consulta Processamento |
| --- | --- |

Proc. nfeRetRecepcao

Consulta Lote de Nota Fiscal

Ret

Aplicação NF-e

Client NFe

Retorno

Função: serviço destinado a retornar o resultado do processamento do lote de NF-e. Processo: assíncrono. Método: nfeRetRecepcao

Diagrama:

Pág. 18 / 64


<!-- página 19 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura c2029d935a89 -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Fluxo: ad Consultar Fila de Saida
>
> Participantes: **Transmissor** e **Secretaria de Fazenda Estadual**.
>
> - Entrada: Transmissor → Secretaria de Fazenda Estadual: "Envia um pedido de consulta com o Nº do RECIBO do lote que deseja consultar". Notas: "Pedido de consulta - Nº do RECIBO do lote"; "A conexão deve possuir um certificado digital, através do qual é possivel identificar o CNPJ do transmissor".
> - Saída: Secretaria de Fazenda Estadual → Transmissor: "RESPOSTA A CONSULTA".
>
> Processamento na Secretaria de Fazenda Estadual:
>
> 1. Iniciar a consulta → decisão: Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato).
>    - **Não** → Rejeição - Não grava na base (o desenho não traz seta de saída daqui).
>    - **Sim** → passo 2.
> 2. Decisão: "CNPJ do Transmissor e o nº do Recibo consultado constam na fila de saída?"
>    - **Sim** → Envia o lote de resposta para o transmissor. LOTE PROCESSADO. → Fim.
>    - **Não** → passo 3.
> 3. Decisão: "Verifica se o lote está na fila de entrada."
>    - **Sim** → Envia uma mensagem para o transmissor. LOTE EM PROCESSAMENTO. → Fim.
>    - **Não** → Envia uma mensagem para o transmissor. LOTE NÃO ENCONTRADO. → Fim.
>
> Fim: "A resposta e enviada ao Transmissor".

ad Consultar Fila de Saida

Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato)

Iniciar a consulta

Não

Envia um pedido

de consulta com o Nº do RECIBO

Rejeição - Não grava na

do lote que deseja consultar

base Sim

:Transmissor

:Secretaria de Fazenda Estadual

CNPJ do Transmissor e o nº do Recibo consultado constam na fila de saída?

Não

Pedido de consulta - Nº do RECIBO do lote

Sim

A conexão deve possuir um certificado digital, através do qual é possivel identificar o CNPJ do transmissor

Verifica se o lote está na fila de entrada.

Envia o lote de resposta para o transmissor. LOTE

Sim

PROCESSADO.

Não

Envia uma mensagem para o transmissor. LOTE

Envia uma mensagem para o transmissor. LOTE

EM PROCESSAMENTO.

NÃO ENCONTRADO.

RESPOSTA

A resposta e enviada ao Transmissor

A CONSULTA

:Transmissor Secretaria de Fazenda

Estadual

Entrada:

• Estrutura XML contendo o número do recibo que identifica a mensagem de envio de lotes de NF-e:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| Identificação de lote |  |  |  |  |  |
| 2 | nRec | Número do Recibo | 15 | N | Número gerado pelo Portal da Secretaria de Fazenda Estadual, composto por: duas posições com código da UF onde foi entregue o lote, utilizando a codificação de UF do IBGE, e treze posições numéricas seqüenciais. |

Retorno:

• Estrutura XML com o resultado do processamento da mensagem de envio de lote de NF-e:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 |

Pág. 19 / 64


<!-- página 20 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  | posições + 2 casas decimais |
| --- | --- | --- | --- | --- | --- |
| Resultado da mensagem de envio de lote |  |  |  |  |  |
| 2 | cStat | Código da mensagem enviada | 3 | N | Código do status da mensagem enviada |
| 3 | xMotivo | Descrição do status da mensagem enviada |  | C | Descrição literal do status da mensagem enviada. |
| Resultado do processamento das NF-e transmitidas |  |  |  |  |  |
| 4 | protNFe* | Conjunto de Resultado do processamento da NF-e |  | XML | Conjunto de resultados do processamento das NF-e transmitidas, estas informações são retornadas apenas para o código do status do lote = 104 – Lote processado |

* Para cada Protocolo de uma NF-e processada teremos o seguinte leiaute:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| 2 | infProt |  | xxx | xxx | TAG a ser assinada |
| Dados do Protocolo |  |  |  |  |  |
| 3 | chNFe | Chave de Acesso da NF-e | 43 | N | Chaves de acesso compostas por Código da UF + AAMM da emissão + CNPJ do Emitente + Modelo, Série e Número da NF- e + Código Numérico. |
| 4 | dhRecbto | Data e hora de processamento |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchida com data e hora da gravação no Banco de Dados em caso de Confirmação. Em caso de Rejeição, com data e hora do recebimento do Lote de NF-e enviado. |
| 5 | nProt | Número do Protocolo de Status da NF-e | 13 | N | 1 posição (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2 posições ano; 10 seqüencial no ano |
| 6 | digVal | Digest Value da NF-e processada | 28 | C | Utilizado para conferir a integridade da NF- e original. |
| 7 | cStat | Código da mensagem do serviço solicitado | 3 | N | Código do status da mensagem enviada |
| 8 | xMotivo | Descrição do status do serviço solicitado |  | C | Descrição literal do status do serviço solicitado. |
| Assinatura Digital da Mensagem |  |  |  |  |  |
| 9 | Signature | Assinatura XML |  | XML | A decisão de assinar a mensagem fica a critério da UF interessada. |

Descrição Este método oferece a consulta do resultado do processamento de um lote de NF-e. O Web Service irá procurar uma mensagem de envio de lote de NF-e na fila de saída tendo como argumento o CNPJ do requisitante e o número do recibo. Caso a mensagem não seja encontrada na fila de saída, a procura deve ser estendida à fila de entrada. O CNPJ do requisitante será capturado do certificado digital utilizado na autenticação do serviço, devendo ser idêntico ao CNPJ do transmissor. A mensagem de retorno poderá ser:

• Lote processado – com os resultados individuais de processamento da NF-e; • Lote em processamento – o aplicativo do contribuinte deverá fazer uma nova consulta;

Pág. 20 / 64


<!-- página 21 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• Lote não localizado – o aplicativo do contribuinte deverá providenciar o reenvio da mensagem;

4.3 Web Service - NfeCancelamento

Cancelamento de NF-e

<!-- figura 60d010de8ffe -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Fluxo: Cancelamento de NF-e (NfeCancelamento)
>
> Participantes: **Contribuinte** (Client NFe) e **Secretaria de Fazenda Estadual** (Web Service `NfeCancelamento`, método `nfeCancelamentoNF`, e Aplicação NF-e, com o bloco "Cancelamento").
>
> 1. Client NFe → Web Service `NfeCancelamento`, método `nfeCancelamentoNF`: Cancelamento da NF-e
> 2. Web Service → Aplicação NF-e, bloco "Cancelamento": `Proc.` (com um documento de entrada)
> 3. Aplicação NF-e → Web Service: `Ret` (com um documento de retorno)
> 4. Web Service → Client NFe: Retorno

Contribuinte

Secretaria de Fazenda Estadual

Web Service: NfeCancelamento

Proc.

|  | Cancelamento da NF-e |  |
| --- | --- | --- |
|  | Retorno |  |

|  | Cancelamento |
| --- | --- |

nfeCancelamentoNF

Ret

Client NFe

Aplicação NF-e

Função: serviço destinado ao atendimento de solicitações de cancelamento de notas fiscais eletrônicas. Processo: síncrono. Método: nfeCancelamentoNF

Diagrama:

Pág. 21 / 64


<!-- página 22 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 29d80fc31fa8 -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Fluxo: ad Cancelar (cancelamento de NF-e)
>
> Participantes: **Transmissor** e **Secretaria de Fazenda Estadual**.
>
> - Entrada: Transmissor → Secretaria de Fazenda Estadual: "Pedido de Cancelamento de NF-e". Nota: "A conexão deve possuir um certificado digital, através do qual é possivel identificar o CNPJ do transmissor".
> - Saída: Secretaria de Fazenda Estadual → Transmissor: "PROTOCOLO DE STATUS".
>
> Início: "O pedido de cancelamento enviado pelo emissor é recebido pela Secretaria de Fazenda Estadual". Nota ligada ao início: "No pedido de cancelamento deve constar o Nº da autorização de uso para a NF-e a cancelar."
>
> Decisões, em ordem. Nas de 1 a 7, o "Não" leva à primeira caixa **Rejeição (não grava na base)**, sem seta de saída no desenho:
>
> 1. Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato). Sim → 2.
> 2. Assinatura válida? (Verifica autoria e integridade). Sim → 3.
> 3. Pedido de Cancelamento é assinado pelo CNPJ do emitente? Sim → 4.
> 4. Emitente é autorizado a emitir NF-e? (no original, "Emitenter"). Sim → 5.
> 5. Existe, na base de dados, NF com a mesma chave de acesso? Sim → 6.
> 6. Existe autorização de uso para a NF-e? Sim → 7.
> 7. NF-e autorizada há **menos de 48H**? Sim → 8.
>
> Nas de 8 a 11, o "Sim" leva à segunda caixa **Rejeição (não grava na base)**, que segue para Emitir Protocolo de Status:
>
> 8. Existe confirmação de recebimento pelo destinatário para a NF-e? Não → 9.
> 9. Existe Registro de Trânsito para o DANFE? Não → 10.
> 10. NF-e já cancelada na base? Não → 11.
> 11. NF-e já inutilizada na base? Não → 12.
>
> Conclusão:
>
> 12. **Cancelamento**. Daqui saem duas setas:
>     - para a «datastore» Base de dados (nota: "O CNPJ do transmissor (obtido pela conexão) deve ser gravado na base");
>     - para o passo 13.
> 13. **Emitir Protocolo de Status** → Fim: "O protocolo de transação é emitido e enviado ao transmissor com o resultado do cancelamento."
>
> Conteúdo do Protocolo de Status:
>
> - Nº do protocolo de status (gerado automaticamente pelo Sistema)
> - Código da mensagem do serviço
> - Literal do status do serviço

ad Cancelar

No pedido de cancelamento deve constar o Nº da autorização de uso para a NF-e a cancelar.

Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato)

Pedido de Cancelamento

Sim

de NF-e

O pedido de cancelamento enviado pelo emissor é recebido pela Secretaria de Fazenda Estadual

Transmissor Secretaria de Fazenda

Estadual

Não

A conexão deve possuir um certificado digital, através do qual é possivel identificar o CNPJ do transmissor

Assinatura válida? (Verifica autoria e integridade)

Não

Rejeição (não grava na

base)

Sim

Pedido de Cancelamento é assinado pelo CNPJ do emitente?

Não

Não Não

Não

Não

Existe, na base de dados, NF com a mesma chave de acesso?

NF-e autorizada há menos de 48H?

Existe autorização de uso para a NF-e?

Emitenter é autorizado a emitir NF-e?

Sim

Sim

Sim

Sim

Sim

Existe Registro de Trânsito para o DANFE?

O CNPJ do transmissor (obtido pela conexão) deve ser gravado na base

Existe confirmação de recebimento pelo destinatário para a NF-e

NF-e já cancelada na base?

Não Não Não Não

NF-e já inutilizada na base?

Sim

Sim

Sim

Sim

Cancelamento

Rejeição (não grava na

base)

«datastore»

Base de dados Emitir Protocolo de Status

O protocolo de transação é emitido e enviado ao transmissor com o resultado do cancelamento.

Protocolo de Status: - N° do protocolo de status (gerado automaticamente pelo Sistema) - Código da mensagem do serviço - Literal do status do serviço

PROTOCOLO

DE STATUS

:Transmissor

:Secretaria de Fazenda Estadual

Entrada: • Estrutura XML contendo a mensagem de solicitação de cancelamento:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |

Pág. 22 / 64


<!-- página 23 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| --- | --- | --- | --- | --- | --- |
| 2 | infCanc |  | xxx | xxx | TAG a ser assinada |
| Serviço solicitado |  |  |  |  |  |
| 3 | xServ | Serviço solicitado |  | C | ‘CANCELAR’ |
| Chave de acesso da NF-e a cancelar |  |  |  |  |  |
| 4 | chNFe | Chave de Acesso da NF-e | 43 | N | Chaves de acesso compostas por Código da UF + AAMM da emissão + CNPJ do Emitente + Modelo, Série e Número da NF- e + Código Numérico. |
| Autorização de Uso |  |  |  |  |  |
| 5 | nProt | Número do Protocolo de Status da NF-e para a Autorização de Uso | 13 | N | 1 posição (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2 posições ano; 10 seqüencial no ano |
| Assinatura da Mensagem |  |  |  |  |  |
| 6 | Signature | Assinatura XML |  | XML | Assinatura digital da mensagem, deve ser assinada com o certificado digital do emissor da NF-e objeto de cancelamento. |

Retorno: • Estrutura XML contendo a mensagem do resultado da solicitação de cancelamento:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| 2 | infCanc |  | xxx | xxx | TAG a ser assinada |
| Situação do serviço solicitado |  |  |  |  |  |
| 3 | chNFe | Chave de Acesso da NF-e | 43 | N | Chaves de acesso compostas por Código da UF + AAMM da emissão + CNPJ do Emitente + Modelo, Série e Número da NF- e + Código Numérico. |
| 4 | dhRecbto | Data e hora de recebimento |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchida com data e hora da gravação no Banco de Dados em caso de Confirmação. Em caso de Rejeição, com data e hora do recebimento do Pedido de Cancelamento. |
| 5 | nProt | Número do Protocolo de Status | 13 | N | 1 posição (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2 posições ano; 10 seqüencial no ano |
| 6 | cStat | Código da mensagem do serviço solicitado | 3 | N | Código do status da mensagem enviada |
| 7 | xMotivo | Descrição do status do serviço solicitado |  | C | Descrição literal do status do serviço solicitado. |
| Assinatura Digital da Mensagem |  |  |  |  |  |
| 8 | Signature | Assinatura XML |  | XML | A decisão de assinar a mensagem fica a critério da UF interessada. |

Descrição

Este método é responsável por receber as solicitações referentes ao cancelamento de NF-e. Ao receber a solicitação do transmissor, a aplicação do Portal da Secretaria de Fazenda Estadual realiza o processamento da solicitação e devolve o resultado do processamento para o aplicativo do mesmo. A mensagem de solicitação de cancelamento de NF-e é um documento eletrônico e deve ser assinado digitalmente pelo emitente da NF-e.

Pág. 23 / 64


<!-- página 24 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A aplicação da NF-e deve verificar se a NF-e encontra-se autorizada e não há impedimento para o cancelamento. O cancelamento só poderá ser realizado nota a nota.

4.4 Web Service - NfeInutilizacao

Inutilização de numeração de NF-e

<!-- figura e0abc72c5dd7 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Fluxo: Inutilização de Numeração (NfeInutilizacao)
>
> Participantes: **Contribuinte** (Client NFe) e **Secretaria de Fazenda Estadual** (Web Service `NfeInutilizacao`, método `nfeInutilizacaoNF`, e Aplicação NF-e, com o bloco "Inutilizacao").
>
> 1. Client NFe → Web Service `NfeInutilizacao`, método `nfeInutilizacaoNF`: Inutilização de Numeração
> 2. Web Service → Aplicação NF-e, bloco "Inutilizacao": `Proc.` (com um documento de entrada)
> 3. Aplicação NF-e → Web Service: `Ret` (com um documento de retorno)
> 4. Web Service → Client NFe: Retorno

Contribuinte

Secretaria de Fazenda Estadual

Web Service: NfeInutilizacao

Proc.

|  | Inutilização de Numeração |  |
| --- | --- | --- |
|  | Retorno |  |

|  | Inutilizacao |
| --- | --- |

nfeInutilizacaoNF

Ret

Client NFe

Aplicação NF-e

Função: serviço destinado ao atendimento de solicitações de inutilização de numeração. Processo: síncrono. Método: nfeInutilizacaoNF

Diagrama:

Pág. 24 / 64


<!-- página 25 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura ac7c6cc6a756 -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
>
> Fluxo: ad Inutilizar (inutilização de numeração de NF-e)
>
> Participantes: **Transmissor** e **Secretaria de Fazenda Estadual**.
>
> - Entrada: Transmissor → Secretaria de Fazenda Estadual: "Pedido de Inutilização de NF-e". Nota: "A conexão deve possuir um certificado digital, através do qual é possivel identificar o CNPJ do transmissor".
> - Saída: Secretaria de Fazenda Estadual → Transmissor: "PROTOCOLO DE STATUS".
>
> Conteúdo do Pedido de Inutilização (nota):
>
> - Ano do pedido de inutilização
> - CNPJ do emitente
> - Modelo
> - Série
> - Faixa inicial
> - Faixa final
>
> Decisões, em ordem, a partir do Inicio. Nas de 1 a 6, o "Não" leva à primeira caixa **Rejeição (Não grava na base)**, sem seta de saída no desenho:
>
> 1. Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato). Sim → 2.
> 2. Assinatura é valida (verifica a autoria e integridade do pedido de Inutilização). Sim → 3.
> 3. Pedido de inutilização é assinado pelo emitente? Sim → 4.
> 4. Emitente é autorizado a emitir NF-e? Sim → 5.
> 5. Emitente é regular? Sim → 6.
> 6. Faixa inicial é menor que faixa final? Sim → 7.
>
> As decisões 7 e 8 rejeitam pela segunda caixa **Rejeição (Não grava na base)**, que segue para Emitir Protocolo de Status:
>
> 7. O tamanho da faixa de inutilização (faixa final - faixa inicial) não ultrapassa o limite? Não → Rejeição. Sim → 8. Nota: "Tamanho máximo da faixa é um valor parametrizável no sistema. Sugestão é de 1000 numeros."
> 8. Existe na base de dados, NF-e com o mesmo ano de emissão, CNPJ do emitente, modelo, série e Número? Sim → Rejeição. Não → 9.
>
> Conclusão:
>
> 9. Grava na «datastore» Base de Dados (nota: "O CNPJ do transmissor (obtido pela conexão) deve ser gravado na base").
> 10. **Emitir Protocolo de Status** → Fim: "O protocolo de status é enviado ao transmissor."
>
> Conteúdo do Protocolo de Status:
>
> - Nº do protocolo de status (gerado automaticamente pelo Sistema)
> - Código da mensagem do serviço
> - Literal do status do serviço

ad Inutilizar

Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato)

Inicio

Pedido

de Inutilização

de NF-e

Transmissor Secretaria de Fazenda

Sim

Estadual

Pedido de Inutilização - Ano do pedido de inutilização - CNPJ do emitente - Modelo - Série - Faixa inicial - Faixa final

A conexão deve possuir um certificado digital, através do qual é possivel identificar o CNPJ do transmissor

Assinatura é valida (verifica a autoria e integridade do pedido de Inutilização)

Não

Não

Sim

Não

Não

Rejeição (Não grav a na

base)

Pedido de inutilização é assinado pelo emitente?

Não

Faixa inicial é menor que

Emitente é regular?

Sim

Não

faixa final?

|  | Sim |
| --- | --- |

Sim

Emitente é autorizado a emitir NF-e?

Sim

Tamanho máximo da faixa é um valor parametrizável no sistema. Sugestão é de 1000 numeros.

O CNPJ do transmissor (obtido pela conexão) deve ser gravado na base

Existe na base de dados, NF-e com o mesmo ano de emissão, CNPJ do emitente, modelo, série e Número?

O tamanho da faixa de inutilização (faixa final - faixa inicial) não ultrapassa o limite?

«datastore»

Não

Sim

Base de Dados

Sim

Não

:Rejeição (Não grav a na base) Emitir Protocolo de Status

O protocolo de status é enviado ao transmissor.

Protocolo de Status - N° do protocolo de status (gerado automaticamente pelo Sistema) - Código da mensagem do serviço - Literal do status do serviço

PROTOCOLO

DE STATUS

:Transmissor :Secretaria de Fazenda Estadual

Entrada: • Estrutura XML contendo a mensagem de solicitação de inutilização:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| 2 | infInut |  | xxx | xxx | TAG a ser assinada |
| Serviço solicitado |  |  |  |  |  |
| 3 | xServ | Serviço solicitado |  | C | ‘INUTILIZAR’ |

Pág. 25 / 64


<!-- página 26 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| Faixa de numeração de NF-e inutilizada |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| 4 | ano | Ano de inutilização da numeração | 2 | N | Ano de inutilização da numeração |
| 5 | CNPJ | CNPJ do emitente | 14 | N | CNPJ do emitente |
| 6 | mod | Modelo da NF-e | 2 | C | Modelo da NF-e |
| 7 | serie | Série da NF-e | 3 | N | Série da NF-e |
| 8 | nNFIni | Número da NF-e inicial | 9 | N | Número inicial de NF-e a ser inutilizada |
| 9 | nNFFin | Número da NF-e final | 9 | N | Número final de NF-e a ser inutilizada |
| Assinatura da Mensagem |  |  |  |  |  |
| 10 | Signature | Assinatura XML |  | XML | Assinatura digital da mensagem, deve ser assinada com o certificado digital do emissor da NF-e. |

Retorno: • Estrutura XML contendo a mensagem do resultado da solicitação de inutilização:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| 2 | infInut |  | xxx | xxx | TAG a ser assinada |
| Situação do serviço solicitado |  |  |  |  |  |
| 3 | ano | Ano de inutilização da numeração | 2 | N | Ano de inutilização da numeração |
| 4 | CNPJ | CNPJ do emitente | 14 | N | CNPJ do emitente |
| 5 | mod | Modelo da NF-e | 2 | C | Modelo da NF-e |
| 6 | serie | Série da NF-e | 3 | N | Série da NF-e |
| 7 | nNFIni | Número da NF-e inicial | 9 | N | Número inicial de NF-e a ser inutilizada |
| 8 | nNFFin | Número da NF-e final | 9 | N | Número final de NF-e a ser inutilizada |
| 9 | dhRecbto | Data e hora de recebimento |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchida com data e hora da gravação no Banco em caso de Confirmação. Em caso de Rejeição, com data e hora do recebimento do Pedido de Inutilização. |
| 10 | nProt | Número do Protocolo de Status | 13 | N | 1 posição (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2 posições ano; 10 seqüencial no ano |
| 11 | cStat | Código da mensagem do serviço solicitado | 3 | N | Código do status da mensagem enviada |
| 12 | xMotivo | Descrição do status do serviço solicitado |  | C | Descrição literal do status do serviço solicitado. |
| Assinatura Digital da Mensagem |  |  |  |  |  |
| 13 | Signature | Assinatura XML |  | XML | A decisão de assinar a mensagem fica a critério da UF interessada. |

Descrição

Este método será responsável por receber as solicitações referentes à inutilização de faixas de numeração de notas fiscais eletrônicas. Ao receber a solicitação, a aplicação NFE realiza o processamento da solicitação e devolve o resultado do processamento para o aplicativo do transmissor.

A mensagem de inutilização de numeração de NF-e é um documento eletrônico e deve ser assinado digitalmente pelo emitente da NF-e.

A inutilização de faixa de numeração não será atendida se existir algum número de nota fiscal eletrônica já utilizado (NF-e autorizada, cancelada ou denegada) ou inutilizado na faixa pretendida.

Pág. 26 / 64


<!-- página 27 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.5 Web Service - NfeConsulta

Consulta situação atual da NF-e

<!-- figura 4dc55dcac7d4 -->

> **[Figura, página 27, descrita em texto a partir da imagem]**
>
> Fluxo: Consulta NF-e (NfeConsulta)
>
> Participantes: **Contribuinte** (Client NFe) e **Secretaria de Fazenda Estadual** (Web Service `NfeConsulta`, método `nfeConsultaNF`, e Aplicação NF-e, com o bloco "Consulta NF-e").
>
> 1. Client NFe → Web Service `NfeConsulta`, método `nfeConsultaNF`: Consulta NF-e
> 2. Web Service → Aplicação NF-e, bloco "Consulta NF-e": `Proc.` (com um documento de entrada)
> 3. Aplicação NF-e → Web Service: `Ret` (com um documento de retorno)
> 4. Web Service → Client NFe: Retorno

Contribuinte

Secretaria de Fazenda Estadual

Web Service: NfeConsulta

Proc.

|  | Consulta NF-e |  |
| --- | --- | --- |
|  | Retorno |  |

|  | Consulta NF-e |
| --- | --- |

nfeConsultaNF

Ret

Client NFe

Aplicação NF-e

Função: serviço destinado ao atendimento de solicitações de consulta da situação atual da NF-e na Base de Dados do Portal da Secretaria de Fazenda Estadual. Processo: síncrono. Método: nfeConsultaNF

Diagrama:

Pág. 27 / 64


<!-- página 28 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura c0b363285ab4 -->

> **[Figura, página 28, descrita em texto a partir da imagem]**
>
> Fluxo: ad Consultar Protocolo de Status (consulta da situação da NF-e)
>
> Participantes: **Legítimos Interessados** e **Secretaria de Fazenda Estadual**.
>
> - Entrada: Legítimos Interessados → Secretaria de Fazenda Estadual: "Pedido de Consulta da Situação Cadastral de NF-e". Nota: "O pedido de consulta da situação Cadastral de NF-e deve possuir a chave de acesso da NF-e a ser consultada."
> - Saída: Secretaria de Fazenda Estadual → Legítimos Interessados: "Mensagem com Resultado".
>
> Processamento na Secretaria de Fazenda Estadual:
>
> 1. Início: "A Secretaria de Fazenda Estadual recebe o pedido de consulta".
> 2. Decisão: Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato).
>    - **Não** → Monta mensagem de Rejeição → Fim.
>    - **Sim** → passo 3.
> 3. Decisão: "Verifica se existe na Base uma NF-e com a chave de acesso pesquisada."
>    - **Não** → Monta mensagem de Rejeição → Fim.
>    - **Sim** → Monta a mensagem com o resultado da consulta → Fim.
> 4. Fim: "Transmitir o resultado".
>
> Conteúdo da mensagem com o resultado da consulta:
>
> - Chave de acesso
> - Data e hora da gravação da NF-e no Banco
> - Nº do protocolo de Status
> - Digest Value
> - Código da mensagem do serviço solicitado
> - Descrição do Status do serviço solicitado
>
> Conteúdo da Rejeição:
>
> - Chave de acesso
> - Data e hora atual
> - Código da mensagem do serviço
> - Descrição do status do serviço

ad Consultar Protocolo de Status

Pedido de Consulta da

A Secretaria de Fazenda Estadual recebe o pedido de consulta

Situação Cadastral de

NF-e

::Legítimos Interessados

:Secretaria de Fazenda Estadual

Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato)

Não

Sim

O pedido de consulta da situação Cadastral de NF-e deve possuir a chave de acesso da NF-e a ser consultada.

Sim

Verifica se existe na Base uma NF-e com a chave de acesso pesquisada. Monta a mensagem

Não

Monta mensagem

de Rejeição

- Chave de acesso - Data e hora da gravação da NF-e no Banco - Nº do protocolo de Status - Digest Value - Código da mensagem do serviço solicitado - Descrição do Status do serviço solicitado

com o resultado da consulta

Transmitir o resultado

Rejeição - Chave de acesso - Data e hora atual - Código da mensagem do serviço - Descrição do status do serviço

Mensagem

com Resultado

::Legítimos Interessados

:Secretaria de Fazenda Estadual

Entrada: • Estrutura XML contendo a chave de acesso da NF-e:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| Serviço solicitado |  |  |  |  |  |
| 2 | xServ | Serviço solicitado |  | C | ‘CONSULTAR’ |
| Chave de acesso da NF-e a consultar |  |  |  |  |  |
| 3 | chNFe | Chave de Acesso da NF-e | 43 | N | Chaves de acesso compostas por Código da UF + AAMM da emissão + CNPJ do Emitente + Modelo, Série e Número da NF- e + Código Numérico. |

Retorno: • Estrutura XML contendo a mensagem do resultado da consulta de protocolo:

Pág. 28 / 64


<!-- página 29 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| 2 | infProt |  | xxx | xxx | TAG a ser assinada |
| Dados do Protocolo |  |  |  |  |  |
| 3 | chNFe | Chave de Acesso da NF-e | 43 | N | Chaves de acesso compostas por Código da UF + AAMM da emissão + CNPJ do Emitente + Modelo, Série e Número da NF- e + Código Numérico. |
| 4 | dhRecbto | Data e hora de processamento |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchida com data e hora da gravação no Banco em caso de Confirmação. Em caso de Rejeição, com data e hora do recebimento do Pedido de Consulta. |
| 5 | nProt | Número do Protocolo de Status da NF-e | 13 | N | 1 posição (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2 posições ano; 10 seqüencial no ano |
| 6 | digVal | Digest Value da NF-e processada | 28 | C | Utilizado para conferir a integridade da NF- e original. |
| 7 | cStat | Código da mensagem do serviço solicitado | 3 | N | Código do status da mensagem enviada |
| 8 | xMotivo | Descrição do status do serviço solicitado |  | C | Descrição literal do status do serviço solicitado. |
| Assinatura Digital da Mensagem |  |  |  |  |  |
| 9 | Signature | Assinatura XML |  | XML | A decisão de assinar a mensagem fica a critério da UF interessada. |

Descrição

Este método será responsável por receber as solicitações referentes à consulta do protocolo de notas fiscais eletrônicas enviadas para as Secretarias de Fazendas Estaduais. Seu acesso é permitido apenas pela chave única de identificação da nota fiscal. O aplicativo do contribuinte envia a solicitação para o Web Service da Secretaria de Fazenda Estadual. Ao receber a solicitação a aplicação do Portal da Secretaria de Fazenda Estadual processará a solicitação de consulta, e retornará mensagem contendo a situação atual da NF-e na Base de Dados.

4.6 Web Service - NfeStatusServico

Consulta Status do Serviço

<!-- figura 45844fa484aa -->

> **[Figura, página 29, descrita em texto a partir da imagem]**
>
> Fluxo: Consulta Status (NfeStatusServico)
>
> Participantes: **Contribuinte** (Client NFe) e **Secretaria de Fazenda Estadual** (Web Service `NfeStatusServico`, método `nfeStatusServicoNF`, e Aplicação NF-e, com o bloco "Consulta Status").
>
> 1. Client NFe → Web Service `NfeStatusServico`, método `nfeStatusServicoNF`: Consulta Status
> 2. Web Service → Aplicação NF-e, bloco "Consulta Status": `Proc.` (com um documento de entrada)
> 3. Aplicação NF-e → Web Service: `Ret` (com um documento de retorno)
> 4. Web Service → Client NFe: Retorno

Contribuinte

Secretaria de Fazenda Estadual

Web Service: NfeStatusServico

Proc.

|  | Consulta Status |  |
| --- | --- | --- |
|  | Retorno |  |

|  | Consulta Status |
| --- | --- |

nfeStatusServicoNF

Ret

Client NFe

Aplicação NF-e

Pág. 29 / 64


<!-- página 30 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Função: serviço destinado à consulta do status do serviço prestado pelo Portal da Secretaria de Fazenda Estadual. Processo: síncrono. Método: nfeStatusServicoNF

Diagrama:

<!-- figura 375a549e8d72 -->

> **[Figura, página 30, descrita em texto a partir da imagem]**
>
> Fluxo: ad Consultar Status do Servico
>
> Participantes: **Transmissor** → **Secretaria de Fazenda Estadual**: Pedido de consulta ao funcionamento do sistema. Nota: "Serviço preenchido como 'STATUS'".
>
> 1. Recebe o pedido de consulta ao serviço → Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato)?
>    - Não → Rejeição - Não Grava na base → Fim.
>    - Sim → o Sistema consulta o status do funcionamento dos web services do sistema NF-e.
> 2. Sistema gera uma resposta: UF de Origem; Data e hora local da consulta; Código do status; Tempo médio de resposta nos últimos 5 minutos; Data e hora de previsão de retorno (opcional); Observação (opcional).
> 3. Fim: "Eviar a resposta para o Transmissor" (SEFAZ → Transmissor: Resposta).

ad Consultar Status do Servico

Validação do schema XML (campos obrigatórios preenchidos corretamente, tamanho e formato)

Recebe o pedido de consulta ao serviço.

Pedido de consulta ao funcionamento

Não

do sistema

:Secretaria de Fazenda Estadual :Transmissor

Rejeição - Não

Grava na

base Sim

- UF de Origem - Data e hora local da consulta - Código do status - Tempo médio de resposta nos últimos 5 minutos - Data e hora de previsão de retorno (opcional) - Observação (opcional)

- Serviço preenchido como 'STATUS'

o Sistema consulta o status do funcionamento

dos web services do

sistema NF-e.

Sistema gera uma

resposta

Resposta

Eviar a resposta para o Transmissor :Transmissor :Secretaria de Fazenda Estadual

Entrada: • Estrutura XML para a consulta do status do serviço:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| Serviço solicitado |  |  |  |  |  |
| 2 | xServ | Serviço solicitado |  | C | ‘STATUS’ |

Retorno: • Estrutura XML contendo a mensagem do resultado da consulta do status do serviço:

Pág. 30 / 64


<!-- página 31 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| Dados do Status do Serviço |  |  |  |  |  |
| 2 | cUF | Código da UF responsável pelo serviço | 2 | N | Código da UF responsável pelo serviço. |
| 3 | dhRecbto | Data e hora de recebimento |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchida com data e hora do recebimento do Pedido de Consulta. |
| 4 | cStat | Código da mensagem do serviço solicitado | 3 | N | Código do status da mensagem enviada |
| 5 | xMotivo | Descrição do status do serviço solicitado |  | C | Descrição literal do status do serviço solicitado. |
| 6 | tMed | Tempo médio de resposta | 4 | N | Tempo médio de resposta do serviço (em segundos) dos últimos 5 minutos. |
| 7 | dhRetorno | Data e hora de previsão de retorno dos serviços |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchida com data e hora previstas para o retorno dos serviços prestados. |
| 8 | xObs | Campo utilizado para incluir informações ao contribuinte |  | C | Campo utilizado para incluir informações ao contribuinte. |

Descrição

Este método será responsável por receber as solicitações referentes à consulta do status do serviço do Portal da Secretaria de Fazenda Estadual. O aplicativo do contribuinte envia a solicitação para o Web Service da Secretaria de Fazenda Estadual. Ao receber a solicitação a aplicação do Portal da Secretaria de Fazenda Estadual processará a solicitação de consulta, e retornará mensagem contendo a status do serviço.

4.7 Tabela de códigos e descrições de mensagens

|  | CÓDIGO |  |  | SITUAÇÃO |  |
| --- | --- | --- | --- | --- | --- |
| 100 |  |  | Autorizado o uso da NF-e |  |  |
| 101 |  |  | Cancelamento de NF-e homologado |  |  |
| 102 |  |  | Inutilização de número homologado |  |  |
| 103 |  |  | Lote recebido com sucesso |  |  |
| 104 |  |  | Lote processado |  |  |
| 105 |  |  | Lote em processamento |  |  |
| 106 |  |  | Lote não localizado |  |  |
| 107 |  |  | Serviço em Operação |  |  |
| 108 |  |  | Serviço Paralisado |  |  |
| 109 |  |  | Serviço em Manutenção |  |  |
| 110 |  |  | Uso Denegado |  |  |
|  | CÓDIGO |  |  | MOTIVOS DE NÃO ATENDIMENTO DA SOLICITAÇÃO |  |
| 201 |  |  | Rejeição: O número máximo de numeração de NF-e a inutilizar ultrapassou o limite. |  |  |
| 202 |  |  | Rejeição: Falha no reconhecimento da autoria ou da integridade do arquivo digital |  |  |
| 203 |  |  | Rejeição: Emissor não habilitado para emissão da NF-e |  |  |
| 204 |  |  | Rejeição: Duplicidade de NF-e |  |  |
| 205 |  |  | Rejeição: NF-e está denegada na base de dados da Secretaria de Fazenda Estadual; |  |  |
| 206 |  |  | Rejeição: NF-e já está inutilizada na Base de dados da Secretaria de Fazenda Estadual |  |  |
| 207 |  |  | Rejeição: CNPJ do emitente inválido |  |  |
| 208 |  |  | Rejeição: CNPJ do destinatário inválido |  |  |

Pág. 31 / 64


<!-- página 32 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| 209 |  |  | Rejeição: IE do emitente inválida |  |  |
| --- | --- | --- | --- | --- | --- |
| 210 |  |  | Rejeição: IE do destinatário inválida |  |  |
| 211 |  |  | Rejeição: IE do substituto inválida |  |  |
| 212 |  |  | Rejeição: Data de emissão NF-e posterior a data de recebimento |  |  |
| 213 |  |  | Rejeição: CNPJ do Emitente não confere com CNPJ do Certificado Digital |  |  |
| 214 |  |  | Rejeição: Tamanho do arquivo excedeu o tamanho limite estabelecido. |  |  |
| 215 |  |  | Rejeição: Falha no esquema XML |  |  |
| 216 |  |  | Rejeição: Chave de acesso inválida |  |  |
| 217 |  |  | Rejeição: NF-e não consta na base de dados da Secretaria de Fazenda Estadual |  |  |
| 218 |  |  | Rejeição: NF-e já está cancelada na base de dados da Secretaria de Fazenda Estadual |  |  |
| 219 |  |  | Rejeição: Circulação da NF-e verificada |  |  |
| 220 |  |  | Rejeição: NF-e emitida há mais de 24 horas |  |  |
| 221 |  |  | Rejeição: Confirmado o recebimento da NF-e pelo destinatário |  |  |
| 222 |  |  | Rejeição: Protocolo de autorização de uso inválido. |  |  |
| 223 |  |  | Rejeição: O CNPJ do transmissor do lote difere do CNPJ do transmissor da consulta |  |  |
| 224 |  |  | Rejeição: A faixa inicial é maior que a faixa final |  |  |
|  | CÓDIGO |  |  | MOTIVOS DE DENEGAÇÃO DE USO |  |
| 301 |  |  | Uso Denegado : Irregularidade fiscal do emitente |  |  |
| 302 |  |  | Uso Denegado : Irregularidade fiscal do destinatário |  |  |

4.8 Padrão de nomes para os arquivos Visando facilitar o processo de guarda dos arquivos pelos legítimos interessados, foi criado um padrão de nome para os diversos tipos de arquivos utilizados pelo sistema NF-e. São eles:

• NF-e: O nome do arquivo será a chave de acesso completa com extensão “- nfe.xml”; • Envio de Lote de NF-e: O nome do arquivo será o número do lote com extensão “- env-lot.xml”; • Recibo: O nome do arquivo será o número do lote com extensão “-rec.xml”; • Pedido do Resultado do Processamento do Lote de NF-e: O nome do arquivo será o número do recibo com extensão “-ped-rec.xml”; • Resultado do Processamento do Lote de NF-e: O nome do arquivo será o número do recibo com extensão “-pro-rec.xml”; • Autorização de Uso: O nome do arquivo será a chave de acesso completa com extensão “-aut.xml”; • Denegação de Uso: O nome do arquivo será a chave de acesso completa com extensão “-den.xml”; • Pedido de Cancelamento de NF-e: O nome do arquivo será a chave de acesso completa com extensão “-ped-can.xml”; • Cancelamento de NF-e: O nome do arquivo será a chave de acesso completa com extensão “-can.xml”; • Pedido de Inutilização de Numeração: O nome do arquivo será composto por: Ano de inutilização + CNPJ do emitente + Modelo + Série + Número Inicial + Número Final com extensão “-ped-inu.xml”; • Inutilização de Numeração: O nome do arquivo será composto por: Ano de inutilização + CNPJ do emitente + Modelo + Série + Número Inicial + Número Final com extensão “-inu.xml”; • Pedido de Consulta Situação Atual da NF-e: O nome do arquivo será a chave de acesso completa com extensão “-ped-sit.xml”; • Situação Atual da NF-e: O nome do arquivo será a chave de acesso completa com extensão “-sit.xml”;

Pág. 32 / 64


<!-- página 33 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• Pedido de Consulta do Status do Serviço: O nome do arquivo será: “AAAA-MM- DDTHH:MM:SS” do momento da consulta com extensão “-ped-sta.xml”; • Status do Serviço: O nome do arquivo será: “AAAA-MM-DDTHH:MM:SS” do momento da consulta com extensão “-sta.xml”; O padrão na nomenclatura também facilitará ao aplicativo visualizador da NF-e.

4.9 Tratamento de caracteres especiais no texto de XML Todos os textos de um documento XML passam por uma análise do “parser” específico da linguagem. Alguns caracteres afetam o funcionamento deste “parser”, não podendo aparecer no texto de uma forma não controlada.

Os caracteres que afetam o “parser” são:

• &gt; (sinal de maior), • &lt; (sinal de menor), • &amp; (e-comercial), • “ (aspas), • ‘ (sinal de apóstrofe). Alguns destes caracteres podem aparecer especialmente no campo de Razão Social e Endereço. Para resolver esses casos, é recomendável o uso de uma seqüência de “escape” em substituição ao caractere que causa o problema.

5. Código de Barra Bidimensional O padrão de código de barra adotado é o bidimensional, especificação PDF 417, contendo a chave única da nota fiscal eletrônica, os campos numéricos de cabeçalho, rodapé e os resumos de valores por CFOP e alíquota do ICMS da nota fiscal eletrônica. Este código será impresso no DANFE e tem como finalidade facilitar as atividades de exame, recepção e registro de NF-e tais como:

• Captura da chave de acesso da NF-e; • Captura das informações NF-e; • Registro do trânsito de mercadorias nos Postos Fiscais. O leiaute dos Dados que constam no Código de Barras encontra-se no Anexo V deste manual. O código de barras será impresso através de impressoras com resolução mínima de 300 dpi. Nas impressoras com maiores resoluções (600, 720, 1200, etc.) deverá ser respeitada a relação altura x largura do código, para que os mesmos fiquem no mesmo tamanho. Deve-se utilizar o fator de correção mínimo de 4 (quatro), devendo ser observada a área reservada no DANFE de 3 x 9 cm, respeitando-se a área de silêncio em volta da imagem.

6. DANFE O DANFE é um documento fiscal auxiliar impresso em papel com o objetivo de:

Pág. 33 / 64


<!-- página 34 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

a) Acompanhar o trânsito de mercadorias; b) Colher a firma do destinatário/tomador para comprovação de entrega das mercadorias ou prestação de serviços; c) Auxiliar a escrituração da NF-e no destinatário não receptor de NF-e; O DANFE poderá ser emitido em mais de uma folha, assim um DANFE poderá ter tantas folhas quantas forem necessárias para discriminação das mercadorias, conforme leiaute descrito no Anexo II e III deste manual.

7. Contingência Durante a fase inicial do piloto, exclusivamente em casos de contingência do Portal da Secretaria de Fazenda Estadual, as empresas emitirão as Notas Fiscais em formulário contínuo, não sendo necessária a transmissão do arquivo da NF-e após o término da contingência.

Será utilizado o método “nfeStatusServico” para identificar o status operacional do Portal da Secretaria de Fazenda Estadual. Para tempo de resposta, informado no método, superior a 3 (três) minutos ou ausência de retorno, caberá à Empresa decidir pela utilização do processo de contingência definido no parágrafo anterior. Também através deste método a Empresa deverá identificar a saída do estado de contingência. Antes de entrar em contingência a Empresa também deverá verificar o status operacional de sua rede interna.

8. Ambiente de Homologação / Produção As empresas do Piloto e as Secretarias de Fazenda Estaduais, deverão manter um ambiente específico para homologação da integração entre suas aplicações. Somente após a aprovação das equipes de TI e negócios envolvidas no projeto é que a aplicação será transferida para o ambiente de produção, visando o efetivo início do processo de emissão de NF-e válidas.

9. Relação das Empresas Integrantes do Piloto

1. BR Distribuidora de Petróleo 2. Cervejarias Kaiser S.A. 3. Companhia Ultragaz S.A. 4. Dimed Distribuidora de Medicamentos S.A. 5. Eletropaulo Metropolitana Eletricidade de São Paulo S.A. 6. Eurofarma Laboratórios Ltda. 7. Ford Motor Company Brasil Ltda. 8. General Motors do Brasil Ltda. 9. Gerdau Aços Longos S.A. 10. Office Net do Brasil S.A 11. Petrobras - Petróleo Brasileiro S.A. 12. Robert Bosch Limitada

Pág. 34 / 64


<!-- página 35 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

13. Sadia S.A. 14. Siemens VDO Automotive Ltda. 15. Souza Cruz S.A. 16. Telefônica - Telesp Telecomunicações de São Paulo S.A. 17. Toyota do Brasil 18. Volkswagen do Brasil Indústria de Veículos Automotores Ltda. 19. Wickbold &amp; Nosso Pão Indústrias Alimentícias Ltda.

Pág. 35 / 64


<!-- página 36 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

10. Anexo I 1 Dados da Nota Fiscal Eletrônica

| # |  |  | Campo |  |  | Descrição |  |  | Tam Max |  |  | Tipo |  |  | Obrig |  |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | A01 |  |  | infNFe |  |  | Tipo de leiaute |  |  | xxx |  |  | xxx |  |  | xxx |  |  | “NF-e” |  |
| A02 |  |  | versao |  |  | Versão do leiaute |  |  | 4 |  |  | N |  |  | S |  |  | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |  |  |
| A03 |  |  | Id |  |  | Identificador da TAG a ser assinada |  |  |  |  |  | C |  |  | S |  |  | Campo de “Atributo” |  |  |

1.1 Subgrupo Identificação da NF-e

1.1.1 Identificação da NF-e

| # |  |  | Campo |  |  | Descrição |  |  | Tam Max |  |  | Tipo |  |  | Obrig |  |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | B01 |  |  | ide |  |  |  |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
| B02 |  |  | cUF |  |  | Código da UF do emitente do Documento Fiscal |  |  | 2 |  |  | N |  |  | S |  |  | Utilizar a Tabela do IBGE |  |  |
| B03 |  |  | cNF |  |  | Código Numérico que compõe a Chave de Acesso |  |  | 9 |  |  | N |  |  | S |  |  | Número Aleatório gerado pelo Emitente para cada NF-e |  |  |
| B04 |  |  | natOp |  |  | Descrição da Natureza da Operação |  |  |  |  |  | C |  |  | S |  |  |  |  |  |
| B05 |  |  | mod |  |  | Código do Modelo do Documento Fiscal |  |  | 2 |  |  | N |  |  | S |  |  | Utilizar o código 55 para identificação da NF-e, emitida em substituição ao modelo 1 ou 1A. |  |  |
| B06 |  |  | serie |  |  | Série do Documento Fiscal |  |  | 3 |  |  | N |  |  |  |  |  |  |  |  |
| B07 |  |  | nNF |  |  | Número do Documento Fiscal |  |  | 9 |  |  | N |  |  | S |  |  | 1 – 999999999 |  |  |
| B08 |  |  | dEmi |  |  | Data de emissão do Documento Fiscal |  |  |  |  |  | D |  |  | S |  |  | Formato “AAAA-MM-DD” |  |  |
| B09 |  |  | dSaiEnt |  |  | Data de Saída ou da Entrada da Mercadoria/Produto |  |  |  |  |  | D |  |  |  |  |  | Formato "AAAA-MM-DD" |  |  |
| B10 |  |  | tpNF |  |  | Tipo do Documento Fiscal |  |  | 1 |  |  | N |  |  | S |  |  | 0-entrada / 1-saída |  |  |
| B11 |  |  | cMunFG |  |  | Código do Município de Ocorrência do Fato Gerador |  |  | 7 |  |  | N |  |  | S |  |  | Utilizar a Tabela do IBGE |  |  |
| B12 |  |  | refNF |  |  | Chave de acesso das NF- e referenciadas |  |  | 43 |  |  | N |  |  |  |  |  | Chave de acesso compostas por Código da UF (tabela IBGE) + AAMM da emissão + CNPJ do Emitente + modelo, série e número da NF-e Referenciada + Código Numérico. Múltiplas Ocorrências (ilimitado) |  |  |
| B13 |  |  | tpImp |  |  | Formato de Impressão do DANFE |  |  | 1 |  |  | N |  |  | S |  |  | 1-Retrato/ 2-Paisagem |  |  |
| B14 |  |  | tpEmis |  |  | Forma de Emissão da NF-e |  |  | 1 |  |  | C |  |  | S |  |  | N-Normal/ C-Contingência |  |  |

Pág. 36 / 64


<!-- página 37 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

1.1.2 Identificação do Emitente

| # |  |  | Campo |  | Descrição |  | Tam Max |  |  | Tipo |  |  | Obrig |  |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | C01 |  |  | emit | Emitente |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
| C02 |  |  | CNPJ |  | CNPJ do Emitente |  | 14 |  |  | N |  |  | S |  |  |  |  |  |
| C03 |  |  | xNome |  | Razão Social ou Nome do Emitente |  |  |  |  | C |  |  | S |  |  |  |  |  |
| C04 |  |  | xFant |  | Nome fantasia |  |  |  |  | C |  |  |  |  |  |  |  |  |
|  | C05 |  |  | ender | Endereço do Emitente |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
| C06 |  |  | xLgr |  | Logradouro |  |  |  |  | C |  |  | S |  |  |  |  |  |
| C07 |  |  | nro |  | Número |  |  |  |  | C |  |  | S |  |  |  |  |  |
| C08 |  |  | xCpl |  | Complemento |  |  |  |  | C |  |  |  |  |  |  |  |  |
| C09 |  |  | xBairro |  | Bairro |  |  |  |  | C |  |  | S |  |  |  |  |  |
| C10 |  |  | cMun |  | Código do município |  | 7 |  |  | N |  |  | S |  |  | Utilizar a Tabela do IBGE |  |  |
| C11 |  |  | xMun |  | Nome do município |  |  |  |  | C |  |  | S |  |  |  |  |  |
| C12 |  |  | UF |  | Sigla da UF |  | 2 |  |  | C |  |  | S |  |  |  |  |  |
| C13 |  |  | CEP |  | Código do CEP |  | 8 |  |  | N |  |  |  |  |  |  |  |  |
| C14 |  |  | cPais |  | Código do País |  | 4 |  |  | N |  |  |  |  |  |  |  |  |
| C15 |  |  | xPais |  | Nome do País |  |  |  |  | C |  |  |  |  |  |  |  |  |
| C16 |  |  | fone |  | Telefone |  | 10 |  |  | N |  |  |  |  |  |  |  |  |
| C17 |  |  | IE |  | IE |  | 14 |  |  | C |  |  | S |  |  |  |  |  |
| C18 |  |  | IEST |  | IE do Substituto Tributário |  | 14 |  |  | C |  |  |  |  |  |  |  |  |
| C19 |  |  | IM |  | Inscrição Municipal |  | 15 |  |  | C |  |  |  |  |  |  |  |  |

1.1.3 Identificação do Fisco Emitente da NF-e

| # |  |  | Campo |  | Descrição | Tam Max | Tipo | Obrig | Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | D01 |  |  | avulsa |  | xxx | xxx | xxx |  |
| D02 |  |  | CNPJ |  | CNPJ do Órgão emitente | 14 | N |  |  |
| D03 |  |  | xOrgao |  | Órgão emitente |  | C |  |  |
| D04 |  |  | matr |  | Matrícula do agente |  | C |  |  |
| D05 |  |  | xAgente |  | Nome do agente |  | C |  |  |
| D06 |  |  | fone |  | Telefone | 10 | N |  |  |
| D07 |  |  | UF |  | Sigla da UF | 2 | C |  |  |
| D08 |  |  | nDAR |  | Número do Documento de Arrecadação de Receita |  | C |  |  |
| D09 |  |  | dEmi |  | Data de emissão do DAR |  | D |  | AAAA-MM-DD |
| D10 |  |  | vDAR |  | Valor Total constante no Documento de arrecadação de Receita | 15 | N |  | 13.2 |
| D11 |  |  | repEmi |  | Repartição Fiscal emitente |  | C |  |  |

Observação: Quadro para uso exclusivo do Fisco 1.1.4 Identificação do Destinatário/Remetente

| # |  |  | Campo |  | Descrição | Tam Max | Tipo | Obrig | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | E01 |  |  | dest | Destinatário/Remetente | xxx | xxx | xxx |  |  |
| E02 |  |  | CNPJ |  | 1:CNPJ do destinatário/remetente | 14 | N | S | Obrigatório se pessoa Jurídica |  |
| E03 |  |  | CPF |  | 2:CPF do destinatário/remetente | 11 | N | S | Obrigatório se pessoa Física |  |
| E04 |  |  | xNome |  | Razão Social ou nome do destinatário |  | C | S |  |  |

Pág. 37 / 64


<!-- página 38 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  | E05 | ender | Endereço |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E06 |  | xLgr | Logradouro |  |  |  |  | C |  |  | S |  |  |  |  |  |
| E07 |  | nro | Número |  |  |  |  | C |  |  | S |  |  |  |  |  |
| E08 |  | xCpl | Complemento |  |  |  |  | C |  |  |  |  |  |  |  |  |
| E09 |  | xBairro | Bairro |  |  |  |  | C |  |  | S |  |  |  |  |  |
| E10 |  | cMun | Código do município |  | 7 |  |  | N |  |  | S |  |  | Utilizar a Tabela do IBGE |  |  |
| E11 |  | xMun | Nome do município |  |  |  |  | C |  |  | S |  |  |  |  |  |
| E12 |  | UF | Sigla da UF |  | 2 |  |  | C |  |  | S |  |  |  |  |  |
| E13 |  | CEP | Código do CEP |  | 8 |  |  | N |  |  |  |  |  |  |  |  |
| E14 |  | cPais | Código do País |  | 4 |  |  | N |  |  |  |  |  |  |  |  |
| E15 |  | xPais | Nome do País |  |  |  |  | C |  |  | S |  |  | Obrigatório nas operações com o exterior |  |  |
| E16 |  | fone | Telefone |  | 10 |  |  | N |  |  |  |  |  |  |  |  |
| E17 |  | IE | IE |  | 14 |  |  | C |  |  |  |  |  | Obrigatório nas operações com contribuintes do ICMS |  |  |
| E18 |  | ISUF | Inscrição na SUFRAMA |  | 9 |  |  | C |  |  |  |  |  | Obrigatório nas operações com as áreas com benefícios de incentivos fiscais sob controle da SUFRAMA |  |  |

1.1.5 Identificação do Local de Retirada

| # |  | Campo | Descrição |  | Tam Max |  | Tipo |  | Obrig |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | F01 | retirada | Local de Retirada |  | xxx |  | xxx |  | xxx |  |  |  |
| F02 |  | CNPJ | CNPJ |  | 14 |  | N |  |  |  |  |  |
| F03 |  | xLgr | Logradouro |  |  |  | C |  |  |  |  |  |
| F04 |  | nro | Número |  |  |  | C |  |  |  |  |  |
| F05 |  | xCpl | Complemento |  |  |  | C |  |  |  |  |  |
| F06 |  | xBairro | Bairro |  |  |  | C |  |  |  |  |  |
| F07 |  | cMun | Código do município |  | 7 |  | N |  |  |  | Utilizar a Tabela do IBGE |  |
| F08 |  | xMun | Nome do município |  |  |  | C |  |  |  |  |  |
| F09 |  | UF | Sigla da UF |  | 2 |  | C |  |  |  |  |  |

Observação: Informar apenas quando for diferente do endereço do remetente. 1.1.6 Identificação do Local de Entrega

| # |  | Campo |  | Descrição |  | Tam Max |  | Tipo |  | Obrig |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | G01 |  | entrega |  | Local de Entrega |  | xxx |  | xxx |  | xxx |  |  |  |
| G02 |  | CNPJ |  | CNPJ |  | 14 |  | N |  |  |  |  |  |  |
| G03 |  | xLgr |  | Logradouro |  |  |  | C |  |  |  |  |  |  |
| G04 |  | nro |  | Número |  |  |  | C |  |  |  |  |  |  |
| G05 |  | xCpl |  | Complemento |  |  |  | C |  |  |  |  |  |  |
| G06 |  | xBairro |  | Bairro |  |  |  | C |  |  |  |  |  |  |
| G07 |  | cMun |  | Código do município |  | 7 |  | N |  |  |  | Utilizar a Tabela do IBGE |  |  |
| G08 |  | xMun |  | Nome do município |  |  |  | C |  |  |  |  |  |  |
| G09 |  | UF |  | Sigla da UF |  | 2 |  | C |  |  |  |  |  |  |

Observação: Informar apenas quando for diferente do endereço do destinatário.

Pág. 38 / 64


<!-- página 39 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

1.2 Subgrupo de Detalhamento de Produtos e Serviços da NF-e 1.2.1 Produtos e serviços da NF-e

| # |  | Campo |  |  | Descrição |  |  | Tam Max |  |  | Tipo |  |  | Obrig |  |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H01 |  | det |  |  |  |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  | Múltiplas Ocorrências |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | (máximo=900) |  |
| H02 |  | nItem |  |  | Número do item |  |  | 3 |  |  | N |  |  | S |  |  | Campo de “Atributo” 1-990 |  |  |
| H03 |  |  | prod |  |  |  |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
| H04 |  | cProd |  |  | Código do produto ou serviço |  |  |  |  |  | C |  |  | S |  |  | Preencher com CFOP caso se trate de itens não relacionados com mercadorias/produto e que o contribuinte não possua codificação própria Formato ”CFOP9999” |  |  |
| H05 |  | cEAN |  |  | Código EAN |  |  | 13 |  |  | N |  |  |  |  |  | Preencher com código EAN. |  |  |
| H06 |  | xProd |  |  | Descrição do produto ou serviço |  |  | 120 |  |  | C |  |  | S |  |  |  |  |  |
| H07 |  | NCM |  |  | Código NCM (8) + Código EX TIPI(3) |  |  | 11 |  |  | N |  |  |  |  |  |  |  |  |
| H08 |  | genero |  |  | Gênero do Produto ou Serviço |  |  | 2 |  |  | N |  |  |  |  |  | Preencher de acordo com a Tabela de Capítulos da NCM. Em caso de serviço, não incluir a TAG. |  |  |
| H09 |  | CST |  |  | Código da Situação Tributária ICMS |  |  | 3 |  |  | N |  |  | S |  |  |  |  |  |
| H10 |  | CFOP |  |  | Código Fiscal de Operações e Prestações |  |  | 4 |  |  | N |  |  | S |  |  |  |  |  |
| H11 |  | uTrib |  |  | Unidade Tributável |  |  | 6 |  |  | C |  |  | S |  |  |  |  |  |
| H12 |  | uCom |  |  | Unidade Comercial |  |  | 6 |  |  | C |  |  |  |  |  |  |  |  |
| H13 |  | qTrib |  |  | Quantidade Tributável |  |  | 11 |  |  | N |  |  | S |  |  | 8.3 |  |  |
| H14 |  | qCom |  |  | Quantidade Comercial |  |  | 11 |  |  | N |  |  |  |  |  | 8.3 |  |  |
| H15 |  | vProd |  |  | Valor Bruto do Produto ou Serviços |  |  | 15 |  |  | N |  |  | S |  |  | 13.2 |  |  |
| H16 |  | vFrete |  |  | Valor Total do Frete |  |  | 15 |  |  | N |  |  |  |  |  | 13.2 |  |  |
| H17 |  | vSeg |  |  | Valor Total do Seguro |  |  | 15 |  |  | N |  |  |  |  |  | 13.2 |  |  |
| H18 |  | vDesc |  |  | Valor do Desconto |  |  | 15 |  |  | N |  |  | S |  |  | 13.2 |  |  |
| H19 |  | nDIAdi |  |  | Número do Documento de Importação DI/DSI/DA e do Número da Adição (DI/DSI/DA + Adição) |  |  | 13 |  |  | C |  |  |  |  |  |  |  |  |

Informações específicas de produtos e serviços 1.2.1.1 Veículos novos

| # |  | Campo |  |  | Descrição |  |  | Tam Max |  |  | Tipo |  |  | Obrig |  |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| I01 |  |  | veic |  |  | Veículo |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
| I02 |  | tpOp |  |  | Tipo da operação |  |  | 1 |  |  | N |  |  | S |  |  | 1 – Venda concessionária, 2 – Faturamento direto 3 – Venda direta 0 – Outros |  |  |
| I03 |  | chassi |  |  | Chassi do veículo |  |  | 17 |  |  | C |  |  | S |  |  |  |  |  |
| I04 |  | cCor |  |  | Cor |  |  | 4 |  |  | C |  |  | S |  |  | Código de cada |  |  |

Pág. 39 / 64


<!-- página 40 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  | montadora |
| --- | --- | --- | --- | --- | --- | --- |
| I05 | xCor | Descrição da Cor | 40 | C | S |  |
| I06 | pot | Potência Motor | 4 | C | S |  |
| I07 | CM3 | CM3 (Potência) | 4 | C | S |  |
| I08 | pesoL | Peso Líquido | 9 | C | S |  |
| I09 | pesoB | Peso Bruto | 9 | C | S |  |
| I10 | nSerie | Serial (série) | 9 | C | S |  |
| I11 | tpComb | Tipo de combustível | 8 | C | S |  |
| I12 | nMotor | Número de Motor | 21 | C | S |  |
| I13 | CMKG | CMKG | 9 | C | S |  |
| I14 | dist | Distância entre eixos | 4 | C | S |  |
| I15 | RENAVAM | RENAVAM | 9 | N | S |  |
| I16 | anoMod | Ano Modelo de Fabricação | 4 | N | S |  |
| I17 | anoFab | Ano de Fabricação | 4 | N | S |  |
| I18 | tpPint | Tipo de Pintura | 1 | C | S |  |
| I19 | tpVeic | Tipo de Veículo | 2 | N | S | Utilizar Tabela RENAVAM |
| I20 | espVeic | Espécie de Veículo | 1 | N | S | Utilizar Tabela RENAVAM |
| I21 | VIN | Condição do VIN | 1 | C | S | VIN (Vehicle Identification Number) |
| I22 | condVeic | Condição do Veículo | 1 | N | S | 1-Acabado; 2- Inacabado; 3-Semi- acabado |
| I23 | cMod | Código Marca Modelo | 6 | N | S | Utilizar Tabela RENAVAM |

1.2.1.2 Medicamentos

| # | Campo | Descrição | Tam Max | Tipo | Obrig | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J01 | med | Medicamento | xxx | xxx | xxx |  | Múltiplas Ocorrências |
|  |  |  |  |  |  |  | (ilimitado) |
| J02 | nLote | Número do Lote do medicamento | 10 | N | S |  |  |
| J03 | dVal | Data de validade |  | D | S | AAAA-MM-DD |  |
| J04 | vPMC | Preço máximo consumidor | 15 | N | S | 13.2 |  |

1.2.1.3 Armamentos

| # |  | Campo | Descrição | Tam Max | Tipo | Obrig | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | K01 | arma | Armamento | xxx | xxx | xxx |  | Múltiplas |
|  |  |  |  |  |  |  |  | Ocorrências |
|  |  |  |  |  |  |  |  | (ilimitado) |
| K02 |  | tpArma | Indicador do tipo de arma de fogo | 1 | N | S | 0 - Uso permitido 1 - Uso restrito |  |
| K03 |  | nSerie | Número de série da arma | 9 | N | S |  |  |
| K04 |  | nCano | Número de série do cano | 9 | N | S |  |  |
| K05 |  | descr | Descrição completa da arma, compreendendo: calibre, marca, capacidade, tipo de funcionamento, comprimento e demais elementos que permitam a sua perfeita identificação. | 256 | C | S |  |  |

Tributos Incidentes no Produto ou Serviço 1.2.2 ICMS da Operação Própria

Pág. 40 / 64


<!-- página 41 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # |  |  | Campo |  | Descrição |  | Tam Max |  |  | Tipo |  | Obrig | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | L01 |  | imposto |  | Impostos |  |  | xxx |  | xxx |  | xxx |  |  |
|  | L02 |  | ICMS |  | ICMS |  |  | xxx |  | xxx |  | xxx |  |  |
| L03 |  |  | modBC |  | Modalidade de determinação da BC do ICMS |  | 1 |  |  | N |  | S | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação |  |
| L04 |  |  | pRedBC |  | % da Redução de BC |  | 5 |  |  | N |  |  | 3.2 |  |
| L05 |  |  | vBC |  | Valor da BC do ICMS |  | 15 |  |  | N |  | S | 13.2 |  |
| L06 |  |  | pICMS |  | Alíquota do imposto |  | 5 |  |  | N |  | S | 3.2 |  |
| L07 |  |  | vICMS |  | Valor do ICMS |  | 15 |  |  | N |  | S | 13.2 |  |

1.2.3 ICMS da Substituição Tributária

| # |  | Campo | Descrição |  | Tam Max |  | Tipo | Obrig | Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | M01 | ICMSST |  | ICMS Substituição |  | xxx | xxx | xxx |  |
|  |  |  |  | Tributária |  |  |  |  |  |
| M02 |  | modBC | Modalidade de determinação da BC do ICMS |  | 1 |  | N |  | 0 – Preço tabelado ou máx. sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |
| M03 |  | pMVA | Percentual da margem de valor Adicionado |  | 5 |  | N |  | 3.2 |
| M04 |  | pRedBC | Percentual da Redução de BC |  | 5 |  | N |  | 3.2 |
| M05 |  | vBC | Valor da BC do ICMS ST |  | 15 |  | N |  | 13.2 |
| M06 |  | pICMS | Alíquota do imposto |  | 5 |  | N |  | 3.2 |
| M07 |  | vICMS | Valor do ICMS ST |  | 15 |  | N |  | 13.2 |

Observação: Informar apenas quando o item for sujeito a Substituição Tributária. 1.2.4 IPI – Imposto sobre Produtos Industrializados

| # |  | Campo |  | Descrição |  |  | Tam Max |  |  | Tipo |  |  | Obrig |  |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | N01 | IPI |  |  | IPI |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
| N02 |  | modBC |  | Modalidade de determinação da BC do IPI |  |  | 1 |  |  | N |  |  |  |  |  | 1 - alíquota 2 – Valor por unidade |  |  |
| N03 |  | clEnq |  | Classe de enquadramento do IPI para Cigarros e Bebidas |  |  | 5 |  |  | C |  |  |  |  |  |  |  |  |
| N04 |  | CNPJProd |  | CNPJ do produtor da mercadoria, quando diferente do emitente. Somente para os casos de exportação direta ou indireta. |  |  | 14 |  |  | N |  |  |  |  |  |  |  |  |
| N05 |  | cSelo |  | Código do selo de controle IPI |  |  |  |  |  | C |  |  |  |  |  | Tabela fornecida pela RFB |  |  |
| N06 |  | qSelo |  | Quantidade de selo de controle |  |  | 12 |  |  | N |  |  |  |  |  |  |  |  |
| N07 |  | CST |  | Código da situação tributária |  |  | 2 |  |  | C |  |  |  |  |  | Tabela a ser criada pela |  |  |

Pág. 41 / 64


<!-- página 42 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  | do IPI |  |  |  | RFB; |
| --- | --- | --- | --- | --- | --- | --- |
| N08 | cEnq | Código de Enquadramento Legal do IPI | 3 | C |  | Tabela a ser criada pela RFB; |
| N09 | vBC | Valor da BC do IPI | 15 | N |  | 13.2 |
| N10 | vUnid | Valor por Unidade Tributável | 15 | N |  | 13.2 Informar o valor do imposto Pauta por unidade de medida. Informar zero para os casos ad valorem. |
| N11 | qUnid | Quantidade total na unidade padrão para tributação (somente para os produtos tributados por unidade) | 15 | N |  | 12.3 |
| N12 | pIPI | Alíquota do IPI | 5 | N |  | 3.2 |
| N13 | vIPI | Valor do IPI | 15 | N |  | 13.2 |

Observação: Informar apenas quando o item for sujeito a IPI. 1.2.5 Imposto de Importação

| # |  |  | Campo |  | Descrição |  |  | Tam Max |  |  | Tipo |  | Obrig |  |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | O01 |  |  | II |  | Imposto importação |  |  | xxx |  |  | xxx |  | xxx |  |  |  |  |
| O02 |  |  | vBC |  | Valor da BC do Imposto de Importação |  |  | 15 |  |  | N |  |  |  |  | 13.2 |  |  |
| O03 |  |  | vDespAdu |  | Valor das despesas aduaneiras |  |  | 15 |  |  | N |  |  |  |  | 13.2 |  |  |
| O04 |  |  | vII |  | Valor do Imposto de Importação |  |  | 15 |  |  | N |  |  |  |  | 13.2 |  |  |
| O05 |  |  | vIOF |  | Valor do Imposto sobre Operações Financeiras |  |  | 15 |  |  | N |  |  |  |  | 13.2 |  |  |

Observação: Informar apenas quando o item for sujeito a II. 1.2.6 PIS

| # |  |  | Campo |  |  | Descrição |  | Tam Max |  |  | Tipo |  |  | Obrig |  |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | P01 |  |  | PIS |  | PIS |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
| P02 |  |  | CST |  |  | Código de Situação Tributária do PIS |  | 2 |  |  | N |  |  | S |  |  | 01 – Operação Tributável (base de cálculo = valor da operação alíquota normal (cumulativo/não cumulativo)); 02 - Operação Tributável (base de cálculo = valor da operação (alíquota diferenciada)); 03 - Operação Tributável (base de cálculo = quantidade vendida x alíquota por unidade de produto); 04 - Operação Tributável (tributação monofásica (alíquota zero)); 05 - Operação Tributável (substituição tributária); 06 - Operação Tributável (alíquota zero); 07 - Operação Isenta da Contribuição; 08 - Operação Sem Incidência da |  |  |

Pág. 42 / 64


<!-- página 43 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  | Contribuição; 09 - Operação com Suspensão da Contribuição; 99 - Outras Operações; |
| --- | --- | --- | --- | --- | --- | --- |
| P03 | 1:vBC | Valor da Base de Cálculo do PIS | 15 | N | S | 13.2 |
| P04 | 2:pPIS | Alíquota do PIS (em percentual) | 5 | N | S | 3.2 |
| P05 | 1:qBCProd | Quantidade Vendida | 15 | N | S | 12.3 |
| P06 | 2:vAliqProd | Alíquota do PIS (em reais) | 15 | N | S | 11.4 |
| P07 | vPIS | Valor do PIS | 15 | N | S | 13.2 |

1.2.7 COFINS

| # |  |  | Campo | Descrição | Tam Max | Tipo | Obrig | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Q01 |  | COFINS | COFINS | xxx | xxx | xxx |  |  |
| Q02 |  |  | CST | Código da Situação Tributária da COFINS | 2 | N | S | 01 – Operação Tributável (base de cálculo = valor da operação alíquota normal (cumulativo/não cumulativo)); 02 - Operação Tributável (base de cálculo = valor da operação (alíquota diferenciada)); 03 - Operação Tributável (base de cálculo = quantidade vendida x alíquota por unidade de produto); 04 - Operação Tributável (tributação monofásica (alíquota zero)); 05 - Operação Tributável (substituição tributária); 06 - Operação Tributável (alíquota zero); 07 - Operação Isenta da Contribuição; 08 - Operação Sem Incidência da Contribuição; 09 - Operação com Suspensão da Contribuição; 99 - Outras Operações; |  |
| Q03 |  |  | 1:vBC | Valor da Base de Cálculo da COFINS | 15 | N | S | 13.2 |  |
| Q04 |  |  | 2:pCOFINS | Alíquota da COFINS (em percentual) | 5 | N | S | 3.2 |  |
| Q05 |  |  | 1:qBCProd | Quantidade Vendida | 15 | N | S | 12.3 |  |
| Q06 |  |  | 2:vAliqProd | Alíquota do COFINS (em reais) | 15 | N | S | 11.4 |  |
| Q07 |  |  | vCOFINS | Valor do COFINS | 15 | N | S | 13.2 |  |

1.2.8 Informações Adicionais

| # | Campo | Descrição | Tam Max | Tipo | Obrig | Observação |
| --- | --- | --- | --- | --- | --- | --- |
| R01 | infAdic | Informações Adicionais do Produto | 500 | C |  | Norma referenciada, informações complementares, etc |

1.3 Subgrupo de Valores Totais da NF-e

Pág. 43 / 64


<!-- página 44 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # |  | Campo |  | Descrição |  | Tam Max |  | Tipo |  | Obrig |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | S01 |  | total |  | Totais |  | xxx |  | xxx |  | xxx |  |  |  |
|  | S02 |  | ICMS |  | ICMS |  | xxx |  | xxx |  | xxx |  |  |  |
| S03 |  | vBC |  | Base de Cálculo do ICMS |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S04 |  | vICMS |  | Valor Total do ICMS |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S05 |  | vBCST |  | Base de Cálculo do ICMS ST |  | 15 |  | N |  |  |  | 13.2 |  |  |
| S06 |  | vST |  | Valor Total do ICMS ST |  | 15 |  | N |  |  |  | 13.2 |  |  |
| S07 |  | vProd |  | Valor Total dos produtos e serviços |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S08 |  | vFrete |  | Valor Total do Frete |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S09 |  | vSeg |  | Valor Total do Seguro |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S10 |  | vDesc |  | Valor Total do Desconto |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S11 |  | vII |  | Valor Total do II |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S12 |  | vIPI |  | Valor Total do IPI |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S13 |  | vPIS |  | Valor do PIS |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S14 |  | vCOFINS |  | Valor do COFINS |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S15 |  | vOutro |  | Outras Despesas acessórias |  | 15 |  | N |  | S |  | 13.2 |  |  |
| S16 |  | vNF |  | Valor Total da NF-e |  | 15 |  | N |  | S |  | 13.2 |  |  |
|  | S17 |  | ISSQN |  | ISSQN |  | xxx |  | xxx |  | xxx |  |  |  |
| S18 |  | vServ |  | Valor Total dos Serviços sob não- incidência ou não tributados pelo ICMS |  | 15 |  | N |  |  |  | 13.2 |  |  |
| S19 |  | vBC |  | Base de Cálculo do ISS |  | 15 |  | N |  |  |  | 13.2 |  |  |
| S20 |  | vISS |  | Valor Total do ISS |  | 15 |  | N |  |  |  | 13.2 |  |  |
| S21 |  | vPIS |  | Valor do PIS sobre serviços |  | 15 |  | N |  |  |  | 13.2 |  |  |
| S22 |  | vCOFINS |  | Valor do COFINS sobre serviços |  | 15 |  | N |  |  |  | 13.2 |  |  |

1.4 Subgrupo de Informações do Transportador

| # |  |  | Campo |  | Descrição |  | Tam Max |  | Tipo |  | Obrig |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | T01 |  | transp |  | Transporte |  | xxx |  | xxx |  | xxx |  |  |  |
| T02 |  |  | modFrete |  | Modalidade do frete |  | 1 |  | N |  | S |  | 0 – por conta do emitente; 1 – por conta do destinatário; |  |
|  | T03 |  | transporta |  | Transportador |  | xxx |  | xxx |  | xxx |  |  |  |
| T04 |  |  | 1:CNPJ |  | CNPJ |  | 14 |  | N |  |  |  |  |  |
| T05 |  |  | 2:CPF |  | CPF |  |  |  |  |  |  |  |  |  |
| T06 |  |  | xNome |  | Razão Social ou nome |  |  |  | C |  |  |  |  |  |
| T07 |  |  | IE |  | Inscrição Estadual |  | 14 |  | C |  |  |  |  |  |
| T08 |  |  | xEnder |  | Endereço Completo |  |  |  | C |  |  |  |  |  |
| T09 |  |  | xMun |  | Nome do município |  |  |  | C |  |  |  |  |  |
| T10 |  |  | UF |  | Sigla da UF |  | 2 |  | C |  |  |  |  |  |
|  | T11 |  | veic |  | Veículo |  | xxx |  | xxx |  | xxx |  |  |  |
| T12 |  |  | placa |  | Placa do Veículo |  | 8 |  | C |  |  |  |  |  |
| T13 |  |  | UF |  | Sigla da UF |  | 2 |  | C |  |  |  |  |  |

Pág. 44 / 64


<!-- página 45 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| T14 |  |  | RNTC |  | Registro Nacional de Transportador de Carga (ANTT) |  | 20 |  | C |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | T15 |  | reboque |  | Reboque |  | xxx |  | xxx |  | xxx |  | Múltiplas Ocorrências (máximo=2) |  |
| T16 |  |  | placa |  | Placa do Veículo |  | 8 |  | C |  |  |  |  |  |
| T17 |  |  | UF |  | Sigla da UF |  | 2 |  | C |  |  |  |  |  |
| T18 |  |  | RNTC |  | Registro Nacional de Transportador de Carga (ANTT) |  | 20 |  | C |  |  |  |  |  |
|  | T19 |  | vol |  | Volumes |  | xxx |  | xxx |  | xxx |  | Múltiplas Ocorrências (ilimitado) |  |
| T20 |  |  | qVol |  | Quantidade de volumes transportados |  | 15 |  | N |  |  |  |  |  |
| T21 |  |  | esp |  | Espécie dos volumes transportados |  |  |  | C |  |  |  |  |  |
| T22 |  |  | marca |  | Marca dos volumes transportados |  |  |  | C |  |  |  |  |  |
| T23 |  |  | nVol |  | Numeração dos volumes transportados |  |  |  | C |  |  |  |  |  |
| T24 |  |  | pesoL |  | Peso Líquido (em Kg) |  | 15 |  | N |  |  |  | 12.3 |  |
| T25 |  |  | pesoB |  | Peso Bruto (em Kg) |  | 15 |  | N |  |  |  | 12.3 |  |
| T26 |  |  | nLacre |  | Número dos Lacres |  |  |  | C |  |  |  | Múltiplas Ocorrências (ilimitado) |  |

1.5 Subgrupo de Dados da Cobrança

| # |  | Campo |  | Descrição | Tam Max | Tipo |  | Obrig |  | Observação |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | U01 |  | cobr | Cobrança | xxx |  | xxx |  | xxx |  |  |  |
|  | U02 |  | fat | Fatura | xxx |  | xxx |  | xxx |  |  |  |
| U03 |  | nFat |  | Número da Fatura |  | C |  |  |  |  |  |  |
| U04 |  | vOrig |  | Valor Original da Fatura | 15 | N |  |  |  | 13.2 |  |  |
| U05 |  | vDesc |  | Valor do desconto | 15 | N |  |  |  | 13.2 |  |  |
| U06 |  | vLiq |  | Valor Líquido da Fatura | 15 | N |  |  |  | 13.2 |  |  |
|  | U07 |  | dup | Duplicata | xxx |  | xxx |  | xxx |  | Múltiplas Ocorrências (ilimitado) |  |
| U08 |  | nDup |  | Número da Duplicata |  | C |  |  |  |  |  |  |
| U09 |  | dVenc |  | Data de vencimento |  | D |  |  |  | AAAA-MM-DD |  |  |
| U10 |  | vDup |  | Valor da duplicata | 15 | N |  |  |  | 13.2 |  |  |

1.6 Subgrupo de Informações Adicionais

| # |  | Campo |  | Descrição | Tam Max | Tipo | Obrig | Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | V01 |  | infAdic | Informações Adicionais | xxx | xxx | xxx |  |
| V02 |  | infAdic |  | Informações Adicionais de Interesse do Fisco | 256 | C |  |  |
| V03 |  | infCpl |  | Informações Complementares de interesse do Contribuinte | 5000 | C |  |  |

1.7 Subgrupo de Comércio Exterior

| # | Campo | Descrição | Tam | Tipo | Obrig | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- |

Pág. 45 / 64


<!-- página 46 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  | Max |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | W01 |  | COMEX |  |  | Comércio exterior |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
|  | W02 |  | 1:importa |  |  | Importação |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
| W03 |  | 1:dDi |  |  | Data de Registro da DI/DSI/DA |  |  |  |  |  | D |  |  |  |  |  | AAAA-MM-DD |  |  |
| W04 |  | 1:xLocDesemb |  |  | Local de desembaraço |  |  |  |  |  | C |  |  |  |  |  |  |  |  |
| W05 |  | 1:UFDesemb |  |  | Sigla da UF onde ocorreu o Desembaraço Aduaneiro |  |  | 2 |  |  | C |  |  |  |  |  |  |  |  |
| W06 |  | 1:dDesemb |  |  | Data do Desembaraço Aduaneiro |  |  |  |  |  | D |  |  |  |  |  | AAAA-MM-DD |  |  |
|  | W07 |  | 2:exporta |  |  | Exportação |  |  | xxx |  |  | xxx |  |  | xxx |  |  |  |  |
| W08 |  | 2:UFEmbarq |  |  | Sigla da UF onde ocorrerá o Embarque dos produtos |  |  | 2 |  |  | C |  |  |  |  |  |  |  |  |
| W09 |  | 2:xLocEmbarq |  |  | Local onde ocorrerá o Embarque dos produtos |  |  |  |  |  | C |  |  |  |  |  |  |  |  |

Observação: Informar apenas quando houver operações de Comércio Exterior. 2 Grupo da Assinatura Digital

| # | Campo | Descrição | Tipo | Observação |
| --- | --- | --- | --- | --- |
| Informação da Assinatura |  |  |  |  |
| 1 | Signature | Assinatura XML da NF-e Segundo o Padrão XML Digital Signature | XML |  |

OBSERVAÇÕES:

O tamanho máximo dos campos Tipo “C”, quando não especificado, é 60 posições; Os campos que se referem a códigos de municípios devem utilizar a Tabela de Municípios mantida pelo IBGE; Os campos que se referem a códigos de países devem utilizar a Tabela de Países mantida pelo Banco Central do Brasil; Se o campo for opcional e a informação for zero ou vazio, a TAG deste campo não deverá constar no arquivo da NF-e; A Chave de acesso da NFe tem o seguinte leiaute:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| 1 | UF | Código da UF do emitente do Documento Fiscal | 2 | N | Utilizar a Tabela do IBGE |
| 2 | mesEmis | Ano e Mês de emissão da NF-e |  |  | AAMM da emissão da NF-e |
| 3 | CNPJ | CNPJ do emitente | 14 | N |  |
| 4 | mod | Modelo do Documento Fiscal | 2 | C | Utilizar o código 55 para identificação da NF-e, emitida em substituição ao modelo 1 ou 1A. |
| 5 | serie | Série do Documento | 3 | N |  |

Pág. 46 / 64


<!-- página 47 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  | Fiscal |  |  |  |
| --- | --- | --- | --- | --- | --- |
| 6 | nNF | Número do Documento Fiscal | 9 | N | 1 – 999999999 |
| 7 | cNF | Código Numérico que compõe a Chave de Acesso | 9 | N | Número Aleatório gerado pelo Emitente da NF-e |

Pág. 47 / 64


<!-- página 48 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

11. Anexo II

Anexo II DANFE CONTROLE DO FISCO

<!-- figura 3cfb014a940e -->

> **[Figura, página 48, descrita em texto a partir da imagem]**
>
> Exemplo: Código de barras bidimensional
>
> Código de barras bidimensional (padrão empilhado, tipo PDF417[?]) de exemplo, sem texto junto.

Documento Auxiliar da

Identificação do emitente

NOTA FISCAL ELETRÔNICA

(nome ou razão social, endereço, bairro, município,

SAÍDA 1

Logotipo

ENTRADA 2 N.º 000.000.000-FL1/n

<!-- figura 3cccf4bfe597 -->

> **[Figura, página 48, descrita em texto a partir da imagem]**
>
> Modelo: DANFE retrato - primeira folha (FL1/n)
>
> A figura começa no meio do cabeçalho. Blocos de cima para baixo:
>
> 1. **Cabeçalho:** quadro do emitente "(... endereço, bairro, município, UF, telefone/fax e CEP)"; "ENTRADA 2" com quadrícula; "N.º 000.000.000-FL1/n", "SÉRIE 000"; código de barras bidimensional à direita.
> 2. INSCRIÇÃO ESTADUAL; NAT. DA OPERAÇÃO; INSC. ESTADUAL DO SUBST. TRIB.; CNPJ; "CHAVE DE ACESSO DA NF-e - CONSULTA NO SITE: WWW.NFE.GOV.BR" com "00.000.000/0000-00-000.000.000-000-000.000.000".
> 3. **DESTINATÁRIO/REMETENTE:** NOME/RAZÃO SOCIAL; CNPJ/CPF; DATA DA EMISSÃO; ENDEREÇO; BAIRRO/DISTRITO; CEP; DATA DA ENTRADA; MUNICÍPIO; FONE/FAX; UF; IMSCRIÇÃO ESTADUAL (grafia da figura); HORA DE SAÍDA.
> 4. **FATURA.**
> 5. **CÁLCULO DO IMPOSTO:** BASE DE CÁLCULO DO ICMS; VALOR DO ICMS; BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO; VALOR DO ICMS SUBSTITUIÇÃO; VALOR TOTAL DOS PRODUTOS; VALOR DO FRETE; VALOR DO SEGURO; DESCONTO; OUTRAS DESPESAS ACESSÓRIAS; VALOR DO IPI; VALOR TOTAL DA NOTA.
> 6. **TRANSPORTADOR/VOLUMES TRANSPORTADOS:** RAZÃO SOCIAL; FRETE POR CONTA (1 - EMITENTE, 2 - DESTINATÁRIO, com quadrícula); CÓDIGO ANTT; PLACA DO VEÍCULO; UF; CNPJ/CPF; ENDEREÇO; MUNICÍPIO; UF; INSCRIÇÃO ESTADUAL; QUANTIDADE; ESPÉCIE; MARCA; NUMERAÇÃO; PESO BRUTO; PESO LÍQUIDO.
> 7. **DADOS DO PRODUTO** (colunas): CÓD.PROD.; DESCRIÇÃO DO PRODUTO / SERVIÇOS; NCM/SH; CST; CFOP; UNIDADE; QUANTIDADE; V. UNITÁRIO; V. TOTAL; BC ICMS; V. ICMS; V.IPI; ALIQ. ICMS; ALÍQ. IPI.
> 8. **CÁLCULO DO ISSQN:** VALOR TOTAL DOS SERVIÇOS; INSCRIÇÃO MUNICIPAL; BASE DE CÁLCULO DO ISSQN; VALOR DO ISSQN.
> 9. **DADOS ADICIONAIS:** INFORMAÇÕES COMPLEMENTARES; RESERVADO AO FISCO.
> 10. **Canhoto** (no rodapé, separado por linha pontilhada): "RECEBEMOS DE (RAZÃO SOCIAL DO EMITENTE) OS PRODUTOS CONSTANTES DA NOTAS FISCAL INDICADA AO LADO"; DATA DE RECEBIMENTO; IDENTIFICAÇÃO E ASSINATURA DO RECEBEDOR; "NF-e Nº. 000.000.000".
>
> Rodapé da página: "Pág. 48 / 64". A figura não traz medidas.

UF, telefone/fax e CEP)

SÉRIE 000

INSCRIÇÃO ESTADUAL NAT. DA OPERAÇÃO INSC. ESTADUAL DO SUBST. TRIB. CNPJ CHAVE DE ACESSO DA NF-e - CONSULTA NO SITE: WWW.NFE.GOV.BR

00.000.000/0000-00-000.000.000-000-000.000.000

DESTINATÁRIO/REMETENTE

NOME/RAZÃO SOCIAL CNPJ/CPF DATA DA EMISSÃO

ENDEREÇO BAIRRO/DISTRITO CEP DATA DA ENTRADA

MUNICÍPIO FONE/FAX UF IMSCRIÇÃO ESTADUAL HORA DE SAÍDA

FATURA

CÁLCULO DO IMPOSTO

BASE DE CÁLCULO DO ICMS VALOR DO ICMS BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO VALOR DO ICMS SUBSTITUIÇÃO VALOR TOTAL DOS PRODUTOS

VALOR DO FRETE VALOR DO SEGURO DESCONTO OUTRAS DESPESAS ACESSÓRIAS VALOR DO IPI VALOR TOTAL DA NOTA

TRANSPORTADOR/VOLUMES TRANSPORTADOS

RAZÃO SOCIAL FRETE POR CONTA CÓDIGO ANTT PLACA DO VEÍCULO UF CNPJ/CPF

1 - EMITENTE 2 - DESTINATARIO

ENDEREÇO MUNICÍPIO UF INSCRIÇÃO ESTADUAL

QUANTIDADE ESPÉCIE MARCA NUMERAÇÃO PESO BRUTO PESO LÍQUIDO

DADOS DO PRODUTO

| CÓD.PROD, | DESCRIÇÃO DO PRODUTO / SERVIÇOS | NCM/SH | CST | CFOP | UNIDADE | QUANTIDADE | V, UNITÁRIO | V. TOTAL | BC ICMS | V. ICMS | V.IPI | ALIQ. ICMS | ALÍQ. IPI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

CÁLCULO DO I S S Q N

| VALOR TOTAL DOS SERVIÇOS | INSCRIÇÃO MUNICIPAL | BASE DE CÁLCULO DO ISSQN | VALOR DO ISSQN |
| --- | --- | --- | --- |

DADOS ADICIONAIS INFORMAÇÕES COMPLEMENTARES RESERVADO AO FISCO

………………………………………………………………………………………………..

RECEBEMOS DE (RAZÃO SOCIAL DO EMITENTE) OS PRODUTOS CONSTANTES DA NOTAS FISCAL INDICADA AO LADO

NF-e

DATA DE RECEBIMENTO IDENTIFICAÇÃO E ASSINATURA DO RECEBEDOR

Nº. 000.000.000

Pág. 48 / 64


<!-- página 49 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 12a9421e7cb4 -->

> **[Figura, página 49, descrita em texto a partir da imagem]**
>
> Modelo: Anexo II a - folha complementar do DANFE (produtos e cálculo do imposto)
>
> Título: "Anexo II a".
>
> 1. **DADOS DO PRODUTO / SERVIÇOS** (colunas): CÓD.PRODUTO; DESCRIÇÃO DO PRODUTO; NCM/SH; CST; CFOP; UNIDADE; QUANTIDADE; V. UNITÁRIO; V. TOTAL; BC ICMS; V. ICMS; V.IPI; ALIQ. ICMS; ALÍQ. IPI.
> 2. **CÁLCULO DO IMPOSTO:** BASE DE CÁLCULO DO ICMS; VALOR DO ICMS; BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO; VALOR DO ICMS SUBSTITUIÇÃO; VALOR TOTAL DOS PRODUTOS; VALOR DO FRETE; VALOR DO SEGURO; DESCONTO; OUTRAS DESPESAS ACESSÓRIAS; VALOR DO IPI; VALOR TOTAL DA NOTA.

Anexo II a

DADOS DO PRODUTO / SERVIÇOS

| CÓD.PRODUTO |  | DESCRIÇÃO DO PRODUTO |  | NCM/SH |  |  | CST | CFOP |  |  | UNIDADE | QUANTIDADE |  | V, | UNITÁRIO | V. TOTAL |  | BC ICMS |  | V. | ICMS |  | V.IPI |  | ALIQ. ICMS | ALÍQ. IPI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

CÁLCULO DO IMPOSTO

| BASE DE CÁLCULO DO ICMS |  |  |
| --- | --- | --- |
| VALOR DO FRETE | VALOR DO SEGURO | DESCONTO |

| BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO | VALOR DO ICMS SUBSTITUIÇÃO | VALOR TOTAL DOS PRODUTOS |
| --- | --- | --- |
|  | VALOR DO IPI | VALOR TOTAL DA NOTA |

VALOR DO ICMS

OUTRAS DESPESAS ACESSÓRIAS

Pág. 49 / 64


<!-- página 50 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Anexo II b DANFE

<!-- figura 9e73e28aa9bb -->

> **[Figura, página 50, descrita em texto a partir da imagem]**
>
> Exemplo: Código de barras bidimensional
>
> Código de barras bidimensional (padrão empilhado, tipo PDF417[?]) de exemplo, sem texto junto.

Identificação do emitente

Documento Auxiliar da

NOTA FISCAL ELETRÔNICA

(nome ou razão social,

SAÍDA 1

Logotipo

Logotipo

endereço, bairro,

<!-- figura 1c57408aa84e -->

> **[Figura, página 50, descrita em texto a partir da imagem]**
>
> Modelo: DANFE retrato - folha seguinte (FLn/n)
>
> A figura começa no meio do cabeçalho.
>
> 1. **Cabeçalho:** quadro do emitente "(... endereço, bairro, município, UF, telefone/fax e CEP)"; "ENTRADA 2" com quadrícula; "N.º 000.000.000-FLn/n", "SÉRIE 000"; código de barras bidimensional.
> 2. NAT. DA OPERAÇÃO; INSCRIÇÃO ESTADUAL; INSC. EST. DO SUBST. TRIB.; CNPJ; "CHAVE DE ACESSO DA NF-e - CONSULTA NO SITE: WWW.NFE.GOV.BR" com "00.000.000/0000-00-000.000.000-000-000.000.000".
> 3. "DESTINATÁRIO/REMETENTE" (só o título, sem campos).
> 4. **DADOS DO PRODUTO ? SERVIÇOS** (colunas): CÓD.PRODUTO; DESCRIÇÃO DO PRODUTO; NCM/SH; CST; CFOP; UNIDADE; QUANTIDADE; V, UNITÁRIO; V. TOTAL; BC ICMS; V. ICMS; V.IPI; ALIQ. ICMS; ALÍQ. IPI.
> 5. **CÁLCULO DO IMPOSTO:** BASE DE CÁLCULO DO ICMS; VALOR DO ICMS; BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO; VALOR DO ICMS SUBSTITUIÇÃO; VALOR TOTAL DOS PRODUTOS; VALOR DO FRETE; VALOR DO SEGURO; DESCONTO; OUTRAS DESPESAS ACESSÓRIAS; VALOR DO IPI; VALOR TOTAL DA NOTA.
>
> A figura não traz medidas.

ENTRADA 2 N.º 000.000.000-FLn/n

município, UF, telefone/fax e CEP)

SÉRIE 000

INSCRIÇÃO ESTADUAL INSC. EST. DO SUBST. TRIB. CNPJ CHAVE DE ACESSO DA NF-e - CONSULTA NO SITE: WWW.NFE.GOV.BR

NAT. DA OPERAÇÃO

00.000.000/0000-00-000.000.000-000-000.000.000

DESTINATÁRIO/REMETENTE

DADOS DO PRODUTO ? SERVIÇOS

| CÓD.PRODUTO | DESCRIÇÃO DO PRODUTO | NCM/SH | CST | CFOP | UNIDADE | QUANTIDADE | V, UNITÁRIO | V. TOTAL | BC ICMS | V. ICMS | V.IPI | ALIQ. ICMS | ALÍQ. IPI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

CÁLCULO DO IMPOSTO

| BASE DE CÁLCULO DO ICMS |  |  |
| --- | --- | --- |
| VALOR DO FRETE | VALOR DO SEGURO | DESCONTO |

| BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO | VALOR DO ICMS SUBSTITUIÇÃO | VALOR TOTAL DOS PRODUTOS |
| --- | --- | --- |
|  | VALOR DO IPI | VALOR TOTAL DA NOTA |

VALOR DO ICMS

OUTRAS DESPESAS ACESSÓRIAS

Pág. 50 / 64


<!-- página 51 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

12. Anexo III

<!-- figura 052ae990bb52 -->

> **[Figura, página 51, descrita em texto a partir da imagem]**
>
> Modelo: DANFE em paisagem, folha 1 (FL1/n), versão antiga com canhoto embaixo
>
> **Topo**
> - Quadro do emitente: `Logotipo`; `Identificação do emitente` (nome ou razão social, endereço, bairro, município, UF, telefone/fax e CEP)
> - Centro: `DANFE`, "Documento Auxiliar da NOTA FISCAL ELETRÔNICA", `SAÍDA / ENTRADA` com um único quadrado, `N.º 000.000.000 - FL1/n`, `SÉRIE 000`
> - `CONTROLE DO FISCO`: código de barras bidimensional (empilhado)
> - `NAT. DA OPERAÇÃO` | `INSCRIÇÃO ESTADUAL` | `INSC. EST. DO SUBST. TRIBUTÁRIO` | `CNPJ` | `CHAVE DE ACESSO PARA CONSULTA DE AUTENTICIDADE NO SITE WWW.NFE.GOV.BR` com a máscara `00-00.000.000/0000-00-00-000-000.000.000-000.000.000`
>
> **DESTINATÁRIO/REMETENTE**
> - `NOME/RAZÃO SOCIAL` | `CNPJ/CPF` | `DATA DA EMISSÃO`
> - `ENDEREÇO` | `BAIRRO/DISTRITO` | `CEP` | `DATA DE SAÍDA/ENTRADA`
> - `MUNICÍPIO` | `FONE/FAX` | `UF` | `INSCRIÇÃO ESTADUAL` | `HORA DE SAÍDA`
>
> **FATURA** (quadro em branco)
>
> **CÁLCULO DO IMPOSTO**
> - `BASE DE CÁLCULO DO ICMS` | `VALOR DO ICMS` | `BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO` | `VALOR DO ICMS SUBSTITUIÇÃO` | `VALOR TOTAL DOS PRODUTOS`
> - `VALOR DO FRETE` | `VALOR DO SEGURO` | `DESCONTO` | `OUTRAS DESPESAS ACESSÓRIAS` | `VALOR DO IPI` | `VALOR TOTAL DA NOTA`
>
> **TRANSPORTADOR/VOLUMES TRANSPORTADOS**
> - `RAZÃO SOCIAL` | `FRETE POR CONTA` (1-EMITENTE, 2-DESTINATÁRIO, com quadrado) | `CÓDIGO ANTT` | `PLACA DO VEÍCULO` | `UF` | `CNPJ/CPF`
> - `ENDEREÇO` | `MUNICÍPIO` | `UF` | `INSCRIÇÃO ESTADUAL`
> - `QUANTIDADE` | `ESPÉCIE` | `MARCA` | `NÚMERAÇÃO` | `PESO BRUTO` | `PESO LÍQUIDO`
>
> **DADOS DO PRODUTO / SERVIÇOS** (colunas)
> `CÓD.PRODUTO` | `DESCRIÇÃO DOS PRODUTOS / SERVIÇOS` | `NCM/SH` | `CST` | `CFOP` | `UNIDADE` | `QTD` | `V.UNITÁRIO` | `V.TOTAL` | `BC DO ICMS` | `V.ICMS` | `V.IPI` | `ALIQ.ICMS` | `ALIQ.IPI`
>
> **CÁLCULO DO ISSQN**
> `INSCRIÇÃO MUNICIPAL` | `VALOR TOTAL DOS SERVIÇOS` | `BASE DE CÁLCULO DO ISSQN` | `VALOR DO ISSQN`
>
> **DADOS ADICIONAIS**
> `INFORMAÇÕES COMPLEMENTARES` | `RESERVADO AO FISCO`
>
> **Canhoto (rodapé)**
> - `RECEBEMOS DE (RAZÃO SOCIAL DO EMITENTE) OS PRODUTOS CONSTANTES DA NOTAS FISCAL INDICADA AO LADO`
> - `DATA DE RECEBIMENTO` | `IDENTIFICAÇÃO E ASSINATURA DO RECEBEDOR`
> - Quadro à direita: `NF-e`, `Nº 000.000.000`

Pág. 51 / 64


<!-- página 52 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 8fe4a6046e97 -->

> **[Figura, página 52, descrita em texto a partir da imagem]**
>
> Modelo: DANFE em paisagem, meia folha de continuação sem cabeçalho do emitente, com cálculo do imposto
>
> - Faixa do topo: `INSCRIÇÃO ESTADUAL` | `INSCRIÇÃO ESTADUAL DO SUBSTITUTO TRIBUTÁRIO` | `CNPJ` | `CHAVE DE ACESSO PARA CONSULTA DE AUTENTICIDADE NO SITE WWW.NFE.GOV.BR` com a máscara `00-00.000.000/0000-00-000.000.000-000-000.000.000`
> - **DADOS DO PRODUTO** (colunas): `CÓD.PRODUTO` | `DESCRIÇÃO DOS PRODUTOS` | `NBM/SH` | `CST` | `CFOP` | `UNIDADE` | `QUANTIDADE` | `V.UNITÁRIO` | `V.TOTAL` | `BC DO ICMS` | `V.ICMS` | `V.IPI` | `ALIQ.ICMS` | `ALIQ.IPI`
> - **CÁLCULO DO IMPOSTO** (abaixo dos produtos):
>   - `BASE DE CÁLCULO DO ICMS` | `VALOR DO ICMS` | `BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO` | `VALOR DO ICMS SUBSTITUIÇÃO` | `VALOR TOTAL DOS PRODUTOS`
>   - `VALOR DO FRETE` | `VALOR DO SEGURO` | `DESCONTO` | `OUTRAS DESPESAS ACESSÓRIAS` | `VALOR DO IPI` | `VALOR TOTAL DA NOTA`

Pág. 52 / 64


<!-- página 53 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura ac6e1c94c3a5 -->

> **[Figura, página 53, descrita em texto a partir da imagem]**
>
> Modelo: DANFE em paisagem, folha de continuação (FLn/n), versão antiga
>
> **Topo**
> - Quadro do emitente: `Logotipo`; `Identificação do emitente` (nome ou razão social, endereço, bairro, município, UF, telefone/fax e CEP)
> - Centro: `DANFE`, "Documento Auxiliar da NOTA FISCAL ELETRÔNICA", dois quadrados separados: `SAÍDA` e `ENTRADA`; `N.º 000.000.000 - FLn/n`, `SÉRIE 000`
> - `CONTROLE DO FISCO`: código de barras bidimensional (empilhado)
> - `INSCRIÇÃO ESTADUAL` | `INSCRIÇÃO ESTADUAL DO SUBSTITUTO TRIBUTÁRIO` | `CNPJ` | `CHAVE DE ACESSO PARA CONSULTA DE AUTENTICIDADE NO SITE WWW.NFE.GOV.BR` com a máscara `00-00.000.000/0000-00-000.000.000-000-000.000.000`
>
> **DADOS DO PRODUTO** (colunas)
> `CÓD.PRODUTO` | `DESCRIÇÃO DOS PRODUTOS` | `NBM/SH` | `CST` | `CFOP` | `UNIDADE` | `QUANTIDADE` | `V.UNITÁRIO` | `V.TOTAL` | `BC DO ICMS` | `V.ICMS` | `V.IPI` | `ALIQ.ICMS` | `ALIQ.IPI`
>
> **CÁLCULO DO IMPOSTO** (no pé)
> - `BASE DE CÁLCULO DO ICMS` | `VALOR DO ICMS` | `BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO` | `VALOR DO ICMS SUBSTITUIÇÃO` | `VALOR TOTAL DOS PRODUTOS`
> - `VALOR DO FRETE` | `VALOR DO SEGURO` | `DESCONTO` | `OUTRAS DESPESAS ACESSÓRIAS` | `VALOR DO IPI` | `VALOR TOTAL DA NOTA`

Pág. 53 / 64


<!-- página 54 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

13. Anexo IV

13.1 Web Service: NfeRecepcao Método: nfeRecepcaoLote Schema de entrada: enviNFe.xsd (Versão 1.01) Schema de saída: retEnviNFe.xsd (Versão 1.01) WSDL:

&lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;wsdl:definitions xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:tns="http://www.portalfiscal.inf.br/nfe/wsdl/NfeRecepcao" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeRecepcao" name="NfeRecepcao"&gt; &lt;wsdl:types&gt; &lt;xsd:schema targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeRecepcao"&gt; &lt;xsd:element name="nfeRecepcaoLoteResponse" type="xsd:string"/&gt; &lt;xsd:element name="nfeRecepcaoLoteRequest" type="xsd:string"/&gt; &lt;/xsd:schema&gt; &lt;/wsdl:types&gt; &lt;wsdl:message name="nfeRecepcaoLoteResponse"&gt; &lt;wsdl:part name="nfeRecepcaoLoteResponse" element="tns:nfeRecepcaoLoteResponse"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:message name="nfeRecepcaoLoteRequest"&gt; &lt;wsdl:part name="nfeRecepcaoLoteRequest" element="tns:nfeRecepcaoLoteRequest"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:portType name="NfeRecepcao"&gt; &lt;wsdl:operation name="nfeRecepcaoLote"&gt; &lt;wsdl:input message="tns:nfeRecepcaoLoteRequest"/&gt; &lt;wsdl:output message="tns:nfeRecepcaoLoteResponse"/&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:portType&gt; &lt;wsdl:binding name="NfeRecepcaoSOAP" type="tns:NfeRecepcao"&gt; &lt;soap:binding style="document" transport="http://schemas.xmlsoap.org/soap/http"/&gt; &lt;wsdl:operation name="nfeRecepcaoLote"&gt; &lt;soap:operation/&gt; &lt;wsdl:input&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:input&gt; &lt;wsdl:output&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:output&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:binding&gt; &lt;wsdl:service name="NfeRecepcao"&gt; &lt;wsdl:port name="NfeRecepcaoSOAP" binding="tns:NfeRecepcaoSOAP"&gt; &lt;soap:address location="endereço do Web Service de cada UF"/&gt; &lt;/wsdl:port&gt; &lt;/wsdl:service&gt; &lt;/wsdl:definitions&gt;

Pág. 54 / 64


<!-- página 55 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

13.2 Web Service: NfeRetRecepcao Método: nfeRetRecepcao Schema de entrada: consReciNFe.xsd (Versão 1.01) Schema de saída: retConsReciNFe.xsd (Versão 1.01) WSDL:

&lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;wsdl:definitions xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:tns="http://www.portalfiscal.inf.br/nfe/wsdl/NfeRetRecepcao" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeRetRecepcao" name="NfeRetRecepcao"&gt; &lt;wsdl:types&gt; &lt;xsd:schema targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeRetRecepcao"&gt; &lt;xsd:element name="nfeRetRecepcaoResponse" type="xsd:string"/&gt; &lt;xsd:element name="nfeRetRecepcaoRequest" type="xsd:string"/&gt; &lt;/xsd:schema&gt; &lt;/wsdl:types&gt; &lt;wsdl:message name="nfeRetRecepcaoResponse"&gt; &lt;wsdl:part name="nfeRetRecepcaoResponse" element="tns:nfeRetRecepcaoResponse"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:message name="nfeRetRecepcaoRequest"&gt; &lt;wsdl:part name="nfeRetRecepcaoRequest" element="tns:nfeRetRecepcaoRequest"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:portType name="NfeRetRecepcao"&gt; &lt;wsdl:operation name="nfeRetRecepcao"&gt; &lt;wsdl:input message="tns:nfeRetRecepcaoRequest"/&gt; &lt;wsdl:output message="tns:nfeRetRecepcaoResponse"/&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:portType&gt; &lt;wsdl:binding name="NfeRetRecepcaoSOAP" type="tns:NfeRetRecepcao"&gt; &lt;soap:binding style="document" transport="http://schemas.xmlsoap.org/soap/http"/&gt; &lt;wsdl:operation name="nfeRetRecepcao"&gt; &lt;soap:operation/&gt; &lt;wsdl:input&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:input&gt; &lt;wsdl:output&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:output&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:binding&gt; &lt;wsdl:service name="NfeRetRecepcao"&gt; &lt;wsdl:port name="NfeRetRecepcaoSOAP" binding="tns:NfeRetRecepcaoSOAP"&gt; &lt;soap:address location="endereço do Web Service de cada UF"/&gt; &lt;/wsdl:port&gt; &lt;/wsdl:service&gt; &lt;/wsdl:definitions&gt;

Pág. 55 / 64


<!-- página 56 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

13.3 Web Service: NfeCancelamento Método: nfeCancelamentoNF Schema de entrada: cancNFe.xsd (Versão 1.01) Schema de saída: retCancNFe.xsd (Versão 1.01) WSDL:

&lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;wsdl:definitions xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:tns="http://www.portalfiscal.inf.br/nfe/wsdl/NfeCancelamento" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeCancelamento" name="NfeCancelamento"&gt; &lt;wsdl:types&gt; &lt;xsd:schema targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeCancelamento"&gt; &lt;xsd:element name="nfeCancelamentoNFResponse" type="xsd:string"/&gt; &lt;xsd:element name="nfeCancelamentoNFRequest" type="xsd:string"/&gt; &lt;/xsd:schema&gt; &lt;/wsdl:types&gt; &lt;wsdl:message name="nfeCancelamentoNFResponse"&gt; &lt;wsdl:part name="nfeCancelamentoNFResponse" element="tns:nfeCancelamentoNFResponse"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:message name="nfeCancelamentoNFRequest"&gt; &lt;wsdl:part name="nfeCancelamentoNFRequest" element="tns:nfeCancelamentoNFRequest"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:portType name="NfeCancelamento"&gt; &lt;wsdl:operation name="nfeCancelamentoNF"&gt; &lt;wsdl:input message="tns:nfeCancelamentoNFRequest"/&gt; &lt;wsdl:output message="tns:nfeCancelamentoNFResponse"/&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:portType&gt; &lt;wsdl:binding name="NfeCancelamentoSOAP" type="tns:NfeCancelamento"&gt; &lt;soap:binding style="document" transport="http://schemas.xmlsoap.org/soap/http"/&gt; &lt;wsdl:operation name="nfeCancelamentoNF"&gt; &lt;soap:operation/&gt; &lt;wsdl:input&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:input&gt; &lt;wsdl:output&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:output&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:binding&gt; &lt;wsdl:service name="NfeCancelamento"&gt; &lt;wsdl:port name="NfeCancelamentoSOAP" binding="tns:NfeCancelamentoSOAP"&gt; &lt;soap:address location="endereço do Web Service de cada UF"/&gt; &lt;/wsdl:port&gt; &lt;/wsdl:service&gt;

Pág. 56 / 64


<!-- página 57 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

13.4 Web Service: NfeIutilizacao Método: nfeInutilizacaoNF Schema de entrada: inutNFe.xsd (Versão 1.01) Schema de saída: retInutNFe.xsd (Versão 1.01) WSDL:

&lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;wsdl:definitions xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:tns="http://www.portalfiscal.inf.br/nfe/wsdl/NfeInutilizacao" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeInutilizacao" name="NfeInutilizacao"&gt; &lt;wsdl:types&gt; &lt;xsd:schema targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeInutilizacao"&gt; &lt;xsd:element name="nfeInutilizacaoNFResponse" type="xsd:string"/&gt; &lt;xsd:element name="nfeInutilizacaoNFRequest" type="xsd:string"/&gt; &lt;/xsd:schema&gt; &lt;/wsdl:types&gt; &lt;wsdl:message name="nfeInutilizacaoNFResponse"&gt; &lt;wsdl:part name="nfeInutilizacaoNFResponse" element="tns:nfeInutilizacaoNFResponse"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:message name="nfeInutilizacaoNFRequest"&gt; &lt;wsdl:part name="nfeInutilizacaoNFRequest" element="tns:nfeInutilizacaoNFRequest"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:portType name="NfeInutilizacao"&gt; &lt;wsdl:operation name="nfeInutilizacaoNF"&gt; &lt;wsdl:input message="tns:nfeInutilizacaoNFRequest"/&gt; &lt;wsdl:output message="tns:nfeInutilizacaoNFResponse"/&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:portType&gt; &lt;wsdl:binding name="NfeInutilizacaoSOAP" type="tns:NfeInutilizacao"&gt; &lt;soap:binding style="document" transport="http://schemas.xmlsoap.org/soap/http"/&gt; &lt;wsdl:operation name="nfeInutilizacaoNF"&gt; &lt;soap:operation/&gt; &lt;wsdl:input&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:input&gt; &lt;wsdl:output&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:output&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:binding&gt; &lt;wsdl:service name="NfeInutilizacao"&gt; &lt;wsdl:port name="NfeInutilizacaoSOAP" binding="tns:NfeInutilizacaoSOAP"&gt; &lt;soap:address location="endereço do Web Service de cada UF"/&gt; &lt;/wsdl:port&gt; &lt;/wsdl:service&gt;

Pág. 57 / 64


<!-- página 58 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

13.5 Web Service: NfeConsulta Método: nfeConsultaNF Schema de entrada: consSitNFe.xsd (Versão 1.01) Schema de saída: retConsSitNFe.xsd (Versão 1.01) WSDL:

&lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;wsdl:definitions xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:tns="http://www.portalfiscal.inf.br/nfe/wsdl/NfeConsulta" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeConsulta" name="NfeConsulta"&gt; &lt;wsdl:types&gt; &lt;xsd:schema targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeConsulta"&gt; &lt;xsd:element name="nfeConsultaNFResponse" type="xsd:string"/&gt; &lt;xsd:element name="nfeConsultaNFRequest" type="xsd:string"/&gt; &lt;/xsd:schema&gt; &lt;/wsdl:types&gt; &lt;wsdl:message name="nfeConsultaNFResponse"&gt; &lt;wsdl:part name="nfeConsultaNFResponse" element="tns:nfeConsultaNFResponse"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:message name="nfeConsultaNFRequest"&gt; &lt;wsdl:part name="nfeConsultaNFRequest" element="tns:nfeConsultaNFRequest"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:portType name="NfeConsulta"&gt; &lt;wsdl:operation name="nfeConsultaNF"&gt; &lt;wsdl:input message="tns:nfeConsultaNFRequest"/&gt; &lt;wsdl:output message="tns:nfeConsultaNFResponse"/&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:portType&gt; &lt;wsdl:binding name="NfeConsultaSOAP" type="tns:NfeConsulta"&gt; &lt;soap:binding style="document" transport="http://schemas.xmlsoap.org/soap/http"/&gt; &lt;wsdl:operation name="nfeConsultaNF"&gt; &lt;soap:operation/&gt; &lt;wsdl:input&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:input&gt; &lt;wsdl:output&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:output&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:binding&gt; &lt;wsdl:service name="NfeConsulta"&gt; &lt;wsdl:port name="NfeConsultaSOAP" binding="tns:NfeConsultaSOAP"&gt; &lt;soap:address location="endereço do Web Service de cada UF"/&gt; &lt;/wsdl:port&gt; &lt;/wsdl:service&gt; &lt;/wsdl:definitions&gt;

Pág. 58 / 64


<!-- página 59 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

13.6 Web Service: NfeStatusServico Método: nfeStatusServicoNF Schema de entrada: consStatServ.xsd (Versão 1.01) Schema de saída: retConsStatServ.xsd (Versão 1.01) WSDL:

&lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;wsdl:definitions xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:tns="http://www.portalfiscal.inf.br/nfe/wsdl/NfeStatusServico" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeStatusServico" name="NfeStatusServico"&gt; &lt;wsdl:types&gt; &lt;xsd:schema targetNamespace="http://www.portalfiscal.inf.br/nfe/wsdl/NfeStatusServico"&gt; &lt;xsd:element name="nfeStatusServicoNFResponse" type="xsd:string"/&gt; &lt;xsd:element name="nfeStatusServicoNFRequest" type="xsd:string"/&gt; &lt;/xsd:schema&gt; &lt;/wsdl:types&gt; &lt;wsdl:message name="nfeStatusServicoNFResponse"&gt; &lt;wsdl:part name="nfeStatusServicoNFResponse" element="tns:nfeStatusServicoNFResponse"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:message name="nfeStatusServicoNFRequest"&gt; &lt;wsdl:part name="nfeStatusServicoNFRequest" element="tns:nfeStatusServicoNFRequest"/&gt; &lt;/wsdl:message&gt; &lt;wsdl:portType name="NfeStatusServico"&gt; &lt;wsdl:operation name="nfeStatusServicoNF"&gt; &lt;wsdl:input message="tns:nfeStatusServicoNFRequest"/&gt; &lt;wsdl:output message="tns:nfeStatusServicoNFResponse"/&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:portType&gt; &lt;wsdl:binding name="NfeStatusServicoSOAP" type="tns:NfeStatusServico"&gt; &lt;soap:binding style="document" transport="http://schemas.xmlsoap.org/soap/http"/&gt; &lt;wsdl:operation name="nfeStatusServicoNF"&gt; &lt;soap:operation/&gt; &lt;wsdl:input&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:input&gt; &lt;wsdl:output&gt; &lt;soap:body use="literal"/&gt; &lt;/wsdl:output&gt; &lt;/wsdl:operation&gt; &lt;/wsdl:binding&gt; &lt;wsdl:service name="NfeStatusServico"&gt; &lt;wsdl:port name="NfeStatusServicoSOAP" binding="tns:NfeStatusServicoSOAP"&gt; &lt;soap:address location="endereço do Web Service de cada UF"/&gt;

&lt;/wsdl:port&gt;

Pág. 59 / 64


<!-- página 60 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

14. Anexo V

<!-- figura 837f83dfe533 -->

> **[Figura, página 60, descrita em texto a partir da imagem]**
>
> Tabela: Leiaute do código de barras bidimensional - header, identificação da NF-e, emitente e destinatário
>
> **1.1.0 Header de identificação do formato**
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 1 | 1 |  | IdBlk1100 | Código Identificador do Header (Bloco 110) | 4 | C | 1 | 4 | 1 | 4 |  | S | Conteúdo deve ser os caracteres 110 (um um zero zero) |
> | 2 | 2 |  | IdLay-out1100 | Caracteres Identificadores de lay-out de Cod. Barra de Nota Fiscal Eletronica | 4 | C | 5 | 8 | 5 | 8 |  | S | Deve conter os caracteres "NF-e" |
> | 3 | 3 |  | versão | Versão do lay-out | 3 | N | 9 | 11 | 9 | 11 |  | S | 1 – 999 (012 significa versão 1.2) |
> | 4 | 4 |  | dVersão | Data de emissão do Documento de aprovação do lay-out | 8 | D | 12 | 19 | 12 | 19 |  | S | AAAAMMDD |
>
> **1.1 Subgrupo Identificação da NF-e**
>
> **1.1.1 Identificação da NF-e**
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 1 | 5 |  | IdBlk1110 | Código Identificador do Bloco 1110 | 4 | C | 1 | 4 | 20 | 23 |  | S | Conteúdo deve ser os caracteres 1110 (um um um zero) |
> | 2 | 6 |  | chNFe | Chave de acesso da NF-e | 43 | N | 5 | 47 | 24 | 66 | S | S | Chave de acesso da NF-e compostas por sigla da UF + AAMM da emissão + CNPJ do Emitente + modelo + série e número da NF-e + Código Numérico |
> | 3 | 7 | B08 | dEmi | Data de emissão do Documento Fiscal |  | D | 48 | 47 | 67 | 66 | S | S | AAAA/MM/DD |
> | 4 | 8 | B09 | dSaidaPrev | Tipo do Documento Fiscal | 1 | N | 48 | 48 | 67 | 67 | S | S | 0-entrada / 1-saída |
> | 5 | 9 | B11 | cMunFG | Código do Município de Ocorrência do Fato Gerador | 7 | N | 49 | 55 | 68 | 74 | S | S | Utilizar a Tabela do IBGE |
>
> **1.1.2 Identificação do Emitente**
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 1 | 10 |  | IdBlk1120 | Código Identificador do Bloco 1120 | 4 | C | 1 | 4 | 75 | 78 |  | S | Conteúdo deve ser os caracteres 1120 (um um dois zero) |
> | 2 | 11 | C02 | CNPJ | CNPJ do Emitente | 14 | N | 5 | 18 | 79 | 92 | S | S |  |
> | 3 | 12 | C03 | CPF | CPF do Emitente | 11 | N | 19 | 29 | 93 | 103 | S | S |  |
> | 4 | 13 | C11 | cMun | Código do município | 7 | N | 30 | 36 | 104 | 110 | S | S | Utilizar a Tabela do IBGE |
> | 5 | 14 | C13 | UF | Sigla da UF | 2 | C | 37 | 38 | 111 | 112 | S | S |  |
> | 6 | 15 | C15 | cPais | Código do País | 4 | N | 39 | 42 | 113 | 116 |  | S |  |
> | 7 | 16 | C18 | IE | IE | 14 | C | 43 | 56 | 117 | 130 | S | S |  |
> | 8 | 17 | C19 | IEST | IE do Substituto Tributário | 14 | C | 57 | 70 | 131 | 144 |  | S |  |
>
> **1.1.3 Identificação do Destinatário/Remetente**
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 1 | 18 |  | IdBlk1130 | Código Identificador do Bloco 1130 | 4 | C | 1 | 4 | 145 | 148 |  | S | Conteúdo deve ser os caracteres 1130 (um um três zero) |
> | 2 | 19 | E02 | CNPJ | CNPJ do destinatário | 14 | N | 5 | 18 | 149 | 162 | S | S |  |
> | 3 | 20 | E10 | cMun | Código do município | 7 | N | 19 | 25 | 163 | 169 | S | S | Utilizar a Tabela do IBGE |
> | 4 | 21 | E12 | UF | Sigla da UF | 2 | C | 26 | 27 | 170 | 171 | S | S |  |
> | 5 | 22 | E14 | cPais | Código do País | 4 | N | 28 | 31 | 172 | 175 |  | S |  |
> | 6 | 23 | E17 | IE | IE | 14 | C | 32 | 45 | 176 | 189 |  | S |  |
> | 7 | 24 | E18 | IESUF | IE da SUFRAMA | 9 | C | 46 | 54 | 190 | 198 |  | S |  |
>
> **1.2 Subgrupo de Valores Totais da NF-e**: nesta figura só aparece o cabeçalho; as linhas seguem na figura seguinte.

Pág. 60 / 64


<!-- página 61 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura ff87a76bc47f -->

> **[Figura, página 61, descrita em texto a partir da imagem]**
>
> Tabela: Leiaute do código de barras bidimensional - totais, transportador e resumo por CFOP e alíquota
>
> **1.2 Subgrupo de Valores Totais da NF-e** (continuação; o cabeçalho está na figura anterior)
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 1 | 25 |  | IdBlk1200 | Código Identificador do Bloco 1200 | 4 | C | 1 | 4 | 199 | 202 |  | S | Conteúdo deve ser os caracteres 1200 (um dois zero zero) |
> | 2 | 26 | R03 | vBCICMS | Base de Cálculo do ICMS | 15 | N | 5 | 19 | 203 | 217 |  | S |  |
> | 3 | 27 | R04 | vICMS | Valor Total do ICMS | 15 | N | 20 | 34 | 218 | 232 |  | S |  |
> | 4 | 28 | R05 | vBCICMSST | Base de Cálculo do ICMS ST | 15 | N | 35 | 49 | 233 | 247 |  | S |  |
> | 5 | 29 | R06 | vICMSST | Valor Total do ICMS ST | 15 | N | 50 | 64 | 248 | 262 |  | S |  |
> | 6 | 30 | R07 | vProd | Valor Total dos produtos e serviços | 15 | N | 65 | 79 | 263 | 277 |  | S |  |
> | 7 | 31 | R08 | vFrete | Valor Total do Frete | 15 | N | 80 | 94 | 278 | 292 |  | S |  |
> | 8 | 32 | R09 | vSeg | Valor Total do Seguro | 15 | N | 95 | 109 | 293 | 307 |  | S |  |
> | 9 | 33 | R10 | vDesc | Valor Total do Desconto | 15 | N | 110 | 124 | 308 | 322 |  | S |  |
> | 10 | 34 | R11 | vII | Valor Total do II | 15 | N | 125 | 139 | 323 | 337 |  | S |  |
> | 11 | 35 | R12 | vIPI | Valor Total do IPI | 15 | N | 140 | 154 | 338 | 352 |  | S |  |
> | 12 | 36 | R13 | vPIS | Valor do PIS | 15 | N | 155 | 169 | 353 | 367 |  | S |  |
> | 13 | 37 | R14 | vCOFINS | Valor do COFINS | 15 | N | 170 | 184 | 368 | 382 |  | S |  |
> | 14 | 38 | R15 | vOutro | Outras Despesas acessórias | 15 | N | 185 | 199 | 383 | 397 |  | S |  |
> | 15 | 39 | R16 | vtNF | Valor Total da NF-e | 15 | N | 200 | 214 | 398 | 412 |  | S |  |
> | 16 | 40 | R18 | vServ | Valor Total dos Serviços sob não - incidência ou não tributados pelo ICMS | 15 | N | 215 | 229 | 413 | 427 |  | S |  |
> | 17 | 41 | R19 | vBCISS | Base de Cálculo do ISS | 15 | N | 230 | 244 | 428 | 442 |  | S |  |
> | 18 | 42 | R20 | vISS | Valor Total do ISS | 15 | N | 245 | 259 | 443 | 457 |  | S |  |
> | 19 | 43 | R21 | vPIS | Valor do PIS | 15 | N | 260 | 274 | 458 | 472 |  | S |  |
> | 20 | 44 | R22 | vCOFINS | Valor do COFINS | 15 | N | 275 | 289 | 473 | 487 |  | S |  |
>
> **1.3 Subgrupo de Informações do Transportador**
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 1 | 45 |  | IdBlk1300 | Código Identificador do Bloco 1300 | 4 | C | 1 | 4 | 488 | 491 |  | S | Conteúdo deve ser os caracteres 1300 (um três zero zero) |
> | 2 | 46 | S20 | qVol | Quantidade de volumes transportados | 15 | N | 5 | 19 | 492 | 506 |  | S |  |
> | 3 | 47 | S24 | pesoLiq | Peso Líquido (em Kg) | 15 | N | 20 | 34 | 507 | 521 |  | S |  |
> | 4 | 48 | S25 | pesoBruto | Peso Bruto (em Kg) | 15 | N | 35 | 49 | 522 | 536 |  | S |  |
>
> **1.4 Subgrupo de Informações Resumidas de Valores por CFOP e Alíquota**
>
> O bloco continua nas três figuras seguintes.
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 1 | 49 |  | IdBlk1400 | Código Identificador do Bloco 1400 | 4 | C | 1 | 4 | 537 | 540 |  | S | Conteúdo deve ser os caracteres 1400 (um quatro zero zero) |
> | 2 | 50 |  | CFOP | CFOP | 4 | N | 5 | 8 | 541 | 544 |  | S | ocorrência 1 - o resumo de valores por CFOP e alíquota ocorre 14 vêzes. |
> | 3 | 51 |  | vAliq | Alíquota do ICMS | 5 | N | 9 | 13 | 545 | 549 |  | S |  |
> | 4 | 52 |  | vContábil | Valor Contábil | 15 | N | 14 | 28 | 550 | 564 |  | S |  |
> | 5 | 53 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 29 | 43 | 565 | 579 |  | S |  |
> | 6 | 54 |  | vICMS | Valor do ICMS | 15 | N | 44 | 58 | 580 | 594 |  | S |  |
> | 7 | 55 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 59 | 73 | 595 | 609 |  | S |  |
> | 8 | 56 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 74 | 88 | 610 | 624 |  | S |  |
> | 9 | 57 |  | vBCIPI | Valor da BC do IPI | 15 | N | 89 | 103 | 625 | 639 |  | S |  |
> | 10 | 58 |  | vIPI | Valor do IPI | 15 | N | 104 | 118 | 640 | 654 |  | S |  |
> | 11 | 59 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 119 | 133 | 655 | 669 |  | S |  |
> | 12 | 60 |  | vOutrasIPI | Valor de Outroas IPI | 4 | N | 134 | 137 | 670 | 673 |  | S |  |
> | 13 | 61 |  | CFOP | CFOP | 5 | N | 138 | 142 | 674 | 678 |  | S | ocorrência 2 |
> | 14 | 62 |  | vAliq | Alíquota do ICMS | 15 | N | 143 | 157 | 679 | 693 |  | S |  |
> | 15 | 63 |  | vContábil | Valor Contábil | 15 | N | 158 | 172 | 694 | 708 |  | S |  |
> | 16 | 64 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 173 | 187 | 709 | 723 |  | S |  |
> | 17 | 65 |  | vICMS | Valor do ICMS | 15 | N | 188 | 202 | 724 | 738 |  | S |  |

Pág. 61 / 64


<!-- página 62 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 1b753cbf2f2e -->

> **[Figura, página 62, descrita em texto a partir da imagem]**
>
> Tabela: Leiaute do código de barras bidimensional - resumo por CFOP e alíquota (registros 66 a 115, ocorrências 2 a 6)
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 18 | 66 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 203 | 217 | 739 | 753 |  | S |  |
> | 19 | 67 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 218 | 232 | 754 | 768 |  | S |  |
> | 20 | 68 |  | vBCIPI | Valor da BC do IPI | 15 | N | 233 | 247 | 769 | 783 |  | S |  |
> | 21 | 69 |  | vIPI | Valor do IPI | 15 | N | 248 | 262 | 784 | 798 |  | S |  |
> | 22 | 70 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 263 | 277 | 799 | 813 |  | S |  |
> | 23 | 71 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 278 | 292 | 814 | 828 |  | S |  |
> | 24 | 72 |  | CFOP | CFOP | 4 | N | 293 | 296 | 829 | 832 |  | S | ocorrência 3 |
> | 25 | 73 |  | vAliq | Alíquota do ICMS | 5 | N | 297 | 301 | 833 | 837 |  | S |  |
> | 26 | 74 |  | vContábil | Valor Contábil | 15 | N | 302 | 316 | 838 | 852 |  | S |  |
> | 27 | 75 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 317 | 331 | 853 | 867 |  | S |  |
> | 28 | 76 |  | vICMS | Valor do ICMS | 15 | N | 332 | 346 | 868 | 882 |  | S |  |
> | 29 | 77 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 347 | 361 | 883 | 897 |  | S |  |
> | 30 | 78 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 362 | 376 | 898 | 912 |  | S |  |
> | 31 | 79 |  | vBCIPI | Valor da BC do IPI | 15 | N | 377 | 391 | 913 | 927 |  | S |  |
> | 32 | 80 |  | vIPI | Valor do IPI | 15 | N | 392 | 406 | 928 | 942 |  | S |  |
> | 33 | 81 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 407 | 421 | 943 | 957 |  | S |  |
> | 34 | 82 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 422 | 436 | 958 | 972 |  | S |  |
> | 35 | 83 |  | CFOP | CFOP | 4 | N | 437 | 440 | 973 | 976 |  | S | ocorrência 4 |
> | 36 | 84 |  | vAliq | Alíquota do ICMS | 5 | N | 441 | 445 | 977 | 981 |  | S |  |
> | 37 | 85 |  | vContábil | Valor Contábil | 15 | N | 446 | 460 | 982 | 996 |  | S |  |
> | 38 | 86 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 461 | 475 | 997 | 1011 |  | S |  |
> | 39 | 87 |  | vICMS | Valor do ICMS | 15 | N | 476 | 490 | 1012 | 1026 |  | S |  |
> | 40 | 88 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 491 | 505 | 1027 | 1041 |  | S |  |
> | 41 | 89 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 506 | 520 | 1042 | 1056 |  | S |  |
> | 42 | 90 |  | vBCIPI | Valor da BC do IPI | 15 | N | 521 | 535 | 1057 | 1071 |  | S |  |
> | 43 | 91 |  | vIPI | Valor do IPI | 15 | N | 536 | 550 | 1072 | 1086 |  | S |  |
> | 44 | 92 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 551 | 565 | 1087 | 1101 |  | S |  |
> | 45 | 93 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 566 | 580 | 1102 | 1116 |  | S |  |
> | 46 | 94 |  | CFOP | CFOP | 4 | N | 581 | 584 | 1117 | 1120 |  | S | ocorrência 5 |
> | 47 | 95 |  | vAliq | Alíquota do ICMS | 5 | N | 585 | 589 | 1121 | 1125 |  | S |  |
> | 48 | 96 |  | vContábil | Valor Contábil | 15 | N | 590 | 604 | 1126 | 1140 |  | S |  |
> | 49 | 97 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 605 | 619 | 1141 | 1155 |  | S |  |
> | 50 | 98 |  | vICMS | Valor do ICMS | 15 | N | 620 | 634 | 1156 | 1170 |  | S |  |
> | 51 | 99 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 635 | 649 | 1171 | 1185 |  | S |  |
> | 52 | 100 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 650 | 664 | 1186 | 1200 |  | S |  |
> | 53 | 101 |  | vBCIPI | Valor da BC do IPI | 15 | N | 665 | 679 | 1201 | 1215 |  | S |  |
> | 54 | 102 |  | vIPI | Valor do IPI | 15 | N | 680 | 694 | 1216 | 1230 |  | S |  |
> | 55 | 103 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 695 | 709 | 1231 | 1245 |  | S |  |
> | 56 | 104 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 710 | 724 | 1246 | 1260 |  | S |  |
> | 57 | 105 |  | CFOP | CFOP | 4 | N | 725 | 728 | 1261 | 1264 |  | S | ocorrência 6 |
> | 58 | 106 |  | vAliq | Alíquota do ICMS | 5 | N | 729 | 733 | 1265 | 1269 |  | S |  |
> | 59 | 107 |  | vContábil | Valor Contábil | 15 | N | 734 | 748 | 1270 | 1284 |  | S |  |
> | 60 | 108 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 749 | 763 | 1285 | 1299 |  | S |  |
> | 61 | 109 |  | vICMS | Valor do ICMS | 15 | N | 764 | 778 | 1300 | 1314 |  | S |  |
> | 62 | 110 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 779 | 793 | 1315 | 1329 |  | S |  |
> | 63 | 111 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 794 | 808 | 1330 | 1344 |  | S |  |
> | 64 | 112 |  | vBCIPI | Valor da BC do IPI | 15 | N | 809 | 823 | 1345 | 1359 |  | S |  |
> | 65 | 113 |  | vIPI | Valor do IPI | 15 | N | 824 | 838 | 1360 | 1374 |  | S |  |
> | 66 | 114 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 839 | 853 | 1375 | 1389 |  | S |  |
> | 67 | 115 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 854 | 868 | 1390 | 1404 |  | S |  |
>
> (Na coluna NF-e não há código neste subgrupo. "Outroas" é a grafia do original.)

Pág. 62 / 64


<!-- página 63 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 92bed87656b8 -->

> **[Figura, página 63, descrita em texto a partir da imagem]**
>
> Tabela: Leiaute do código de barras bidimensional - resumo por CFOP e alíquota (registros 116 a 165, ocorrências 7 a 11)
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 68 | 116 |  | CFOP | CFOP | 4 | N | 869 | 872 | 1405 | 1408 |  | S | ocorrência 7 |
> | 69 | 117 |  | vAliq | Alíquota do ICMS | 5 | N | 873 | 877 | 1409 | 1413 |  | S |  |
> | 70 | 118 |  | vContábil | Valor Contábil | 15 | N | 878 | 892 | 1414 | 1428 |  | S |  |
> | 71 | 119 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 893 | 907 | 1429 | 1443 |  | S |  |
> | 72 | 120 |  | vICMS | Valor do ICMS | 15 | N | 908 | 922 | 1444 | 1458 |  | S |  |
> | 73 | 121 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 923 | 937 | 1459 | 1473 |  | S |  |
> | 74 | 122 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 938 | 952 | 1474 | 1488 |  | S |  |
> | 75 | 123 |  | vBCIPI | Valor da BC do IPI | 15 | N | 953 | 967 | 1489 | 1503 |  | S |  |
> | 76 | 124 |  | vIPI | Valor do IPI | 15 | N | 968 | 982 | 1504 | 1518 |  | S |  |
> | 77 | 125 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 983 | 997 | 1519 | 1533 |  | S |  |
> | 78 | 126 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 998 | 1012 | 1534 | 1548 |  | S |  |
> | 79 | 127 |  | CFOP | CFOP | 4 | N | 1013 | 1016 | 1549 | 1552 |  | S | ocorrência 8 |
> | 80 | 128 |  | vAliq | Alíquota do ICMS | 5 | N | 1017 | 1021 | 1553 | 1557 |  | S |  |
> | 81 | 129 |  | vContábil | Valor Contábil | 15 | N | 1022 | 1036 | 1558 | 1572 |  | S |  |
> | 82 | 130 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 1037 | 1051 | 1573 | 1587 |  | S |  |
> | 83 | 131 |  | vICMS | Valor do ICMS | 15 | N | 1052 | 1066 | 1588 | 1602 |  | S |  |
> | 84 | 132 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 1067 | 1081 | 1603 | 1617 |  | S |  |
> | 85 | 133 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 1082 | 1096 | 1618 | 1632 |  | S |  |
> | 86 | 134 |  | vBCIPI | Valor da BC do IPI | 15 | N | 1097 | 1111 | 1633 | 1647 |  | S |  |
> | 87 | 135 |  | vIPI | Valor do IPI | 15 | N | 1112 | 1126 | 1648 | 1662 |  | S |  |
> | 88 | 136 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 1127 | 1141 | 1663 | 1677 |  | S |  |
> | 89 | 137 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 1142 | 1156 | 1678 | 1692 |  | S |  |
> | 90 | 138 |  | CFOP | CFOP | 4 | N | 1157 | 1160 | 1693 | 1696 |  | S | ocorrência 9 |
> | 91 | 139 |  | vAliq | Alíquota do ICMS | 5 | N | 1161 | 1165 | 1697 | 1701 |  | S |  |
> | 92 | 140 |  | vContábil | Valor Contábil | 15 | N | 1166 | 1180 | 1702 | 1716 |  | S |  |
> | 93 | 141 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 1181 | 1195 | 1717 | 1731 |  | S |  |
> | 94 | 142 |  | vICMS | Valor do ICMS | 15 | N | 1196 | 1210 | 1732 | 1746 |  | S |  |
> | 95 | 143 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 1211 | 1225 | 1747 | 1761 |  | S |  |
> | 96 | 144 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 1226 | 1240 | 1762 | 1776 |  | S |  |
> | 97 | 145 |  | vBCIPI | Valor da BC do IPI | 15 | N | 1241 | 1255 | 1777 | 1791 |  | S |  |
> | 98 | 146 |  | vIPI | Valor do IPI | 15 | N | 1256 | 1270 | 1792 | 1806 |  | S |  |
> | 99 | 147 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 1271 | 1285 | 1807 | 1821 |  | S |  |
> | 100 | 148 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 1286 | 1300 | 1822 | 1836 |  | S |  |
> | 101 | 149 |  | CFOP | CFOP | 4 | N | 1301 | 1304 | 1837 | 1840 |  | S | ocorrência 10 |
> | 102 | 150 |  | vAliq | Alíquota do ICMS | 5 | N | 1305 | 1309 | 1841 | 1845 |  | S |  |
> | 103 | 151 |  | vContábil | Valor Contábil | 15 | N | 1310 | 1324 | 1846 | 1860 |  | S |  |
> | 104 | 152 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 1325 | 1339 | 1861 | 1875 |  | S |  |
> | 105 | 153 |  | vICMS | Valor do ICMS | 15 | N | 1340 | 1354 | 1876 | 1890 |  | S |  |
> | 106 | 154 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 1355 | 1369 | 1891 | 1905 |  | S |  |
> | 107 | 155 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 1370 | 1384 | 1906 | 1920 |  | S |  |
> | 108 | 156 |  | vBCIPI | Valor da BC do IPI | 15 | N | 1385 | 1399 | 1921 | 1935 |  | S |  |
> | 109 | 157 |  | vIPI | Valor do IPI | 15 | N | 1400 | 1414 | 1936 | 1950 |  | S |  |
> | 110 | 158 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 1415 | 1429 | 1951 | 1965 |  | S |  |
> | 111 | 159 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 1430 | 1444 | 1966 | 1980 |  | S |  |
> | 112 | 160 |  | CFOP | CFOP | 4 | N | 1445 | 1448 | 1981 | 1984 |  | S | ocorrência 11 |
> | 113 | 161 |  | vAliq | Alíquota do ICMS | 5 | N | 1449 | 1453 | 1985 | 1989 |  | S |  |
> | 114 | 162 |  | vContábil | Valor Contábil | 15 | N | 1454 | 1468 | 1990 | 2004 |  | S |  |
> | 115 | 163 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 1469 | 1483 | 2005 | 2019 |  | S |  |
> | 116 | 164 |  | vICMS | Valor do ICMS | 15 | N | 1484 | 1498 | 2020 | 2034 |  | S |  |
> | 117 | 165 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 1499 | 1513 | 2035 | 2049 |  | S |  |
>
> (Na coluna NF-e não há código neste subgrupo. "Outroas" é a grafia do original.)

Pág. 63 / 64


<!-- página 64 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura aa9109a1d0a2 -->

> **[Figura, página 64, descrita em texto a partir da imagem]**
>
> Tabela: Leiaute do código de barras bidimensional - fim do resumo por CFOP e alíquota (registros 166 a 203, ocorrências 11 a 14) e footer
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 118 | 166 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 1514 | 1528 | 2050 | 2064 |  | S |  |
> | 119 | 167 |  | vBCIPI | Valor da BC do IPI | 15 | N | 1529 | 1543 | 2065 | 2079 |  | S |  |
> | 120 | 168 |  | vIPI | Valor do IPI | 15 | N | 1544 | 1558 | 2080 | 2094 |  | S |  |
> | 121 | 169 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 1559 | 1573 | 2095 | 2109 |  | S |  |
> | 122 | 170 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 1574 | 1588 | 2110 | 2124 |  | S |  |
> | 123 | 171 |  | CFOP | CFOP | 4 | N | 1589 | 1592 | 2125 | 2128 |  | S | ocorrência 12 |
> | 124 | 172 |  | vAliq | Alíquota do ICMS | 5 | N | 1593 | 1597 | 2129 | 2133 |  | S |  |
> | 125 | 173 |  | vContábil | Valor Contábil | 15 | N | 1598 | 1612 | 2134 | 2148 |  | S |  |
> | 126 | 174 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 1613 | 1627 | 2149 | 2163 |  | S |  |
> | 127 | 175 |  | vICMS | Valor do ICMS | 15 | N | 1628 | 1642 | 2164 | 2178 |  | S |  |
> | 128 | 176 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 1643 | 1657 | 2179 | 2193 |  | S |  |
> | 129 | 177 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 1658 | 1672 | 2194 | 2208 |  | S |  |
> | 130 | 178 |  | vBCIPI | Valor da BC do IPI | 15 | N | 1673 | 1687 | 2209 | 2223 |  | S |  |
> | 131 | 179 |  | vIPI | Valor do IPI | 15 | N | 1688 | 1702 | 2224 | 2238 |  | S |  |
> | 132 | 180 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 1703 | 1717 | 2239 | 2253 |  | S |  |
> | 133 | 181 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 1718 | 1732 | 2254 | 2268 |  | S |  |
> | 134 | 182 |  | CFOP | CFOP | 4 | N | 1733 | 1736 | 2269 | 2272 |  | S | ocorrência 13 |
> | 135 | 183 |  | vAliq | Alíquota do ICMS | 5 | N | 1737 | 1741 | 2273 | 2277 |  | S |  |
> | 136 | 184 |  | vContábil | Valor Contábil | 15 | N | 1742 | 1756 | 2278 | 2292 |  | S |  |
> | 137 | 185 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 1757 | 1771 | 2293 | 2307 |  | S |  |
> | 138 | 186 |  | vICMS | Valor do ICMS | 15 | N | 1772 | 1786 | 2308 | 2322 |  | S |  |
> | 139 | 187 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 1787 | 1801 | 2323 | 2337 |  | S |  |
> | 140 | 188 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 1802 | 1816 | 2338 | 2352 |  | S |  |
> | 141 | 189 |  | vBCIPI | Valor da BC do IPI | 15 | N | 1817 | 1831 | 2353 | 2367 |  | S |  |
> | 142 | 190 |  | vIPI | Valor do IPI | 15 | N | 1832 | 1846 | 2368 | 2382 |  | S |  |
> | 143 | 191 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 1847 | 1861 | 2383 | 2397 |  | S |  |
> | 144 | 192 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 1862 | 1876 | 2398 | 2412 |  | S |  |
> | 145 | 193 |  | CFOP | CFOP | 4 | N | 1877 | 1880 | 2413 | 2416 |  | S | ocorrência 14 |
> | 146 | 194 |  | vAliq | Alíquota do ICMS | 5 | N | 1881 | 1885 | 2417 | 2421 |  | S |  |
> | 147 | 195 |  | vContábil | Valor Contábil | 15 | N | 1886 | 1900 | 2422 | 2436 |  | S |  |
> | 148 | 196 |  | vBCICMS | Valor da BC do ICMS | 15 | N | 1901 | 1915 | 2437 | 2451 |  | S |  |
> | 149 | 197 |  | vICMS | Valor do ICMS | 15 | N | 1916 | 1930 | 2452 | 2466 |  | S |  |
> | 150 | 198 |  | vINTICMS | Valor de Isentas e Não Tributadas IPI | 15 | N | 1931 | 1945 | 2467 | 2481 |  | S |  |
> | 151 | 199 |  | vOutrasICMS | Valor de Outroas ICMS | 15 | N | 1946 | 1960 | 2482 | 2496 |  | S |  |
> | 152 | 200 |  | vBCIPI | Valor da BC do IPI | 15 | N | 1961 | 1975 | 2497 | 2511 |  | S |  |
> | 153 | 201 |  | vIPI | Valor do IPI | 15 | N | 1976 | 1990 | 2512 | 2526 |  | S |  |
> | 154 | 202 |  | vINTIPI | Valor de Isentas e Não Tributadas IPI | 15 | N | 1991 | 2005 | 2527 | 2541 |  | S |  |
> | 155 | 203 |  | vOutrasIPI | Valor de Outroas IPI | 15 | N | 2006 | 2020 | 2542 | 2556 |  | S |  |
>
> (Na coluna NF-e não há código neste subgrupo. "Outroas" é a grafia do original.)
>
> **9.9.9.9 Footer de identificação do formato**
>
> | Bloco (# campo) | Registro (# campo) | NF-e | Campo | Descrição | Tam Max | Tipo | Bloco inicial | Bloco final | Registro inicial | Registro final | Obrig | Cód. Barra | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 1 | 204 |  | IdBlk9999 | Código Identificador do Footer | 2 | C | 1 | 2 | 2557 | 2558 |  | S | Conteúdo deve ser os caracteres 9999 (nove nove nove nove) |
> | 2 | 205 |  | IdLay-out | Caracteres Identificadores de Nota Fiscal Eletronica | 4 | C | 3 | 6 | 2559 | 2562 |  | S | Deve conter os caracteres "NF-e" |
> | 3 | 206 |  | contBlk | Contador de blocos de informação neste Código de Barras | 3 | N | 7 | 9 | 2563 | 2565 |  | S | 1 – 999 |
> | 4 | 207 |  | versão | Versão do lay-out | 3 | N | 10 | 12 | 2566 | 2568 |  | S | 1 – 999 |
> | 5 | 208 |  | dVersão | Data de emissão do Documento de aprovação do lay-out | 8 | D | 13 | 20 | 2569 | 2576 |  | S | AAAAMMDD |

Pág. 64 / 64
