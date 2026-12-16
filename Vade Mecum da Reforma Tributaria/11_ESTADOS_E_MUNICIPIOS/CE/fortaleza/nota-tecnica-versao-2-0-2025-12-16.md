---
titulo: "nota_tecnica nº versão 2.0, de 2025-12-16"
norma: "nota_tecnica nº versão 2.0, de 2025-12-16"
area: "Reforma Tributária do Consumo (IBS, CBS e IS): Município de Fortaleza/CE"
aplicacao_pratica: "Advocacia tributária (contencioso e consultivo), contabilidade e departamento fiscal, planejamento tributário, fisco, procuradoria e julgadores administrativos"
otimizado_para_ia: true
ementa: "Nota Técnica – Especificação das alterações no layout do RPS para geração da NFS-e (campos IBS/CBS, NBS)"
orgao: "Prefeitura de Fortaleza - SEFIN/COGETI"
ente: "Município de Fortaleza/CE"
fonte: "https://ibs.sefin.fortaleza.ce.gov.br/upload/conteudo/3695/flffzfhyt.jqp1381.pdf"
versao_texto: "publicação original"
situacao: "vigente"
palavras_chave:
  - reforma tributaria
  - ibs
  - município de fortaleza/ce
  - ce
  - nfs-e
  - iss na transicao
  - nota tecnica versao 2 0 2025
---

# nota_tecnica nº versão 2.0, de 2025-12-16

NOTA TÉCNICA Especificação das alterações no layout do RPS para geração da NFS-e

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

Histórico de versões Data

Versão

Descrição

Autor

26/11/2025

1.0

Versão inicial

COGETI

16/12/2025

2.0

Atualização de campos e inclusão do EndPoint Homologação

COGETI

Sumário 1.

Introdução..........................................................................................................................................................3

2.

Serviço: Envio de Lote RPS..........................................................................................................................3 2.1. Fornecimento do Arquivo XML de exemplo .....................................................................................3 2.2 Requisições para Ambiente de Homologação e Produção .........................................................3

3.

Regras de Preenchimento............................................................................................................................3

4.

Novos Campos ..................................................................................................................................................4

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

1. Introdução Esta Nota Técnica tem como finalidade detalhar as alterações implementadas no layout do Recibo Provisório de Serviços (RPS) para geração da Nota Fiscal de Serviços Eletrônica (NFSe), em conformidade com as novas exigências estabelecidas pela Reforma Tributária do Consumo. As mudanças envolvem novos campos obrigatórios e opcionais, relacionados ao IBS, CBS, código NBS e novos grupos de informações. As atualizações entrarão em vigor conforme calendário oficial e impactarão diretamente os sistemas emissores que utilizam o serviço de Envio de Lote RPS, abrangendo todos os prestadores de serviços que realizam integração com a Prefeitura Municipal de Fortaleza por meio do Webservice de Envio de Lote RPS e envio de Lote de RPS via interface web do sistema ISS Fortaleza.

2. Serviço: Envio de Lote RPS O serviço de Envio de Lote RPS terá novos campos que serão validados no momento da recepção do lote. A omissão de campos obrigatórios resultará na rejeição da NFS-e durante o processamento dos dados informados no RPS. O método utilizado no serviço será o “RecepcionarLoteRpsV4” *. * Os demais métodos serão atualizados e sua comunicação acontecerá nas próximas Notas Técnicas.

2.1. Fornecimento do Arquivo XML de exemplo A SEFIN disponibilizará um arquivo XML de base comentado e estruturado com os campos necessários para as informações da nota fiscal.

2.2 Requisições para Ambiente de Homologação e Produção O contribuinte pode realizar testes utilizando o ambiente de homologação abaixo. Para ter acesso ao ambiente é necessário solicitar autorização através do sistema ISS Fortaleza no menu: Controle de Acesso > Solicitar Homologação de Lotes de RPS. Homologação Produção

https://isshomo.sefin.fortaleza.ce.gov.br/grpfor-iss/ServiceGinfesImplService https://iss.fortaleza.ce.gov.br/grpfor-iss/ServiceGinfesImplService

