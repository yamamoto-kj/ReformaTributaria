# manual-contribuintes-emissor-publico-API-emissao-decisao-administrativa-e-judicial

> Conversão automática do PDF original `manual-contribuintes-emissor-publico-API-emissao-decisao-administrativa-e-judicial.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o PDF.


<!-- página 1 -->

Manual dos Contribuintes - Sistema Nacional NFS-e

Guia para utilização das API´s do Emissor Público Nacional –

Emissão por Decisão Administrativa ou Judicial


<!-- página 2 -->

HISTÓRICO DE VERSÕES

| Versão | Data | Alterações da Versão |
| --- | --- | --- |
| 1.0 | 26/01/2026 | Versão inicial |

Resumo do Documento

| Descrição: | Este documento contempla informações sobre a utilização das API´s relacionadas com a Emissão por Decisão Administrativa ou Judicial |
| --- | --- |
| Destinação | Atores envolvidos na emissão do documento fiscal: emitente, intermediário e tomador do serviço. |


<!-- página 3 -->

1.  Emissão por Decisão Administrativa ou Judicial

A emissão da Nota Fiscal de Serviço Eletrônica (NFS-e) por decisão administrativa ou judicial utiliza um fluxo específico criado na plataforma para atender a determinações judiciais ou administrativas que exigem o desvio das regras padrão de validação do documento fiscal.

Esta funcionalidade, também conhecida como “bypass”, visa atender às determinações estabelecidas por tais decisões, sendo importante ressaltar que o contribuinte deve primeiramente solicitar ao Município que cadastre no sistema a referida decisão, incluindo o número do processo administrativo ou judicial que a determinou, e autorize o contribuinte a utilizar esse fluxo específico de emissão. Somente após isso, esse contribuinte estará apto a emitir o documento em conformidade com a decisão.

Este fluxo específico possibilita a emissão dos documentos sem a necessidade de validação completa das regras de negócio aplicáveis ao processo padrão de emissão, conforme estabelecido no ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe na planilha RN_DPS_NFS-e coluna “L”. Note que validações mínimas, tais como dígitos verificadores de CPF e CNPJ, ainda são aplicáveis, para garantir a integridade do documento fiscal e das bases de dados.

No caso de emissão via web, as orientações constam no “Guia do Emissor Público Nacional Web da NFS-e”. Para emissão via API, o contribuinte deve seguir as instruções aqui presentes.

No fluxo regular, o emissor do documento fiscal envia à Sefin nacional um arquivo em formato XML, chamado Declaração de Prestação de Serviço (DPS), contendo os dados básicos da operação. Esses dados são, então, validados e submetidos às regras de negócio do sistema, que agrega ao documento os dados parametrizados pelos Municípios e pelo CGNFS-e, tais como alíquotas, locais de incidência do ISSQN, além dos valores calculados pela plataforma (nativamente ou a partir de suas integrações, como aquela com a Calculadora de Tributos). Caso tudo esteja conforme as regras, a nota é gerada.

No fluxo de emissão por decisão administrativa ou judicial, o mecanismo é diferente. Neste caso, o emissor deve emitir a NFS-e completa (DPS + campos que normalmente são gerados no fluxo regular). Dessa forma, o arquivo emitido deve conter todos os campos obrigatórios da NFS- e, e não somente os dados básicos da DPS do fluxo regular. A plataforma não gerará os campos calculados, nem determinará o local de incidência ou alíquota do ISSQN. Todas as informações são de responsabilidade do contribuinte, ainda que contrariem as regras de negócio da plataforma.

Assim, o sistema nacional dispõe de bastante flexibilidade para comportar qualquer tipo de decisão administrativa ou judicial. Note, porém, que, neste caso, a responsabilidade pelas informações é inteiramente do contribuinte, que deve se ater ao que foi autorizado pela decisão, estando sujeito à fiscalização posterior para constatar se não extrapolou o que foi determinado pela decisão.

1.1 API NFS-e com indicativo de decisão judicial

1.1.1 Descrição

Esta API possui um serviço que recepciona o arquivo XML que representa a NFS-e de decisão administrativa / judicial.


<!-- página 4 -->

1.1.2 Método

a) POST - /decisao-judicial/nfse

Emissão síncrona de NFS-e de decisão administrativa / judicial. Por meio de um método POST a API recepciona uma NFS-e emitida pelo contribuinte e enviada pelo solicitante do serviço. A API realiza validações mínimas de negócio sobre o arquivo recebido, rejeitando (se a validação não passar em ao menos uma das regras de negócio definidas para a NFS-e) ou autorizando/recepcionando a NFS-e. O sistema retorna para o solicitante a mensagem de erro com o motivo da rejeição da validação, se for o caso, ou o arquivo XML da NFS-e autorizada.

Um caso à parte ocorre quando a NFS-e enviada contém uma chave de acesso de uma NFS- e já gerada pelo sistema para ser substituída. A API verifica a existência desta NFS-e e, encontrada, realiza os mesmos procedimentos descritos anteriormente para validação e gera um Evento de Cancelamento de NFS-e por Substituição. Este evento é vinculado à NFS-e original, cancelando-a. Sendo autorizada a NFS-e substituta, é retornado ao solicitante o arquivo XML desse documento fiscal.

Para o processamento realizado sobre uma NFS-e a ser emitida no mecanismo “bypass”, devem ser compreendidos:

• Esquemas e Leiaute DPS e NFS-e; • Regras de negócio aplicadas sobre a NFS-e para gerá-la no modo decisão administrativa / judicial;

Esses itens estão disponíveis no ANEXO_I-SEFIN_ADN-DPS_NFSe-SNNFSe deste manual e disponíveis no seção de documentação técnica do Portal da NFS-e.

São também necessários para o processamento realizado para a autorização da NFS-e por decisão administrativa / judicial as integrações com:

● Parametrizações do convênio do município emissor da NFS-e; ● Inclusão da decisão administrativa / judicial na plataforma pelo Município; ● Parametrizações que o município emissor da NFS-e realiza previamente no Sistema Nacional NFS-e que são utilizadas nas validações; ● Informações do cadastro nacional de contribuintes NFS-e, se for o caso; ● Informações das integrações com os cadastros CNPJ, CPF e Simples Nacional;

1.2 Campos a serem preenchidos no arquivo XML da NFS-E

Para emitir uma NFS-e pelo fluxo de decisão administrativa ou judicial, o contribuinte deve utilizar a API específica para este fim.

O que diferencia este fluxo especial são os campos necessários para a emissão do documento e seus respectivos conteúdos no arquivo XML da NFS-e. Como mencionado acima, além de todos os campos que seriam informados em uma DPS do fluxo normal, é necessário também enviar todos os campos de preenchimento obrigatório na NFS-e. Esses campos seriam gerados pela plataforma no fluxo regular, mas neste fluxo a responsabilidade pelo seu envio e preenchimento é do contribuinte.


<!-- página 5 -->

Para isso, o contribuinte deve utilizar como referência os documentos ANEXO_I-SEFIN_ADN-

DPS_NFSe-SNNFSe e anexos de domínio: ANEXO_A, ANEXO_B e ANEXO_C.

A seguir, listamos alguns campos que podem gerar dúvida quanto ao preenchimento:

|  | Campo |  |  | Valor |  |  | Descrição |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cStat |  |  | 102 |  |  |  | Indica que a NFS-e se refere a uma decisão |  |
|  |  |  |  |  |  |  | administrativa ou judicial. Este valor é essencial |  |
|  |  |  |  |  |  |  | para que a plataforma identifique o tipo de |  |
|  |  |  |  |  |  |  | documento, facilitando o processamento |  |
|  |  |  |  |  |  |  | adequado em fluxos específicos e evitando erros |  |
|  |  |  |  |  |  |  | na validação do lote de RPS. |  |
| nNFSe Gerado pelo sistema de Representa o número único da NFS-e. No fluxo forma sequencial no fluxo operacional padrão, é gerado automaticamente normal; controlado e pelo sistema para garantir unicidade. Em preenchido pelo cenários de decisão administrativa ou judicial, o contribuinte de forma contribuinte assume o controle sequencial, o que sequencial no fluxo de é crucial para manter a integridade dos registros decisão administrativa ou e evitar duplicidades. judicial, sem coincidir com NFS-e existentes |  |  |  |  |  |  |  |  |
| ambGer |  |  | 2 |  |  |  | Especifica o ambiente de geração do documento, |  |
|  |  |  |  |  |  |  | com o valor '2' indicando emissão pela Sefin |  |
|  |  |  |  |  |  |  | nacional. Isso é importante para contextualizar a |  |
|  |  |  |  |  |  |  | origem do documento na NFS-e Nacional, |  |
|  |  |  |  |  |  |  | auxiliando na interoperabilidade entre sistemas |  |
|  |  |  |  |  |  |  | municipais e nacionais em fluxos |  |
|  |  |  |  |  |  |  | administrativos. |  |
| tpEmis 1 Define o tipo de emissão da NFS-e, onde '1' representa emissão direta utilizando o modelo da NFS-e Nacional. Esse campo é vital para determinar o procedimento de emissão, diferenciando da NFS-e emitida em leiaute próprio do município e transcrita para o padrão nacional. |  |  |  |  |  |  |  |  |
| procEmi |  |  | Opcional (não precisa ser preenchido) |  |  |  | Campo opcional relacionado ao processo de |  |
|  |  |  |  |  |  |  | emissão. Sua ausência não impacta o |  |
|  |  |  |  |  |  |  | processamento obrigatório, mas pode ser útil em |  |
|  |  |  |  |  |  |  | cenários complexos para fornecer informações |  |
|  |  |  |  |  |  |  | adicionais sobre o fluxo de emissão na NFS-e. |  |


<!-- página 6 -->

| nDFSe 0 Preenchido com '0' para indicar ausência de número de Documento Fiscal Eletrônico gerado por ambiente gerador de DFe do município. |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dhProc | Mesmo valor do campo dhEmi |  |  |  |  |  |  | Data e hora do processamento, que deve |  |
|  |  |  |  |  |  |  |  | coincidir com a data de emissão (dhEmi). Essa |  |
|  |  |  |  |  |  |  |  | sincronização é importante para manter a |  |
|  |  |  |  |  |  |  |  | temporalidade consistente nos registros, |  |
|  |  |  |  |  |  |  |  | especialmente em fluxos judiciais onde a data |  |
|  |  |  |  |  |  |  |  | pode influenciar prazos e prescrições fiscais. |  |
| cLocIncid Código de 7 dígitos da Código do local de incidência do ISSQN, obtido localidade de incidência do anexo IBGE. No fluxo de decisão do ISSQN, conforme administrativa / judicial, o contribuinte deve ANEXO A- informar este dado em conformidade com a _ MUNICIPIO IBGE- decisão. Caso esta decisão não se refira ao local _ PAISES ISO2-v1.00- de incidência do ISSQN, deve-se seguir as regras _ SNNFSe-20251210 da LC 116/2003, com exceções para imunidade (sem incidência), exportação de serviços ou serviços sem ISSQN (cTribNac=990101), onde não há destaque do imposto. Fundamental para determinar competência tributária em disputas judiciais sobre alíquota e base de cálculo. |  |  |  |  |  |  |  |  |  |
| xLocPrestacao |  | Nome do município |  |  |  |  | Descrição textual do local de prestação, extraída do anexo IBGE, referente ao código do município informado no campo cLocPrestacao. |  |  |
|  |  | referente ao local da |  |  |  |  |  |  |  |
|  |  | prestação do serviço, |  |  |  |  |  |  |  |
|  |  | conforme | ANEXO A- _ |  |  |  |  |  |  |
|  |  | MUNICIPIO IBGE- _ |  |  |  |  |  |  |  |
|  |  | PAISES ISO2-v1.00- _ |  |  |  |  |  |  |  |
|  |  | SNNFSe-20251210 |  |  |  |  |  |  |  |
|  |  | (correspondente a |  |  |  |  |  |  |  |
|  |  | cLocPrestacao da DPS) |  |  |  |  |  |  |  |
| xLocEmi Nome do município da Descrição textual do local de emissão da NFS-e, localidade emissora, baseado no anexo IBGE, referente ao código do conforme ANEXO A- município informado no campo cLocEmi. _ MUNICIPIO IBGE- _ PAISES ISO2-v1.00- _ SNNFSe-20251210 (correspondente a cLocEmi da DPS) |  |  |  |  |  |  |  |  |  |
| pAliq | Quando aplicável, é obrigatório na emissão por decisão administrativa/judicial: Valor da alíquota (%) do |  |  |  |  |  |  | Percentual da alíquota aplicável ao ISSQN. |  |
|  |  |  |  |  |  |  |  | Obrigatório em NFS-e de decisões |  |
|  |  |  |  |  |  |  |  | administrativas/judiciais (apesar de opcional na |  |
|  |  |  |  |  |  |  |  | DPS padrão). No fluxo padrão, se o município |  |
|  |  |  |  |  |  |  |  | está no Sistema Nacional, o valor é |  |
|  |  |  |  |  |  |  |  | parametrizado pelo ente; no fluxo de bypass, |  |
|  |  |  |  |  |  |  |  | deve ser informado pelo emitente, quando |  |


<!-- página 7 -->

|  | ISSQN relativo ao município de incidência; |  |  | aplicável. O emitente deve verificar a alíquota aplicável no município de incidência do ISSQN. |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| xTribNac Descrição do código de Descrição textual do código nacional para o tributação nacional do ISSQN, baseada na lista disponível na plataforma ISSQN referente ao da NFS-e nacional, referente ao código serviço prestado, informado no campo cTribNac. conforme disponibilizado na plataforma nacional |  |  |  |  |  |  |
| xTribMun |  | Descrição do código de |  | Descrição do código de tributação municipal para o ISSQN, específico do município de incidência, referente ao código informado no campo cTribMun. |  |  |
|  |  | tributação municipal do |  |  |  |  |
|  |  | ISSQN, conforme definido |  |  |  |  |
|  |  | pelo município de |  |  |  |  |
|  |  | incidência |  |  |  |  |
| verAplic Versão da aplicação que Versão do aplicativo ou software usado para gerou a NFS-e (à escolha gerar a NFS-e, para controle do contribuinte. do contribuinte) |  |  |  |  |  |  |
| versao | Versão do leiaute da NFS- e utilizada como referência (no nível raiz do XML) |  |  |  | Versão do schema ou leiaute da NFS-e adotado |  |
|  |  |  |  |  | (ex.: no elemento NFSe/). Garante alinhamento |  |
|  |  |  |  |  | à versão vigente, sendo crítico validar a |  |
|  |  |  |  |  | conformidade técnica e evitar rejeições por |  |
|  |  |  |  |  | obsolescência no processamento do documento |  |
|  |  |  |  |  | fiscal. |  |
| id Precedido de 'ID': Identificador único da NFS-e (no elemento Formação de 53 posições: NFSe/infNFSe/id), precedido de 'ID' para fins de 'NFS' + Cód.Mun. (7) + assinatura digital. Deve ser montado e Amb.Ger. (1) + Tipo informado pelo contribuinte no fluxo de decisão Inscr. Federal (1) + Inscr. administrativa / judicial. Estrutura fixa garante Federal (14, CPF com unicidade e rastreabilidade, integrando dados zeros à esquerda) + do emitente, emissão e verificação. O código nNFSe (13) + AnoMes aleatório de 9 dígitos deve ser gerado pelo Emis. (4) + Cód.Num. contribuinte. aleatório (9, gerado pelo O dígito verificador deve ser calculado segundo contribuinte) + DV (1); o algoritmo do módulo 11. montado conforme ANEXO I-SEFIN ADN- _ _ DPS NFSe-SNNFSe _ |  |  |  |  |  |  |

1.3 Consulta e cancelamento de NFS-e emitida por decisão administrativa / judicial


<!-- página 8 -->

Após o envio e a geração da nota pela plataforma, a NFS-e de decisão administrativa / judicial torna-se uma NFS-e como outra qualquer. Para consultar ou cancelar este tipo de NFS-e, deve-se utilizar os mesmos procedimentos, APIs e Métodos utilizados nas notas emitidas pelo fluxo normal.

1.4 Ambiente de produção restrita

Foi disponibilizada uma Swagger em ambiente de produção restrita destinada a testes por parte dos municípios conveniados.  Link ambiente de produção restrita:

https://sefin.producaorestrita.nfse.gov.br/API/SefinNacional/docs/index
