# Manual_de_Integracao_Contribuinte_versao_111-2006-05-30

> Conversão automática do PDF original `Manual_de_Integracao_Contribuinte_versao_111-2006-05-30.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.


<!-- página 1 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Projeto Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Padrões Técnicos de Comunicação

Versão 1.1.1

Maio 2006

Pág. 1 / 84


<!-- página 2 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Controle de Versões

|  | Versão |  |  | Data |  |
| --- | --- | --- | --- | --- | --- |

0.1.0 16/12/2005 – SC 1.0.0 06/01/2006 – SP 1.0.1 11/01/2006 – GO 1.0.2 19/01/2006 – SP 1.1.0 26/01/2006 – SP 1.1.1 30/05/2006 – SP consolidação das seguintes erratas: Errata 13-03-2006 Errata 21-03-2006 Errata 05-05-2006 Errata 08-05-2006 Errata 25-05-2006

Pág. 2 / 84


<!-- página 3 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Índice 1. Introdução......................................................................................................................4 2. Considerações Iniciais ...................................................................................................4 2.1 Objetivos do Projeto ...............................................................................................4 2.2 Conceito da NF-e ...................................................................................................4 2.3 Descrição Simplificada do Modelo Operacional......................................................4 3. Arquitetura de Comunicação com Contribuinte ..............................................................5 3.1 Modelo Conceitual..................................................................................................5 3.2 Padrões Técnicos...................................................................................................6 3.2.1 Padrão de Comunicação ................................................................................6 3.2.2 Padrão de Certificado Digital ..........................................................................7 3.2.3 Padrão de Assinatura Digital ..........................................................................7 3.2.4 Validação de Assinatura Digital pela Secretaria de Fazenda Estadual ...........9 3.2.5 Resumo dos Padrões Técnicos .................................................................... 10 3.2.6 Padrão de documento XML .......................................................................... 11 3.3 Modelo operacional .............................................................................................. 12 3.3.1 Serviços síncronos ....................................................................................... 12 3.3.2 Serviços assíncronos.................................................................................... 13 3.3.3 Filas e Mensagens........................................................................................ 14 3.4 Padrão de mensagens dos Web Services............................................................ 15 3.4.1 Validação da estrutura XML das Mensagens dos Web Services .................. 15 3.4.2 Schemas XML das Mensagens dos Web Services....................................... 16 3.4.3 Liberação das versões dos Esquemas para o Projeto da Nota Fiscal Eletrônica..................................................................................................................... 17 3.4.4 Controle de Versão....................................................................................... 18 4. Web Services............................................................................................................... 18 4.1 Web Service - NfeRecepcao ................................................................................ 19 4.2 Web Service - NfeRetRecepcao........................................................................... 24 4.3 Web Service - NfeCancelamento.......................................................................... 27 4.4 Web Service - NfeInutilizacao............................................................................... 30 4.5 Web Service - NfeConsulta .................................................................................. 33 4.6 Web Service - NfeStatusServico .......................................................................... 35 4.7 Tabela de códigos e descrições de mensagens ................................................... 37 4.8 Padrão de nomes para os arquivos...................................................................... 38 4.9 Tratamento de caracteres especiais no texto de XML .......................................... 39 5. Chave de Acesso......................................................................................................... 40 6. Código de Barra........................................................................................................... 40 6.1 CÁLCULO DO DÍGITO VERIFICADOR DO CODE-128C..................................... 42 6.2 REPRESENTAÇÃO SIMBÓLICA DO CÓDIGO.................................................... 42 7. DANFE......................................................................................................................... 42 8. Contingência................................................................................................................ 42 9. Ambiente de Homologação / Produção........................................................................ 43 10. Relação das Empresas Integrantes do Piloto........................................................... 43 11. Anexo I..................................................................................................................... 44 12. Anexo II.................................................................................................................... 77 13. Anexo III................................................................................................................... 80 14. Anexo IV .................................................................................................................. 83 15. Anexo V ................................................................................................................... 84

Pág. 3 / 84


<!-- página 4 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

1. Introdução Este documento tem por objetivo a definição das especificações e critérios técnicos necessários para a integração entre os Portais das Secretarias de Fazendas dos Estados da Bahia, Goiás, Maranhão, Rio Grande do Sul, Santa Catarina e São Paulo e os sistemas de informações utilizados pelas 20 empresas integrantes da fase piloto de implantação do Projeto da Nota Fiscal Eletrônica (NF-e). Em vista da complexidade do projeto, esclarecemos aos usuários deste manual (equipes fiscal e de TI das empresas integrantes do piloto), que a legislação aprovada, conceitos e especificações contidas neste manual podem sofrer ajustes que venham a ser demandados a partir do aprofundamento das discussões e experiências adquiridas durante a fase de implantação do piloto.

2. Considerações Iniciais O Projeto Nota Fiscal Eletrônica (NF-e) está sendo desenvolvido, de forma integrada, pelas Secretarias de Fazenda dos Estados e Receita Federal, a partir da assinatura do Protocolo ENAT 03/2005 (27/08/2005), que atribui ao Encontro Nacional de Coordenadores e Administradores Tributários Estaduais (ENCAT) a coordenação e a responsabilidade pelo desenvolvimento e implantação do Projeto NF-e. Para harmonizar a legislação sobre a NF-e, foi celebrado o Ajuste SINIEF 07/05, pelos Estados, Distrito Federal e Ministério da Fazenda, juntamente com a legislação complementar contida no Ato COTEPE 72/05, de 22/12/2005. Ressaltamos que este manual poderá conter eventuais divergências com a legislação citada, em conseqüência da evolução do projeto piloto, a qual será atualizada após a fase final de implantação do piloto.

2.1 Objetivos do Projeto O Projeto NF-e tem como objetivo a implantação de um modelo nacional de documento fiscal eletrônico que venha substituir a sistemática atual de emissão do documento fiscal em papel, modelos 1 e 1A, com validade jurídica garantida pela assinatura digital do remetente, simplificando as obrigações acessórias dos contribuintes e permitindo, ao mesmo tempo, o acompanhamento em tempo real das operações comerciais pelo Fisco.

2.2 Conceito da NF-e Podemos conceituar a Nota Fiscal Eletrônica (NF-e) como sendo um documento de existência exclusivamente digital, emitido e armazenado eletronicamente, com o intuito de documentar uma operação de circulação de mercadorias ou prestação de serviços, cuja validade jurídica é garantida pela assinatura digital do emitente e a Autorização de Uso fornecida pela administração tributária do domicílio do contribuinte.

2.3 Descrição Simplificada do Modelo Operacional De maneira simplificada, a empresa emissora de NF-e gerará um arquivo eletrônico contendo as informações fiscais da operação comercial, o qual deverá ser assinado

Pág. 4 / 84


<!-- página 5 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

digitalmente, de maneira a garantir a integridade dos dados e a autoria do emissor. Este arquivo eletrônico, que corresponderá à Nota Fiscal Eletrônica (NF-e), será então transmitido, pela Internet, para a Secretaria de Fazenda Estadual de jurisdição do contribuinte emitente, que fará uma pré-validação do arquivo e devolverá uma Autorização de Uso, sem o qual não poderá haver o trânsito da mercadoria. Após o recebimento da NF-e, a Secretaria de Fazenda Estadual disponibilizará consulta, através Internet, para o destinatário e outros legítimos interessados, que detenham a chave de acesso do documento eletrônico. Este mesmo arquivo da NF-e será ainda transmitido, pela Secretaria de Fazenda Estadual, para a Receita Federal, que será repositório nacional de todas as NF-e emitidas e, no caso de uma operação interestadual, para a Secretaria de Fazenda Estadual de destino da operação e respectivamente, para a SUFRAMA, quando aplicável. No caso de uma exportação, para a UF onde ocorrerá o embarque para o exterior. Para acobertar o trânsito da mercadoria será impressa uma representação gráfica simplificada da Nota Fiscal Eletrônica, intitulada DANFE (Documento Auxiliar da Nota Fiscal Eletrônica), em papel comum, em única via, que conterá impressos, em destaque, a chave de acesso e o código de barras linear tomando-se por referência o padrão CODE-128C, para facilitar e agilizar a consulta da NF-e na Internet e a respectiva confirmação de informações pelas unidades fiscais e contribuintes destinatários. O DANFE não é uma nota fiscal, nem a substitui, servindo apenas como instrumento auxiliar para consulta da NF-e, pois contém a chave de acesso da NF-e, que permite ao detentor desse documento confirmar a efetiva existência da NF-e, através dos sítios das Secretarias de Fazenda Estaduais autorizadoras ou Receita Federal. Apesar disto, no primeiro momento de implantação do projeto, o contribuinte destinatário, não emissor de NF-e, poderá escriturar este documento, sendo que sua validade ficará vinculada à efetiva existência da NF-e com autorização de uso nos arquivos das administrações tributárias envolvidas no processo.

3. Arquitetura de Comunicação com Contribuinte

3.1 Modelo Conceitual Os Portais das Secretarias de Fazenda Estaduais irão disponibilizar os seguintes serviços:

a) Recepção de NF-e;

1) Recepção de Lote; 2) Consulta Processamento de Lote; b) Cancelamento de NF-e; c) Inutilização de numeração de NF-e; d) Consulta da situação atual da NF-e; e) Consulta do status do serviço. Para cada serviço oferecido existirá um Web Service específico. O fluxo de comunicação é sempre iniciado pelo aplicativo do contribuinte através do envio de uma mensagem ao Web Service com a solicitação do serviço desejado. O Web Service sempre devolve uma mensagem de resposta confirmando o recebimento da solicitação de serviço ao aplicativo do contribuinte na mesma conexão.

Pág. 5 / 84


<!-- página 6 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A solicitação de serviço poderá ser atendida na mesma conexão ou ser armazenada em filas de processamento nos serviços mais críticos para um melhor aproveitamento dos recursos de comunicação e de processamento das Secretarias de Fazenda Estaduais. Os serviços podem ser síncronos ou assíncronos em função da forma de processamento da solicitação de serviços:

a) Serviços síncronos – o processamento da solicitação de serviço é concluído na

mesma conexão, com a devolução de uma mensagem com o resultado do processamento do serviço solicitado; b) Serviços assíncronos – o processamento da solicitação de serviço não é concluído

na mesma conexão, havendo a devolução de uma mensagem de resposta com um recibo que apenas confirma o recebimento da solicitação de serviço. O aplicativo do contribuinte deverá realizar uma nova conexão para consultar o resultado do processamento do serviço solicitado anteriormente. O diagrama a seguir ilustra o fluxo conceitual de comunicação entre o aplicativo do contribuinte e o Portal da Secretaria de Fazenda Estadual:

Arquitetura de Comunicação – Visão Conceitual

<!-- figura 9623dde05ec1 -->

> **[Figura, página 6, descrita em texto a partir da imagem]**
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

3.2.1 Padrão de Comunicação A comunicação entre o contribuinte e a Secretaria de Fazenda Estadual será baseada em Web Services disponibilizados nos Portais das respectivas Secretarias de Fazenda da circunscrição do contribuinte. O meio físico de comunicação utilizado será a Internet, com o uso do protocolo SSL, que além de garantir um duto de comunicação seguro na Internet, permite a identificação do servidor e do cliente através de certificados digitais, eliminando a necessidade de identificação do usuário através de nome ou código de usuário e senha.

Pág. 6 / 84


<!-- página 7 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

O modelo de comunicação segue o padrão de Web Services definido pelo WS-I Basic Profile. A troca de mensagens entre os Web Services do Portal da Secretaria de Fazenda Estadual e o aplicativo do contribuinte será realizada no padrão SOAP, com troca de mensagens XML no padrão Style/Enconding: Document/Literal, wrapped. A opção “wrapped” representa a chamada aos métodos disponíveis com a passagem de mais de um parâmetro. Segue abaixo um exemplo de uma mensagem dentro do SOAP:

&lt;?xml version='1.0' encoding='UTF-8'?&gt; &lt;SOAP:Envelope xmlns:SOAP="http://schemas.xmlsoap.org/soap/envelope/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema"&gt; &lt;SOAP:Body&gt; &lt;nfeRecepcaoLoteRequest xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/NfeRecepcao"&gt; &lt;!—---- XML Área de Cabeçalho -----&gt; &lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;cabecMsg&gt; &lt;versaoDados&gt;”1.02”&lt;/versaoDados&gt; &lt;/cabecMsg&gt; &lt;!—---- XML Área de Dados -----&gt; &lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;TagPrincipal&gt; &lt;TagIntermediaria&gt; ... &lt;/ TagIntermediaria&gt; &lt;ds:Signature&gt; ... &lt;/ds:Signature&gt; &lt;/TagPrincipal&gt; &lt;/nfeRecepcaoLoteRequest&gt; &lt;/SOAP:Body&gt; &lt;/SOAP:Envelope&gt;

3.2.2 Padrão de Certificado Digital O certificado digital utilizado no Projeto Nota Fiscal eletrônica será emitido por Autoridade Certificadora credenciada pela Infra-estrutura de Chaves Públicas Brasileira – ICP-Brasil, tipo A1 ou A3, devendo conter o CNPJ do proprietário do certificado digital. Os certificados digitais serão exigidos em 2 (dois) momentos distintos para o projeto:

a) Assinatura de Mensagens: O certificado digital utilizado para essa função deverá

conter o CNPJ do estabelecimento emissor da NF-e. Por mensagens, entenda-se: o Pedido de Concessão de Autorização de Uso (Arquivo NF-e), o Pedido de Cancelamento de NF-e, o Pedido de Inutilização de Numeração de NF-e, o Pedido de Consulta de Status do Serviço (ver página 28) e demais arquivos XML que necessitem de assinatura. O certificado digital deverá ter o “uso da chave” previsto para a função de assinatura digital, respeitando a Política do Certificado. b) Autenticação (durante a transmissão das mensagens entre os servidores do

contribuinte e do Portal da Secretaria de Fazenda Estadual): O certificado digital utilizado para identificação do aplicativo do contribuinte deverá conter o CNPJ do responsável pela transmissão das mensagens, mas não necessita ser o mesmo CNPJ do estabelecimento emissor da NF-e. Não pode ser utilizado certificado de equipamento.

3.2.3 Padrão de Assinatura Digital As mensagens enviadas ao Portal da Secretaria de Fazenda Estadual são documentos eletrônicos elaborados no padrão XML e devem ser assinados digitalmente com um

Pág. 7 / 84


<!-- página 8 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

certificado digital que contenha o CNPJ do estabelecimento emissor da NF-e objeto do pedido. Para garantir minimamente a integridade das informações prestadas e a correta formação dos arquivos XML, o contribuinte deverá submeter o arquivo da NF-e e as demais mensagens XML para validação pela linguagem de Schema do XML (XSD – XML Schema Definition), disponibilizada pela Secretaria de Fazenda Estadual antes de seu envio. Os elementos abaixo estão presentes dentro do Certificado do contribuinte tornando desnecessária a sua representação individualizada no arquivo XML. Portanto, o arquivo XML não deve conter os elementos:

&lt;X509SubjectName&gt; &lt;X509IssuerSerial&gt; &lt;X509IssuerName&gt; &lt;X509SerialNumber&gt; &lt;X509SKI&gt; Deve-se evitar o uso das TAGs abaixo, pois as informações serão obtidas a partir do Certificado do emitente:

&lt;KeyValue&gt; &lt;RSAKeyValue&gt; &lt;Modulus&gt; &lt;Exponent&gt; A assinatura do Contribuinte na NF-e será feita na TAG &lt;infNFe&gt; identificada pelo atributo Id, cujo conteúdo deverá ser um identificador único (chave de acesso) precedida da literal ‘NFe’ para cada NF-e conforme leiaute descrito no Anexo I. Para as demais mensagens a serem assinadas, o processo é o mesmo (verificar leiaute da mensagem a ser assinada) mantendo sempre um identificador único para o atributo Id na TAG a ser assinada. Segue abaixo um exemplo:

&lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe" &gt; &lt;infNFe Id="NFe3106024381671900010855000000001000123456789" versao="1.01"&gt; ... &lt;/infNFe&gt; &lt;ds:Signature&gt; ... &lt;/ds:Signature&gt; &lt;/NFe&gt;

Para o processo de assinatura, o contribuinte não deve fornecer a Lista de Certificados Revogados, já que a mesma será montada e validada por cada Portal da Secretaria de Fazenda Estadual. Na geração do arquivo XML da NF-e, excetuados os campos identificados como obrigatórios no modelo, não deverão ser incluídas as TAGs de campos zerados (para campos tipo numérico) ou vazios (para campos tipo caractere). A regra constante do parágrafo anterior deverá estender-se para os campos onde não há indicação de obrigatoriedade e que, no entanto, seu preenchimento torna-se obrigatório por estar condicionado à legislação específica ou ao negócio do contribuinte. Neste caso, deverá constar a TAG com o valor correspondente e, para os demais campos, deverão ser eliminadas as TAGs.

Pág. 8 / 84


<!-- página 9 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

(exemplo 1: campo R01 – indAdic. Será preenchido se a legislação específica o exigir) (exemplo 2: SubGrupo de Informações de Transportadora. Será preenchido somente se o negócio do contribuinte for transporte.) Para reduzir o tamanho final do arquivo XML da NF-e alguns cuidados de programação deverão ser assumidos:

• não incluir "zeros não significativos" para campos numéricos; • não incluir "espaços" no final de campos alfanuméricos; • não incluir comentários no arquivo XML; • não incluir anotação e documentação no arquivo XML (TAG annotation e TAG documentation); • não incluir caracteres de formatação no arquivo XML ("line-feed", "carriage return", "tab", caractere de "espaço" entre as TAGs). A assinatura digital do documento eletrônico deverá atender aos seguintes padrões adotados:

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

Certificadora; (6) Adotar as regras definidas pelo RFC 3280 para LCRs e cadeia de confiança; (7) Validar a integridade de todas as LCR utilizadas pelo sistema; (8) Prazo de validade de cada LCR utilizada (verificar data inicial e final)

Pág. 9 / 84


<!-- página 10 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A forma de conferência da LCR fica a critério de cada Secretaria de Fazenda Estadual, podendo ser feita de 2 (duas) maneiras: On-line ou Download periódico. As assinaturas digitais das mensagens serão verificadas considerando o horário fornecido pelo Observatório Nacional.

3.2.5 Resumo dos Padrões Técnicos A tabela a seguir resume os principais padrões de tecnologia utilizados:

|  | Característica |  |  | Descrição |  |
| --- | --- | --- | --- | --- | --- |
| Web Services |  |  | Padrão definido pelo WS-I Basic Profile 1.1 (http://www.ws-i.org/Profiles/BasicProfile-1.1-2004-08- 24.html). |  |  |
| Meio lógico de comunicação |  |  | Web Services, disponibilizados pelo Portal da Secretaria de Fazenda Estadual. |  |  |
| Meio físico de comunicação |  |  | Internet |  |  |
| Protocolo Internet |  |  | SSL versão 3.0, com autenticação mútua através de certificados digitais. |  |  |
| Padrão de troca de mensagens |  |  | SOAP versão 1.2. |  |  |
| Padrão da mensagem |  |  | XML no padrão Style/Encoding: Document/Literal, wrapped. |  |  |
| Padrão de certificado digital |  |  | X.509 versão 3, emitido por Autoridade Certificadora credenciada pela Infra-estrutura de Chaves Públicas Brasileira – ICP-Brasil, do tipo A1 ou A3, devendo conter o CNPJ do proprietário do certificado digital. Para assinatura de mensagens, utilizar o certificado digital do estabelecimento emissor da NF-e. Para autenticação, utilizar o certificado digital do responsável pela transmissão. |  |  |
| Padrão de assinatura digital |  |  | XML Digital Signature, Enveloped, com certificado digital X.509 versão 3, com chave privada de 1024 bits, com padrões de criptografia assimétrica RSA, algoritmo message digest SHA-1 e utilização das transformações Enveloped e C14N. |  |  |
| Validação de assinatura digital |  |  | Será validado além da integridade e autoria, a cadeia de confiança com a validação das LCRs. |  |  |
| Padrões de preenchimento XML |  |  | • Campos não obrigatórios do Schema que não possuam conteúdo terão suas tags suprimidas no arquivo XML. • Máscara de números decimais e datas estão definidas no Schema XML. • Nos campos numéricos inteiro, não incluir a vírgula ou ponto decimal. • Nos campos numéricos com casas decimais, utilizar o “ponto decimal” na separação da parte inteira. |  |  |

3.2.6 Padrão de documento XML

Pág. 10 / 84


<!-- página 11 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A especificação do documento XML adotada é a recomendação W3C para XML 1.0, disponível em www.w3.org/TR/REC-xml e a codificação dos caracteres será em UTF-8, assim todos os documentos XML serão iniciados com a seguinte declaração: &lt;?xml version="1.0" encoding="UTF-8"?&gt; OBS: Lembrando que cada arquivo XML somente poderá ter uma única declaração &lt;?xml version="1.0" encoding="UTF-8"?&gt;. Nas situações em que um documento XML pode conter outros documentos XML, como ocorre com o documento XML de lote de envio de NF-e, deve-se tomar o cuidado para que exista uma única declaração no início do lote. A declaração de namespace da NF-e deverá ser realizada no elemento raiz de cada documento XML como segue: &lt;NFe xlmns=”http://www.portalfiscal.inf.br/nfe” &gt; (exemplo para o XML da NF-e) O uso de prefixos de namespace deverá ser evitada para que o tamanho dos XML seja otimizado. Assim, ao invés da declaração: &lt;NFe:NFe xlmns:NFe=”http://www.portalfiscal.inf.br/nfe” &gt; (exemplo para o XML da NF-e e com prefixo NFe) deverá ser adotado a declaração: &lt;NFe xlmns =”http://www.portalfiscal.inf.br/nfe” &gt; A declaração do namespace da assinatura digital deverá ser realizada na própria tag &lt;Signature&gt;, conforme exemplo abaixo. Cada documento XML da NF-e deverá ter o seu namespace individual em seu elemento raiz, mesmo que o XML da NF-e seja um elemento de outro XML como no caso especifico do documento XML do lote de envio de NF-e, onde temos um conjunto de NF- e e seria possível informar o namespace, uma única vez no XML de envio de lote. Segue abaixo um exemplo:

| &lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;enviNFe xmlns="http://www.portalfiscal.inf.br/nfe" versao="1.01"&gt; &lt;idLote&gt;200602220000001&lt;/idLote&gt; &lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe"&gt; &lt;infNFe Id="NFe3106024381671900010855000000001000123456789" versao="1.01"&gt; ... &lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#"&gt; … &lt;/NFe&gt; &lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe"&gt; &lt;infNFe Id="NFe3106024381671900010855000000001001123456790" versao="1.01"&gt; ... &lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#"&gt; … &lt;/NFe&gt; &lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe"&gt; &lt;infNFe Id="NFe3106024381671900010855000000001002123456791" versao="1.01"&gt; ... |  |
| --- | --- |

Pág. 11 / 84


<!-- página 12 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

&lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#"&gt; …

&lt;/NFe&gt; &lt;/enviNFe&gt;

3.3 Modelo operacional A forma de processamento das solicitações de serviços no projeto Nota Fiscal Eletrônica pode ser síncrona, caso o atendimento da solicitação de serviço seja realizada na mesma conexão ou assíncrona, quando o processamento do serviço solicitado não é atendido na mesma conexão, nesta situação torna-se necessária a realização de mais uma conexão para a obtenção do resultado do processamento. As solicitações de serviços que exigem processamento intenso serão executadas de forma assíncrona e as demais solicitações de serviços de forma síncrona. Assim, os serviços da NF-e serão implementados da seguinte forma:

|  | Serviço |  |  | Implementação |  |
| --- | --- | --- | --- | --- | --- |
| Recepção de NF-e |  |  | Assíncrona |  |  |
| Cancelamento de NF-e |  |  | Síncrona |  |  |
| Inutilização de Numeração de NF-e |  |  | Síncrona |  |  |
| Consulta da situação atual da NF-e |  |  | Síncrona |  |  |
| Consulta do status do serviço |  |  | Síncrona |  |  |

3.3.1 Serviços síncronos As solicitações de serviços de implementação síncrona são processadas imediatamente e o resultado do processamento é obtido em uma única conexão. Abaixo, o fluxo simplificado de funcionamento:

<!-- figura b4bb0a76cb94 -->

> **[Figura, página 12, descrita em texto a partir da imagem]**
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

ao aplicativo do contribuinte;

Pág. 12 / 84


<!-- página 13 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

(5) O aplicativo do contribuinte recebe a mensagem de resultado do processamento e

caso não exista outra mensagem, encerra a conexão.

3.3.2 Serviços assíncronos As solicitações de serviços de implementação assíncrona são processadas de forma distribuída por vários processos e o resultado do processamento somente é obtido na segunda conexão. Abaixo, o fluxo simplificado de funcionamento:

<!-- figura 709684bd7cac -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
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

(1) O aplicativo do contribuinte inicia a conexão enviando uma mensagem de solicitação de serviço para o Web Service de recepção de solicitação de serviços; (2) O Web Service de recepção de solicitação de serviços recebe a mensagem de solicitação de serviço e a coloca na fila de serviços solicitados, acrescentando o CNPJ do transmissor obtido do certificado digital do transmissor; (3) O Web Service de recepção de solicitação de serviços retorna o recibo da solicitação de serviço e a data e hora de gravação na fila de serviços solicitados ao aplicativo do contribuinte; (4) O aplicativo do contribuinte recebe o recibo e o coloca na fila de recibos de serviços solicitados e ainda não processados e, caso não exista outra mensagem, encerra a conexão; (5) Na Secretaria de Fazenda Estadual a solicitação de serviços é retirada da fila de serviços solicitados pelo aplicativo da NF-e; (6) O serviço solicitado é processado pelo aplicativo da NF-e e o resultado do processamento é colocado na fila de serviços processados; (7) O aplicativo do contribuinte retira um recibo da fila de recibos de serviços solicitados; (8) O aplicativo do contribuinte envia uma consulta de recibo, iniciando uma conexão com o Web Service “Consulta Recibo”; (9) O Web Service “Consulta Recibo” recebe a mensagem de consulta recibo e localiza o resultado de processamento da solicitação de serviço;

Pág. 13 / 84


<!-- página 14 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

(10) O Web Service “Consulta Recibo” devolve o resultado do processamento ao

aplicativo contribuinte; (11) O aplicativo do contribuinte recebe a mensagem de resultado do processamento e,

caso não exista outra mensagem, encerra a conexão.

3.3.3 Filas e Mensagens As filas de mensagens de solicitação de serviços são necessárias para a implementação do processamento assíncrono das solicitações de serviços. As mensagens de solicitações de serviços no processamento assíncrono são armazenadas em uma fila de entrada. Para ilustrar como as filas armazenam as informações, observe o diagrama a seguir:

<!-- figura c68749dc7a25 -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Diagrama: estrutura de um item da fila
>
> Cada posição da fila contém:
>
> | Área | Campos |
> |---|---|
> | Área de Controle | CNPJ do transmissor; Número do Recibo; data e hora recebimento |
> | Área de Mensagem | XML de Cabeçalho; XML de Dados |

A estrutura de um item é composta pelas área de controle (identificador) e área de detalhe. As seguintes informações são adotadas como atributos de controle:

• CNPJ do transmissor: CNPJ da empresa que enviou a mensagem que não necessita estar vinculado ao CNPJ do estabelecimento emissor da NF-e. Somente o transmissor da mensagem terá acesso ao resultado do processamento das mensagens de solicitação de serviços; • Recibo de entrega: Número seqüencial único atribuído para mensagem pela Secretaria de Fazenda Estadual. Este atributo é relevante para a implementação, pois é ele quem identifica a mensagem de solicitação de serviços na fila de mensagem; • Data e hora de recebimento da mensagem: Data e hora local do instante de recebimento da mensagem atribuída pela Secretaria de Fazenda Estadual. Este atributo é importante como parâmetro de desempenho do sistema, eliminação de mensagens, adoção do regime de contingência, etc.; A área de mensagem contém uma área de cabeçalho e a área de dados em formato XML. Para processar as mensagens de solicitações de serviços, a aplicação da NF-e irá retirar a mensagem da fila de entrada de acordo com a ordem de chegada, devendo armazenar o resultado do processamento da solicitação de serviço em uma fila de saída. A fila de saída terá a mesma estrutura da fila de entrada, a única diferença será no conteúdo do detalhe da mensagem que contém o resultado do processamento da solicitação de serviço em formato XML. O termo fila é utilizado apenas para designar um repositório de recibos emitidos. A implementação da fila poderá ser feita através de Banco de Dados ou qualquer outra forma,

Pág. 14 / 84


<!-- página 15 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

sendo transparente ao contribuinte que realizará a consulta do processamento efetuado (processos assíncronos).

3.4 Padrão de mensagens dos Web Services As chamadas dos Web Services disponibilizados pelas Secretarias de Fazenda Estaduais ou Secretaria da Receita Federal e os respectivos resultados do processamento são realizados através de mensagens com o seguinte padrão:

<!-- figura 3e6dd3bf2b9e -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Diagrama: padrão de mensagem de chamada / retorno de Web Service
>
> | área de cabeçalho | área de dados |
> |---|---|
> | Estrutura XML de cabeçalho | Estrutura XML definida na documentação do Web Service |

• Área de Cabeçalho – estrutura XML padrão para todas as mensagens de chamada e retorno de resultado dos Web Services disponibilizados pelas Secretarias de Fazenda Estaduais ou Secretaria da Receita Federal, que contém os dados de controle da mensagem. A área de cabeçalho está sendo utilizada para armazenar a versão do leiaute da estrutura XML informado na área de dados. • Área de Dados – estrutura XML variável deve ter conter a estrutura XML definida na documentação do web service acessado.

Abaixo, o leiaute da Área de Cabeçalho padrão:

|  | Área de Cabeçalho |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocor. |  |  | Tam. |  |  | Dec. |  |  | Observação |  |  |
| - |  |  | CabMsg |  |  |  | TAG raiz do |  | G |  |  | - |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | TAG raiz do cabeçalho da mensagem |  |  |
|  |  |  |  |  |  |  | cabeçalho da |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | mensagem |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | Versao |  |  | Versão do leiaute |  |  | A |  |  | - |  |  | N |  |  | 1-1 |  |  | 1-4 |  |  | 2 |  |  | Versão do leiaute (1.00) |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocor. |  |  | Tam. |  |  | Dec. |  |  | Observação |  |
| A01 |  |  | VersaoDados |  |  | Versão do leiaute dos Dados |  |  | A |  |  | raiz |  |  | N |  |  | 1-1 |  |  | 1-4 |  |  | 2 |  |  | O conteúdo deste campo indica a versão do leiaute XML da estrutura XML informada na área de dados da mensagem. |  |  |

O campo VersaoDados deve conter a informação da versão do leiaute da estrutura XML armazenada na área de dados da mensagem. A estrutura XML armazenada na área de dados está definida na documentação do Web Service acessado.

3.4.1 Validação da estrutura XML das Mensagens dos Web Services As informações são enviadas ou recebidas dos Web Services através de mensagens no padrão XML definido na documentação de cada Web Service. As alterações de leiaute e da estrutura de dados XML realizadas nas mensagens são controladas através da atribuição de um número de versão para a mensagem.

Pág. 15 / 84


<!-- página 16 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Um Schema XML é uma linguagem que define o conteúdo do documento XML, descrevendo os seus elementos e a sua organização, além de estabelecer regras de preenchimento de conteúdo e de obrigatoriedade de cada elemento ou grupo de informação. A validação da estrutura XML da mensagem é realizada por um analisador sintático (parser) que verifica se a mensagem atende as definições e regras de seu Schema XML. Qualquer divergência da estrutura XML da mensagem em relação ao seu Schema XML, provoca um erro de validação do Schema XML. A primeira condição para que a mensagem seja validada com sucesso é que ela seja submetida ao Schema XML correto. Assim, os aplicativos do contribuinte devem estar preparados para gerar as mensagens no leiaute em vigor, devendo ainda informar a versão do leiaute da estrutura XML da mensagem no campo VersaoDados da área de cabeçalho da mensagem. Os webs services disponibilizados pelas Secretarias de Fazenda Estaduais ou Secretaria da Receita Federal validam a estrutura XML da mensagem recebida segundo as seguintes regras:

| # | Regra | Erro |  | Crítica |  |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  | obrigatória |  |
| 1 | Estrutura XML da área de cabeçalho inválida | 242 | Sim |  |  |
| 2 | O campo versaoDados não contém uma versão de Schema XML em uso | 238,239 | Sim |  |  |
| 3 | Estrutura XML da área de dados inválida | 215, 225 | Sim |  |  |

3.4.2 Schemas XML das Mensagens dos Web Services Toda mudança de leiaute das mensagens dos Web Sevices implica na atualização do seu respectivo Schema XML. A identificação da versão dos Schemas será realizada com o acréscimo do número da versão no nome do arquivo precedida da literal ‘_v’, como segue: EnvNFe_v103.xsd (Schema XML de Envio de NFe, versão 1.03); RetCancNFe_v110.xsd (Schema XML do Retorno de Cancelamento de NFe, versão 1.10); tiposNFe_v1015.xsd (Schema XML dos tipos básicos da NFe, versão 10.15). A maioria dos Schemas XML da NF-e utilizam as definições de tipos básicos ou tipos complexos que estão definidos em outros Schemas XML (ex.: tiposNFE.xsd, nfeNFE.xsd, etc.), nestes casos, a modificação de versão do Schema básico será repercutida no Schema principal. Por exemplo, os tipos numéricos de 15 posições com 2 decimais, são definidos no Schema tiposNFE.xsd, caso ocorra alguma modificação na definição deste tipo, todos os Schemas que utilizam este tipo básico devem ter a sua versão atualizada e as declarações “import” ou “include” devem ser atualizadas com o nome do Schema básico atualizado.

|  | Exemplo de Schema XML - nfe.xsd |  |
| --- | --- | --- |
| &lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;xs:schema xmlns:ds="http://www.w3.org/2000/09/xmldsig#" xmlns:xs="http://www.w3.org/ &lt;xs:importnamespace="http://www.w3.org/2000/09/xmldsig#" schemaLocation= "xml &lt;xs:include schemaLocation="tiposNFe_v101.xsd"/&gt; &lt;xs:complexType name="TNFe"&gt; &lt;xs:annotation&gt; |  |  |

Pág. 16 / 84


<!-- página 17 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

&lt;xs:documentation&gt;Tipo Dados da Nota Fiscal Eletrônica &lt;/xs:docum&gt; &lt;/xs:annotation&gt; &lt;xs:sequence&gt; As modificações de leiaute das mensagens dos Web Services podem ser causadas por necessidades técnicas ou em razão da modificação de alguma legislação. As modificações decorrentes de alteração da legislação deverão ser implementadas nos prazos previstos no ato normativo que introduziu a alteração. As modificações de ordem técnica serão divulgadas pela Coordenação Técnica do ENCAT e poderão ocorrer sempre que se fizerem necessárias.

3.4.3 Liberação das versões dos Esquemas para o Projeto da Nota Fiscal Eletrônica Os esquemas válidos para o Projeto da Nota Fiscal Eletrônica serão disponibilizados no sitio nacional do Projeto (www.nfe.fazenda.gov.br), e serão liberados após autorização da equipe de Gestão do Projeto formada pelos Líderes dos Projetos nos Estados e representante das Empresas. A cada nova liberação será disponibilizado um arquivo zipado contendo o conjunto de esquemas a serem utilizados pelas empresas para a geração dos arquivos XML. Este arquivo será denominado “Pacote de Liberação” e será numerado seqüencialmente. Os pacotes de liberação serão identificados pelas letras “PL”, seguida do número do pacote. Exemplificando: O pacote PL_001.zip representa o “Pacote de Liberação” nº 1 de esquemas da Nota Fiscal Eletrônica. Os esquemas válidos estão contidos no pacote de liberação e são identificados pelo seu nome, seguido da versão do respectivo esquema. Assim, para o esquema de “Envio de Lotes de Nota Fiscal Eletrônica”, corresponderá um arquivo com a extensão .XSD, que terá o nome de “enviNFE_v999.xsd”, onde v999, corresponde a versão do respectivo esquema. Para identificar quais os esquemas que sofreram alteração em um determinado pacote liberado, deve-se comparar o número da versão do esquema deste pacote com o do pacote anterior. Exemplificando:

| PACOTE | PL_001.ZIP | PL_002.ZIP |
| --- | --- | --- |
| DATA LIBERAÇÃO | 01/04/2006 | 01/06/2006 |
| ESQUEMAS | enviNFe_v100.xsd | enviNFe_v130.xsd |
|  | inutNFe_v100.xsd | inutNFe_v100.xsd |
|  | cancNFe_v100.xsd | cancNFe_v100.xsd |
|  | tiposNFe_v100.xsd | tiposNFe_v101.xsd |

Para as atualizações de versões que decorrem de correção de regra de validação, modificação da obrigatoriedade de campo, etc., que não modificam a estrutura do Schema através da inclusão ou exclusão de campos, serão liberados novos pacotes de liberação sem a atualização do número do pacote. Nestas situações os pacotes mais recentes serão identificados com o acréscimo de letras minúscula do alfabeto, como por exemplo: PL_002a.ZIP, indicando que se trata da primeira versão corrigida do PL_002.ZIP

Pág. 17 / 84


<!-- página 18 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

3.4.4 Controle de Versão O controle de versão de cada um dos esquemas válidos para o Projeto Nota Fiscal Eletrônica compreende uma definição nacional sobre:

• qual a versão vigente (versão mais atualizada); • quais são as versões anteriores ainda suportada por todas as SEFAZ. Este controle de versões permite a adaptação dos sistemas de informática das empresas participantes do Projeto em diferentes datas. Ou seja, algumas empresas poderão estar com uma versão de leiaute mais atualizada, enquanto outras empresas poderão ainda estar operando com mensagens em um leiaute anterior. Não estão previstas mudanças freqüentes de leiaute de mensagens e as empresas deverão ter um prazo razoável para implementar as mudanças necessárias, conforme acordo operacional a ser estabelecido. Mensagens recebidas com uma versão de leiaute não suportada serão rejeitadas com uma mensagem de erro específica.

4. Web Services Os Web Services disponibilizam os serviços que serão utilizados pelos aplicativos dos contribuintes. O mecanismo de utilização dos Web Services segue as seguintes premissas:

a) Será disponibilizado um Web Service por serviço, existindo um método para cada tipo de serviço. Essa diferenciação ocorre também na definição das mensagens, conforme será visto adiante; b) Para os serviços assíncronos, o método de envio retorna uma mensagem de confirmação de recebimento da solicitação de serviço com o recibo e a data e hora local de recebimento da solicitação ou retorna uma mensagem de erro. As Secretarias de Fazenda Estaduais se comprometem a processar os lotes de notas fiscais recebidas em até 3 minutos em no mínimo 95% do total do volume recebido no período de 24 horas. Este indicador de performance será constantemente avaliado e aperfeiçoado pelo Comitê Gestor e os contribuintes integrantes do piloto. A qualquer momento as empresas poderão verificar a performance do serviço de processamento dos lotes, verificando o tempo médio de resposta do serviço nos últimos 5 minutos. Se para a empresa o tempo de resposta não for aceitável (mais de 3 minutos), esta poderá optar por entrar em contingência, ou seja, emitir nota fiscal em papel. No recibo de recepção do lote, também será informado o tempo médio de resposta do serviço nos últimos 5 minutos. Cada Portal de Secretaria de Fazenda Estadual disponibilizará o resultado do processamento do lote por um período mínimo de 24 horas (nfeRetRecepcao). Após o término do processamento, a informação da situação atual de cada nota será disponibilizada para consulta individual (nfeConsultaNF).

Pág. 18 / 84


<!-- página 19 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

c) Para os serviços síncronos, o envio da solicitação e a obtenção do retorno serão realizados na mesma conexão através de um único método. d) Os arquivos WSDL encontram-se no Anexo IV deste manual.

4.1 Web Service - NfeRecepcao

Transmissão de Lote de NF-e

<!-- figura aab774a2ec34 -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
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

Pág. 19 / 84


<!-- página 20 -->

Nota Fiscal Eletrônica

<!-- figura f397b3928b65 -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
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

Pág. 20 / 84


<!-- página 21 -->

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

Pág. 21 / 84


<!-- página 22 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A seguir são extraídas todas NF-e das mensagens de envio de lote e validadas as seguintes regras de negócio para cada NF-e:

| # | Regra | Erro | Ação |  | Crítica |  |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  | obrigatóri |  |
|  |  |  |  |  | a |  |
| 1 | Assinatura digital da NF-e inválida | 202, 290- 297 | Rejeição | Sim |  |  |
| 2 | Emitente não autorizado | 203 | Rejeição | Sim |  |  |
| 3 | CNPJ emissor inválido | 207 | Rejeição | Sim |  |  |
| 4 | Certificado Digital não é do emissor | 213 | Rejeição | Sim |  |  |
| 5 | Número da IE emissor inválido | 209, 229 | Rejeição | Sim |  |  |
| 6 | IE do emitente não vinculada ao CNPJ | 231 | Rejeição | Sim |  |  |
| 7 | Data de emissão inválida | 212, 228 | Rejeição | Sim |  |  |
| 8 | UF do emissor diferente da UF autorizadora | 226 | Rejeição | Sim |  |  |
| 9 | DV do CNPJ/CPF do destinatário inválido | 208, 237 | Rejeição | Sim |  |  |
| 10 | DV da IE do destinatário inválido | 210, 232 | Rejeição | Sim |  |  |
| 11 | IE do destinatário não vinculada ao CNPJ | 233, 234 | Rejeição | Não |  |  |
| 12 | DV da Chave de Acesso da NF-e inválido (Montar a Chave de Acesso para verificar) | 236 | Rejeição | Sim |  |  |
| 13 | Campo ID diferente da informada na chave de Acesso da NF-e | 227 | Rejeição | Sim |  |  |
| 14 | NF-e já se encontra autorizada, denegada, cancelada ou inutilizada | 204, 205, 206, 218 | Rejeição | Sim |  |  |
| 15 | Emissor em situação irregular perante o Fisco | 301 | Denegação | Sim |  |  |
| 16 | Destinatário em situação irregular perante o Fisco da UF na operação interna | 302 | Denegação | Não |  |  |
| 17 | DV da inscrição SUFRAMA inválido | 235 | Rejeição | Sim |  |  |

A validação da NF-e poderá resultar em:

• Autorização de uso – a NF-e será armazenada no Banco de Dados; • Rejeição – a NF-e não será gravada no Banco de Dados podendo ser corrigida e novamente transmitida; • Denegação de uso – a NF-e será armazenada no Banco de Dados com esse status nos casos de irregularidade fiscal do emitente ou do destinatário.

Ou seja:

| Validação |  |  | Conseqüência |  |  |
| --- | --- | --- | --- | --- | --- |
| NF-e | Emitente | Destinatário (a critério da UF) | Situação da NF-e | Para o contribuinte | Banco de Dados |
| Inválida | Irrelevante | Irrelevante | Rejeição | Corrigir NF-e | Não gravar |
| Válida | Irregular | Irregular | Denegação de uso | A operação não poderá ser realizada | Gravar |
| Válida | Regular | Regular | Autorização de uso | A operação poderá ser realizada | Gravar |

O resultado do processamento do lote será disponibilizado na fila de saída e conterá o resultado da validação de cada NF-e contida no lote.

Pág. 22 / 84


<!-- página 23 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 6f4c15f50084 -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Fluxo: Processar NF-e (diagrama de atividades "cd Processar NF-e")
>
> Texto acima: "Abaixo o diagrama que ilustra as situações apresentadas acima:"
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

Abaixo o diagrama que ilustra as situações apresentadas acima:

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

Emitente é autorizado? NF-e é assinada pelo CNPJ do emitente?

Sim Sim

Assinatura e integridade da NF-e são válidas?

Sim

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

Pág. 23 / 84


<!-- página 24 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.2 Web Service - NfeRetRecepcao

Consulta Processamento de Lote de NF-e

Secretaria de Fazenda Estadual

<!-- figura dff988be0875 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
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

Pág. 24 / 84


<!-- página 25 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura c2029d935a89 -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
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

Pág. 25 / 84


<!-- página 26 -->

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
| 3 | chNFe | Chave de Acesso da NF-e | 44 | N | Chaves de acesso compostas por Código da UF + AAMM da emissão + CNPJ do Emitente + Modelo, Série e Número da NF- e + Código Numérico + DV. |
| 4 | dhRecbto | Data e hora de processamento |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchida com data e hora da gravação no Banco de Dados em caso de Confirmação. Em caso de Rejeição, com data e hora do recebimento do Lote de NF-e enviado. |
| 5 | nProt | Número do Protocolo de Status da NF-e | 15 | N | 1 posição (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2 posições para código da UF; 2 posições ano; 10 seqüencial no ano |
| 6 | digVal | Digest Value da NF-e processada | 28 | C | Utilizado para conferir a integridade da NF- e original. |
| 7 | cStat | Código da mensagem do serviço solicitado | 3 | N | Código do status da mensagem enviada |
| 8 | xMotivo | Descrição do status do serviço solicitado |  | C | Descrição literal do status do serviço solicitado. |
| Assinatura Digital da Mensagem |  |  |  |  |  |
| 9 | Signature | Assinatura XML |  | XML | A decisão de assinar a mensagem fica a critério da UF interessada. |

Descrição Este método oferece a consulta do resultado do processamento de um lote de NF-e. O Web Service irá procurar uma mensagem de envio de lote de NF-e na fila de saída tendo como argumento o CNPJ do requisitante e o número do recibo. Caso a mensagem não seja encontrada na fila de saída, a procura deve ser estendida à fila de entrada. O CNPJ do requisitante será capturado do certificado digital utilizado na autenticação do serviço, devendo ser idêntico ao CNPJ do transmissor. A mensagem de retorno poderá ser:

• Lote processado – com os resultados individuais de processamento da NF-e;

Pág. 26 / 84


<!-- página 27 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• Lote em processamento – o aplicativo do contribuinte deverá fazer uma nova consulta; • Lote não localizado – o aplicativo do contribuinte deverá providenciar o reenvio da mensagem;

4.3 Web Service - NfeCancelamento

Cancelamento de NF-e

<!-- figura 60d010de8ffe -->

> **[Figura, página 27, descrita em texto a partir da imagem]**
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

Pág. 27 / 84


<!-- página 28 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 29d80fc31fa8 -->

> **[Figura, página 28, descrita em texto a partir da imagem]**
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

Pág. 28 / 84


<!-- página 29 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| --- | --- | --- | --- | --- | --- |
| 2 | infCanc |  | xxx | xxx | TAG a ser assinada |
| Serviço solicitado |  |  |  |  |  |
| 3 | xServ | Serviço solicitado |  | C | ‘CANCELAR’ |
| Chave de acesso da NF-e a cancelar |  |  |  |  |  |
| 4 | chNFe | Chave de Acesso da NF-e | 44 | N | Chaves de acesso compostas por Código da UF + AAMM da emissão + CNPJ do Emitente + Modelo, Série e Número da NF- e + Código Numérico + DV. |
| Autorização de Uso |  |  |  |  |  |
| 5 | nProt | Número do Protocolo de Status da NF-e para a Autorização de Uso | 15 | N | 1 posição (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2 posições para código da UF; 2 posições ano; 10 seqüencial no ano |
| Assinatura da Mensagem |  |  |  |  |  |
| 6 | Signature | Assinatura XML |  | XML | Assinatura digital da mensagem, deve ser assinada com o certificado digital do emissor da NF-e objeto de cancelamento. |

Retorno: • Estrutura XML contendo a mensagem do resultado da solicitação de cancelamento:

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| 2 | infCanc |  | xxx | xxx | TAG a ser assinada |
| Situação do serviço solicitado |  |  |  |  |  |
| 3 | chNFe | Chave de Acesso da NF-e | 44 | N | Chaves de acesso compostas por Código da UF + AAMM da emissão + CNPJ do Emitente + Modelo, Série e Número da NF- e + Código Numérico + DV. |
| 4 | dhRecbto | Data e hora de recebimento |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchida com data e hora da gravação no Banco de Dados em caso de Confirmação. Em caso de Rejeição, com data e hora do recebimento do Pedido de Cancelamento. |
| 5 | nProt | Número do Protocolo de Status | 15 | N | 1 posição (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2 posições para código da UF; 2 posições ano; 10 seqüencial no ano |
| 6 | cStat | Código da mensagem do serviço solicitado | 3 | N | Código do status da mensagem enviada |
| 7 | xMotivo | Descrição do status do serviço solicitado |  | C | Descrição literal do status do serviço solicitado. |
| Assinatura Digital da Mensagem |  |  |  |  |  |
| 8 | Signature | Assinatura XML |  | XML | A decisão de assinar a mensagem fica a critério da UF interessada. |

Descrição

Este método é responsável por receber as solicitações referentes ao cancelamento de NF-e. Ao receber a solicitação do transmissor, a aplicação do Portal da Secretaria de Fazenda Estadual realiza o processamento da solicitação e devolve o resultado do processamento para o aplicativo do mesmo.

Pág. 29 / 84


<!-- página 30 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A mensagem de solicitação de cancelamento de NF-e é um documento eletrônico e deve ser assinado digitalmente pelo emitente da NF-e. A aplicação da NF-e deve verificar se a NF-e encontra-se autorizada e não existe impedimento para o cancelamento, fazendo as seguintes verificações:

| # | Regra | Erro |  | Crítica obrigatória |
| --- | --- | --- | --- | --- |
| 1 | Pedido de cancelamento não atende ao esquema XML | 215 | Sim |  |
| 2 | Assinatura digital do pedido de cancelamento inválida | 202, 290- 297 | Sim |  |
| 3 | Certificado Digital não é do emissor | 213 | Sim |  |
| 4 | Emitente não autorizado | 203 | Sim |  |
| 5 | Emitente em situação fiscal irregular | 240 | Sim |  |
| 6 | DV da Chave de Acesso da NF-e inválido | 236 | Sim |  |
| 7 | Inexiste NF-e com a Chave de Acesso informada | 217 | Sim |  |
| 8 | Número da NF-e já inutilizada | 206 | Não |  |
| 9 | NF-e já se encontra denegada | 205 | Sim |  |
| 10 | NF-e já se encontra cancelada | 218 | Sim |  |
| 11 | Recebimento da NF-e já confirmado pelo destinatário | 221 | Sim |  |
| 12 | Circulação da Mercadoria já verificada | 219 | Sim |  |
| 13 | NF-e emitida há mais de 48 horas | 220 | Sim |  |

O cancelamento só poderá ser realizado nota a nota.

4.4 Web Service - NfeInutilizacao

Inutilização de numeração de NF-e

<!-- figura e0abc72c5dd7 -->

> **[Figura, página 30, descrita em texto a partir da imagem]**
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

Pág. 30 / 84


<!-- página 31 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura ac7c6cc6a756 -->

> **[Figura, página 31, descrita em texto a partir da imagem]**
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

Pág. 31 / 84


<!-- página 32 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| Faixa de numeração de NF-e inutilizada |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| 4 | ano | Ano de inutilização da numeração | 2 | N | Ano de inutilização da numeração |
| 4a | cUF | UF do emitente | 2 | N | Código da UF do emitente do Documento Fiscal. Utilizar a Tabela do IBGE de código de unidades da federação. |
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
| 4a | cUF | UF do emitente | 2 | N | Código da UF do emitente do Documento Fiscal. Utilizar a Tabela do IBGE de código de unidades da federação. |
| 5 | mod | Modelo da NF-e | 2 | C | Modelo da NF-e |
| 6 | serie | Série da NF-e | 3 | N | Série da NF-e |
| 7 | nNFIni | Número da NF-e inicial | 9 | N | Número inicial de NF-e a ser inutilizada |
| 8 | nNFFin | Número da NF-e final | 9 | N | Número final de NF-e a ser inutilizada |
| 9 | dhRecbto | Data e hora de recebimento |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchida com data e hora da gravação no Banco em caso de Confirmação. Em caso de Rejeição, com data e hora do recebimento do Pedido de Inutilização. |
| 10 | nProt | Número do Protocolo de Status | 15 | N | 1 posição (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2 posições para código da UF; 2 posições ano; 10 seqüencial no ano |
| 11 | cStat | Código da mensagem do serviço solicitado | 3 | N | Código do status da mensagem enviada |
| 12 | xMotivo | Descrição do status do serviço solicitado |  | C | Descrição literal do status do serviço solicitado. |
| Assinatura Digital da Mensagem |  |  |  |  |  |
| 13 | Signature | Assinatura XML |  | XML | A decisão de assinar a mensagem fica a critério da UF interessada. |

Descrição

Este método será responsável por receber as solicitações referentes à inutilização de faixas de numeração de notas fiscais eletrônicas. Ao receber a solicitação, a aplicação NFE realiza o processamento da solicitação e devolve o resultado do processamento para o aplicativo do transmissor.

Pág. 32 / 84


<!-- página 33 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A mensagem de inutilização de numeração de NF-e é um documento eletrônico e deve ser assinado digitalmente pelo emitente da NF-e.

A inutilização de faixa de numeração não será atendida se existir algum número de nota fiscal eletrônica já utilizado (NF-e autorizada, cancelada ou denegada) ou inutilizado na faixa pretendida, ou ocorra falha em algumas das seguintes verificações:

| # | Regra | Erro |  | Crítica |
| --- | --- | --- | --- | --- |
|  |  |  |  | obrigatória |
| 1 | Pedido de inutilização não atende ao esquema XML | 215 |  |  |
| 2 | Assinatura digital do pedido de inutilização inválida | 202, 290- 297 |  |  |
| 3 | Certificado Digital não é do emissor | 213 |  |  |
| 4 | Emitente não autorizado | 203 |  |  |
| 5 | Emitente em situação fiscal irregular | 240 |  |  |
| 6 | Número inicial da faixa maior que o número final da faixa | 224 |  |  |
| 7 | Quantidade máxima de NF-e a inutilizar ultrapassa limite permitido (1000) | 201 |  |  |
| 8 | Existe um número de NF-e utilizada na faixa de inutilização solicitada | 241 |  |  |
| 9 | UF do emissor diferente da UF autorizadora | 226 |  |  |

Sim Sim

Sim Sim Sim Sim

Sim

Sim

Sim

4.5 Web Service - NfeConsulta

Consulta situação atual da NF-e

<!-- figura 4dc55dcac7d4 -->

> **[Figura, página 33, descrita em texto a partir da imagem]**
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

Pág. 33 / 84


<!-- página 34 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura c0b363285ab4 -->

> **[Figura, página 34, descrita em texto a partir da imagem]**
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
| 3 | chNFe | Chave de Acesso da NF-e | 44 | N | Chaves de acesso compostas por Código da UF + AAMM da emissão + CNPJ do Emitente + Modelo, Série e Número da NF- e + Código Numérico+DV. |

Retorno: • Estrutura XML contendo a mensagem do resultado da consulta de protocolo:

Pág. 34 / 84


<!-- página 35 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Descrição | Tam Max | Tipo | Observação |
| --- | --- | --- | --- | --- | --- |
| Tipo de Leiaute |  |  |  |  |  |
| 1 | versao | Versão do leiaute | 4 | N | Campo de “Atributo” numérico de 2 posições + 2 casas decimais |
| 2 | infProt |  | xxx | xxx | TAG a ser assinada |
| Dados do Protocolo |  |  |  |  |  |
| 3 | chNFe | Chave de Acesso da NF-e | 44 | N | Chaves de acesso compostas por Código da UF + AAMM da emissão + CNPJ do Emitente + Modelo, Série e Número da NF- e + Código Numérico+DV. |
| 4 | dhRecbto | Data e hora de processamento |  | D | AAAA-MM-DDTHH:MM:SS Deve ser preenchida com data e hora da gravação no Banco em caso de Confirmação. Em caso de Rejeição, com data e hora do recebimento do Pedido de Consulta. |
| 5 | nProt | Número do Protocolo de Status da NF-e | 13 | N | 1 posição (1 – Secretaria de Fazenda Estadual 2 – Receita Federal); 2 posições ano; 10 seqüencial no ano |
| 6 | digVal | Digest Value da NF-e processada | 28 | C | Utilizado para conferir a integridade da NF- e original. |
| 7 | cStat | Código da mensagem do serviço solicitado | 3 | N | Código do status da mensagem enviada |
| 8 | xMotivo | Descrição do status do serviço solicitado |  | C | Descrição literal do status do serviço solicitado. |
| Assinatura Digital da Mensagem |  |  |  |  |  |
| 9 | Signature | Assinatura XML |  | XML | A decisão de assinar a mensagem fica a critério da UF interessada. |

Descrição

Este método será responsável por receber as solicitações referentes à consulta do protocolo de notas fiscais eletrônicas enviadas para as Secretarias de Fazendas Estaduais. Seu acesso é permitido apenas pela chave única de identificação da nota fiscal. O aplicativo do contribuinte envia a solicitação para o Web Service da Secretaria de Fazenda Estadual. Ao receber a solicitação a aplicação do Portal da Secretaria de Fazenda Estadual processará a solicitação de consulta, validando a Chave de Acesso da NF-e, e retornará mensagem contendo a situação atual da NF-e na Base de Dados.

4.6 Web Service - NfeStatusServico

Consulta Status do Serviço

<!-- figura 45844fa484aa -->

> **[Figura, página 35, descrita em texto a partir da imagem]**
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

Pág. 35 / 84


<!-- página 36 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Função: serviço destinado à consulta do status do serviço prestado pelo Portal da Secretaria de Fazenda Estadual. Processo: síncrono. Método: nfeStatusServicoNF

Diagrama:

<!-- figura 375a549e8d72 -->

> **[Figura, página 36, descrita em texto a partir da imagem]**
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

Pág. 36 / 84


<!-- página 37 -->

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

Pág. 37 / 84


<!-- página 38 -->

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
| 225 |  |  | Rejeição: Falha no Schema XML da NFe |  |  |
| 226 |  |  | Rejeição: UF do Emitente diverge da UF autorizadora |  |  |
| 227 |  |  | Rejeição: Erro na Chave de Acesso – Campo ID |  |  |
| 228 |  |  | Rejeição: Data de emissão muito atrasada |  |  |
| 229 |  |  | Rejeição: IE do emitente não informada |  |  |
| 230 |  |  | Rejeição: IE do emitente não cadastrada |  |  |
| 231 |  |  | Rejeição: IE do emitente não vinculada ao CNPJ |  |  |
| 232 |  |  | Rejeição: IE do destinatário não informada |  |  |
| 233 |  |  | Rejeição: IE do destinatário não cadastrada |  |  |
| 234 |  |  | Rejeição: IE do destinatário não vinculada ao CNPJ |  |  |
| 235 |  |  | Rejeição: Inscrição SUFRAMA inválida |  |  |
| 236 |  |  | Rejeição: Chave de Acesso da NFe inválido |  |  |
| 237 |  |  | Rejeição: CPF do destinatário inválido |  |  |
| 238 |  |  | Rejeição: Versão do arquivo XML superior à versão vigente |  |  |
| 239 |  |  | Rejeição: Versão do arquivo XML não suportada |  |  |
| 240 |  |  | Rejeição: Cancelamento não homologado, Irregularidade fiscal do emitente |  |  |
| 241 |  |  | Rejeição: Um número da faixa já foi utilizado |  |  |
| 242 |  |  | Rejeição: Falha no Schema XML do cabeçalho |  |  |
| 280 |  |  | Rejeição: Certificado Transmissor Inválido |  |  |
| 281 |  |  | Rejeição: Certificado Transmissor Data Validade |  |  |
| 282 |  |  | Rejeição: Certificado Transmissor sem CNPJ |  |  |
| 283 |  |  | Rejeição: Certificado Transmissor - erro Cadeia de Certificação |  |  |
| 284 |  |  | Rejeição: Certificado Transmissor revogado |  |  |
| 285 |  |  | Rejeição: Certificado Transmissor difere ICP-Brasil |  |  |
| 290 |  |  | Rejeição: Certificado Assinatura Inválido |  |  |
| 291 |  |  | Rejeição: Certificado Assinatura Data Validade |  |  |
| 292 |  |  | Rejeição: Certificado Assinatura sem CNPJ |  |  |
| 293 |  |  | Rejeição: Certificado Assinatura - erro Cadeia de Certificação |  |  |
| 294 |  |  | Rejeição: Certificado Assinatura revogado |  |  |
| 295 |  |  | Rejeição: Certificado Assinatura difere ICP-Brasil |  |  |
| 296 |  |  | Rejeição: Assinatura - Digest difere do calculado |  |  |
| 297 |  |  | Rejeição: Assinatura difere do calculado |  |  |
| 999 |  |  | Rejeição: Erro não catalogado |  |  |
|  | CÓDIGO |  |  | MOTIVOS DE DENEGAÇÃO DE USO |  |
| 301 |  |  | Uso Denegado : Irregularidade fiscal do emitente |  |  |
| 302 |  |  | Uso Denegado : Irregularidade fiscal do destinatário |  |  |

4.8 Padrão de nomes para os arquivos Visando facilitar o processo de guarda dos arquivos pelos legítimos interessados, foi criado um padrão de nome para os diversos tipos de arquivos utilizados pelo sistema NF-e. São eles:

Pág. 38 / 84


<!-- página 39 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• NF-e: O nome do arquivo será a chave de acesso completa com extensão “- nfe.xml”; • Envio de Lote de NF-e: O nome do arquivo será o número do lote com extensão “- env-lot.xml”; • Recibo: O nome do arquivo será o número do lote com extensão “-rec.xml”; • Pedido do Resultado do Processamento do Lote de NF-e: O nome do arquivo será o número do recibo com extensão “-ped-rec.xml”; • Resultado do Processamento do Lote de NF-e: O nome do arquivo será o número do recibo com extensão “-pro-rec.xml”; • Autorização de Uso: O nome do arquivo será a chave de acesso completa com extensão “-aut.xml”; • Denegação de Uso: O nome do arquivo será a chave de acesso completa com extensão “-den.xml”; • Pedido de Cancelamento de NF-e: O nome do arquivo será a chave de acesso completa com extensão “-ped-can.xml”; • Cancelamento de NF-e: O nome do arquivo será a chave de acesso completa com extensão “-can.xml”; • Pedido de Inutilização de Numeração: O nome do arquivo será composto por: Ano de inutilização + CNPJ do emitente + Modelo + Série + Número Inicial + Número Final com extensão “-ped-inu.xml”; • Inutilização de Numeração: O nome do arquivo será composto por: Ano de inutilização + CNPJ do emitente + Modelo + Série + Número Inicial + Número Final com extensão “-inu.xml”; • Pedido de Consulta Situação Atual da NF-e: O nome do arquivo será a chave de acesso completa com extensão “-ped-sit.xml”; • Situação Atual da NF-e: O nome do arquivo será a chave de acesso completa com extensão “-sit.xml”; • Pedido de Consulta do Status do Serviço: O nome do arquivo será: “AAAA-MM- DDTHH:MM:SS” do momento da consulta com extensão “-ped-sta.xml”; • Status do Serviço: O nome do arquivo será: “AAAA-MM-DDTHH:MM:SS” do momento da consulta com extensão “-sta.xml”; O padrão na nomenclatura também facilitará ao aplicativo visualizador da NF-e.

4.9 Tratamento de caracteres especiais no texto de XML Todos os textos de um documento XML passam por uma análise do “parser” específico da linguagem. Alguns caracteres afetam o funcionamento deste “parser”, não podendo aparecer no texto de uma forma não controlada.

Os caracteres que afetam o “parser” são:

• &gt; (sinal de maior), • &lt; (sinal de menor), • &amp; (e-comercial), • “ (aspas), • ‘ (sinal de apóstrofe). Alguns destes caracteres podem aparecer especialmente no campo de Razão Social e Endereço. Para resolver esses casos, é recomendável o uso de uma seqüência de “escape” em substituição ao caractere que causa o problema.

Pág. 39 / 84


<!-- página 40 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

5. Chave de Acesso A Chave de Acesso da Nota Fiscal Eletrônica é representada por uma seqüência de 44 caracteres numéricos, representados da seguinte forma:

|  | Código da UF | AAMM da emissão | CNPJ do Emitente | Modelo | Série | Número da NF-e | Código Numérico | DV |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Quantidade de caracteres | 02 | 04 | 14 | 02 | 03 | 09 | 09 | 01 |

O Dígito Verificador (DV) irá garantir a integridade da chave de acesso, protegendo-a principalmente contra digitações erradas. CÁLCULO DO DÍGITO VERIFICADOR DA CHAVE DE ACESSO DA NF-e

O dígito verificador da chave de acesso da NF-e é baseado em um cálculo do modulo 11. O modulo 11 de um número é calculado multiplicando-se cada algarismo pela seqüência de multiplicadores 2,3,4,5,6,7,8,9,2,3, ... posicionados da direita para a esquerda.

A somatória dos resultados das ponderações dos algarismos é dividida por 11 e o DV (dígito verificador) será a diferença entre o divisor (11) e o resto da divisão:

DV = 11 - (resto da divisão) Quando o resto da divisão for 0 (zero) ou 1 (um), o DV deverá ser igual a 0 (zero). Exemplo: consideremos que a chave de acesso fosse a seguinte seqüência de caracteres:

| A CHAVE DE ACESSO | 5 | 2 | 0 | 6 | 0 | 4 | 3 | 3 | 0 | 0 | 9 | 9 | 1 | 1 | 0 | 0 | 2 | 5 | 0 | 6 | 5 | 5 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 8 | 0 | 0 | 2 | 6 | 7 | 3 | 0 | 1 | 6 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B PESOS | 4 | 3 | 2 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
| C PONDERAÇÃO (A*B) | 20 | 6 | 0 | 54 | 0 | 28 | 18 | 15 | 0 | 0 | 18 | 81 | 8 | 7 | 0 | 0 | 8 | 15 | 0 | 54 | 40 | 35 | 0 | 5 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 32 | 0 | 0 | 18 | 48 | 49 | 18 | 0 | 4 | 18 | 2 |

Somatória das ponderações = 644

Dividindo a somatória das ponderações por 11 teremos, 644 /11 = 58 restando 6.

Como o dígito verificador DV = 11 - (resto da divisão), portando 11 - 6 = 5

Neste caso o DV da chave de acesso da NF-e é igual a "5", valor este que deverá compor a chave de acesso totalizando a uma seqüência de 44 caracteres.

6. Código de Barra O padrão de código de barras a ser impresso no DANFE é o CODE-128C. O referido código de barras deverá representar apenas a chave única de acesso do arquivo da nota fiscal eletrônica, com 44 posições. A impressão do código de barras no DANFE tem a finalidade de facilitar e agilizar a captura da chave de acesso da NF-e para consulta da veracidade da mesma nos portais estaduais e da Receita Federal. Com a chave de acesso poderá ser realizada a consulta integral ou resumida de uma Nota Fiscal Eletrônica e sua situação, bem como a visualização da autorização de uso da mesma. Dentre outras finalidades do código, destacamos também o

Pág. 40 / 84


<!-- página 41 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

registro do trânsito de mercadorias nos Postos Fiscais e, a critério de cada unidade federada, a disponibilização do arquivo da NF-e consultada.

O conjunto de caracteres representativos do Código de Barras CODE-128C encontra-se no Anexo V deste manual. Como o código de barras deverá representar apenas a chave de acesso da NF-e de 44 posições. Para a impressão do mesmo será considerada a seguinte estrutura de simbolização:

| Start C | Chave de acesso da NF- e | DV | Stop |
| --- | --- | --- | --- |

Margem clara

Margem clara

Margem Clara: Espaço claro, que não contém nenhuma marca legível por máquina, existente à esquerda e à direita do código para evitar interferência na decodificação da simbologia. A margem clara também é chamada de "área livre", "zona de silêncio" ou "margem de silêncio". Start C: inicia a codificação dos dados CODE-128C de acordo com o conjunto de caracteres. O Start C não representa nenhum caractere. Chave de acesso da NF-e: representa o conjunto de 44 caracteres da chave de acesso da NF-e. DV: dígito verificador da simbologia. Stop: caractere de parada, indica o final do código ao leitor óptico. O código de barras deverá ser impresso com resolução mínima de 300 dpi, devendo ser observada a área reservada no DANFE de 3 x 9 cm. Altura da barra: no intuito de propiciar melhor área de leitura, a altura da barra não poderá ser inferior a 1,5 cm e nem superior a 2,5 cm. Largura da barra: considerando que para cada símbolo da barra são codificados dois caracteres, então teremos: Tamanho do campo chave de acesso = 44 (caracteres) / 2 = 22 (símbolos) Considerando que cada símbolo possui 11 (módulos) * 22 (símbolos) = 242 posições Margem clara = deve ter no mínimo a dimensão de 10 (módulos) * 2 = 20 posições Start C = 11 (módulos) = 11 posições DV = 11 (módulos) = 11 posições Stop = 13 (módulos) = 13 posições Tamanho total da simbologia = 242 + 20 + 11 + 11 + 13 = 297 (posições) Largura máxima de cada módulo da barra = 9 cm / 297 (posições) = 0,03 cm

Pág. 41 / 84


<!-- página 42 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

6.1 CÁLCULO DO DÍGITO VERIFICADOR DO CODE-128C O dígito verificador é baseado em um cálculo do modulo 103 considerando a soma ponderada dos valores de cada um dos dígitos na mensagem que está sendo codificada, incluindo o valor do caractere de início (start). Exemplo: consideremos que a chave de acesso fosse apenas de oito caracteres e contivesse o seguinte número: 09758364

| Chave de acesso |  | START |  |  | 09 |  |  | 75 | 83 |  | 64 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Seqüência | A |  |  | 1 |  |  | 2 |  | 3 |  | 4 |
| Valor do caractere | B | 105 |  | 9 |  |  | 75 |  | 83 |  | 64 |
| Valor Ponderado (A X B) | C | 105 |  | 9 |  |  | 150 |  | 249 |  | 256 |

• Na linha valor do caractere foi incluso o valor 105 que corresponde ao valor do caractere de início (start) para o padrão Code C. • Excetuando o caractere de start, os demais valores dos caracteres coincidem com os valores da chave de acesso, isto porque estamos utilizando o padrão Code C de codificação que é exclusivamente numérico. • O dígito verificador do código será o resto da divisão da somatória dos valores ponderados dividido por 103 (módulo 103). Assim o dígito verificador será:

• Valor da soma ponderada = (1x105)+(1x9)+(2x75)+(3x83)+(4x64) = 769 • 769/103 = 7 resta 48, assim o DV é 48

6.2 REPRESENTAÇÃO SIMBÓLICA DO CÓDIGO

| START |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 09 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 83 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 64 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | DV = 48 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | STOP |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | B |  |  | S |  |  | B |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B | S |  |  | B |  |  | S |  |  | B |  | S |  |  | B |  | S |  | B |  |  | S |  | B |  |  | S |  |  | B |  |
| 2 |  |  | 1 |  |  | 1 |  |  | 2 |  | 3 |  |  | 2 |  |  | 2 |  |  | 2 |  |  | 1 |  |  | 2 |  |  | 1 |  |  | 3 |  |  | 2 |  |  | 4 |  |  | 1 |  |  | 2 |  |  | 1 |  |  | 1 |  |  | 1 |  |  | 1 |  | 4 |  |  | 2 |  |  | 1 |  |  | 2 |  |  | 1 |  |  | 1 |  |  | 1 |  |  | 4 |  |  | 2 |  |  | 2 |  |  | 3 |  | 1 |  | 3 |  |  | 1 |  |  | 2 |  | 1 |  |  | 2 |  |  | 3 | 3 |  |  | 1 |  |  | 1 |  | 1 |  |  | 2 |  |  |

A seqüência de barras está descrita na tabela do Anexo V deste manual. B = barra preta S = espaço ou barra branca A numeração abaixo indica quantas vezes a barra deverá ser impressa no símbolo.

7. DANFE O DANFE é um documento fiscal auxiliar impresso em papel com o objetivo de:

a) Acompanhar o trânsito de mercadorias; b) Colher a firma do destinatário/tomador para comprovação de entrega das mercadorias ou prestação de serviços; c) Auxiliar a escrituração da NF-e no destinatário não receptor de NF-e; O DANFE poderá ser emitido em mais de uma folha, assim um DANFE poderá ter tantas folhas quantas forem necessárias para discriminação das mercadorias, conforme leiaute descrito no Anexo II e III deste manual.

8. Contingência

Pág. 42 / 84


<!-- página 43 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Durante a fase inicial do piloto, exclusivamente em casos de contingência do Portal da Secretaria de Fazenda Estadual, as empresas emitirão as Notas Fiscais em formulário contínuo, não sendo necessária a transmissão do arquivo da NF-e após o término da contingência.

Será utilizado o método “nfeStatusServico” para identificar o status operacional do Portal da Secretaria de Fazenda Estadual. Para tempo de resposta, informado no método, superior a 3 (três) minutos ou ausência de retorno, caberá à Empresa decidir pela utilização do processo de contingência definido no parágrafo anterior. Também através deste método a Empresa deverá identificar a saída do estado de contingência. Antes de entrar em contingência a Empresa também deverá verificar o status operacional de sua rede interna.

9. Ambiente de Homologação / Produção As empresas do Piloto e as Secretarias de Fazenda Estaduais, deverão manter um ambiente específico para homologação da integração entre suas aplicações. Somente após a aprovação das equipes de TI e negócios envolvidas no projeto é que a aplicação será transferida para o ambiente de produção, visando o efetivo início do processo de emissão de NF-e válidas.

10. Relação das Empresas Integrantes do Piloto

1. Cervejarias Kaiser S.A. 2. Companhia Ultragaz S.A. 3. Dimed Distribuidora de Medicamentos S.A. 4. Eletropaulo Metropolitana Eletricidade de São Paulo S.A. 5. Eurofarma Laboratórios Ltda. 6. Ford Motor Company Brasil Ltda. 7. General Motors do Brasil Ltda. 8. Gerdau Aços Longos S.A. 9. Office Net do Brasil S.A 10. Petrobrás - Distribuidora de Petróleo 11. Petrobras - Petróleo Brasileiro S.A. 12. Robert Bosch Limitada 13. Sadia S.A. 14. Siemens VDO Automotive Ltda. 15. Souza Cruz S.A. 16. Telefônica - Telesp Telecomunicações de São Paulo S.A. 17. Toyota do Brasil 18. Volkswagen do Brasil Indústria de Veículos Automotores Ltda. 19. Wickbold &amp; Nosso Pão Indústrias Alimentícias Ltda.

Pág. 43 / 84


<!-- página 44 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

11. Anexo I

|  | 1. Nota Fiscal eletrônica |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
|  | - |  |  | NFe |  |  | TAG raiz da NF-e |  |  | G |  |  | - |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | TAG raiz da NF-e |  |
|  | 1.1 Dados da Nota Fiscal eletrônica |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
|  | A01 |  |  | infNFe |  |  | TAG de grupo das informações |  |  | G |  |  | Raiz |  |  | - |  |  | 1-1 |  |  | - |  |  |  |  |  | TAG de grupo que contém as |  |
|  |  |  |  |  |  |  | da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | informações da NF-e |  |
| A02 |  |  | versao |  |  | Versão do leiaute |  |  | A |  |  | - |  |  | N |  |  | 1-1 |  |  | 1-4 |  |  | 2 |  |  | Versão do leiaute “1.05” |  |  |
| A03 |  |  | Id |  |  | Identificador da TAG a ser assinada |  |  | ID |  |  | - |  |  | C |  |  | 1-1 |  |  |  |  |  |  |  |  | informar a chave de acesso da NF- e precedida do literal ‘NFe’ |  |  |
| A04 |  |  | pk_nitem |  |  | regra para que a numeração do item de detalhe da NF-e seja única. |  |  | RC |  |  | - |  |  | - |  |  | 1-1 |  |  |  |  |  |  |  |  | Regra de validação do item de detalhe da NF-e. |  |  |
|  | 1.1.1 Identificação da Nota Fiscal eletrônica |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | B01 |  |  | ide |  |  | TAG de grupo das informações |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | de identificação da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| B02 |  |  | cUF |  |  | Código da UF do emitente do Documento Fiscal |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Código da UF do emitente do Documento Fiscal. Utilizar a Tabela do IBGE de código de unidades da federação (Observação 2). |  |  |
| B03 |  |  | cNF |  |  | Código Numérico que compõe a Chave de Acesso |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 9 |  |  |  |  |  | Código numérico que compõe a Chave de Acesso. Número aleatório gerado pelo emitente para cada NF-e para evitar acessos indevidos da NF-e. |  |  |
| B04 |  |  | natOp |  |  | Descrição da Natureza da Operação |  |  | E |  |  | B01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| B041 |  |  | indPag |  |  | Indicador da forma de pagamento |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – pagamento à vista; 1 – pagamento à prazo. |  |  |
| B05 |  |  | mod |  |  | Código do Modelo do Documento Fiscal |  |  | E |  |  | B01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Utilizar o código 55 para identificação da NF-e, emitida em substituição ao modelo 1 ou 1A. |  |  |
| B06 |  |  | serie |  |  | Série do Documento Fiscal |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  | Série do Documento Fiscal, |  |  |

Pág. 44 / 84


<!-- página 45 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  |  | informar 0 (zero) para série única. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B07 | nNF | Número do Documento Fiscal | E | B01 | N | 1-1 | 1-9 |  | Número do Documento Fiscal. |
| B08 | dEmi | Data de emissão do Documento Fiscal | E | B01 | D | 1-1 |  |  | Formato “AAAA-MM-DD” |
| B09 | dSaiEnt | Data de Saída ou da Entrada da Mercadoria/Produto | E | B01 | D | 0-1 |  |  | Formato “AAAA-MM-DD” |
| B10 | tpNF | Tipo do Documento Fiscal | E | B01 | N | 1-1 | 1 |  | 0-entrada / 1-saída |
| B11 | cMunFG | Código do Município de Ocorrência do Fato Gerador | E | B01 | N | 1-1 | 7 |  | Informar o município de ocorrência do fato gerador do ICMS. Utilizar a Tabela do IBGE (Observação 3) |
| B12 | refNFe | Chave de acesso das NF-e referenciadas | CE | B01 | N | 0-N | 44 |  | Informar a Chave de acesso composta da(s) NF-e referenciadas (campo B12) e/ou as informações da NF referenciadas (grupo B120). |
| B120 | refNF | Informação das NF referenciadas | CG | B01 |  | 0-N |  |  |  |
| B121 | cUF | Código da UF do emitente do Documento Fiscal | E | B120 | N | 1-1 | 2 |  | Utilizar a Tabela do IBGE (Observação 2) |

<!-- figura 1107cf22c302 -->

> **[Figura, página 45, descrita em texto a partir da imagem]**
>
> Diagrama: escolha da referência a documento fiscal (refNFe ou refNF)
>
> Escolha opcional (caixa tracejada), ocorrência `0..∞`. Um destes:
> - `nfe:refNFe`: Chave de acesso das NF-e referenciadas. Chave de acesso compostas por Código da UF (tabela do IBGE) + AAMM da emissão + CNPJ do Emitente + modelo, série e número da NF-e Referenciada + Código Numérico.
> - `nfe:refNF` (em ordem):
>   - `nfe:cUF`: Código da UF do emitente do Documento Fiscal. Utilizar a Tabela do IBGE.
>   - `nfe:AAMM`: AAMM da emissão
>   - `nfe:CNPJ`: CNPJ do emitente do documento fiscal referenciado
>   - `nfe:mod`: Código do modelo do Documento Fiscal. Utilizar o código 01 para NF modelo 01
>   - `nfe:serie`: Série do Documento Fiscal, informar zero se inexistente.
>   - `nfe:nNF` (sem descrição visível na figura)

Pág. 45 / 84


<!-- página 46 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| B122 |  |  | AAMM |  |  | Ano e Mês de emissão da NF-e |  |  | E |  |  | B120 |  |  | N |  |  | 1-1 |  |  | 4 |  |  |  |  |  | AAMM da emissão da NF-e |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B123 |  |  | CNPJ |  |  | CNPJ do emitente |  |  | E |  |  | B120 |  |  | C |  |  | 1-1 |  |  | 14 |  |  |  |  |  | Informar o CNPJ do emitente da NF |  |  |
| B124 |  |  | mod |  |  | Modelo do Documento Fiscal |  |  | E |  |  | B120 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Informar o código do modelo do Documento fiscal: 01 – modelo 01 |  |  |
| B125 |  |  | serie |  |  | Série do Documento Fiscal |  |  | E |  |  | B120 |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  | Informar a série do documento fiscal (informar zero se inexistente). |  |  |
| B126 |  |  | nNF |  |  | Número do Documento Fiscal |  |  | E |  |  | B120 |  |  | N |  |  | 1-1 |  |  | 1-9 |  |  |  |  |  | 1 – 999999999 |  |  |
| B13 |  |  | tpImp |  |  | Formato de Impressão do DANFE |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 1-Retrato/ 2-Paisagem |  |  |
| B14 |  |  | tpEmis |  |  | Forma de Emissão da NF-e |  |  | E |  |  | B01 |  |  | C |  |  | 1-1 |  |  | 1 |  |  |  |  |  | N-Normal/ C-Contingência |  |  |
| B17 |  |  | cDV |  |  | Dígito Verificador da Chave de Acesso da NF-e |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Informar o DV da Chave de Acesso da NF-e, o DV será calculado com a aplicação do algoritmo módulo 11 (base 2,9) da Chave de Acesso. (vide item 5 do Manual de Integração) |  |  |
|  | 1.1.2 Identificação do Emitente da Nota Fiscal eletrônica |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | C01 |  |  | emit |  |  | TAG de grupo de identificação do |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | Grupo com as informações do |  |
|  |  |  |  |  |  |  | emitente da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | emitente da NF-e |  |
| C02 |  |  | CNPJ |  |  | CNPJ do emitente |  |  | E |  |  | C01 |  |  | C |  |  | 1-1 |  |  | 14 |  |  |  |  |  | Informar os zeros não significativos. |  |  |
| C03 |  |  | xNome |  |  | Razão Social ou Nome do emitente |  |  | E |  |  | C01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| C04 |  |  | xFant |  |  | Nome fantasia |  |  | E |  |  | C01 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| C05 |  |  | enderEmit |  |  |  | TAG de grupo do Endereço do |  | G |  |  | C01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | emitente |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| C06 |  |  | xLgr |  |  | Logradouro |  |  | E |  |  | C05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| C07 |  |  | nro |  |  | Número |  |  | E |  |  | C05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| C08 |  |  | xCpl |  |  | Complemento |  |  | E |  |  | C05 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| C09 |  |  | xBairro |  |  | Bairro |  |  | E |  |  | C05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| C10 |  |  | cMun |  |  | Código do município |  |  | E |  |  | C05 |  |  | N |  |  | 1-1 |  |  | 1-7 |  |  |  |  |  | Utilizar a Tabela do IBGE (Observação 3) |  |  |
| C11 |  |  | xMun |  |  | Nome do município |  |  | E |  |  | C05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| C12 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | C05 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Informar ‘EX ‘para operações com o exterior. |  |  |
| C13 |  |  | CEP |  |  | Código do CEP |  |  | E |  |  | C05 |  |  | N |  |  | 0-1 |  |  | 8 |  |  |  |  |  | Informar os zeros não significativos. |  |  |
| C14 |  |  | cPais |  |  | Código do País |  |  | E |  |  | C05 |  |  | N |  |  | 0-1 |  |  | 4 |  |  |  |  |  | Utilizar a Tabela do BACEN (Observação 4). |  |  |

Pág. 46 / 84


<!-- página 47 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| C15 |  |  | xPais |  |  | Nome do País |  |  | E |  |  | C05 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C16 |  |  | fone |  |  | Telefone |  |  | E |  |  | C05 |  |  | N |  |  | 0-1 |  |  | 1-10 |  |  |  |  |  |  |  |  |
| C17 |  |  | IE |  |  | IE |  |  | E |  |  | C01 |  |  | C |  |  | 1-1 |  |  | 2-14 |  |  |  |  |  |  |  |  |
| C18 |  |  | IEST |  |  | IE do Substituto Tributário |  |  | E |  |  | C01 |  |  | C |  |  | 0-1 |  |  | 2-14 |  |  |  |  |  |  |  |  |
| C19 |  |  | IM |  |  | Inscrição Municipal |  |  | E |  |  | C01 |  |  | C |  |  | 0-1 |  |  | 1-15 |  |  |  |  |  |  |  |  |
|  | 1.1.3 Identificação do Fisco Emitente da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | D01 |  | avulsa |  |  |  |  |  |  |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  | Informações do fisco emitente, |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | grupo de uso exclusivo do fisco. |  |
| D02 |  |  | CNPJ |  |  | CNPJ do órgão emitente |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 14 |  |  |  |  |  | Informar os zeros não significativos. |  |  |
| D03 |  |  | xOrgao |  |  | Órgão emitente |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| D04 |  |  | matr |  |  | Matrícula do agente |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| D05 |  |  | xAgente |  |  | Nome do agente |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| D06 |  |  | fone |  |  | Telefone |  |  | E |  |  | D01 |  |  | N |  |  | 1-1 |  |  | 1-10 |  |  |  |  |  |  |  |  |
| D07 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| D08 |  |  | nDAR |  |  | Número do Documento de Arrecadação de Receita |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| D09 |  |  | dEmi |  |  | Data de emissão do Documento de Arrecadação |  |  | E |  |  | D01 |  |  | D |  |  | 1-1 |  |  | - |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| D10 |  |  | vDAR |  |  | Valor Total constante no Documento de arrecadação de Receita |  |  | E |  |  | D01 |  |  | N |  |  | 1-1 |  |  | 1-15 |  |  | 2 |  |  |  |  |  |
| D11 |  |  | repEmi |  |  | Repartição Fiscal emitente |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| D12 |  |  | dPag |  |  | Data de pagamento do Documento de Arrecadação |  |  | E |  |  | D01 |  |  | D |  |  | 0-1 |  |  | - |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
|  | 1.1.4 Identificação do Destinatário da Nota Fiscal eletrônica |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | E01 |  |  | dest |  |  | TAG de grupo de identificação do |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | Grupo com as informações do |  |
|  |  |  |  |  |  |  | Destinatário da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | destinatário da NF-e. |  |
| E02 |  |  | CNPJ |  |  | CNPJ do destinatário |  |  | CE |  |  | E01 |  |  | C |  |  | 1-1 |  |  | 0 ou14 |  |  |  |  |  | Informar o CNPJ ou o CPF do destinatário, preenchendo os zeros não significativos. Não informar o Conteúdo do CNPJ se a operação for realizada com o exterior. |  |  |
| E03 |  |  | CPF |  |  | CPF do destinatário |  |  | CE |  |  | E01 |  |  | C |  |  | 1-1 |  |  | 11 |  |  |  |  |  |  |  |  |

Pág. 47 / 84


<!-- página 48 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| E04 |  |  | xNome |  |  | Razão Social ou nome do destinatário |  |  | E |  |  | E01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E05 |  |  | enderDest |  |  |  | TAG de grupo de endereço do |  | G |  |  | E01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | Destinatário da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| E06 |  |  | xLgr |  |  | Logradouro |  |  | E |  |  | E05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| E07 |  |  | nro |  |  | Número |  |  | E |  |  | E05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| E08 |  |  | xCpl |  |  | Complemento |  |  | E |  |  | E05 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| E09 |  |  | xBairro |  |  | Bairro |  |  | E |  |  | E05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| E10 |  |  | cMun |  |  | Código do município |  |  | E |  |  | E05 |  |  | N |  |  | 1-1 |  |  | 1-7 |  |  |  |  |  | Utilizar a Tabela do IBGE (Observação 3). |  |  |
| E11 |  |  | xMun |  |  | Nome do município |  |  | E |  |  | E05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| E12 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | E05 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Informar ‘EX’ para operações com o exterior. |  |  |
| E13 |  |  | CEP |  |  | Código do CEP |  |  | E |  |  | E05 |  |  | N |  |  | 0-1 |  |  | 8 |  |  |  |  |  | Informar os zeros não significativos. |  |  |
| E14 |  |  | cPais |  |  | Código do País |  |  | E |  |  | E05 |  |  | N |  |  | 0-1 |  |  | 1-4 |  |  |  |  |  | Utilizar a Tabela do BACEN (Observação 4). |  |  |
| E15 |  |  | xPais |  |  | Nome do País |  |  | E |  |  | E05 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| E16 |  |  | fone |  |  | Telefone |  |  | E |  |  | E05 |  |  | N |  |  | 0-1 |  |  | 1-10 |  |  |  |  |  |  |  |  |
| E17 |  |  | IE |  |  | IE |  |  | E |  |  | E01 |  |  | C |  |  | 1-1 |  |  | 0-14 |  |  |  |  |  | Não informar o conteúdo do campo se o destinatário não for contribuinte do ICMS. |  |  |
| E18 |  |  | ISUF |  |  | Inscrição na SUFRAMA |  |  | E |  |  | E01 |  |  | C |  |  | 0-1 |  |  | 1-9 |  |  |  |  |  | Obrigatório, nas operações com as áreas com benefícios de incentivos fiscais sob controle da SUFRAMA. |  |  |
|  | 1.1.4 Identificação do Local de Retirada |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | F01 |  |  | retirada |  |  | TAG de grupo de identificação do |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas quando for |  |
|  |  |  |  |  |  |  | Local de retirada |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | diferente do endereço do |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | remetente. |  |
| F02 |  |  | CNPJ |  |  | CNPJ |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 14 |  |  |  |  |  | Informar os zeros não significativos. |  |  |

<!-- figura d00513e8bccc -->

> **[Figura, página 48, descrita em texto a partir da imagem]**
>
> Diagrama: escolha entre CNPJ e CPF
>
> Um destes:
> - `nfe:CNPJ`: Número do CNPJ
> - `nfe:CPF`: Número do CPF

Pág. 48 / 84


<!-- página 49 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| F03 |  |  | xLgr |  |  | Logradouro |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F04 |  |  | nro |  |  | Número |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| F05 |  |  | xCpl |  |  | Complemento |  |  | E |  |  | F01 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| F06 |  |  | xBairro |  |  | Bairro |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| F07 |  |  | cMun |  |  | Código do município |  |  | E |  |  | F01 |  |  | N |  |  | 1-1 |  |  | 1-7 |  |  |  |  |  | Utilizar a Tabela do IBGE (Observação 3) |  |  |
| F08 |  |  | xMun |  |  | Nome do município |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| F09 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
|  | 1.1.5 Identificação do Local de Entrega |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | G01 |  |  | entrega |  |  | TAG de grupo de identificação do |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas quando for |  |
|  |  |  |  |  |  |  | Local de entrega |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | diferente do endereço do |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | destinatário. |  |
| G02 |  |  | CNPJ |  |  | CNPJ |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 14 |  |  |  |  |  | Informar os zeros não significativos. |  |  |
| G03 |  |  | xLgr |  |  | Logradouro |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| G04 |  |  | nro |  |  | Número |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| G05 |  |  | xCpl |  |  | Complemento |  |  | E |  |  | G01 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| G06 |  |  | xBairro |  |  | Bairro |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| G07 |  |  | cMun |  |  | Código do município |  |  | E |  |  | G01 |  |  | N |  |  | 1-1 |  |  | 1-7 |  |  |  |  |  | Utilizar a Tabela do IBGE (Observação 3) |  |  |
| G08 |  |  | xMun |  |  | Nome do município |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| G09 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
|  | 1.1.6 Detalhamento de Produtos e Serviços da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | H01 |  |  | det |  |  | TAG de grupo do detalhamento |  |  | G |  |  | A01 |  |  |  |  |  | 1-990 |  |  |  |  |  |  |  |  | Múltiplas ocorrências (máximo = |  |
|  |  |  |  |  |  |  | de Produtos e Serviços da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 990) |  |
| H02 |  |  | nItem |  |  | Número do item |  |  | A |  |  |  |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  | Número do item (1-990) |  |  |
|  | 1.1.6.1 Produtos e Serviços da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | H03 |  |  | prod |  |  | TAG de grupo do detalhamento |  |  | G |  |  | H01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | de Produtos e Serviços da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| H04 |  |  | cProd |  |  | Código do produto ou serviço |  |  | E |  |  | H03 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Preencher com CFOP, caso se trate de itens não relacionados com mercadorias/produto e que o contribuinte não possua codificação própria. Formato ”CFOP9999” |  |  |

Pág. 49 / 84


<!-- página 50 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| H05 |  |  | cEAN |  |  | Código EAN |  |  | E |  |  | H03 |  |  | C |  |  | 1-1 |  |  | 0,8,13 |  |  |  |  |  | Preencher com código EAN8 ou EAN13, não informar o conteúdo do campo em caso de o produto não ter código EAN. |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H06 |  |  | xProd |  |  | Descrição do produto ou serviço |  |  | E |  |  | H03 |  |  | C |  |  | 1-1 |  |  | 1-120 |  |  |  |  |  |  |  |  |
| H07 |  |  | NCM |  |  | Código NCM |  |  | E |  |  | H03 |  |  | C |  |  | 0-1 |  |  | 8 |  |  |  |  |  | Preencher de acordo com a Tabela de Capítulos da NCM. Em caso de serviço, não incluir a TAG. |  |  |
| H071 |  |  | EXTIPI |  |  | EX_TIPI |  |  | E |  |  | H03 |  |  | C |  |  | 0-1 |  |  | 2-3 |  |  |  |  |  | Preencher de acordo com o código EX da TIPI, Em caso de serviço, não incluir a TAG. |  |  |
| H08 |  |  | genero |  |  | Gênero do Produto ou Serviço |  |  | E |  |  | H03 |  |  | N |  |  | 0-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| H10 |  |  | CFOP |  |  | Código Fiscal de Operações e Prestações |  |  | E |  |  | H03 |  |  | N |  |  | 1-1 |  |  | 4 |  |  |  |  |  | Utilizar Tabela de CFOP. |  |  |
| H11 |  |  | uTrib |  |  | Unidade Tributável |  |  | E |  |  | H03 |  |  | C |  |  | 1-1 |  |  | 1-6 |  |  |  |  |  |  |  |  |
| H12 |  |  | uCom |  |  | Unidade Comercial |  |  | E |  |  | H03 |  |  | C |  |  | 0-1 |  |  | 1-6 |  |  |  |  |  |  |  |  |
| H13 |  |  | qTrib |  |  | Quantidade Tributável |  |  | E |  |  | H03 |  |  | N |  |  | 1-1 |  |  | 11 |  |  | 3 |  |  |  |  |  |
| H14 |  |  | qCom |  |  | Quantidade Comercial |  |  | E |  |  | H03 |  |  | N |  |  | 0-1 |  |  | 11 |  |  | 3 |  |  |  |  |  |
| H15 |  |  | vProd |  |  | Valor Bruto do Produto ou Serviços |  |  | E |  |  | H03 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| H16 |  |  | vFrete |  |  | Valor Total do Frete |  |  | E |  |  | H03 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| H17 |  |  | vSeg |  |  | Valor Total do Seguro |  |  | E |  |  | H03 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| H18 |  |  | vDesc |  |  | Valor do Desconto |  |  | E |  |  | H03 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
|  | H19 |  |  | DI |  |  | Tag da Declaração de Importação |  |  | G |  |  | H03 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  | Informar dados da importação |  |
| H20 |  |  | nDI |  |  | Número do Documento de Importação DI/DSI/DA (DI/DSI/DA) |  |  | E |  |  | H19 |  |  | C |  |  | 1-1 |  |  | 1-10 |  |  |  |  |  |  |  |  |
| H21 |  |  | dDi |  |  | Data de Registro da DI/DSI/DA |  |  | E |  |  | H19 |  |  | D |  |  | 1-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| H22 |  |  | xLocDesemb |  |  | Local de desembaraço |  |  | E |  |  | H19 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| H23 |  |  | UFDesemb |  |  | Sigla da UF onde ocorreu o Desembaraço Aduaneiro |  |  | E |  |  | H19 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| H24 |  |  | dDesemb |  |  | Data do Desembaraço Aduaneiro |  |  | E |  |  | H19 |  |  | D |  |  | 1-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| H25 |  |  | cExportador |  |  | Código do exportador |  |  | E |  |  | H19 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Código do exportador, usado nos sistemas internos de informação do emitente da NF-e |  |  |
|  | H26 |  |  | adi |  |  | Adições |  |  | G |  |  | H19 |  |  |  |  |  | 1-N |  |  |  |  |  |  |  |  |  |  |

Pág. 50 / 84


<!-- página 51 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| H27 |  |  | nAdicao |  |  | Numero da adição |  |  | E |  |  | H26 |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H28 |  |  | nSeqAdic |  |  | Numero seqüencial do item dentro da adição |  |  | E |  |  | H26 |  |  | N |  |  | 1-1 |  |  | 1-2 |  |  |  |  |  |  |  |  |
| H29 |  |  | cFabricante |  |  | Código do fabricante estrangeiro |  |  | E |  |  | H26 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Código do fabricante estrangeiro, usado nos sistemas internos de informação do emitente da NF-e |  |  |
| H30 |  |  | vDescDI |  |  | Valor do desconto do item da DI – adição |  |  | E |  |  | H26 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
|  | 1.1.6.1.1 Detalhamento Específico de Veículos novos |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | I01 |  |  | veicProd |  |  | TAG de grupo do detalhamento |  |  | CG |  |  | H03 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas quando se tratar |  |
|  |  |  |  |  |  |  | de Produtos e Serviços da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | de veículos novos |  |
| I02 |  |  | tpOp |  |  | Tipo da operação |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 1 – Venda concessionária, 2 – Faturamento direto 3 – Venda direta 0 – Outros |  |  |
| I03 |  |  | chassi |  |  | Chassi do veículo |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 17 |  |  |  |  |  |  |  |  |
| I04 |  |  | cCor |  |  | Cor |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 4 |  |  |  |  |  | Código de cada montadora |  |  |
| I05 |  |  | xCor |  |  | Descrição da Cor |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 40 |  |  |  |  |  |  |  |  |
| I06 |  |  | pot |  |  | Potência Motor |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 4 |  |  |  |  |  |  |  |  |
| I07 |  |  | CM3 |  |  | CM3 (Potência) |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 4 |  |  |  |  |  |  |  |  |
| I08 |  |  | pesoL |  |  | Peso Líquido |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 9 |  |  |  |  |  |  |  |  |
| I09 |  |  | pesoB |  |  | Peso Bruto |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 9 |  |  |  |  |  |  |  |  |
| I10 |  |  | nSerie |  |  | Serial (série) |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 9 |  |  |  |  |  |  |  |  |
| I11 |  |  | tpComb |  |  | Tipo de combustível |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 8 |  |  |  |  |  |  |  |  |
| I12 |  |  | nMotor |  |  | Número de Motor |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 21 |  |  |  |  |  |  |  |  |
| I13 |  |  | CMKG |  |  | CMKG |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 9 |  |  |  |  |  |  |  |  |
| I14 |  |  | dist |  |  | Distância entre eixos |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 4 |  |  |  |  |  |  |  |  |
| I15 |  |  | RENAVAM |  |  | RENAVAM |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 9 |  |  |  |  |  |  |  |  |
| I16 |  |  | anoMod |  |  | Ano Modelo de Fabricação |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 4 |  |  |  |  |  |  |  |  |
| I17 |  |  | anoFab |  |  | Ano de Fabricação |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 4 |  |  |  |  |  |  |  |  |
| I18 |  |  | tpPint |  |  | Tipo de Pintura |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 1 |  |  |  |  |  |  |  |  |
| I19 |  |  | tpVeic |  |  | Tipo de Veículo |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Utilizar Tabela RENAVAM |  |  |
| I20 |  |  | espVeic |  |  | Espécie de Veículo |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Utilizar Tabela RENAVAM |  |  |
| I21 |  |  | VIN |  |  | Condição do VIN |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 1 |  |  |  |  |  | VIN (Vehicle Identification Number) |  |  |
| I22 |  |  | condVeic |  |  | Condição do Veículo |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 1-Acabado; |  |  |

Pág. 51 / 84


<!-- página 52 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2-Inacabado; 3-Semi-acabado |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| I23 |  |  | cMod |  |  | Código Marca Modelo |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 6 |  |  |  |  |  | Utilizar Tabela RENAVAM |  |  |
|  | 1.1.6.1.2 Detalhamento Específico de Medicamento |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | J01 |  |  | med |  |  | Medicamento |  |  | CG |  |  | H03 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  | Informar apenas quando se tratar |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | de medicamentos, permite |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | múltiplas ocorrências (ilimitado) |  |
| J02 |  |  | nLote |  |  | Número do Lote do medicamento |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 20 |  |  |  |  |  |  |  |  |
| J03 |  |  | dVal |  |  | Data de validade |  |  | E |  |  | J01 |  |  | D |  |  | 1-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| J04 |  |  | vPMC |  |  | Preço máximo consumidor |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
|  | 1.1.6.1.3 Detalhamento Específico de Armamentos |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | K01 |  |  | arma |  |  | Armamento |  |  | CG |  |  | H03 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  | Informar apenas quando se tratar |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | de arma, permite múltiplas |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ocorrências (ilimitado) |  |
| K02 |  |  | tpArma |  |  | Indicador do tipo de arma de fogo |  |  | E |  |  | K01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Uso permitido; 1 - Uso restrito; |  |  |
| K03 |  |  | nSerie |  |  | Número de série da arma |  |  | E |  |  | K01 |  |  | N |  |  | 1-1 |  |  | 1-9 |  |  |  |  |  |  |  |  |
| K04 |  |  | nCano |  |  | Número de série do cano |  |  | E |  |  | K01 |  |  | N |  |  | 1-1 |  |  | 1-9 |  |  |  |  |  |  |  |  |
| K05 |  |  | descr |  |  | Descrição completa da arma, compreendendo: calibre, marca, capacidade, tipo de funcionamento, comprimento e demais elementos que permitam a sua perfeita identificação. |  |  | E |  |  | K01 |  |  | C |  |  | 1-1 |  |  | 1-256 |  |  |  |  |  |  |  |  |
|  | 1.1.6.2 Tributos incidentes no Produto ou Serviço |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | L01 |  |  | imposto |  |  | TAG de grupo de Tributos |  |  | G |  |  | H01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | incidentes no Produto ou Serviço |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | 1.1.6.2.1 ICMS Normal e ST |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | L02 |  |  | ICMS |  |  | TAG de grupo do ICMS da |  |  | G |  |  | L01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | Informar apenas um dos grupos |  |
|  |  |  |  |  |  |  | Operação própria e ST |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | L021, L022, L023, L024, L025, |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | L0251 L026 ou L027 com base no |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | conteúdo informado no campo |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | H092 – CST do grupo CSTICMS |  |

Pág. 52 / 84


<!-- página 53 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| L021 | ICMS00 |  | TAG de grupo do ICMS da |  | CG | L01 |  | 1-1 |  |  |  | CST – 00 – Tributada integralmente |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  | Operação própria |  |  |  |  |  |  |  |  |  |  |
| H091 | orig | Origem da mercadoria |  |  | E | L021 | N | 1-1 | 1 |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| H092 | CST | Tributação do ICMS |  |  | E | L021 | N | 1-1 | 2 |  | Tributação do ICMS: 00 – Tributada integralmente. |  |  |
| L03 | modBC | Modalidade de determinação da BC do ICMS |  |  | E | L021 | N | 1-1 | 1 |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |

<!-- figura deb6342b04fb -->

> **[Figura, página 53, descrita em texto a partir da imagem]**
>
> Diagrama: grupo ICMS, escolha por código de tributação (sem ICMS51 separado)
>
> - `nfe:ICMS`: Dados do ICMS Normal e ST
>   - um destes (cada um com filhos, não abertos):
>     - `nfe:ICMS00`: Tributação pelo ICMS 00 - Tributada integralmente
>     - `nfe:ICMS10`: Tributação pelo ICMS 10 - Tributada e com cobrança do ICMS por substituição tributária
>     - `nfe:ICMS20`: Tributção pelo ICMS 20 - Com redução de base de cálculo
>     - `nfe:ICMS30`: Tributação pelo ICMS 30 - Isenta ou não tributada e com cobrança do ICMS por substituição tributária
>     - `nfe:ICMS40`: Tributação pelo ICMS 40 - Isenta; 41 - Não tributada; 50 - Suspensão; 51 - Diferimento
>     - `nfe:ICMS60`: Tributação pelo ICMS 60 - ICMS cobrado anteriormente por substituição tributária
>     - `nfe:ICMS70`: Tributação pelo ICMS 70 - Com redução de base de cálculo e cobrança do ICMS por substituição tributária
>     - `nfe:ICMS90` (descrição cortada na figura)

Pág. 53 / 84


<!-- página 54 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| L05 | vBC | Valor da BC do ICMS |  |  | E | L021 | N | 1-1 | 15 | 2 |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L06 | pICMS | Alíquota do imposto |  |  | E | L021 | N | 1-1 | 5 | 2 |  |  |  |
| L07 | vICMS | Valor do ICMS |  |  | E | L021 | N | 1-1 | 15 | 2 |  |  |  |
| L022 | ICMS10 | TAG de grupo do ICMS da operação própria |  |  | CG | L01 |  | 1-1 |  |  |  | CST - 10 - Tributada e com |  |
|  |  |  |  |  |  |  |  |  |  |  |  | cobrança do ICMS por substituição |  |
|  |  |  |  |  |  |  |  |  |  |  |  | tributária |  |
| H091 | orig | Origem da mercadoria |  |  | E | L022 | N | 1-1 | 1 |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| H092 | CST | Tributação do ICMS |  |  | E | L022 | N | 1-1 | 2 |  | Tributação pelo ICMS 10 - Tributada e com cobrança do ICMS por substituição tributária |  |  |
| L03 | modBC | Modalidade de determinação da BC do ICMS |  |  | E | L022 | N | 1-1 | 1 |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
| L05 | vBC | Valor da BC do ICMS |  |  | E | L022 | N | 1-1 | 15 | 2 |  |  |  |
| L06 | pICMS | Alíquota do imposto |  |  | E | L022 | N | 1-1 | 5 | 2 |  |  |  |
| L07 | vICMS | Valor do ICMS |  |  | E | L022 | N | 1-1 | 15 | 2 |  |  |  |
| M02 | modBCST | Modalidade de determinação da BC do ICMS ST |  |  | E | L022 | N | 1-1 | 1 |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |
| M03 | pMVAST | Percentual da margem de valor Adicionado do ICMS ST |  |  | E | L022 | N | 0-1 | 5 | 2 |  |  |  |
| M04 | pRedBCST | Percentual da Redução de BC do ICMS ST |  |  | E | L022 | N | 0-1 | 5 | 2 |  |  |  |
| M05 | vBCST | Valor da BC do ICMS ST |  |  | E | L022 | N | 1-1 | 15 | 2 |  |  |  |
| M06 | pICMSST | Alíquota do imposto do ICMS ST |  |  | E | L022 | N | 1-1 | 5 | 2 |  |  |  |
| M07 | vICMSST | Valor do ICMS ST |  |  | E | L022 | N | 1-1 | 15 | 2 | Valor do ICMS ST retido |  |  |
| L023 | ICMS20 |  | TAG do grupo do ICMS com |  | CG | L01 |  | 1-1 |  |  |  | CST – 20 - Com redução de base |  |
|  |  |  | Redução da BC |  |  |  |  |  |  |  |  | de cálculo |  |

Pág. 54 / 84


<!-- página 55 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| H091 | orig | Origem da mercadoria | E | L023 | N | 1-1 | 1 |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H092 | CST | Tributação do ICMS | E | L023 | N | 1-1 | 2 |  | Tributação pelo ICMS 20 - Com redução de base de cálculo |  |  |
| L03 | modBC | Modalidade de determinação da BC do ICMS | E | L023 | N | 1-1 | 1 |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
| L04 | pRedBC | Percentual da Redução de BC | E | L023 | N | 1-1 | 5 | 2 |  |  |  |
| L05 | vBC | Valor da BC do ICMS | E | L023 | N | 1-1 | 15 | 2 |  |  |  |
| L06 | pICMS | Alíquota do imposto | E | L023 | N | 1-1 | 5 | 2 |  |  |  |
| L07 | vICMS | Valor do ICMS | E | L023 | N | 1-1 | 15 | 2 |  |  |  |
| L024 | ICMS30 | TAG de grupo do ICMS Isenta ou não tributada com ICMS ST | CG | L01 |  | 1-1 |  |  |  | CST – 30 - Isenta ou não tributada |  |
|  |  |  |  |  |  |  |  |  |  | e com cobrança do ICMS por |  |
|  |  |  |  |  |  |  |  |  |  | substituição tributária |  |
| H091 | orig | Origem da mercadoria | E | L024 | N | 1-1 | 1 |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| H092 | CST | Tributação do ICMS | E | L024 | N | 1-1 | 2 |  | Tributação pelo ICMS 30 - Isenta ou não tributada e com cobrança do ICMS por substituição tributária |  |  |
| M02 | modBCST | Modalidade de determinação da BC do ICMS ST | E | L024 | N | 1-1 | 1 |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |
| M03 | pMVAST | Percentual da margem de valor Adicionado do ICMS ST | E | L024 | N | 0-1 | 5 | 2 |  |  |  |

Pág. 55 / 84


<!-- página 56 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| M04 | pRedBCST | Percentual da Redução de BC do ICMS ST |  |  | E | L024 | N | 0-1 | 5 | 2 |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M05 | vBCST | Valor da BC do ICMS ST |  |  | E | L024 | N | 1-1 | 15 | 2 |  |  |  |
| M06 | pICMSST | Alíquota do imposto do ICMS ST |  |  | E | L024 | N | 1-1 | 5 | 2 |  |  |  |
| M07 | vICMSST | Valor do ICMS ST |  |  | E | L024 | N | 1-1 | 15 | 2 | Valor do ICMS ST retido |  |  |
| L025 | ICMS40 | TAG do grupo do ICMS não calculado |  |  | CG | L01 |  | 1-1 |  |  |  | CST – 40 - Isenta |  |
|  |  |  |  |  |  |  |  |  |  |  |  | 41 - Não tributada |  |
|  |  |  |  |  |  |  |  |  |  |  |  | 50 - Suspensão |  |
|  |  |  |  |  |  |  |  |  |  |  |  | 51 - Diferimento |  |
| H091 | orig | Origem da mercadoria |  |  | E | L025 | N | 1-1 | 1 |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| H092 | CST | Tributação do ICMS |  |  | E | L025 | N | 1-1 | 2 |  | Tributação pelo ICMS 40 - Isenta 41 - Não tributada 50 - Suspensão 51 - Diferimento |  |  |
| L0251 | ICMS60 | TAG do grupo do ICMS não calculado |  |  | CG | L01 |  | 1-1 |  |  |  | CST – 60 - ICMS cobrado |  |
|  |  |  |  |  |  |  |  |  |  |  |  | anteriormente por substituição |  |
|  |  |  |  |  |  |  |  |  |  |  |  | tributária |  |
| H091 | orig | Origem da mercadoria |  |  | E | L0251 | N | 1-1 | 1 |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| H092 | CST | Tributação do ICMS |  |  | E | L0251 | N | 1-1 | 2 |  | Tributação pelo ICMS 60 - ICMS cobrado anteriormente por substituição tributária |  |  |
| M05 | vBCST | Valor da BC do ICMS ST |  |  | E | L0251 | N | 1-1 | 15 | 2 | Valor da BC do ICMS ST cobrado anteriormente por ST |  |  |
| M07 | vICMSST | Valor do ICMS ST |  |  | E | L0251 | N | 1-1 | 15 | 2 | Valor do ICMS ST cobrado anteriormente por ST |  |  |
| L026 | ICMS70 |  | TAG de grupo do ICMS da |  | CG | L01 |  | 1-1 |  |  |  | CST - 70 - Com redução de base |  |
|  |  |  | operação própria com redução da |  |  |  |  |  |  |  |  | de cálculo e cobrança do ICMS por |  |
|  |  |  | BC e ST |  |  |  |  |  |  |  |  | substituição tributária |  |

Pág. 56 / 84


<!-- página 57 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| H091 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H092 |  |  | CST |  |  | Tributação do ICMS |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 70 - Com redução de base de cálculo e cobrança do ICMS por substituição tributária ICMS por substituição tributária |  |  |
| L03 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
| L04 |  |  | pRedBC |  |  | Percentual da Redução de BC |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| L05 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| L06 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| L07 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| M02 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |
| M03 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | L026 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| M04 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | L026 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| M05 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| M06 |  |  | pICMSST |  |  | Alíquota do imposto do ICMS ST |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| M07 |  |  | vICMSST |  |  | Valor do ICMS ST |  |  | E |  |  | L026 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST retido |  |  |
|  | L027 |  |  | ICMS90 |  |  | TAG de grupo do ICMS outros |  |  | CG |  |  | L01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | CST - 90 – Outros |  |
| H091 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | L027 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no |  |  |

Pág. 57 / 84


<!-- página 58 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | mercado interno. |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H092 |  |  | CST |  |  | Tributação do ICMS |  |  | E |  |  | L027 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 90 - Outros |  |  |
| L03 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | L027 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
| L04 |  |  | pRedBC |  |  | Percentual da Redução de BC |  |  | E |  |  | L027 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| L05 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | L027 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| L06 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | L027 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| L07 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | L027 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| M02 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | L027 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |
| M03 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | L027 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| M04 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | L027 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| M05 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | L027 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| M06 |  |  | pICMSST |  |  | Alíquota do imposto do ICMS ST |  |  | E |  |  | L027 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| M07 |  |  | vICMSST |  |  | Valor do ICMS ST |  |  | E |  |  | L027 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST retido |  |  |
|  | 1.1.6.2.2 Imposto sobre Produtos Industrializados |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | N01 |  |  | IPI |  |  | TAG de grupo do IPI |  |  | G |  |  | L01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas quando o item for |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | sujeito ao IPI |  |
| N03 |  |  | clEnq |  |  | Classe de enquadramento do IPI para Cigarros e Bebidas |  |  | E |  |  | N01 |  |  | C |  |  | 0-1 |  |  | 5 |  |  |  |  |  | Preenchimento conforme Atos Normativos editados pela Receita Federal (Observação 7) |  |  |
| N04 |  |  | CNPJProd |  |  | CNPJ do produtor da mercadoria, quando diferente do emitente. Somente para os casos de exportação direta ou indireta. |  |  | E |  |  | N01 |  |  | C |  |  | 0-1 |  |  | 14 |  |  |  |  |  | Informar os zeros não significativos |  |  |
| N05 |  |  | cSelo |  |  | Código do selo de controle IPI |  |  | E |  |  | N01 |  |  | C |  |  | 0-1 |  |  |  |  |  |  |  |  | Preenchimento conforme Atos |  |  |

Pág. 58 / 84


<!-- página 59 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  |  | Normativos editados pela Receita Federal (Observação 6) |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N06 | qSelo | Quantidade de selo de controle | E | N01 | N | 0-1 | 1-12 |  |  |  |  |
| N08 | cEnq | Código de Enquadramento Legal do IPI | E | N01 | C | 1-1 | 3 |  | Tabela a ser criada pela RFB; |  |  |
| N011 | IPITrib | TAG de grupo do CST 00, 49, 50 e 99 | CG | N01 |  | 1-1 |  |  |  | Informar apenas um dos grupos |  |
|  |  |  |  |  |  |  |  |  |  | N011 ou N12 com base valor |  |
|  |  |  |  |  |  |  |  |  |  | atribuído ao campo N07 – CST do |  |
|  |  |  |  |  |  |  |  |  |  | IPI |  |
| N07 | CST | Código da situação tributária do IPI | E | N011 | C | 1-1 | 2 |  | 00-Entrada com recuperação de crédito 49-Outras entradas 50-Saída tributada 99-Outras saídas |  |  |
| N09 | vBC | Valor da BC do IPI | CE | N011 | N | 1-1 | 15 | 2 | Informar os campos N09 e N12 caso o cálculo do IPI seja por alíquota ou os campos N10 e N11 caso o cálculo do IPI seja valor por unidade. |  |  |
| N11 | qUnid | Quantidade total na unidade padrão para tributação (somente para os produtos tributados por unidade) | CE | N011 | N | 1-1 | 15 | 2 |  |  |  |
| N10 | vUnid | Valor por Unidade Tributável | CE | N011 | N | 1-1 | 15 | 4 |  |  |  |
| N12 | pIPI | Alíquota do IPI | CE | N011 | N | 1-1 | 5 | 2 |  |  |  |

<!-- figura 3d27c77f2f06 -->

> **[Figura, página 59, descrita em texto a partir da imagem]**
>
> Diagrama: grupo IPI
>
> - `nfe:IPI` (opcional): Dados do IPI (em ordem)
>   - (há um campo acima cortado na figura; só aparece a linha tracejada que sobe)
>   - `nfe:qSelo` (opcional): Quantidade de selo de controle do IPI
>   - `nfe:cEnq`: Código de Enquadramento Legal do IPI (tabela a ser criada pela RFB)
>   - um destes:
>     - `IPITrib` (em ordem):
>       - `CST`: Código da Situação Tributária do IPI: 00-Entrada com recuperação de crédito; 49 - Outras entradas; 50-Saída tributada; 99-Outras saídas
>       - um destes (grupo fechado na figura)
>       - `vIPI`: Valor do IPI
>     - `IPINT` (em ordem):
>       - `CST`: Código da Situação Tributária do IPI: 01-Entrada tributada com alíquota zero; 02-Entrada isenta; 03-Entrada não-tributada; 04-Entrada imune; 05-Entrada com suspensão; 51-Saída tributada com alíquota zero; 52-Saída isenta; 53-Saída não-tributada; 54-Saída imune; 55-Saída com suspensão

Pág. 59 / 84


<!-- página 60 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| N13 |  |  | vIPI |  |  | Valor do IPI |  |  | E |  |  | N011 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N012 |  |  | IPINT |  |  |  | TAG de grupo do CST 01, 02, 03, |  | CG |  |  | L01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | 04, 51, 52, 53, 54 e 55 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| N07 |  |  | CST |  |  | Código da situação tributária do IPI |  |  | E |  |  | N01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 01-Entrada tributada com alíquota zero 02-Entrada isenta 03-Entrada não-tributada 04-Entrada imune 05-Entrada com suspensão 51-Saída tributada com alíquota zero 52-Saída isenta 53-Saída não-tributada 54-Saída imune 55-Saída com suspensão |  |  |
|  | 1.1.6.2.3 Imposto de Importação |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | O01 |  |  | II |  |  | Imposto de Importação |  |  | G |  |  | L01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas quando o item for |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | sujeito ao II |  |
| O02 |  |  | vBC |  |  | Valor da BC do Imposto de Importação |  |  | E |  |  | O01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| O03 |  |  | vDespAdu |  |  | Valor das despesas aduaneiras |  |  | E |  |  | O01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| O04 |  |  | vII |  |  | Valor do Imposto de Importação |  |  | E |  |  | O01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |

<!-- figura 27efab780f36 -->

> **[Figura, página 60, descrita em texto a partir da imagem]**
>
> Diagrama: escolha do cálculo do IPI (por alíquota ou por unidade)
>
> Um destes:
> - grupo (em ordem):
>   - `nfe:vBC`: Valor da BC do IPI
>   - `nfe:pIPI`: Alíquota do IPI
> - grupo (em ordem; aqui `vUnid` vem antes de `qUnid`):
>   - `nfe:vUnid`: Valor por Unidade Tributável. Informar o valor do imposto Pauta por unidade de medida. Informar zero para os casos ad valorem.
>   - `nfe:qUnid`: Quantidade total na unidade padrão para tributação (somente para os produtos tributados por unidade)

Pág. 60 / 84


<!-- página 61 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| O05 |  |  | vIOF |  |  | Valor do Imposto sobre Operações Financeiras |  |  | E |  |  | O01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 1.1.6.2.4 PIS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | P01 |  |  | PIS |  |  | PIS |  |  | G |  |  | L01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  | P011 |  |  | PISAliq |  |  | TAG do grupo de PIS tributado |  |  | CG |  |  | P01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | Informar apenas um dos grupos |  |
|  |  |  |  |  |  |  | pela alíquota |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | P011, P012, P013 ou P014 com |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | base valor atribuído ao campo P02 |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | – CST do PIS |  |
| P02 |  |  | CST |  |  | Código de Situação Tributária do PIS |  |  | E |  |  | P011 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 01 – Operação Tributável (base de cálculo = valor da operação |  |  |

<!-- figura ab0745d6cb8a -->

> **[Figura, página 61, descrita em texto a partir da imagem]**
>
> Diagrama: grupo PIS (Dados do PIS)
>
> - `nfe:PIS`: Dados do PIS
>   - um destes:
>     - `nfe:PISAliq` (com filhos, não abertos): Código de Situação Tributária do PIS. 01 – Operação Tributável - Base de Cálculo = Valor da Operação Alíquota Normal (Cumulativo/Não Cumulativo); 02 - Operação Tributável - Base de Calculo = Valor da Operação (Alíquota Diferenciada);
>     - `nfe:PISQtde` (com filhos, não abertos): Código de Situação Tributária do PIS. 03 - Operação Tributável - Base de Calculo = Quantidade Vendida x Alíquota por Unidade de Produto;
>     - `nfe:PISNT` (com filhos, não abertos): Código de Situação Tributária do PIS. 04 - Operação Tributável - Tributação Monofásica - (Alíquota Zero); 05 - Operação Tributável - Substituição Tributaria; 06 - Operação Tributável - Alíquota Zero; 07 - Operação Isenta da contribuição; 08 - Operação Sem Incidência da contribuição; 09 - Operação com suspensão da contribuição;
>     - `nfe:PISOutr` (com filhos, não abertos): Código de Situação Tributária do PIS. 99 - Outras Operações.

Pág. 61 / 84


<!-- página 62 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  |  |  |  | alíquota normal (cumulativo/não cumulativo)); 02 - Operação Tributável (base de cálculo = valor da operação (alíquota diferenciada)); |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P03 | vBC | Valor da Base de Cálculo do PIS |  |  | E | P011 | N | 1-1 | 15 | 2 |  |
| P04 | pPIS | Alíquota do PIS (em percentual) |  |  | E | P011 | N | 1-1 | 5 | 2 |  |
| P07 | vPIS | Valor do PIS |  |  | E | P011 | N | 1-1 | 15 | 2 |  |
| P012 | PISQtde |  | TAG do grupo de PIS tributado |  | CG | P01 |  | 1-1 |  |  |  |
|  |  |  | por Qtde |  |  |  |  |  |  |  |  |
| P02 | CST | Código de Situação Tributária do PIS |  |  | E | P012 | N | 1-1 | 2 |  | 03 - Operação Tributável (base de cálculo = quantidade vendida x alíquota por unidade de produto); |
| P05 | qBCProd | Quantidade Vendida |  |  | E | P012 | N | 1-1 | 15 | 2 |  |
| P06 | vAliqProd | Alíquota do PIS (em reais) |  |  | E | P012 | N | 1-1 | 15 | 4 |  |
| P07 | vPIS | Valor do PIS |  |  | E | P02 | N | 1-1 | 15 | 2 |  |
| P013 | PISNT |  | TAG do grupo de PIS não |  | G | P01 |  | 1-1 |  |  |  |
|  |  |  | tributado |  |  |  |  |  |  |  |  |
| P02 | CST | Código de Situação Tributária do PIS |  |  | E | P013 | N | 1-1 | 2 |  | 04 - Operação Tributável (tributação monofásica (alíquota zero)); 06 - Operação Tributável (alíquota zero); 07 - Operação Isenta da Contribuição; 08 - Operação Sem Incidência da Contribuição; 09 - Operação com Suspensão da Contribuição; |
| P014 | PISOutr |  | TAG do grupo de PIS Outras |  | G | P01 |  | 1-1 |  |  |  |
|  |  |  | Operações |  |  |  |  |  |  |  |  |
| P02 | CST | Código de Situação Tributária do PIS |  |  | E | P014 | N | 1-1 | 2 |  | 99 - Outras Operações; |
| P03 | vBC | Valor da Base de Cálculo do PIS |  |  | CE | P014 | N | 1-1 | 15 | 2 | Informar campos para cálculo do PIS em percentual (P03 e P04) ou campos para PIS em valor (P05 e P06). |
| P04 | pPIS | Alíquota do PIS (em percentual) |  |  | CE | P014 | N | 1-1 | 5 | 2 |  |
| P05 | qBCProd | Quantidade Vendida |  |  | CE | P014 | N | 1-1 | 15 | 2 |  |
| P06 | vAliqProd | Alíquota do PIS (em reais) |  |  | CE | P014 | N | 1-1 | 15 | 4 |  |

Pág. 62 / 84


<!-- página 63 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| P07 |  |  | vPIS |  |  | Valor do PIS |  |  | E |  |  | P014 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 1.1.6.2.5 PIS ST |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | PA01 |  |  | PISST |  |  | TAG do grupo de PIS |  |  | G |  |  | P01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | Substituição Tributária |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| PA03 |  |  | vBC |  |  | Valor da Base de Cálculo do PIS |  |  | CE |  |  | PA01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar campos para cálculo do PIS em percentual (PA03 e PA04) ou campos para PIS em valor (PA05 e PA06). |  |  |
| PA04 |  |  | pPIS |  |  | Alíquota do PIS (em percentual) |  |  | CE |  |  | PA01 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| PA05 |  |  | qBCProd |  |  | Quantidade Vendida |  |  | CE |  |  | PA01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| PA06 |  |  | vAliqProd |  |  | Alíquota do PIS (em reais) |  |  | CE |  |  | PA01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |
| PA07 |  |  | vPIS |  |  | Valor do PIS |  |  | E |  |  | PA01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
|  | 1.1.6.2.6 COFINS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | Q01 |  |  | COFINS |  |  | COFINS |  |  | G |  |  | L01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  | Q011 |  |  | COFINSAliq |  |  | TAG do grupo de COFINS |  |  | G |  |  | Q01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | Informar apenas um dos grupos |  |
|  |  |  |  |  |  |  | tributado pela alíquota |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Q011, Q012, Q013 ou Q014 com |  |

<!-- figura 4d54d115d641 -->

> **[Figura, página 63, descrita em texto a partir da imagem]**
>
> Diagrama: escolha entre cálculo do PIS por percentual e por quantidade
>
> Um destes:
> - grupo (em ordem):
>   - `vBC`: Valor da BC do PIS
>   - `pPIS`: Alíquota do PIS (em percentual)
> - grupo (em ordem):
>   - `qBCProd`: Quantidade Vendida
>   - `vAliqProd`: Alíquota do PIS (em reais)

<!-- figura 4d54d115d641 -->

> **[Figura, página 63, descrita em texto a partir da imagem]**
>
> Diagrama: escolha entre cálculo do PIS por percentual e por quantidade
>
> Um destes:
> - grupo (em ordem):
>   - `vBC`: Valor da BC do PIS
>   - `pPIS`: Alíquota do PIS (em percentual)
> - grupo (em ordem):
>   - `qBCProd`: Quantidade Vendida
>   - `vAliqProd`: Alíquota do PIS (em reais)

Pág. 63 / 84


<!-- página 64 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  |  |  | base valor atribuído ao campo Q02 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  | – CST do COFINS |  |
| Q02 | CST | Código de Situação Tributária do COFINS | E | Q011 | N | 1-1 | 2 |  | 01 – Operação Tributável (base de cálculo = valor da operação alíquota normal (cumulativo/não cumulativo)); 02 - Operação Tributável (base de cálculo = valor da operação (alíquota diferenciada)); |  |  |
| Q03 | vBC | Valor da Base de Cálculo da COFINS | E | Q011 | N | 1-1 | 15 | 2 |  |  |  |
| Q04 | pCOFINS | Alíquota da COFINS (em | E | Q011 | N | 1-1 | 5 | 2 |  |  |  |

<!-- figura b4a8ed6687ba -->

> **[Figura, página 64, descrita em texto a partir da imagem]**
>
> Diagrama: grupo COFINS (Dados do COFINS)
>
> - `nfe:COFINS`: Dados do COFINS
>   - um destes:
>     - `nfe:COFINSAliq` (com filhos, não abertos): Código de Situação Tributária do COFINS. 01 – Operação Tributável - Base de Cálculo = Valor da Operação Alíquota Normal (Cumulativo/Não Cumulativo); 02 - Operação Tributável - Base de Calculo = Valor da Operação (Alíquota Diferenciada);
>     - `nfe:COFINSQtde` (com filhos, não abertos): Código de Situação Tributária do COFINS. 03 - Operação Tributável - Base de Calculo = Quantidade Vendida x Alíquota por Unidade de Produto;
>     - `nfe:COFINSNT` (com filhos, não abertos): Código de Situação Tributária do COFINS. 04 - Operação Tributável - Tributação Monofásica - (Alíquota Zero); 05 - Operação Tributável - Substituição Tributaria; 06 - Operação Tributável - Alíquota Zero; 07 - Operação Isenta da contribuição; 08 - Operação Sem Incidência da contribuição; 09 - Operação com suspensão da contribuição;
>     - `nfe:COFINSOutr` (com filhos, não abertos): Código de Situação Tributária do COFINS. 99 - Outras Operações.

Pág. 64 / 84


<!-- página 65 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  | percentual) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q07 |  |  | vCOFINS |  |  | Valor do COFINS |  |  | E |  |  | Q011 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| Q012 |  |  | COFINSQtde |  |  |  | TAG do grupo de COFINS |  | G |  |  | Q01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | tributado por Qtde |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Q02 |  |  | CST |  |  | Código de Situação Tributária do COFINS |  |  | E |  |  | Q012 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 03 - Operação Tributável (base de cálculo = quantidade vendida x alíquota por unidade de produto); |  |  |
| Q05 |  |  | qBCProd |  |  | Quantidade Vendida |  |  | E |  |  | Q012 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| Q06 |  |  | vAliqProd |  |  | Alíquota do COFINS (em reais) |  |  | E |  |  | Q012 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |
| Q07 |  |  | vCOFINS |  |  | Valor do COFINS |  |  | E |  |  | Q02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| Q013 |  |  | COFINSNT |  |  |  | TAG do grupo de COFINS não |  | G |  |  | Q01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | tributado |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Q02 |  |  | CST |  |  | Código de Situação Tributária do COFINS |  |  | E |  |  | Q013 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 04 - Operação Tributável (tributação monofásica (alíquota zero)); 06 - Operação Tributável (alíquota zero); 07 - Operação Isenta da Contribuição; 08 - Operação Sem Incidência da Contribuição; 09 - Operação com Suspensão da Contribuição; |  |  |
| Q014 |  |  | COFINSOutr |  |  |  | TAG do grupo de COFINS Outras |  | G |  |  | Q01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | Operações |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| P02 |  |  | CST |  |  | Código de Situação Tributária do COFINS |  |  | E |  |  | Q014 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 99 - Outras Operações; |  |  |
| Q03 |  |  | vBC |  |  | Valor da Base de Cálculo da COFINS |  |  | CE |  |  | Q014 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar campos para cálculo do COFINS em percentual (Q03 e Q04) ou campos para COFINS em valor (Q05 e Q06). |  |  |
| Q04 |  |  | Pcofins |  |  | Alíquota da COFINS (em percentual) |  |  | CE |  |  | Q014 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| Q05 |  |  | qBCProd |  |  | Quantidade Vendida |  |  | CE |  |  | Q014 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| Q06 |  |  | vAliqProd |  |  | Alíquota do COFINS (em reais) |  |  | CE |  |  | Q014 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |
| Q07 |  |  | vCOFINS |  |  | Valor do COFINS |  |  | E |  |  | Q014 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
|  | 1.1.6.2.7 COFINS ST |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | QA01 |  |  | COFINSST |  |  | COFINS ST |  |  | G |  |  | L01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Substituição Tributária |  |

Pág. 65 / 84


<!-- página 66 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| QA02 |  |  | vBC |  |  | Valor da Base de Cálculo da COFINS |  |  | CE |  |  | QA01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar campos para cálculo do COFINS Substituição Tributária em percentual (QA03 e QA04) ou campos para COFINS em valor (QA05 e QA06). |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| QA03 |  |  | pCOFINS |  |  | Alíquota da COFINS (em percentual) |  |  | CE |  |  | QA01 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| QA04 |  |  | qBCProd |  |  | Quantidade Vendida |  |  | CE |  |  | QA01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| QA05 |  |  | vAliqProd |  |  | Alíquota do COFINS (em reais) |  |  | CE |  |  | QA01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |
| QA06 |  |  | vCOFINS |  |  | Valor do COFINS |  |  | E |  |  | QA01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
|  | 1.1.6.2.8 ISSQN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | QB01 |  |  | ISSQN |  |  | ISSQN |  |  | G |  |  | L01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
| QB02 |  |  | vBC |  |  | Valor da Base de Cálculo do ISSQN |  |  | E |  |  | QB01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| QB03 |  |  | vAliq |  |  | Alíquota do ISSQN |  |  | E |  |  | QB01 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| QB04 |  |  | vISSQN |  |  | Valor do ISSQN |  |  | E |  |  | QB01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| QB05 |  |  | cMunFG |  |  | Código do município de ocorrência do fato gerador do ISSQN |  |  | E |  |  | QB01 |  |  | N |  |  | 1-1 |  |  | 7 |  |  |  |  |  | Informar o município de ocorrência do fato gerador do ISSQN. Utilizar a Tabela do IBGE (Observação 3) |  |  |
|  | 1.1.6.3 Informações adicionais |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| R01 |  |  | infAdProd |  |  | Informações Adicionais do Produto |  |  | E |  |  | H01 |  |  | C |  |  | 0-1 |  |  | 500 |  |  |  |  |  | Norma referenciada, informações complementares, etc |  |  |
|  | 1.1.7 Valores Totais da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | S01 |  |  | total |  |  | TAG de grupo de Valores Totais |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| S02 |  |  | ICMSTot |  |  |  | TAG de grupo de Valores Totais |  | G |  |  | S01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | referentes ao ICMS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| S03 |  |  | vBC |  |  | Base de Cálculo do ICMS |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| S04 |  |  | vICMS |  |  | Valor Total do ICMS |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| S05 |  |  | vBCST |  |  | Base de Cálculo do ICMS ST |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| S06 |  |  | vST |  |  | Valor Total do ICMS ST |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| S07 |  |  | vProd |  |  | Valor Total dos produtos e serviços |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| S08 |  |  | vFrete |  |  | Valor Total do Frete |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| S09 |  |  | vSeg |  |  | Valor Total do Seguro |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| S10 |  |  | vDesc |  |  | Valor Total do Desconto |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |

Pág. 66 / 84


<!-- página 67 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| S11 | vII | Valor Total do II |  |  | E | S02 | N | 1-1 | 15 | 2 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S12 | vIPI | Valor Total do IPI |  |  | E | S02 | N | 1-1 | 15 | 2 |  |
| S13 | vPIS | Valor do PIS |  |  | E | S02 | N | 1-1 | 15 | 2 |  |
| S14 | vCOFINS | Valor do COFINS |  |  | E | S02 | N | 1-1 | 15 | 2 |  |
| S15 | vOutro | Outras Despesas acessórias |  |  | E | S02 | N | 1-1 | 15 | 2 |  |
| S16 | vNF | Valor Total da NF-e |  |  | E | S02 | N | 1-1 | 15 | 2 |  |
| S17 | ISSQNtot |  | TAG de grupo de Valores Totais |  | G | S01 |  | 0-1 |  |  |  |
|  |  |  | referentes ao ISSQN |  |  |  |  |  |  |  |  |
| S18 | vServ | Valor Total dos Serviços sob não- incidência ou não tributados pelo ICMS |  |  | E | S17 | N | 0-1 | 15 | 2 |  |
| S19 | vBC | Base de Cálculo do ISS |  |  | E | S17 | N | 0-1 | 15 | 2 |  |
| S20 | vISS | Valor Total do ISS |  |  | E | S17 | N | 0-1 | 15 | 2 |  |
| S21 | vPIS | Valor do PIS sobre serviços |  |  | E | S17 | N | 0-1 | 15 | 2 |  |
| S22 | vCOFINS | Valor do COFINS sobre serviços |  |  | E | S17 | N | 0-1 | 15 | 2 |  |
| S23 | retTrib |  | TAG de grupo de Retenções de |  | G | S01 |  | 0-1 |  |  |  |
|  |  |  | Tributos |  |  |  |  |  |  |  |  |
| S24 | vRetPIS | Valor Retido de PIS |  |  | E | S23 | N | 0-1 | 15 | 2 | Exemplos de atos normativos que definem obrigatoriedade da retenção de contribuições: a) IRPJ/CSLL/PIS/COFINS - Fonte - Recebimentos de Órgãos Públicos Federais Lei nº 9.430, de 27 de dezembro de 1996, art. 64 Lei nº 10.833/2003, art. 34 como normas infra-legais, temos como exemplo: Instrução Normativa SRF nº 480/2004 e Instrução Normativa nº 539, de 25/04/2005. b) Retenção do Imposto de Renda pelas Fontes Pagadoras REMUNERAÇÃO DE SERVIÇOS PROFISSIONAIS PRESTADOS POR PESSOA JURÍDICA |
| S25 | vRetCOFINS | Valor Retido de COFINS |  |  | E | S23 | N | 0-1 | 15 | 2 |  |
| S26 | vRetCSLL | Valor Retido de CSLL |  |  | E | S23 | N | 0-1 | 15 | 2 |  |
| S27 | vBCIRRF | Base de Cálculo do IRRF |  |  | E | S23 | N | 0-1 | 15 | 2 |  |
| S28 | vIRRF | Valor Retido do IRRF |  |  | E | S23 | N | 0-1 | 15 | 2 |  |
| S29 | vBCRetPrev | Base de Cálculo da Retenção da Previdência Social |  |  | E | S23 | N | 0-1 | 15 | 2 |  |
| S30 | vRetPrev | Valor da Retenção da Previdência Social |  |  | E | S23 | N | 0-1 | 15 | 2 |  |

Pág. 67 / 84


<!-- página 68 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | LEI Nº 7.450/85, ART. 52 c) IRPJ, CSLL, COFINS e PIS - Serviços Prestados por Pessoas Jurídicas - Retenção na Fonte Lei nº 10.833 de 29.12.2003, arts. 30, 31, 32, 35 e 36 |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 1.1.8 Informações do Transporte da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | T01 |  |  | transp |  |  | TAG de grupo de Informações do |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | Transporte da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| T02 |  |  | modFrete |  |  | Modalidade do frete |  |  | E |  |  | T01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – por conta do emitente; 1 – por conta do destinatário; |  |  |
|  | T03 |  |  | transporta |  |  | TAG de grupo Transportador |  |  | G |  |  | T01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
| T04 |  |  | CNPJ |  |  | CNPJ |  |  | CE |  |  | T03 |  |  | C |  |  | 0-1 |  |  | 14 |  |  |  |  |  | Informar o CNPJ ou o CPF do Transportador, preenchendo os zeros não significativos. |  |  |
| T05 |  |  | CPF |  |  | CPF |  |  | CE |  |  | T03 |  |  | C |  |  | 0-1 |  |  | 11 |  |  |  |  |  |  |  |  |
| T06 |  |  | xNome |  |  | Razão Social ou nome |  |  | E |  |  | T03 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| T07 |  |  | IE |  |  | Inscrição Estadual |  |  | E |  |  | T03 |  |  | C |  |  | 0-1 |  |  | 2-14 |  |  |  |  |  |  |  |  |
| T08 |  |  | xEnder |  |  | Endereço Completo |  |  | E |  |  | T03 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| T09 |  |  | xMun |  |  | Nome do município |  |  | E |  |  | T03 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| T10 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | T03 |  |  | C |  |  | 0-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| T101 |  |  | retTransp |  |  |  | TAG de grupo de Retenção do |  | G |  |  | T01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  | Informar o valor do ICMS do |  |
|  |  |  |  |  |  |  | ICMS do transporte |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | serviço de transporte retido. |  |
| T102 |  |  | vServ |  |  | Valor do Serviço |  |  | E |  |  | T101 |  |  | C |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| T103 |  |  | vBCRet |  |  | BC da Retenção do ICMS |  |  | E |  |  | T101 |  |  | C |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| T104 |  |  | pICMSRet |  |  | Alíquota da Retenção |  |  | E |  |  | T101 |  |  | C |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| T105 |  |  | vICMSRet |  |  | Valor do ICMS Retido |  |  | E |  |  | T101 |  |  | C |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| T106 |  |  | CFOP |  |  | CFOP |  |  | E |  |  | T101 |  |  | C |  |  | 1-1 |  |  | 4 |  |  |  |  |  | Utilizar Tabela de CFOP. |  |  |
| T107 |  |  | cMunFG |  |  | Código do município de ocorrência do fato gerador do ICMS do transporte |  |  | E |  |  | T101 |  |  | C |  |  | 1-1 |  |  | 7 |  |  |  |  |  | Informar o município de ocorrência do fato gerador do ICMS do transporte. Utilizar a |  |  |

Pág. 68 / 84


<!-- página 69 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Tabela do IBGE (Observação 3) |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | T11 |  |  | veicTransp |  |  | TAG de grupo Veículo |  |  | G |  |  | T01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
| T12 |  |  | placa |  |  | Placa do Veículo |  |  | E |  |  | T11 |  |  | C |  |  | 1-1 |  |  | 1-8 |  |  |  |  |  |  |  |  |
| T13 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | T11 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| T14 |  |  | RNTC |  |  | Registro Nacional de Transportador de Carga (ANTT) |  |  | E |  |  | T11 |  |  | C |  |  | 0-1 |  |  | 1-20 |  |  |  |  |  |  |  |  |
|  | T15 |  |  | reboque |  |  | TAG de grupo Reboque |  |  | G |  |  | T01 |  |  |  |  |  | 0-2 |  |  |  |  |  |  |  |  |  |  |
| T16 |  |  | placa |  |  | Placa do Veículo |  |  | E |  |  | T15 |  |  | C |  |  | 1-1 |  |  | 1-8 |  |  |  |  |  |  |  |  |
| T17 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | T15 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| T18 |  |  | RNTC |  |  | Registro Nacional de Transportador de Carga (ANTT) |  |  | E |  |  | T15 |  |  | C |  |  | 0-1 |  |  | 1-20 |  |  |  |  |  |  |  |  |
|  | T19 |  |  | vol |  |  | TAG de grupo Volumes |  |  | G |  |  | T01 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  |  |  |
| T20 |  |  | qVol |  |  | Quantidade de volumes transportados |  |  | E |  |  | T19 |  |  | N |  |  | 0-1 |  |  | 15 |  |  |  |  |  |  |  |  |
| T21 |  |  | esp |  |  | Espécie dos volumes transportados |  |  | E |  |  | T19 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| T22 |  |  | marca |  |  | Marca dos volumes transportados |  |  | E |  |  | T19 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| T23 |  |  | nVol |  |  | Numeração dos volumes transportados |  |  | E |  |  | T19 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| T24 |  |  | pesoL |  |  | Peso Líquido (em kg) |  |  | E |  |  | T19 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 3 |  |  |  |  |  |
| T25 |  |  | pesoB |  |  | Peso Bruto (em kg) |  |  | E |  |  | T19 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 3 |  |  |  |  |  |
| T26 |  |  | nLacre |  |  | Número dos Lacres |  |  | E |  |  | T19 |  |  | C |  |  | 0-N |  |  | 1-60 |  |  |  |  |  |  |  |  |
|  | 1.1.9 Dados da Cobrança |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | U01 |  |  | cobr |  |  | TAG de grupo de Cobrança |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
|  | U02 |  |  | fat |  |  | TAG de grupo da Fatura |  |  | G |  |  | U01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
| U03 |  |  | nFat |  |  | Número da Fatura |  |  | E |  |  | U02 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| U04 |  |  | vOrig |  |  | Valor Original da Fatura |  |  | E |  |  | U02 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| U05 |  |  | vDesc |  |  | Valor do desconto |  |  | E |  |  | U02 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| U06 |  |  | vLiq |  |  | Valor Líquido da Fatura |  |  | E |  |  | U02 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
|  | U07 |  |  | dup |  |  | TAG de grupo da Duplicata |  |  | G |  |  | U01 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  |  |  |
| U08 |  |  | nDup |  |  | Número da Duplicata |  |  | E |  |  | U08 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| U09 |  |  | dVenc |  |  | Data de vencimento |  |  | E |  |  | U08 |  |  | D |  |  | 0-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| U10 |  |  | vDup |  |  | Valor da duplicata |  |  | E |  |  | U08 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
|  | 1.1.10 Informações Adicionais da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | V01 |  |  | infAdic |  |  | TAG de grupo de Informações |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |

Pág. 69 / 84


<!-- página 70 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  | Adicionais |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| V02 |  |  | infAdFisco |  |  | Informações Adicionais de Interesse do Fisco |  |  | E |  |  | V01 |  |  | C |  |  | 0-1 |  |  | 1-256 |  |  |  |  |  |  |  |
| V03 |  |  | infCpl |  |  | Informações Complementares de interesse do Contribuinte |  |  | E |  |  | V01 |  |  | C |  |  | 0-1 |  |  | 1- 5000 |  |  |  |  |  |  |  |
|  | 1.1.11 Informações de Comércio Exterior |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  | Dec |  |  | Observação |  |
|  | W07 |  |  | exporta |  |  | TAG do Grupo de Exportação |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  | Informar apenas na exportação. |  |
| W08 |  |  | UFEmbarq |  |  | Sigla da UF onde ocorrerá o Embarque dos produtos |  |  | E |  |  | W07 |  |  |  |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |
| W09 |  |  | xLocEmbarq |  |  | Local onde ocorrerá o Embarque dos produtos |  |  | E |  |  | W07 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |
|  | 1.2 Informações da Assinatura Digital |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  | Dec |  |  | Observação |  |
|  | Y01 |  |  | Signature |  |  | Assinatura XML da NF-e |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | Segundo o Padrão XML Digital |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  | Signature |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

OBSERVAÇÕES:

1. Abreviações utilizadas nas colunas de cabeçalho do leiaute:

|  | # |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  | tamanho |  |  | Dec |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | U01 |  |  | cobr |  |  | TAG de grupo de Cobrança |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |

a) coluna Ele:

Pág. 70 / 84


<!-- página 71 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A - indica que o campo é um atributo do Elemento

<!-- figura 89042ca6666a -->

> **[Figura, página 71, descrita em texto a partir da imagem]**
>
> Diagrama: legenda genérica da notação de XML Schema
>
> - `E` (elemento raiz)
>   - *attributes* (atributos): `A`, `ID`
>   - em ordem:
>     - `E` (elemento simples)
>     - `G` (grupo), em ordem:
>       - `E`
>       - `E`
>     - um destes:
>       - `CE`
>       - `CG`, em ordem:
>         - `E`
>         - `E`
>   - *constraints* (restrições): `keyref` `RC`, com o campo `refer` vazio

anterior; E - indica que o campo é um Elemento; CE – indica que o campo é um Elemento que deriva de

uma Escolha (Choice); G – indica que o campo é um Elemento de Grupo; CG - indica que o campo é um Elemento de Grupo que

deriva de uma Escolha (Choice); ID – indica que o campo é um ID da XML 1.0; RC – indica que o campo é uma key constraint

(Restrição de Chave) para garantir a unicidade e presença do valor;

b) coluna Pai: indica qual é o elemento pai; c) coluna Tipo: N – campo numérico; C – campo alfanumérico; D – campo data; d) Coluna Ocorrência: x-y, onde x indica a ocorrência mínima e y a ocorrência máxima;

Pág. 71 / 84


<!-- página 72 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

e) Coluna tamanho: x-y, onde x indica o tamanho mínimo e y o tamanho máximo; a existência de um único valor indica que o campo tem tamanho fixo, devendo-se informar a quantidade de caracteres exigidos, preenchendo-se os zeros não significativos; tamanhos separados por vírgula indicam que o campo deve ter um dos tamanhos fixos da lista; f) coluna dec: indica a quantidade máxima de casas decimais do campo; g) O tamanho máximo dos campos Tipo “C”, quando não especificado, é 60 posições; 2. Tabela de códigos de UF do IBGE. A tabela de UF do IBGE está disponível em : ftp://geoftp.ibge.gov.br/Organizacao/Divisao_Territorial/2006/DTB_2006.zip. A seguinte codificação adotada pelo IBGE deverá ser utilizada para representar o código da UF:

|  | Região Norte |  |  | Região Nordeste |  |  | Região Sudeste |  |  | Região Sul |  |  | Região Centro-Oeste |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11-Rondônia 12-Acre 13-Amazonas 14-Roraima 15-Pará 16-Amapá 17-Tocantins |  |  | 21-Maranhão 22-Piauí 23-Ceará 24-Rio Grande do Norte 25-Paraíba 26-Pernambuco 27-Alagoas 28-Sergipe 29-Bahia |  |  | 31-Minas Gerais 32-Espírito Santo 33-Rio de Janeiro 35-São Paulo |  |  | 41-Paraná 42-Santa Catarina 43-Rio Grande do Sul |  |  | 50-Mato Grosso do Sul 51-Mato Grosso 52-Goiás 53-Distrito Federal |  |  |

3. Tabela de código de Municípios do IBGE. Os campos de códigos de municípios devem ser informados com a utilização da Tabela de Municípios mantida pelo IBGE disponível em : ftp://geoftp.ibge.gov.br/Organizacao/Divisao_Territorial/2006/DTB_2006.zip. O código de município é composto de 7 dígitos numéricos, com as duas primeiras representando a UF. Os códigos de município das capitais das UF participantes do piloto são:

|  | Município |  |  | código |  |
| --- | --- | --- | --- | --- | --- |
| Florianópolis |  |  | 4205407 |  |  |
| Goiânia |  |  | 5208707 |  |  |
| Porto Alegre |  |  | 4314902 |  |  |

Pág. 72 / 84


<!-- página 73 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| Salvador | 2927408 |
| --- | --- |
| São Paulo | 3550308 |

4. Tabela de código de países do BACEN. Para o preenchimento dos campos de códigos de países devem ser utilizados a Tabela de Países do Banco Central do Brasil, disponível em: www.bcb.gov.br/Rex/TabPaises/Ftp/paises.txt. Exemplo de codificação:

|  | País |  |  | código |  |  | País |  |  | código |  |  | País |  |  | código |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Brasil |  |  | 1058 |  |  | Espanha |  |  | 2453 |  |  | Estados Unidos |  |  | 2496 |  |  |
| Argentina |  |  | 0639 |  |  | França |  |  | 2755 |  |  | China, República Popular, |  |  | 1600 |  |  |
| Chile |  |  | 1589 |  |  | Itália |  |  | 3867 |  |  | Coréia, República da, |  |  | 1902 |  |  |
| Paraguai |  |  | 5860 |  |  | Portugal |  |  | 6076 |  |  | Formosa |  |  | 1619 |  |  |
| Uruguai |  |  | 8451 |  |  | Reino Unido |  |  | 6289 |  |  | Japão |  |  | 3999 |  |  |

5. A informação da Classe de enquadramento do IPI para Cigarros e Bebidas, quando aplicável, deve ser informada utilizando a codificação prevista nos Atos Normativos editados pela Receita Federal. Exemplo: tabela do artigo 149 do RIPI/2002 (Decreto nº 4.544 de 26.12.2002 D.O.U: 27.12.2002) :

| CÓDIGO NCM | DESCRIÇÃO |  | CLASSE POR CAPACIDADE (ml) DO |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  | RECIPIENTE |  |  |  |  |
|  |  | Até 180 |  | De 181 a 375 | De 376 a 670 | De 671 a 1000 |  |
| 2204.10.10 | Tipo Champanha ("Champagne") | E a H |  | J a M | K a P | L a Q |  |
| 2204.10.90 | Outros Espumantes | C a G |  | H a L | I a O | K a Q |  |
| 2204.2 | - Outros vinhos; mostos de uvas cuja fermentação tenha sido impedida ou interrompida por adição de álcool |  |  |  |  |  |  |
|  | 1. Vinhos da madeira, do porto e de xerez, de málaga e outros licorosos | E a F |  | J a K | K a L | L a O |  |
|  | 2. Mostos de uvas cuja fermentação tenha sido impedida ou interrompida por adição de álcool, compreendendo as mistelas | A a C |  | A a F | B a I | C a J |  |
|  | 3. Vinhos de mesa comum ou de consumo corrente produzidos com uvas de variedades americanas ou híbridas, incluídos os frisantes com gaseificação máxima de 2 atmosferas e mínima de meia atmosfera e | A a B |  | A a D | B a G | C a J |  |

Pág. 73 / 84


<!-- página 74 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  | graduação alcoólica não superior a 13 G.L. |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | 4. Vinhos de mesa finos ou nobres e especiais produzidos com uvas viníferas, incluídos os frisantes com gaseificação máxima de 2 atmosferas e mínima de meia atmosfera e graduação alcoólica não superior a 13 G.L. | C a E | E a F | G a I | H a J |
|  | 5. Outros vinhos | C a I | E a M | G a P | H a Q |

6. A informação do código de selo, quando aplicável, deve ser informada utilizando a codificação prevista nos Atos Normativos editados pela Receita Federal. Exemplo: Codificação utilizada no ATO DECLARATÓRIO EXECUTIVO COFIS Nº 8, DE 31 DE MARÇO DE 2005:

|  | Tipo/cor do selo |  |  | Código |  |
| --- | --- | --- | --- | --- | --- |
| Uísque Verde |  |  | 9729-11 |  |  |
| Uísque Azul |  |  | 9729-12 |  |  |
| Uísque Vermelho |  |  | 9729-13 |  |  |
| Uísque Amarelo |  |  | 9729-14 |  |  |
| Uísque Miniatura Verde |  |  | 9729-21 |  |  |
| Uísque Miniatura Azul |  |  | 9729-22 |  |  |
| Uísque Miniatura Vermelho |  |  | 9729-23 |  |  |
| Uísque Miniatura Amarelo |  |  | 9729-24 |  |  |
| Bebida Alcoólica Laranja |  |  | 9737-11 |  |  |
| Bebida Alcoólica Cinza |  |  | 9737-12 |  |  |
| Bebida Alcoólica Marrom |  |  | 9737-13 |  |  |
| Bebida Alcoólica Verde |  |  | 9737-14 |  |  |
| Bebida Alcoólica Vermelho |  |  | 9737-15 |  |  |
| Bebida Alcoólica Azul Marinho |  |  | 9737-16 |  |  |
| Bebida Alcoólica Miniatura Verde |  |  | 9737-21 |  |  |
| Bebida Alcoólica Miniatura Vermelho |  |  | 9737-22 |  |  |
| Bebida Alcoólica Miniatura Azul Marinho |  |  | 9737-23 |  |  |
| Aguardente Laranja |  |  | 9745-11 |  |  |
| Aguardente Azul |  |  | 9745-12 |  |  |
| Aguardente Violeta |  |  | 9745-13 |  |  |

7. Regras de preenchimento dos campos da Nota Fiscal Eletrônica:

Pág. 74 / 84


<!-- página 75 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• Campos que representam códigos (CNPJ, CPF, CEP, CST, NCM, EAN, etc.) devem ser informados com o tamanho fixo previsto, sem formatação e com o preenchimento dos zeros não significativos; • Campos numéricos que representam valores e quantidades são de tamanho variável, respeitando o tamanho máximo previsto para o campo e a quantidade de casas decimais. O preenchimento de zeros não significativos causa erro de validação do Schema XML. Os campos numéricos devem ser informados sem o separador de milhar, com uso do ponto decimal para indicar a parte fracionária se existente respeitando-se a quantidade de dígitos prevista no leiaute; • O uso de caracteres acentuados e símbolos especiais para o preenchimento dos campos alfanuméricos devem ser evitados. Os espaços informados no início e no final do campo alfanumérico também devem ser evitados; • As datas devem ser informadas no formato “AAAA-MM-DD”; • A forma e a obrigatoriedade de preenchimento dos campos da Nota Fiscal Eletrônica estão previstas na legislação aplicável para a operação que se pretende realizar; • Inexistindo conteúdo (valor zero ou vazio) para um campo não obrigatório, a TAG deste campo não deverá ser informada no arquivo da NF-e; • Tratando-se de operações com o exterior ou com pessoas não obrigadas à inscrição estadual, uma vez que este campo é obrigatório não informar o conteúdo do campo da IE do destinatário; • Tratando-se de operações com o exterior, uma vez que o campo CNPJ é obrigatório não informar o conteúdo deste campo; • No caso das pessoas desobrigadas de inscrição no CNPJ/MF, deverá ser informado o CPF da pessoa, exceto nas operações com o exterior; 8. A Chave de acesso da NFe tem o seguinte leiaute:

| # | Campo | Descrição |  | Tam |  | Tipo | Observação |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | Max |  |  |  |
| 1 | cUF | Código da UF do emitente do Documento Fiscal | 2 |  |  | N | Utilizar a Tabela de código de UF do IBGE (Observação 2). |
| 2 | AAMM | Ano e Mês de emissão da NF-e | 4 |  |  | N | AAMM da emissão da NF-e |
| 3 | CNPJ | CNPJ do emitente | 14 |  |  | C | Informar somente números considerando os zeros não significativos. |
| 4 | mod | Modelo do Documento Fiscal | 2 |  |  | C | Utilizar o código 55 para identificação da NF-e, emitida em substituição ao modelo 1 ou 1A. |
| 5 | serie | Série do Documento Fiscal | 3 |  |  | N | Informar zero para série inexistente |
| 6 | nNF | Número do Documento Fiscal | 9 |  |  | N | 1 – 999999999 |
| 7 | cNF | Código Numérico que compõe a Chave de Acesso | 9 |  |  | N | Número Aleatório gerado pelo Emitente para cada NF-e |

Pág. 75 / 84


<!-- página 76 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| 8 | cDV | Dígito Verificador da Chave de Acesso | 1 | N | Calculado com a aplicação do algoritmo módulo 11 base (2,9), vide item 5 do Manual de Integração do Contribuinte.. |
| --- | --- | --- | --- | --- | --- |

Pág. 76 / 84


<!-- página 77 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

12. Anexo II

<!-- figura c7d756b462b3 -->

> **[Figura, página 77, descrita em texto a partir da imagem]**
>
> Modelo: DANFE retrato - folha com todos os blocos
>
> Blocos de cima para baixo:
>
> 1. **Canhoto:** "RECEBEMOS DE (RAZÃO SOCIAL DO EMITENTE) OS PRODUTOS CONSTANTES DA NOTAS FISCAL INDICADA AO LADO"; DATA DE RECEBIMENTO; IDENTIFICAÇÃO E ASSINATURA DO RECEBEDOR; "NF-e Nº. 000.000.000 SÉRIE 001". Separado por linha tracejada.
> 2. **Cabeçalho:** Logotipo e "Identificação do emitente (nome ou razão social, endereço, bairro, município, UF, telefone/fax e CEP)"; "DANFE Documento Auxiliar da Nota Fiscal Eletrônica", "1 - SAÍDA / 2 - ENTRADA" com quadrícula, "N.º 000.000.000-FLn/n", "SÉRIE 000"; quadro "CONTROLE DO FISCO" com código de barras.
> 3. NATUREZA DA OPERAÇÃO.
> 4. INSCRIÇÃO ESTADUAL; INSC. ESTADUAL DO SUBST. TRIBUTÁRIO; CNPJ; "CHAVE DE ACESSO DA NF-e P/ CONSULTA DE AUTENTICIDADE NO SITE WWW.NFE.FAZENDA.GOV.BR" com "00.00.00.00.00.000.000/0000-00-000.000.000-000-000.000.000-0".
> 5. **DESTINATÁRIO/REMETENTE:** NOME/RAZÃO SOCIAL; CNPJ/CPF; DATA DA EMISSÃO; ENDEREÇO; BAIRRO/DISTRITO; CEP; DATA DA ENTRADA; MUNICÍPIO; FONE/FAX; UF; INSCRIÇÃO ESTADUAL; HORA DE SAÍDA.
> 6. **FATURA.**
> 7. **CÁLCULO DO IMPOSTO:** BASE DE CÁLCULO DO ICMS; VALOR DO ICMS; BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO; VALOR DO ICMS SUBSTITUIÇÃO; VALOR TOTAL DOS PRODUTOS; VALOR DO FRETE; VALOR DO SEGURO; DESCONTO; OUTRAS DESPESAS ACESSÓRIAS; VALOR DO IPI; VALOR TOTAL DA NOTA.
> 8. **TRANSPORTADOR/VOLUMES TRANSPORTADOS:** RAZÃO SOCIAL; FRETE POR CONTA (1 - EMITENTE, 2 - DESTINATÁRIO, com quadrícula); CÓDIGO ANTT; PLACA DO VEÍCULO; UF; CNPJ/CPF; ENDEREÇO; MUNICÍPIO; UF; INSCRIÇÃO ESTADUAL; QUANTIDADE; ESPÉCIE; MARCA; NUMERAÇÃO; PESO BRUTO; PESO LÍQUIDO.
> 9. **DADOS DO PRODUTO / SERVIÇOS** (colunas): CÓD.PROD.; DESCRIÇÃO DO PRODUTO / SERVIÇOS; NCM/SH; CST; CFOP; UNIDADE; QUANTIDADE; V. UNITÁRIO; V. TOTAL; BC ICMS; V. ICMS; V.IPI; ALIQ. ICMS; ALÍQ. IPI.
> 10. **CÁLCULO DO ISSQN:** INSCRIÇÃO MUNICIPAL; VALOR TOTAL DOS SERVIÇOS; BASE DE CÁLCULO DO ISSQN; VALOR DO ISSQN.
> 11. **DADOS ADICIONAIS:** INFORMAÇÕES COMPLEMENTARES; segundo quadro ao lado sem rótulo.
>
> A figura não traz medidas.

Pág. 77 / 84


<!-- página 78 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura e518d3fd7221 -->

> **[Figura, página 78, descrita em texto a partir da imagem]**
>
> Modelo: DANFE retrato, verso com a continuação dos produtos
>
> Abaixo da linha tracejada, só o quadro **DADOS DO PRODUTO / SERVIÇOS**, que ocupa a metade de cima da folha, com as colunas: CÓD. PROD. | DESCRIÇÃO DO PRODUTO / SERVIÇOS | NCM/SH | CST | CFOP | UNIDADE | QUANTIDADE | V. UNITÁRIO | V. TOTAL | BC ICMS | V. ICMS | V. IPI | ALÍQ. ICMS | ALÍQ. IPI.
>
> O resto da folha fica em branco.

Pág. 78 / 84


<!-- página 79 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 2cf8be04b833 -->

> **[Figura, página 79, descrita em texto a partir da imagem]**
>
> Modelo: DANFE retrato - folha só com cabeçalho e produtos (folha seguinte)
>
> Começa com linha tracejada (sem canhoto).
>
> 1. **Cabeçalho:** Logotipo e "Identificação do emitente (nome ou razão social, endereço, bairro, município, UF, telefone/fax e CEP)"; "DANFE Documento Auxiliar da Nota Fiscal Eletrônica", "1 - SAÍDA / 2 - ENTRADA" com quadrícula, "N.º 000.000.000-FLn/n", "SÉRIE 000"; "CONTROLE DO FISCO" com código de barras.
> 2. NATUREZA DA OPERAÇÃO.
> 3. INSCRIÇÃO ESTADUAL; INSC. ESTADUAL DO SUBST. TRIBUTÁRIO; CNPJ; "CHAVE DE ACESSO DA NF-e P/ CONSULTA DE AUTENTICIDADE NO SITE WWW.NFE.FAZENDA.GOV.BR" com "00.00.00.00.00.000.000/0000-00-000.000.000-000-000.000.000-0".
> 4. **DADOS DO PRODUTO / SERVIÇOS** (colunas): CÓD.PROD.; DESCRIÇÃO DO PRODUTO / SERVIÇOS; NCM/SH; CST; CFOP; UNIDADE; QUANTIDADE; V. UNITÁRIO; V. TOTAL; BC ICMS; V. ICMS; V.IPI; ALIQ. ICMS; ALÍQ. IPI. O quadro de itens ocupa o restante da folha.

Pág. 79 / 84


<!-- página 80 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

13. Anexo III

<!-- figura fb41a1976e83 -->

> **[Figura, página 80, descrita em texto a partir da imagem]**
>
> Modelo: DANFE em paisagem, folha 1 (FL1/n)
>
> **Canhoto (faixa vertical à esquerda, texto girado, separada por linha grossa)**
> - `RECEBEMOS DE (RAZÃO SOCIAL DO EMITENTE) OS PRODUTOS CONSTANTES DA NOTAS FISCAL INDICADA AO LADO`
> - `DATA DE RECEBIMENTO`
> - `IDENTIFICAÇÃO E ASSINATURA DO RECEBEDOR`
> - Quadro `NF-e` / `Nº 000.000.000` (há mais uma linha abaixo, cortada na figura)
>
> **Topo**
> - Quadro do emitente: `Logotipo`; `Identificação do emitente` (nome ou razão social, endereço, bairro, município, UF, telefone/fax e CEP)
> - Centro: `DANFE`, "Documento Auxiliar da Nota Fiscal Eletrônica", `1 - ENTRADA` / `2 - SAÍDA` (nesta versão a numeração é 1 e 2) com um quadrado para o código, `Nº 000.000.000 - FL1/n`, `SÉRIE 000`
> - `CONTROLE DO FISCO`: código de barras
> - `NAT. DA OPERAÇÃO`
> - `INSCRIÇÃO ESTADUAL` | `INSC. EST. DO SUBST. TRIBUTÁRIO.` | `CNPJ` | `CHAVE DE ACESSO PARA CONSULTA DE AUTENTICIDADE NO SITE WWW.NFE.FAZENDA.GOV.BR` com a máscara `00.0000.00.000.000/0000-00-00-000-000.000.000-000.000.000-0`
>
> **DESTINATÁRIO/REMETENTE**
> - `NOME/RAZÃO SOCIAL` | `CNPJ/CPF` | `DATA DA EMISSÃO`
> - `ENDEREÇO` | `BAIRRO/DISTRITO` | `CEP` | `DATA DE SAÍDA/ENTRADA`
> - `MUNICÍPIO` | `FONE/FAX` | `UF` | `INSCRIÇÃO ESTADUAL` | `HORA DE SAÍDA`
>
> **FATURA** (um quadro em branco)
>
> **CÁLCULO DO IMPOSTO**
> - `BASE DE CÁLCULO DO ICMS` | `VALOR DO ICMS` | `BASE DE CÁLCULO DO ICMS SUBSTITUIÇÃO` | `VALOR DO ICMS SUBSTITUIÇÃO` | `VALOR TOTAL DOS PRODUTOS`
> - `VALOR DO FRETE` | `VALOR DO SEGURO` | `DESCONTO` | `OUTRAS DESPESAS ACESSÓRIAS` | `VALOR DO IPI` | `VALOR TOTAL DA NOTA`
>
> **TRANSPORTADOR/VOLUMES TRANSPORTADOS**
> - `RAZÃO SOCIAL` | `FRETE POR CONTA` (1 - EMITENTE, 2 - DESTINATÁRIO, com quadrado) | `CÓDIGO ANTT` | `PLACA DO VEÍCULO` | `UF` | `CNPJ/CPF`
> - `ENDEREÇO` | `MUNICÍPIO` | `UF` | `INSCRIÇÃO ESTADUAL`
> - `QUANTIDADE` | `ESPÉCIE` | `MARCA` | `NUMERAÇÃO` | `PESO BRUTO` | `PESO LÍQUIDO`
>
> **DADOS DO PRODUTO / SERVIÇOS** (colunas)
> `CÓD.PRODUTO` | `DESCRIÇÃO DOS PRODUTOS / SERVIÇOS` | `NCM/SH` | `CST` | `CFOP` | `UNIDADE` | `QTD` | `V.UNITÁRIO` | `V.TOTAL` | `BC DO ICMS` | `V.ICMS` | `V.IPI` | `ALIQ.ICMS` | `ALIQ.IPI`
>
> **CÁLCULO DO ISSQN**
> `INSCRIÇÃO MUNICIPAL` | `VALOR TOTAL DOS SERVIÇOS` | `BASE DE CÁLCULO DO ISSQN` | `VALOR DO ISSQN`
>
> **DADOS ADICIONAIS**
> `INFORMAÇÕES COMPLEMENTARES` | `RESERVADO AO FISCO`

Pág. 80 / 84


<!-- página 81 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura ec33454a7d2a -->

> **[Figura, página 81, descrita em texto a partir da imagem]**
>
> Modelo: DANFE em paisagem, folha de continuação sem o cabeçalho do emitente
>
> Linha grossa vertical à esquerda; o conteúdo ocupa só a metade de cima da página.
>
> - Faixa do topo: `INSCRIÇÃO ESTADUAL` | `INSC. EST. DO SUBST. TRIBUTÁRIO.` | `CNPJ` | `CHAVE DE ACESSO PARA CONSULTA DE AUTENTICIDADE NO SITE WWW.NFE.FAZENDA.GOV.BR` com a máscara `00.0000.00.000.000/0000-00-00-000-000.000.000-000.000.000-0`
> - **DADOS DO PRODUTO / SERVIÇOS** (colunas vazias): `CÓD.PRODUTO` | `DESCRIÇÃO DOS PRODUTOS / SERVIÇOS` | `NCM/SH` | `CST` | `CFOP` | `UNIDADE` | `QTD` | `V.UNITÁRIO` | `V.TOTAL` | `BC DO ICMS` | `V.ICMS` | `V.IPI` | `ALIQ.ICMS` | `ALIQ.IPI`

Pág. 81 / 84


<!-- página 82 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura a1d918723c2b -->

> **[Figura, página 82, descrita em texto a partir da imagem]**
>
> Modelo: DANFE em paisagem, folha de continuação (FLn/n)
>
> Linha grossa vertical à esquerda (sem canhoto).
>
> **Topo**
> - Quadro do emitente: `Logotipo`; `Identificação do emitente` (nome ou razão social, endereço, bairro, município, UF, telefone/fax e CEP)
> - Centro: `DANFE`, "Documento Auxiliar da Nota Fiscal Eletrônica", `1 - ENTRADA` / `2 - SAÍDA` (nesta versão a numeração é 1 e 2) com um quadrado, `Nº 000.000.000 - FLn/n`, `SÉRIE 000`
> - `CONTROLE DO FISCO`: código de barras
> - `NAT. DA OPERAÇÃO`
> - `INSCRIÇÃO ESTADUAL` | `INSC. EST. DO SUBST. TRIBUTÁRIO.` | `CNPJ` | `CHAVE DE ACESSO PARA CONSULTA DE AUTENTICIDADE NO SITE WWW.NFE.FAZENDA.GOV.BR` com a máscara `00.0000.00.000.000/0000-00-00-000-000.000.000-000.000.000-0`
>
> **DADOS DO PRODUTO / SERVIÇOS** (ocupa o resto da página)
> `CÓD.PRODUTO` | `DESCRIÇÃO DOS PRODUTOS / SERVIÇOS` | `NCM/SH` | `CST` | `CFOP` | `UNIDADE` | `QTD` | `V.UNITÁRIO` | `V.TOTAL` | `BC DO ICMS` | `V.ICMS` | `V.IPI` | `ALIQ.ICMS` | `ALIQ.IPI`

Pág. 82 / 84


<!-- página 83 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

14. Anexo IV A documentação do WSDL pode ser obtida na internet acessando o endereço do Web Service desejado. Exemplificando, para obter o WSDL de cada um dos Web Service acione o navegador Web (Internet Explorer, por exemplo) e digite o endereço desejado seguido do literal ‘?WSDL’. Web Services disponíveis: Bahia: https://nfe.sefaz.ba.gov.br/webservices/nfe Seguido dos nomes dos métodos definidos no manual do contribuinte; Goiás: https://homolog.sefaz.go.gov.br/nfe/services/NfeRecepcao (Recepção dos Lotes de NF-e) https://homolog.sefaz.go.gov.br/nfe/services/NfeRetRecepcao (Resposta do processamento dos Lotes de NF-e) https://homolog.sefaz.go.gov.br/nfe/services/NfeConsulta (Consulta NF-e pela chave de acesso) Maranhão: https://nfe.sefaz.ma.gov.br/wsnfe/services/GerenciadorWebService?wsdl. Rio Grande do Sul: https://nfe.sefaz.rs.gov.br/ws/nferecepcao/NFeRecepcao.asmx - para o envio da nota. https://nfe.sefaz.rs.gov.br/ws/nferetrecepcao/NFeRetRecepcao.asmx - para consulta do retorno do processamento. São Paulo: https://nfe.fazenda.sp.gov.br/nfeWEB/services/NfeRecepcaoSOAP https://nfe.fazenda.sp.gov.br/nfeWEB/services/NfeRetRecepcaoSOAP

Pág. 83 / 84


<!-- página 84 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

15. Anexo V

Conjunto de caracteres representativos do Código de Barras CODE-128C

Combinação de barras: B = barra preta e S = espaço (barra branca)

| Valor CODE C | Combinação de Barras |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | B | S | B | S | B | S |
| 00 | 2 1 2 2 2 2 |  |  |  |  |  |
| 01 | 2 2 2 1 2 2 |  |  |  |  |  |
| 02 | 2 2 2 2 2 1 |  |  |  |  |  |
| 03 | 1 2 1 2 2 3 |  |  |  |  |  |
| 04 | 1 2 1 3 2 2 |  |  |  |  |  |
| 05 | 1 3 1 2 2 2 |  |  |  |  |  |
| 06 | 1 2 2 2 1 3 |  |  |  |  |  |
| 07 | 1 2 2 3 1 2 |  |  |  |  |  |
| 08 | 1 3 2 2 1 2 |  |  |  |  |  |
| 09 | 2 2 1 2 1 3 |  |  |  |  |  |
| 10 | 2 2 1 3 1 2 |  |  |  |  |  |
| 11 | 2 3 1 2 1 2 |  |  |  |  |  |
| 12 | 1 1 2 2 3 2 |  |  |  |  |  |
| 13 | 1 2 2 1 3 2 |  |  |  |  |  |
| 14 | 1 2 2 2 3 1 |  |  |  |  |  |
| 15 | 1 1 3 2 2 2 |  |  |  |  |  |
| 16 | 1 2 3 1 2 2 |  |  |  |  |  |
| 17 | 1 2 3 2 2 1 |  |  |  |  |  |
| 18 | 2 2 3 2 1 1 |  |  |  |  |  |
| 19 | 2 2 1 1 3 2 |  |  |  |  |  |
| 20 | 2 2 1 2 3 1 |  |  |  |  |  |
| 21 | 2 1 3 2 1 2 |  |  |  |  |  |
| 22 | 2 2 3 1 1 2 |  |  |  |  |  |
| 23 | 3 1 2 1 3 1 |  |  |  |  |  |
| 24 | 3 1 1 2 2 2 |  |  |  |  |  |
| 25 | 3 2 1 1 2 2 |  |  |  |  |  |
| 26 | 3 2 1 2 2 1 |  |  |  |  |  |
| 27 | 3 1 2 2 1 2 |  |  |  |  |  |
| 28 | 3 2 2 1 1 2 |  |  |  |  |  |
| 29 | 3 2 2 2 1 1 |  |  |  |  |  |
| 30 | 2 1 2 1 2 3 |  |  |  |  |  |
| 31 | 2 1 2 3 2 1 |  |  |  |  |  |
| 32 | 2 3 2 1 2 1 |  |  |  |  |  |
| 33 | 1 1 1 3 2 3 |  |  |  |  |  |
| 34 | 1 3 1 1 2 3 |  |  |  |  |  |
| 35 | 1 3 1 3 2 1 |  |  |  |  |  |
| 36 | 1 1 2 3 1 3 |  |  |  |  |  |
| 37 | 1 3 2 1 1 3 |  |  |  |  |  |
| 38 | 1 3 2 3 1 1 |  |  |  |  |  |
| 39 | 2 1 1 3 1 3 |  |  |  |  |  |
| 40 | 2 3 1 1 1 3 |  |  |  |  |  |
| 41 | 2 3 1 3 1 1 |  |  |  |  |  |
| 42 | 1 1 2 1 3 3 |  |  |  |  |  |
| 43 | 1 1 2 3 3 1 |  |  |  |  |  |
| 44 | 1 3 2 1 3 1 |  |  |  |  |  |
| 45 | 1 1 3 1 2 3 |  |  |  |  |  |
| 46 | 1 1 3 3 2 1 |  |  |  |  |  |
| 47 | 1 3 3 1 2 1 |  |  |  |  |  |
| 48 | 3 1 3 1 2 1 |  |  |  |  |  |
| 49 | 2 1 1 3 3 1 |  |  |  |  |  |

| Valor CODE C | Combinação de Barras |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | B | S | B | S | B | S |
| 50 | 2 3 1 1 3 1 |  |  |  |  |  |
| 51 | 2 1 3 1 1 3 |  |  |  |  |  |
| 52 | 2 1 3 3 1 1 |  |  |  |  |  |
| 53 | 2 1 3 1 3 1 |  |  |  |  |  |
| 54 | 3 1 1 1 2 3 |  |  |  |  |  |
| 55 | 3 1 1 3 2 1 |  |  |  |  |  |
| 56 | 3 3 1 1 2 1 |  |  |  |  |  |
| 57 | 3 1 2 1 1 3 |  |  |  |  |  |
| 58 | 3 1 2 3 1 1 |  |  |  |  |  |
| 59 | 3 3 2 1 1 1 |  |  |  |  |  |
| 60 | 3 1 4 1 1 1 |  |  |  |  |  |
| 61 | 2 2 1 4 1 1 |  |  |  |  |  |
| 62 | 4 3 1 1 1 1 |  |  |  |  |  |
| 63 | 1 1 1 2 2 4 |  |  |  |  |  |
| 64 | 1 1 1 4 2 2 |  |  |  |  |  |
| 65 | 1 2 1 1 2 4 |  |  |  |  |  |
| 66 | 1 2 1 4 2 1 |  |  |  |  |  |
| 67 | 1 4 1 1 2 2 |  |  |  |  |  |
| 68 | 1 4 1 2 2 1 |  |  |  |  |  |
| 69 | 1 1 2 2 1 4 |  |  |  |  |  |
| 70 | 1 1 2 4 1 2 |  |  |  |  |  |
| 61 | 1 2 2 1 1 4 |  |  |  |  |  |
| 72 | 1 2 2 4 1 1 |  |  |  |  |  |
| 73 | 1 4 2 1 1 2 |  |  |  |  |  |
| 74 | 1 4 2 2 1 1 |  |  |  |  |  |
| 75 | 2 4 1 2 1 1 |  |  |  |  |  |
| 76 | 2 2 1 1 1 4 |  |  |  |  |  |
| 77 | 4 1 3 1 1 1 |  |  |  |  |  |
| 78 | 2 4 1 1 1 2 |  |  |  |  |  |
| 79 | 1 3 4 1 1 1 |  |  |  |  |  |
| 80 | 1 1 1 2 4 2 |  |  |  |  |  |
| 81 | 1 2 1 1 4 2 |  |  |  |  |  |
| 82 | 1 2 1 2 4 1 |  |  |  |  |  |
| 83 | 1 1 4 2 1 2 |  |  |  |  |  |
| 84 | 1 2 4 1 1 2 |  |  |  |  |  |
| 85 | 1 2 4 2 1 1 |  |  |  |  |  |
| 86 | 4 1 1 2 1 2 |  |  |  |  |  |
| 87 | 4 2 1 1 1 2 |  |  |  |  |  |
| 88 | 4 2 1 2 1 1 |  |  |  |  |  |
| 89 | 2 1 2 1 4 1 |  |  |  |  |  |
| 90 | 2 1 4 1 2 1 |  |  |  |  |  |
| 91 | 4 1 2 1 2 1 |  |  |  |  |  |
| 92 | 1 1 1 1 4 3 |  |  |  |  |  |
| 93 | 1 1 1 3 4 1 |  |  |  |  |  |
| 94 | 1 3 1 1 4 1 |  |  |  |  |  |
| 95 | 1 1 4 1 1 3 |  |  |  |  |  |
| 96 | 1 1 4 3 1 1 |  |  |  |  |  |
| 97 | 4 1 1 1 1 3 |  |  |  |  |  |
| 98 | 4 1 1 3 1 1 |  |  |  |  |  |
| 99 | 1 1 3 1 4 1 |  |  |  |  |  |

| Valor | Caractere de Início (START) |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | B | S | B | S | B | S |
| 105 | 2 1 1 2 3 2 |  |  |  |  |  |

| Caractere de Fim (STOP) |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| B | S | B | S | B | S | B |
| 2 3 3 1 1 1 2 |  |  |  |  |  |  |

Pág. 84 / 84