3. Regras de Preenchimento - Todos os campos devem seguir rigorosamente os tipos e tamanhos especificados. - Campos obrigatórios não informados gerarão rejeição do lote. - Os campos são obrigatórios ou opcionais a partir do Grupo ou Subgrupo informado. Note que para os Grupos ou Subgrupos opcionais, quando não informados, os seus respectivos campos também são opcionais. SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

4. Novos Campos Grupo Serviço Informação CodigoNbs*

Descrição Código da Nomenclatura Brasileira de Serviços

Obrigatório S

Tipo Number

Tamanho 9

* O código NBS está disponível no anexo CNAE_NBS_NBS_IndOp_CST_CClassTrib.csv

Grupo Intermediário do Serviço* Informação RazaoSocial

Descrição Razão Social do Intermediário do Serviço CpfCnpj CPF ou CNPJ do intermediário do Serviço Endereco Endereço Logradouro do Intermediário do Serviço Numero Número do Endereço do Intermediário do Serviço Complemento Complemento do Endereço do Intermediário do Serviço Bairro Bairro do Endereço do Intermediário do Serviço CodigoMunicipio Código IBGE do Município do Endereço do Intermediário do Serviço. Preencher com 9999999 se o intermediário for do Exterior. Cep Código do Endereço Postal do

Obrigatório S

Tipo String

Tamanho 150

String

14

String

125

String

10

String

80

String

60

Number

String

20

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

Telefone

Email

Intermediário do Serviço Telefone de Contato do Intermediário do Serviço E-mail de Contato do Intermediário do Serviço

String

20

String

80

Obrigatório N

Tipo String

Tamanho 15

String

15

String

30

String

30

String

125

String

10

String

80

String

60

Number

*Grupo Opcional

Grupo Construção Civil* Informação CodigoObra

Descrição Código Identificador da Obra ART Código ART da Obra InscImobFiscal Código da Inscrição Imobiliária Fiscal CadNacObra Número de identificação da obra pelo Cadastro Nacional de Obras ou Cadastro Específico do INSS. Endereco Endereço Logradouro da Obra Numero Número do Endereço da Obra Complemento Complemento do Endereço da Obra Bairro Bairro do Endereço da Obra CodigoMunicipio Código IBGE do Município do Endereço da Obra. Preencher com

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

Cep CepExterior

CidadeExterior

EstadoExterior

9999999 se a obra for no Exterior. CEP do Endereço da Obra CEP do Endereço da Obra no Exterior Nome da Cidade do Endereço da Obra no Exterior Nome do Estado ou Província do Endereço da Obra no Exterior

String

String

20

String

60

String

60

*O grupo de informações “Construção Civil” e seus respectivos campos serão exigidos quando alguma CNAE pertencer a um dos itens da lista a seguir: 07.02.01, 07.02.02, 07.04.01, 07.05,01, 07.05.02, 07.06.01, 07.06.02, 07.07.01, 07.08.01, 07.17.01 e 07.19.01

Grupo Eventos* Informação NomeEvento

Descrição Descrição/nome do Evento DataInicioEvento Data de Início do Evento. Formato: AAAA-MMDDThh:mm:ss DataFimEvento Data Fim do Evento. Formato: AAAA-MMDDThh:mm:ss IdentificacaoEvento Código Identificador do Evento Endereco Endereço Logradouro do Evento Numero Número do Endereço do Evento Complemento Complemento do Endereço do Evento

Obrigatório S

Tipo String

Tamanho 255

DateTime

DateTime

String

30

String

125

String

10

String

80

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

Bairro CodigoMunicípio

CEP CEPExterior CidadeExterior

EstadoExterior

Bairro do Endereço do Evento Código IBGE do Município do Endereço do Evento. Preencher com 9999999 se o evento for no Exterior. CEP do Endereço do Evento CEP do Endereço da Evento no Exterior Nome da Cidade do Endereço do Evento no Exterior Nome do Estado ou Província do Endereço do Evento no Exterior

String

60

Number

String

String

20

String

60

String

60

*O grupo de informações “Eventos” e seus respectivos campos serão exigidos quando alguma CNAE pertencer ao item 12 da lista de serviços.

Grupo Exportação* Informação ModoPrestacao

VínculoPrestacao

TipoMoeda

ValorServicoExportacao

Descrição Código** do Modo de Prestação do Serviço Código** do Vínculo Entre as Partes no Negócio Código** da Moeda que identifica a transação comercial. Valor do Serviço Prestado expresso em moeda estrangeira especificada em Tipo Moeda

Obrigatório S

Tipo Number

Tamanho 1

Number

Number

Number

15,2

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

MecanismoComexPrestador Código** do Mecanismo de Apoio/fomento ao Comércio Exterior utilizado pelo prestador do serviço MecanismoComexTomador Código do Mecanismo de Apoio/Fomento ao Comércio Exterior utilizado pelo tomador do serviço MovimentacaoTempBens Código** do Vínculo da Operação à Movimentação Temporária de Bens NumeroDeclaracao Número da Declaração de Importação (DI/DSI/DA/DRIE) averbado. NumeroRegistro Número do Registro de Exportação (RE) averbado. Mdic Indicador se a NFS-e deverá ser disponibilizada ao MDIC. Códigos: 0 – Não e 1Sim.

String

String

Number

Number

12

Number

12

Number

*O grupo de informações “Exportação” será exigido quando o Código de Tributação do Município informado for “9999999”. **Os códigos para os campos estão disponibilizados na tabela domínio anexo “Tabelas Domínio Códigos e Descricoes.xlsx”

Grupo Locação/Sublocação/Arrendamento/Direito de Passagem/Permissão de Uso* Informação Descrição CategoriaServico Código** do Tipo de Categoria do Serviço Prestado

Obrigatório S

Tipo Number

Tamanho 1

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

TipoObjeto

Extensao

NumeroPostes

Código** do Tipo de Objeto do Serviço Prestado Extensão total da ferrovia, rodovia, cabos, dutos ou condutos. Número Total de Postes

Number

Number

Number

*O grupo de informações “Locação/Sublocação/Arrendamento/Direito de Passagem/Permissão de Uso” e seus respectivos campos serão exigidos quando alguma CNAE pertencer ao item 303 da lista de serviços. **Os códigos para os campos estão disponibilizados na tabela domínio anexo “Tabelas Domínio Códigos e Descricoes.xlsx”

Grupo IBS/CBS Informação CodigoIndicadorFinalidadeN FSe CodigoIndicadorOperacaoUs oConsumoPessoal CodigoIndicadorOperacao TipoOp

TipoEnteGovernamental

IndDest

Descrição Código** Indicador da finalidade da emissão da NFS-e Código** que Indica a Operação de Uso ou Consumo Pessoal. Código* Indicador da Operação de Fornecimento. Código** do Tipo de Operação com Entes Governamentais ou outros serviços sobre bens imóveis. Código** do Tipo de Ente Governamental para Administração Pública e suas autarquias e fundações Código** do Tipo de Destinatário dos Serviços

Obrigatór io S

Tipo String

Tama nho 1

String

String

String

String

String

* O CodigoIndicadorOperacao está disponível no anexo CNAE_NBS_NBS_IndOp_CST_CClassTrib.csv **Os códigos para os campos estão disponibilizados na tabela domínio anexo “Tabelas Domínio Códigos e Descricoes.xlsx”

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

Grupo IBS/CBS/ Subgrupo: GrupoNFSeReferenciada - Subgrupo de NFS-e referenciadas* Informação Descrição Obrigatório Tipo ChaveNFSeReferenciada Chave da NFSN String e Referenciada

Tamanho 50

*Subgrupo Opcional

Grupo IBS/CBS/ Subgrupo: Destinatario - Subgrupo de informações relativas ao Destinatário* Informação Descrição Obrigatório Tipo Tamanho CpfCnpj CPF/CNPJ do S Number 14 destinatário do serviço Nif Número de S String 40 identificação fiscal fornecido por órgão de administração tributária no exterior NaoNif Código** do S String 1 Motivo para não informação do NIF Nome Nome / Nome S String 150 Empresarial do destinatário Endereco Endereço N String 125 Logradouro do Destinatário Numero Número do N String 10 Endereço do Destinatário Complemento Complemento N String 80 do Endereço do Destinatário Bairro Bairro do N String 60 Endereço do Destinatário Cep CEP do N String 20 Endereço do Destinatário CodigoMunicipio Código IBGE do N Number 7 Município do Endereço do Destinatário. Preencher com 9999999 se o SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

Telefone Email

Destinatário for no Exterior. Telefone do contato do Destinatário Email do Contato do Destinatário

String

11

String

80

*Subgrupo Opcional ** Os códigos para os campos estão disponibilizados na tabela domínio anexo “Tabelas Domínio Códigos e Descricoes.xlsx”

Grupo IBS/CBS/ Subgrupo: Imovel - Grupo de informações de operações relacionadas a bens imóveis, exceto obras. * Informação Descrição Obrigatório Tipo Tamanho InscImobFisc Inscrição N String 15 imobiliária fiscal (código fornecido pela prefeitura para a identificação da obra ou para fins de recolhimento do IPTU) CodigoCIB Código do S String 8 Cadastro Imobiliário Brasileiro – CIB Endereco Endereço S String 125 Logradouro do Imóvel Numero Número do S String 10 Endereço do Imóvel Complemento Complemento N String 80 do Endereço do Imóvel Bairro Bairro do S String 60 Endereço do Imóvel Cep CEP do S String 20 Endereço do Destinatário CodigoMunicipio Código IBGE do S Number 7 Município do SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

CEPExterior

CidadeExterior

EstadoExterior

Endereço do Imóvel. Preencher com 9999999 se o Destinatário for no Exterior. CEP do Endereço da Evento no Exterior Nome da Cidade do Endereço do Evento no Exterior Nome do Estado ou Província do Endereço do Evento no Exterior

String

20

String

60

String

60

*Subgrupo Opcional

Grupo IBS/CBS/ Subgrupo: Valores - Grupo de informações relativas aos valores do serviço prestado para IBS e CBS. Subgrupo: Valores/GrupoReeRepRes* - Grupo de informações relativas a valores incluídos neste documento e recebidos por motivo de estarem relacionadas a operações de terceiros, objeto de reembolso, repasse ou ressarcimento pelo recebedor, já tributados e aqui referenciados *Subgrupo Opcional

Subgrupo: Valores/GrupoReeRepRes/Documentos - Grupo relativo aos documentos referenciados nos casos de reembolso, repasse e ressarcimento que serão considerados na base de cálculo do ISSQN, do IBS e da CBS. Informação Descrição Obrigatório Tipo Tamanho DataEmissaoDocumento Data da S Date emissão do documento dedutível. Ano, mês e dia (AAAA-MMDD) DataCompetenciaDocumento Data da S Date competência do documento dedutível.

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

TipoReeRepRes

DescTipoReeRepRes

ValorReeRepRes

Ano, mês e dia (AAAA-MMDD) Tipo de valor S incluído neste documento, recebido por motivo de estarem relacionadas a operações de terceiros, objeto de reembolso, repasse ou ressarcimento pelo recebedor, já tributados e aqui referenciados Descrição do N reembolso ou ressarcimento quando a opção é "99 – Outros reembolsos ou ressarcimentos recebidos por valores pagos relativos a operações por conta e ordem de terceiro". Valor S monetário (total ou parcial, conforme documento informado) utilizado para não inclusão na base de cálculo do ISS e do IBS e da CBS da NFS-e que está

String

String

150

Number

15,2

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

sendo emitida (R$). Subgrupo: Valores/GrupoReeRepRes/Documentos/DocumentosFiscaisEletronicos Grupo de informações de documentos fiscais eletrônicos que se encontram no repositório nacional Informação Descrição Obrigatório Tipo Tamanho TipoChaveDFe Código** do S 1 Documento String fiscal a que se refere a chaveDfe que seja um dos documentos do Repositório Nacional DescTipoChaveDFe Descrição da N String 255 DF-e a que se refere a chaveDfe que seja um dos documentos do Repositório Nacional. Deve ser preenchido apenas quando tipoChaveDFe = 9 (Outro). ChaveDFe Chave do S String 50 Documento Fiscal eletrônico do repositório nacional referenciado para os casos de operações já tributadas. ** Os códigos para os campos estão disponibilizados na tabela domínio anexo “Tabelas Domínio Códigos e Descricoes.xlsx”

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

Subgrupo: Valores/GrupoReeRepRes/Documentos/DocumentosFiscaisOutro - Grupo de informações de documento fiscais, eletrônicos ou não, que não se encontram no repositório nacional. Informação Descrição Obrigatório Tipo Tamanho CodigoMunicipioDocFiscal Código IBGE S Number 7 do município emissor do documento fiscal que não se encontra no repositório nacional NumeroDocumentoFiscal Número do S String 255 documento fiscal que não se encontra no repositório nacional DescTipoChaveDFe

Descrição do documento fiscal

String

255

Subgrupo: Valores/GrupoReeRepRes/Documentos/DocumentosOutro - Grupo de informações de documento não fiscal. Informação Descrição Obrigatório Tipo Tamanho NumeroDocumentoOutro Número do S String 255 documento não fiscal.

NumeroDocumentoFiscal

Número do documento fiscal que não se encontra no repositório nacional

String

255

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

Subgrupo: Valores/GrupoReeRepRes/Documentos/Fornecedor* - Grupo de informações do fornecedor do documento referenciado Informação Descrição Obrigatório Tipo Tamanho CpfCnpj CPF/CNPJ do S String 14 Fornecedor do documento referenciado

Nif

NaoNif

Nome

Este elemento só deverá ser preenchido para fornecedores não residentes no Brasil. Código** do Motivo para não informação do NIF

String

40

String

Nome / Razão Social do fornecedor.

String

150

*Subgrupo Opcional

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

Grupo IBS/CBS/ Subgrupo: Valores - Grupo de informações relativas aos valores do serviço prestado para IBS e CBS. Subgrupo: Valores/TributosIBSCBS/ - Grupo de informações relacionados aos tributos IBS e CBS Subgrupo: Valores/TributosIBSCBS/GrupoIBSCBS - Grupo de informações relacionadas ao IBS e à CBS Informação Descrição Obrigatório Tipo Tamanho CST Código de S String 3 Situação Tributária (CST)* do IBS e da CBS

CodigoClassTrib

Código de Classificação Tributária (cClassTrib) * do IBS e da CBS

String

CodigoCreditoPresumido

Código e classificação do crédito presumido: IBS e CBS.

String

* O CST e CodigoClassTrib estão disponíveis no anexo CNAE_NBS_NBS_IndOp_CST_CClassTrib.csv

SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888

Subgrupo: Valores/TributosIBSCBS/GrupoIBSCBS/GrupoInfoTributacaoRegular*Grupo de informações da Tributação Regular Informação Descrição Obrigatório Tipo Tamanho CodigoSitTribReg Código** de S String 3 Situação Tributária do IBS e da CBS de tributação regular CodigoClassTribReg

Código** de Classificação Tributária do IBS e da CBS

String

* Subgrupo Opcional ** O CST e CodigoClassTrib estão disponíveis no anexo CNAE_NBS_NBS_IndOp_CST_CClassTrib.csv

Subgrupo: Valores/TributosIBSCBS/GrupoIBSCBS/GrupoDiferimento* - Grupo de informações relacionadas ao diferimento para IBS e CBS Informação Descrição Obrigatório Tipo Tamanho PercentualDiferimentoIbsUf Percentual S Number 3,2 de diferimento para o IBS estadual.

PercentualDiferimentoIbsMun Percentual de diferimento para o IBS municipal.

Number

3,2

PercentualDiferimentoCbs

Number

3,2

Percentual de diferimento para o IBS municipal.

* Subgrupo Opcional SECRETARIA MUNICIPAL DAS FINANÇAS RUA GENERAL BEZERRIL, 755 • CENTRO • 60055-100 • FORTALEZA - CEARÁ, BRASIL. 85 21809888
