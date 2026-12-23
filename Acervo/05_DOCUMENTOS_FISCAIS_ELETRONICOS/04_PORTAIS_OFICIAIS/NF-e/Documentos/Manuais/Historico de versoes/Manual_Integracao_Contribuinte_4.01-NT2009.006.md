# Manual_Integracao_Contribuinte_4.01-NT2009.006

> Conversão automática do PDF original `Manual_Integracao_Contribuinte_4.01-NT2009.006.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.


<!-- página 1 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Projeto Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Padrões Técnicos de Comunicação

Versão 4.0.1-NT2009.006

Dezembro 2009

Pág. 1 / 232


<!-- página 2 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Controle de Versões

|  | Versão |  |  | Data |  |  | Ato COTEPE |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

0.1.0 16/12/2005 – SC 1.0.0 06/01/2006 – SP Ato COTEPE/ICMS Nº 72, de 20.12.2005 1.0.1 11/01/2006 – GO 1.0.2 19/01/2006 – SP 1.1.0 26/01/2006 – SP 1.1.1 30/05/2006 – SP consolidação das seguintes erratas: Errata 13-03-2006

Errata 21-03-2006 Errata 05-05-2006

Errata 08-05-2006 Errata 25-05-2006

2.0.0 27/11/2006 – SP/RS 2.0.1 23/04/2007 – SP/RS/GO 2.0.2 29/06/2007 - SP/RS Ato COTEPE/ICMS Nº 14, de 12.11.2007 2.0.2a 16/06/2008 - SP Ato COTEPE/ICMS Nº 22, de 25.06.2008 3.0 16/03/2009 – SP/RS Ato COTEPE/ICMS nº 3, de 19.03.2009 4.0 21/09/2009 – SP/RS Ato COTEPE/ICMS nº 39, de 19.11.2009 4.0.1 03/11/2009 – SP/RS Errata da versão 4.0 Ato COTEPE/ICMS Nº 49, de 27.11.2009 4.0.1-NT200906 Dez/2009 – com atualizações da NT 2009/006

Pág. 2 / 232


<!-- página 3 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Identificação e vigência do Manual

|  | Versão do manual |  |  | 4.01-NT200906 |  |
| --- | --- | --- | --- | --- | --- |
|  | Data de divulgação da versão inicial do manual |  |  | 21/09/2009 |  |
|  | Data de divulgação da versão corrigida do manual |  |  | dezembro/2009 |  |
|  | Pacote de liberação de Schemas XML |  |  | PL_006c |  |
|  | Data de início de vigência no ambiente de homologação |  |  | Janeiro/2010 |  |
|  | Data de início de vigência no ambiente de produção |  |  | 01/04/2010 |  |
|  | Pacote de liberação de Schemas XML em vigência |  |  | PL_005d |  |
|  | Data final de vigência do PL_005d |  |  | 30/09/2010 |  |

Este documento é a versão 4.01 do Manual de Integração do Contribuinte atualizada com as correções e aperfeiçoamentos divulgados através da NT 2009/006, estando sujeito à novas atualizações até a publicação da versão 4.02 definitiva que será realizada oportunamente. Versões de leiautes do PL_006c

|  | Leiaute |  |  | versão |  |  | Observação |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NFe |  |  | 2.00 |  |  | Leiaute da NF-e. |  |
| enviNFe |  |  | 2.00 |  |  | Mensagem de envio de lote de NF-e. |  |
| retEnviNFe |  |  | 2.00 |  |  | Mensagem de retorno do envio de lote de NF-e. |  |
| consReciNFe |  |  | 2.00 |  |  | Mensagem de consulta processamento do lote de NF- e transmitida. |  |
| retconsReciNFe |  |  | 2.00 |  |  | Mensagem de retorno da consulta de processamento do lote de NF-e. |  |
| procNFe |  |  | 2.00 |  |  | Leiaute de compartilhamento da NF-e. |  |
| cancNFe |  |  | 2.00 |  |  | Mensagem de solicitação de cancelamento da NF-e. |  |
| retCancNFe |  |  | 2.00 |  |  | Mensagem de retorno da solicitação de cancelamento da NF-e. |  |
| procCancNFe |  |  | 2.00 |  |  | Leiaute de compartilhamento de Pedido de cancelamento de NF-e |  |
| inutNFe |  |  | 2.00 |  |  | Mensagem de solicitação de inutilização de numeração de NF-e. |  |
| retInutNFe |  |  | 2.00 |  |  | Mensagem de retorno da solicitação de inutilização de numeração de NF-e. |  |
| procInutNFe |  |  | 2.00 |  |  | Leiaute de compartilhamento de pedido de inutilização de numeração de NF-e |  |
| consSitNFe |  |  | 2.00 |  |  | Mensagem de consulta da situação atual da NF-e. |  |
| retconsSitNFe |  |  | 2.00 |  |  | Mensagem de retorno da consulta da situação atual da NF-e. |  |
| consStatServ |  |  | 2.00 |  |  | Mensagem da consulta do status do serviço de autorização de NF-e. |  |
| retConsStatServ |  |  | 2.00 |  |  | Mensagem de retorno da consulta do status do serviço de autorização de NF-e. |  |
| consCad |  |  | 2.00 |  |  | Mensagem de consulta ao cadastro de contribuintes do ICMS. |  |
| retConsCad |  |  | 2.00 |  |  | Mensagem de retorno da consulta ao cadastro de contribuintes do ICMS. |  |

Pág. 3 / 232


<!-- página 4 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Índice 1. Introdução ......................................................................................................... 9 2. Considerações Iniciais ..................................................................................... 10 2.1 Objetivos do Projeto ............................................................................................. 10 2.2 Conceito da NF-e ................................................................................................. 10 2.3 Descrição Simplificada do Modelo Operacional .................................................... 10 3. Arquitetura de Comunicação com Contribuinte ................................................ 12 3.1 Modelo Conceitual ................................................................................................ 12 3.2 Padrões Técnicos ................................................................................................. 13 3.2.1 Padrão de Documento XML.............................................................................. 13 3.2.2 Padrão de Comunicação .................................................................................. 15 3.2.3 Padrão de Certificado Digital ............................................................................ 16 3.2.4 Padrão de Assinatura Digital ............................................................................ 16 3.2.5 Validação de Assinatura Digital pela Secretaria de Fazenda Estadual ............. 18 3.2.6 Resumo dos Padrões Técnicos ........................................................................ 19 3.3 Modelo Operacional ............................................................................................. 20 3.3.1 Serviços Síncronos ........................................................................................... 20 3.3.2 Serviços Assíncronos ....................................................................................... 21 3.3.3 Filas e Mensagens ........................................................................................... 22 3.4 Padrão de Mensagens dos Web Services ............................................................ 23 3.4.1 Informação de Controle e Área de Dados das Mensagens ............................... 23 3.4.2 Validação da Estrutura XML das Mensagens dos Web Services ...................... 24 3.4.3 Schemas XML das Mensagens dos Web Services ........................................... 24 3.5 Versão dos Schemas ........................................................................................... 25 3.5.1 Liberação das Versões dos Schemas para o Projeto da NF Eletrônica ............ 25 3.5.2 Controle de Versão ........................................................................................... 26 3.6 SEFAZ VIRTUAL .................................................................................................. 26 4. Web Services .................................................................................................. 27 4.1 Web Service – NfeRecepcao2 .............................................................................. 28 4.1.1 Leiaute Mensagem de Entrada ......................................................................... 28 4.1.2 Leiaute Mensagem de Retorno ......................................................................... 28 4.1.3 Descrição do Processo de Recepção de Lotes de NF-e ................................... 29 4.1.4 Validação do Certificado de Transmissão ......................................................... 29 4.1.5 Validação Inicial da Mensagem no Web Service .............................................. 30 4.1.6 Geração da Resposta com o Recibo ................................................................ 30 4.1.7 Descrição do Processamento do Lote de NF-e................................................. 31 4.1.8 Validação das informações de controle da chamada ao Web Service .............. 31 4.1.9 Validação da Área de Dados ............................................................................ 32 4.1.10 Final do Processamento do Lote .................................................................. 44 4.2 Web Service – NfeRetRecepcao2 ........................................................................ 45 4.2.1 Leiaute Mensagem de Entrada ......................................................................... 45 4.2.2 Leiaute Mensagem de Retorno ......................................................................... 45 4.2.3 Descrição do Processo de Web Service ........................................................... 47 4.2.4 Validação do Certificado de Transmissão ......................................................... 47 4.2.5 Validação Inicial da Mensagem no Web Service .............................................. 48 4.2.6 Validação das informações de controle da chamada ao Web Service .............. 48 4.2.7 Validação da Área de Dados ............................................................................ 48 4.2.8 Final do Processamento ................................................................................... 49 4.2.9 Canal de Comunicação com Contribuinte ......................................................... 50 4.3 Web Service – NfeCancelamento2 ....................................................................... 51 4.3.1 Leiaute Mensagem de Entrada ......................................................................... 51 4.3.2 Leiaute Mensagem de Retorno ......................................................................... 51 4.3.3 Descrição do Processo de Web Service ........................................................... 52

Pág. 4 / 232


<!-- página 5 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.3.4 Validação do Certificado de Transmissão ......................................................... 52 4.3.5 Validação Inicial da Mensagem no Web Service .............................................. 53 4.3.6 Validação das informações de controle da chamada ao Web Service .............. 54 4.3.7 Validação da Área de Dados ............................................................................ 54 4.3.8 Final do Processamento ................................................................................... 56 4.4 Web Service – NfeInutilizacao2 ............................................................................ 57 4.4.1 Leiaute Mensagem de Entrada ......................................................................... 57 4.4.2 Leiaute Mensagem de Retorno ......................................................................... 58 4.4.3 Descrição do Processo de Web Service ........................................................... 58 4.4.4 Validação do Certificado de Transmissão ......................................................... 59 4.4.5 Validação Inicial da Mensagem no Web Service .............................................. 59 4.4.6 Validação das informações de controle da chamada ao Web Service .............. 60 4.4.7 Validação da Área de Dados ............................................................................ 60 4.4.8 Final do Processamento ................................................................................... 62 4.5 Web Service – NfeConsulta2 Protocolo ................................................................ 63 4.5.1 Leiaute Mensagem de Entrada ......................................................................... 63 4.5.2 Leiaute Mensagem de Retorno ......................................................................... 63 4.5.3 Descrição do Processo de Web Service ........................................................... 64 4.5.4 Validação do Certificado de Transmissão ......................................................... 64 4.5.5 Validação Inicial da Mensagem no Web Service .............................................. 65 4.5.6 Validação das informações de controle da chamada ao Web Service .............. 65 4.5.7 Validação da Área de Dados ............................................................................ 66 4.5.8 Final do Processamento ................................................................................... 66 4.6 Web Service – NfeStatusServico2 ........................................................................ 67 4.6.1 Leiaute Mensagem de Entrada ......................................................................... 67 4.6.2 Leiaute Mensagem de Retorno ......................................................................... 67 4.6.3 Descrição do Processo de Web Service ........................................................... 68 4.6.4 Validação do Certificado de Transmissão ......................................................... 68 4.6.5 Validação Inicial da Mensagem no Web Service .............................................. 69 4.6.6 Validação das informações de controle da chamada ao Web Service .............. 69 4.6.7 Validação da Área de Dados ............................................................................ 70 4.6.8 Final do Processamento ................................................................................... 70 4.7 Web Service – CadConsultaCadastro2 ................................................................ 71 4.7.1 Leiaute da Mensagem de Entrada .................................................................... 71 4.7.2 Leiaute da Mensagem de Retorno .................................................................... 72 4.7.3 Descrição do Processo de Web Service ........................................................... 74 4.7.4 Verificação do Certificado de Transmissão ....................................................... 74 4.7.5 Verificação Inicial da Mensagem no Web Service ............................................ 75 4.7.6 Validação das informações de controle da chamada ao Web Service .............. 75 4.7.7 Validação da Área de Dados ............................................................................ 76 4.7.8 Final do Processamento ................................................................................... 77 5. Web Service – Informações Adicionais ............................................................ 78 5.1 Regras de validação ............................................................................................. 78 5.1.1 Tabela de Códigos de Erros e Descrições de Mensagens de Erros ................. 78 5.2 Padrão de Nomes para os Arquivos ..................................................................... 82 5.3 Tratamento de Caracteres Especiais no Texto de XML ........................................ 83 5.4 Chave de Acesso da NF-e ................................................................................... 84 5.5 Número do Recibo de Lote ................................................................................... 85 5.6 Número do Protocolo ............................................................................................ 86 5.7 Tempo Médio de Resposta ................................................................................... 86 6. Código de Barra .............................................................................................. 87 6.1 Cálculo do Dígito Verificador do CODE-128C....................................................... 88 6.2 Representação Simbólica do Código .................................................................... 89 7. DANFE ............................................................................................................ 90

Pág. 5 / 232


<!-- página 6 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

7.1 Campos do DANFE .............................................................................................. 90 7.1.1 Chave de Acesso ............................................................................................. 90 7.1.2 Dados da NF-e ................................................................................................. 91 7.1.3 Dados do Emitente ........................................................................................... 91 7.1.4 Quadro Fatura/Duplicatas ................................................................................. 91 7.1.5 Quadro Dados dos Produtos / Serviços ............................................................ 91 7.1.6 Informações Complementares .......................................................................... 92 7.1.7 Reservado ao Fisco .......................................................................................... 92 7.2 Possibilidade de Uso de Uma Mesma Coluna Com Mais de Um Campo no Quadro “Dados dos Produtos/Serviços” ........................................................................................ 92 7.3 Supressões e Modificações Permitidas ................................................................ 93 7.3.1 Bloco de Canhoto ............................................................................................. 93 7.3.2 Quadro “Fatura/Duplicatas” .............................................................................. 93 7.3.3 Quadro “Cálculo do ISSQN” ............................................................................. 93 7.4 Verso do DANFE .................................................................................................. 94 7.5 Folhas Adicionais ................................................................................................. 94 7.6 Formulário ............................................................................................................ 94 7.6.1 Tamanho do Papel ........................................................................................... 94 7.6.2 Margem Lateral no Formulário .......................................................................... 95 7.6.3 Modelos de DANFE Permitidos ........................................................................ 95 7.7 Padrões de Caracteres (Tipos de Fontes) ............................................................ 95 7.7.1 Descritivo dos Blocos de Campos .................................................................... 95 7.7.2 Descritivo dos Campos do Quadro “Dados dos Produtos/Serviços” ................. 95 7.7.3 Descritivo dos Demais Campos ........................................................................ 96 7.7.4 Conteúdo do Bloco de Campos de Identificação do Documento ...................... 96 7.7.5 Conteúdo do Campo Chave de Acesso. ........................................................... 96 7.7.6 Conteúdo do Quadro Dados do Emitente ......................................................... 96 7.7.7 Conteúdo dos Campos do Quadro “Dados dos Produtos/Serviços”.................. 96 7.7.8 Conteúdo do Campo Informações Complementares ........................................ 96 7.7.9 Conteúdo dos Demais Campos ........................................................................ 96 7.8 Tamanho dos Campos ......................................................................................... 96 7.8.1 Formulário A-4 em Modo Retrato ..................................................................... 96 7.8.2 Formulário A-4 em Modo Paisagem ................................................................. 98 7.9 Campos de Conteúdo Variável ........................................................................... 100 7.9.1 Emissão Normal da NF-e e SCAN .................................................................. 100 7.9.2 Emissão da NF-e em Contingência com Impressão do DANFE em Formulário de Segurança ............................................................................................................. 100 7.9.3 Emissão da NF-e com Prévio Registro da DPEC no Ambiente Nacional ........ 101 7.10 Outros ................................................................................................................ 102 7.10.1 Marca d’Água ............................................................................................. 102 7.10.2 Impressão do Número da Folha .................................................................. 102 7.10.3 Limitações da Impressora ........................................................................... 102 7.10.4 Código de Barras ........................................................................................ 102 8. Contingência ................................................................................................. 103 9. Ambientes de Homologação e de Produção .................................................. 104 10. Distribuição da NF-e para o Destinatário ....................................................... 105 10.1 Processo de Distribuição .................................................................................... 105 10.2 Leiaute da Distribuição: NF-e ............................................................................. 105 10.3 Leiaute de Distribuição: Cancelamento de NF-e ................................................. 106 Anexo I – Leiaute da NF-e ................................................................................................. 107 Anexo II – DANFE Tamanho A-4 em Modo Retrato, Folhas Soltas .................................... 164 Anexo III – DANFE Tamanho A-4 em Modo Retrato, Formulário Contínuo ........................ 165 Anexo IV – DANFE Tamanho A-4 em Modo Paisagem, Folhas Soltas .............................. 165 Anexo V – DANFE Tamanho A-4 em Modo Paisagem, Formulário Contínuo .................... 167

Pág. 6 / 232


<!-- página 7 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Anexo VI – WS Disponíveis ............................................................................................... 168 Anexo VII – Conjunto de Caracteres Código de Barras CODE-128C ................................. 169 Anexo VIII – Projeto Piloto da NF-e ................................................................................... 170 Anexo IX – Tabelas de UF, Município e País ..................................................................... 171 1. Tabela de Código de UF do IBGE ................................................................. 171 2. Tabela de Código de Município do IBGE ....................................................... 171 2.1 Validação do Código de Município ................................................................. 172 2.2 Exemplo de Cálculo do Dígito de Controle do Código de Município .............. 172 3. Tabela de Código de País do BACEN ........................................................... 173 3.1 Validação do Código de País ......................................................................... 174 3.2 Exemplo de Cálculo do Dígito de Controle do Código de País ...................... 174 Anexo X – Manual de Contingência ................................................................................... 177 1. Introdução ..................................................................................................... 180 2. Modelo Operacional de emissão da Nota Fiscal Eletrônica - NF-e ................ 181 2.1 Modalidades de Emissão de NF-e ...................................................................... 183 2.1.1 Emissão Normal ............................................................................................. 183 2.1.2 Contingência em Formulário de Segurança - FS ............................................ 184 2.1.4 Contingência SCAN ........................................................................................ 186 2.1.5 Contingência Eletrônica com o uso da Declaração Prévia de Emissão em Contingência – SCE/DPEC ........................................................................................ 188 2.1.6 Contingência em Formulário de Segurança para impressão de Documento Auxiliar de Documento Fiscal Eletrônico – FS-DA ...................................................... 190 2.1.7 Quadro Resumo das modalidades de emissão da NF-e ................................. 192 2.2 Documento Auxiliar da Nota Fiscal Eletrônica - DANFE ..................................... 192 2.3 Ações que devem ser tomadas após a recuperação da falha ............................. 197 2.3.1 Registro da Contingência no RUDFTO ........................................................... 197 2.3.2 Transmissão das NF-e emitidas em Contingência .......................................... 197 2.3.3 Rejeição de NF-e emitidas em Contingência .................................................. 197 2.3.4 NF-e Pendentes de Retorno ........................................................................... 198 3. Arquitetura do Sistema Eletrônico de Contingência ....................................... 199 3.1 Modelo Conceitual do SCE ................................................................................. 199 3.2 Padrões Técnicos ............................................................................................... 199 3.2.1 Padrão de documento XML ............................................................................ 199 3.2.2 Padrão de Comunicação ................................................................................ 200 3.2.3 Padrão de Certificado Digital .......................................................................... 201 3.2.4 Resumo dos Padrões Técnicos ...................................................................... 202 3.3 Padrão de mensagens dos Web Services .......................................................... 202 3.3.1 Informação de controle e área de dados das mensagens ............................... 202 3.3.2 Validação da estrutura XML das Mensagens dos Web Services .................... 202 3.3.3 Schemas XML das Mensagens dos Web Services ......................................... 203 3.4 Versão dos Schemas ......................................................................................... 204 3.4.1 Liberação das versões dos Schemas para o WS do Sistema de Contingência Eletrônico ................................................................................................................... 204 3.4.2 Pacote de Liberação Preliminar ...................................................................... 204 3.4.3 Pacote de Liberação de Homologação e Pacote de Liberação definitivo ........ 205 3.4.4 Correção de Pacote de Liberação .................................................................. 205 3.4.5 Divulgação de novos Pacotes de Liberação ................................................... 205 3.4.6 Controle de Versão ......................................................................................... 205 4. Web Services ................................................................................................ 207 4.1 Serviço de Recepção de DPEC .......................................................................... 208 4.1.1 Web Service – SCERecepcaoRFB ................................................................. 208 4.1.2 Leiaute Mensagem de Entrada ....................................................................... 208 4.1.3 Leiaute Mensagem de Retorno ....................................................................... 211

Pág. 7 / 232


<!-- página 8 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.1.4 Descrição do Processo de Geração da Declaração Prévia de Emissão em Contingência - DPEC ................................................................................................. 213 4.1.5 Descrição do Processo de Recepção da Declaração Prévia de Emissão em Contingência .............................................................................................................. 213 4.1.6 Validação do Certificado de Transmissão ....................................................... 214 4.1.7 Validação Inicial da Mensagem no Web Service ............................................ 214 4.1.8 Validação das informações de controle da chamada ao Web Service ............ 215 4.1.9 Validação da área de Dados........................................................................... 215 4.1.10 Final do Processamento do Lote ................................................................ 217 4.2 Serviço de Consulta de DPEC ............................................................................ 221 4.2.1 Web Service – SCEConsultaRFB ................................................................... 221 4.2.2 Leiaute Mensagem de Entrada ....................................................................... 221 4.2.3 Leiaute Mensagem de Retorno ....................................................................... 222 4.2.4 Descrição do Processo de Consulta de DPEC ............................................... 224 4.2.5 Descrição do Processo de Consulta DPEC .................................................... 224 4.2.6 Validação do Certificado de Transmissão ....................................................... 224 4.2.7 Validação Inicial da Mensagem no Web Service ............................................ 225 4.2.8 Validação das informações de controle da chamada ao Web Service ............ 225 4.2.9 Validação da área de Dados........................................................................... 226 4.2.10 Processamento da consulta ........................................................................ 226 5. Web Services – Informações Adicionais ........................................................ 228 5.1 Regras de validação ........................................................................................... 228 5.1.1 Tabela de códigos de erros e descrições de mensagens de erros ................. 228 6. Consumo dos Web Services através de páginas WEB .................................. 230 6.1 Envio de DPEC via página WEB ........................................................................ 230 6.2 Consulta de DPEC por página WEB ................................................................... 231

Pág. 8 / 232


<!-- página 9 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

1. Introdução Este documento tem por objetivo a definição das especificações e critérios técnicos necessários para a integração entre os Portais das Secretarias de Fazendas dos Estados e os sistemas de informações das empresas emissoras de NF-e - Nota Fiscal Eletrônica.

Pág. 9 / 232


<!-- página 10 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

2. Considerações Iniciais A Nota Fiscal Eletrônica (NF-e) é desenvolvida de forma integrada, pelas Secretarias de Fazenda dos Estados e Secretaria da Receita Federal do Brasil, a partir da assinatura do Protocolo ENAT 03/2005 (27/08/2005), que atribui ao Encontro Nacional de Coordenadores e Administradores Tributários Estaduais (ENCAT) a coordenação e a responsabilidade pelo desenvolvimento e implantação do Projeto NF-e. Para harmonizar a legislação sobre a NF-e, foi celebrado o Ajuste SINIEF 07/05, pelos Estados, Distrito Federal e Ministério da Fazenda, juntamente com a legislação complementar contida no Ato COTEPE 72/05, de 22/12/2005. Ambas legislações sofreram modificações e atualizações, resultado da evolução ocorrida desde o início da fase de massificação.

2.1 Objetivos do Projeto O Projeto NF-e tem como objetivo a implantação de um modelo nacional de documento fiscal eletrônico que venha substituir a sistemática atual de emissão do documento fiscal em papel, modelos 1 e 1A, com validade jurídica garantida pela assinatura digital do emitente, simplificando as obrigações acessórias dos contribuintes e permitindo, ao mesmo tempo, o acompanhamento em tempo real das operações comerciais pelo Fisco.

2.2 Conceito da NF-e Podemos conceituar a Nota Fiscal Eletrônica (NF-e) como sendo um documento de existência exclusivamente digital, emitido e armazenado eletronicamente, com o intuito de documentar uma operação de circulação de mercadorias ou prestação de serviços, cuja validade jurídica é garantida pela assinatura digital do emitente e a Autorização de Uso fornecida pela administração tributária do domicílio do contribuinte.

2.3 Descrição Simplificada do Modelo Operacional De maneira simplificada, a empresa emissora de NF-e gerará um arquivo eletrônico contendo as informações fiscais da operação comercial, o qual deverá ser assinado digitalmente, de maneira a garantir a integridade dos dados e a autoria do emissor. Este arquivo eletrônico, que corresponderá à Nota Fiscal Eletrônica (NF-e), será então transmitido, pela Internet, para a Secretaria de Fazenda Estadual de jurisdição do contribuinte emitente, que fará uma pré-validação do arquivo e devolverá uma Autorização de Uso, sem a qual não poderá haver o trânsito da mercadoria. Após o recebimento da NF-e, a Secretaria de Fazenda Estadual disponibilizará consulta, através Internet, para o destinatário e outros legítimos interessados, que detenham a chave de acesso do documento eletrônico. Este mesmo arquivo da NF-e será ainda transmitido através da Secretaria de Fazenda Estadual para:

• a Receita Federal, que será repositório nacional de todas as NF-e emitidas;

• no caso de uma operação interestadual, a Secretaria de Fazenda Estadual de destino da operação; e,

Pág. 10 / 232


<!-- página 11 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• quando aplicável, os Órgãos e Entidades da Administração Pública Federal Direta e Indireta que tenham atribuição legal de regulação, normatização, controle e fiscalização, tais como a SUFRAMA, por exemplo.

Para acompanhar o trânsito da mercadoria será impressa uma representação gráfica simplificada da Nota Fiscal Eletrônica, intitulada DANFE (Documento Auxiliar da Nota Fiscal Eletrônica), geralmente em papel comum, em única via. O DANFE conterá impressos, em destaque, a chave de acesso e o código de barras linear tomando-se por referência o padrão CODE-128C, para facilitar e agilizar a consulta da NF-e na Internet e a respectiva confirmação de informações pelas unidades fiscais e contribuintes destinatários. A legislação poderá prever casos em que seja permitida a impressão de mais de uma via do DANFE, como a contingência utilizando formulários de segurança, por exemplo. O DANFE não é nota fiscal, nem a substitui, servindo apenas como instrumento auxiliar para consulta da NF-e, pois contém a chave de acesso da NF-e, que permite ao detentor desse documento confirmar, através da página da Secretaria de Fazenda Estadual, ou da Receita Federal do Brasil, a efetiva existência de uma NF-e que tenha tido seu uso regularmente autorizado.

Pág. 11 / 232


<!-- página 12 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

3. Arquitetura de Comunicação com Contribuinte

3.1 Modelo Conceitual As Secretarias de Fazenda Estaduais irão disponibilizar os seguintes serviços:

a) Recepção de NF-e;

1) Recepção de Lote; 2) Consulta Processamento de Lote; b) Cancelamento de NF-e; c) Inutilização de numeração de NF-e; d) Consulta da situação atual da NF-e; e) Consulta do status do serviço; f) Consulta cadastro. Para cada serviço oferecido existirá um Web Service específico. O fluxo de comunicação é sempre iniciado pelo aplicativo do contribuinte através do envio de uma mensagem ao Web Service com a solicitação do serviço desejado. O Web Service sempre devolve uma mensagem de resposta confirmando o recebimento da solicitação de serviço ao aplicativo do contribuinte na mesma conexão. A solicitação de serviço poderá ser atendida na mesma conexão ou ser armazenada em filas de processamento nos serviços mais críticos para um melhor aproveitamento dos recursos de comunicação e de processamento das Secretarias de Fazenda Estaduais. Os serviços podem ser síncronos ou assíncronos em função da forma de processamento da solicitação de serviços:

a) Serviços síncronos – o processamento da solicitação de serviço é concluído na

mesma conexão, com a devolução de uma mensagem com o resultado do processamento do serviço solicitado; b) Serviços assíncronos – o processamento da solicitação de serviço não é concluído

na mesma conexão, havendo a devolução de uma mensagem de resposta com um recibo que apenas confirma o recebimento da solicitação de serviço. O aplicativo do contribuinte deverá realizar uma nova conexão para consultar o resultado do processamento do serviço solicitado anteriormente. O diagrama a seguir ilustra o fluxo conceitual de comunicação entre o aplicativo do contribuinte e o Portal da Secretaria de Fazenda Estadual:

Pág. 12 / 232


<!-- página 13 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Arquitetura de Comunicação – Visão

<!-- figura b92f25324fe0 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Diagrama: Arquitetura de Comunicação (NF-e)
>
> - **Contribuinte** (contorno tracejado):
>   - Client NFe (ERP ou software específico)
>   - base de dados "Notas Fiscais"
>   - Aplicativo de Faturamento (ERP ou software específico)
> - **Fluxo de Comunicação** por `HTTPS`: seta larga do Contribuinte para a Secretaria de Fazenda Estadual.
> - **Secretaria de Fazenda Estadual** (contorno tracejado):
>   - Web Services, Serviços Síncronos (três pontos de entrada): seta dupla ("Transações") com a Aplicação NFE
>   - Web Services, Serviços Assíncronos (três pontos de entrada): ligados à Aplicação NFE por "Filas de Msgs", uma fila de ida (Serviços Assíncronos → fila → Aplicação NFE) e outra de volta (Aplicação NFE → fila → Serviços Assíncronos)
>   - Aplicação NFE, ligada por seta dupla à base de dados `NFEs`

Contribuinte Secretaria de Fazenda Estadual

Web Services Transações

HTTPS

Serviços Síncronos

Client NFe ( ERP ou software específico )

Fluxo de Comunicação

Aplicação NFE

Serviços Assíncronos

Notas Fiscais

Filas de Msgs

Aplicativo de Faturamento ( ERP ou software específico )

NFEs

3.2 Padrões Técnicos

3.2.1 Padrão de Documento XML

a) Padrão de Codificação

A especificação do documento XML adotada é a recomendação W3C para XML 1.0, disponível em www.w3.org/TR/REC-xml e a codificação dos caracteres será em UTF-8, assim todos os documentos XML serão iniciados com a seguinte declaração: &lt;?xml version="1.0" encoding="UTF-8"?&gt; OBS: Lembrando que cada arquivo XML somente poderá ter uma única declaração &lt;?xml version="1.0" encoding="UTF-8"?&gt;. Nas situações em que um documento XML pode conter outros documentos XML, como ocorre com o documento XML de lote de envio de NF-e, deve-se tomar o cuidado para que exista uma única declaração no início do lote.

b) Declaração namespace

A declaração de namespace da NF-e deverá ser realizada no elemento raiz de cada documento XML como segue: &lt;NFe xmlns=”http://www.portalfiscal.inf.br/nfe” &gt; (exemplo para o XML da NF-e) Não é permitida a utilização de prefixos de namespace. Essa restrição visa otimizar o tamanho do arquivo XML. Assim, ao invés da declaração: &lt;nf:NFe xmlns:nf=”http://www.portalfiscal.inf.br/nfe” &gt; (exemplo para o XML da NF-e e com prefixo nf) deverá ser adotado a declaração: &lt;NFe xmlns =”http://www.portalfiscal.inf.br/nfe” &gt;

Pág. 13 / 232


<!-- página 14 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A declaração do namespace da assinatura digital deverá ser realizada na própria tag &lt;Signature&gt;, conforme exemplo abaixo. Cada documento XML deverá ter o seu namespace individual em seu elemento raiz. No caso específico do lote de envio da NF-e, cada NF-e deverá ter declarado o seu namespace individual. Segue abaixo um exemplo: &lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;enviNFe xmlns="http://www.portalfiscal.inf.br/nfe" versao="1.01"&gt; &lt;idLote&gt;200602220000001&lt;/idLote&gt; &lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe"&gt; &lt;infNFe Id="NFe31060243816719000108550000000010001234567890" versao="1.01"&gt; ... &lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#"&gt; …

&lt;/NFe&gt; &lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe"&gt; &lt;infNFe Id="NFe31060243816719000108550000000010011234567900" versao="1.01"&gt; ... &lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#"&gt; …

&lt;/NFe&gt; &lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe"&gt; &lt;infNFe Id="NFe31060243816719000108550000000010021234567916" versao="1.01"&gt; ... &lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#"&gt; …

&lt;/NFe&gt; &lt;/enviNFe&gt;

c) Otimização na montagem do arquivo Na geração do arquivo XML da NF-e, excetuados os campos identificados como obrigatórios no modelo, não deverá ser incluída a TAG de campo com conteúdo zero (para campos tipo numérico) ou vazio (para campos tipo caractere). A regra constante do parágrafo anterior deverá estender-se para os campos onde não há indicação de obrigatoriedade e que, no entanto, seu preenchimento torna-se obrigatório por estar condicionado à legislação específica ou ao negócio do contribuinte. Neste caso, deverá constar a TAG com o valor correspondente e, para os demais campos, deverão ser eliminadas as TAG. (exemplo 1: campo R01 – indAdic. Será preenchido se a legislação específica o exigir) (exemplo 2: SubGrupo de Informações de Transportadora. Será preenchido somente se o negócio do contribuinte for transporte.) Para reduzir o tamanho final do arquivo XML da NF-e alguns cuidados de programação deverão ser assumidos:

• não incluir "zeros não significativos" para campos numéricos; • não incluir "espaços" no início ou no final de campos numéricos e alfanuméricos; • não incluir comentários no arquivo XML;

Pág. 14 / 232


<!-- página 15 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• não incluir anotação e documentação no arquivo XML (TAG annotation e TAG documentation); • não incluir caracteres de formatação no arquivo XML ("line-feed", "carriage return", "tab", caractere de "espaço" entre as TAGs).

d) Validação de Schema Para garantir minimamente a integridade das informações prestadas e a correta formação dos arquivos XML, o contribuinte deverá submeter o arquivo da NF-e e as demais mensagens XML para validação pelo Schema do XML (XSD – XML Schema Definition), disponibilizado pela Secretaria de Fazenda Estadual antes de seu envio.

3.2.2 Padrão de Comunicação A comunicação será baseada em Web Services disponibilizados pelo Sistema de Recepção de Nota Fiscal eletrônica. O meio físico de comunicação utilizado será a Internet, com o uso do protocolo SSL versão 3.0, com autenticação mútua, que além de garantir um duto de comunicação seguro na Internet, permite a identificação do servidor e do cliente através de certificados digitais, eliminando a necessidade de identificação do usuário através de nome ou código de usuário e senha. O modelo de comunicação segue o padrão de Web Services definido pelo WS-I Basic Profile. A troca de mensagens entre os Web Services do ambiente do Sistema de Recepção da NF- e e o aplicativo da empresa será realizada no padrão SOAP versão 1.2, com troca de mensagens XML no padrão Style/Enconding: Document/Literal. A chamada de diferentes Web Services é realizada com o envio de uma mensagem XML através do parâmetro nfeDadosMsg. A versão do leiaute da mensagem XML contida no parâmetro nfeDadosMsg será informada no elemento versaoDados do tipo string localizado no elemento nfeCabecMsg do SOAP Header. Exemplo de uma mensagem requisição padrão SOAP:

&lt;?xml version="1.0" encoding="utf-8"?&gt; &lt;soap12:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap12="http://www.w3.org/2003/05/soap-envelope"&gt; &lt;soap12:Header&gt; &lt;nfeCabecMsg xmlns="http://www.portalfiscal.inf.br/sce/wsdl/NfeRecepcao2"&gt; &lt;versaoDados&gt;string&lt;/versaoDados&gt; &lt;/nfeCabecMsg&gt; &lt;/soap12:Header&gt; &lt;soap12:Body&gt; &lt;nfeRecepcao xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/NfeRecepcao2"&gt; &lt;nfeDadosMsg&gt;xml&lt;/nfeDadosMsg&gt; &lt;/nfeRecepcao&gt;

&lt;/soap12:Body&gt; &lt;/soap12:Envelope&gt;

Pág. 15 / 232


<!-- página 16 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Exemplo de uma mensagem de retorno padrão SOAP:

&lt;?xml version="1.0" encoding="utf-8"?&gt;

&lt;soap12:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap12="http://www.w3.org/2003/05/soap-envelope"&gt; &lt;soap12:Header&gt; &lt;nfeCabecMsg xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/NfeRecepcao2"&gt; &lt;versaoDados&gt;string&lt;/versaoDados&gt; &lt;/nfeCabecMsg&gt; &lt;/soap12:Header&gt; &lt;soap12:Body&gt; &lt;nfeRecepcaoResponse xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/NfeRecepcao2"&gt; &lt;nfeRecepcaoResult&gt;xml&lt;/nfeRecepcaoResult&gt; &lt;/nfeRecepcaoResponse&gt; &lt;/soap12:Body&gt; &lt;/soap12:Envelope&gt;

3.2.3 Padrão de Certificado Digital O certificado digital utilizado no Projeto Nota Fiscal eletrônica será emitido por Autoridade Certificadora credenciada pela Infraestrutura de Chaves Públicas Brasileira – ICP-Brasil, tipo A1 ou A3, devendo conter o CNPJ da pessoa jurídica titular do certificado digital no campo otherName OID =2.16.76.1.3.3. Os certificados digitais serão exigidos em 2 (dois) momentos distintos para o projeto:

a) Assinatura de Mensagens: O certificado digital utilizado para essa função deverá

conter o CNPJ de um dos estabelecimentos da empresa emissora da NF-e. Por mensagens, entenda-se: o Pedido de Autorização de Uso (Arquivo NF-e), o Pedido de Cancelamento de NF-e, o Pedido de Inutilização de Numeração de NF-e e demais arquivos XML que necessitem de assinatura. O certificado digital deverá ter o “uso da chave” previsto para a função de assinatura digital, respeitando a Política do Certificado. b) Transmissão (durante a transmissão das mensagens entre o servidor do

contribuinte e o Portal da Secretaria de Fazenda Estadual): O certificado digital utilizado para identificação do aplicativo do contribuinte deverá conter o CNPJ do responsável pela transmissão das mensagens, que não será necessariamente o CNPJ da empresa emissora da NF-e, devendo ter a extensão Extended Key Usage com permissão de "Autenticação Cliente".

3.2.4 Padrão de Assinatura Digital As mensagens enviadas ao Portal da Secretaria de Fazenda Estadual são documentos eletrônicos elaborados no padrão XML e devem ser assinados digitalmente com um certificado digital que contenha o CNPJ de um dos estabelecimentos da empresa emissora da NF-e objeto do pedido. Os elementos abaixo estão presentes dentro do Certificado do contribuinte tornando desnecessária a sua representação individualizada no arquivo XML. Portanto, o arquivo XML não deve conter os elementos:

&lt;X509SubjectName&gt;

Pág. 16 / 232


<!-- página 17 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

&lt;X509IssuerSerial&gt; &lt;X509IssuerName&gt; &lt;X509SerialNumber&gt; &lt;X509SKI&gt; Deve-se evitar o uso das TAG abaixo, pois as informações serão obtidas a partir do Certificado do emitente:

&lt;KeyValue&gt; &lt;RSAKeyValue&gt; &lt;Modulus&gt; &lt;Exponent&gt; O Projeto NF-e utiliza um subconjunto do padrão de assinatura XML definido pelo http://www.w3.org/TR/xmldsig-core/, que tem o seguinte leiaute: Schema XML: xmldsig-core-schema_v1.01.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XS01 | Signature | Raiz | - | - | - | - |  |  |
| XS02 | SignedInfo | G | XS01 | - | 1-1 |  |  | Grupo da Informação da assinatura |
| XS03 | CanonicalizationM | G | XS02 | - | 1-1 |  |  | Grupo do Método de Canonicalização |
|  | ethod |  |  |  |  |  |  |  |
| XS04 | Algorithm | A | XS03 | C | 1-1 |  |  | Atributo Algorithm de CanonicalizationMethod: |
|  |  |  |  |  |  |  |  | http://www.w3.org/TR/2001/REC-xml-c14n- |
|  |  |  |  |  |  |  |  | 20010315 |
| XS05 | SignatureMethod | G | XS02 | - | 1-1 |  |  | Grupo do Método de Assinatura |
| XS06 | Algorithm | A | XS05 | C | 1-1 |  |  | Atributo Algorithm de SignatureMethod: |
|  |  |  |  |  |  |  |  | http://www.w3.org/2000/09/xmldsig#rsa-sha1 |
| XS07 | Reference | G | XS02 | - | 1-1 |  |  | Grupo Reference |
| XS08 | URI | A | XS07 | C | 1-1 |  |  | Atributo URI da tag Reference |
| XS10 | Transforms | G | XS07 | - | 1-1 |  |  | Grupo do algorithm de Transform |
| XS11 | unique_Transf_Alg | RC | XS10 | - | 1-1 |  |  | Regra para o atributo Algorithm do Transform |
|  |  |  |  |  |  |  |  | ser único. |
| XS12 | Transform | G | XS10 | - | 2-2 |  |  | Grupo de Transform |
| XS13 | Algorithm | A | XS12 | C | 1-1 |  |  | Atributos válidos Algorithm do Transform: |
|  |  |  |  |  |  |  |  | http://www.w3.org/TR/2001/REC-xml-c14n- |
|  |  |  |  |  |  |  |  | 20010315 |
|  |  |  |  |  |  |  |  | http://www.w3.org/2000/09/xmldsig#enveloped- |
|  |  |  |  |  |  |  |  | signature |
| XS14 | XPath | E | XS12 | C | 0-N |  |  | XPath |
| XS15 | DigestMethod | G | XS07 | - | 1-1 |  |  | Grupo do Método de DigestMethod |
| XS16 | Algorithm | A | XS15 | C | 1-1 |  |  | Atributo Algorithm de DigestMethod: |
|  |  |  |  |  |  |  |  | http://www.w3.org/2000/09/xmldsig#sha1 |
| XS17 | DigestValue | E | XS07 | C | 1 |  |  | Digest Value (Hash SHA-1 – Base64) |
| XS18 | SignatureValue | G | XS01 | - | 1-1 |  |  | Grupo do Signature Value |
| XS19 | KeyInfo | G | XS01 | - | 1-1 |  |  | Grupo do KeyInfo |
| XS20 | X509Data | G | XS19 | - | 1-1 |  |  | Grupo X509 |
| XS21 | X509Certificate | E | XS20 | C | 1-1 |  |  | Certificado Digital x509 em Base64 |

A assinatura do Contribuinte na NF-e será feita na TAG &lt;infNFe&gt; identificada pelo atributo Id, cujo conteúdo deverá ser um identificador único (chave de acesso) precedido do literal ‘NFe’ para cada NF-e conforme leiaute descrito no Anexo I. O identificador único precedido do literal ‘#NFe’ deverá ser informado no atributo URI da TAG &lt;Reference&gt;. Para as demais

Pág. 17 / 232


<!-- página 18 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

mensagens a serem assinadas, o processo é o mesmo mantendo sempre um identificador único para o atributo Id na TAG a ser assinada. Segue abaixo um exemplo: &lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe" &gt; &lt;infNFe Id="NFe31060243816719000108550000000010001234567897" versao="1.01"&gt; ... &lt;/infNFe&gt; &lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#"&gt; &lt;SignedInfo&gt; &lt;CanonicalizationMethod Algorithm="http://www.w3.org/TR/2001/REC-xml-c14n-20010315"/&gt; &lt;SignatureMethod Algorithm="http://www.w3.org/2000/09/xmldsig#rsa-sha1" /&gt; &lt;Reference URI="#NFe31060243816719000108550000000010001234567897"&gt; &lt;Transforms&gt; &lt;Transform Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-signature"/&gt; &lt;Transform Algorithm="http://www.w3.org/TR/2001/REC-xml-c14n-20010315"/&gt; &lt;/Transforms&gt; &lt;DigestMethod Algorithm="http://www.w3.org/2000/09/xmldsig#sha1"/&gt; &lt;DigestValue&gt;vFL68WETQ+mvj1aJAMDx+oVi928=&lt;/DigestValue&gt; &lt;/Reference&gt; &lt;/SignedInfo&gt; &lt;SignatureValue&gt;IhXNhbdL1F9UGb2ydVc5v/gTB/y6r0KIFaf5evUi1i ...&lt;/SignatureValue&gt; &lt;KeyInfo&gt; &lt;X509Data&gt; &lt;X509Certificate&gt;MIIFazCCBFOgAwIBAgIQaHEfNaxSeOEvZGlVDANB ... &lt;/X509Certificate&gt; &lt;/X509Data&gt; &lt;/KeyInfo&gt; &lt;/Signature&gt; &lt;/NFe&gt; Para o processo de assinatura, o contribuinte não deve fornecer a Lista de Certificados Revogados, já que a mesma será montada e validada por cada Portal da Secretaria de Fazenda Estadual no momento da conferência da assinatura digital. A assinatura digital do documento eletrônico deverá atender aos seguintes padrões adotados:

a) Padrão de assinatura: “XML Digital Signature”, utilizando o formato “Enveloped”

(http://www.w3.org/TR/xmldsig-core/); b) Certificado digital: Emitido por AC credenciada no ICP-Brasil (http://www.w3.org/2000/09/xmldsig#X509Data); c) Cadeia de Certificação: EndCertOnly (Incluir na assinatura apenas o certificado do

usuário final); d) Tipo do certificado: A1 ou A3; e) Tamanho da Chave Criptográfica: Compatível com os certificados A1 e A3 (1024

bits); f) Função criptográfica assimétrica: RSA (http://www.w3.org/2000/09/xmldsig#rsa-

sha1); g) Função de “message digest”: SHA-1 (http://www.w3.org/2000/09/xmldsig#sha1); h) Codificação: Base64 (http://www.w3.org/2000/09/xmldsig#base64); i) Transformações exigidas: Útil para realizar a canonicalização do XML enviado para

realizar a validação correta da Assinatura Digital. São elas:

(1) Enveloped (http://www.w3.org/2000/09/xmldsig#enveloped-signature) (2) C14N (http://www.w3.org/TR/2001/REC-xml-c14n-20010315)

3.2.5 Validação de Assinatura Digital pela Secretaria de Fazenda Estadual Para a validação da assinatura digital, seguem as regras que serão adotadas pelas Secretarias de Fazenda Estaduais:

Pág. 18 / 232


<!-- página 19 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

(1) Extrair a chave pública do certificado; (2) Verificar o prazo de validade do certificado utilizado; (3) Montar e validar a cadeia de confiança dos certificados validando também a LCR

(Lista de Certificados Revogados) de cada certificado da cadeia; (4) Validar o uso da chave utilizada (Assinatura Digital) de tal forma a aceitar

certificados somente do tipo A (não serão aceitos certificados do tipo S); (5) Garantir que o certificado utilizado é de um usuário final e não de uma Autoridade

Certificadora; (6) Adotar as regras definidas pelo RFC 3280 para as LCR e cadeia de confiança; (7) Validar a integridade de todas as LCR utilizadas pelo sistema; (8) Prazo de validade de cada LCR utilizada (verificar data inicial e final). A forma de conferência da LCR fica a critério de cada Secretaria de Fazenda Estadual, podendo ser feita de 2 (duas) maneiras: On-line ou Download periódico. As assinaturas digitais das mensagens serão verificadas considerando a lista de certificados revogados disponível no momento da conferência da assinatura.

3.2.6 Resumo dos Padrões Técnicos A tabela a seguir resume os principais padrões de tecnologia utilizados:

|  | Característica |  |  | Descrição |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Web Services |  |  | Padrão definido pelo WS-I Basic Profile 1.1 (http://www.ws-i.org/Profiles/BasicProfile-1.1-2004-08- 24.html). |  |  |  |
| Meio lógico de comunicação |  |  | Web Services, disponibilizados pelo Portal da Secretaria de Fazenda Estadual. |  |  |  |
| Meio físico de comunicação |  |  | Internet |  |  |  |
| Protocolo Internet |  |  | SSL versão 3.0, com autenticação mútua através de certificados digitais. |  |  |  |
| Padrão de troca de mensagens |  |  | SOAP versão 1.2. |  |  |  |
| Padrão da mensagem |  |  | XML no padrão Style/Encoding: Document/Literal. |  |  |  |
| Padrão de certificado digital |  |  | X.509 versão 3, emitido por Autoridade Certificadora credenciada pela Infra-estrutura de Chaves Públicas Brasileira – ICP-Brasil, do tipo A1 ou A3, devendo conter o CNPJ do proprietário do certificado digital. Para transmissão, utilizar o certificado digital do responsável pela transmissão. |  |  |  |
| Padrão de assinatura digital |  |  | XML Digital Signature, Enveloped, com certificado digital X.509 versão 3, com chave privada de 1024 bits, com padrões de criptografia assimétrica RSA, algoritmo message digest SHA-1 e utilização das transformações Enveloped e C14N. |  |  |  |
| Validação de assinatura digital |  |  | Será validada além da integridade e autoria, a cadeia de confiança com a validação das LCR. |  |  |  |
| Padrões de preenchimento XML |  |  | • Campos não obrigatórios do Schema que não possuam conteúdo terão suas tags suprimidas no arquivo XML. • Máscara de números decimais e datas estão definidas no Schema XML. • Nos campos numéricos inteiro, não incluir a vírgula ou ponto decimal. |  |  |  |

Pág. 19 / 232


<!-- página 20 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  | • Nos campos numéricos com casas decimais, utilizar o “ponto decimal” na separação da parte inteira. |
| --- | --- |

3.3 Modelo Operacional A forma de processamento das solicitações de serviços no projeto Nota Fiscal Eletrônica pode ser síncrona, caso o atendimento da solicitação de serviço seja realizada na mesma conexão, ou assíncrona, quando o processamento do serviço solicitado não é atendido na mesma conexão, nesta situação torna-se necessária a realização de mais uma conexão para a obtenção do resultado do processamento. As solicitações de serviços que exigem processamento intenso serão executadas de forma assíncrona e as demais solicitações de serviços de forma síncrona. Assim, os serviços da NF-e serão implementados da seguinte forma:

|  | Serviço |  |  | Implementação |  |
| --- | --- | --- | --- | --- | --- |
| Recepção de NF-e |  |  | Assíncrona |  |  |
| Cancelamento de NF-e |  |  | Síncrona |  |  |
| Inutilização de Numeração de NF-e |  |  | Síncrona |  |  |
| Consulta da situação atual da NF-e |  |  | Síncrona |  |  |
| Consulta do status do serviço |  |  | Síncrona |  |  |
| Consulta cadastro |  |  | Síncrona |  |  |

3.3.1 Serviços Síncronos As solicitações de serviços de implementação síncrona são processadas imediatamente e o resultado do processamento é obtido em uma única conexão. Abaixo, o fluxo simplificado de funcionamento:

Serviço de Implementação síncrona

<!-- figura f5ea3f2a98c7 -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Fluxo: Serviço de Implementação síncrona
>
> Participantes: **Contribuinte** (Aplicativo Cliente) e **Secretaria de Fazenda Estadual** (Web Service e Processamento de Serviços).
>
> 1. Aplicativo Cliente → Web Service: (1) Solicitação de serviço
> 2. Web Service → Processamento de Serviços: (2) Solicitação de serviço
> 3. Processamento de Serviços → Web Service: (3) Resultado
> 4. Web Service → Aplicativo Cliente: (4) Resultado

| Contribuinte |  |  |  |
| --- | --- | --- | --- |
|  | Web Service Processamento de Serviços (2) Solicitação de serviço (3) Resultado | Secretaria de Fazenda Estadual |  |

| Aplicativo Cliente | (1) | Solicitação de serviço |  |
| --- | --- | --- | --- |
|  |  | (4) Resultado |  |

Etapas do processo ideal:

(1) O aplicativo do contribuinte inicia a conexão enviando uma mensagem de solicitação

de serviço para o Web Service; (2) O Web Service recebe a mensagem de solicitação de serviço e encaminha ao

aplicativo da NF-e que irá processar o serviço solicitado; (3) O aplicativo da NF-e recebe a mensagem de solicitação de serviço e realiza o

processamento, devolvendo uma mensagem de resultado do processamento ao Web Service; (4) O Web Service recebe a mensagem de resultado do processamento e o encaminha

ao aplicativo do contribuinte;

Pág. 20 / 232


<!-- página 21 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

(5) O aplicativo do contribuinte recebe a mensagem de resultado do processamento e,

caso não exista outra mensagem, encerra a conexão.

3.3.2 Serviços Assíncronos As solicitações de serviços de implementação assíncrona são processadas de forma distribuída por vários processos e o resultado do processamento somente é obtido na segunda conexão. Abaixo, o fluxo simplificado de funcionamento:

Serviço de Implementação assíncrona

<!-- figura 864f7d5e95a9 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Fluxo: serviço de implementação assíncrona
>
> Participantes: **Contribuinte** e **Secretaria de Fazenda Estadual**.
>
> 1. Contribuinte (Envio de Solicitação de Serviços) → SEFAZ (Web Service "Recebe Solicitação de Serviços"): (1) Solicitação de serviço.
> 2. Web Service → Fila de serviços solicitados: (2) Solicitação de serviço.
> 3. Web Service → Contribuinte: (3) Recibo.
> 4. (4) Envio de Solicitação → Fila de recibos (no contribuinte).
> 5. (5) Fila de serviços solicitados → Processamento de Serviços.
> 6. (6) Processamento de Serviços → Fila de serviços processados.
> 7. (7) Fila de recibos → Consulta Recibo.
> 8. Consulta Recibo → Web Service "Consulta recibo": (8) Consulta recibo.
> 9. Fila de serviços processados → Web Service "Consulta recibo": (9) Resultado processamento.
> 10. Web Service → Contribuinte: (10) Resultado processamento.

Contribuinte Secretaria de Fazenda Estadual

Web Service

Fila de serviços solicitados

Envio de Solicitação de Serviços

| (1) |  | Solicitação de serviço |  |
| --- | --- | --- | --- |
|  |  | (3) Recibo |  |
|  |  | (8) Consulta recibo |  |
|  |  | (10) Resultado processamento |  |

(2) Solicitação de serviço

Recebe Solicitação

de Serviços

(4)

(5)

Fila de recibos

Processamento

de Serviços

(6)

(7)

Fila de serviços processados

Web Service

Consulta

(9) Resultado processamento

Recibo

Consulta recibo

Etapas do processo ideal:

(1) O aplicativo do contribuinte inicia a conexão enviando uma mensagem de solicitação de serviço para o Web Service de recepção de solicitação de serviços; (2) O Web Service de recepção de solicitação de serviços recebe a mensagem de solicitação de serviço e a coloca na fila de serviços solicitados, acrescentando o CNPJ do transmissor obtido do certificado digital do transmissor; (3) O Web Service de recepção de solicitação de serviço retorna o recibo da solicitação de serviço e a data e hora de recebimento da mensagem no Web service; (4) O aplicativo do contribuinte recebe o recibo e o coloca na fila de recibos de serviços solicitados e ainda não processados e, caso não exista outra mensagem, encerra a conexão; (5) Na Secretaria de Fazenda Estadual a solicitação de serviços é retirada da fila de serviços solicitados pelo aplicativo da NF-e;

Pág. 21 / 232


<!-- página 22 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

(6) O serviço solicitado é processado pelo aplicativo da NF-e e o resultado do processamento é colocado na fila de serviços processados; (7) O aplicativo do contribuinte retira um recibo da fila de recibos de serviços solicitados; (8) O aplicativo do contribuinte envia uma consulta de recibo, iniciando uma conexão com o Web Service “Consulta Recibo (NFeRetRecepcao)”; (9) O Web Service “Consulta Recibo” recebe a mensagem de consulta recibo e localiza o resultado de processamento da solicitação de serviço; (10) O Web Service “Consulta Recibo (NFeRetRecepcao)” devolve o resultado do

processamento ao aplicativo contribuinte; (11) O aplicativo do contribuinte recebe a mensagem de resultado do processamento e,

caso não exista outra mensagem, encerra a conexão.

3.3.3 Filas e Mensagens As filas de mensagens de solicitação de serviços são necessárias para a implementação do processamento assíncrono das solicitações de serviços. As mensagens de solicitações de serviços no processamento assíncrono são armazenadas em uma fila de entrada. Para ilustrar como as filas armazenam as informações, observe o diagrama a seguir:

Estrutura de um item da fila:

|  | Área de controle Área de mensagem |
| --- | --- |

| CNPJ do Transmissor | Número do Recibo | data e hora recebimento | XML de Cabeçalho | XML de Dados |
| --- | --- | --- | --- | --- |

A estrutura de um item é composta pela área de controle (identificador) e pela área de detalhe. As seguintes informações são adotadas como atributos de controle:

• CNPJ do transmissor: CNPJ da empresa que enviou a mensagem que não necessita estar vinculado ao CNPJ do estabelecimento emissor da NF-e. Somente o transmissor da mensagem terá acesso ao resultado do processamento das mensagens de solicitação de serviços; • Recibo de entrega: Número seqüencial único atribuído para a mensagem pela Secretaria de Fazenda Estadual. Este atributo identifica a mensagem de solicitação de serviços na fila de mensagem; • Data e hora de recebimento da mensagem: Data e hora local do instante de recebimento da mensagem atribuída pela Secretaria de Fazenda Estadual. Este atributo é importante como parâmetro de desempenho do sistema, eliminação de mensagens, adoção do regime de contingência, etc. O tempo médio de resposta é calculado com base neste atributo. A área de mensagem contém uma área de cabeçalho e a área de dados em formato XML. Para processar as mensagens de solicitações de serviços, a aplicação da NF-e irá retirar a mensagem da fila de entrada de acordo com a ordem de chegada, devendo armazenar o resultado do processamento da solicitação de serviço em uma fila de saída.

Pág. 22 / 232


<!-- página 23 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A fila de saída terá a mesma estrutura da fila de entrada, a única diferença será no conteúdo do detalhe da mensagem que contém o resultado do processamento da solicitação de serviço em formato XML. O tempo médio de resposta que mede a performance do serviço de processamento dos lotes é calculado com base no tempo decorrido entre o momento de recebimento da mensagem e o momento de armazenamento do resultado do processamento da solicitação de serviço na fila de saída. Nota: O termo fila é utilizado apenas para designar um repositório de recibos emitidos. A implementação da fila poderá ser feita através de Banco de Dados ou qualquer outra forma, sendo transparente ao contribuinte que realizará a consulta do processamento efetuado (processos assíncronos).

3.4 Padrão de Mensagens dos Web Services As chamadas dos Web Services disponibilizados pelos Web Service da NF-e e os respectivos resultados do processamento são realizadas através das mensagens com o seguinte padrão:

Padrão de Mensagem de chamada/retorno de Web Service

| versaoDados |  | Estrutura XML definida na documentação do Web Service |
| --- | --- | --- |

Elemento nfeCabecMsg (SOAP Header) Área de dados (SOAP Body)

• versaoDados - versão do leiaute da estrutura XML informado na área de dados. • Área de Dados – estrutura XML variável definida na documentação do Web Service acessado.

3.4.1 Informação de Controle e Área de Dados das Mensagens A identificação da versão da mensagem XML submetida ao Web Service será realizada através do campo versaoDados informado no elemento nfeCabecMsg do SOAP Header:

&lt;soap12:Header&gt; &lt;nfeCabecMsg xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/NFeRecepcao"&gt; &lt;versaoDados&gt;string&lt;/versaoDados&gt; &lt;cUF&gt;string&lt;cUF&gt; &lt;/nfeCabecMsg&gt; &lt;/soap12:Header&gt;

A informação armazenada na área de dados é um documento XML que deve atender o leiaute definido na documentação do Web Service acessado: &lt;soap12:Body&gt; &lt;nfeRecepcaoResponse xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/NFeRecepcao"&gt; &lt;nfeRetornoMsg&gt;xml&lt;/nfeRetornoMsg&gt; &lt;/nfeRecepcaoResponse&gt;

Pág. 23 / 232


<!-- página 24 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

3.4.2 Validação da Estrutura XML das Mensagens dos Web Services As informações são enviadas ou recebidas dos Web Services através de mensagens no padrão XML definido na documentação de cada Web Service. As alterações de leiaute e da estrutura de dados XML realizadas nas mensagens são controladas através da atribuição de um número de versão para a mensagem. Um Schema XML é uma linguagem que define o conteúdo do documento XML, descrevendo os seus elementos e a sua organização, além de estabelecer regras de preenchimento de conteúdo e de obrigatoriedade de cada elemento ou grupo de informação. A validação da estrutura XML da mensagem é realizada por um analisador sintático (parser) que verifica se a mensagem atende as definições e regras de seu Schema XML. Qualquer divergência da estrutura XML da mensagem em relação ao seu Schema XML, provoca um erro de validação do Schema XML. A primeira condição para que a mensagem seja validada com sucesso é que ela seja submetida ao Schema XML correto. Assim, os aplicativos do contribuinte devem estar preparados para gerar as mensagens no leiaute em vigor, devendo ainda informar a versão do leiaute da estrutura XML da mensagem no campo versaoDados da área de cabeçalho da mensagem.

3.4.3 Schemas XML das Mensagens dos Web Services Toda mudança de leiaute das mensagens dos Web Services implica na atualização do seu respectivo Schema XML. A identificação da versão dos Schemas será realizada com o acréscimo do número da versão no nome do arquivo precedida do literal ‘_v’, como segue: enviNFe_v1.03.xsd (Schema XML de Envio de NFe, versão 1.03); retCancNFe_v1.10.xsd (Schema XML do Retorno de Cancelamento de NFe, versão 1.10); leiauteNFe_v10.15.xsd (Schema XML dos tipos básicos da NFe, versão 10.15). A maioria dos Schemas XML da NF-e utilizam as definições de tipos básicos ou tipos complexos que estão definidos em outros Schemas XML (ex.: tiposBasico_v1.00.xsd, etc.), nestes casos, a modificação de versão do Schema básico será repercutida no Schema principal. Por exemplo, o tipo numérico de 15 posições com 2 decimais é definido no Schema tiposBasico_v1.00.xsd, caso ocorra alguma modificação na definição deste tipo, todos os Schemas que utilizam este tipo básico devem ter a sua versão atualizada e as declarações “import” ou “include” devem ser atualizadas com o nome do Schema básico atualizado.

|  | Exemplo de Schema XML |  |
| --- | --- | --- |
| &lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;xs:schema xmlns:ds="http://www.w3.org/2000/09/xmldsig#" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns="http://www.portalfiscal.inf.br/nfe" targetNamespace="http://www.portalfiscal.inf.br/nfe" elementFormDefault="qualified" attributeFormDefault="unqualified"&gt; &lt;xs:import namespace="http://www.w3.org/2000/09/xmldsig#" schemaLocation="xmldsig-core- |  |  |

Pág. 24 / 232


<!-- página 25 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

schema_v1.01.xsd"/&gt; &lt;xs:include schemaLocation="tiposBasico_v1.00.xsd"/&gt; &lt;xs:element name="NFe"&gt; &lt;xs:annotation&gt; &lt;xs:documentation&gt;Nota Fiscal Eletrônica&lt;/xs:documentation&gt; &lt;/xs:annotation&gt; As modificações de leiaute das mensagens dos Web Services podem ser causadas por necessidades técnicas ou em razão da modificação de alguma legislação. As modificações decorrentes de alteração da legislação deverão ser implementadas nos prazos previstos no ato normativo que introduziu a alteração. As modificações de ordem técnica serão divulgadas pela Coordenação Técnica do ENCAT e poderão ocorrer sempre que se fizerem necessárias.

3.5 Versão dos Schemas

3.5.1 Liberação das Versões dos Schemas para o Projeto da NF Eletrônica Os schemas válidos para o Projeto da Nota Fiscal Eletrônica serão disponibilizados no sitio nacional do Projeto (www.nfe.fazenda.gov.br), e serão liberados após autorização da equipe de Gestão do Projeto formada pelos Líderes dos Projetos nos Estados e representante das Empresas. A cada nova liberação será disponibilizado um arquivo compactado contendo o conjunto de schemas a serem utilizados pelas empresas para a geração dos arquivos XML. Este arquivo será denominado “Pacote de Liberação” e será numerado seqüencialmente. Os pacotes de liberação serão identificados pelas letras “PL”, seguida do número do pacote. Exemplificando: O pacote PL_001.zip representa o “Pacote de Liberação” nº 1 de schemas da Nota Fiscal Eletrônica. Os schemas válidos estão contidos no pacote de liberação e são identificados pelo seu nome, seguido da versão do respectivo schema. Assim, para o schema de “Envio de Lotes de Nota Fiscal Eletrônica”, corresponderá um arquivo com a extensão .XSD, que terá o nome de “enviNFe_v9.99.xsd”, onde v9.99, corresponde a versão do respectivo schema. Para identificar quais os schemas que sofreram alteração em um determinado pacote liberado, deve-se comparar o número da versão do schema deste pacote com o do pacote anterior. Exemplificando:

| PACOTE | PL_001.ZIP | PL_002.ZIP |
| --- | --- | --- |
| DATA LIBERAÇÃO | 01/04/2006 | 01/06/2006 |
| SCHEMAS | enviNFe_v1.00.xsd | enviNFe_v1.30.xsd |
|  | inutNFe_v1.00.xsd | inutNFe_v1.00.xsd |
|  | cancNFe_v1.00.xsd | cancNFe_v1.00.xsd |
|  | tiposBasico_v1.00.xsd | tiposBasico_v1.01.xsd |

Para as atualizações de versões que decorrem de correção de regra de validação, modificação da obrigatoriedade de campo, etc., que não modificam a estrutura do Schema através da inclusão ou exclusão de campos, serão liberados novos pacotes de liberação

Pág. 25 / 232


<!-- página 26 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

sem a atualização do número do pacote. Nestas situações os pacotes mais recentes serão identificados com o acréscimo de letras minúscula do alfabeto, como por exemplo: PL_002a.ZIP, indicando que se trata da primeira versão corrigida do PL_002.ZIP

3.5.2 Controle de Versão O controle de versão de cada um dos schemas válidos para o Projeto Nota Fiscal Eletrônica compreende uma definição nacional sobre:

• qual a versão vigente (versão mais atualizada); • quais são as versões anteriores ainda suportadas por todas as SEFAZ. Este controle de versões permite a adaptação dos sistemas de informática das empresas participantes do Projeto em diferentes datas. Ou seja, algumas empresas poderão estar com uma versão de leiaute mais atualizada, enquanto outras empresas poderão ainda estar operando com mensagens em um leiaute anterior. Não existem mudanças freqüentes de leiaute de mensagens e as empresas dispõem de um prazo razoável para implementar as mudanças necessárias, conforme acordo operacional estabelecido. Mensagens recebidas com uma versão de leiaute não suportada serão rejeitadas com uma mensagem de erro específica na versão do leiaute de resposta mais antiga em uso.

3.6 SEFAZ VIRTUAL As Secretarias da Fazenda Estadual podem optar por não desenvolver sistemas próprios de autorização da emissão da Nota Fiscal Eletrônica para os Contribuintes da sua jurisdição. Neste caso, os serviços da autorização de emissão da NF-e serão supridos por uma SEFAZ VIRTUAL, através de um Protocolo de cooperação assinado entre as SEFAZ e/ou entre a SEFAZ e a RFB. Os serviços da SEFAZ VIRTUAL compreendem os Web Services descritos no Modelo Conceitual da Arquitetura de Comunicação, conforme consta no item 3.1 deste Manual. Atualmente estão previstas as operações das SEFAZ VIRTUAL de:

• SEFAZ VIRTUAL – RS; • SEFAZ VIRTUAL – RFB. Em qualquer um dos casos, a responsabilidade sobre o credenciamento e sobre a autorização para o contribuinte usar os serviços de uma determinada SEFAZ VIRTUAL, é da SEFAZ de circunscrição do contribuinte. Para os sistemas das Empresas, deve ser totalmente transparente se os serviços estão sendo disponibilizados pela SEFAZ VIRTUAL ou por um sistema de autorização da própria SEFAZ de circunscrição do contribuinte. A única mudança visível é no endereço dos Web Services onde ficam disponibilizados os serviços.

Pág. 26 / 232


<!-- página 27 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4. Web Services Os Web Services disponibilizam os serviços que serão utilizados pelos aplicativos dos contribuintes. O mecanismo de utilização dos Web Services segue as seguintes premissas:

a) É disponibilizado um Web Service por serviço, existindo um método para cada tipo de serviço; b) Para os serviços assíncronos, o método de envio retorna uma mensagem de confirmação de recebimento da solicitação de serviço com o recibo e a data e hora local de recebimento da solicitação ou retorna uma mensagem de erro. As Secretarias de Fazenda Estaduais se comprometem a processar os lotes de notas fiscais recebidas em até 3 minutos em no mínimo 95% do total do volume recebido no período de 24 horas. Este indicador de performance será constantemente avaliado e aperfeiçoado pelo Comitê Gestor e os contribuintes emissores de NF-e. A qualquer momento as empresas poderão verificar a performance do serviço de processamento dos lotes, verificando o tempo médio de resposta do serviço nos últimos 5 minutos. No recibo de recepção do lote, também será informado o tempo médio de resposta do serviço nos últimos 5 minutos. Cada Portal de Secretaria de Fazenda Estadual disponibilizará o resultado do processamento do lote por um período mínimo de 24 horas (nfeRetRecepcao2). Após o término do processamento, a informação da situação atual de cada nota será disponibilizada para consulta individual (nfeConsultaNF2). c) Para os serviços síncronos, o envio da solicitação e a obtenção do retorno serão realizados na mesma conexão através de um único método. d) As URL dos Web Services encontram-se no Anexo VI deste manual. Acessando a URL pode ser obtido o WSDL (Web Services Description Language) de cada Web Service. e) O processo de utilização dos Web Services sempre é iniciado pelo contribuinte enviando uma mensagem nos padrões XML e SOAP, através do protocolo SSL com autenticação mútua. f) A ocorrência de qualquer erro na validação dos dados recebidos interrompe o processo com a disponibilização de uma mensagem contendo o código e a descrição do erro.

Pág. 27 / 232


<!-- página 28 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.1 Web Service – NfeRecepcao2

Transmissão de Lote de NF-e

<!-- figura aab774a2ec34 -->

> **[Figura, página 28, descrita em texto a partir da imagem]**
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

Função: serviço destinado à recepção de mensagens de lote de NF-e. Processo: assíncrono. Método: nfeRecepcaoLote2

4.1.1 Leiaute Mensagem de Entrada Entrada: Estrutura XML com as notas fiscais enviadas.

Schema XML: enviNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AP01 | enviNFe | Raiz | - | - | - | - |  | TAG raiz |
| AP02 | versao | A | AP01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| AP03 | idLote | E | AP01 | N | 1-1 | 1-15 |  | Identificador de controle do envio do lote. Número seqüencial auto-incremental, de controle correspondente ao identificador único do lote enviado. A responsabilidade de gerar e controlar esse número é exclusiva do contribuinte. |
| AP04 | NFe | G | AP01 | xml | 1-50 | - |  | Conjunto de NF-e transmitidas (máximo de 50 NF-e), seguindo definição do Anexo I - Leiaute da NF-e. |

4.1.2 Leiaute Mensagem de Retorno Retorno: Estrutura XML com a mensagem do resultado da transmissão.

Schema XML: retEnviNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AR01 | retEnviNFe | Raiz | - | - | - | - |  | TAG raiz da Resposta |
| AR02 | versao | A | AR01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| AR03 | tpAmb | E | AR01 | N | 1-1 | 1 |  | Identificação do Ambiente: |

Pág. 28 / 232


<!-- página 29 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  | 1 – Produção / 2 - Homologação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AR04 | verAplic | E | AR01 | C | 1-1 | 1-20 |  | Versão do Aplicativo que recebeu o Lote. |
|  |  |  |  |  |  |  |  | A versão deve ser iniciada com a sigla da UF |
|  |  |  |  |  |  |  |  | nos casos de WS próprio ou a sigla SCAN, |
|  |  |  |  |  |  |  |  | SVAN ou SVRS nos demais casos. |
| AR05 | cStat | E | AR01 | N | 1-1 | 3 |  | Código do status da resposta (vide item 5.1.1) |
| AR06 | xMotivo | E | AR01 | C | 1-1 | 1-255 |  | Descrição literal do status da resposta |
| AR06a | cUF | E | AR01 | N | 1-1 | 2 |  | Código da UF que atendeu a solicitação. |
| AR09 | dhRecbto | E | AR01 | D | 1-1 | - |  | Data e Hora do Recebimento |
|  |  |  |  |  |  |  |  | Formato = AAAA-MM-DDTHH:MM:SS |
|  |  |  |  |  |  |  |  | Preenchido com data e hora do recebimento |
|  |  |  |  |  |  |  |  | do lote. |
| AR07 | infRec | G | AR01 | - | 0-1 | - |  | Dados do Recibo do Lote (Só é gerado se o |
|  |  |  |  |  |  |  |  | Lote for aceito) |
| AR08 | nRec | E | AR07 | N | 1-1 | 15 |  | Número do Recibo gerado pelo Portal da |
|  |  |  |  |  |  |  |  | Secretaria de Fazenda Estadual (vide item |
|  |  |  |  |  |  |  |  | 5.5). |
| AR10 | tMed | E | AR07 | N | 1-1 | N | 1-4 | Tempo médio de resposta do serviço (em |
|  |  |  |  |  |  |  |  | segundos) dos últimos 5 minutos (vide item |
|  |  |  |  |  |  |  |  | 5.7). |
|  |  |  |  |  |  |  |  | Nota: Caso o tempo médio de resposta fique |
|  |  |  |  |  |  |  |  | abaixo de 1 (um) segundo, o tempo será |
|  |  |  |  |  |  |  |  | informado como 1 segundo. Arredondar as |
|  |  |  |  |  |  |  |  | frações de segundos para cima. |

As mensagens recebidas com erro geram uma mensagem de erro. Nas demais hipóteses será retornado um recibo com número, data, hora local de recebimento e tempo médio de resposta do serviço nos últimos 5 minutos.

O número do recibo gerado pelo Portal da Secretaria de Fazenda Estadual será a chave de acesso do serviço de consulta ao resultado do processamento do lote.

4.1.3 Descrição do Processo de Recepção de Lotes de NF-e Este método será responsável por receber as mensagens de envio de lotes de NF-e e colocá-las na fila de entrada.

Deverão ser realizadas as validações e procedimentos que seguem.

4.1.4 Validação do Certificado de Transmissão

| Validação do Certificado Digital do Transmissor (protocolo SSL) |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| A01 | Certificado de Transmissor Inválido: - Certificado de Transmissor inexistente na mensagem - Versão difere "3" - Se informado, Basic Constraint de ser true (não pode ser Certificado de AC) - KeyUsage não define "Autenticação Cliente" | Obrig. | 280 | Rej. |
| A02 | Validade do Certificado (data início e data fim) | Obrig. | 281 | Rej. |

Pág. 29 / 232


<!-- página 30 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| A03 | Verifica a Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 283 | Rej. |
| --- | --- | --- | --- | --- |
| A04 | LCR do Certificado de Transmissor - Falta o endereço da LCR (CRL DistributionPoint) - LCR indisponível - LCR inválida | Obrig. | 286 | Rej. |
| A05 | Certificado do Transmissor revogado | Obrig. | 284 | Rej. |
| A06 | Certificado Raiz difere da "ICP-Brasil" | Obrig. | 285 | Rej. |
| A07 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 282 | Rej. |

As validações de A01, A02, A03, A04 e A05 são realizadas pelo protocolo SSL e não precisam ser implementadas. A validação A06 também pode ser realizada pelo protocolo SSL, mas pode falhar se existirem outros certificados digitais de Autoridade Certificadora Raiz que não sejam “ICP-Brasil” no repositório de certificados digitais do servidor de Web Service da SEFAZ.

4.1.5 Validação Inicial da Mensagem no Web Service

| Validação Inicial da Mensagem no Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| B01 | Tamanho do XML de Dados superior a 500 Kbytes | Obrig. | 214 | Rej. |
| B02 | XML de Dados Mal Formado | Facult. | 243 | Rej. |
| B03 | Verifica se o Servidor de Processamento está Paralisado Momentaneamente | Obrig. | 108 | Rej. |
| B04 | Verifica se o Servidor de Processamento está Paralisado sem Previsão | Obrig. | 109 | Rej. |

A mensagem será descartada se o tamanho exceder o limite previsto (500 KB) A aplicação do contribuinte não poderá permitir a geração de mensagem com tamanho superior a 500 KB. Caso isto ocorra, a conexão poderá ser interrompida sem mensagem de erro se o controle do tamanho da mensagem for implementado por configurações do ambiente de rede da SEFAZ (ex.: controle no firewall). No caso do controle de tamanho ser implementado por aplicativo teremos a devolução da mensagem de erro 214.

As unidades federadas que mantêm o Web Service disponível, mesmo quando o serviço estiver paralisado, deverão implementar as verificações 108 e 109. Estas validações poderão ser dispensadas se o Web Service não ficar disponível quando o serviço estiver paralisado.

4.1.6 Geração da Resposta com o Recibo Não existindo qualquer problema nas validações acima referidas, o aplicativo deverá gerar um número de recibo (vide item 5.5) e gravar a mensagem, juntamente com o número do recibo e o CNPJ do transmissor.

Após a gravação da mensagem na fila de entrada será retornada uma mensagem de confirmação de recebimento para o transmissor, com as seguintes informações:

Pág. 30 / 232


<!-- página 31 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• a identificação do ambiente; • a versão do aplicativo; • o código 103 e o literal “Lote recebido com Sucesso”; • o código da UF que atendeu a solicitação; • o número do recibo (vide item 5.5), com data, hora local de recebimento da mensagem; • tempo médio de resposta do serviço de processamento dos lotes nos últimos 5 minutos (vide detalhamento da forma de cálculo no item 5.7). Caso ocorra algum problema de validação, o aplicativo deverá retornar uma mensagem com as seguintes informações:

• a identificação do ambiente; • a versão do aplicativo; • o código e a respectiva mensagem de erro (vide a tabela do item 5.1.1);

4.1.7 Descrição do Processamento do Lote de NF-e O processamento de Lote de NF-e recepcionada é realizada pelo Servidor de Processamento de NF-e que consome as mensagens armazenadas na fila de entrada pelo método NfeRecepcao2 e faz a validação de forma e das regras de negócios e armazena o resultado do processamento na fila de saída.

4.1.8 Validação das informações de controle da chamada ao Web Service

| Validação das informações de controle da chamada ao Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| C01 | Elemento nfeCabecMsg inexistente no SOAP Header | Facult. | 242 | Rej. |
| C02 | Campo cUF inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 409 | Rej. |
| C03 | Verificar se a UF informada no campo cUF é atendida pelo Web Service | Obrig. | 410 | Rej. |
| C04 | Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 411 | Rej. |
| C05 | Versão dos Dados informada é superior à versão vigente | Facult. | 238 | Rej. |
| C06 | Versão dos Dados não suportada | Obrig. | 239 | Rej. |

A informação da versão do leiaute do lote e a UF de origem do emissor das NF-e constam no elemento nfeCabecMsg do SOAP Header (para maiores detalhes vide item 3.4.1). A aplicação deverá validar os campos cUF e versaoDados, rejeitando o lote recebido em caso de informações inexistentes ou inválidas.

O campo versaoDados contém a versão do Schema XML da mensagem contida na área de dados que deve ser utilizado pelo Servidor de Processamento da NF-e na validação do Schema XML do lote. Cabe ressaltar que um lote deve conter somente NF-e da mesma versão.

Pág. 31 / 232


<!-- página 32 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.1.9 Validação da Área de Dados a) Validação de forma da área de dados

A validação de forma da área de dados da mensagem é realizada com a aplicação da seguinte regra:

| Validação da área de dados da mensagem |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| D01 | Verifica Schema XML da Área de Dados | Obrig. | 225 | Rej. |
| D01d | Em caso de Falha de Schema, verificar se existe a tag raiz esperada para o lote | Facul. | 565 | Rej. |
| D01e | Em caso de Falha de Schema, verificar se existe o atributo versao para a tag raiz da mensagem | Facul. | 568 | Rej. |
| D01f | Em caso de Falha de Schema, verificar se o conteúdo do atributo versao difere do conteúdo da versaoDados informado no SOAPHeader | Facul. | 567 | Rej. |
| D02 | Verifica o uso de prefixo no namespace | Obrig. | 404 | Rej. |
| D03 | XML utiliza codificação diferente de UTF-8 | Obrig. | 402 | Rej. |

As validações D01d, D01e e D01f são de aplicação facultativa e podem ser aplicadas sucessivamente quando ocorrer falha na validação D01 e a SEFAZ entender oportuno informar a divergência entre a versão informada no SOAP Header e a versão da mensagem XML. Como a validação do Schema XML é realizada em toda mensagem de entrada, a existência de um erro em uma NF-e implica na rejeição de todo o lote. b) Validação do Certificado Digital de Assinatura A seguir são extraídas todas NF-e das mensagens de envio de lote e validadas as seguintes regras de negócios para cada NF-e:

| Validação do Certificado Digital utilizado na Assinatura Digital da NF-e |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| E01 | Certificado de Assinatura inválido: - Certificado de Assinatura inexistente na mensagem (*validado também pelo Schema) - Versão difere "3" - Se informado, Basic Constraint deve ser true (não pode ser Certificado de AC) - KeyUsage não define "Assinatura Digital" e “Não Recusa” | Obrig. | 290 | Rej. |
| E02 | Validade do Certificado (data início e data fim) | Obrig. | 291 | Rej. |
| E03 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 292 | Rej. |
| E04 | Verifica Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 293 | Rej. |

Pág. 32 / 232


<!-- página 33 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| E05 | LCR do Certificado de Assinatura: - Falta o endereço da LCR (CRLDistributionPoint) - Erro no acesso a LCR ou LCR inexistente | Obrig. | 296 | Rej. |
| --- | --- | --- | --- | --- |
| E06 | Certificado de Assinatura revogado | Obrig. | 294 | Rej. |
| E07 | Certificado Raiz difere da “ICP-Brasil” | Obrig. | 295 | Rej. |

c) Validação da Assinatura Digital

| Validação da Assinatura Digital da NF-e |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| F01 | Assinatura difere do padrão do Projeto: - Não assinado o atributo "Id" (falta "Reference URI" na assinatura) (*validado também pelo Schema) - Faltam os "Transform Algorithm" previstos na assinatura ("C14N" e "Enveloped") Estas validações são implementadas pelo Schema XML da Signature | Obrig. | 298 | Rej. |
| F02 | Valor da assinatura (SignatureValue) difere do valor calculado | Obrig. | 297 | Rej. |
| F03 | CNPJ-Base do Emitente difere do CNPJ-Base do Certificado Digital | Obrig. | 213 | Rej. |

Pág. 33 / 232


<!-- página 34 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

d) Validação de regras de negócios da NF-e

| # | Campo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  | A - Dados da NF-e |  |  |  |  |  |
| GA03 | A03 | Campo Id inválido: | Obrig. | 502 | Rej. | Rejeição: Erro na Chave de Acesso - Campo Id |  |
|  |  | – Chave de Acesso do campo Id difere da concatenação |  |  |  | não corresponde à concatenação dos campos |  |
|  |  | dos campos correspondentes |  |  |  | correspondentes |  |
|  |  | B - Identificação da NF-e |  |  |  |  |  |
| GB02 | B02 | Código da UF do Emitente difere da UF do Web Service | Obrig. | 226 | Rej. | Rejeição: Código da UF do Emitente diverge da |  |
|  |  |  |  |  |  | UF autorizadora |  |
| GB07 | B07 | Na autorização pela SEFAZ (ou SEFAZ VIRTUAL): | Obrig. | 266 | Rej. | Rejeição: Série utilizada fora da faixa permitida no |  |
|  |  | – Série da NF-e difere da faixa de 0-889 |  |  |  | Web Service (0-889) |  |
|  |  | A faixa 890-899 é reservada para a emissão de NF-e avulsa |  |  |  |  |  |
|  |  | quando permitida pela SEFAZ. |  |  |  |  |  |
| GB07.1 | B07 | Na autorização pelo SCAN - Sistema de Contingência | Obrig. | 503 | Rej. | Rejeição: Série utilizada fora da faixa permitida no |  |
|  |  | Nacional: |  |  |  | SCAN (900-999) |  |
|  |  | – Série da NF-e difere da faixa de 900-999 |  |  |  |  |  |
| GB09 | B09 | Data de Emissão posterior à data de recebimento da NF-e na | Obrig. | 212 | Rej. | Rejeição: Data de emissão NF-e posterior a data |  |
|  |  | SEFAZ |  |  |  | de recebimento |  |
| GB09.1 | B09 | Data de Emissão ocorrida há mais de 30 dias (ou outro limite | Obrig. | 228 | Rej. | Rejeição: Data de Emissão muito atrasada |  |
|  |  | definido pela SEFAZ) |  |  |  |  |  |
| GB10 | B10 | Se informado Data de Entrada / Saída (dSaiEnt): | Facult. | 504 | Rej. | Rejeição: Data de Entrada/Saída posterior ao |  |
|  |  | – Data Entrada / Saída posterior a 30 dias da Data de |  |  |  | permitido |  |
|  |  | Autorização |  |  |  |  |  |
| GB10.1 | B10 | Se informado Data de Entrada / Saída (dSaiEnt): | Facult. | 505 | Rej. | Rejeição: Data de Entrada/Saída anterior ao |  |
|  |  | – Data Entrada / Saída anterior a 30 dias da Data de |  |  |  | permitido |  |
|  |  | Autorização |  |  |  |  |  |
| GB10.2 | B10 | Se informado Data de Entrada / Saída (dSaiEnt) para NF-e | Facult. | 506 | Rej. | Rejeição: Data de Saída menor que a Data de |  |
|  |  | de Saída (tpNF=1): |  |  |  | Emissão |  |
|  |  | – Data de Saída (dSaiEnt) menor que a Data de Emissão |  |  |  |  |  |
|  |  | (dEmis) |  |  |  |  |  |
| GB12 | B12 | Código do Município do Fato Gerador de ICMS com dígito | Obrig. | 270 | Rej. | Rejeição: Código Município do Fato Gerador: |  |
|  |  | verificador (DV) inválido (*1) |  |  |  | dígito inválido |  |

Pág. 34 / 232


<!-- página 35 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GB12.1 | B12 | Código do Município do Fato Gerador (2 primeiras posições) | Obrig. | 271 | Rej. | Rejeição: Código Município do Fato Gerador: |  |
|  |  | difere do Código da UF do emitente |  |  |  | difere da UF do emitente |  |
| GB13 | B13 | Se informada a TAG de NF-e Referenciada: | Facult. | 547 | Rej. | Rejeição: Dígito Verificador da Chave de Acesso |  |
|  |  | - Dígito Verificador da Chave de Acesso inválido |  |  |  | da NF-e Referenciada inválido |  |
| GB17 | B17 | Se informada a TAG de NF Referenciada: | Facult. | 548 | Rej. | Rejeição: CNPJ da NF referenciada inválido. |  |
|  |  | – CNPJ com zeros, nulo ou DV inválido |  |  |  |  |  |
| GB20d | B20d | Se informada a TAG de NF Referenciada de produtor: | Facult. | 549 | Rej. | Rejeição: CNPJ da NF referenciada de produtor |  |
|  |  | – CNPJ com zeros, nulo ou DV inválido |  |  |  | inválido. |  |
| GB20e | B20e | Se informada a TAG de NF Referenciada de produtor: | Facult. | 550 | Rej. | Rejeição: CPF da NF referenciada de produtor |  |
|  |  | – CPF com zeros, nulo ou DV inválido |  |  |  | inválido. |  |
| GB20f | B20f | Se informada a TAG de NF Referenciada de produtor: | Facult. | 551 | Rej. | Rejeição: IE da NF referenciada de produtor |  |
|  |  | – IE com zeros, nulo ou DV inválido para a UF. |  |  |  | inválido. |  |
| GB20i | B20i | Se informada a TAG de CT-e Referenciado: | Facult. | 552 | Rej. | Rejeição: Dígito Verificador da Chave de Acesso |  |
|  |  | - Dígito Verificador da Chave de Acesso inválido |  |  |  | do CT-e Referenciado inválido |  |
| GB22 | B22 | Se informada a TAG de tpEmis = 1: | Obrig. | 556 | Rej. | Rejeição: Justificativa de entrada em contingência |  |
|  |  | dhCont e xJust não devem ser informados |  |  |  | não deve ser informada para tipo de emissão |  |
|  |  |  |  |  |  | normal |  |
| GB22.1 | B22 | Se informada a TAG de tpEmis diferente de 1: | Obrig. | 557 | Rej. | Rejeição: A Justificativa de entrada em |  |
|  |  | dhCont e xJust devem ser informados |  |  |  | contingência deve ser informada |  |
| GB23 | B23 | Chave de Acesso obtida pela concatenação dos campos | Obrig. | 253 | Rej. | Rejeição: Digito Verificador da chave de acesso |  |
|  |  | correspondentes com dígito verificador (DV) inválido |  |  |  | composta inválida |  |
| GB24 | B24 | Tipo do ambiente da NF-e difere do ambiente do Web | Obrig. | 252 | Rej. | Rejeição: Ambiente informado diverge do |  |
|  |  | Service |  |  |  | Ambiente de recebimento |  |
| GB25 | B25 | Se NF-e complementar (finNFe=2): | Obrig. | 254 | Rej. | Rejeição: NF-e complementar não possui NF |  |
|  |  | – Não informado NF referenciada (NF modelo 1 ou NF-e) |  |  |  | referenciada |  |
| GB25.1 | B25 | – NF referenciada com mais de uma ocorrência (NF | Obrig. | 255 | Rej. | Rejeição: NF-e complementar possui mais de |  |
|  |  | modelo 1 ou NF-e) |  |  |  | uma NF referenciada |  |
| GB25.2 | B25 | – CNPJ emitente da NF Referenciada difere do CNPJ | Obrig. | 269 | Rej. | Rejeição: CNPJ Emitente da NF Complementar |  |
|  |  | emitente desta NF-e (NF modelo 1 ou NF-e) |  |  |  | difere do CNPJ da NF Referenciada |  |
| GB26 | B26 | Processo de Emissão difere de emissão pelo contribuinte | Obrig. | 451 | Rej. | Rejeição: Processo de emissão informado |  |
|  |  | (procEmi &lt;&gt; 0 e 3) |  |  |  | inválido |  |
|  |  | C- Identificação do Emitente |  |  |  |  |  |

Pág. 35 / 232


<!-- página 36 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |
| --- | --- | --- | --- | --- | --- | --- |
| GB28 | B28 | Data de entrada em contingência deve ser menor ou igual à | Facult. | 558 | Rej. | Rejeição: Data de entrada em contingência |
|  |  | data de emissão |  |  |  | posterior a data de emissão |
| GC02 | C02 | Se informada a TAG de CNPJ do emitente: | Obrig. | 207 | Rej. | Rejeição: CNPJ do emitente inválido |
|  |  | – CNPJ com zeros, nulo ou DV inválido |  |  |  |  |
| GC02.1 | C02 | CNPJ Base do Emitente difere do CNPJ Base da primeira | Facult. | 560 | Rej. | Rejeição: CNPJ base do emitente difere do CNPJ |
|  |  | NF-e do Lote recebido |  |  |  | base da primeira NF-e do lote recebido |
| GC02a | C02a | Se informada a TAG CPF do emitente: | Obrig. | 407 | Rej. | Rejeição: O CPF só pode ser informado no campo |
|  |  | – CPF só pode ser informado no campo Emitente para NF- |  |  |  | emitente para a NF-e avulsa |
|  |  | e avulsa |  |  |  |  |
| GC02a.1 | C02a | - CPF do Remetente de NF-e Avulsa com zeros, nulo ou | Obrig. | 401 | Rej. | Rejeição: CPF do remetente inválido |
|  |  | DV inválido |  |  |  |  |
| GC10 | C10 | Código do Município do Emitente com DV inválido (*1) | Obrig. | 272 | Rej. | Rejeição: Código Município do Emitente: dígito |
|  |  |  |  |  |  | inválido |
| GC10.1 | C10 | Código do Município do Emitente (2 primeiras posições) | Obrig. | 273 | Rej. | Rejeição: Código Município do Emitente: difere da |
|  |  | difere do Código da UF do emitente |  |  |  | UF do emitente |
| GC12 | C12 | Sigla da UF do Emitente difere da UF do Web Service | Obrig. | 247 | Rej. | Rejeição: Sigla da UF do Emitente diverge da UF |
|  |  |  |  |  |  | autorizadora |
| GC17 | C17 | IE Emitente com zeros ou nulo | Obrig. | 229 | Rej. | Rejeição: IE do emitente não informada |
| GC17.1 | C17 | IE Emitente inválida para a UF: erro no tamanho, na | Obrig. | 209 | Rej. | Rejeição: IE do emitente inválida |
|  |  | composição da IE, ou no dígito verificador (*2) |  |  |  |  |
| GC18 | C18 | Se informada operação de Faturamento Direto para veículos | Obrig. | 478 | Rej. | Rejeição: Local da entrega não informado para |
|  |  | novos (tpOp, campo J02 = 2): |  |  |  | faturamento direto de veículos novos |
|  |  | – UF do Local de Entrega (campo G09) não informada |  |  |  |  |
|  |  | (A UF é necessária na validação da IE ST nestas operações. |  |  |  |  |
|  |  | Vide Convênio ICMS 51/00). |  |  |  |  |
| GC18.1 | C18 | Se informada a IE do Substituto Tributário: | Obrig. | 211 | Rej. | Rejeição: IE do substituto inválida |
|  |  | - IEST inválida para a UF: erro no tamanho, na composição |  |  |  |  |
|  |  | da IE, ou no dígito verificador (*2) |  |  |  |  |
|  |  | UF a ser utilizada na validação: |  |  |  |  |
|  |  | – UF do Local de Entrega para operação de Faturamento |  |  |  |  |
|  |  | Direto de veículos novos (campo G09, caso tpOP, |  |  |  |  |
|  |  | campo J02 = 2); |  |  |  |  |

Pág. 36 / 232


<!-- página 37 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  | – UF do destinatário (UF, campo E12) nos demais casos. |  |  |  |  |  |
|  |  | D - Identificação do Fisco Emitente (NF-e Avulsa) |  |  |  |  |  |
| GD01 | D01 | Informado o grupo “avulsa” pela empresa | Obrig. | 403 | Rej. | Rejeição: O grupo de informações da NF-e avulsa |  |
|  |  |  |  |  |  | é de uso exclusivo do Fisco |  |
|  |  | E - Identificação do Destinatário |  |  |  |  |  |
| GE02 | E02 | Se Operação com Exterior (UF Destinatário = “EX”) | Obrig. | 507 | Rej. | Rejeição: O CNPJ do destinatário/remetente não |  |
|  |  | - não informada TAG CNPJ ou CNPJ &lt;&gt; nulo |  |  |  | deve ser informado em operação com o exterior |  |
| GE02.1 | E02 | Se não é Operação com Exterior (UF destinatário &lt;&gt; “EX”): | Obrig.. | 508 | Rej. | Rejeição: O CNPJ com conteúdo nulo só é válido |  |
|  |  | - CNPJ destinatário é nulo e CPF destinatário é nulo |  |  |  | em operação com exterior. |  |
| GE02.2 | E02 | Se informada TAG CNPJ: | Obrig. | 208 | Rej. | Rejeição: CNPJ do destinatário inválido |  |
|  |  | - CNPJ com zeros ou dígito de controle inválido |  |  |  |  |  |
| GE03 | E03 | Se informada a TAG CPF: | Obrig. | 237 | Rej. | Rejeição: CPF do destinatário inválido |  |
|  |  | - CPF com zeros ou dígito de controle inválido |  |  |  |  |  |
| GE10 | E10 | Se não é Operação com Exterior (UF Destinatário &lt;&gt; “EX”): | Obrig. | 274 | Rej. | Rejeição: Código Município do Destinatário: dígito |  |
|  |  | - Código Município do destinatário com dígito verificador |  |  |  | inválido |  |
|  |  | inválido |  |  |  |  |  |
| GE10.1 | E10 | - Código Município do destinatário (2 primeiras posições) | Obrig. | 275 | Rej. | Rejeição: Código Município do Destinatário: difere |  |
|  |  | difere do Código da UF do destinatário |  |  |  | da UF do Destinatário |  |
| GE10.2 | E10 | Se Operação com Exterior (UF Destinatário = “EX”): | Obrig. | 509 | Rej. | Rejeição: Informado código de município diferente |  |
|  |  | - Código Município do destinatário difere de “9999999” |  |  |  | de “9999999” para operação com o exterior |  |
| GE14 | E14 | Se Operação com Exterior (UF Destinatário = “EX”): | Facult. | 510 | Rej. | Rejeição: Operação com Exterior e Código País |  |
|  |  | - Código País do destinatário = 1058 (Brasil), ou não |  |  |  | destinatário é 1058 (Brasil) ou não informado |  |
|  |  | informado |  |  |  |  |  |
| GE14.1 | E14 | Se informado Código País do destinatário e não é uma | Facult. | 511 | Rej. | Rejeição: Não é de Operação com Exterior e |  |
|  |  | Operação com Exterior (UF Destinatário &lt;&gt; “EX”): |  |  |  | Código País destinatário difere de 1058 (Brasil) |  |
|  |  | - Código País do destinatário difere de 1058 (Brasil) |  |  |  |  |  |
| GE17 | E17 | Se Operação com Exterior (UF Destinatário = “EX”): | Obrig. | 210 | Rej. | Rejeição: IE do destinatário inválida |  |
|  |  | - IE Destinatário difere de nulo ou “ISENTO” |  |  |  |  |  |
| GE17.1 | E17 | IE Destinatário informada e difere de “ISENTO”: | Obrig. | 210 | Rej. | Rejeição: IE do destinatário inválida |  |
|  |  | - IE inválida para a UF: erro no tamanho, na composição |  |  |  |  |  |
|  |  | da IE, ou no dígito verificador (*2) |  |  |  |  |  |
| GE18 | E18 | Inscr. SUFRAMA informada: | Obrig. | 235 | Rej. | Rejeição: Inscrição SUFRAMA inválida |  |

Pág. 37 / 232


<!-- página 38 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |
| --- | --- | --- | --- | --- | --- | --- |
|  |  | - Inscrição com dígito verificador inválido |  |  |  |  |
| GE18.1 | E18 | Inscr. SUFRAMA informada: | Obrig. | 251 | Rej. | Rejeição: UF/Município destinatário não pertence |
|  |  | - UF destinatário difere de AC-Acre, ou AM-Amazonas, ou |  |  |  | a SUFRAMA |
|  |  | RO-Rondônia, ou RR-Roraima, ou AP-Amapá (só para |  |  |  |  |
|  |  | municípios 1600303-Macapá e 1600600-Santana) |  |  |  |  |
|  |  | F - Local da Retirada |  |  |  |  |
| GF02 | F02 | Se informado Local de Retirada e CNPJ Retirada difere de | Facult. | 512 | Rej. | Rejeição: CNPJ do Local de Retirada inválido |
|  |  | nulo: |  |  |  |  |
|  |  | - CNPJ com zeros ou dígito inválido |  |  |  |  |
| GF02a | F02a | Se informada a TAG CPF: | Facult. | 540 | Rej. | Rejeição: CPF do Local de Retirada inválido |
|  |  | - CPF com zeros ou dígito de controle inválido |  |  |  |  |
| GF07 | F07 | Se informado Local de Retirada e UF Retirada = “EX”: | Obrig. | 513 | Rej. | Rejeição: Código Município do Local de Retirada |
|  |  | - Código do Município do Local de Retirada difere de |  |  |  | deve ser 9999999 para UF retirada = “EX”. |
|  |  | “9999999” |  |  |  |  |
| GF07.1 | F07 | Se informado Local de Retirada e UF Retirada &lt;&gt; “EX”: | Obrig. | 276 | Rej. | Rejeição: Código Município do Local de Retirada: |
|  |  | - Código do Município do Local de Retirada com dígito |  |  |  | dígito inválido |
|  |  | verificador inválido |  |  |  |  |
| GF07.2 | F07 | - Código Município do Local de Retirada (2 primeiras | Obrig. | 277 | Rej. | Rejeição: Código Município do Local de Retirada: |
|  |  | posições) difere do Código da UF do Local de Retirada |  |  |  | difere da UF do Local de Retirada |
|  |  | G - Local da Entrega |  |  |  |  |
| GG02 | G02 | Se informado o Local de Entrega e CNPJ Entrega difere de | Facult. | 514 | Rej. | Rejeição: CNPJ do Local de Entrega inválido |
|  |  | nulo: |  |  |  |  |
|  |  | - CNPJ com zeros ou dígito inválido |  |  |  |  |
| GG02a | G02a | Se informada a TAG CPF: | Facult. | 541 | Rej. | Rejeição: CPF do Local de Entrega inválido |
|  |  | - CPF com zeros ou dígito de controle inválido |  |  |  |  |
| GG07 | G07 | Se informado Local de Entrega e UF Entrega = “EX”: | Obrig. | 515 | Rej, | Rejeição: Código Município do Local de Entrega |
|  |  | - Código do Município do Local de Entrega difere de |  |  |  | deve ser 9999999 para UF entrega = “EX”. |
|  |  | “9999999” |  |  |  |  |
| GG07.1 | G07 | Se informado Local de Entrega e UF Entrega &lt;&gt; “EX”: | Obrig. | 278 | Rej. | Rejeição: Código Município do Local de Entrega: |
|  |  | - Código Município do Local de Entrega com dígito |  |  |  | dígito inválido |
|  |  | verificador inválido |  |  |  |  |
| GG07.2 | G07 | - Código Município do Local de Entrega (2 primeiras | Obrig. | 279 | Rej. | Rejeição: Código Município do Local de Entrega: |

Pág. 38 / 232


<!-- página 39 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |
| --- | --- | --- | --- | --- | --- | --- |
|  |  | posições) difere do Código da UF do Local de Entrega |  |  |  | difere da UF do Local de Entrega |
|  |  | H - Detalhamento Produtos e Serviços |  |  |  |  |
|  |  | I - Produtos e Serviços |  |  |  |  |
| GI08 | I08 | CFOP de Entrada (inicia por 1, 2, 3) para NF-e de Saída | Facult. | 518 | Rej. | Rejeição: CFOP de entrada para NF-e de saída |
|  |  | (tpNF=1) |  |  |  |  |
| GI08.1 | I08 | CFOP de Saída (inicia por 5, 6, 7) para NF-e de Entrada | Facult. | 519 | Rej. | Rejeição: CFOP de saída para NF-e de entrada |
|  |  | (tpNF=0) |  |  |  |  |
| GI08.2 | I08 | CFOP de Operação com Exterior (inicia por 3 ou 7) e UF | Facult. | 520 | Rej. | Rejeição: CFOP de Operação com Exterior e UF |
|  |  | destinatário &lt;&gt; “EX” |  |  |  | destinatário difere de “EX” |
| GI08.3 | I08 | CFOP não é de Operação com Exterior (não inicia por 3 e 7) | Facult. | 521 | Rej. | Rejeição: CFOP não é de Operação com Exterior |
|  |  | e UF destinatário = “EX” |  |  |  | e UF destinatário é “EX” |
| GI08.4 | I08 | CFOP de Operação no Estado (inicia por 1 ou 5) e UF | Facult. | 522 | Rej. | Rejeição: CFOP de Operação Estadual e UF |
|  |  | emitente difere da UF destinatário |  |  |  | emitente difere UF destinatário. |
| GI08.5 | I08 | CFOP não é de Operação no Estado (não inicia por 1 e 5) e | Facult. | 523 | Rej. | Rejeição: CFOP não é de Operação Estadual e |
|  |  | UF emitente = UF destinatário |  |  |  | UF emitente igual a UF destinatário. |
| GI08.6 | I08 | CFOP de Operação com Exterior (inicia por 3 ou 7) e não | Facult. | 524 | Rej. | Rejeição: CFOP de Operação com Exterior e não |
|  |  | informada TAG NCM (id:I05) completo (8 posições) |  |  |  | informado NCM completa |
| GI08.7 | I08 | CFOP de Importação (inicia por 3) e não informado a tag DI | Facult. | 525 | Rej. | Rejeição: CFOP de Importação e não informado |
|  |  |  |  |  |  | dados da DI |
| GI08.8 | I08 | CFOP de Exportação (inicia por 7) e não informado Local de | Facult. | 526 | Rej. | Rejeição: CFOP de Exportação e não informado |
|  |  | Embarque (id:ZA01) |  |  |  | Local de Embarque |
|  |  | J - Item / Veículos Novos |  |  |  |  |
|  |  | K - Item / Medicamentos |  |  |  |  |
|  |  | L - Item / Armamentos |  |  |  |  |
|  |  | L1 - Item / Combustível |  |  |  |  |

Pág. 39 / 232


<!-- página 40 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |
| --- | --- | --- | --- | --- | --- | --- |
|  |  | M - Item / Tributos do Produto e Serviço |  |  |  |  |
|  |  | N - Item / Tributo: ICMS |  |  |  |  |
| GN12 | N12 | CFOP de Exportação (inicia por 7): | Facult. | 527 | Rej. | Rejeição: Operação de Exportação com |
|  |  | - Informado CST de ICMS diferente de 41 |  |  |  | informação de ICMS incompatível |
| GN17 | N17 | Se CST de ICMS = 00, 10, 20, 51, 70, 90: | Facult. | 528 | Rej. | Rejeição: Valor do ICMS difere do produto BC e |
|  |  | - Valor ICMS (id:N17) difere de Base de Cálculo (id:N15) * |  |  |  | Alíquota |
|  |  | Alíquota (id:N16) (*3) |  |  |  |  |
|  |  | O - Item / Tributo: IPI |  |  |  |  |
| GO07 | O07 | Informada tributação do IPI (id:O07) sem informar a TAG | Facult. | 529 | Rej. | Rejeição: NCM de informação obrigatória para |
|  |  | NCM (id:I05) completo (8 posições) |  |  |  | produto tributado pelo IPI |
|  |  | P - Item / Tributo: II |  |  |  |  |
|  |  | Q - Item / Tributo: PIS |  |  |  |  |
|  |  | R - Item / Tributo: PIS ST |  |  |  |  |
|  |  | S - Item / Tributo: COFINS |  |  |  |  |
|  |  | T - Item / Tributo: COFINS ST |  |  |  |  |
|  |  | U - Item / Tributo: ISSQN |  |  |  |  |
| GU01 | U01 | Informado grupo de tributação do ISSQN (id:U01) sem | Facult. | 530 | Rej. | Rejeição: Operação com tributação de ISSQN |
|  |  | informar a Inscrição Municipal (id:C19) |  |  |  | sem informar a Inscrição Municipal |
| GU05 | U05 | Se informado Código Município do FG - ISSQN: | Obrig. | 287 | Rej. | Rejeição: Código Município do FG - ISSQN: dígito |
|  |  | – Código Município do FG - ISSQN com dígito inválido |  |  |  | inválido |
|  |  | V - Item / Informação Adicional |  |  |  |  |
|  |  | W - Total da NF-e |  |  |  |  |

Pág. 40 / 232


<!-- página 41 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |
| --- | --- | --- | --- | --- | --- | --- |
| GW03 |  | Total da BC ICMS (id:W03) difere do somatório do valor dos | Facult. | 531 | Rej. | Rejeição: Total da BC ICMS difere do somatório |
|  |  | itens (id:N15) (*3). O Total não deve considerar o valor |  |  |  | dos itens |
|  |  | informado para o CST 51. |  |  |  |  |
| GW04 |  | Total do ICMS (id:W04) difere do somatório do valor dos | Facult. | 532 | Rej. | Rejeição: Total do ICMS difere do somatório dos |
|  |  | itens (id:N17) (*3). O Total não deve considerar o valor |  |  |  | itens |
|  |  | informado para o CST 51. |  |  |  |  |
| GW05 |  | Total da BC ICMS-ST (id:W05) difere do somatório do valor | Facult. | 533 | Rej. | Rejeição: Total da BC ICMS-ST difere do |
|  |  | dos itens (id:N21) (*3) |  |  |  | somatório dos itens |
| GW06 |  | Total do ICMS-ST (id:W06) difere do somatório do valor dos | Facult. | 534 | Rej. | Rejeição: Total do ICMS-ST difere do somatório |
|  |  | itens (id:N23) (*3) |  |  |  | dos itens |
| GW07 |  | Total dos Produtos e Serviços (id:W07) difere do somatório | Facult. | 564 | Rej. | Rejeição: Total do Produto / Serviço difere do |
|  |  | do valor dos itens (id:I11). Considerar somente os valores |  |  |  | somatório dos itens |
|  |  | dos itens com a TAG indTot (id:I17b) = 1 (*3) |  |  |  |  |
| GW08 |  | Total do Frete (id:W08) difere do somatório do valor dos itens | Facult. | 535 | Rej. | Rejeição: Total do Frete difere do somatório dos |
|  |  | (id:I15) (*3) |  |  |  | itens |
| GW09 |  | Total do Seguro (id:W09) difere do somatório do valor dos | Facult. | 536 | Rej. | Rejeição: Total do Seguro difere do somatório dos |
|  |  | itens (id:I16) (*3) |  |  |  | itens |
| GW10 |  | Total do Desconto (id:W10) difere do somatório do valor dos | Facult. | 537 | Rej. | Rejeição: Total do Desconto difere do somatório |
|  |  | itens (id:I17) (*3) |  |  |  | dos itens |
| GW12 |  | Total do IPI (id:W12) difere do somatório do valor dos itens | Facult. | 538 | Rej. | Rejeição: Total do IPI difere do somatório dos |
|  |  | (id:O14) (*3) |  |  |  | itens |
|  |  | X - Transporte da NF-e |  |  |  |  |
| GX04 | X04 | Validar CNPJ do transportador.se informado. | Obrig. | 542 | Rej. | Rejeição: CNPJ do Transportador inválido |
| GX05 | X05 | Validar CPF do transportador.se informado. | Obrig. | 543 | Rej. | Rejeição: CPF do Transportador inválido |
| GX07 | X07 | Se informada a IE do Transportador: | Obrig. | 559 | Rej. | Rejeição: UF do Transportador não informada |
|  |  | - UF do Transportador (id:X10) não informada |  |  |  |  |
| GX07.1 | X07 | Validar IE do transportador.se informado. | Obrig. | 544 | Rej. | Rejeição: IE do Transportador inválida |
|  |  | Utilizar a UF informada para escolha do algoritmo. |  |  |  |  |
| GX17 | X17 | Se informado Código Município do FG - Transporte (id:X17): | Obrig. | 288 | Rej. | Rejeição: Código Município do FG - Transporte: |
|  |  | - Código do Município do FG - Transporte com dígito |  |  |  | dígito inválido |

Pág. 41 / 232


<!-- página 42 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |
| --- | --- | --- | --- | --- | --- | --- |
|  |  | inválido |  |  |  |  |
|  |  | Y - Dados da Cobrança |  |  |  |  |
|  |  | Z - Informação Adicional da NF-e |  |  |  |  |
|  |  | ZA - Comércio Exterior |  |  |  |  |
|  |  | ZB - Informação de Compra |  |  |  |  |
|  |  | ZC - Informações do Registro de Aquisição de Cana |  |  |  |  |
|  |  | ZD – Informação de Crédito do Simples Nacional |  |  |  |  |
|  |  | Banco de Dados: Emitente |  |  |  |  |
| G1C02 | C02 | Acessar Cadastro Contribuinte p/ Emitente: | Facult. | 245 | Rej. | Rejeição: CNPJ Emitente não cadastrado |
|  |  | – CNPJ emitente não cadastrado |  |  |  |  |
| G1C02.1 | C02 | – Emitente não autorizado | Obrig. | 203 | Rej. | Rejeição: Emissor não habilitado para emissão da |
|  |  |  |  |  |  | NF-e |
| G1C17 | C17 | – IE Emitente não cadastrada | Facult. | 230 | Rej. | Rejeição: IE do emitente não cadastrada |
| G1C17.1 | C17 | – IE Emitente não vinculada ao CNPJ | Obrig. | 231 | Rej. | Rejeição: IE do emitente não vinculada ao CNPJ |
| G1C17.2 | C17 | – Emitente em situação irregular perante o Fisco | Obrig. | 301 | Den. | Uso Denegado: Irregularidade fiscal do emitente |
|  |  | Banco de Dados: Chave da NF-e |  |  |  |  |
| G1B08 | B08 | Acesso BD NFE (Chave: Ano, CNPJ Emitente, Modelo, | Facult. | 539 | Rej. | Rejeição: Duplicidade de NF-e, com diferença na |
|  |  | Série, Nro): |  |  |  | Chave de Acesso |
|  |  | – NF-e já cadastrada, com diferença na Chave de Acesso |  |  |  | [999999999999999999999999999999999999999 |
|  |  | (campo de Código Numérico difere) |  |  |  | 99] |
| G1B08.1 | B08 | – NF-e já cadastrada e não Cancelada/Denegada | Obrig. | 204 | Rej. | Rejeição: Duplicidade de NF-e |
| G1B08.2 | B08 | - NF-e já cadastrada e está Cancelada | Obrig. | 218 | Rej. | Rejeição: NF-e já esta cancelada na base de |
|  |  |  |  |  |  | dados da SEFAZ |

Pág. 42 / 232


<!-- página 43 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Regra de Validação | Aplic. | Msg | Efeito | Descrição Erro |
| --- | --- | --- | --- | --- | --- | --- |
| G1B08.3 | B08 | - NF-e já cadastrada e está Denegada | Obrig. | 205 | Rej. | Rejeição: NF-e está denegada na base de dados |
|  |  |  |  |  |  | da SEFAZ |
| G1B08.4 | B08 | Acesso BD de Inutilização (Chave: Ano, CNPJ, Modelo, | Obrig. | 206 | Rej. | Rejeição: NF-e já está inutilizada na Base de |
|  |  | Série, Nro): |  |  |  | dados da SEFAZ |
|  |  | - Numeração da NF-e está inutilizada |  |  |  |  |
|  |  | Banco de Dados: NF-e Complementar |  |  |  |  |
| G1B25 | B25 | Se NF-e complementar (finNFe=2) e informado NF-e | Facult. | 267 | Rej. | Rejeição: NF Complementar referencia uma NF-e |
|  |  | referenciada (Campo: refNFe): |  |  |  | inexistente |
|  |  | . Acessar BD NFE com a Chave de Acesso informada |  |  |  |  |
|  |  | (Campo: refNFe); |  |  |  |  |
|  |  | - NF-e referenciada inexistente |  |  |  |  |
| G1B25.1 | B25 | - NF-e referenciada acessada também é uma NF-e | Facult. | 268 | Rej. | Rejeição: NF Complementar referencia uma outra |
|  |  | Complementar (finNFe=2) |  |  |  | NF-e Complementar |
|  |  | Banco de Dados: Destinatário |  |  |  |  |
| G1E17 | E17 | Se Operação no Estado (UF emitente = UF destinatário) e | Facult. | 246 | Rej. | Rejeição: CNPJ Destinatário não cadastrado |
|  |  | informado IE Destinatário: |  |  |  |  |
|  |  | . Acessar Cadastro Contribuinte (Chave: IE / CNPJ |  |  |  |  |
|  |  | destinatário) |  |  |  |  |
|  |  | - CNPJ destinatário não cadastrado |  |  |  |  |
| G1E17.1 | E17 | - IE destinatário não cadastrada | Facult. | 233 | Rej. | Rejeição: IE do destinatário não cadastrada |
| G1E17.2 | E17 | - IE destinatário não vinculada ao CNPJ | Facult. | 234 | Rej. | Rejeição: IE do destinatário não vinculada ao |
|  |  |  |  |  |  | CNPJ |
| G1E17.3 | E17 | - Destinatário em situação irregular perante o Fisco | Facult. | 302 | Den. | Uso Denegado: Irregularidade fiscal do |
|  |  |  |  |  |  | destinatário |

(*1) Não validar o dígito de controle para os Códigos de Município que seguem: 2201919 - Bom Princípio do Piauí/PI; 2202251 - Canavieira

/PI; 2201988 - Brejo do Piauí/PI; 2611533 – Quixaba/PE; 3117836 - Cônego Marinho/MG; 3152131 - Ponto Chique/MG; 4305871 - Coronel Barros/RS; 5203939 - Buriti de Goiás/GO; 5203962 – Buritinópolis/GO. (*2) O tamanho da IE deve ser normalizado, na aplicação da SEFAZ, com acréscimo de zeros não significativos, se necessário, antes da

verificação do dígito de controle. (*3) Considerar uma tolerância de R$ 1,00 para mais ou para menos.

Pág. 43 / 232


<!-- página 44 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.1.10 Final do Processamento do Lote A validação da NF-e poderá resultar em:

• Rejeição – a NF-e será descartada, não sendo armazenada no Banco de Dados podendo ser corrigida e novamente transmitida; • Autorização de uso – a NF-e será armazenada no Banco de Dados; • Denegação de uso – a NF-e será armazenada no Banco de Dados com esse status nos casos de irregularidade fiscal do emitente. Ou seja:

|  | Validação |  |  |  | Conseqüência |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NF-e |  | Emitente |  | Situação da NF-e |  | Para o contribuinte |  | Banco |  |
|  |  |  |  |  |  |  |  | de Dados |  |
| Inválida |  | Irrelevante |  | Rejeição |  | Corrigir NF-e | Não gravar |  |  |
| Válida |  | Irregular |  | Denegação de uso |  | A operação não poderá ser realizada | Gravar |  |  |
| Válida |  | Regular |  | Autorização de uso |  | A operação autorizada | Gravar |  |  |

Para cada NF-e autorizada ou denegada será atribuído um número de protocolo da Secretaria de Fazenda (vide regra de formação no item 5.6). O resultado do processamento do lote será disponibilizado na fila de saída e conterá o resultado da validação de cada NF-e contida no lote. O resultado do processamento do lote deve ficar disponível na fila de saída por um período mínimo de 24 horas.

Pág. 44 / 232


<!-- página 45 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.2 Web Service – NfeRetRecepcao2

Consulta Processamento de Lote de NF-e

Secretaria de Fazenda Estadual

<!-- figura dff988be0875 -->

> **[Figura, página 45, descrita em texto a partir da imagem]**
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

Função: serviço destinado a retornar o resultado do processamento do lote de NF-e. A mensagem de retorno poderá ser utilizada pela SEFAZ para enviar mensagens de interesse da SEFAZ para o emissor. Processo: assíncrono. Método: nfeRetRecepcao2

4.2.1 Leiaute Mensagem de Entrada Entrada: Estrutura XML contendo o número do recibo que identifica a mensagem de envio de lotes de NF-e. Schema XML: consReciNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BP01 | consReciNFe | Raiz | - |  | - | - |  | TAG raiz |
| BP02 | versao | A | BP01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| BP03 | tpAmb | E | BP01 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 – Homologação |
| BP04 | nRec | E | BP01 | N | 1-1 | 15 |  | Número do Recibo Número gerado pelo Portal da Secretaria de Fazenda Estadual (vide item 5.5). |

4.2.2 Leiaute Mensagem de Retorno Retorno: Estrutura XML com o resultado do processamento da mensagem de envio de lote de NF-e. Schema XML: retConsReciNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR01 | retConsReciNFe | Raiz | - | - | - | - |  | TAG raiz da Resposta |
| BR02 | versao | A | BR01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |

Pág. 45 / 232


<!-- página 46 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| BR03 | tpAmb | E | BR01 | N | 1-1 | 1 |  | Identificação do Ambiente: |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 - Homologação |
| BR04 | verAplic | E | BR01 | C | 1-1 | 1-20 |  | Versão do Aplicativo que recebeu a Consulta. |
|  |  |  |  |  |  |  |  | A versão deve ser iniciada com a sigla da UF |
|  |  |  |  |  |  |  |  | nos casos de WS próprio ou a sigla SCAN, |
|  |  |  |  |  |  |  |  | SVAN ou SVRS nos demais casos. |
| BR04a | nRec | E | BR01 | N | 1-1 | 15 |  | Número do Recibo consultado. Será preenchido com zeros se for impossível de obter o valor da mensagem de entrada (Ex. mensagem inválida). |
| BR05 | cStat | E | BR01 | N | 1-1 | 3 |  | Código do status da resposta para o Lote (vide item 5.1.1) Se cStatus = 215, 516, 517 ou 545 significa que a mensagem de consulta é inválida. Se cStatus = 225, 565. 567 ou 568, significa que o lote de NF-e consultado é inválido |
| BR06 | xMotivo | E | BR01 | C | 1-1 | 1-255 |  | Descrição literal do status da resposta. |
| BR06a | cUF | E | BR01 | N | 1-1 | 2 |  | Código da UF que atendeu a solicitação. |
| BR06b | cMsg | E | BR01 | N | 0-1 | 4 |  | Código da Mensagem (v2.0) Campo de uso da SEFAZ para enviar mensagem de interesse da SEFAZ para o emissor. |
| BR06c | xMsg | E | BR01 | N | 0-1 | 1-200 |  | Mensagem da SEFAZ para o emissor. (v2.0) |
| Os protocolos são retornados para os lotes processados cStat = 104 |  |  |  |  |  |  |  |  |
| BR07 | protNfe* | xml | BR01 | - | 0-50 | - |  | Conjunto de resultado do processamento de cada NF-e (vide leiaute abaixo). Estas informações são retornadas apenas para o código do status do lote = 104 (Lote processado) |

* Para cada Protocolo de uma NF-e processada teremos o seguinte leiaute:

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PR01 | protNFe | Raiz | - | - | - | - |  | TAG raiz do Protocolo de recebimento da NFe |
| PR02 | versao | A | PR01 | N | 1-1 | 4 | 2 | Versão do leiaute das informações de Protocolo. |
| PR03 | infProt | G | PR01 | - | 1-1 | - |  | Informações do Protocolo de resposta. |
|  |  |  |  |  |  |  |  | TAG a ser assinada |
| PR04 | Id | ID | PR03 | C | 0-1 | - |  | Identificador da TAG a ser assinada, somente precisa ser informado se a UF assinar a resposta. Em caso de assinatura da resposta pela SEFAZ preencher o campo com o Nro do Protocolo, precedido com o literal “ID” |
| PR05 | tpAmb | E | PR03 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 - Homologação |
| PR06 | verAplic | E | PR03 | C | 1-1 | 1-20 |  | Versão do Aplicativo que processou o Lote. |
|  |  |  |  |  |  |  |  | A versão deve ser iniciada com a sigla da UF |
|  |  |  |  |  |  |  |  | nos casos de WS próprio ou a sigla SCAN, |
|  |  |  |  |  |  |  |  | SVAN ou SVRS nos demais casos. |
| PR07 | chNFe | E | PR03 | N | 1-1 | 44 |  | Chave de Acesso da NF-e (vide item 5.4) |
| PR08 | dhRecbto | E | PR03 | D | 1-1 | - |  | Data e hora de processamento Formato = AAAA-MM-DDTHH:MM:SS Preenchido com data e hora da gravação da NF-e no Banco de Dados. Em caso de Rejeição, com data e hora do recebimento do Lote de NF-e enviado. |
| PR09 | nProt | E | PR03 | N | 0-1 | 15 |  | Número do Protocolo da NF-e (vide item 5.6) |
| PR10 | digVal | E | PR03 | C | 0-1 | 28 |  | Digest Value da NF-e processada |

Pág. 46 / 232


<!-- página 47 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  | Utilizado para conferir a integridade da NFe original. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PR11 | cStat | E | PR03 | N | 1-1 | 3 |  | Código do status da resposta para a NF-e (vide item 5.1.1). |
| PR12 | xMotivo | E | PR03 | C | 1-1 | 1-255 |  | Descrição literal do status da resposta para a NF-e. |
| PR13 | Signature | G | PR01 | xml | 0-1 | - |  | Assinatura XML do grupo identificado pelo atributo “Id” A decisão de assinar a mensagem fica a critério da UF interessada. |

4.2.3 Descrição do Processo de Web Service Este método oferece a consulta do resultado do processamento de um lote de NF-e. O aplicativo do Contribuinte deve ser construído de forma a aguardar um tempo mínimo de 15 segundos entre o envio do Lote de NF-e para processamento e a consulta do resultado deste processamento, evitando a obtenção desnecessária do status de erro 105 - "Lote em Processamento".

Deverão ser realizadas as validações e procedimentos que seguem:

4.2.4 Validação do Certificado de Transmissão

| Validação do Certificado Digital do Transmissor (protocolo SSL) |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| A01 | Certificado de Transmissor Inválido: - Certificado de Transmissor inexistente na mensagem - Versão difere "3" - Se informado, Basic Constraint de ser true (não pode ser Certificado de AC) - KeyUsage não define "Autenticação Cliente" | Obrig. | 280 | Rej. |
| A02 | Validade do Certificado (data início e data fim) | Obrig. | 281 | Rej. |
| A03 | Verifica a Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 283 | Rej. |
| A04 | LCR do Certificado de Transmissor - Falta o endereço da LCR (CRL DistributionPoint) - LCR indisponível - LCR inválida | Obrig. | 286 | Rej. |
| A05 | Certificado do Transmissor revogado | Obrig. | 284 | Rej. |
| A06 | Certificado Raiz difere da "ICP-Brasil" | Obrig. | 285 | Rej. |
| A07 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 282 | Rej. |

As validações de A01, A02, A03, A04 e A05 são realizadas pelo protocolo SSL e não precisam ser implementadas. A validação A06 também pode ser realizada pelo protocolo SSL, mas pode falhar se existirem outros certificados digitais de Autoridade Certificadora Raiz que não sejam “ICP- Brasil” no repositório de certificados digitais do servidor de Web Service da SEFAZ.

Pág. 47 / 232


<!-- página 48 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.2.5 Validação Inicial da Mensagem no Web Service

| Validação Inicial da Mensagem no Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| B01 | Tamanho do XML de Dados superior a 500 Kbytes | Obrig. | 214 | Rej. |
| B02 | XML de Dados Mal Formado | Facult. | 243 | Rej. |
| B03 | Verifica se o Serviço está Paralisado Momentaneamente | Obrig. | 108 | Rej. |
| B04 | Verifica se o Serviço está Paralisado sem Previsão | Obrig. | 109 | Rej. |

A mensagem será descartada se o tamanho exceder o limite previsto (500 KB) A aplicação do contribuinte não poderá permitir a geração de mensagem com tamanho superior a 500 KB. Caso isto ocorra, a conexão poderá ser interrompida sem mensagem de erro se o controle do tamanho da mensagem for implementado por configurações do ambiente de rede da SEFAZ (ex.: controle no firewall). No caso do controle de tamanho ser implementado por aplicativo teremos a devolução da mensagem de erro 214.

As unidades federadas que mantêm o Web Service disponível, mesmo quando o serviço estiver paralisado, deverão implementar as verificações 108 e 109. Estas validações poderão ser dispensadas se o Web Service não ficar disponível quando o serviço estiver paralisado.

4.2.6 Validação das informações de controle da chamada ao Web Service

| Validação das informações de controle da chamada ao Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| C01 | Elemento nfeCabecMsg inexistente no SOAP Header | Facult. | 242 | Rej. |
| C02 | Campo cUF inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 409 | Rej. |
| C03 | Verificar se a UF informada no campo cUF é atendida pelo Web Service | Obrig. | 410 | Rej. |
| C04 | Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 411 | Rej. |
| C05 | Versão dos Dados informada é superior à versão vigente | Facult. | 238 | Rej. |
| C06 | Versão dos Dados não suportada | Obrig. | 239 | Rej. |

A informação da versão do leiaute da mensagem e a UF de origem do emissor da NF-e constam no elemento nfeCabecMsg do SOAP Header (para maiores detalhes vide item 3.4.1). A aplicação deverá validar os campos cUF e versaoDados, rejeitando a mensagem recebida em caso de informações inexistentes ou inválidas. O campo versaoDados contém a versão do Schema XML da mensagem contida na área de dados que será utilizado pelo Web Service.

A ocorrência de qualquer erro na validação da área de cabeçalho da mensagem impossibilita o processamento da mensagem contida na área de dados.

4.2.7 Validação da Área de Dados

Pág. 48 / 232


<!-- página 49 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

a) Validação da Forma da Área de Dados

| Validação da Mensagem do Pedido de Consulta de Lote |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| D01 | Verifica Schema XML da Área de Dados | Obrig. | 215 | Rej. |
| D01a | Em caso de Falha de Schema, verificar se existe a tag raiz esperada para mensagem | Facul. | 516 | Rej. |
| D01b | Em caso de Falha de Schema, verificar se existe o atributo versao para a tag raiz da mensagem | Facul. | 517 | Rej. |
| D01c | Em caso de Falha de Schema, verificar se o conteúdo do atributo versao difere do conteúdo da versaoDados informado no SOAPHeader | Facul. | 545 | Rej. |
| D02 | Verifica o uso de prefixo no namespace | Obrig. | 404 | Rej. |
| D03 | XML utiliza codificação diferente de UTF-8 | Obrig. | 402 | Rej. |

As validações D01a, D01b e D01c são de aplicação facultativa e podem ser aplicadas sucessivamente quando ocorrer falha na validação D01 e a SEFAZ entender oportuno informar a divergência entre a versão informada no SOAP Header e a versão da mensagem XML. b) Validação das Regras de Negócio da Consulta Recibo A seguir são realizadas as seguintes validações:

| Validação da Consulta Recibo |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| E01 | Tipo do ambiente da NF-e difere do ambiente do Web Service | Obrig. | 252 | Rej. |
| E02 | UF do Recibo difere da UF do Web Service | Obrig. | 248 | Rej. |
| E02a | Tipo autorizador do recibo diverge do Órgão Autorizador. | Obrig. | 553 | Rej. |
| E03 | - Verifica se o Lote não está na fila de saída, nem na fila de entrada | Obrig. | 106 | Rej. |
| E04 | - Verifica se o Lote não está na fila de resposta, mas está na fila de entrada | Obrig. | 105 | Rej. |
| E05 | CNPJ do transmissor do lote difere do CNPJ do transmissor da consulta | Obrig. | 223 | Rej. |

4.2.8 Final do Processamento A mensagem de retorno poderá ser:

• Lote processado - cStat=104, com os resultados individuais de processamento das NF-e; • Lote em processamento – cStat=105, o aplicativo do contribuinte deverá fazer uma nova consulta; • Lote não localizado - cStat=106, o aplicativo do contribuinte deverá providenciar o reenvio da mensagem;

Pág. 49 / 232


<!-- página 50 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• Recibo ou CNPJ do requisitante com problemas - cStat= 248 ou 223, o aplicativo do contribuinte deverá sanar o problema;

4.2.9 Canal de Comunicação com Contribuinte A SEFAZ poderá utilizar este serviço como canal de comunicação com o emissor da NF-e. A aplicação deverá verificar se existe alguma mensagem para o emissor, se existir a mensagem será disponibilizada para o contribuinte.

Pág. 50 / 232


<!-- página 51 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.3 Web Service – NfeCancelamento2

Cancelamento de NF-e

<!-- figura 60d010de8ffe -->

> **[Figura, página 51, descrita em texto a partir da imagem]**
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

Função: serviço destinado ao atendimento de solicitações de cancelamento de Notas Fiscais Eletrônicas. Processo: síncrono. Método: nfeCancelamentoNF2

4.3.1 Leiaute Mensagem de Entrada Entrada: Estrutura XML contendo a mensagem de solicitação de cancelamento. Schema XML: cancNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CP01 | cancNFe | Raiz | - | - | - | - |  | TAG raiz |
| CP02 | versao | A | CP01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| CP03 | infCanc | G | CP01 | - | 1-1 | - |  | Dados do Pedido - TAG a ser assinada |
| CP04 | Id | ID | CP03 | C | 1-1 | 46 |  | Identificador da TAG a ser assinada Informar a chave de acesso precedida do literal “ID” |
| CP05 | tpAmb | E | CP03 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 - Homologação |
| CP06 | xServ | E | CP03 | C | 1-1 | 8 |  | Serviço solicitado ‘CANCELAR’ |
| CP07 | chNFe | E | CP03 | N | 1-1 | 44 |  | Chave de acesso da NF-e (vide item 5.4) |
| CP08 | nProt | E | CP03 | N | 1-1 | 15 |  | Informar o número do Protocolo de Autorização da NF-e a ser Cancelada (vide item 5.4). |
| CP09 | xJust | E | CP03 | C | 1-1 | 15- 255 |  | Informar a justificativa do cancelamento |
| CP10 | Signature | E | CP01 | xml | 1-1 | - |  | Assinatura XML do grupo identificado pelo atributo “Id” |

4.3.2 Leiaute Mensagem de Retorno

Pág. 51 / 232


<!-- página 52 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Retorno: Estrutura XML contendo a mensagem do resultado da solicitação de cancelamento: Schema XML: retCancNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CR01 | retCancNFe | Raiz | - | - | - | - |  | TAG raiz da Resposta |
| CR02 | versao | A | CR01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| CR03 | infCanc | G | CR01 | - | 1-1 | - |  | Dados da resposta - TAG a ser assinada |
| CR04 | Id | ID | CR03 | C | 0-1 | - |  | Identificador da TAG a ser assinada, somente precisa ser informado se a UF assinar a resposta. Em caso de assinatura da resposta pela SEFAZ preencher o campo com o Nro do Protocolo, precedido com o literal “ID” |
| CR05 | tpAmb | E | CR03 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 – Homologação |
| CR06 | verAplic | E | CR03 | C | 1-1 | 1-20 |  | Versão do Aplicativo que processou o pedido |
|  |  |  |  |  |  |  |  | de cancelamento. |
|  |  |  |  |  |  |  |  | A versão deve ser iniciada com a sigla da UF |
|  |  |  |  |  |  |  |  | nos casos de WS próprio ou a sigla SCAN, |
|  |  |  |  |  |  |  |  | SVAN ou SVRS nos demais casos. |
| CR07 | cStat | E | CR03 | N | 1-1 | 3 |  | Código do status da resposta (vide item 5.1.1). |
| CR08 | xMotivo | E | CR03 | C | 1-1 | 1-255 |  | Descrição literal do status da resposta. |
| CR08a | cUF | E | CR03 | N | 1-1 | 2 |  | Código da UF que atendeu a solicitação. |
| Os campos a seguir são obrigatórios no caso de homologação de cancelamento cStat=101. |  |  |  |  |  |  |  |  |
| Os campos de dhRecbto e nProt não serão preenchidos em caso de erro. |  |  |  |  |  |  |  |  |
| CR09 | chNFe | E | CR03 | N | 0-1 | 44 |  | Chave de Acesso da NF-e. |
| CR10 | dhRecbto | E | CR03 | D | 0-1 | - |  | Data e hora de processamento Formato = AAAA-MM-DDTHH:MM:SS Preenchido com data e hora da homologação do Pedido. |
| CR11 | nProt | E | CR03 | N | 0-1 | 15 |  | Número do Protocolo de Cancelamento (vide item 5.6). O controle de numeração de Protocolo será único para todos os serviços. |
| CR12 | Signature | G | CR01 | xml | 0-1 | - |  | Assinatura XML do grupo identificado pelo atributo “Id” A decisão de assinar a mensagem fica a critério da UF interessada. |

4.3.3 Descrição do Processo de Web Service Este método é responsável por receber as solicitações referentes ao cancelamento de NF-e. Ao receber a solicitação do transmissor, a aplicação do Portal da Secretaria de Fazenda Estadual realiza o processamento da solicitação e devolve o resultado do processamento para o aplicativo do mesmo.

A mensagem de solicitação de cancelamento de NF-e é um documento eletrônico e deve ser assinado digitalmente pelo emitente da NF-e. Deverão ser realizadas as validações e procedimentos que seguem.

4.3.4 Validação do Certificado de Transmissão

Validação do Certificado Digital do Transmissor (protocolo SSL)

Pág. 52 / 232


<!-- página 53 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Regra de Validação | Crítica | Msg | Efeito |
| --- | --- | --- | --- | --- |
| A01 | Certificado de Transmissor Inválido: - Certificado de Transmissor inexistente na mensagem - Versão difere "3" - Se informado, Basic Constraint de ser true (não pode ser Certificado de AC) - KeyUsage não define "Autenticação Cliente" | Obrig. | 280 | Rej. |
| A02 | Validade do Certificado (data início e data fim) | Obrig. | 281 | Rej. |
| A03 | Verifica a Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 283 | Rej. |
| A04 | LCR do Certificado de Transmissor - Falta o endereço da LCR (CRL DistributionPoint) - LCR indisponível - LCR inválida | Obrig. | 286 | Rej. |
| A05 | Certificado do Transmissor revogado | Obrig. | 284 | Rej. |
| A06 | Certificado Raiz difere da "ICP-Brasil" | Obrig. | 285 | Rej. |
| A07 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 282 | Rej. |

As validações de A01, A02, A03, A04 e A05 são realizadas pelo protocolo SSL e não precisam ser implementadas. A validação A06 também pode ser realizada pelo protocolo SSL, mas pode falhar se existirem outros certificados digitais de Autoridade Certificadora Raiz que não sejam “ICP-Brasil” no repositório de certificados digitais do servidor de Web Service da SEFAZ.

4.3.5 Validação Inicial da Mensagem no Web Service

| Validação Inicial da Mensagem no Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| B01 | Tamanho do XML de Dados superior a 500 Kbytes | Obrig. | 214 | Rej. |
| B02 | XML de Dados Mal Formado | Facult. | 243 | Rej. |
| B03 | Verifica se o Serviço está Paralisado Momentaneamente | Obrig. | 108 | Rej. |
| B04 | Verifica se o Serviço está Paralisado sem Previsão | Obrig. | 109 | Rej. |

A mensagem será descartada se o tamanho exceder o limite previsto (500 KB) A aplicação do contribuinte não poderá permitir a geração de mensagem com tamanho superior a 500 KB. Caso isto ocorra, a conexão poderá ser interrompida sem mensagem de erro se o controle do tamanho da mensagem for implementado por configurações do ambiente de rede da SEFAZ (ex.: controle no firewall). No caso do controle de tamanho ser implementado por aplicativo teremos a devolução da mensagem de erro 214.

As unidades federadas que mantêm o Web Service disponível, mesmo quando o serviço estiver paralisado, deverão implementar as verificações 108 e 109. Estas validações poderão ser dispensadas se o Web Service não ficar disponível quando o serviço estiver paralisado.

Pág. 53 / 232


<!-- página 54 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.3.6 Validação das informações de controle da chamada ao Web Service

| Validação das informações de controle da chamada ao Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| C01 | Elemento nfeCabecMsg inexistente no SOAP Header | Facult. | 242 | Rej. |
| C02 | Campo cUF inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 409 | Rej. |
| C03 | Verificar se a UF informada no campo cUF é atendida pelo WebService | Obrig. | 410 | Rej. |
| C04 | Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 411 | Rej. |
| C05 | Versão dos Dados informada é superior à versão vigente | Facult. | 238 | Rej. |
| C06 | Versão dos Dados não suportada | Obrig. | 239 | Rej. |

A informação da versão do leiaute da mensagem e a UF de origem do emissor da NF-e constam no elemento nfeCabecMsg do SOAP Header (para maiores detalhes vide item 3.4.1). A aplicação deverá validar os campos cUF e versaoDados, rejeitando o lote recebido em caso de informações inexistentes ou inválidas. O campo versaoDados contém a versão do Schema XML da mensagem contida na área de dados que será utilizado pelo Web Service.

4.3.7 Validação da Área de Dados a) Validação da Forma da Área de Dados

| Validação da Mensagem do Pedido de Cancelamento da NF-e |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| D01 | Verifica Schema XML da Área de Dados | Obrig. | 215 | Rej. |
| D01a | Em caso de Falha de Schema, verificar se existe a tag raiz esperada para mensagem | Facul. | 516 | Rej. |
| D01b | Em caso de Falha de Schema, verificar se existe o atributo versao para a tag raiz da mensagem | Facul. | 517 | Rej. |
| D01c | Em caso de Falha de Schema, verificar se o conteúdo do atributo versao difere do conteúdo da versaoDados informado no SOAPHeader | Facul. | 545 | Rej. |
| D02 | Verifica o uso de prefixo no namespace | Obrig. | 404 | Rej. |
| D03 | XML utiliza codificação diferente de UTF-8 | Obrig. | 402 | Rej. |

As validações D01a, D01b e D01c são de aplicação facultativa e podem ser aplicadas sucessivamente quando ocorrer falha na validação D01 e a SEFAZ entender oportuno informar a divergência entre a versão informada no SOAP Header e a versão da mensagem XML. b) Validação do Certificado Digital utilizado na Assinatura

Validação do Certificado Digital utilizado na Assinatura Digital

Pág. 54 / 232


<!-- página 55 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Regra de Validação | Aplic. | Msg | Efeito |
| --- | --- | --- | --- | --- |
| E01 | Certificado de Assinatura inválido: - Certificado de Assinatura inexistente na mensagem (*validado também pelo Schema) - Versão difere "3" - Se informado, Basic Constraint deve ser true (não pode ser Certificado de AC) - KeyUsage não define "Assinatura Digital" e “Não Recusa” | Obrig. | 290 | Rej. |
| E02 | Validade do Certificado (data início e data fim) | Obrig. | 291 | Rej. |
| E03 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 292 | Rej. |
| E04 | Verifica Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 293 | Rej. |
| E05 | LCR do Certificado de Assinatura: - Falta o endereço da LCR (CRLDistributionPoint) - Erro no acesso a LCR | Obrig. | 296 | Rej. |
| E06 | Certificado de Assinatura revogado | Obrig. | 294 | Rej. |
| E07 | Certificado Raiz difere da “ICP-Brasil” | Obrig. | 295 | Rej. |

c) Validação da Assinatura Digital

| Validação da Assinatura Digital |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| F01 | Assinatura difere do padrão do Projeto: - Não assinado o atributo "Id" (falta "Reference URI" na assinatura) (*validado também pelo Schema) - Faltam os "Transform Algorithm" previstos na assinatura ("C14N" e "Enveloped") Estas validações são implementadas pelo Schema XML da Signature | Obrig. | 298 | Rej. |
| F02 | Valor da assinatura (SignatureValue) difere do valor calculado | Obrig. | 297 | Rej. |
| F03 | CNPJ-Base do Emitente difere do CNPJ-Base do Certificado Digital | Obrig. | 213 | Rej. |

d) Validação das Regras de Negócio do Cancelamento de NF-e

| Pedido de cancelamento de NF-e – Regras de Negócios |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| H01 | Tipo do ambiente da NF-e difere do ambiente do Web Service | Obrig. | 252 | Rej. |
| H02 | UF da Chave de Acesso difere da UF do Web Service | Obrig. | 249 | Rej. |
| H02c | Campo Id inválido: conteúdo informado difere da concatenação dos campos correspondentes | Obrig. | 502 | Rej |
| H03 | Chave de Acesso: Dígito Verificador inválido | Obrig. | 236 | Rej. |
| H04 | Acesso Cadastro Contribuinte: - Verificar Emitente não autorizado a emitir NF-e | Obrig. | 203 | Rej. |
| H05 | - Verificar Situação Fiscal irregular do Emitente | Obrig. | 240 | Rej. |

Pág. 55 / 232


<!-- página 56 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| H06 | Acesso BD NFE (Chave: Ano, CNPJ Emit, Modelo, Série, Nro): - Verificar se NF-e não existe | Obrig. | 217 | Rej. |
| --- | --- | --- | --- | --- |
| H07 | - “Código Numérico” informado na Chave de Acesso é diferente do existente no BD | Obrig. | 216 | Rej. |
| H07a | “Mês de Emissão” informado na Chave de Acesso difere do “Mês de Emissão” da NF-e | Obrig. | 561 | Rej. |
| H08 | - Verificar se NF-e já está Denegada | Obrig. | 205 | Rej. |
| H09 | - Verificar se NF-e já está Cancelada | Obrig. | 420 | Rej. |
| H10 | - Verificar NF-e autorizada há mais de 7 dias (168 horas) | Obrig. | 220 | Rej. |
| H11 | - Verificar se o número Protocolo informado difere do nro. Protocolo da NF-e | Obrig. | 222 | Rej. |
| H12 | - Verificar recebimento da NF-e pelo Destinatário* | Obrig. | 221 | Rej. |
| H13 | - Verificar registro de Circulação de Mercadoria | Obrig. | 219 | Rej. |

* Obs. A regra de validação H12 será implementada oportunamente. O cancelamento só poderá ser realizado nota a nota e para cada cancelamento homologado é criado um novo protocolo de status para NF-e, com a atribuição de um número de protocolo único (vide item 5.6).

4.3.8 Final do Processamento No caso de homologação do Cancelamento retornar o cStat = 101.

Pág. 56 / 232


<!-- página 57 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.4 Web Service – NfeInutilizacao2

Inutilização de numeração de NF-e

<!-- figura e662dc5e40a4 -->

> **[Figura, página 57, descrita em texto a partir da imagem]**
>
> Fluxo: Inutilização de Numeração (NfeInutilizacao)
>
> Participantes: **Contribuinte** (Client NFe) e **Secretaria de Fazenda Estadual** (Web Service `NfeInutilizacao`, método `nfeInutilizacaoNF`, e Aplicação NF-e, com o bloco "Inutilização").
>
> 1. Client NFe → Web Service `NfeInutilizacao`, método `nfeInutilizacaoNF`: Inutilização de Numeração
> 2. Web Service → Aplicação NF-e, bloco "Inutilização": `Proc.` (com um documento de entrada)
> 3. Aplicação NF-e → Web Service: `Ret` (com um documento de retorno)
> 4. Web Service → Client NFe: Retorno

Contribuinte

Secretaria de Fazenda Estadual

Web Service: NfeInutilizacao

Proc.

|  | Inutilização de Numeração |  |
| --- | --- | --- |
|  | Retorno |  |

|  | Inutilizacao Inutilização |
| --- | --- |

nfeInutilizacaoNF

Ret

Client NFe

Aplicação NF-e

Função: serviço destinado ao atendimento de solicitações de inutilização de numeração. Processo: síncrono. Método: nfeInutilizacaoNF2

4.4.1 Leiaute Mensagem de Entrada Entrada: Estrutura XML contendo a mensagem de solicitação de inutilização. Schema XML: inutNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DP01 | inutNFe | Raiz | - | - | - | - |  | TAG raiz |
| DP02 | versao | A | DP01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| DP03 | infInut | G | DP01 | - | 1-1 | - |  | Dados do Pedido |
|  |  |  |  |  |  |  |  | TAG a ser assinada |
| DP04 | Id | ID | DP03 | C | 1-1 | 43 |  | Identificador da TAG a ser assinada formada com Código da UF + Ano (2 posições) + CNPJ + modelo + série + nro inicial e nro final precedida do literal “ID” |
| DP05 | tpAmb | E | DP03 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 - Homologação |
| DP06 | xServ | E | DP03 | C | 1-1 | 10 |  | Serviço solicitado: ‘INUTILIZAR’ |
| DP07 | cUF | E | DP03 | N | 1-1 | 2 |  | Código da UF do solicitante |
| DP08 | ano | E | DP03 | N | 1-1 | 2 |  | Ano de inutilização da numeração |
| DP09 | CNPJ | E | DP03 | C | 1-1 | 14 |  | CNPJ do emitente |
| DP10 | mod | E | DP03 | N | 1-1 | 2 |  | Modelo da NF-e (55) |
| DP11 | serie | E | DP03 | N | 1-1 | 1-3 |  | Série da NF-e |
| DP12 | nNFIni | E | DP03 | N | 1-1 | 1-9 |  | Número da NF-e inicial a ser inutilizada |
| DP13 | nNFFin | E | DP03 | N | 1-1 | 1-9 |  | Número da NF-e final a ser inutilizada |
| DP14 | xJust | E | DP03 | C | 1-1 | 15- 255 |  | Informar a justificativa do pedido de inutilização |
| DP15 | Signature | G | DP01 | xml | 1-1 | - |  | Assinatura XML do grupo identificado pelo atributo “Id” |

Pág. 57 / 232


<!-- página 58 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.4.2 Leiaute Mensagem de Retorno Retorno: Estrutura XML contendo a mensagem do resultado da solicitação de inutilização: Schema XML: retInutNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DR01 | retInutNFe | Raiz | - | - | - | - |  | TAG raiz da Resposta |
| DR02 | versao | A | DR01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| DR03 | infInut | G | DR01 | - | 1-1 | - |  | Dados da resposta - TAG a ser assinada |
| DR04 | Id | ID | DR03 | C | 0-1 | 17 |  | Identificador da TAG a ser assinada, somente precisa ser informado se a UF assinar a resposta. Em caso de assinatura da resposta pela SEFAZ preencher o campo com o Nro do Protocolo, precedido com o literal “ID”. |
| DR05 | tpAmb | E | DR03 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 – Homologação |
| DR06 | verAplic | E | DR03 | C | 1-1 | 1-20 |  | Versão do Aplicativo que processou o pedido |
|  |  |  |  |  |  |  |  | de inutilização. |
|  |  |  |  |  |  |  |  | A versão deve ser iniciada com a sigla da UF |
|  |  |  |  |  |  |  |  | nos casos de WS próprio ou a sigla SCAN, |
|  |  |  |  |  |  |  |  | SVAN ou SVRS nos demais casos. |
| DR07 | cStat | E | DR03 | N | 1-1 | 3 |  | Código do status da resposta (vide item 5.1.1). |
| DR08 | xMotivo | E | DR03 | C | 1-1 | 1-255 |  | Descrição literal do status da resposta. |
| DR09 | cUF | E | DR03 | N | 1-1 | 2 |  | Código da UF que atendeu a solicitação |
| Os campos a seguir são obrigatórios no caso de homologação da inutilização cStat=102. |  |  |  |  |  |  |  |  |
| Os campos de dhRecbto e nProt não serão preenchidos em caso de erro |  |  |  |  |  |  |  |  |
| DR10 | ano | E | DR03 | N | 0-1 | 2 |  | Ano de inutilização da numeração |
| DR11 | CNPJ | E | DR03 | C | 0-1 | 14 |  | CNPJ do emitente |
| DR12 | mod | E | DR03 | N | 0-1 | 2 |  | Modelo da NF-e |
| DR13 | serie | E | DR03 | N | 0-1 | 1-3 |  | Série da NF-e |
| DR14 | nNFIni | E | DR03 | N | 0-1 | 1-9 |  | Número da NF-e inicial a ser inutilizada |
| DR15 | nNFFin | E | DR03 | N | 0-1 | 1-9 |  | Número da NF-e final a ser inutilizada |
| DR16 | dhRecbto | E | DR03 | D | 0-1 | - |  | Data e hora de processamento Formato = AAAA-MM-DDTHH:MM:SS Preenchido com data e hora da gravação no Banco de Dados em caso de Confirmação. Em caso de Rejeição, com data e hora do recebimento do Pedido. |
| DR17 | nProt | E | DR03 | N | 0-1 | 15 |  | Número do Protocolo de Inutilização (vide item 5.4). |
| DR18 | Signature | G | DR01 | xml | 0-1 | - |  | Assinatura XML do grupo identificado pelo atributo “Id” A decisão de assinar a mensagem fica a critério da UF interessada. |

4.4.3 Descrição do Processo de Web Service Este método será responsável por receber as solicitações referentes à inutilização de faixas de numeração de notas fiscais eletrônicas. Ao receber a solicitação, a aplicação NFE realiza o processamento da solicitação e devolve o resultado do processamento para o aplicativo do transmissor.

Pág. 58 / 232


<!-- página 59 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A mensagem de pedido de inutilização de numeração de NF-e é um documento eletrônico e deve ser assinado digitalmente pelo emitente da NF-e.

Deverão ser realizadas as validações e procedimentos que seguem.

4.4.4 Validação do Certificado de Transmissão

| Validação do Certificado Digital do Transmissor (protocolo SSL) |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| A01 | Certificado de Transmissor Inválido: - Certificado de Transmissor inexistente na mensagem - Versão difere "3" - Se informado, Basic Constraint de ser true (não pode ser Certificado de AC) - KeyUsage não define "Autenticação Cliente" | Obrig. | 280 | Rej. |
| A02 | Validade do Certificado (data início e data fim) | Obrig. | 281 | Rej. |
| A03 | Verifica a Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 283 | Rej. |
| A04 | LCR do Certificado de Transmissor - Falta o endereço da LCR (CRL DistributionPoint) - LCR indisponível - LCR inválida | Obrig. | 286 | Rej. |
| A05 | Certificado do Transmissor revogado | Obrig. | 284 | Rej. |
| A06 | Certificado Raiz difere da "ICP-Brasil" | Obrig. | 285 | Rej. |
| A07 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 282 | Rej. |

As validações de A01, A02, A03, A04 e A05 são realizadas pelo protocolo SSL e não precisam ser implementadas. A validação A06 também pode ser realizada pelo protocolo SSL, mas pode falhar se existirem outros certificados digitais de Autoridade Certificadora Raiz que não sejam “ICP-Brasil” no repositório de certificados digitais do servidor de Web Service da SEFAZ.

4.4.5 Validação Inicial da Mensagem no Web Service

| Validação Inicial da Mensagem no Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| B01 | Tamanho do XML de Dados superior a 500 Kbytes | Obrig. | 214 | Rej. |
| B02 | XML de Dados Mal Formado | Facult. | 243 | Rej. |
| B03 | Verifica se o Serviço está Paralisado Momentaneamente | Obrig. | 108 | Rej. |
| B04 | Verifica se o Serviço está Paralisado sem Previsão | Obrig. | 109 | Rej. |

A mensagem será descartada se o tamanho exceder o limite previsto (500 KB) A aplicação do contribuinte não poderá permitir a geração de mensagem com tamanho superior a 500 KB. Caso isto ocorra, a conexão poderá ser interrompida sem mensagem de erro se o controle do tamanho da mensagem for implementado por configurações do ambiente de rede da SEFAZ (ex.: controle no firewall). No caso do controle de tamanho ser implementado por aplicativo teremos a devolução da mensagem de erro 214.

Pág. 59 / 232


<!-- página 60 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

As unidades federadas que mantêm o Web Service disponível, mesmo quando o serviço estiver paralisado, deverão implementar as verificações 108 e 109. Estas validações poderão ser dispensadas se o Web Service não ficar disponível quando o serviço estiver paralisado.

4.4.6 Validação das informações de controle da chamada ao Web Service

| Validação das informações de controle da chamada ao Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| C01 | Elemento nfeCabecMsg inexistente no SOAP Header | Facult. | 242 | Rej. |
| C02 | Campo cUF inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 409 | Rej. |
| C03 | Verificar se a UF informada no campo cUF é atendida pelo Web Service | Obrig. | 410 | Rej. |
| C04 | Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 411 | Rej. |
| C05 | Versão dos Dados informada é superior à versão vigente | Facult. | 238 | Rej. |
| C06 | Versão dos Dados não suportada | Obrig. | 239 | Rej. |

A informação da versão do leiaute da mensagem e a UF de origem do emissor da NF-e constam no elemento nfeCabecMsg do SOAP Header (para maiores detalhes vide item 3.4.1). A aplicação deverá validar os campos cUF e versaoDados, rejeitando o lote recebido em caso de informações inexistentes ou inválidas. O campo versaoDados contém a versão do Schema XML da mensagem contida na área de dados que será utilizado pelo Web Service.

4.4.7 Validação da Área de Dados a) Validação da Forma da Área de Dados

| Validação da Mensagem do Pedido de Inutilização de numeração de NF-e. |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| D01 | Verifica Schema XML da Área de Dados | Obrig. | 215 | Rej. |
| D01a | Em caso de Falha de Schema, verificar se existe a tag raiz esperada para mensagem | Facul. | 516 | Rej. |
| D01b | Em caso de Falha de Schema, verificar se existe o atributo versao para a tag raiz da mensagem | Facul. | 517 | Rej. |
| D01c | Em caso de Falha de Schema, verificar se o conteúdo do atributo versao difere do conteúdo da versaoDados informado no SOAPHeader | Facul. | 545 | Rej. |
| D02 | Verifica o uso de prefixo no namespace | Obrig. | 404 | Rej. |
| D03 | XML utiliza codificação diferente de UTF-8 | Obrig. | 402 | Rej. |

As validações D01a, D01b e D01c são de aplicação facultativa e podem ser aplicadas sucessivamente quando ocorrer falha na validação D01 e a SEFAZ entender oportuno informar a divergência entre a versão informada no SOAP Header e a versão da mensagem XML.

Pág. 60 / 232


<!-- página 61 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

b) Validação do Certificado Digital utilizado na Assinatura

| Validação do Certificado Digital utilizado na Assinatura Digital |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| E01 | Certificado de Assinatura inválido: - Certificado de Assinatura inexistente na mensagem (*validado também pelo Schema) - Versão difere "3" - Se informado, Basic Constraint deve ser true (não pode ser Certificado de AC) - KeyUsage não define "Assinatura Digital" e “Não Recusa” | Obrig. | 290 | Rej. |
| E02 | Validade do Certificado (data início e data fim) | Obrig. | 291 | Rej. |
| E03 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 292 | Rej. |
| E04 | Verifica Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 293 | Rej. |
| E05 | LCR do Certificado de Assinatura: - Falta o endereço da LCR (CRLDistributionPoint) - Erro no acesso a LCR | Obrig. | 296 | Rej. |
| E06 | Certificado de Assinatura revogado | Obrig. | 294 | Rej. |
| E07 | Certificado Raiz difere da “ICP-Brasil” | Obrig. | 295 | Rej. |

c) Validação da Assinatura Digital

| Validação da Assinatura Digital |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| F01 | Assinatura difere do padrão do Projeto: - Não assinado o atributo "Id" (falta "Reference URI" na assinatura) (*validado também pelo Schema) - Faltam os "Transform Algorithm" previstos na assinatura ("C14N" e "Enveloped") Estas validações são implementadas pelo Schema XML da Signature | Obrig. | 298 | Rej. |
| F02 | Valor da assinatura (SignatureValue) difere do valor calculado | Obrig. | 297 | Rej. |
| F03 | CNPJ-Base do Emitente difere do CNPJ-Base do Certificado Digital | Obrig. | 213 | Rej. |

d) Validação das Regras de Negócio da Inutilização de numeração de NF-e

| Pedido de Inutilização de numeração de NF-e – Regras de Negócios |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| I01 | Tipo do ambiente da NF-e difere do ambiente do Web Service | Obrig. | 252 | Rej. |
| I02 | UF do Pedido de inutilização difere da UF do Web Service | Obrig. | 250 | Rej |
| I02a | Na SEFAZ ou SEFAZ VIRTUAL: – Série da NF-e difere da faixa de 0-889 | Obrig. | 266 | Rej |
| I02a1 | No SCAN: – Série da NF-e difere da faixa de 900-999 | Obrig. | 554 | Rej |

Pág. 61 / 232


<!-- página 62 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| I02b | Ano da Inutilização não pode ser superior ao Ano atual | Obrig. | 453 | Rej. |
| --- | --- | --- | --- | --- |
| I02c | Ano da inutilização não pode ser inferior a 2006 | Obrig. | 454 | Rej. |
| I03 | Número da Faixa Inicial maior do que o número Final | Obrig. | 224 | Rej |
| I04 | Quantidade máxima de numeração a inutilizar ultrapassa o limite (1.000 números) | Obrig. | 201 | Rej |
| I04.a | Campo Id inválido: conteúdo informado difere da concatenação dos campos correspondentes | Obrig. | 502 | Rej. |
| I05 | Acesso Cadastro Contribuinte: - Verificar Emitente não autorizado a emitir NF-e | Obrig. | 203 | Rej |
| I06 | - Verificar Situação Fiscal irregular do Emitente | Obrig. | 240 | Rej |
| I07 | Acesso BD NFE-Inutilização (Chave: Ano, CNPJ Emit, Modelo, Série, nNFIni, nNFFin): - Verificar se já existe um Pedido de inutilização igual | Obrig. | 563 | Rej |
| I07a | - Verificar se algum Nro da Faixa de Inutilização atual pertence a uma faixa anterior | Obrig. | 256 | Rej |
| I08 | Acesso BD NFE (Chave: Ano, CNPJ Emit, Modelo, Série, Nro): - Verificar se existe NF-e utilizada na faixa de inutilização solicitada | Obrig. | 241 | Rej |

Para cada inutilização de numeração de NF-e homologada é criado um novo protocolo de status para NF-e, com a atribuição de um número de protocolo único (vide item 5.6).

4.4.8 Final do Processamento No caso de homologação da Inutilização retornar o cStat = 102.

Pág. 62 / 232


<!-- página 63 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.5 Web Service – NfeConsulta2 Protocolo

Consulta situação atual da NF-e

<!-- figura 4dc55dcac7d4 -->

> **[Figura, página 63, descrita em texto a partir da imagem]**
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

Função: serviço destinado ao atendimento de solicitações de consulta da situação atual da NF-e na Base de Dados do Portal da Secretaria de Fazenda Estadual. Processo: síncrono. Método: nfeConsultaNF2

4.5.1 Leiaute Mensagem de Entrada Entrada: Estrutura XML contendo a chave de acesso da NF-e. Schema XML: consSitNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EP01 | conSitNFe | Raiz | - | - | - | - |  | TAG raiz |
| EP02 | versao | A | EP01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| EP03 | tpAmb | E | EP01 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 - Homologação |
| EP04 | xServ | E | EP01 | C | 1-1 | 9 |  | Serviço solicitado ‘CONSULTAR’ |
| EP05 | chNFe | E | EP01 | N | 1-1 | 44 |  | Chave de Acesso da NF-e. |

4.5.2 Leiaute Mensagem de Retorno Retorno: Estrutura XML contendo a mensagem do resultado da consulta de protocolo: Schema XML: retConsSitNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ER01 | retConsSitNFe | Raiz | - | - | - | - |  | TAG raiz da Resposta |
| ER02 | versao | A | ER01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| ER03 | tpAmb | E | ER01 | N | 1-1 | 1 |  | Identificação do Ambiente: |

Pág. 63 / 232


<!-- página 64 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  | 1 – Produção / 2 – Homologação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ER04 | verAplic | E | ER01 | C | 1-1 | 1-20 |  | Versão do Aplicativo que processou a consulta. |
|  |  |  |  |  |  |  |  | A versão deve ser iniciada com a sigla da UF |
|  |  |  |  |  |  |  |  | nos casos de WS próprio ou a sigla SCAN, |
|  |  |  |  |  |  |  |  | SVAN ou SVRS nos demais casos. |
| ER05 | cStat | E | ER01 | N | 1-1 | 3 |  | Código do status da resposta. |
| ER06 | xMotivo | E | ER01 | C | 1-1 | 1-255 |  | Descrição literal do status da resposta. |
| ER07 | cUF | E | ER01 | N | 1-1 | 2 |  | Código da UF que atendeu a solicitação. |
| EP07a | chNFe | E | ER01 | N | 1-1 | 44 |  | Chave de Acesso da NF-e consultada. |
| ER08 | protNFe | CG | ER01 | xml | 0-1 | - |  | Protocolo de autorização ou denegação de uso do NF-e (vide item 4.2.2). Informar se localizado uma NF-e com cStat = 100 (uso autorizado) ou 110 (uso denegado). |
| ER09 | retCancNFe | CG | ER01 | xml | 0-1 | - |  | Protocolo de homologação de cancelamento de NF-e (vide item 4.3.2). Informar se localizado uma NF-e com cStat = 101 (cancelado). |

4.5.3 Descrição do Processo de Web Service Este método será responsável por receber as solicitações referentes à consulta de situação de notas fiscais eletrônicas enviadas para as Secretarias de Fazendas Estaduais. Seu acesso é permitido apenas pela chave única de identificação da nota fiscal.

O aplicativo do contribuinte envia a solicitação para o Web Service da Secretaria de Fazenda Estadual. Ao receber a solicitação a aplicação do Portal da Secretaria de Fazenda Estadual processará a solicitação de consulta, validando a Chave de Acesso da NF-e, e retornará mensagem contendo a situação atual da NF-e na Base de Dados.

Deverão ser realizadas as validações e procedimentos que seguem.

4.5.4 Validação do Certificado de Transmissão

| Validação do Certificado Digital do Transmissor (protocolo SSL) |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| A01 | Certificado de Transmissor Inválido: - Certificado de Transmissor inexistente na mensagem - Versão difere "3" - Se informado, Basic Constraint de ser true (não pode ser Certificado de AC) - KeyUsage não define "Autenticação Cliente" | Obrig. | 280 | Rej. |
| A02 | Validade do Certificado (data início e data fim) | Obrig. | 281 | Rej. |
| A03 | Verifica a Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 283 | Rej. |
| A04 | LCR do Certificado de Transmissor - Falta o endereço da LCR (CRL DistributionPoint) - LCR indisponível - LCR inválida | Obrig. | 286 | Rej. |
| A05 | Certificado do Transmissor revogado | Obrig. | 284 | Rej. |
| A06 | Certificado Raiz difere da "ICP-Brasil" | Obrig. | 285 | Rej. |

Pág. 64 / 232


<!-- página 65 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| A07 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 282 | Rej. |
| --- | --- | --- | --- | --- |

As validações de A01, A02, A03, A04 e A05 são realizadas pelo protocolo SSL e não precisam ser implementadas. A validação A06 também pode ser realizada pelo protocolo SSL, mas pode falhar se existirem outros certificados digitais de Autoridade Certificadora Raiz que não sejam “ICP-Brasil” no repositório de certificados digitais do servidor de Web Service da SEFAZ.

4.5.5 Validação Inicial da Mensagem no Web Service

| Validação Inicial da Mensagem no Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| B01 | Tamanho do XML de Dados superior a 500 Kbytes | Obrig. | 214 | Rej. |
| B02 | XML de Dados Mal Formado | Facult. | 243 | Rej. |
| B03 | Verifica se o Serviço está Paralisado Momentaneamente | Obrig. | 108 | Rej. |
| B04 | Verifica se o Serviço está Paralisado sem Previsão | Obrig. | 109 | Rej. |

A mensagem será descartada se o tamanho exceder o limite previsto (500 KB) A aplicação do contribuinte não poderá permitir a geração de mensagem com tamanho superior a 500 KB. Caso isto ocorra, a conexão poderá ser interrompida sem mensagem de erro se o controle do tamanho da mensagem for implementado por configurações do ambiente de rede da SEFAZ (ex.: controle no firewall). No caso do controle de tamanho ser implementado por aplicativo teremos a devolução da mensagem de erro 214.

As unidades federadas que mantêm o Web Service disponível, mesmo quando o serviço estiver paralisado, deverão implementar as verificações 108 e 109. Estas validações poderão ser dispensadas se o Web Service não ficar disponível quando o serviço estiver paralisado.

4.5.6 Validação das informações de controle da chamada ao Web Service

| Validação das informações de controle da chamada ao Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| C01 | Elemento nfeCabecMsg inexistente no SOAP Header | Facult. | 242 | Rej. |
| C02 | Campo cUF inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 409 | Rej. |
| C03 | Verificar se a UF informada no campo cUF é atendida pelo Web Service | Obrig. | 410 | Rej. |
| C04 | Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 411 | Rej. |
| C05 | Versão dos Dados informada é superior à versão vigente | Facult. | 238 | Rej. |
| C06 | Versão dos Dados não suportada | Obrig. | 239 | Rej. |

A informação da versão do leiaute da mensagem e a UF de origem do emissor da NF-e constam no elemento nfeCabecMsg do SOAP Header (para maiores detalhes vide item 3.4.1). A aplicação deverá validar os campos cUF e versaoDados, rejeitando o lote recebido em caso de informações inexistentes ou inválidas.

Pág. 65 / 232


<!-- página 66 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

O campo versaoDados contém a versão do Schema XML da mensagem contida na área de dados que será utilizado pelo Web Service.

4.5.7 Validação da Área de Dados a) Validação da Forma da Área de Dados

| Validação da Mensagem do Pedido de Consulta de situação de NF-e. |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| D01 | Verifica Schema XML da Área de Dados | Obrig. | 215 | Rej. |
| D01a | Em caso de Falha de Schema, verificar se existe a tag raiz esperada para mensagem | Facul. | 516 | Rej. |
| D01b | Em caso de Falha de Schema, verificar se existe o atributo versao para a tag raiz da mensagem | Facul. | 517 | Rej. |
| D01c | Em caso de Falha de Schema, verificar se o conteúdo do atributo versao difere do conteúdo da versaoDados informado no SOAPHeader | Facul. | 545 | Rej. |
| D02 | Verifica o uso de prefixo no namespace | Obrig. | 404 | Rej. |
| D03 | XML utiliza codificação diferente de UTF-8 | Obrig. | 402 | Rej. |

As validações D01a, D01b e D01c são de aplicação facultativa e podem ser aplicadas sucessivamente quando ocorrer falha na validação D01 e a SEFAZ entender oportuno informar a divergência entre a versão informada no SOAP Header e a versão da mensagem XML.

b) Validação das Regras de Negócios da Consulta a NF-e A seguir são realizadas as seguintes validações:

| Validação do Pedido de Consulta de situação de NF-e – Regras de Negócios |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| J01 | Tipo do ambiente da NF-e difere do ambiente do Web Service | Obrig. | 252 | Rej. |
| J02 | UF da Chave de Acesso difere da UF do Web Service | Obrig. | 226 | Rej. |
| J03 | Acesso BD NFE (Chave: Ano, CNPJ Emit, Modelo, Série, Nro): - Verificar se NF-e não existe | Obrig. | 217 | Rej. |
| J04 | - Verificar se campo “Código Numérico” informado na Chave de Acesso é diferente do existente no BD | Obrig. | 562 | Rej. |
| J05 | - Verificar se campo MM (mês) informado na Chave de Acesso é diferente do existente no BD | Obrig. | 561 | Rej. |

4.5.8 Final do Processamento O processamento do pedido de consulta de status de NF-e pode resultar em uma mensagem de erro ou retornar a situação atual da NF-e consultada. No caso de localização da NF-e retornar o cStat com os valores “100-Autorizado o Uso”, “101-Cancelamento de NF-e Homologado” ou “110-Uso Denegado”.

Pág. 66 / 232


<!-- página 67 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.6 Web Service – NfeStatusServico2

Consulta Status do Serviço

<!-- figura 45844fa484aa -->

> **[Figura, página 67, descrita em texto a partir da imagem]**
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

Função: serviço destinado à consulta do status do serviço prestado pelo Portal da Secretaria de Fazenda Estadual. Processo: síncrono. Método: nfeStatusServicoNF2

4.6.1 Leiaute Mensagem de Entrada Entrada: Estrutura XML para a consulta do status do serviço.

Schema XML: consStatServ_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FP01 | consStatServ | Raiz | - | - | - | - |  | TAG raiz |
| FP02 | versao | A | FP01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| FP03 | tpAmb | E | FP01 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 - Homologação |
| FP04 | cUF | E | FP01 | N | 1-1 | 2 |  | Código da UF consultada |
| FP05 | xServ | E | FP01 | C | 1-1 | 6 |  | Serviço solicitado ‘STATUS’ |

4.6.2 Leiaute Mensagem de Retorno Retorno: Estrutura XML contendo a mensagem do resultado da consulta do status do serviço: Schema XML: retConsStatServ_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FR01 | retConsStatServ | Raiz | - | - | - | - |  | TAG raiz da Resposta |
| FR02 | versao | A | FR01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| FR03 | tpAmb | E | FR01 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 - Homologação |

Pág. 67 / 232


<!-- página 68 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| FR04 | verAplic | E | FR01 | C | 1-1 | 1-20 |  | Versão do Aplicativo que processou a consulta. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  | A versão deve ser iniciada com a sigla da UF |
|  |  |  |  |  |  |  |  | nos casos de WS próprio ou a sigla SCAN, |
|  |  |  |  |  |  |  |  | SVAN ou SVRS nos demais casos. |
| FR05 | cStat | E | FR01 | N | 1-1 | 3 |  | Código do status da resposta. |
| FR06 | xMotivo | E | FR01 | C | 1-1 | 1-60 |  | Descrição literal do status da resposta. |
| FR07 | cUF | E | FR01 | N | 1-1 | 2 |  | Código da UF que atendeu a solicitação |
| FR08 | dhRecbto | E | FR01 | D | 1-1 | - |  | Data e hora de recebimento Formato = AAAA-MM-DDTHH:MM:SS Preenchido com data e hora do recebimento do Pedido. |
| FR09 | tMed | E | FR01 | N | 0-1 | 1-4 |  | Tempo médio de resposta do serviço (em segundos) dos últimos 5 minutos (item 5.7). |
| FR10 | dhRetorno | E | FR01 | D | 0-1 | - |  | Preencher com data e hora previstas para o retorno do Web Service, no formato AAA-MM- DDTHH:MM:SS |
| FR11 | xObs | E | FR01 | C | 0-1 | 1-255 |  | Informações adicionais para o Contribuinte |

4.6.3 Descrição do Processo de Web Service Este método será responsável por receber as solicitações referentes à consulta do status do serviço do Portal da Secretaria de Fazenda Estadual.

O aplicativo do contribuinte envia a solicitação para o Web Service da Secretaria de Fazenda Estadual. Ao receber a solicitação a aplicação do Portal da Secretaria de Fazenda Estadual processará a solicitação de consulta, e retornará mensagem contendo a status do serviço. As Empresas que construírem um aplicativo que se mantenha em "loop" permanente de consulta a este Web Service, devem aguardar um tempo mínimo de 3 minutos entre cada consulta, evitando sobrecarregar desnecessariamente os servidores da SEFAZ. Deverão ser realizadas as validações e procedimentos que seguem.

4.6.4 Validação do Certificado de Transmissão

| Validação do Certificado Digital do Transmissor (protocolo SSL) |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| A01 | Certificado de Transmissor Inválido: - Certificado de Transmissor inexistente na mensagem - Versão difere "3" - Se informado, Basic Constraint de ser true (não pode ser Certificado de AC) - KeyUsage não define "Autenticação Cliente" | Obrig. | 280 | Rej. |
| A02 | Validade do Certificado (data início e data fim) | Obrig. | 281 | Rej. |
| A03 | Verifica a Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 283 | Rej. |
| A04 | LCR do Certificado de Transmissor - Falta o endereço da LCR (CRL DistributionPoint) - LCR indisponível - LCR inválida | Obrig. | 286 | Rej. |
| A05 | Certificado do Transmissor revogado | Obrig. | 284 | Rej. |

Pág. 68 / 232


<!-- página 69 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| A06 | Certificado Raiz difere da "ICP-Brasil" | Obrig. | 285 | Rej. |
| --- | --- | --- | --- | --- |
| A07 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 282 | Rej. |

As validações de A01, A02, A03, A04 e A05 são realizadas pelo protocolo SSL e não precisam ser implementadas. A validação A06 também pode ser realizada pelo protocolo SSL, mas pode falhar se existirem outros certificados digitais de Autoridade Certificadora Raiz que não sejam “ICP-Brasil” no repositório de certificados digitais do servidor de Web Service da SEFAZ.

4.6.5 Validação Inicial da Mensagem no Web Service

| Validação Inicial da Mensagem no Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| B01 | Tamanho do XML de Dados superior a 500 Kbytes | Obrig. | 214 | Rej. |
| B02 | XML de Dados Mal Formado | Facult. | 243 | Rej. |
| B03 | Verifica se o Serviço está Paralisado Momentaneamente | Obrig. | 108 | Rej. |
| B04 | Verifica se o Serviço está Paralisado sem Previsão | Obrig. | 109 | Rej. |

A mensagem será descartada se o tamanho exceder o limite previsto (500 KB) A aplicação do contribuinte não poderá permitir a geração de mensagem com tamanho superior a 500 KB. Caso isto ocorra, a conexão poderá ser interrompida sem mensagem de erro se o controle do tamanho da mensagem for implementado por configurações do ambiente de rede da SEFAZ (ex.: controle no firewall). No caso do controle de tamanho ser implementado por aplicativo teremos a devolução da mensagem de erro 214.

As unidades federadas que mantêm o Web Service disponível, mesmo quando o serviço estiver paralisado, deverão implementar as verificações 108 e 109. Estas validações poderão ser dispensadas se o Web Service não ficar disponível quando o serviço estiver paralisado.

4.6.6 Validação das informações de controle da chamada ao Web Service

| Validação das informações de controle da chamada ao Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| C01 | Elemento nfeCabecMsg inexistente no SOAP Header | Facult. | 242 | Rej. |
| C02 | Campo cUF inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 409 | Rej. |
| C03 | Verificar se a UF informada no campo cUF é atendida pelo Web Service | Obrig. | 410 | Rej. |
| C04 | Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 411 | Rej. |
| C05 | Versão dos Dados informada é superior à versão vigente | Facult. | 238 | Rej. |
| C06 | Versão dos Dados não suportada | Obrig. | 239 | Rej. |

A informação da versão do leiaute da mensagem e a UF de origem do emissor da NF-e constam no elemento nfeCabecMsg do SOAP Header (para maiores detalhes vide item 3.4.1). A aplicação deverá validar os campos cUF e versaoDados, rejeitando o lote recebido em caso de informações inexistentes ou inválidas.

Pág. 69 / 232


<!-- página 70 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

O campo versaoDados contém a versão do Schema XML da mensagem contida na área de dados que será utilizado pelo Web Service.

4.6.7 Validação da Área de Dados a) Validação da Forma da Área de Dados

| Validação da Mensagem da Consulta de Status de Serviço |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| D01 | Verifica Schema XML da Área de Dados | Obrig. | 215 | Rej. |
| D01a | Em caso de Falha de Schema, verificar se existe a tag raiz esperada para mensagem | Facul. | 516 | Rej. |
| D01b | Em caso de Falha de Schema, verificar se existe o atributo versao para a tag raiz da mensagem | Facul. | 517 | Rej. |
| D01c | Em caso de Falha de Schema, verificar se o conteúdo do atributo versao difere do conteúdo da versaoDados informado no SOAPHeader | Facul. | 545 | Rej. |
| D02 | Verifica o uso de prefixo no namespace | Obrig. | 404 | Rej. |
| D03 | XML utiliza codificação diferente de UTF-8 | Obrig. | 402 | Rej. |

As validações D01a, D01b e D01c são de aplicação facultativa e podem ser aplicadas sucessivamente quando ocorrer falha na validação D01 e a SEFAZ entender oportuno informar a divergência entre a versão informada no SOAP Header e a versão da mensagem XML.

b) Validação das Regras de Negócios da Consulta Status de Serviço da NF-e

| Validação do Pedido de Consulta de Status de Serviço – Regras de Negócios |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| K01 | Tipo do ambiente da NF-e difere do ambiente do Web Service | Obrig. | 252 | Rej. |
| K02 | Código da UF consultada difere da UF do Web Service | Obrig. | 289 | Rej. |
| K03 | Verifica se o Servidor de Processamento está Paralisado Momentaneamente | Obrig. | 108 | - |
| K04 | Verifica se o Servidor de Processamento está Paralisado sem Previsão | Obrig. | 109 | - |

4.6.8 Final do Processamento O processamento do pedido de consulta de status de Serviço pode resultar em uma mensagem de erro ou retornar a situação atual do Servidor de Processamento, códigos de situação “107-Serviço em Operação”, “108-Serviço Paralisado Temporariamente” e “109- Serviço Paralisado sem Previsão”. A critério da UF o campo xObs pode ser utilizado para fornecer maiores informações ao contribuinte, como por exemplo: “manutenção programada”, “modificação de versão do aplicativo”, “previsão de retorno”, etc.

Pág. 70 / 232


<!-- página 71 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.7 Web Service – CadConsultaCadastro2

Consulta Cadastro

<!-- figura 52d71fa2bb06 -->

> **[Figura, página 71, descrita em texto a partir da imagem]**
>
> Fluxo: Consulta Cadastro (CadConsultaCadastro)
>
> Participantes: **Contribuinte** (Client NFe) e **Secretaria de Fazenda Estadual** (Web Service `CadConsultaCadastro`, método `consultaCadastro`, e Cadastro de Contribuintes, com o bloco "Consulta").
>
> 1. Client NFe → Web Service `CadConsultaCadastro`, método `consultaCadastro`: Consulta Cadastro
> 2. Web Service → Cadastro de Contribuintes, bloco "Consulta": `Proc.` (com um documento de entrada)
> 3. Cadastro de Contribuintes → Web Service: `Ret` (com um documento de retorno)
> 4. Web Service → Client NFe: Retorno

Contribuinte

Secretaria de Fazenda Estadual

Web Service : CadConsultaCadastro

Proc.

|  | Consulta Cadastro |  |
| --- | --- | --- |
|  | Retorno |  |

|  | Consulta |
| --- | --- |

consultaCadastro

Ret

Client NFe

Cadastro de Contribuintes

Função: Serviço para consultar o cadastro de contribuintes do ICMS da unidade federada. Processo: síncrono. Método: consultaCadastro2

4.7.1 Leiaute da Mensagem de Entrada Entrada: Estrutura XML para consulta ao cadastro de contribuintes ICMS. Schema XML: consCad_v2.00.xsd

| # |  |  | Campo |  |  | Ele |  |  | Pai |  | Tipo |  |  | Ocor. |  |  | Tam. |  |  | Dec. |  |  | Descrição / Observações |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | GP01 |  |  | consCad |  |  | Raiz |  |  | - |  | - |  |  | - |  |  | - |  |  | - |  | TAG raiz da solicitação |  |
| GP02 |  |  | versao |  |  | A |  |  | GP01 |  | N |  |  | 1-1 |  |  | 1-4 |  |  | 2 |  |  | Versão do leiaute |  |
|  | GP03 |  |  | infCons |  |  | G |  |  | GP01 |  | - |  |  | 1-1 |  |  | - |  |  | - |  | Dados da consulta |  |
| GP04 |  |  | xServ |  |  | E |  |  | GP03 |  | C |  |  | 1-1 |  |  | 8 |  |  |  |  |  | Serviço solicitado ‘CONS-CAD’ |  |
| GP05 |  |  | UF |  |  | E |  |  | GP03 |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Sigla da UF consultada, informar 'SU' para SUFRAMA. |  |
| GP06 |  |  | IE |  |  | CE |  |  | GP03 |  | C |  |  | 1-1 |  |  | 2-14 |  |  |  |  |  | Inscrição estadual do contribuinte |  |
| GP07 |  |  | CNPJ |  |  | CE |  |  | GP03 |  | N |  |  | 1-1 |  |  | 3-14 |  |  |  |  |  | CNPJ do contribuinte |  |
| GP08 |  |  | CPF |  |  | CE |  |  | GP03 |  | N |  |  | 1-1 |  |  | 3-11 |  |  | - |  |  | CPF do contribuinte |  |

Pág. 71 / 232


<!-- página 72 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.7.2 Leiaute da Mensagem de Retorno Retorno: Estrutura XML com o retorno da consulta ao cadastro de contribuintes do ICMS. Schema XML: retConsCad_v2.00.xsd

| # |  |  | Campo |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocor. |  |  | Tam. |  |  | Dec. |  |  |  | Descrição / |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Observações |  |  |
|  | GR01 |  |  | retConsCad |  |  | Raiz |  |  | - |  |  | - |  |  | - |  |  | - |  |  | - |  |  | TAG raiz da solicitação |  |  |
| GR02 |  |  | versao |  |  | A |  |  | GR01 |  |  | N |  |  | 1-1 |  |  | 1-4 |  |  | 2 |  |  | Versão do leiaute |  |  |  |
|  | GR03 |  |  | infCons |  |  | G |  |  | GR01 |  |  | - |  |  | 1-1 |  |  | - |  |  | - |  |  | Dados da consulta |  |  |
| GR04 |  |  | verAplic |  |  | E |  |  | GR03 |  |  | C |  |  | 1-1 |  |  | 1-20 |  |  |  |  |  | Versão do Aplicativo que processou a consulta. A versão deve ser iniciada com a sigla da UF nos casos de WS próprio ou a sigla SCAN, SVAN ou SVRS nos demais casos. |  |  |  |
| GR05 |  |  | cStat |  |  | E |  |  | GR03 |  |  | N |  |  | 1-1 |  |  | 3 |  |  |  |  |  | Código do status da resposta. |  |  |  |
| GR06 |  |  | xMotivo |  |  | E |  |  | GR03 |  |  | C |  |  | 1-1 |  |  | 1-255 |  |  |  |  |  | Descrição do Status da resposta. |  |  |  |
| GR06a |  |  | UF |  |  | E |  |  | GP03 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Sigla da UF consultada. |  |  |  |
| GR06b |  |  | IE |  |  | CE |  |  | GP03 |  |  | C |  |  | 1-1 |  |  | 2-14 |  |  |  |  |  | Inscrição estadual consultada |  |  |  |
| GR06c |  |  | CNPJ |  |  | CE |  |  | GP03 |  |  | N |  |  | 1-1 |  |  | 3-14 |  |  |  |  |  | CNPJ consultado |  |  |  |
| GR06d |  |  | CPF |  |  | CE |  |  | GP03 |  |  | N |  |  | 1-1 |  |  | 3-11 |  |  | - |  |  | CPF consultado |  |  |  |
| GR06e |  |  | dhCons |  |  | E |  |  | GR03 |  |  | D |  |  | 1-1 |  |  |  |  |  |  |  |  | Data e hora de processamento da consulta Formato = AAAA-MM- DDTHH:MM:SS |  |  |  |
| GR06f |  |  | cUF |  |  | E |  |  | GR03 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Código da UF que atendeu a solicitação. |  |  |  |
| GR07 |  |  | infCad |  |  | G |  |  | GR03 |  |  | - |  |  | 0-N |  |  | - |  |  | - |  |  |  | Dados da situação |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | cadastral |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Esta estrutura existe |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | somente para as |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | consultas realizadas com |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | sucesso cStat=111, com |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | possibilidade de |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | múltiplas ocorrências |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | (Ex.: consulta por IE de |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | contribuinte com |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Inscrição Única - retorno |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | de todos os |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | estabelecimentos do |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | contribuinte). |  |  |
| GR08 |  |  | IE |  |  | E |  |  | GR07 |  |  | C |  |  | 1-1 |  |  | 2-14 |  |  |  |  |  | Inscrição estadual do contribuinte |  |  |  |
| GR09 |  |  | CNPJ |  |  | CE |  |  | GR07 |  |  | N |  |  | 1-1 |  |  | 3-14 |  |  |  |  |  | CNPJ do contribuinte |  |  |  |
| GR10 |  |  | CPF |  |  | CE |  |  | GR07 |  |  | N |  |  | 1-1 |  |  | 3-11 |  |  |  |  |  | CPF em caso de pessoa física com IE |  |  |  |
| GR11 |  |  | UF |  |  | E |  |  | GR07 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | O campo deve ser preenchido com a sigla da UF de localização do contribuinte. Em algumas situações, a UF de localização pode ser diferente da UF consultada. Ex. IE de contribuinte inscrito |  |  |  |

Pág. 72 / 232


<!-- página 73 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  |  |  |  |  |  |  |  | como Substituto Tributário. |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GR12 | cSit | E | GR07 | N | 1-1 | 1 |  | Situação do contribuinte: 0 - não habilitado; 1 - habilitado. |  |  |
| GR12a | indCredNFe | E | GR07 | N | 1-1 | 1 |  | Indicador de contribuinte credenciado a emitir NF- e. 0 - Não credenciado para emissão da NF-e; 1 - Credenciado; 2 - Credenciado com obrigatoriedade para todas operações; 3 - Credenciado com obrigatoriedade parcial; 4 – a SEFAZ não fornece a informação. Este indicador significa apenas que o contribuinte é credenciado para emitir NF-e na SEFAZ consultada. |  |  |
| GR12b | indCredCTe | E | GR07 | N | 1-1 | 1 |  | Indicador de contribuinte credenciado a emitir CT- e. 0 - Não credenciado para emissão da CT-e; 1 - Credenciado; 2 - Credenciado com obrigatoriedade para todas operações; 3 - Credenciado com obrigatoriedade parcial; 4 – a SEFAZ não fornece a informação. Este indicador significa apenas que o contribuinte é credenciado para emitir CT-e na SEFAZ consultada. |  |  |
| GR13 | xNome | E | GR07 | C | 1-1 | 1-60 |  | Razão Social ou nome do Contribuinte |  |  |
| GR13a | xFant | E | GR07 | C | 0-1 | 1-60 |  | Nome Fantasia |  |  |
| GR14 | xRegApur | E | GR07 | C | 0-1 | 1-60 |  | Regime de Apuração do ICMS do Contribuinte |  |  |
| GR15 | CNAE | E | GR07 | N | 0-1 | 6-7 |  | CNAE principal do contribuinte |  |  |
| GR16 | dIniAtiv | E | GR07 | D | 0-1 |  |  | Data de Início da Atividade do Contribuinte |  |  |
| GR17 | dUltSit | E | GR07 | D | 0-1 |  |  | Data da última modificação da situação cadastral do contribuinte. |  |  |
| GR18 | dBaixa | E | GR07 | D | 0-1 |  |  | Data de ocorrência da baixa do contribuinte. |  |  |
| GR20 | IEUnica | E | GR07 | C | 0-1 | 2-14 |  | IE única, este campo será informado quando o contribuinte possuir IE única. |  |  |
| GR21 | IEAtual | E | GR07 | C | 0-1 | 2-14 |  | IE atual (em caso de IE antiga consultada) |  |  |
| GR22 | ender | G | GR07 |  | 0-1 |  |  |  | Endereço - grupo de |  |
|  |  |  |  |  |  |  |  |  | informações opcionais. |  |
| GR23 | xLgr | E | GR22 | C | 0-1 | 1-255 |  | Nome do Logradouro |  |  |

Pág. 73 / 232


<!-- página 74 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| GR24 | nro | E | GR22 | C | 0-1 | 1-60 |  | Número |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GR25 | xCpl | E | GR22 | C | 0-1 | 1-60 |  | Complemento |
| GR26 | xBairro | E | GR22 | C | 0-1 | 1-60 |  | Nome do Bairro |
| GR27 | cMun | E | GR22 | N | 0-1 | 7 |  | Código do Município do Contribuinte, conforme Tabela do IBGE |
| GR28 | xMun | E | GR22 | C | 0-1 | 1-60 |  | Nome do município |
| GR29 | CEP | E | GR22 | N | 0-1 | 7-8 |  | Código do CEP |

4.7.3 Descrição do Processo de Web Service Este Web Service oferece a consulta pública do cadastro de contribuintes do ICMS de uma unidade federada. O Web Service poderá ser oferecido por qualquer UF, sendo de oferecimento obrigatório para as UF que autorizam a emissão de qualquer espécie de Documento Fiscal eletrônico - DF-e. Apenas as empresas autorizadas a emitir Documentos Fiscais eletrônicos poderão utilizar este serviço. A UF que oferecer o Web Service deverá verificar se o CNPJ da empresa solicitante consta do cadastro nacional de emissores de Documentos Fiscais eletrônicos - DF-e. A identificação da empresa solicitante do serviço será realizada através do CNPJ contido na extensão otherName – OID=2.16.76.1.3.3 do certificado digital utilizado na conexão SSL. Importante ressaltar que este Web Service não tem a mesma disponibilidade dos demais Web Services da NF-e. O aplicativo do contribuinte envia a solicitação para o Web Service da Secretaria de Fazenda Estadual. Ao receber a solicitação a aplicação do Portal da Secretaria de Fazenda Estadual processará a solicitação de consulta, validando o argumento de pesquisa informado (CNPJ ou CPF ou IE), e retornará mensagem contendo a situação cadastral atual do contribuinte no cadastro de contribuintes do ICMS.

Deverão ser realizadas as validações e procedimentos que seguem.

4.7.4 Verificação do Certificado de Transmissão

| Validação do Certificado Digital do Transmissor (protocolo SSL) |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| A01 | Certificado de Transmissor Inválido: - Certificado de Transmissor inexistente na mensagem - Versão difere "3" - Se informado, Basic Constraint de ser true (não pode ser Certificado de AC) - KeyUsage não define "Autenticação Cliente"" | Obrig. | 280 | Rej. |
| A02 | Validade do Certificado (data início e data fim) | Obrig. | 281 | Rej. |

Pág. 74 / 232


<!-- página 75 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| A03 | Verifica a Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 283 | Rej. |
| --- | --- | --- | --- | --- |
| A04 | LCR do Certificado de Transmissor - Falta o endereço da LCR (CRL DistributionPoint) - LCR indisponível - LCR inválida | Obrig. | 286 | Rej. |
| A05 | Certificado do Transmissor revogado | Obrig. | 284 | Rej. |
| A06 | Certificado Raiz difere da "ICP-Brasil" | Obrig. | 285 | Rej. |
| A07 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 282 | Rej. |

As validações de A01, A02, A03, A04 e A05 são realizadas pelo protocolo SSL e não precisam ser implementadas. A validação A06 também pode ser realizada pelo protocolo SSL, mas pode falhar se existirem outros certificados digitais de Autoridade Certificadora Raiz que não sejam “ICP-Brasil” no repositório de certificados digitais do servidor de Web Service da SEFAZ.

4.7.5 Verificação Inicial da Mensagem no Web Service

| Validação Inicial da Mensagem no Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| B01 | Tamanho do XML de Dados superior a 500 Kbytes | Obrig. | 214 | Rej. |
| B02 | XML de Dados Mal Formado | Facult. | 243 | Rej. |
| B02a | XML utiliza codificação diferente de UTF-8 | Facult. | 299 | Rej. |
| B03 | Verifica se o Serviço está Paralisado Momentaneamente | Obrig. | 108 | Rej. |
| B04 | Verifica se o Serviço está Paralisado sem Previsão | Obrig. | 109 | Rej. |

A mensagem será descartada se o tamanho exceder o limite previsto (500 KB) A aplicação do contribuinte não poderá permitir a geração de mensagem com tamanho superior a 500 KB. Caso isto ocorra, a conexão poderá ser interrompida sem mensagem de erro se o controle do tamanho da mensagem for implementado por configurações do ambiente de rede da SEFAZ (ex.: controle no firewall). No caso do controle de tamanho ser implementado por aplicativo teremos a devolução da mensagem de erro 214.

As unidades federadas que mantêm o Web Service disponível, mesmo quando o serviço estiver paralisado, deverão implementar as verificações 108 e 109. Estas validações poderão ser dispensadas se o Web Service não ficar disponível quando o serviço estiver paralisado.

4.7.6 Validação das informações de controle da chamada ao Web Service

| Validação das informações de controle da chamada ao Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| C01 | Elemento nfeCabecMsg inexistente no SOAP Header | Facult. | 242 | Rej. |
| C02 | Campo cUF inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 409 | Rej. |
| C03 | Verificar se a UF informada no campo cUF é atendida pelo Web Service | Obrig. | 410 | Rej. |

Pág. 75 / 232


<!-- página 76 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| C04 | Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 411 | Rej. |
| --- | --- | --- | --- | --- |
| C05 | Versão dos Dados informada é superior à versão vigente | Facult. | 238 | Rej. |
| C06 | Versão dos Dados não suportada | Obrig. | 239 | Rej. |

A informação da versão do leiaute da mensagem e a UF de origem do emissor da NF-e constam no elemento nfeCabecMsg do SOAP Header (para maiores detalhes vide item 3.4.1). A aplicação deverá validar os campos cUF e versaoDados, rejeitando o lote recebido em caso de informações inexistentes ou inválidas. O campo versaoDados contém a versão do Schema XML da mensagem contida na área de dados que será utilizado pelo Web Service.

4.7.7 Validação da Área de Dados a) Validação da Forma da Área de Dados

| Validação da Mensagem do Consulta Cadastro |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| D01 | Verifica Schema XML da Área de Dados | Obrig. | 215 | Rej. |
| D01a | Em caso de Falha de Schema, verificar se existe a tag raiz esperada para mensagem | Facul. | 516 | Rej. |
| D01b | Em caso de Falha de Schema, verificar se existe o atributo versao para a tag raiz da mensagem | Facul. | 517 | Rej. |
| D01c | Em caso de Falha de Schema, verificar se o conteúdo do atributo versao difere do conteúdo da versaoDados informado no SOAPHeader | Facul. | 545 | Rej. |
| D02 | Verifica o uso de prefixo no namespace | Obrig. | 404 | Rej. |
| D03 | XML utiliza codificação diferente de UTF-8 | Obrig. | 402 | Rej. |

As validações D01a, D01b e D01c são de aplicação facultativa e podem ser aplicadas sucessivamente quando ocorrer falha na validação D01 e a SEFAZ entender oportuno informar a divergência entre a versão informada no SOAP Header e a versão da mensagem XML.

b) Validação das Regras de Negócio da Consulta Cadastro

| Validação do Pedido de Consulta Cadastro – Regras de Negócios |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| K01 | UF da consulta difere da UF do Web Service | Obrig. | 265 | Rej. |
| K02 | Acessar Cadastro Contribuintes: Verificar CNPJ Solicitante é emissor de NF-e (Obs. prever a consulta ao cadastro nacional de emissores de NF-e) | Obrig. | 257 | Rej. |
| K03 | Se informado CNPJ: Verificar dígito controle, ou zeros | Obrig. | 258 | Rej. |
| K04 | Se informado CNPJ: Acessar Cadastro Contribuinte por CNPJ Não encontrado Contribuinte | Obrig. | 259 | Rej. |
| K05 | Se informado IE: Verificar dígito controle ou zeros | Obrig. | 260 | Rej. |

Pág. 76 / 232


<!-- página 77 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| K06 | Se informado IE: Acessar Cadastro Contribuinte por IE Não encontrado Contribuinte | Obrig. | 261 | Rej. |
| --- | --- | --- | --- | --- |
| K07 | Se informado CPF: Verificar se a UF fornece consulta por CPF | Obrig. | 262 | Rej. |
| K08 | Se informado CPF: Verificar dígito controle ou zeros | Obrig. | 263 | Rej. |
| K09 | Se informado CPF: Acessar Cadastro Contribuinte por CPF Não encontrado Contribuinte | Obrig. | 264 | Rej. |

4.7.8 Final do Processamento A consulta com sucesso poderá resultar:

• cStat = 111 - consulta cadastro com uma ocorrência; • cStat = 112 - consulta cadastro com mais de uma ocorrência, existe mais de um estabelecimento para o argumento pesquisado - ex.: consulta por IE de contribuinte com diversos estabelecimentos e inscrição estadual única.

Pág. 77 / 232


<!-- página 78 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

5. Web Service – Informações Adicionais

5.1 Regras de validação As regras de validação aplicadas nos Web Service estão agrupadas da seguinte forma:

|  | Grupo |  |  |  | Aplicação |  |
| --- | --- | --- | --- | --- | --- | --- |
| A |  | Validação do Certificado Digital utilizada no protocolo SSL |  | geral |  |  |
| B |  | Validação da Mensagem XML no serviço assíncrono |  | geral |  |  |
| C |  | Validação da área de cabeçalho da Mensagem XML |  | geral |  |  |
| D |  | Validação da área de dados da Mensagem XML |  | geral |  |  |
| E |  | Validação do Certificado Digital utilizada na Assinatura Digital |  | geral |  |  |
| F |  | Validação da Assinatura Digital |  | geral |  |  |
| G |  | Validação da NF-e |  | específica |  |  |
| H |  | Validação do Pedido de Cancelamento de NF-e |  | específica |  |  |
| I |  | Validação do Pedido de Inutilização de numeração de NF-e |  | específica |  |  |
| J |  | Validação do Pedido de Consulta de situação de NF-e |  | específica |  |  |
| K |  | Validação do Pedido de Consulta de Status de Serviço |  | específica |  |  |
| L |  | Validação do Pedido de Consulta de Cadastro de Contribuintes |  | específica |  |  |

As regras do grupo A, B, C, D, E e F são de aplicação geral e aplicadas em todos os Web Services existentes, as regras do grupo G, H, I, J, K e L são específicos de cada Web Sevice existente.

5.1.1 Tabela de Códigos de Erros e Descrições de Mensagens de Erros

| CÓDIGO |  |  | RESULTADO DO PROCESSAMENTO DA SOLICITAÇÃO |  |
| --- | --- | --- | --- | --- |
| 100 |  |  | Autorizado o uso da NF-e |  |
| 101 |  |  | Cancelamento de NF-e homologado |  |
| 102 |  |  | Inutilização de número homologado |  |
| 103 |  |  | Lote recebido com sucesso |  |
| 104 |  |  | Lote processado |  |
| 105 |  |  | Lote em processamento |  |
| 106 |  |  | Lote não localizado |  |
| 107 |  |  | Serviço em Operação |  |
| 108 |  |  | Serviço Paralisado Momentaneamente (curto prazo) |  |
| 109 |  |  | Serviço Paralisado sem Previsão |  |
| 110 |  |  | Uso Denegado |  |
| 111 |  |  | Consulta cadastro com uma ocorrência |  |
| 112 |  |  | Consulta cadastro com mais de uma ocorrência |  |
| CÓDIGO |  |  | MOTIVOS DE NÃO ATENDIMENTO DA SOLICITAÇÃO |  |
| 201 |  |  | Rejeição: O numero máximo de numeração de NF-e a inutilizar ultrapassou o limite |  |
| 202 |  |  | Rejeição: Falha no reconhecimento da autoria ou integridade do arquivo digital |  |
| 203 |  |  | Rejeição: Emissor não habilitado para emissão da NF-e |  |
| 204 |  |  | Rejeição: Duplicidade de NF-e |  |
| 205 |  |  | Rejeição: NF-e está denegada na base de dados da SEFAZ |  |
| 206 |  |  | Rejeição: NF-e já está inutilizada na Base de dados da SEFAZ |  |
| 207 |  |  | Rejeição: CNPJ do emitente inválido |  |
| 208 |  |  | Rejeição: CNPJ do destinatário inválido |  |

Pág. 78 / 232


<!-- página 79 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  | 209 |  |  | Rejeição: IE do emitente inválida |  |
| --- | --- | --- | --- | --- | --- |
|  | 210 |  |  | Rejeição: IE do destinatário inválida |  |
|  | 211 |  |  | Rejeição: IE do substituto inválida |  |
|  | 212 |  |  | Rejeição: Data de emissão NF-e posterior a data de recebimento |  |
|  | 213 |  |  | Rejeição: CNPJ-Base do Emitente difere do CNPJ-Base do Certificado Digital |  |
|  | 214 |  |  | Rejeição: Tamanho da mensagem excedeu o limite estabelecido |  |
|  | 215 |  |  | Rejeição: Falha no schema XML |  |
|  | 216 |  |  | Rejeição: Chave de Acesso difere da cadastrada |  |
|  | 217 |  |  | Rejeição: NF-e não consta na base de dados da SEFAZ |  |
|  | 218 |  |  | Rejeição: NF-e já esta cancelada na base de dados da SEFAZ |  |
|  | 219 |  |  | Rejeição: Circulação da NF-e verificada |  |
|  | 220 |  |  | Rejeição: NF-e autorizada há mais de 7 dias (168 horas) |  |
|  | 221 |  |  | Rejeição: Confirmado o recebimento da NF-e pelo destinatário |  |
|  | 222 |  |  | Rejeição: Protocolo de Autorização de Uso difere do cadastrado |  |
|  | 223 |  |  | Rejeição: CNPJ do transmissor do lote difere do CNPJ do transmissor da consulta |  |
|  | 224 |  |  | Rejeição: A faixa inicial é maior que a faixa final |  |
|  | 225 |  |  | Rejeição: Falha no Schema XML do lote de NFe |  |
|  | 226 |  |  | Rejeição: Código da UF do Emitente diverge da UF autorizadora |  |
|  | 227 |  |  | Rejeição: Erro na Chave de Acesso - Campo Id – falta a literal NFe |  |
|  | 228 |  |  | Rejeição: Data de Emissão muito atrasada |  |
|  | 229 |  |  | Rejeição: IE do emitente não informada |  |
|  | 230 |  |  | Rejeição: IE do emitente não cadastrada |  |
|  | 231 |  |  | Rejeição: IE do emitente não vinculada ao CNPJ |  |
|  | 232 |  |  | Rejeição: IE do destinatário não informada |  |
|  | 233 |  |  | Rejeição: IE do destinatário não cadastrada |  |
|  | 234 |  |  | Rejeição: IE do destinatário não vinculada ao CNPJ |  |
|  | 235 |  |  | Rejeição: Inscrição SUFRAMA inválida |  |
|  | 236 |  |  | Rejeição: Chave de Acesso com dígito verificador inválido |  |
|  | 237 |  |  | Rejeição: CPF do destinatário inválido |  |
|  | 238 |  |  | Rejeição: Cabeçalho - Versão do arquivo XML superior a Versão vigente |  |
|  | 239 |  |  | Rejeição: Cabeçalho - Versão do arquivo XML não suportada |  |
|  | 240 |  |  | Rejeição: Cancelamento/Inutilização - Irregularidade Fiscal do Emitente |  |
|  | 241 |  |  | Rejeição: Um número da faixa já foi utilizado |  |
|  | 242 |  |  | Rejeição: Cabeçalho - Falha no Schema XML |  |
|  | 243 |  |  | Rejeição: XML Mal Formado |  |
|  | 244 |  |  | Rejeição: CNPJ do Certificado Digital difere do CNPJ da Matriz e do CNPJ do Emitente |  |
|  | 245 |  |  | Rejeição: CNPJ Emitente não cadastrado |  |
|  | 246 |  |  | Rejeição: CNPJ Destinatário não cadastrado |  |
|  | 247 |  |  | Rejeição: Sigla da UF do Emitente diverge da UF autorizadora |  |
|  | 248 |  |  | Rejeição: UF do Recibo diverge da UF autorizadora |  |
|  | 249 |  |  | Rejeição: UF da Chave de Acesso diverge da UF autorizadora |  |
|  | 250 |  |  | Rejeição: UF diverge da UF autorizadora |  |
|  | 251 |  |  | Rejeição: UF/Município destinatário não pertence a SUFRAMA |  |
|  | 252 |  |  | Rejeição: Ambiente informado diverge do Ambiente de recebimento |  |
|  | 253 |  |  | Rejeição: Digito Verificador da chave de acesso composta inválida |  |
|  | 254 |  |  | Rejeição: NF-e complementar não possui NF referenciada |  |
|  | 255 |  |  | Rejeição: NF-e complementar possui mais de uma NF referenciada |  |
|  | 256 |  |  | Rejeição: Uma NF-e da faixa já está inutilizada na Base de dados da SEFAZ |  |
|  | 257 |  |  | Rejeição: Solicitante não habilitado para emissão da NF-e |  |
|  | 258 |  |  | Rejeição: CNPJ da consulta inválido |  |
|  | 259 |  |  | Rejeição: CNPJ da consulta não cadastrado como contribuinte na UF |  |
|  | 260 |  |  | Rejeição: IE da consulta inválida |  |

Pág. 79 / 232


<!-- página 80 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  | 261 |  |  | Rejeição: IE da consulta não cadastrada como contribuinte na UF |  |
| --- | --- | --- | --- | --- | --- |
|  | 262 |  |  | Rejeição: UF não fornece consulta por CPF |  |
|  | 263 |  |  | Rejeição: CPF da consulta inválido |  |
|  | 264 |  |  | Rejeição: CPF da consulta não cadastrado como contribuinte na UF |  |
|  | 265 |  |  | Rejeição: Sigla da UF da consulta difere da UF do Web Service |  |
|  | 266 |  |  | Rejeição: Série utilizada não permitida no Web Service |  |
|  | 267 |  |  | Rejeição: NF Complementar referencia uma NF-e inexistente |  |
|  | 268 |  |  | Rejeição: NF Complementar referencia uma outra NF-e Complementar |  |
|  | 269 |  |  | Rejeição: CNPJ Emitente da NF Complementar difere do CNPJ da NF Referenciada |  |
|  | 270 |  |  | Rejeição: Código Município do Fato Gerador: dígito inválido |  |
|  | 271 |  |  | Rejeição: Código Município do Fato Gerador: difere da UF do emitente |  |
|  | 272 |  |  | Rejeição: Código Município do Emitente: dígito inválido |  |
|  | 273 |  |  | Rejeição: Código Município do Emitente: difere da UF do emitente |  |
|  | 274 |  |  | Rejeição: Código Município do Destinatário: dígito inválido |  |
|  | 275 |  |  | Rejeição: Código Município do Destinatário: difere da UF do Destinatário |  |
|  | 276 |  |  | Rejeição: Código Município do Local de Retirada: dígito inválido |  |
|  | 277 |  |  | Rejeição: Código Município do Local de Retirada: difere da UF do Local de Retirada |  |
|  | 278 |  |  | Rejeição: Código Município do Local de Entrega: dígito inválido |  |
|  | 279 |  |  | Rejeição: Código Município do Local de Entrega: difere da UF do Local de Entrega |  |
|  | 280 |  |  | Rejeição: Certificado Transmissor inválido |  |
|  | 281 |  |  | Rejeição: Certificado Transmissor Data Validade |  |
|  | 282 |  |  | Rejeição: Certificado Transmissor sem CNPJ |  |
|  | 283 |  |  | Rejeição: Certificado Transmissor - erro Cadeia de Certificação |  |
|  | 284 |  |  | Rejeição: Certificado Transmissor revogado |  |
|  | 285 |  |  | Rejeição: Certificado Transmissor difere ICP-Brasil |  |
|  | 286 |  |  | Rejeição: Certificado Transmissor erro no acesso a LCR |  |
|  | 287 |  |  | Rejeição: Código Município do FG - ISSQN: dígito inválido |  |
|  | 288 |  |  | Rejeição: Código Município do FG - Transporte: dígito inválido |  |
|  | 289 |  |  | Rejeição: Código da UF informada diverge da UF solicitada |  |
|  | 290 |  |  | Rejeição: Certificado Assinatura inválido |  |
|  | 291 |  |  | Rejeição: Certificado Assinatura Data Validade |  |
|  | 292 |  |  | Rejeição: Certificado Assinatura sem CNPJ |  |
|  | 293 |  |  | Rejeição: Certificado Assinatura - erro Cadeia de Certificação |  |
|  | 294 |  |  | Rejeição: Certificado Assinatura revogado |  |
|  | 295 |  |  | Rejeição: Certificado Assinatura difere ICP-Brasil |  |
|  | 296 |  |  | Rejeição: Certificado Assinatura erro no acesso a LCR |  |
|  | 297 |  |  | Rejeição: Assinatura difere do calculado |  |
|  | 298 |  |  | Rejeição: Assinatura difere do padrão do Projeto |  |
|  | 299 |  |  | Rejeição: XML da área de cabeçalho com codificação diferente de UTF-8 |  |
|  | 401 |  |  | Rejeição: CPF do remetente inválido |  |
|  | 402 |  |  | Rejeição: XML da área de dados com codificação diferente de UTF-8 |  |
|  | 403 |  |  | Rejeição: O grupo de informações da NF-e avulsa é de uso exclusivo do Fisco |  |
|  | 404 |  |  | Rejeição: Uso de prefixo de namespace não permitido |  |
|  | 405 |  |  | Rejeição: Código do país do emitente: dígito inválido |  |
|  | 406 |  |  | Rejeição: Código do país do destinatário: dígito inválido |  |
|  | 407 |  |  | Rejeição: O CPF só pode ser informado no campo emitente para a NF-e avulsa |  |
|  | 409 |  |  | Rejeição: Campo cUF inexistente no elemento nfeCabecMsg do SOAP Header |  |
|  | 410 |  |  | Rejeição: UF informada no campo cUF não é atendida pelo Web Service |  |
|  | 411 |  |  | Rejeição: Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header |  |
|  | 420 |  |  | Rejeição: Cancelamento para NF-e já cancelada |  |
|  | 450 |  |  | Rejeição: Modelo da NF-e diferente de 55 |  |
|  | 451 |  |  | Rejeição: Processo de emissão informado inválido |  |

Pág. 80 / 232


<!-- página 81 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| 452 | Rejeição: Tipo Autorizador do Recibo diverge do Órgão Autorizador |
| --- | --- |
| 453 | Rejeição: Ano de inutilização não pode ser superior ao Ano atual |
| 454 | Rejeição: Ano de inutilização não pode ser inferior a 2006 |
| 478 | Rejeição: Local da entrega não informado para faturamento direto de veículos novos |
| 502 | Rejeição: Erro na Chave de Acesso - Campo Id não corresponde à concatenação dos |
|  | campos correspondentes |
| 503 | Rejeição: Série utilizada fora da faixa permitida no SCAN (900-999) |
| 504 | Rejeição: Data de Entrada/Saída posterior ao permitido |
| 505 | Rejeição: Data de Entrada/Saída anterior ao permitido |
| 506 | Rejeição: Data de Saída menor que a Data de Emissão |
| 507 | Rejeição: O CNPJ do destinatário/remetente não deve ser informado em operação com o |
|  | exterior |
| 508 | Rejeição: O CNPJ com conteúdo nulo só é válido em operação com exterior |
| 509 | Rejeição: Informado código de município diferente de “9999999” para operação com o |
|  | exterior |
| 510 | Rejeição: Operação com Exterior e Código País destinatário é 1058 (Brasil) ou não |
|  | informado |
| 511 | Rejeição: Não é de Operação com Exterior e Código País destinatário difere de 1058 (Brasil) |
| 512 | Rejeição: CNPJ do Local de Retirada inválido |
| 513 | Rejeição: Código Município do Local de Retirada deve ser 9999999 para UF retirada = EX |
| 514 | Rejeição: CNPJ do Local de Entrega inválido |
| 515 | Rejeição: Código Município do Local de Entrega deve ser 9999999 para UF entrega = EX |
| 516 | Rejeição: Falha no schema XML – inexiste a tag raiz esperada para a mensagem |
| 517 | Rejeição: Falha no schema XML – inexiste atributo versao na tag raiz da mensagem |
| 518 | Rejeição: CFOP de entrada para NF-e de saída |
| 519 | Rejeição: CFOP de saída para NF-e de entrada |
| 520 | Rejeição: CFOP de Operação com Exterior e UF destinatário difere de EX |
| 521 | Rejeição: CFOP não é de Operação com Exterior e UF destinatário é EX |
| 522 | Rejeição: CFOP de Operação Estadual e UF emitente difere UF destinatário. |
| 523 | Rejeição: CFOP não é de Operação Estadual e UF emitente igual a UF destinatário. |
| 524 | Rejeição: CFOP de Operação com Exterior e não informado NCM |
| 525 | Rejeição: CFOP de Importação e não informado dados da DI |
| 526 | Rejeição: CFOP de Exportação e não informado Local de Embarque |
| 527 | Rejeição: Operação de Exportação com informação de ICMS incompatível |
| 528 | Rejeição: Valor do ICMS difere do produto BC e Alíquota |
| 529 | Rejeição: NCM de informação obrigatória para produto tributado pelo IPI |
| 530 | Rejeição: Operação com tributação de ISSQN sem informar a Inscrição Municipal |
| 531 | Rejeição: Total da BC ICMS difere do somatório dos itens |
| 532 | Rejeição: Total do ICMS difere do somatório dos itens |
| 533 | Rejeição: Total da BC ICMS-ST difere do somatório dos itens |
| 534 | Rejeição: Total do ICMS-ST difere do somatório dos itens |
| 535 | Rejeição: Total do Frete difere do somatório dos itens |
| 536 | Rejeição: Total do Seguro difere do somatório dos itens |
| 537 | Rejeição: Total do Desconto difere do somatório dos itens |
| 538 | Rejeição: Total do IPI difere do somatório dos itens |
| 539 | Rejeição: Duplicidade de NF-e, com diferença na Chave de Acesso |
|  | [99999999999999999999999999999999999999999] |
| 540 | Rejeição: CPF do Local de Retirada inválido |

Pág. 81 / 232


<!-- página 82 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| 541 | Rejeição: CPF do Local de Entrega inválido |
| --- | --- |
| 542 | Rejeição: CNPJ do Transportador inválido |
| 543 | Rejeição: CPF do Transportador inválido |
| 544 | Rejeição: IE do Transportador inválida |
| 545 | Rejeição: Falha no schema XML – versão informada na versaoDados do SOAPHeader |
|  | diverge da versão da mensagem |
| 546 | Rejeição: Erro na Chave de Acesso – Campo Id – falta a literal NFe |
| 547 | Rejeição: Dígito Verificador da Chave de Acesso da NF-e Referenciada inválido |
| 548 | Rejeição: CNPJ da NF referenciada inválido. |
| 549 | Rejeição: CNPJ da NF referenciada de produtor inválido. |
| 550 | Rejeição: CPF da NF referenciada de produtor inválido. |
| 551 | Rejeição: IE da NF referenciada de produtor inválido. |
| 552 | Rejeição: Dígito Verificador da Chave de Acesso do CT-e Referenciado inválido |
| 553 | Rejeição: Tipo autorizador do recibo diverge do Órgão Autorizador. |
| 554 | Rejeição: Série difere da faixa 0-899 |
| 555 | Rejeição: Tipo autorizador do protocolo diverge do Órgão Autorizador. |
| 556 | Rejeição: Justificativa de entrada em contingência não deve ser informada para tipo de |
|  | emissão normal. |
| 557 | Rejeição: A Justificativa de entrada em contingência deve ser informada. |
| 558 | Rejeição: Data de entrada em contingência posterior a data de emissão. |
| 559 | Rejeição: UF do Transportador não informada |
| 560 | Rejeição: CNPJ base do emitente difere do CNPJ base da primeira NF-e do lote recebido |
| 561 | Rejeição: Mês de Emissão informado na Chave de Acesso difere do Mês de Emissão da NF- |
|  | e |
| 562 | Rejeição: Código Numérico informado na Chave de Acesso difere do Código Numérico da |
|  | NF-e |
| 563 | Rejeição: Já existe pedido de Inutilização com a mesma faixa de inutilização |
| 564 | Rejeição: Total do Produto / Serviço difere do somatório dos itens |
| 565 | Rejeição: Falha no schema XML – inexiste a tag raiz esperada para o lote de NF-e |
| 567 | Rejeição: Falha no schema XML – versão informada na versaoDados do SOAPHeader |
|  | diverge da versão do lote de NF-e |
| 568 | Rejeição: Falha no schema XML – inexiste atributo versao na tag raiz do lote de NF-e |
| CÓDIGO | MOTIVOS DE DENEGAÇÃO DE USO |
| 301 | Uso Denegado: Irregularidade fiscal do emitente |
| 999 | Rejeição: Erro não catalogado (informar a mensagem de erro capturado no tratamento da |
|  | exceção) |

OBS.: 1. Recomendamos a não utilização de caracteres especiais ou acentuação nos textos das mensagens de erro. 2. Recomendamos que o campo xMotivo da mensagem de erro para o código 999 seja informado com a mensagem de erro do aplicativo ou do sistema que gerou a exceção não prevista.

5.2 Padrão de Nomes para os Arquivos

Pág. 82 / 232


<!-- página 83 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Visando facilitar o processo de guarda dos arquivos pelos legítimos interessados, foi criado um padrão de nome para os diversos tipos de arquivos utilizados pelo sistema NF-e. São eles:

• NF-e: O nome do arquivo será a chave de acesso completa com extensão “- nfe.xml”; • Envio de Lote de NF-e: O nome do arquivo será o número do lote com extensão “- env-lot.xml”; • Recibo: O nome do arquivo será o número do lote com extensão “-rec.xml”; • Pedido do Resultado do Processamento do Lote de NF-e: O nome do arquivo será o número do recibo com extensão “-ped-rec.xml”; • Resultado do Processamento do Lote de NF-e: O nome do arquivo será o número do recibo com extensão “-pro-rec.xml”; • Denegação de Uso: O nome do arquivo será a chave de acesso completa com extensão “-den.xml”; • Pedido de Cancelamento de NF-e: O nome do arquivo será a chave de acesso completa com extensão “-ped-can.xml”; • Cancelamento de NF-e: O nome do arquivo será a chave de acesso completa com extensão “-can.xml”; • Pedido de Inutilização de Numeração: O nome do arquivo será composto por: UF + Ano de inutilização + CNPJ do emitente + Modelo + Série + Número Inicial + Número Final com extensão “-ped-inu.xml”; • Inutilização de Numeração: O nome do arquivo será composto por: Ano de inutilização + CNPJ do emitente + Modelo + Série + Número Inicial + Número Final com extensão “-inu.xml”; • Pedido de Consulta Situação Atual da NF-e: O nome do arquivo será a chave de acesso completa com extensão “-ped-sit.xml”; • Situação Atual da NF-e: O nome do arquivo será a chave de acesso completa com extensão “-sit.xml”; • Pedido de Consulta do Status do Serviço: O nome do arquivo será: “AAAAMMDDTHHMMSS” do momento da consulta com extensão “-ped-sta.xml”; • Status do Serviço: O nome do arquivo será: “AAAAMMDDTHHMMSS” do momento da consulta com extensão “-sta.xml”; O padrão na nomenclatura também facilitará ao aplicativo visualizador da NF-e.

5.3 Tratamento de Caracteres Especiais no Texto de XML Todos os textos de um documento XML passam por uma análise do “parser” específico da linguagem. Alguns caracteres afetam o funcionamento deste “parser”, não podendo aparecer no texto de uma forma não controlada.

Os caracteres que afetam o “parser” são:

• &gt; (sinal de maior), • &lt; (sinal de menor), • &amp; (e-comercial), • “ (aspas), • ‘ (sinal de apóstrofe). Alguns destes caracteres podem aparecer especialmente no campo de Razão Social, Endereço e Informação Adicional. Para resolver esses casos, é recomendável o uso de uma seqüência de “escape” em substituição ao caractere que causa o problema.

Pág. 83 / 232


<!-- página 84 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Ex. a denominação: DIAS &amp; DIAS LTDA deve ser informada como: DIAS &amp;amp; DIAS LTDA no XML para não afetar o funcionamento do "parser".

| caractere | seqüência de escape |
| --- | --- |
| &lt; | &amp;lt; |
| &gt; | &amp;gt; |
| &amp; | &amp;amp; |
| " | &amp;quot; |
| ' | &amp;#39; |

Nota: A sequência de escape conta como um único caractere para a validação do tamanho do campo pelo Schema.

5.4 Chave de Acesso da NF-e Até a versão 1.10 do layout da NF-e, a Chave de Acesso da Nota Fiscal Eletrônica é representada por uma seqüência de 44 caracteres numéricos, representados da seguinte forma:

|  | Código da UF | AAMM da emissão | CNPJ do Emitente | Modelo | Série | Número da NF-e | Código Numérico | DV |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Quantidade de caracteres | 02 | 04 | 14 | 02 | 03 | 09 | 09 | 01 |

A Chave de Acesso da Nota Fiscal eletrônica não existe como a seqüência acima descrita no leiaute da NF-e, devendo ser composta pelos seguintes campos que se encontram dispersos no leiaute da NF-e (vide Anexo I):

• cUF - Código da UF do emitente do Documento Fiscal • AAMM - Ano e Mês de emissão da NF-e • CNPJ - CNPJ do emitente • mod - Modelo do Documento Fiscal • serie - Série do Documento Fiscal • nNF - Número do Documento Fiscal • cNF - Código Numérico que compõe a Chave de Acesso • cDV - Dígito Verificador da Chave de Acesso A partir da versão 2.00 do leiaute da NF-e, o campo tpEmis (forma de emissão da NF- e) passou a compor a chave de acesso da seguinte forma:

|  | Código da UF | AAMM da emissão | CNPJ do Emitente | Modelo | Série | Número da NF-e | forma de emissão da NF-e | Código Numérico | DV |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Quantidade de caracteres | 02 | 04 | 14 | 02 | 03 | 09 | 01 | 08 | 01 |

O tamanho do campo cNF - código numérico da NF-e foi reduzido para oito posições para não alterar o tamanho da chave de acesso da NF-e de 44 posições que passa ser composta pelos seguintes campos que se encontram dispersos na NF-e :

• cUF - Código da UF do emitente do Documento Fiscal • AAMM - Ano e Mês de emissão da NF-e • CNPJ - CNPJ do emitente

Pág. 84 / 232


<!-- página 85 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• mod - Modelo do Documento Fiscal • serie - Série do Documento Fiscal • nNF - Número do Documento Fiscal • tpEmis – forma de emissão da NF-e • cNF - Código Numérico que compõe a Chave de Acesso • cDV - Dígito Verificador da Chave de Acesso

O Dígito Verificador (DV) irá garantir a integridade da chave de acesso, protegendo-a principalmente contra digitações erradas. CÁLCULO DO DÍGITO VERIFICADOR DA CHAVE DE ACESSO DA NF-e

O dígito verificador da chave de acesso da NF-e é baseado em um cálculo do módulo 11. O módulo 11 de um número é calculado multiplicando-se cada algarismo pela seqüência de multiplicadores 2,3,4,5,6,7,8,9,2,3, ... posicionados da direita para a esquerda.

A somatória dos resultados das ponderações dos algarismos é dividida por 11 e o DV (dígito verificador) será a diferença entre o divisor (11) e o resto da divisão:

DV = 11 - (resto da divisão) Quando o resto da divisão for 0 (zero) ou 1 (um), o DV deverá ser igual a 0 (zero). Exemplo: consideremos que a chave de acesso tem a seguinte seqüência de caracteres:

| A CHAVE DE ACESSO | 5 | 2 | 0 | 6 | 0 | 4 | 3 | 3 | 0 | 0 | 9 | 9 | 1 | 1 | 0 | 0 | 2 | 5 | 0 | 6 | 5 | 5 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 8 | 0 | 0 | 2 | 6 | 7 | 3 | 0 | 1 | 6 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B PESOS | 4 | 3 | 2 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
| C PONDERAÇÃO (A*B) | 20 | 6 | 0 | 54 | 0 | 28 | 18 | 15 | 0 | 0 | 18 | 81 | 8 | 7 | 0 | 0 | 8 | 15 | 0 | 54 | 40 | 35 | 0 | 5 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 35 | 32 | 0 | 0 | 18 | 48 | 49 | 18 | 0 | 4 | 18 | 2 |

Somatória das ponderações = 644

Dividindo a somatória das ponderações por 11 teremos, 644 /11 = 58 restando 6.

Como o dígito verificador DV = 11 - (resto da divisão), portando 11 - 6 = 5

Neste caso o DV da chave de acesso da NF-e é igual a "5", valor este que deverá compor a chave de acesso totalizando a uma seqüência de 44 caracteres.

5.5 Número do Recibo de Lote O número do Recibo do Lote deve ser gerado pelo Portal da Secretaria de Fazenda Estadual, com a seguinte regra de formação:

• 2 posições com o Código da UF onde foi entregue o lote (codificação do IBGE); • 1 posição com o Tipo de Autorizador (0 ou 1=SEFAZ normal, 2=Contingência SCAN - RFB, 3=SEFAZ VIRTUAL-RS, 4=SEFAZ VIRTUAL-RFB); • 12 posições numéricas seqüenciais.

| campo | Código da UF | Tipo Autorizador | seqüencial |
| --- | --- | --- | --- |
| Quantidade de caracteres | 02 | 01 | 12 |

Pág. 85 / 232


<!-- página 86 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

O projeto utiliza a codificação da UF definida pelo IBGE:

| Região Norte | Região Nordeste |  | Região |  | Região Sul |  | Região Centro- |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  | Sudeste |  |  |  | Oeste |  |
| 11-Rondônia 12-Acre 13-Amazonas 14-Roraima 15-Pará 16-Amapá 17-Tocantins | 21-Maranhão 22-Piauí 23-Ceará 24-Rio Grande do Norte 25-Paraíba 26-Pernambuco 27-Alagoas 28-Sergipe 29-Bahia | 31-Minas Gerais 32-Espírito Santo 33-Rio de Janeiro 35-São Paulo |  |  | 41-Paraná 42-Santa Catarina 43-Rio Grande do Sul | 50-Mato Grosso do Sul 51-Mato Grosso 52-Goiás 53-Distrito Federal |  |  |

5.6 Número do Protocolo O número do protocolo é gerado pelo Portal da Secretaria da Fazenda Estadual ou da Secretaria da Receita Federal do Brasil para identificar univocamente as transações realizadas de autorização de uso, denegação de uso, cancelamento de NF-e e inutilização de numeração de NF-e. A regra de formação do número do protocolo é:

| 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| órgão gerador | código da UF |  | ano |  | seqüencial de 10 posições |  |  |  |  |  |  |  |  |  |

• 1 posição para indicar o órgão (1 – Secretaria de Fazenda Estadual, 2 – Receita Federal, 3 – SEFAZ Virtual RS e 4 – SEFAZ Virtual RFB); • 2 posições para o código da UF do IBGE; • 2 posições para ano; • 10 posições para o seqüencial no ano. A geração do número de protocolo deverá ser única, sendo utilizada por todos os Web Services que precisam atribuir um número de protocolo para o resultado do processamento.

5.7 Tempo Médio de Resposta O tempo médio de resposta é um indicador que mede a performance do serviço de processamento dos lotes dos últimos 5 minutos. O tempo médio de processamento de uma NF-e é obtido pela divisão do tempo decorrido entre o recebimento da mensagem e o momento de armazenamento da mensagem de processamento do lote pela quantidade de NF-e existentes no lote. O tempo médio de resposta é a média dos tempos médios de processamento de uma NF-e dos últimos 5 minutos. Caso o tempo médio de resposta fique abaixo de 1 (um) segundo, o tempo será informado como 1 segundo. Arredondar as frações de segundos para cima.

Pág. 86 / 232


<!-- página 87 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

6. Código de Barra O padrão de código de barras a ser impresso no DANFE é o CODE-128C. Utilize o código de barras:

a) No caso de DANFE impresso para representar uma NF-e emitida em operação

normal ou em contingência utilizando o Sistema de Contingência do Ambiente Nacional: apenas um código de barras com a chave única de acesso do arquivo da nota fiscal eletrônica, descrita no item 5.4; e

b) No caso de DANFE impresso para representar uma NF-e emitida nos demais casos

de contingência: dois códigos de barras; um para representar a chave de acesso do arquivo da nota fiscal eletrônica, descrita no item 5.4, e outro para representar dados da NF-e emitida em contingência, conforme o item 6.3.

A impressão dos códigos de barras no DANFE tem a finalidade de facilitar e agilizar a captura de dados para consulta nos portais estaduais e da Receita Federal do Brasil. Com a chave de acesso é possível realizar a consulta integral ou resumida de uma Nota Fiscal Eletrônica e sua situação, bem como visualizar a autorização de uso da mesma. Dentre outras finalidades do código, destacam-se o registro do trânsito de mercadorias nos Postos Fiscais e, a critério de cada unidade federada, a disponibilização do arquivo da NF-e consultada. Os dados adicionais contidos no segundo código de barras serão utilizados para auxiliar o registro do trânsito de mercadorias acobertadas por notas fiscais eletrônicas emitidas em contingência. O conjunto de caracteres representativos do Código de Barras CODE-128C encontra-se no Anexo VII deste manual. Para a sua impressão será considerada a seguinte estrutura de simbolização:

Margem

clara Margem

| Start C | Dados representados | DV | Stop |
| --- | --- | --- | --- |

clara Margem Clara: espaço claro que não contém nenhuma marca legível por máquina, localizado à esquerda e à direita do código, a fim de evitar interferência na decodificação da simbologia. A margem clara é chamada também de "área livre", "zona de silêncio" ou "margem de silêncio". Start C: inicia a codificação dos dados CODE-128C de acordo com o conjunto de caracteres. O Start C não representa nenhum caractere. Dados representados: caracteres representados no código de barras. DV: dígito verificador da simbologia. Stop: caractere de parada que indica o final do código ao leitor óptico. O código de barras deverá ser impresso com os padrões próprios residentes das impressoras de não impacto (laser ou deskjet) e de impacto (matriciais ou de linhas) a fim de respeitarem os padrões dos referidos códigos:

Pág. 87 / 232


<!-- página 88 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• A área reservada no DANFE;

• Largura mínima total do código de barras (considerando o código de barras da chave de acesso, com 44 posições):

- 6 cm para impressoras de Não Impacto (Laser de Jato de Tinta);

- 11,5 cm para impressora de impacto (Matricial e de linha)

• Altura mínima da barra: 0,8 cm;

• Largura mínima da barra: 0,02 cm, conforme explicado a seguir:

Considerando que para cada símbolo da barra são codificados dois caracteres, então teremos: Tamanho do campo = 44 (caracteres) / 2 = 22 (símbolos) Considerando que cada símbolo possui 11 (módulos) * 22 (símbolos) = 242 posições Margem clara = deve ter no mínimo a dimensão de 10 (módulos) * 2 = 20 posições Start C = 11 (módulos) = 11 posições DV = 11 (módulos) = 11 posições Stop = 13 (módulos) = 13 posições Tamanho total da simbologia = 242 + 20 + 11 + 11 + 13 = 297 (posições) Largura mínima de cada módulo da barra = 6 cm / 297 (posições) = 0,02 cm

6.1 Cálculo do Dígito Verificador do CODE-128C O dígito verificador é baseado em um cálculo do módulo 103 considerando a soma ponderada dos valores de cada um dos dígitos na mensagem que está sendo codificada, incluindo o valor do caractere de início (start). Exemplo: consideremos que a chave de acesso fosse apenas de oito caracteres e contivesse o seguinte número: 09758364

| Chave de acesso |  |  | START |  |  | 09 |  |  | 75 |  |  | 83 |  |  | 64 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Seqüência | A |  |  |  | 1 |  |  | 2 |  |  | 3 |  |  | 4 |  |  |
| Valor do caractere | B | 105 |  |  | 9 |  |  | 75 |  |  | 83 |  |  | 64 |  |  |
| Valor Ponderado (A X B) | C | 105 |  |  | 9 |  |  | 150 |  |  | 249 |  |  | 256 |  |  |

• Na linha valor do caractere foi incluso o valor 105 que corresponde ao valor do caractere de início (start) para o padrão Code C. • Excetuando o caractere de start, os demais valores dos caracteres coincidem com os valores da chave de acesso, isto porque estamos utilizando o padrão Code C de codificação que é exclusivamente numérico. • O dígito verificador do código será o resto da divisão da somatória dos valores ponderados dividido por 103 (módulo 103). Assim o dígito verificador será:

• Valor da soma ponderada = (1x105)+(1x9)+(2x75)+(3x83)+(4x64) = 769 • 769/103 = 7 resta 48, assim o DV é 48

Pág. 88 / 232


<!-- página 89 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

6.2 Representação Simbólica do Código

| START |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 09 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 83 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 64 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | DV = 48 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | STOP |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | B |  |  | S |  |  | B |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  |  | B |  |  | S |  | B |  |  | S |  |  | B |  |
| 2 |  |  | 1 |  |  | 1 |  |  | 2 |  | 3 |  |  | 2 |  |  | 2 |  |  | 2 |  |  | 1 |  |  | 2 |  |  | 1 |  |  | 3 |  |  | 2 |  |  | 4 |  |  | 1 |  |  | 2 |  |  | 1 |  |  | 1 |  |  | 1 |  |  | 1 |  |  | 4 |  |  | 2 |  |  | 1 |  |  | 2 |  |  | 1 |  |  | 1 |  |  | 1 |  |  | 4 |  |  | 2 |  |  | 2 |  |  | 3 |  |  | 1 |  |  | 3 |  |  | 1 |  |  | 2 |  |  | 1 |  |  | 2 |  |  | 3 |  |  | 3 |  |  | 1 |  |  | 1 |  | 1 |  |  | 2 |  |  |

A seqüência de barras está descrita na tabela do Anexo VII deste manual. B = barra preta S = espaço ou barra branca A numeração acima indica quantas vezes a barra deverá ser impressa no símbolo.

Pág. 89 / 232


<!-- página 90 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

7. DANFE O DANFE é um documento auxiliar impresso em papel com os objetivos de:

a) Acompanhar o trânsito de mercadorias;

b) Colher a firma do destinatário/tomador para comprovação de entrega das

mercadorias ou prestação de serviços;

c) Prover a necessidade de representações impressas adicionais previstas expressamente na legislação; e

d) Auxiliar a escrituração da NF-e pelo destinatário não credenciado como emissor de

NF-e.

O DANFE será impresso:

a) Em condições normais, em qualquer tipo de papel, exceto papel jornal; e

b) Em uma única via, salvo quando houver disposição expressa em outro sentido.

O DANFE emitido para representar NF-e cujo uso foi autorizado em ambiente de homologação sempre deverá conter a frase “SEM VALOR FISCAL” no quadro “Informações Complementares” ou em marca d’água destacada. O DANFE emitido para representar NF-e emitida em contingência deverá conter esta informação em destaque, conforme disposto no Capítulo 8.

7.1 Campos do DANFE O conteúdo dos campos do DANFE deverá conter o conteúdo das respectivas TAG XML da NF-e, quando conhecidos no momento da solicitação de autorização de uso. Não poderão ser impressas informações que não constem do arquivo da NF-e. O conteúdo dos campos poderá ser impresso em mais de uma linha desde que a leitura possa ser feita de forma clara. O item 7.8 deste manual traz a sugestão de tamanhos a serem seguidos para cada campo, que garantem a legibilidade prevista na legislação. Embora os tamanhos descritos no item 7.8 não sejam obrigatórios, o DANFE deverá ser impresso conforme um dos modelos permitido (conforme o item 7.6.3) e utilizando-se os tamanhos mínimos de fonte descritos no item 7.7. O DANFE deverá conter todos os campos previstos no modelo adotado, com exceção dos campos não obrigatórios do quadro “Dados dos Produtos/Serviços”, conforme disposto no item 7.1.3. As regras estabelecidas para a impressão dos campos aplicam-se também para a impressão das folhas adicionais do DANFE.

7.1.1 Chave de Acesso

Pág. 90 / 232


<!-- página 91 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A chave de acesso será impressa em onze blocos de quatro dígitos cada, com a seguinte máscara:

9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999

7.1.2 Dados da NF-e Em caso de contingência, os dados adicionais da NF-e serão impressos em nove blocos de quatro dígitos cada, com a seguinte máscara:

9999 9999 9999 9999 9999 9999 9999 9999 9999

7.1.3 Dados do Emitente Deverá conter a identificação do emitente, composta no mínimo por:

o nome ou razão social;

o endereço completo (logradouro, número, complemento, bairro, município, UF,

CEP); e

o telefone.

Opcionalmente poderá conter logotipo, desde que sua inclusão não prejudique a exibição das informações obrigatórias.

7.1.4 Quadro Fatura/Duplicatas Poderá conter linhas divisórias internas separando as informações. Poderão ser acrescidas ao quadro outras informações relativas ao assunto, além das informações contidas no grupo de Dados de Cobrança da NF-e, desde que estas informações adicionais também estejam contidas no arquivo da NF-e.

7.1.5 Quadro Dados dos Produtos / Serviços As informações adicionais de produto (TAG &lt;infAdProd&gt;) deverão constar impressas no DANFE logo abaixo do item ao qual se referirem.

Sempre que o conteúdo de um mesmo item for impresso utilizando-se mais de uma linha do quadro de “Dados dos Produtos/Serviços”, deverá ser aplicado um destaque divisório que identifique quais linhas foram utilizadas para cada item, a fim de distinguir com clareza um item do outro. Pode-se, para tanto, utilizar uma linha tracejada ou pontilhada. Essa exigência também se aplica no caso da utilização de uma mesma coluna para aposição de outro campo, conforme o item 7.5. Deve-se utilizar o quadro “Dados dos Produtos/Serviços” para detalhar as operações que não caracterizem circulação de mercadorias ou prestações de serviços, e que exijam emissão de documentos fiscais (como transferência de créditos ou apropriação de incentivos fiscais, por exemplo). Nas situações em que o valor unitário comercial for diferente do valor unitário tributável, ambas as informações deverão estar expressas e identificadas no DANFE, podendo ser utilizada uma das linhas adicionais previstas, ou o campo de informações adicionais. Independente do descrito no item 7.3, o contribuinte poderá suprimir colunas do quadro “Dados dos Produtos/Serviços” que não se apliquem a suas atividades e acrescentar outras

Pág. 91 / 232


<!-- página 92 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

do seu interesse. A inserção destas colunas será realizada à direita da coluna “Descrição dos Produtos/Serviços”. A ordem das colunas remanescentes deverão ser respeitados. As seguintes colunas não poderão ser suprimidas:

o Código dos Produtos/Serviços;

o Descrição dos Produtos/Serviços;

o NCM;

o CST;

o CFOP;

o Unidade;

o Quantidade;

o Valor Unitário;

o Valor Total;

o Base de Cálculo do ICMS próprio;

o Valor do ICMS próprio; e

o Alíquota do ICMS.

7.1.6 Informações Complementares Deverá conter todas as Informações Adicionais da NF-e incluídas nas TAGs &lt;infAdFisco&gt; e &lt;infCpl&gt;, ficando facultada a impressão das informações adicionais contidas nas TAGs &lt;obsCont&gt;. Na hipótese de insuficiência de espaço no quadro de “informações complementares”, a impressão destas deverá ser continuada no verso ou na folha seguinte, neste mesmo quadro ou no quadro “Dados dos Produtos/Serviços”.

7.1.7 Reservado ao Fisco O contribuinte não deverá preencher este quadro, sendo seu preenchimento de uso exclusivo do fisco. Em caso de utilização de formulário de segurança provido de estampa fiscal, esse quadro não estará presente.

7.2 Possibilidade de Uso de Uma Mesma Coluna Com Mais de Um Campo no Quadro “Dados dos Produtos/Serviços” É permitida a utilização de uma mesma coluna para aposição de outro campo no quadro “Dados dos Produtos/Serviços” do DANFE. A utilização de uma mesma coluna para mais de um campo implicará na ocupação de duas linhas do “Dados dos Produtos/Serviços” para cada item da NF-e, além das linhas adicionais previstas para descrever as informações adicionais de produto/serviço (TAG &lt;infAdProd&gt;). Deverá ser observada a necessidade de aposição de destaque divisório dos diferentes itens do quadro “Dados dos Produtos/Serviços”, conforme descrito no item 7.1.3. Os campos que podem ser colocados na mesma coluna são:

o “Código do Produto/Serviço” com “NCM/SH”;

Pág. 92 / 232


<!-- página 93 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

o “CST” com “CFOP”;

o “Quantidade” com “Unidade”;

o “Valor Unitário” com “Desconto”;

o “Valor Total” com “Base de Cálculo do ICMS”;

o “Base de Cálculo do ICMS por Substituição Tributária” com “Valor do ICMS por

Substituição Tributária”;

o “Valor do ICMS Próprio” com “Valor do IPI”;

o “Alíquota do ICMS” com “Alíquota do IPI”.

A utilização de uma mesma coluna para mais de um campo não se aplicará para a aposição do campo Descrição dos Produtos e/ou Serviços, podendo-se, neste caso, utilizar mais linhas para aposição de seu conteúdo.

7.3 Supressões e Modificações Permitidas Além das supressões e inclusões de colunas tratadas no item 7.1.5, poderão ser feitas ainda as seguintes alterações:

7.3.1 Bloco de Canhoto Caso o emitente não utilize o bloco de Canhoto, poderá aumentar o quadro “Dados dos Produtos/Serviços” suprimindo os campos do referido bloco e deslocando para cima os campos seguintes. Estes ajustes deverão ser feitos no mesmo valor da redução obtida com a eliminação do quadro Fatura e de sua descrição. Para a impressão de DANFE que não utilizar formulário de segurança, o bloco de canhoto poderá ser deslocado para a extremidade inferior do formulário, sem alterações nas demais dimensões e disposições de campos e quadros. Essas alterações serão admitidas somente no formato retrato.

7.3.2 Quadro “Fatura/Duplicatas” O quadro “fatura/duplicatas” poderá ser suprimido, caso o contribuinte não utilize esses documentos; ou reduzido, desde que contenha todos os dados das respectivas TAGs. O valor obtido com a eliminação ou redução do quadro “fatura/duplicatas” deverá ser acrescido na altura do quadro “Dados dos Produtos/Serviços”, deslocando para cima os campos seguintes ao quadro Fatura e anteriores ao quadro a ser aumentado. Essas alterações poderão ser feitas tanto nos formatos retrato quanto paisagem.

7.3.3 Quadro “Cálculo do ISSQN” Caso não se aplique às suas operações, o emitente poderá suprimir os campos do bloco “Cálculo do ISSQN” e efetuar os seguintes ajustes:

o Aumentar a altura do quadro “Dados dos Produtos/Serviços” no mesmo valor da

redução obtida com a eliminação dos campos do referido bloco.

Pág. 93 / 232


<!-- página 94 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

o Aumentar a altura do campo “Informações Complementares” e do quadro

“Reservado ao Fisco” no mesmo valor da redução obtida com a eliminação dos campos do bloco “Cálculo do ISSQN”.

7.4 Verso do DANFE Até 50% do verso de qualquer folha do DANFE poderá ser utilizado para continuação dos dados do quadro “Dados dos Produtos/Serviços”, do campo “Informações Complementares” ou para uma combinação de ambos. O restante do verso deverá ser deixado sem nenhum tipo de impressão. Sempre que o verso do DANFE for utilizado, a informação “CONTINUA NO VERSO” deverá constar no anverso, ao final dos quadros “Dados dos Produtos/Serviços” e “Informações Complementares”, conforme a utilização.

7.5 Folhas Adicionais O DANFE poderá ser emitido em mais de uma folha. Cada uma das folhas adicionais deverá conter, na parte superior, no mínimo as seguintes informações, impressas na mesma disposição e tamanho definidos para a primeira folha:

o Dados de Identificação do Emitente;

o As descrições “DANFE” em destaque, e “Documento Auxiliar da Nota Fiscal

Eletrônica”;

o O número e a série da NF-e, o tipo de operação, se Entrada ou Saída, além do

número total de folhas e o número de ordem de cada folha;

o Código(s) de Barras;

o Campos Natureza da Operação e Chave de Acesso; e

o Demais campos de identificação do Emitente: Inscrição Estadual, Inscrição

Estadual do Substituto Tributário e CNPJ.

A área restante das folhas adicionais poderá ser utilizada exclusivamente para apor:

o Os demais itens da NF-e que não couberem na primeira folha do DANFE,

mantendo-se as mesmas colunas com a mesma disposição e largura utilizadas na primeira folha; e/ou

o As demais informações complementares da NF-e que não couberem no campo

próprio da primeira folha do DANFE.

7.6 Formulário Para a impressão do DANFE poderá ser utilizado qualquer tipo de papel, com exceção de papel jornal, desde que seja garantido o contraste necessário para assegurar leitura dos códigos de barras sem problemas.

7.6.1 Tamanho do Papel

Pág. 94 / 232


<!-- página 95 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A impressão do DANFE poderá ser efetuada tanto em modo retrato quanto em modo paisagem, utilizando-se formulários de tamanho mínimo A-4 e máximo Ofício II (230 x 330 mm). Em caso de uso de folha de tamanho superior ao tamanho A-4 o espaço excedente deverá ser alocado da seguinte maneira:

o Na horizontal, para aumentar a largura dos campos; e

o Na vertical, somente para aumentar a altura:

do quadro “Dados dos Produtos/Serviços”; ou

simultaneamente dos campo “Informações Complementares” e “Reservado ao Fisco”; ou, ainda,

de uma combinação destas duas opções.

Regime especial poderá regrar a impressão de DANFE em outros tamanhos.

7.6.2 Margem Lateral no Formulário As Margens entre o corpo impresso do DANFE e o final do formulário (ou a linha de picote) deverão ter, no mínimo, 0,2 cm e, no máximo, 0,8 cm em cada lateral (inclusive nas margens superior e inferior).

7.6.3 Modelos de DANFE Permitidos É opção do contribuinte a utilização em folhas soltas ou formulário contínuo, pré-impresso ou em branco. Poderão ser utilizados os formatos a seguir, devendo a disposição de campos obrigatoriamente obedecer o disposto no respectivo anexo:

o Tamanho A-4 em modo retrato:

Folhas Soltas – Anexo II

Formulário Contínuo – Anexo III

o Tamanho A-4 em modo paisagem:

Folhas Soltas – Anexo IV

Formulário Contínuo – Anexo V

7.7 Padrões de Caracteres (Tipos de Fontes) Todos os caracteres deverão estar impressos na fonte Times New Roman ou na fonte Courier New. A impressão dos dados variáveis feitas por Impressoras de Impacto (Matricial e de Linha) deverá estar entre 10 e 17 CPP (Caracteres por Polegada).

7.7.1 Descritivo dos Blocos de Campos Deverá ter tamanho mínimo de cinco (5) pontos, impresso em negrito em caixa alta (maiúsculas).

7.7.2 Descritivo dos Campos do Quadro “Dados dos Produtos/Serviços” Deverá ser impresso em caixa alta (maiúsculas), com tamanho mínimo de cinco (5) pontos.

Pág. 95 / 232


<!-- página 96 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

7.7.3 Descritivo dos Demais Campos Deverá ser impresso em caixa alta (maiúsculas) e ter tamanho mínimo de seis (6) pontos.

7.7.4 Conteúdo do Bloco de Campos de Identificação do Documento O conteúdo dos campos “DANFE”, “entrada ou saída”, “número”, “série” e “folhas do documento” deverá ser impresso em caixa alta (maiúsculas). Além disto:

a descrição “DANFE” deverá estar impressa em negrito e ter tamanho mínimo de doze (12) pontos, ou 10 CPP;

a série e número da NF-e, o número de ordem da folha, o total de folhas do DANFE e o número identificador do tipo de operação (se “ENTRADA” ou “SAÍDA”, conforme tag “tpNF”) deverão estar impressos em negrito e ter tamanho mínimo de dez (10) pontos, ou 10 CPP;

a identificação “DOCUMENTO AUXILIAR DA NOTA FISCAL ELETRÔNICA” e as descrições do tipo de operação, “ENTRADA” ou “SAÍDA” deverão ter tamanho mínimo de oito (8) pontos, ou 17 CPP.

7.7.5 Conteúdo do Campo Chave de Acesso. Deverá ser impresso em formato negrito.

7.7.6 Conteúdo do Quadro Dados do Emitente Deverá estar impresso em negrito. A razão social e/ou nome fantasia deverá ter tamanho mínimo de doze (12) pontos, ou 17 CPP e os demais dados do emitente, endereço, município, CEP, fone/fax deverão ter tamanho mínimo de oito (8) pontos, ou 17 CPP.

7.7.7 Conteúdo dos Campos do Quadro “Dados dos Produtos/Serviços” Deverá ter tamanho mínimo de seis (6) pontos, ou 17 CPP.

7.7.8 Conteúdo do Campo Informações Complementares Deverá ter tamanho mínimo de seis (6) pontos, ou 17 CPP.

7.7.9 Conteúdo dos Demais Campos Deverá ter tamanho mínimo de dez (10) pontos, ou 17 CPP.

7.8 Tamanho dos Campos Esta seção apresenta a sugestão de tamanho e posição de cada campo. Todas as medidas estão em centímetros.

7.8.1 Formulário A-4 em Modo Retrato O eixo 0 (zero) é no início da folha no canto superior esquerdo.

| NOME |  | Id da TAG | Tamanhos Mínimos |  | Posição c/ relação à margem |  | Linha | Outras TAG/ Obs |  | Tam. das TAG |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BLOCO |  |  |  |  |  |  |  |  |  |  |
|  | CAMPO |  | Altura | Largura | Esquerda | Superior |  |  |  |  |
| CANHOTO |  |  |  |  |  |  |  |  |  |  |

Pág. 96 / 232


<!-- página 97 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| NOME |  | Id da TAG | Tamanhos Mínimos |  | Posição c/ relação à margem |  | Linha | Outras TAG/ Obs |  | Tam. das TAG |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BLOCO |  |  |  |  |  |  |  |  |  |  |
|  | CAMPO |  | Altura | Largura | Esquerda | Superior |  |  |  |  |
|  | RECEBEMOS DE... |  | 0,85 | 16,10 | 0,25 | 0,42 |  |  |  |  |
|  | NF-e / Nº 000.000.000 / SÉRIE 000 |  | 1,70 | 4,50 | 16,35 | 0,42 |  |  |  |  |
|  | DATA DE RECEBIMENTO |  | 0,85 | 4,10 | 0,25 | 1,27 |  |  |  |  |
|  | IDENTIFICAÇÃO E ASSINATURA... |  | 0,85 | 12,10 | 4,35 | 1,27 |  |  |  |  |
| DADOS DA NF-e |  |  |  |  |  |  |  |  |  |  |
|  | QUADRO IDENTIFICAÇÃO DO EMITENTE | Mat. Laser | 3,92 3.92 | 5,33 10.00 | 0,25 0.25 | 2,54 2.54 |  |  | Obs 5 |  |
|  | QUADRO DA DESCRIÇÃO "DANFE..." |  | 3,92 3.92 | 2,54 2.54 | 5,58 10.25 | 2,54 2.54 |  |  |  |  |
|  | QUADRO CÓDIGO DE BARRAS DA CHAVE | Mat. Laser | 1,48 1.48 | 12,70 8.00 | 8,12 12.79 | 2,54 2.54 |  |  |  |  |
|  | CÓDIGO DE BARRAS DA CHAVE |  | 1,00 | 11,50 | 8,62 | 2,78 |  |  |  |  |
|  | CHAVE DE ACESSO |  | 0,85 | 12,70 | 8,12 | 4,02 |  |  |  | 44 |
|  | QUADRO TIPO DE OPERAÇÃO |  |  |  |  |  | Invisível |  | Obs 6 |  |
|  | QUADRO NÚMERO/SÉRIE DA NF-e |  |  |  |  |  | Invisível |  | Obs 7 |  |
|  | QUADRO CÓDIGO DE BARRAS DOS DADOS | Mat. Laser | 1,48 1.48 | 12,70 8.00 | 8,12 12.79 | 4,98 4.98 |  |  | Obs 9 |  |
|  | CÓDIGO DE BARRAS DOS DADOS |  | 1,00 | 7,00 | Ver | Ver |  |  | Obs 9 |  |
|  | NATUREZA DA OPERAÇÃO | B04 | 0,85 | 7,87 | 0,25 | 6,46 |  |  |  | 60 |
|  | DADOS DA NF-e | Mat. Laser | 0,85 0.85 | 12,70 8.00 | 8,12 12.79 | 6,46 6.46 |  |  | Obs 9 | 44 |
|  | INSCRIÇÃO ESTADUAL DO EMITENTE | C17 | 0,85 | 6,86 | 0,25 | 7,31 |  |  |  | 14 |
|  | INSCRIÇÃO ESTADUAL DE ST DO EMITENTE | C18 | 0,85 | 6,86 | 7,11 | 7,31 |  |  |  | 14 |
|  | CNPJ DO EMITENTE | C02 | 0,85 | 6,86 | 13,97 | 7,31 |  |  |  | 14 |
| DESTINATÁRIO/REMETENTE |  |  | 0,42 | 3,30 | 0,25 | 8,16 | Invisível |  |  |  |
|  | RAZÃO SOCIAL | E04 | 0,85 | 12,32 | 0,25 | 8,58 |  |  |  | 60 |
|  | CNPJ | E02 | 0,85 | 5,33 | 12,57 | 8,58 | Negrito |  |  | 14 |
|  | DATA DA EMISSÃO | B09 | 0,85 | 2,92 | 17,90 | 8,58 |  |  |  | 10 |
|  | ENDEREÇO | E06 | 0,85 | 10,16 | 0,25 | 9,43 |  | E07 |  | 120 |
|  | BAIRRO/DISTRITO | E09 | 0,85 | 4,83 | 10,41 | 9,43 |  |  |  | 60 |
|  | CEP | E13 | 0,85 | 2,67 | 15,24 | 9,43 |  |  |  | 8 |
|  | DATA DA ENTRADA/SAÍDA | B10 | 0,85 | 2,92 | 17,91 | 9,43 | Negrito |  |  | 10 |
|  | MUNICÍPIO | E11 | 0,85 | 7,11 | 0,25 | 10,28 |  |  |  | 60 |
|  | FONE/FAX | E16 | 0,85 | 4,06 | 7,36 | 10,28 |  |  |  | 10 |
|  | UF | E12 | 0,85 | 1,14 | 11,42 | 10,28 |  |  |  | 2 |
|  | INSCRIÇÃO ESTADUAL | E03 | 0,85 | 5,33 | 12,56 | 10,28 |  |  |  | 14 |
|  | HORA DA ENTRADA/SAÍDA |  | 0,85 | 2,92 | 17,89 | 10,28 | Negrito |  |  |  |
| FATURA/DUPLICATAS |  |  | 0,42 | 1,00 | 0,25 | 11,09 | Invisível |  |  |  |
|  | FATURA | Y02 | 0,85 | 20,57 | 0,25 | 11,51 |  |  | Obs 1 |  |
| CÁLCULO DO IMPOSTO |  |  | 0,42 | 5,60 | 0,25 | 12,36 | Invisível |  |  |  |
|  | BASE DE CÁLCULO DO ICMS | W03 | 0,85 | 4,06 | 0,25 | 12,78 |  |  |  | 15 |
|  | VALOR DO ICMS | W04 | 0,85 | 4,06 | 4,31 | 12,78 |  |  |  | 15 |
|  | BASE DE CÁLCULO DO ICMS ST | W05 | 0,85 | 4,06 | 8,37 | 12,78 |  |  |  | 15 |
|  | VALOR DO ICMS ST | W06 | 0,85 | 4,06 | 12,43 | 12,78 |  |  |  | 15 |
|  | VALOR TOTAL DOS PRODUTOS | W07 | 0,85 | 4,32 | 16,49 | 12,78 |  |  |  | 15 |
|  | VALOR DO FRETE | W08 | 0,85 | 3,30 | 0,25 | 13,63 |  |  |  | 15 |
|  | VALOR DO SEGURO | W09 | 0,85 | 3,30 | 3,55 | 13,63 |  |  |  | 15 |
|  | DESCONTO | W10 | 0,85 | 3,30 | 6,85 | 13,63 |  |  |  | 15 |
|  | OUTRAS DESPESAS ACESSÓRIAS | W15 | 0,85 | 3,30 | 10,15 | 13,63 |  |  |  | 15 |
|  | VALOR DO IPI | W12 | 0,85 | 3,30 | 13,45 | 13,63 |  |  |  | 15 |
|  | VALOR TOTAL DA NOTA | W16 | 0,85 | 4,06 | 16,75 | 13,63 | Negrito |  |  | 15 |
| TRANSPORTADOR/VOLUMES TRANSPORTADOS |  |  | 0,42 | 5,20 | 0,25 | 14,48 | Invisível |  |  |  |
|  | RAZÃO SOCIAL | X06 | 0,85 | 9,02 | 0,25 | 14,90 |  |  |  | 60 |
|  | FRETE POR CONTA DE |  | 0,85 | 2,79 | 9,27 | 14,90 |  |  | Obs 8 |  |
|  | CÓDIGO ANTT | X21 | 0,85 | 1,78 | 12,06 | 14,90 |  | X25 |  | 20 |
|  | PLACA DO VEÍCULO | X19 | 0,85 | 2,29 | 13,84 | 14,90 |  | X23 |  | 8 |
|  | UF | X10 | 0,85 | 0,76 | 16,13 | 14,90 |  |  |  | 2 |
|  | CNPJ/CPF | X04 | 0,85 | 3,94 | 16,89 | 14,90 |  |  |  | 14 |
|  | ENDEREÇO | X08 | 0,85 | 9,02 | 0,25 | 15,75 |  |  |  | 60 |
|  | MUNICÍPIO | X09 | 0,85 | 6,86 | 9,27 | 15,75 |  |  |  | 60 |
|  | UF | X10 | 0,85 | 0,76 | 16,13 | 15,75 |  |  |  | 2 |
|  | INSCRIÇÃO ESTADUAL | X07 | 0,85 | 3,94 | 16,89 | 15,75 |  |  |  | 14 |
|  | QUANTIDADE DE VOLUMES | X27 | 0,85 | 2,92 | 0,25 | 16,60 |  |  |  | 15 |
|  | ESPÉCIE | X28 | 0,85 | 3,05 | 3,17 | 16,60 |  |  |  | 60 |
|  | MARCA | X29 | 0,85 | 3,05 | 6,22 | 16,60 |  |  |  | 60 |
|  | NUMERAÇÃO | X30 | 0,85 | 4,83 | 9,27 | 16,60 |  |  |  | 60 |
|  | PESO BRUTO | X32 | 0,85 | 3,43 | 14,10 | 16,60 |  |  |  | 15 |
|  | PESO LÍQUIDO | X31 | 0,85 | 3,30 | 17,53 | 16,60 |  |  |  | 15 |
| DADOS DOS PRODUTOS/SERVIÇOS |  |  | 0,42 | 4,00 | 0,25 | 17,45 | Invisível |  |  |  |
| QUADRO DADOS DOS PRODUTOS/SERVIÇOS |  |  | 6,77 | 20,57 | 0,25 | 17,87 |  |  | Obs 4 |  |
|  | CÓDIGO | I02 |  |  |  |  |  |  |  | 60 |
|  | DESCRIÇÃO DOS PRODUTOS/SERVIÇOS | I04 |  |  |  |  |  |  |  | 120 |
|  | "COLUNAS ESPECÍFICAS DA EMPRESA" |  |  |  |  |  |  |  | Obs 2 |  |
|  | NCM/SH | I05 |  |  |  |  |  |  |  | 8 |
|  | CST | N11 |  |  |  |  |  | N12 |  |  |
|  | CFOP | I08 |  |  |  |  |  |  |  | 4 |

Pág. 97 / 232


<!-- página 98 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| NOME |  | Id da TAG | Tamanhos Mínimos |  | Posição c/ relação à margem |  | Linha | Outras TAG/ Obs |  | Tam. das TAG |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BLOCO |  |  |  |  |  |  |  |  |  |  |
|  | CAMPO |  | Altura | Largura | Esquerda | Superior |  |  |  |  |
|  | UNIDADE | I09 |  |  |  |  |  | I13 |  | 6 |
|  | QUANTIDADE | I10 |  |  |  |  |  | I14 |  | 12 |
|  | VALOR UNITÁRIO | I10a |  |  |  |  |  | I14a |  | 16 |
|  | DESCONTO | I17 |  |  |  |  |  |  |  | 15 |
|  | VALOR TOTAL | I11 |  |  |  |  |  |  | Obs 3 | 15 |
|  | B.CÁLC.ICMS | N15 |  |  |  |  |  |  |  | 15 |
|  | B.CÁLC.ICMS ST | N21 |  |  |  |  |  |  |  | 15 |
|  | VALOR ICMS | N17 |  |  |  |  |  |  |  | 15 |
|  | VALOR ICMS ST | N23 |  |  |  |  |  |  |  | 15 |
|  | VALOR IPI | O14 |  |  |  |  |  |  |  | 15 |
|  | ALÍQUOTA ICMS | N16 |  |  |  |  |  |  |  | 5 |
|  | ALÍQUOTA IPI | O13 |  |  |  |  |  |  |  | 5 |
| CÁLCULO DO ISSQN |  |  | 0,42 | 2,29 | 0,25 | 24,64 | Invisível |  |  |  |
|  | INSCRIÇÃO MUNICIPAL | C19 | 0,85 | 5,08 | 0,25 | 25,06 |  |  |  | 15 |
|  | VALOR TOTAL DOS SERVIÇOS | W18 | 0,85 | 5,08 | 5,33 | 25,06 |  |  |  | 15 |
|  | BASE DE CÁLCULO DO ISSQN | W19 | 0,85 | 5,08 | 10,41 | 25,06 |  | U02 |  | 15 |
|  | VALOR DO ISSQN | W20 | 0,85 | 5,33 | 15,49 | 25,06 |  | U04 |  | 15 |
| DADOS ADICIONAIS |  |  | 0,42 | 2,29 | 0,25 | 25,91 | Invisível |  |  |  |
|  | INFORMAÇÕES COMPLEMENTARES | Z02 | 3,07 | 12,95 | 0,25 | 26,33 |  | Z03 |  | 5256 |
| RESERVADO AO FISCO |  |  |  |  |  |  | Invisível |  |  |  |
|  | RESERVADO AO FISCO |  | 3,07 | 7,62 | 13,17 | 26,33 |  |  |  |  |

Obs 1 Permite-se a inclusão dos dados de duplicatas das TAG do grupo Y07 Obs 2 Detalhamento específicos de produtos/serviços (outras TAG do grupo H) Obs 3 Total Bruto (TAG) ou Líquido (Mod.1/1-A)? Obs 4 Colunas apresentadas na ordem descrita Obs 5 TAG: C03, C04, C06, C07, C08, C09, C11, C12, C13, C16 Obs 6 TAG: B11 Obs 7 TAG: B07, B08 Obs 8 TAG: X02 Obs 9 Campo utilizado exclusivamente no Modelo de Contingência

7.8.2 Formulário A-4 em Modo Paisagem O eixo 0 (zero) é no início da folha no canto superior esquerdo.

| NOME |  | Id da TAG | Tamanho Mínimo |  | Posição c/ relação à margem |  | Linha | Outras tag/ obs |  | Tama das TAG |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BLOCO |  |  |  |  |  |  |  |  |  |  |
|  | CAMPO |  | Altura | Largura | Esquerda | Superior |  |  |  |  |
| CANHOTO |  |  |  |  |  |  |  |  |  |  |
|  | NF-e / Nº 000.000.000 / SÉRIE 000 |  | 4,53 | 2,03 | 0,13 | 0,47 |  |  |  |  |
|  | RECEBEMOS DE... |  | 16,95 | 1,02 | 0,13 | 5,00 |  |  |  |  |
|  | IDENTIFICAÇÃO E ASSINATURA... |  | 9,21 | 1,02 | 1,15 | 5,00 |  |  |  |  |
|  | DATA DE RECEBIMENTO |  | 6,75 | 1,05 | 1,15 | 14,21 |  |  |  |  |
| DADOS DA NF-e |  |  |  |  |  |  |  |  |  |  |
|  | QUADRO IDENTIFICAÇÃO DO EMITENTE |  | 3,10 | 11,43 | 2,41 | 0,47 |  |  | Obs 5 |  |
|  | QUADRO DA DESCRIÇÃO "DANFE..." |  | 3,10 | 3,05 | 13,84 | 0,47 |  |  |  |  |
|  | QUADRO CÓDIGO DE BARRAS DA CHAVE |  | 1,19 | 12,57 | 16,89 | 0,47 |  |  |  |  |
|  | CÓDIGO DE BARRAS DA CHAVE |  |  |  |  |  |  |  |  |  |
|  | CHAVE DE ACESSO |  | 0,64 | 12,57 | 16,89 | 1,66 |  |  |  | 44 |
|  | QUADRO TIPO DE OPERAÇÃO |  |  |  |  |  | Invisível |  | Obs 6 |  |
|  | QUADRO CÓDIGO DE BARRAS DOS DADOS |  | 1,19 | 12,57 | 16,89 | 2,38 |  |  | Obs 9 |  |
|  | CÓDIGO DE BARRAS DOS DADOS |  |  |  |  |  |  |  | Obs 9 |  |
|  | QUADRO NÚMERO/FL./SÉRIE DA NF-e |  |  |  |  |  | Invisível |  | Obs 7 |  |
|  | DADOS DA NF-e |  | 0,64 | 12,57 | 16,89 | 3,57 |  |  | Obs 9 | 44 |
|  | NATUREZA DA OPERAÇÃO | B04 | 0,64 | 13,97 | 2,92 | 3,57 |  |  |  | 60 |
|  | INSCRIÇÃO ESTADUAL DO EMITENTE | C17 | 0,64 | 8,89 | 2,92 | 4,21 |  |  |  | 14 |
|  | INSCRIÇÃO ESTADUAL DE ST DO EMITENTE | C18 | 0,64 | 8,89 | 11,81 | 4,21 |  |  |  | 14 |
|  | CNPJ DO EMITENTE | C02 | 0,64 | 8,76 | 20,70 | 4,21 |  |  |  | 14 |
| DESTINATÁRIO/REMETENTE |  |  | 1,92 | 0,51 | 2,41 | 4,85 |  |  |  |  |
|  | RAZÃO SOCIAL | E04 | 0,64 | 16,38 | 2,92 | 4,85 |  |  |  | 60 |
|  | CNPJ | E02 | 0,64 | 5,84 | 19,30 | 4,85 | Negrito |  |  | 14 |
|  | DATA DA EMISSÃO | B09 | 0,64 | 4,32 | 25,14 | 4,85 |  |  |  | 10 |
|  | ENDEREÇO | E06 | 0,64 | 12,45 | 2,92 | 5,49 |  | E07 |  | 120 |
|  | BAIRRO/DISTRITO | E09 | 0,64 | 5,84 | 15,37 | 5,49 |  |  |  | 60 |
|  | CEP | E13 | 0,64 | 3,94 | 21,21 | 5,49 |  |  |  | 8 |
|  | DATA DA ENTRADA/SAÍDA | B10 | 0,64 | 4,32 | 25,14 | 5,49 | Negrito |  |  | 10 |
|  | MUNICÍPIO | E11 | 0,64 | 10,03 | 2,92 | 6,13 |  |  |  | 60 |
|  | FONE/FAX | E16 | 0,64 | 5,08 | 12,95 | 6,13 |  |  |  | 10 |
|  | UF | E12 | 0,64 | 1,27 | 18,03 | 6,13 |  |  |  | 2 |
|  | INSCRIÇÃO ESTADUAL | E03 | 0,64 | 5,84 | 19,30 | 6,13 |  |  |  | 14 |
|  | HORA DA ENTRADA/SAÍDA |  | 0,64 | 4,32 | 25,14 | 6,13 | Negrito |  |  |  |
| FATURA/DUPLICATAS |  |  | 0,64 | 0,51 | 2,41 | 6,77 | Invisível |  |  |  |

Pág. 98 / 232


<!-- página 99 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| NOME |  | Id da TAG | Tamanho Mínimo |  | Posição c/ relação à margem |  | Linha | Outras tag/ obs |  | Tama das TAG |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BLOCO |  |  |  |  |  |  |  |  |  |  |
|  | CAMPO |  | Altura | Largura | Esquerda | Superior |  |  |  |  |
|  | FATURA | Y02 | 0,64 | 26,54 | 2,92 | 6,77 |  |  | Obs 1 |  |
| CÁLCULO DO IMPOSTO |  |  | 1,28 | 0,51 | 2,41 | 7,41 | Invisível |  |  |  |
|  | BASE DE CÁLCULO DO ICMS | W03 | 0,64 | 5,33 | 2,92 | 7,41 |  |  |  | 15 |
|  | VALOR DO ICMS | W04 | 0,64 | 5,33 | 8,25 | 7,41 |  |  |  | 15 |
|  | BASE DE CÁLCULO DO ICMS ST | W05 | 0,64 | 5,33 | 13,58 | 7,41 |  |  |  | 15 |
|  | VALOR DO ICMS ST | W06 | 0,64 | 5,33 | 18,91 | 7,41 |  |  |  | 15 |
|  | VALOR TOTAL DOS PRODUTOS | W07 | 0,64 | 5,21 | 24,24 | 7,41 |  |  |  | 15 |
|  | VALOR DO FRETE | W08 | 0,64 | 4,32 | 2,92 | 8,05 |  |  |  | 15 |
|  | VALOR DO SEGURO | W09 | 0,64 | 4,32 | 7,24 | 8,05 |  |  |  | 15 |
|  | DESCONTO | W10 | 0,64 | 4,32 | 11,56 | 8,05 |  |  |  | 15 |
|  | OUTRAS DESPESAS ACESSÓRIAS | W15 | 0,64 | 4,32 | 15,88 | 8,05 |  |  |  | 15 |
|  | VALOR DO IPI | W12 | 0,64 | 4,32 | 20,20 | 8,05 |  |  |  | 15 |
|  | VALOR TOTAL DA NOTA | W16 | 0,64 | 4,95 | 24,52 | 8,05 | Negrito |  |  | 15 |
| TRANSPORTADOR/VOLUMES TRANSPORTADOS |  |  | 1,92 | 0,51 | 2,41 | 8,69 |  |  |  |  |
|  | RAZÃO SOCIAL | X06 | 0,64 | 11,56 | 2,92 | 8,69 |  |  |  | 60 |
|  | FRETE POR CONTA DE |  | 0,64 | 2,79 | 14,48 | 8,69 |  |  | Obs 8 |  |
|  | CÓDIGO ANTT | X21 | 0,64 | 2,54 | 17,27 | 8,69 |  | X25 |  | 20 |
|  | PLACA DO VEÍCULO | X19 | 0,64 | 3,81 | 19,81 | 8,69 |  | X23 |  | 8 |
|  | UF | X20 | 0,64 | 1,02 | 23,62 | 8,69 |  | X24 |  | 2 |
|  | CNPJ/CPF | X04 | 0,64 | 4,83 | 24,64 | 8,69 |  |  |  | 14 |
|  | ENDEREÇO | X08 | 0,64 | 11,56 | 2,92 | 9,33 |  |  |  | 60 |
|  | MUNICÍPIO | X09 | 0,64 | 9,14 | 14,48 | 9,33 |  |  |  | 60 |
|  | UF | X10 | 0,64 | 1,02 | 23,62 | 9,33 |  |  |  | 2 |
|  | INSCRIÇÃO ESTADUAL | X07 | 0,64 | 4,83 | 24,64 | 9,33 |  |  |  | 14 |
|  | QUANTIDADE DE VOLUMES | X27 | 0,64 | 3,56 | 2,92 | 9,97 |  |  |  | 15 |
|  | ESPÉCIE | X28 | 0,64 | 3,81 | 6,48 | 9,97 |  |  |  | 60 |
|  | MARCA | X29 | 0,64 | 4,19 | 10,29 | 9,97 |  |  |  | 60 |
|  | NUMERAÇÃO | X30 | 0,64 | 5,08 | 14,48 | 9,97 |  |  |  | 60 |
|  | PESO BRUTO | X32 | 0,64 | 5,08 | 19,56 | 9,97 |  |  |  | 15 |
|  | PESO LÍQUIDO | X31 | 0,64 | 4,83 | 24,64 | 9,97 |  |  |  | 15 |
| DADOS DOS PRODUTOS/SERVIÇOS |  |  | 6,67 | 0,51 | 2,41 | 10,61 |  |  |  |  |
| QUADRO DADOS DOS PRODUTOS/SERVIÇOS |  |  | 6,67 | 26,54 | 2,92 | 10,61 |  |  | Obs 4 |  |
|  | CÓDIGO | I02 |  |  |  |  |  |  |  | 60 |
|  | DESCRIÇÃO DOS PRODUTOS/SERVIÇOS | I04 |  |  |  |  |  |  |  | 120 |
|  | "COLUNAS ESPECÍFICAS DA EMPRESA" |  |  |  |  |  |  |  | Obs 2 |  |
|  | NCM/SH | I05 |  |  |  |  |  |  |  | 8 |
|  | CST | N11 |  |  |  |  |  | N12 |  |  |
|  | CFOP | I08 |  |  |  |  |  |  |  | 4 |
|  | UNIDADE | I09 |  |  |  |  |  | I13 |  | 6 |
|  | QUANTIDADE | I10 |  |  |  |  |  | I14 |  | 12 |
|  | VALOR UNITÁRIO | I10a |  |  |  |  |  | I14a |  | 16 |
|  | DESCONTO | I17 |  |  |  |  |  |  |  | 15 |
|  | VALOR TOTAL | I11 |  |  |  |  |  |  | Obs 3 | 15 |
|  | B.CÁLC.ICMS | N15 |  |  |  |  |  |  |  | 15 |
|  | B.CÁLC.ICMS ST | N21 |  |  |  |  |  |  |  | 15 |
|  | VALOR ICMS | N17 |  |  |  |  |  |  |  | 15 |
|  | VALOR ICMS ST | N23 |  |  |  |  |  |  |  | 15 |
|  | VALOR IPI | O14 |  |  |  |  |  |  |  | 15 |
|  | ALÍQUOTA ICMS | N16 |  |  |  |  |  |  |  | 5 |
|  | ALÍQUOTA IPI | O13 |  |  |  |  |  |  |  | 5 |
| CÁLCULO DO ISSQN |  |  | 0,67 | 0,51 | 2,41 | 17,28 |  |  |  |  |
|  | INSCRIÇÃO MUNICIPAL | C19 | 0,67 | 6,60 | 2,92 | 17,28 |  |  |  | 15 |
|  | VALOR TOTAL DOS SERVIÇOS | W18 | 0,67 | 6,60 | 9,52 | 17,28 |  |  |  | 15 |
|  | BASE DE CÁLCULO DO ISSQN | W19 | 0,67 | 6,60 | 16,12 | 17,28 |  | U02 |  | 15 |
|  | VALOR DO ISSQN | W20 | 0,67 | 6,73 | 22,72 | 17,28 |  | U04 |  | 15 |
| DADOS ADICIONAIS |  |  | 2,94 | 0,51 | 2,41 | 17,95 |  |  |  |  |
|  | INFORMAÇÕES COMPLEMENTARES | Z02 | 2,94 | 19,05 | 2,92 | 17,95 |  | Z03 |  | 5256 |
| RESERVADO AO FISCO |  |  |  |  |  |  |  |  |  |  |
|  | RESERVADO AO FISCO |  | 2,94 | 7,49 | 21,97 | 17,95 |  |  |  |  |

Obs 1 Permite-se a inclusão dos dados de duplicatas das TAG do grupo Y07 Obs 2 Detalhamento específicos de produtos/serviços (outras TAG do grupo H) Obs 3 Total Bruto (TAG) ou Líquido (Mod.1/1-A)? Obs 4 Colunas apresentadas na ordem descrita Obs 5 TAG: C03, C04, C06, C07, C08, C09, C11, C12, C13, C16 Obs 6 TAG: B11 Obs 7 TAG: B07, B08 Obs 8 TAG: X02 Obs 9 Campo utilizado exclusivamente no Modelo de Contingência

Pág. 99 / 232


<!-- página 100 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

7.9 Campos de Conteúdo Variável O leiaute de impressão DANFE prevê dois campos de conteúdo variável logo abaixo do local onde é impressa a chave de acesso, de acordo com a seguinte disposição:

| DANFE DOCUMENTO AUXILIAR DA NOTA FISCAL ELETRÔNICA 0- ENTRADA 1- SAÍDA Nº 999.999.999 SÉRIE 999 FOLHA 01/01 1 | 99999999999999999999999999999999999999999999 |
| --- | --- |
|  | 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 CHAVE DE ACESSO |
|  | Campo 1 de conteúdo variável |
|  | Campo 2 de conteúdo variável |

O conteúdo destes campos é função da forma de emissão da NF-e.

7.9.1 Emissão Normal da NF-e e SCAN A emissão de NF-e normal e emissão com a utilização do Sistema de Contingência do Ambiente Nacional (SCAN) são formas conclusivas de emissão da NF-e, pois é dada a autorização de uso para a NF-e, sem necessidade de posterior transmissão para a SEFAZ. Nestes casos, após a obtenção da autorização de uso da NF-e o emissor poderá imprimir o DANFE em papel comum, informando o número do protocolo de autorização de uso e a data e a hora de autorização no Campo 2, de acordo com a seguinte disposição:

| DANFE DOCUMENTO AUXILIAR DA NOTA FISCAL ELETRÔNICA 0- ENTRADA 1-SAÍDA Nº 999.999.999 SÉRIE 999 FOLHA 01/01 1 | 99999999999999999999999999999999999999999999 |
| --- | --- |
|  | 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 CHAVE DE ACESSO |
|  | Consulta de autenticidade no portal nacional da NF-e www.nfe.fazenda.gov.br/portal ou no site da Sefaz Autorizadora |
|  | 11090123456789 12/03/2009 10:00:00 PROTOCOLO DE AUTORIZAÇÃO DE USO |

O Campo 1 conterá a mensagem informando onde pode ser consultada a autenticidade da NF-e a partir do valor da chave de acesso.

7.9.2 Emissão da NF-e em Contingência com Impressão do DANFE em Formulário de Segurança O uso do formulário de segurança (FS ou FS-DA) para impressão do DANFE é a forma de contingência mais simples. As NF-e devem ser transmitidas posteriormente para a SEFAZ quando cessados os problemas técnicos que impediam a transmissão. Neste caso, o emissor deverá gerar o Código de Barras Adicional “Dados da NF-e” no Campo 1 e a representação numérica deste Código de Barras Adicional no Campo 2:

Pág. 100 / 232


<!-- página 101 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 6aed5ca737b8 -->

> **[Figura, página 101, descrita em texto a partir da imagem]**
>
> Modelo: cabeçalho do DANFE com os campos de códigos (sobre fundo de formulário de segurança)
>
> - Coluna da esquerda: **DANFE**; "DOCUMENTO AUXILIAR DA NOTA FISCAL ELETRÔNICA"; "0-ENTRADA / 1-SAÍDA" com caixa preenchida com "1"; "Nº 999.999.999"; "SÉRIE 999"; "FOLHA 01/01".
> - Coluna da direita, de cima para baixo:
>   - "99999999999999999999999999999999999999999999" (lugar do código de barras);
>   - "CHAVE DE ACESSO": "9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999";
>   - "999999999999999999999999999999999999" (lugar do segundo código de barras);
>   - "DADOS DA NF-E": "9999 9999 9999 9999 9999 9999 9999 9999 9999".

| DANFE DOCUMENTO AUXILIAR DA NOTA FISCAL ELETRÔNICA 0-ENTRADA 1-SAÍDA Nº 999.999.999 SÉRIE 999 FOLHA 01/01 1 | 99999999999999999999999999999999999999999999 |
| --- | --- |
|  | 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 CHAVE DE ACESSO |
|  | 999999999999999999999999999999999999 |
|  | 9999 9999 9999 9999 9999 9999 9999 9999 9999 DADOS DA NF-E |

O Código de Barras Adicional dos Dados da NF-e será formado pelo seguinte conteúdo, em um total de 36 caracteres:

|  | cUF | tpEmis | CNPJ | vNF | ICMSp | ICMSs | DD | DV |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Quantidade de caracteres | 02 | 01 | 14 | 14 | 01 | 01 | 02 | 01 |

- cUF = Código da UF do destinatário ou remetente do Documento Fiscal, informar 99 quando a operação for de comércio exterior; - tpEmis = Forma de Emissão da NF-e, informar 2-Contingência FS ou 5- Contingência FS-DA, conforme o Anexo I. - CNPJ = CNPJ do destinatário ou do remetente, informar zeros no caso de operação com o exterior ou o CPF caso o destinatário ou remetente seja pessoa física; - vNF = Valor Total da NF-e (sem ponto decimal, informar sempre os centavos); - ICMSp = Destaque de ICMS próprio na NF-e no seguinte formato:

1 = há destaque de ICMS próprio;

2 = não há destaque de ICMS próprio.

- ICMSs = Destaque de ICMS por substituição tributária na NF-e, no seguinte formato:

1 = há destaque de ICMS por substituição tributária;

2 = não há destaque de ICMS por substituição tributária.

- DD = Dia da emissão da NF-e; - DV = Dígito Verificador, calculado de forma igual ao DV da Chave de Acesso (item 5.4). Obs. Todos os campos que formam o código de barras devem ser preenchidos com alinhamento à direita, sem formatação e com os zeros não significativos necessários para alcançar o tamanho do campo.

7.9.3 Emissão da NF-e com Prévio Registro da DPEC no Ambiente Nacional Nesta modalidade de contingência eletrônica o emissor deve gerar a Declaração Prévia de Emissão em Contingência (DPEC), que consiste em um arquivo de resumo das operações que está realizando. Este arquivo será transmitido ao Ambiente Nacional para registro da DPEC. Após o registro da DPEC o emissor poderá imprimir o DANFE em papel comum devendo consignar o número e data e hora do registro do DPEC no campo 2:

|  | DANFE DOCUMENTO AUXILIAR DA NOTA FISCAL ELETRÔNICA | 99999999999999999999999999999999999999999999 |
| --- | --- | --- |

Pág. 101 / 232


<!-- página 102 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| 0-ENTRADA 1-SAÍDA Nº 999.999.999 SÉRIE 999 1 | 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 9999 CHAVE DE ACESSO |
| --- | --- |
|  | Consulta de autenticidade no portal da NF-e www.nfe.fazenda.gov.br/portal |
| ~~FOLHA 01/01~~ | 11090123456789 12/03/2009 10:00:00 NÚMERO DE REGISTRO DPEC |

7.10 Outros

7.10.1 Marca d’Água O formulário poderá conter marca d’água desde que não prejudique a legibilidade dos dados impressos.

7.10.2 Impressão do Número da Folha O número de ordem e o número total de folhas deverão ser impressos na parte superior de cada uma das folhas do DANFE, inclusive na primeira, mesmo que se utilize uma única folha.

7.10.3 Limitações da Impressora Se, no formato retrato, for necessária a utilização de uma margem superior ou inferior maior, devido a limitações da impressora, a redução necessária poderá ser feita somente na altura do quadro de “Dados dos Produtos/Serviços” deslocando os campos seguintes para cima pelo valor desta redução. Essa redução não é permitida no formato paisagem.

7.10.4 Código de Barras É permitida a impressão de código de barras de informações existentes na NF-e de interesse do emissor no quadro de informações complementares, no rodapé ou no verso do DANFE.

Pág. 102 / 232

> **Riscado no original (texto retirado nesta versão):** FOLHA 01/01

<!-- página 103 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

8. Contingência As situações de contingência estão regradas no Anexo X - Manual de Contingência, devendo o contribuinte seguir as disposições do referido manual.

Pág. 103 / 232


<!-- página 104 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

9. Ambientes de Homologação e de Produção As Secretarias de Fazenda Estaduais mantêm dois ambientes para recepção de NF-e. O ambiente de homologação é específico para a realização de testes e integração das aplicações do contribuinte durante a fase de implementação e adequação do sistema de emissão de NF-e do contribuinte. A autorização de uso de NF-e no ambiente de produção, nos termos das cláusulas quarta e quinta do Ajuste Sinief 07/05, de 30 de setembro de 2005, tem o efeito de permitir que o arquivo da NF-e seja utilizado como documento fiscal. A utilização pelo contribuinte de qualquer um dos dois ambientes fica condicionada a prévia autorização da Secretaria de Fazenda, Finanças ou Tributação de sua UF, através do respectivo processo de credenciamento. O acesso a cada dos um ambientes será concedido mediante prévia requisição do contribuinte ou de ofício, caso seja de interesse da Administração Tributária.

Pág. 104 / 232


<!-- página 105 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

10. Distribuição da NF-e para o Destinatário Conforme previsto na cláusula décima do Ajuste Sinief 07/05, de 30 de setembro de 2005, o emitente e o destinatário deverão manter em arquivo digital as Notas Fiscais eletrônicas pelo prazo estabelecido na legislação tributária para a guarda dos documentos fiscais, devendo ser apresentadas à administração tributária, quando solicitado. O emissor da Nota Fiscal Eletrônica deve enviar o arquivo digital da NF-e para o destinatário, seja de forma eletrônica ou por qualquer outro meio que possibilite o destinatário ter acesso ao arquivo digital. O DANFE é um Documento Auxiliar da Nota Fiscal Eletrônica e, ainda que hábil para acompanhar o trânsito de mercadorias, não substitui o arquivo da Nota Fiscal Eletrônica em nenhuma hipótese. Os destinatários que não sejam credenciados para operar com a NF-e poderão escriturar a NF-e com base nas informações contidas no DANFE, que neste caso deverá ser mantido pelo prazo decadencial para apresentação à Administração Tributária quando solicitado.

10.1 Processo de Distribuição A modalidade tecnológica de intercâmbio do documento eletrônico entre o emissor e receptor deve ser acordada entre ambos, respeitando o sigilo fiscal e o padrão de conteúdo de dados definido neste item. As formas mais comuns de troca de informações entre as empresas no comércio eletrônico (B2B) são:

• troca de mensagens em sistema específico, baseado em WEB ou rede privativa; • troca de arquivos; • troca de mensagens via e-mail; • disponibilização de informações em portais, com acesso sob demanda e autenticação de acesso.

10.2 Leiaute da Distribuição: NF-e Deverá ser disponibilizado para o destinatário o mesmo conteúdo da NF-e enviada para a SEFAZ, complementada com a informação da Autorização de Uso, na forma que segue. Schema XML: procNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XR01 | nfeProc | Raiz | - | - | - | - | - | TAG raiz |
| XR02 | versao | A | XR01 | N | 1-1 | 1-4 | 2 |  |
| XR03 | NFe | G | XR01 | - | 1-1 | - | - |  |
| XR04 | (dados) | - | - | - | - | - | - | Dados da NF-e, inclusive com os dados da assinatura (Anexo I) |
| XR05 | protNfe | G | XR01 | - | 1-1 | - | - |  |
| XR06 | (dados) | - | - | - | - | - | - | Dados do Protocolo de Autorização de Uso (item 4.2.2) |

Pág. 105 / 232


<!-- página 106 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

10.3 Leiaute de Distribuição: Cancelamento de NF-e Deverá ser disponibilizado para o destinatário o mesmo conteúdo da NF-e enviada para a SEFAZ, complementada com os dados da homologação do pedido de cancelamento, na forma que segue. Schema XML: procCancNFe_v2.00.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| YR01 | procCancNFe | Raiz | - | - | - | - | - | TAG raiz |
| YR02 | versao | A | YR01 | N | 1-1 | 1-4 | 2 |  |
| YR03 | cancNFe | G | YR01 | - | 1-1 | - | - |  |
| YR04 | (dados) | - | - | - | - | - | - | Dados do Pedido de Cancelamento (item 4.3.1) |
| YR05 | retCancNfe | G | YR01 | - | 1-1 | - | - |  |
| YR06 | (dados) | - | - | - | - | - | - | Dados da homologação do pedido (item 4.3.2) |

Pág. 106 / 232


<!-- página 107 -->

Anexo I – Leiaute da NF-e

Diagrama simplificado dos grupos de informações da NF-e

<!-- figura 33bb9988f4a6 -->

> **[Figura, página 107, descrita em texto a partir da imagem]**
>
> Diagrama: estrutura geral do XML da NF-e
>
> - `NFe` (em ordem)
>   - `infNFe` (em ordem)
>     - `ide`
>     - `emit`
>     - `avulsa` (opcional)
>     - `dest`
>     - `retirada` (opcional)
>     - `entrega` (opcional)
>     - `det` (`1..990`) (em ordem)
>       - `prod`
>         - um destes (todos opcionais):
>           - `veicProd`
>           - `med`
>           - `arma`
>           - `comb`
>           - `cana`
>       - `imposto` (em ordem)
>         - um destes:
>           - grupo (em ordem): `ICMS`, `IPI` (opcional), `II` (opcional)
>           - `ISSQN`
>         - `PIS`
>         - `PISST` (opcional)
>         - `COFINS`
>         - `COFINSNT` (opcional) (grafia como na figura)
>     - `total`
>     - `transp`
>     - `cobranca` (opcional)
>     - `infAdic` (opcional)
>     - `exporta` (opcional)
>   - `Signature`

Schema XML: nfe_v99.99.xsd

Página 107 de 232


<!-- página 108 -->

| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | - |  |  | NFe |  |  | TAG raiz da NF-e |  |  | G |  |  | - |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | TAG raiz da NF-e |  |
| A - Dados da Nota Fiscal eletrônica |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| 1 |  |  |  | A01 |  |  | infNFe |  |  | Grupo das informações da NF- |  |  | G |  |  | Raiz |  |  | - |  |  | 1-1 |  |  | - |  |  |  |  |  | Grupo que contém as |  |
|  |  |  |  |  |  |  |  |  |  | e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | informações da NF-e |  |
| 2 |  |  | A02 |  |  | versao |  |  | Versão do leiaute |  |  | A |  |  | A01 |  |  | N |  |  | 1-1 |  |  | 1-4 |  |  | 2 |  |  | Versão do leiaute (v2.0) |  |  |
| 3 |  |  | A03 |  |  | Id |  |  | Identificador da TAG a ser assinada |  |  | ID |  |  | A01 |  |  | C |  |  | 1-1 |  |  | 47 |  |  |  |  |  | informar a chave de acesso da NF-e precedida do literal ‘NFe’, acrescentada a validação do formato (v2.0). |  |  |
| 4 |  |  | A04 |  |  | pk_nItem |  |  | regra para que a numeração do item de detalhe da NF-e seja única. |  |  | RC |  |  | - |  |  | - |  |  | 1-1 |  |  |  |  |  |  |  |  | Regra de validação do item de detalhe da NF-e, campo de controle do Schema XML, o contribuinte não deve se preocupar com o preenchimento deste campo. |  |  |
| B - Identificação da Nota Fiscal eletrônica |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 5 |  |  |  | B01 |  |  | ide |  |  | Grupo das informações de |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  | identificação da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 6 |  |  | B02 |  |  | cUF |  |  | Código da UF do emitente do Documento Fiscal |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Código da UF do emitente do Documento Fiscal. Utilizar a Tabela do IBGE de código de unidades da federação (Anexo IV - Tabela de UF, Município e País). |  |  |
| 7 |  |  | B03 |  |  | cNF |  |  | Código Numérico que compõe a Chave de Acesso |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 8 |  |  |  |  |  | Código numérico que compõe a Chave de Acesso. Número aleatório gerado pelo emitente para cada NF-e para evitar acessos indevidos da NF-e. (v2.0) |  |  |
| 8 |  |  | B04 |  |  | natOp |  |  | Descrição da Natureza da Operação |  |  | E |  |  | B01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Informar a natureza da operação de que decorrer a saída ou a entrada, tais como: venda, compra, transferência, |  |  |

Página 108 de 232


<!-- página 109 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | devolução, importação, consignação, remessa (para fins de demonstração, de industrialização ou outra), conforme previsto na alínea 'i', inciso I, art. 19 do CONVÊNIO S/Nº, de 15 de dezembro de 1970. |  |  |
| 9 | B05 |  |  | indPag |  |  | Indicador da forma de pagamento |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – pagamento à vista; 1 – pagamento à prazo; 2 - outros. |  |  |
| 10 | B06 |  |  | mod |  |  | Código do Modelo do Documento Fiscal |  |  | E |  |  | B01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Utilizar o código 55 para identificação da NF-e, emitida em substituição ao modelo 1 ou 1A. |  |  |
| 11 | B07 |  |  | serie |  |  | Série do Documento Fiscal |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  | Série do Documento Fiscal, preencher com zeros na hipótese de a NF-e não possuir série. (v2.0) Série 890-899 de uso exclusivo para emissão de NF-e avulsa, pelo contribuinte com seu certificado digital, através do site do Fisco (procEmi=2). (v2.0) Serie 900-999 – uso exclusivo de NF-e emitidas no SCAN. (v2.0) |  |  |
| 12 | B08 |  |  | nNF |  |  | Número do Documento Fiscal |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1-9 |  |  |  |  |  | Número do Documento Fiscal. |  |  |
| 13 | B09 |  |  | dEmi |  |  | Data de emissão do Documento Fiscal |  |  | E |  |  | B01 |  |  | D |  |  | 1-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| 14 | B10 |  |  | dSaiEnt |  |  | Data de Saída ou da Entrada da Mercadoria/Produto |  |  | E |  |  | B01 |  |  | D |  |  | 0-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| 14a | B10a |  |  | hSaiEnt |  |  | Hora de Saída ou da Entrada da Mercadoria/Produto |  |  | E |  |  | B01 |  |  | H |  |  | 0-1 |  |  |  |  |  |  |  |  | Formato “HH:MM:SS” (v.2.0) |  |  |
| 15 | B11 |  |  | tpNF |  |  | Tipo de Operação |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0-entrada / 1-saída |  |  |
| 16 | B12 |  |  | cMunFG |  |  | Código do Município de |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 7 |  |  |  |  |  | Informar o município de |  |  |

Página 109 de 232


<!-- página 110 -->

| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  | Ocorrência do Fato Gerador |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ocorrência do fato gerador do ICMS. Utilizar a Tabela do IBGE (Anexo VII - Tabela de UF, Município e País) |  |  |
| 16a |  |  | B12a |  |  | NFref |  |  | Grupo de informação das NF/NF-e referenciadas |  |  | G |  |  | B01 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  |  | Grupo com as informações das |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | NF/NF-e /NF de produtor/ |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Cupom Fiscal referenciadas. |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Esta informação será utilizada |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | nas hipóteses previstas na |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | legislação. (Ex.: Devolução de |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Mercadorias, Substituição de NF |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | cancelada, Complementação de |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | NF, etc.). (v.2.0) |  |
| 17 |  |  | B13 |  |  | refNFe |  |  | Chave de acesso da NF-e referenciada |  |  | CE |  |  | B12a |  |  | N |  |  | 1-1 |  |  | 44 |  |  |  |  |  | Utilizar esta TAG para referenciar uma Nota Fiscal Eletrônica emitida anteriormente, vinculada a NF-e atual. |  |  |
| 18 |  |  | B14 |  |  |  | refNF |  |  | Grupo de informação da NF |  |  | C |  | B12a |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  | modelo 1/1A referenciada |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 19 |  |  | B15 |  |  | cUF |  |  | Código da UF do emitente do Documento Fiscal |  |  | E |  |  | B14 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Utilizar a Tabela do IBGE (Anexo VII - Tabela de UF, Município e País) |  |  |
| 20 |  |  | B16 |  |  | AAMM |  |  | Ano e Mês de emissão da NF- e |  |  | E |  |  | B14 |  |  | N |  |  | 1-1 |  |  | 4 |  |  |  |  |  | AAMM da emissão da NF |  |  |
| 21 |  |  | B17 |  |  | CNPJ |  |  | CNPJ do emitente |  |  | E |  |  | B14 |  |  | C |  |  | 1-1 |  |  | 14 |  |  |  |  |  | Informar o CNPJ do emitente da NF |  |  |
| 22 |  |  | B18 |  |  | mod |  |  | Modelo do Documento Fiscal |  |  | E |  |  | B14 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Informar o código do modelo do Documento fiscal: 01 – modelo 01 |  |  |
| 23 |  |  | B19 |  |  | serie |  |  | Série do Documento Fiscal |  |  | E |  |  | B14 |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  | Informar a série do documento fiscal (informar zero se inexistente). |  |  |
| 24 |  |  | B20 |  |  | nNF |  |  | Número do Documento Fiscal |  |  | E |  |  | B14 |  |  | N |  |  | 1-1 |  |  | 1-9 |  |  |  |  |  | 1 – 999999999 |  |  |
|  | 24a |  |  | B20a |  |  | refNFP |  |  | Grupo de informações da NF |  |  | C |  |  | B12a |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |

Página 110 de 232


<!-- página 111 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  | de produtor rural referenciada |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 24b | B20b |  |  | cUF |  |  | Código da UF do emitente do Documento Fiscal |  |  | E |  |  | B20a |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Utilizar a Tabela do IBGE (Anexo VII - Tabela de UF, Município e País) (v2.0) |  |  |
| 24c | B20c |  |  | AAMM |  |  | Ano e Mês de emissão da NF- e |  |  | E |  |  | B20a |  |  | N |  |  | 1-1 |  |  | 4 |  |  |  |  |  | AAMM da emissão da NF de produtor (v2.0) |  |  |
| 24d | B20d |  |  | CNPJ |  |  | CNPJ do emitente |  |  | CE |  |  | B20a |  |  | C |  |  | 1-1 |  |  | 14 |  |  |  |  |  | Informar o CNPJ do emitente da NF de produtor (v2.0) |  |  |
| 24e | B20e |  |  | CPF |  |  | CPF do emitente |  |  | CE |  |  | B20a |  |  | C |  |  | 1-1 |  |  | 11 |  |  |  |  |  | Informar o CPF do emitente da NF de produtor (v2.0) |  |  |
| 24f | B20f |  |  | IE |  |  | IE do emitente |  |  | E |  |  | B20a |  |  | C |  |  | 1-1 |  |  | 1-14 |  |  |  |  |  | Informar a IE do emitente da NF de Produtor (v2.0) |  |  |
| 24g | B20f |  |  | mod |  |  | Modelo do Documento Fiscal |  |  | E |  |  | B20a |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Informar o código 04 – NF de Produtor ou 01- para NF avulsa (v2.0) |  |  |
| 24h | B20g |  |  | serie |  |  | Série do Documento Fiscal |  |  | E |  |  | B20a |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  | Informar a série do documento fiscal (informar zero se inexistente) (v2.0). |  |  |
| 24h | B20h |  |  | nNF |  |  | Número do Documento Fiscal |  |  | E |  |  | B20a |  |  | N |  |  | 1-1 |  |  | 1-9 |  |  |  |  |  | 1 – 999999999 - (v2.0) |  |  |
| 24i | B20i |  |  | refCTe |  |  | Chave de acesso do CT-e referenciada |  |  | E |  |  | B12a |  |  | N |  |  | 1-1 |  |  | 44 |  |  |  |  |  | Utilizar esta TAG para referenciar um CT-e emitido anteriormente, vinculada a NF-e atual - (v2.0). |  |  |
| 24j | B20j |  |  | refECF |  |  | Informações do Cupom Fiscal referenciado |  |  | G |  |  | B12a |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | Grupo do Cupom Fiscal vinculado à NF-e (v2.0). |  |  |
| 24k | B20k |  |  | mod |  |  | Modelo do Documento Fiscal |  |  | E |  |  | B20j |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Preencher com "2B", quando se tratar de Cupom Fiscal emitido por máquina registradora (não ECF), com "2C", quando se tratar de Cupom Fiscal PDV, ou "2D", quando se tratar de Cupom Fiscal (emitido por ECF) (v2.0). |  |  |

Página 111 de 232


<!-- página 112 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 24l | B20l |  |  | nECF |  |  | Número de ordem seqüencial do ECF |  |  | E |  |  | B20j |  |  | N |  |  | 1-1 |  |  | 3 |  |  |  |  |  | Informar o número de ordem seqüencial do ECF que emitiu o Cupom Fiscal vinculado à NF-e (v2.0). |  |  |
| 24m | B20m |  |  | nCOO |  |  | Número do Contador de Ordem de Operação - COO |  |  | E |  |  | B20j |  |  | N |  |  | 1-1 |  |  | 6 |  |  |  |  |  | Informar o Número do Contador de Ordem de Operação - COO vinculado à NF-e (v2.0). |  |  |
| 25 | B21 |  |  | tpImp |  |  | Formato de Impressão do DANFE |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 1-Retrato/ 2-Paisagem |  |  |
| 26 | B22 |  |  | tpEmis |  |  | Tipo de Emissão da NF-e |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 1 – Normal – emissão normal; 2 – Contingência FS – emissão em contingência com impressão do DANFE em Formulário de Segurança; 3 – Contingência SCAN – emissão em contingência no Sistema de Contingência do Ambiente Nacional – SCAN; 4 – Contingência DPEC - emissão em contingência com envio da Declaração Prévia de Emissão em Contingência – DPEC; 5 – Contingência FS-DA - emissão em contingência com impressão do DANFE em Formulário de Segurança para Impressão de Documento Auxiliar de Documento Fiscal Eletrônico (FS-DA). |  |  |
| 27 | B23 |  |  | cDV |  |  | Dígito Verificador da Chave de Acesso da NF-e |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Informar o DV da Chave de Acesso da NF-e, o DV será calculado com a aplicação do algoritmo módulo 11 (base 2,9) da Chave de Acesso. (vide item 5 do Manual de Integração) |  |  |

Página 112 de 232


<!-- página 113 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 28 | B24 |  |  | tpAmb |  |  | Identificação do Ambiente |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 1-Produção/ 2-Homologação |  |  |
| 29 | B25 |  |  | finNFe |  |  | Finalidade de emissão da NF- e |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 1- NF-e normal/ 2-NF-e complementar / 3 – NF-e de ajuste |  |  |
| 29a | B26 |  |  | procEmi |  |  | Processo de emissão da NF-e |  |  | E |  |  | B01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Identificador do processo de emissão da NF-e: 0 - emissão de NF-e com aplicativo do contribuinte; 1 - emissão de NF-e avulsa pelo Fisco; 2 - emissão de NF-e avulsa, pelo contribuinte com seu certificado digital, através do site do Fisco; 3- emissão NF-e pelo contribuinte com aplicativo fornecido pelo Fisco. |  |  |
| 29b | B27 |  |  | verProc |  |  | Versão do Processo de emissão da NF-e |  |  | E |  |  | B01 |  |  | C |  |  | 1-1 |  |  | 1-20 |  |  |  |  |  | Identificador da versão do processo de emissão (informar a versão do aplicativo emissor de NF-e). |  |  |
| 29c | B28 |  |  | dhCont |  |  | Data e Hora da entrada em contingência |  |  | E |  |  | B01 |  |  | D |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar a data e hora de entrada em contingência no formato AAAA-MM- DDTHH:MM:SS (v.2.0). |  |  |
| 29d | B29 |  |  | xJust |  |  | Justificativa da entrada em contingência |  |  | E |  |  | B01 |  |  | C |  |  | 0-1 |  |  | 256 |  |  |  |  |  | Informar a Justificativa da entrada em (v.2.0) |  |  |
| C - Identificação do Emitente da Nota Fiscal eletrônica |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 30 |  | C01 |  |  | emit |  |  | Grupo de identificação do |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | emitente da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 31 | C02 |  |  | CNPJ |  |  | CNPJ do emitente |  |  | CE |  |  | C01 |  |  | C |  |  | 1-1 |  |  | 14 |  |  |  |  |  | Informar o CNPJ do emitente. Em se tratando de emissão de NF-e avulsa pelo Fisco, as informações do remetente serão informadas neste grupo. O |  |  |
| 31a | C02a |  |  | CPF |  |  | CPF do remetente |  |  | CE |  |  | C01 |  |  | C |  |  | 1-1 |  |  | 11 |  |  |  |  |  |  |  |  |

Página 113 de 232


<!-- página 114 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | CNPJ ou CPF deverão ser informados com os zeros não significativos. |  |  |
| 32 | C03 |  |  | xNome |  |  | Razão Social ou Nome do emitente |  |  | E |  |  | C01 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  |  |  |  |
| 33 | C04 |  |  | xFant |  |  | Nome fantasia |  |  | E |  |  | C01 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 34 | C05 |  |  | enderEmit |  |  |  | Grupo do Endereço do |  | G |  |  | C01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | emitente |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 35 | C06 |  |  | xLgr |  |  | Logradouro |  |  | E |  |  | C05 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  |  |  |  |
| 36 | C07 |  |  | nro |  |  | Número |  |  | E |  |  | C05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 37 | C08 |  |  | xCpl |  |  | Complemento |  |  | E |  |  | C05 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 38 | C09 |  |  | xBairro |  |  | Bairro |  |  | E |  |  | C05 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  |  |  |  |
| 39 | C10 |  |  | cMun |  |  | Código do município |  |  | E |  |  | C05 |  |  | N |  |  | 1-1 |  |  | 7 |  |  |  |  |  | Utilizar a Tabela do IBGE (Anexo VII - Tabela de UF, Município e País). |  |  |
| 40 | C11 |  |  | xMun |  |  | Nome do município |  |  | E |  |  | C05 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  |  |  |  |
| 41 | C12 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | C05 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| 42 | C13 |  |  | CEP |  |  | Código do CEP |  |  | E |  |  | C05 |  |  | N |  |  | 0-1 |  |  | 8 |  |  |  |  |  | Informar os zeros não significativos. |  |  |
| 43 | C14 |  |  | cPais |  |  | Código do País |  |  | E |  |  | C05 |  |  | N |  |  | 0-1 |  |  | 4 |  |  |  |  |  | 1058 - Brasil |  |  |
| 44 | C15 |  |  | xPais |  |  | Nome do País |  |  | E |  |  | C05 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  | Brasil ou BRASIL |  |  |
| 45 | C16 |  |  | fone |  |  | Telefone |  |  | E |  |  | C05 |  |  | N |  |  | 0-1 |  |  | 6-14 |  |  |  |  |  | Preencher com o Código DDD + número do telefone. Nas operações com exterior é permitido informar o código do país + código da localidade + número do telefone (v.2.0) |  |  |
| 46 | C17 |  |  | IE |  |  | IE |  |  | E |  |  | C01 |  |  | C |  |  | 1-1 |  |  | 0-14 |  |  |  |  |  | Campo de informação obrigatória nos casos de emissão própria (procEmi = 0, 2 |  |  |

<!-- figura 4605c52822ab -->

> **[Figura, página 114, descrita em texto a partir da imagem]**
>
> Diagrama: escolha entre CNPJ e CPF
>
> Um destes:
> - `nfe:CNPJ`: Número do CNPJ
> - `nfe:CPF`: Número do CPF

Página 114 de 232


<!-- página 115 -->

| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ou 3). A IE deve ser informada apenas com algarismos para destinatários contribuintes do ICMS, sem caracteres de formatação (ponto, barra, hífen, etc.); O literal “ISENTO” deve ser informado apenas para contribuintes do ICMS que são isentos de inscrição no cadastro de contribuintes do ICMS e estejam emitindo NF-e avulsa; |  |  |
| 47 |  |  | C18 |  |  | IEST |  |  | IE do Substituto Tributário |  |  | E |  |  | C01 |  |  | C |  |  | 0-1 |  |  | 2-14 |  |  |  |  |  | Informar a IE do ST da UF de destino da mercadoria, quando houver a retenção do ICMS ST para a UF de destino. |  |  |
| 48 |  |  | C19 |  |  | IM |  |  | Inscrição Municipal |  |  | E |  |  | C01 |  |  | C |  |  | 0-1 |  |  | 1-15 |  |  |  |  |  | Este campo deve ser informado, quando ocorrer a emissão de NF-e conjugada, com prestação de serviços sujeitos ao ISSQN e fornecimento de peças sujeitos ao ICMS. |  |  |
| 49 |  |  | C20 |  |  | CNAE |  |  | CNAE fiscal |  |  | E |  |  | C01 |  |  | C |  |  | 0-1 |  |  | 7 |  |  |  |  |  | Este campo deve ser informado quando o campo IM (C19) for informado. |  |  |
| 49a |  |  | C21 |  |  | CRT |  |  | Código de Regime Tributário |  |  | E |  |  | C01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Este campo será obrigatoriamente preenchido com: 1 – Simples Nacional; 2 – Simples Nacional – excesso de sublimite de receita bruta; 3 – Regime Normal. (v2.0). |  |  |
| D - Identificação do Fisco Emitente da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | # |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | 50 |  |  | D01 |  |  | avulsa |  |  |  |  |  |  |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informações do fisco emitente, |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | grupo de uso exclusivo do fisco. |  |

Página 115 de 232


<!-- página 116 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 51 | D02 |  |  | CNPJ |  |  | CNPJ do órgão emitente |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 14 |  |  |  |  |  | Informar os zeros não significativos. |  |  |
| 52 | D03 |  |  | xOrgao |  |  | Órgão emitente |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 53 | D04 |  |  | matr |  |  | Matrícula do agente |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 54 | D05 |  |  | xAgente |  |  | Nome do agente |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 55 | D06 |  |  | fone |  |  | Telefone |  |  | E |  |  | D01 |  |  | N |  |  | 1-1 |  |  | 6-14 |  |  |  |  |  | Preencher com Código DDD + número do telefone (v.2.0) |  |  |
| 56 | D07 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| 57 | D08 |  |  | nDAR |  |  | Número do Documento de Arrecadação de Receita |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 58 | D09 |  |  | dEmi |  |  | Data de emissão do Documento de Arrecadação |  |  | E |  |  | D01 |  |  | D |  |  | 1-1 |  |  | - |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| 59 | D10 |  |  | vDAR |  |  | Valor Total constante no Documento de arrecadação de Receita |  |  | E |  |  | D01 |  |  | N |  |  | 1-1 |  |  | 1-15 |  |  | 2 |  |  |  |  |  |
| 60 | D11 |  |  | repEmi |  |  | Repartição Fiscal emitente |  |  | E |  |  | D01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 61 | D12 |  |  | dPag |  |  | Data de pagamento do Documento de Arrecadação |  |  | E |  |  | D01 |  |  | D |  |  | 0-1 |  |  | - |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| E - Identificação do Destinatário da Nota Fiscal eletrônica |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 62 |  | E01 |  |  | dest |  |  | Grupo de identificação do |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | Destinatário da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 63 | E02 |  |  | CNPJ |  |  | CNPJ do destinatário |  |  | CE |  |  | E01 |  |  | C |  |  | 1-1 |  |  | 0 ou14 |  |  |  |  |  | Informar o CNPJ ou o CPF do destinatário, preenchendo os zeros não significativos. Não informar o conteúdo da TAG se a operação for realizada com o exterior. |  |  |
| 64 | E03 |  |  | CPF |  |  | CPF do destinatário |  |  | CE |  |  | E01 |  |  | C |  |  | 1-1 |  |  | 11 |  |  |  |  |  |  |  |  |
| 65 | E04 |  |  | xNome |  |  | Razão Social ou nome do destinatário |  |  | E |  |  | E01 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  |  |  |  |

<!-- figura 4605c52822ab -->

> **[Figura, página 116, descrita em texto a partir da imagem]**
>
> Diagrama: escolha entre CNPJ e CPF
>
> Um destes:
> - `nfe:CNPJ`: Número do CNPJ
> - `nfe:CPF`: Número do CPF

Página 116 de 232


<!-- página 117 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 66 |  | E05 |  |  | enderDest |  |  | Grupo de endereço do |  |  | G |  |  | E01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | Destinatário da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 67 | E06 |  |  | xLgr |  |  | Logradouro |  |  | E |  |  | E05 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  |  |  |  |
| 68 | E07 |  |  | nro |  |  | Número |  |  | E |  |  | E05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 69 | E08 |  |  | xCpl |  |  | Complemento |  |  | E |  |  | E05 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 70 | E09 |  |  | xBairro |  |  | Bairro |  |  | E |  |  | E05 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 71 | E10 |  |  | cMun |  |  | Código do município |  |  | E |  |  | E05 |  |  | N |  |  | 1-1 |  |  | 7 |  |  |  |  |  | Utilizar a Tabela do IBGE (Anexo VII - Tabela de UF, Município e País). Informar ‘9999999 ‘para operações com o exterior. |  |  |
| 72 | E11 |  |  | xMun |  |  | Nome do município |  |  | E |  |  | E05 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  | Informar ‘EXTERIOR ‘para operações com o exterior. |  |  |
| 73 | E12 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | E05 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Informar ‘EX’ para operações com o exterior. |  |  |
| 74 | E13 |  |  | CEP |  |  | Código do CEP |  |  | E |  |  | E05 |  |  | N |  |  | 0-1 |  |  | 8 |  |  |  |  |  | Informar os zeros não significativos. |  |  |
| 75 | E14 |  |  | cPais |  |  | Código do País |  |  | E |  |  | E05 |  |  | N |  |  | 0-1 |  |  | 2-4 |  |  |  |  |  | Utilizar a Tabela do BACEN (Anexo VII - Tabela de UF, Município e País). |  |  |
| 76 | E15 |  |  | xPais |  |  | Nome do País |  |  | E |  |  | E05 |  |  | C |  |  | 0-1 |  |  | 2-60 |  |  |  |  |  |  |  |  |
| 77 | E16 |  |  | fone |  |  | Telefone |  |  | E |  |  | E05 |  |  | N |  |  | 0-1 |  |  | 6-14 |  |  |  |  |  | Preencher com o Código DDD + número do telefone. Nas operações com exterior é permitido informar o código do país + código da localidade + número do telefone (v.2.0) |  |  |
| 78 | E17 |  |  | IE |  |  | IE |  |  | E |  |  | E01 |  |  | C |  |  | 1-1 |  |  | 0,2- 14 |  |  |  |  |  | Informar a IE quando o destinatário for contribuinte do ICMS. Informar ISENTO quando o destinatário for contribuinte do ICMS, mas não estiver obrigado à inscrição no cadastro de contribuintes do ICMS. Não informar o conteúdo da |  |  |

Página 117 de 232


<!-- página 118 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | TAG se o destinatário não for contribuinte do ICMS. Esta tag aceita apenas: . ausência de conteúdo (&lt;IE&gt;&lt;/IE&gt; ou &lt;IE/&gt;) para destinatários não contribuintes do ICMS; . algarismos para destinatários contribuintes do ICMS, sem caracteres de formatação (ponto, barra, hífen, etc.); . literal “ISENTO” para destinatários contribuintes do ICMS que são isentos de inscrição no cadastro de contribuintes do ICMS; |  |  |
| 79 | E18 |  |  | ISUF |  |  | Inscrição na SUFRAMA |  |  | E |  |  | E01 |  |  | C |  |  | 0-1 |  |  | 8-9 |  |  |  |  |  | Obrigatório, nas operações que se beneficiam de incentivos fiscais existentes nas áreas sob controle da SUFRAMA. A omissão da Inscrição SUFRAMA impede o processamento da operação pelo Sistema de Mercadoria Nacional da SUFRAMA e a liberação da Declaração de Ingresso, prejudicando a comprovação do ingresso/internamento da mercadoria nas áreas sob controle da SUFRAMA. (v2.0) |  |  |
| 79a | E19 |  |  | email |  |  | email |  |  | E |  |  | E01 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  | Informar o e-mail do destinatário. O campo pode ser utilizado para informar o e-mail de recepção da NF-e indicada pelo destinatário (v2.0) |  |  |

Página 118 de 232


<!-- página 119 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F - Identificação do Local de Retirada |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 80 |  | F01 |  |  | retirada |  |  | Grupo de identificação do |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas quando for |  |
|  |  |  |  |  |  |  |  | Local de retirada |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | diferente do endereço do |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | remetente. |  |
| 81 | F02 |  |  | CNPJ |  |  | CNPJ |  |  | CE |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 0 ou 14 |  |  |  |  |  | Informar o CNPJ ou o CPF, preenchendo os zeros não significativos. (v2.0) |  |  |
| 81a | F02a |  |  | CPF |  |  | CPF |  |  | CE |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 11 |  |  |  |  |  |  |  |  |
| 82 | F03 |  |  | xLgr |  |  | Logradouro |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  |  |  |  |
| 83 | F04 |  |  | nro |  |  | Número |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 84 | F05 |  |  | xCpl |  |  | Complemento |  |  | E |  |  | F01 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 85 | F06 |  |  | xBairro |  |  | Bairro |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 86 | F07 |  |  | cMun |  |  | Código do município |  |  | E |  |  | F01 |  |  | N |  |  | 1-1 |  |  | 7 |  |  |  |  |  | Utilizar a Tabela do IBGE (Anexo VII - Tabela de UF, Município e País). Informar ‘9999999 ‘para operações com o exterior. |  |  |
| 87 | F08 |  |  | xMun |  |  | Nome do município |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  | Informar ‘EXTERIOR ‘para operações com o exterior. |  |  |
| 88 | F09 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | F01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Informar ‘EX’ para operações com o exterior. |  |  |
| G - Identificação do Local de Entrega |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 89 |  | G01 |  |  | entrega |  |  | Grupo de identificação do |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas quando for |  |
|  |  |  |  |  |  |  |  | Local de entrega |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | diferente do endereço do |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | destinatário. |  |
| 90 | G02 |  |  | CNPJ |  |  | CNPJ |  |  | CE |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 0 ou 14 |  |  |  |  |  | Informar o CNPJ ou o CPF, preenchendo os zeros não significativos. (v2.0) |  |  |

<!-- figura 4605c52822ab -->

> **[Figura, página 119, descrita em texto a partir da imagem]**
>
> Diagrama: escolha entre CNPJ e CPF
>
> Um destes:
> - `nfe:CNPJ`: Número do CNPJ
> - `nfe:CPF`: Número do CPF

Página 119 de 232


<!-- página 120 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 90a | G02a |  |  | CPF |  |  | CPF |  |  | CE |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 11 |  |  |  |  |  |  |  |  |
| 91 | G03 |  |  | xLgr |  |  | Logradouro |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  |  |  |  |
| 92 | G04 |  |  | nro |  |  | Número |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 93 | G05 |  |  | xCpl |  |  | Complemento |  |  | E |  |  | G01 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 94 | G06 |  |  | xBairro |  |  | Bairro |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 95 | G07 |  |  | cMun |  |  | Código do município |  |  | E |  |  | G01 |  |  | N |  |  | 1-1 |  |  | 7 |  |  |  |  |  | Utilizar a Tabela do IBGE (Anexo VII - Tabela de UF, Município e País). Informar ‘9999999 ‘para operações com o exterior. |  |  |
| 96 | G08 |  |  | xMun |  |  | Nome do município |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 2-60 |  |  |  |  |  | Informar ‘EXTERIOR ‘para operações com o exterior. |  |  |
| 97 | G09 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | G01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Informar ‘EX’ para operações com o exterior. |  |  |
| H - Detalhamento de Produtos e Serviços da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 98 |  | H01 |  |  | det |  |  | Grupo do detalhamento de |  |  | G |  |  | A01 |  |  |  |  |  | 1-990 |  |  |  |  |  |  |  |  | Múltiplas ocorrências (máximo = |  |
|  |  |  |  |  |  |  |  | Produtos e Serviços da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 990) |  |
| 99 | H02 |  |  | nItem |  |  | Número do item |  |  | A |  |  | H01 |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  | Número do item (1-990) |  |  |
| I - Produtos e Serviços da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 100 |  | I01 |  |  | prod |  |  | TAG de grupo do |  |  | G |  |  | H01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | detalhamento de Produtos e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | Serviços da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 101 | I02 |  |  | cProd |  |  | Código do produto ou serviço |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Preencher com CFOP, caso se trate de itens não relacionados com mercadorias/produtos e que o contribuinte não possua codificação própria. Formato ”CFOP9999” |  |  |
| 102 | I03 |  |  | cEAN |  |  | GTIN (Global Trade Item |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 0,8,1 |  |  |  |  |  | Preencher com o código GTIN- |  |  |

<!-- figura 4605c52822ab -->

> **[Figura, página 120, descrita em texto a partir da imagem]**
>
> Diagrama: escolha entre CNPJ e CPF
>
> Um destes:
> - `nfe:CNPJ`: Número do CNPJ
> - `nfe:CPF`: Número do CPF

Página 120 de 232


<!-- página 121 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  | Number) do produto, antigo código EAN ou código de barras |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2,13, 14 |  |  |  |  |  | 8, GTIN-12, GTIN-13 ou GTIN- 14 (antigos códigos EAN, UPC e DUN-14), não informar o conteúdo da TAG em caso de o produto não possuir este código. |  |  |
| 103 | I04 |  |  | xProd |  |  | Descrição do produto ou serviço |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 1-120 |  |  |  |  |  |  |  |  |
| 104 | I05 |  |  | NCM |  |  | Código NCM com 8 dígitos ou 2 dígitos (gênero) |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 2, 8 |  |  |  |  |  | Código NCM (8 posições), informar o gênero (posição do capítulo do NCM) quando a operação não for de comércio exterior (importação/ exportação) ou o produto não seja tributado pelo IPI. Em caso de serviço informar o código 99 (v2.0) |  |  |
| 105 | I06 |  |  | EXTIPI |  |  | EX_TIPI |  |  | E |  |  | I01 |  |  | C |  |  | 0-1 |  |  | 2-3 |  |  |  |  |  | Preencher de acordo com o código EX da TIPI. Em caso de serviço, não incluir a TAG. |  |  |
| 107 | I08 |  |  | CFOP |  |  | Código Fiscal de Operações e Prestações |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 4 |  |  |  |  |  | Utilizar Tabela de CFOP. |  |  |
| 108 | I09 |  |  | uCom |  |  | Unidade Comercial |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 1-6 |  |  |  |  |  | Informar a unidade de comercialização do produto. |  |  |
| 109 | I10 |  |  | qCom |  |  | Quantidade Comercial |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 0-4 |  |  | Informar a quantidade de comercialização do produto (v2.0). |  |  |
| 109a | I10a |  |  | vUnCom |  |  | Valor Unitário de Comercialização |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 21 |  |  | 0-10 |  |  | Informar o valor unitário de comercialização do produto, campo meramente informativo, o contribuinte pode utilizar a precisão desejada (0-10 decimais). Para efeitos de cálculo, o valor unitário será obtido pela divisão do valor do produto pela quantidade comercial. (v2.0) |  |  |
| 110 | I11 |  |  | vProd |  |  | Valor Total Bruto dos Produtos |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |

Página 121 de 232


<!-- página 122 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  | ou Serviços |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 111 | I12 |  |  | cEANTrib |  |  | GTIN (Global Trade Item Number) da unidade tributável, antigo código EAN ou código de barras |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 0,8,1 2,13, 14 |  |  |  |  |  | Preencher com o código GTIN- 8, GTIN-12, GTIN-13 ou GTIN- 14 (antigos códigos EAN, UPC e DUN-14) da unidade tributável do produto, não informar o conteúdo da TAG em caso de o produto não possuir este código. |  |  |
| 112 | I13 |  |  | uTrib |  |  | Unidade Tributável |  |  | E |  |  | I01 |  |  | C |  |  | 1-1 |  |  | 1-6 |  |  |  |  |  |  |  |  |
| 113 | I14 |  |  | qTrib |  |  | Quantidade Tributável |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 0-4 |  |  | Informar a quantidade de tributação do produto (v2.0). |  |  |
| 113a | I14a |  |  | vUnTrib |  |  | Valor Unitário de tributação |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 21 |  |  | 0-10 |  |  | Informar o valor unitário de tributação do produto, campo meramente informativo, o contribuinte pode utilizar a precisão desejada (0-10 decimais). Para efeitos de cálculo, o valor unitário será obtido pela divisão do valor do produto pela quantidade tributável. |  |  |
| 114 | I15 |  |  | vFrete |  |  | Valor Total do Frete |  |  | E |  |  | I01 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 115 | I16 |  |  | vSeg |  |  | Valor Total do Seguro |  |  | E |  |  | I01 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 116 | I17 |  |  | vDesc |  |  | Valor do Desconto |  |  | E |  |  | I01 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 116a | I17a |  |  | vOutro |  |  | Outras despesas acessórias |  |  | E |  |  | I01 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  | (v2.0) |  |  |
| 116b | I17b |  |  | indTot |  |  | Indica se valor do Item (vProd) entra no valor total da NF-e (vProd) |  |  | E |  |  | I01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  | 0 |  |  | Este campo deverá ser preenchido com: 0 – o valor do item (vProd) não compõe o valor total da NF-e (vProd) 1 – o valor do item (vProd) compõe o valor total da NF-e (vProd) (v2.0) |  |  |
| 117 | I18 |  |  | DI |  |  |  | Tag da Declaração de |  | G |  |  | I01 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  | Informar dados da importação |  |  |
|  |  |  |  |  |  |  |  | Importação |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 118 | I19 |  |  | nDI |  |  | Número do Documento de |  |  | E |  |  | I18 |  |  | C |  |  | 1-1 |  |  | 1-10 |  |  |  |  |  |  |  |  |

Página 122 de 232


<!-- página 123 -->

| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  | Importação DI/DSI/DA |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 119 |  |  | I20 |  |  | dDI |  |  | Data de Registro da DI/DSI/DA |  |  | E |  |  | I18 |  |  | D |  |  | 1-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| 120 |  |  | I21 |  |  | xLocDesemb |  |  | Local de desembaraço |  |  | E |  |  | I18 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 121 |  |  | I22 |  |  | UFDesemb |  |  | Sigla da UF onde ocorreu o Desembaraço Aduaneiro |  |  | E |  |  | I18 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| 122 |  |  | I23 |  |  | dDesemb |  |  | Data do Desembaraço Aduaneiro |  |  | E |  |  | I18 |  |  | D |  |  | 1-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| 123 |  |  | I24 |  |  | cExportador |  |  | Código do exportador |  |  | E |  |  | I18 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Código do exportador, usado nos sistemas internos de informação do emitente da NF-e |  |  |
|  | 124 |  |  | I25 |  |  | adi |  |  | Adições |  |  | G |  |  | I18 |  |  |  |  |  | 1-N |  |  |  |  |  |  |  |  |  |  |
| 125 |  |  | I26 |  |  | nAdicao |  |  | Numero da adição |  |  | E |  |  | I25 |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  |  |  |  |
| 126 |  |  | I27 |  |  | nSeqAdic |  |  | Numero seqüencial do item dentro da adição |  |  | E |  |  | I25 |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  |  |  |  |
| 127 |  |  | I28 |  |  | cFabricante |  |  | Código do fabricante estrangeiro |  |  | E |  |  | I25 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Código do fabricante estrangeiro, usado nos sistemas internos de informação do emitente da NF-e |  |  |
| 128 |  |  | I29 |  |  | vDescDI |  |  | Valor do desconto do item da DI – adição |  |  | E |  |  | I25 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 128a |  |  | I30 |  |  | xPed |  |  | Número do Pedido de Compra |  |  | E |  |  | I01 |  |  | C |  |  | 0-1 |  |  | 1-15 |  |  |  |  |  | Informação de interesse do emissor para controle do B2B. (v2.0) |  |  |
| 128b |  |  | I31 |  |  | nItemPed |  |  | Item do Pedido de Compra |  |  | E |  |  | I01 |  |  | N |  |  | 0-1 |  |  | 6 |  |  |  |  |  |  |  |  |
| J - Detalhamento Específico de Veículos novos |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 129 |  |  |  | J01 |  |  | veicProd |  |  | Grupo do detalhamento de |  |  | C |  |  | I01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas quando se |  |
|  |  |  |  |  |  |  |  |  |  | Veículos novos |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | tratar de veículos novos |  |
| 130 |  |  | J02 |  |  | tpOp |  |  | Tipo da operação |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 1 – Venda concessionária, 2 – Faturamento direto para consumidor final 3 – Venda direta para grandes consumidores (frotista, governo, ...) 0 – Outros |  |  |
| 131 |  |  | J03 |  |  | chassi |  |  | Chassi do veículo |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 17 |  |  |  |  |  | VIN (código-identificação- |  |  |

Página 123 de 232


<!-- página 124 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | veículo) |  |  |
| 132 | J04 |  |  | cCor |  |  | Cor |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 4 |  |  |  |  |  | Código de cada montadora |  |  |
| 133 | J05 |  |  | xCor |  |  | Descrição da Cor |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 1-40 |  |  |  |  |  |  |  |  |
| 134 | J06 |  |  | pot |  |  | Potência Motor (CV) |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 4 |  |  |  |  |  | Potência máxima do motor do veículo em cavalo vapor (CV). (potência-veículo) |  |  |
| 135 | J07 |  |  | cilin |  |  | Cilindradas |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 4 |  |  |  |  |  | Capacidade voluntária do motor expressa em centímetros cúbicos (CC). (cilindradas) (v2.0) |  |  |
| 136 | J08 |  |  | pesoL |  |  | Peso Líquido |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 9 |  |  |  |  |  | Em toneladas - 4 casas decimais |  |  |
| 137 | J09 |  |  | pesoB |  |  | Peso Bruto |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 9 |  |  |  |  |  | Peso Bruto Total - em tonelada - 4 casas decimais |  |  |
| 138 | J10 |  |  | nSerie |  |  | Serial (série) |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 9 |  |  |  |  |  |  |  |  |
| 139 | J11 |  |  | tpComb |  |  | Tipo de combustível |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Utilizar Tabela RENAVAM (v2.0) 01-Álcool 02-Gasolina 03-Diesel (...) 16-Álcool/Gasolina 17-Gasolina/Álcool/GNV 18-Gasolina/Elétrico |  |  |
| 140 | J12 |  |  | nMotor |  |  | Número de Motor |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 21 |  |  |  |  |  |  |  |  |
| 141 | J13 |  |  | CMT |  |  | Capacidade Máxima de Tração |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 9 |  |  |  |  |  | CMT-Capacidade Máxima de Tração - em Toneladas 4 casas decimais (v2.0) |  |  |
| 142 | J14 |  |  | dist |  |  | Distância entre eixos |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 4 |  |  |  |  |  | em metros - 4 casas decimais |  |  |
| 144 | J16 |  |  | anoMod |  |  | Ano Modelo de Fabricação |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 4 |  |  |  |  |  |  |  |  |
| 145 | J17 |  |  | anoFab |  |  | Ano de Fabricação |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 4 |  |  |  |  |  |  |  |  |
| 146 | J18 |  |  | tpPint |  |  | Tipo de Pintura |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 1 |  |  |  |  |  |  |  |  |
| 147 | I19 |  |  | tpVeic |  |  | Tipo de Veículo |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Utilizar Tabela RENAVAM 06-AUTOMÓVEL 14-CAMINHÃO 13-CAMINHONETA 24-CARGA / CAM |  |  |

Página 124 de 232


<!-- página 125 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 02-CICLOMOTO 22-ESP / ÔNIBUS 07-MICROÔNIBUS 23-MISTO / CAM 04-MOTOCICLO 03-MOTONETA 08-ÔNIBUS 10-REBOQUE 05-TRICICLO 17-C. TRATOR *Lista exemplificativa. |  |  |
| 148 | J20 |  |  | espVeic |  |  | Espécie de Veículo |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Utilizar Tabela RENAVAM 1-PASSAGEIRO 2-CARGA 3-MISTO 4-CORRIDA 5-TRAÇÃO 6-ESPECIAL |  |  |
| 149 | J21 |  |  | VIN |  |  | Condição do VIN |  |  | E |  |  | J01 |  |  | C |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Informa-se o veículo tem VIN (chassi) remarcado. R-Remarcado N-Normal |  |  |
| 150 | J22 |  |  | condVeic |  |  | Condição do Veículo |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 1-Acabado; 2-Inacabado; 3-Semi-acabado |  |  |
| 151 | J23 |  |  | cMod |  |  | Código Marca Modelo |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 6 |  |  |  |  |  | Utilizar Tabela RENAVAM |  |  |
| 151a | J24 |  |  | cCorDENATRAN |  |  | Código da Cor |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Segundo as regras de pré- cadastro do DENATRAN (v2.0) 01-AMARELO 02-AZUL 03-BEGE 04-BRANCA 05-CINZA 06-DOURADA 07-GRENA 08-LARANJA 09-MARROM |  |  |

Página 125 de 232


<!-- página 126 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 10-PRATA 11-PRETA 12-ROSA 13-ROXA 14-VERDE 15-VERMELHA 16-FANTASIA |  |  |
| 151b | J25 |  |  | lota |  |  | Capacidade máxima de lotação |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 1-3 |  |  |  |  |  | Quantidade máxima permitida de passageiros sentados, inclusive motorista. (v2.0) |  |  |
| 151c | J26 |  |  | tpRest |  |  | Restrição |  |  | E |  |  | J01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Não há; 1 - Alienação Fiduciária; 2 - Arrendamento Mercantil; 3 - Reserva de Domínio; 4 - Penhor de Veículos; 9 - outras. (v2.0) |  |  |
| K - Detalhamento Específico de Medicamento e de matérias-primas farmacêuticas |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 152 |  | K01 |  |  | med |  |  | Grupo do detalhamento de |  |  | C |  |  | I01 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  | Informar apenas quando se |  |
|  |  |  |  |  |  |  |  | Medicamentos e de matérias- |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | tratar de medicamentos ou de |  |
|  |  |  |  |  |  |  |  | primas farmacêuticas |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | matérias-primas farmacêuticas, |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | permite múltiplas ocorrências |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | (ilimitado) |  |
| 153 | K02 |  |  | nLote |  |  | Número do Lote de medicamentos ou de matérias- primas farmacêuticas |  |  | E |  |  | K01 |  |  | C |  |  | 1-1 |  |  | 1-20 |  |  |  |  |  |  |  |  |
| 154 | K03 |  |  | qLote |  |  | Quantidade de produto no Lote de medicamentos ou de matérias-primas farmacêuticas |  |  | E |  |  | K01 |  |  | N |  |  | 1-1 |  |  | 11 |  |  | 3 |  |  |  |  |  |
| 155 | K04 |  |  | dFab |  |  | Data de fabricação |  |  | E |  |  | K01 |  |  | D |  |  | 1-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| 156 | K05 |  |  | dVal |  |  | Data de validade |  |  | E |  |  | K01 |  |  | D |  |  | 1-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| 157 | K06 |  |  | vPMC |  |  | Preço máximo consumidor |  |  | E |  |  | K01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| L - Detalhamento Específico de Armamentos |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 158 |  | L01 |  |  | arma |  |  | Grupo do detalhamento de |  |  | C |  |  | I01 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  | Informar apenas quando se |  |
|  |  |  |  |  |  |  |  | Armamento |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | tratar de armamento, permite |  |

Página 126 de 232


<!-- página 127 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | múltiplas ocorrências (ilimitado) |  |
| 159 | L02 |  |  | tpArma |  |  | Indicador do tipo de arma de fogo |  |  | E |  |  | L01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Uso permitido; 1 - Uso restrito; |  |  |
| 160 | L03 |  |  | nSerie |  |  | Número de série da arma |  |  | E |  |  | L01 |  |  | N |  |  | 1-1 |  |  | 1-9 |  |  |  |  |  |  |  |  |
| 161 | L04 |  |  | nCano |  |  | Número de série do cano |  |  | E |  |  | L01 |  |  | N |  |  | 1-1 |  |  | 1-9 |  |  |  |  |  |  |  |  |
| 162 | L05 |  |  | descr |  |  | Descrição completa da arma, compreendendo: calibre, marca, capacidade, tipo de funcionamento, comprimento e demais elementos que permitam a sua perfeita identificação. |  |  | E |  |  | L01 |  |  | C |  |  | 1-1 |  |  | 1-256 |  |  |  |  |  |  |  |  |
| L1 - Detalhamento Específico de Combustíveis |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 162a |  | L101 |  |  | comb |  |  | Grupo de informações |  |  | G |  |  | I01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas para operações |  |
|  |  |  |  |  |  |  |  | específicas para combustíveis |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | com combustíveis líquidos e |  |
|  |  |  |  |  |  |  |  | líquidos e lubrificantes |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | lubrificantes. |  |
| 162b | L102 |  |  | cProdANP |  |  | Código de produto da ANP |  |  | CE |  |  | L101 |  |  | N |  |  | 1-1 |  |  | 9 |  |  |  |  |  | Utilizar a codificação de produtos do Sistema de Informações de Movimentação de produtos - SIMP (http://www.anp.gov.br/simp/ind ex.htm). Informar 999999999 se o produto não possuir código de produto ANP. |  |  |
| 162 c | L103 |  |  | CODIF |  |  | Código de autorização / registro do CODIF |  |  | E |  |  | L101 |  |  | N |  |  | 0-1 |  |  | 0-21 |  |  |  |  |  | Informar apenas quando a UF utilizar o CODIF (Sistema de Controle do Diferimento do Imposto nas Operações com AEAC - Álcool Etílico Anidro Combustível). |  |  |
| 162d | L104 |  |  | qTemp |  |  | Quantidade de combustível faturada à temperatura ambiente. |  |  | E |  |  | L101 |  |  | N |  |  | 0-1 |  |  | 16 |  |  | 4 |  |  | Informar quando a quantidade faturada informada no campo qCom (I10) tiver sido ajustada para uma temperatura diferente da ambiente. |  |  |

Página 127 de 232


<!-- página 128 -->

| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 162e |  |  | L120 |  |  | UFCons |  |  | Sigla da UF de consumo |  |  | E |  |  | L101 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Informar a UF de consumo |  |  |
|  | 162f |  |  | L105 |  |  | CIDE |  |  | Grupo da CIDE |  |  | G |  |  | L101 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Grupo de informações da CIDE |  |
| 162g |  |  | L106 |  |  | qBCprod |  |  | BC da CIDE |  |  | E |  |  | L105 |  |  | N |  |  | 1-1 |  |  | 16 |  |  | 4 |  |  | Informar a BC da CIDE em quantidade |  |  |
| 162h |  |  | L107 |  |  | vAliqProd |  |  | Valor da alíquota da CIDE |  |  | E |  |  | L105 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  | Informar o valor da alíquota em reais da CIDE |  |  |
| 162i |  |  | L108 |  |  | vCIDE |  |  | Valor da CIDE |  |  | E |  |  | L105 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar o valor da CIDE |  |  |
| M - Tributos incidentes no Produto ou Serviço |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 163 |  |  |  | M01 |  |  | imposto |  |  | Grupo de Tributos incidentes |  |  | G |  |  | H01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | O grupo ISSQN é mutuamente |  |
|  |  |  |  |  |  |  |  |  |  | no Produto ou Serviço |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | exclusivo com os grupos ICMS, |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | IPI e II, isto é se ISSQN for |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | informado os grupos ICMS, IPI e |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | II não serão informados e vice- |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | versa (v2.0). |  |
| N - ICMS Normal e ST |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 164 |  |  |  | N01 |  |  | ICMS |  |  | Grupo do ICMS da Operação |  |  | CG |  |  | M01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | Informar apenas um dos grupos |  |
|  |  |  |  |  |  |  |  |  |  | própria e ST |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | N02, N03, N04, N05, N06, N07, |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | N08, N09, N10, N10a, N10b ou |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | N10c com base no conteúdo |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | informado na TAG Tributação |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | do ICMS. (v2.0) |  |

<!-- figura 117e06c7cca8 -->

> **[Figura, página 128, descrita em texto a partir da imagem]**
>
> Diagrama: filhos do grupo de impostos do item (caixa com borda vermelha)
>
> Em ordem:
> - um destes:
>   - grupo (em ordem):
>     - `ICMS`: Dados do ICMS Normal e ST
>     - `IPI` (opcional): Dados do IPI
>     - `II` (opcional): Dados do Imposto de Importação
>   - `ISSQN`: ISSQN
> - `PIS`: Dados do PIS
> - `PISST` (opcional): Dados do PIS Substituição Tributária
> - `COFINS`: Dados do COFINS
> - `COFINSST` (opcional): Dados do COFINS da Substituição Tributaria;

Página 128 de 232


<!-- página 129 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 165 | N02 |  |  | ICMS00 |  |  |  | Grupo de Tributação do |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS – 00 – |  |
|  |  |  |  |  |  |  |  | ICMS= 00 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Tributada integralmente |  |
| 166 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N02 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| 167 | N12 |  |  | CST |  |  | Tributação do ICMS = 00 |  |  | E |  |  | N02 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação do ICMS: 00 – Tributada integralmente. |  |  |
| 168 | N13 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | N02 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
| 169 | N15 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | N02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 170 | N16 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | N02 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 171 | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 172 | N03 |  |  | ICMS10 |  |  | Grupo de Tributação do ICMS = 10 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS - 10 - |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Tributada e com cobrança do |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ICMS por substituição tributária |  |
| 173 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N03 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| 174 | N12 |  |  | CST |  |  | Tributação do ICMS = 10 |  |  | E |  |  | N03 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 10 - Tributada e com cobrança do ICMS por substituição tributária |  |  |
| 175 | N13 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | N03 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
| 176 | N15 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | N03 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |

Página 129 de 232


<!-- página 130 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 177 | N16 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | N03 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 178 | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N03 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 179 | N18 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | N03 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |
| 180 | N19 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | N03 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 181 | N20 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | N03 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 182 | N21 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | N03 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 183 | N22 |  |  | pICMSST |  |  | Alíquota do imposto do ICMS ST |  |  | E |  |  | N03 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 184 | N23 |  |  | vICMSST |  |  | Valor do ICMS ST |  |  | E |  |  | N03 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST retido |  |  |
| 185 | N04 |  |  | ICMS20 |  |  |  | Grupo de Tributação do ICMS |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS – 20 - Com |  |
|  |  |  |  |  |  |  |  | = 20 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | redução de base de cálculo |  |
| 186 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N04 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| 187 | N12 |  |  | CST |  |  | Tributação do ICMS = 20 |  |  | E |  |  | N04 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 20 - Com redução de base de cálculo |  |  |
| 188 | N13 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | N04 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
| 189 | N14 |  |  | pRedBC |  |  | Percentual da Redução de BC |  |  | E |  |  | N04 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 190 | N15 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | N04 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 191 | N16 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | N04 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 192 | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N04 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |

Página 130 de 232


<!-- página 131 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 193 |  | N05 |  |  | ICMS30 |  |  | Grupo de Tributação do ICMS |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | Tributação do ICMS – 30 - |  |
|  |  |  |  |  |  |  |  | = 30 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Isenta ou não tributada e com |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | cobrança do ICMS por |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | substituição tributária |  |
| 194 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N05 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| 195 | N12 |  |  | CST |  |  | Tributação do ICMS = 30 |  |  | E |  |  | N05 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 30 - Isenta ou não tributada e com cobrança do ICMS por substituição tributária |  |  |
| 196 | N18 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | N05 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |
| 197 | N19 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | N05 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 198 | N20 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | N05 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 199 | N21 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | N05 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 200 | N22 |  |  | pICMSST |  |  | Alíquota do imposto do ICMS ST |  |  | E |  |  | N05 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 201 | N23 |  |  | vICMSST |  |  | Valor do ICMS ST |  |  | E |  |  | N05 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST retido |  |  |
| 202 | N06 |  |  | ICMS40 |  |  | Grupo de Tributação do ICMS = 40, 41 ou 50 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS – |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 40 - Isenta |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 41 - Não tributada |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 50 - Suspensão |  |
| 203 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N06 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação |  |  |

Página 131 de 232


<!-- página 132 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| 204 | N12 |  |  | CST |  |  | Tributação do ICMS = 40, 41 ou 50 |  |  | E |  |  | N06 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 40 - Isenta 41 - Não tributada 50 - Suspensão |  |  |
| 204.01 | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N07 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  | O valor do ICMS será informado apenas nas operações com veículos beneficiados com a desoneração condicional do ICMS. (v2.0) |  |  |
| 204.02 | N28 |  |  | motDesICMS |  |  | Motivo da desoneração do ICMS |  |  | E |  |  | N07 |  |  | N |  |  | 0-1 |  |  | 1 |  |  |  |  |  | Este campo será preenchido quando o campo anterior estiver preenchido. Informar o motivo da desoneração: 1 – Táxi; 2 – Deficiente Físico; 3 – Produtor Agropecuário; 4 – Frotista/Locadora; 5 – Diplomático/Consular; 6 – Utilitários e Motocicletas da Amazônia Ocidental e Áreas de Livre Comércio (Resolução 714/88 e 790/94 – CONTRAN e suas alterações); 7 – SUFRAMA; 9 – outros. (v2.0) |  |  |
| 205 | N07 |  |  | ICMS51 |  |  | Grupo de Tributação do ICMS = 51 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS – 51 - |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Diferimento |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | A exigência do preenchimento |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | das informações do ICMS |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | diferido fica a critério de cada |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | UF. |  |
| 206 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N07 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; |  |  |

Página 132 de 232


<!-- página 133 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| 207 | N12 |  |  | CST |  |  | Tributação do ICMS = 51 |  |  | E |  |  | N07 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 51 - Diferimento |  |  |
| 208 | N13 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | N07 |  |  | N |  |  | 0-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
| 209 | N14 |  |  | pRedBC |  |  | Percentual da Redução de BC |  |  | E |  |  | N07 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 210 | N15 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | N07 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 211 | N16 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | N07 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 212 | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N07 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 213 | N08 |  |  | ICMS60 |  |  | Grupo de Tributação do ICMS = 60 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS – 60 - ICMS |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | cobrado anteriormente por |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | substituição tributária |  |
| 214 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N08 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| 215 | N12 |  |  | CST |  |  | Tributação do ICMS = 60 |  |  | E |  |  | N08 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 60 - ICMS cobrado anteriormente por substituição tributária |  |  |
| 216 | N26 |  |  | vBCSTRet |  |  | Valor da BC do ICMS ST retido |  |  | E |  |  | N08 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor da BC do ICMS ST cobrado anteriormente por ST (v2.0) |  |  |
| 217 | N27 |  |  | vICMSSTRet |  |  | Valor do ICMS ST retido |  |  | E |  |  | N08 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST cobrado anteriormente por ST (v2.0) |  |  |
| 218 | N09 |  |  | ICMS70 |  |  | Grupo de Tributação do ICMS = 70 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS - 70 - Com |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | redução de base de cálculo e |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | cobrança do ICMS por |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | substituição tributária |  |

Página 133 de 232


<!-- página 134 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 219 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| 220 | N12 |  |  | CST |  |  | Tributação do ICMS = 70 |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 70 - Com redução de base de cálculo e cobrança do ICMS por substituição tributária ICMS por substituição tributária |  |  |
| 221 | N13 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
| 222 | N14 |  |  | pRedBC |  |  | Percentual da Redução de BC |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 223 | N15 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 224 | N16 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 225 | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 226 | N18 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |
| 227 | N19 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | N09 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 228 | N20 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | N09 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 229 | N21 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 230 | N22 |  |  | pICMSST |  |  | Alíquota do imposto do ICMS ST |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 231 | N23 |  |  | vICMSST |  |  | Valor do ICMS ST |  |  | E |  |  | N09 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST retido |  |  |
| 232 | N10 |  |  | ICMS90 |  |  |  | Grupo de Tributação do ICMS |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS - 90 – |  |
|  |  |  |  |  |  |  |  | = 90 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Outros |  |

Página 134 de 232


<!-- página 135 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 233 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |  |  |
| 234 | N12 |  |  | CST |  |  | Tributação do ICMS = 90 |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 90 - Outros |  |  |
| 235 | N13 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. |  |  |
| 236 | N15 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 237 | N14 |  |  | pRedBC |  |  | Percentual da Redução de BC |  |  | E |  |  | N10 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 238 | N16 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 239 | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 240 | N18 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |
| 241 | N19 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 242 | N20 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 243 | N21 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 244 | N22 |  |  | pICMSST |  |  | Alíquota do imposto do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 245 | N23 |  |  | vICMSST |  |  | Valor do ICMS ST |  |  | E |  |  | N10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST retido |  |  |
| 245.01 | N10a |  |  | ICMSPart |  |  | Partilha do ICMS entre a UF de origem e UF de destino ou a UF definida na legislação. |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Operação interestadual para |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | consumidor final com partilha do |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ICMS devido na operação entre |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | a UF de origem e a UF do |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | destinatário ou a UF definida na |  |

Página 135 de 232


<!-- página 136 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | legislação. (Ex. UF da |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | concessionária de entrega do |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | veículos) (v2.0) |  |
| 245.02 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. (v2.0) |  |  |
| 245.03 | N12 |  |  | CST |  |  | Tributação do ICMS |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 10 - Tributada e com cobrança do ICMS por substituição tributária; 90 – Outros. |  |  |
| 245.04 | N13 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. (v2.0) |  |  |
| 245.05 | N15 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.06 | N14 |  |  | pRedBC |  |  | Percentual da Redução de BC |  |  | E |  |  | N10a |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.07 | N16 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.08 | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 245.09 | N18 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); |  |  |
| 245.10 | N19 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | N10a |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.11 | N20 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | N10a |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.12 | N21 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.13 | N22 |  |  | pICMSST |  |  | Alíquota do imposto do ICMS |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |

Página 136 de 232


<!-- página 137 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  | ST |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 245.14 | N23 |  |  | vICMSST |  |  | Valor do ICMS ST |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST(v2.0) |  |  |
| 245.15 | N25 |  |  | pBCOp |  |  | Percentual da BC operação própria |  |  | E |  |  | N10a |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | Percentual para determinação do valor da Base de Cálculo da operação própria. (v2.0) |  |  |
| 245.16 | N24 |  |  | UFST |  |  | UF para qual é devido o ICMS ST |  |  | E |  |  | N10a |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Sigla da UF para qual é devido o ICMS ST da operação. (v2.0) |  |  |
| 245.17 | N10b |  |  | ICMSST |  |  | ICMS ST – repasse de ICMS ST retido anteriormente em operações interestaduais com repasses através do Substituto Tributário |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Grupo de informação do ICMS |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ST devido para a UF de destino, |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | nas operações interestaduais de |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | produtos que tiveram retenção |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | antecipada de ICMS por ST na |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | UF do remetente. Repasse via |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Substituto Tributário. (v2.0) |  |
| 245.18 | N11 |  |  | orig |  |  | Origem da mercadoria |  |  | E |  |  | N10b |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. (v2.0) |  |  |
| 245.19 | N12 |  |  | CST |  |  | Tributação do ICMS |  |  | E |  |  | N10b |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 41 – Não Tributado (v2.0) |  |  |
| 245.20 | N26 |  |  | vBCSTRet |  |  | Valor do BC do ICMS ST retido na UF remetente |  |  | E |  |  | N10b |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar o valor da BC do ICMS ST retido na UF remetente (v2.0) |  |  |
| 245.21 | N27 |  |  | vICMSSTRet |  |  | Valor do ICMS ST retido na UF remetente |  |  | E |  |  | N10b |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar o valor do ICMS ST retido na UF remetente (iv2.0) |  |  |
| 245.22 | N31 |  |  | vBCSTDest |  |  | Valor da BC do ICMS ST da UF destino |  |  | E |  |  | N10b |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar o valor da BC do ICMS ST da UF destino (v2.0) |  |  |
| 245.23 | N32 |  |  | vICMSSTDes t |  |  | Valor do ICMS ST da UF destino |  |  | E |  |  | N10b |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar o valor da BC do ICMS ST da UF destino (v2.0) |  |  |
| 245.24 | N10c |  |  | ICMSSN101 |  |  | Grupo CRT=1 – Simples Nacional e CSOSN=101 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS pelo |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | SIMPLES NACIONAL e |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | CSOSN=101 (v.2.0) |  |
| 245.25 | N11 |  |  | Orig |  |  | Origem da mercadoria |  |  | E |  |  | N10c |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; |  |  |

Página 137 de 232


<!-- página 138 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. (v.2.0) |  |  |
| 245.26 | N12a |  |  | CSOSN |  |  | Código de Situação da Operação – Simples Nacional |  |  | E |  |  | N10c |  |  | N |  |  | 1-1 |  |  | 3 |  |  |  |  |  | 101- Tributada pelo Simples Nacional com permissão de crédito. (v.2.0) |  |  |
| 245.27 | N29 |  |  | pCredSN |  |  | Alíquota aplicável de cálculo do crédito (Simples Nacional). |  |  | E |  |  | N10c |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | (v.2.0) |  |  |
| 245.28 | N30 |  |  | vCredICMSSN |  |  | Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (Simples Nacional) |  |  | E |  |  | N10c |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | (v.2.0) |  |  |
| 245.24 | N10d |  |  | ICMSSN102 |  |  | Grupo CRT=1 – Simples Nacional e CSOSN=102, 103, 300 ou 400 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS pelo |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | SIMPLES NACIONAL e |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | CSOSN=102, 103, 300 ou 400 |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | (v.2.0) |  |
| 245.25 | N11 |  |  | Orig |  |  | Origem da mercadoria |  |  | E |  |  | N10d |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. (v.2.0) |  |  |
| 245.26 | N12a |  |  | CSOSN |  |  | Código de Situação da Operação – Simples Nacional |  |  | E |  |  | N10d |  |  | N |  |  | 1-1 |  |  | 3 |  |  |  |  |  | 102- Tributada pelo Simples Nacional sem permissão de crédito. 103 – Isenção do ICMS no Simples Nacional para faixa de receita bruta. 300 – Imune. 400 – Não tributada pelo Simples Nacional (v.2.0) (v.2.0) |  |  |
| 245.27 | N10e |  |  | ICMSSN201 |  |  | Grupo CRT=1 – Simples Nacional e CSOSN=201 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS pelo |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | SIMPLES NACIONAL e |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | CSOSN=201 (v.2.0) |  |
| 245.28 | N11 |  |  | Orig |  |  | Origem da mercadoria |  |  | E |  |  | N10e |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; |  |  |

Página 138 de 232


<!-- página 139 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. (v.2.0) |  |  |
| 245.29 | N12a |  |  | CSOSN |  |  | Código de Situação da Operação – Simples Nacional |  |  | E |  |  | N10e |  |  | N |  |  | 1-1 |  |  | 3 |  |  |  |  |  | 201- Tributada pelo Simples Nacional com permissão de crédito e com cobrança do ICMS por Substituição Tributária (v.2.0) |  |  |
| 245.30 | N18 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | N10e |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); (v.2.0) |  |  |
| 245.31 | N19 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | N10e |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  | (v.2.0) |  |  |
| 224.32 | N20 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | N10e |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  | (v.2.0) |  |  |
| 245.33 | N21 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | N10e |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | (v.2.0) |  |  |
| 245.34 | N22 |  |  | pICMSST |  |  | Alíquota do imposto do ICMS ST |  |  | E |  |  | N10e |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | (v.2.0) |  |  |
| 245.35 | N23 |  |  | vICMSST |  |  | Valor do ICMS ST |  |  | E |  |  | N10e |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST retido (v.2.0) |  |  |
| 245.36 | N29 |  |  | pCredSN |  |  | Alíquota aplicável de cálculo do crédito (SIMPLES NACIONAL). |  |  | E |  |  | N10e |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | (v.2.0) |  |  |
| 245.37 | N30 |  |  | vCredICMSSN |  |  | Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL) |  |  | E |  |  | N10e |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | (v.2.0) |  |  |
| 245.38 | N10f |  |  | ICMSSN202 |  |  |  | Grupo CRT=1 – Simples |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS pelo |  |
|  |  |  |  |  |  |  |  | Nacional e CSOSN=202 ou |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | SIMPLES NACIONAL e |  |
|  |  |  |  |  |  |  |  | 203 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | CSOSN=202 ou 203 (v.2.0) |  |
| 245.39 | N11 |  |  | Orig |  |  | Origem da mercadoria |  |  | E |  |  | N10f |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; |  |  |

Página 139 de 232


<!-- página 140 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. (v.2.0) |  |  |
| 245.40 | N12a |  |  | CSOSN |  |  | Código de Situação da Operação – Simples Nacional |  |  | E |  |  | N10f |  |  | N |  |  | 1-1 |  |  | 3 |  |  |  |  |  | 202- Tributada pelo Simples Nacional sem permissão de crédito e com cobrança do ICMS por Substituição Tributária 203- Isenção do ICMS nos Simples Nacional para faixa de receita bruta e com cobrança do ICMS por Substituição Tributária (v.2.0) |  |  |
| 245.41 | N18 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | N10f |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); 4 - Margem Valor Agregado (%); 5 - Pauta (valor); (v.2.0) |  |  |
| 245.42 | N19 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | N10f |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  | (v.2.0) |  |  |
| 224.43 | N20 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | N10f |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  | (v.2.0) |  |  |
| 245.44 | N21 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | N10f |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | (v.2.0) |  |  |
| 245.45 | N22 |  |  | pICMSST |  |  | Alíquota do imposto do ICMS ST |  |  | E |  |  | N10f |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | (v.2.0) |  |  |
| 245.46 | N23 |  |  | vICMSST |  |  | Valor do ICMS ST |  |  | E |  |  | N10f |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST retido (v.2.0) |  |  |
| 245.47 | N10g |  |  | ICMSSN500 |  |  | Grupo CRT=1 – Simples Nacional e CSOSN = 500 |  |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS pelo |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | SIMPLES NACIONAL e |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | CSOSN=500 (v.2.0) |  |
| 245.48 | N11 |  |  | Orig |  |  | Origem da mercadoria |  |  | E |  |  | N10g |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no |  |  |

Página 140 de 232


<!-- página 141 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | mercado interno. (v.2.0) |  |  |
| 245.49 | N12a |  |  | CSOSN |  |  | Código de Situação da Operação – Simples Nacional |  |  | E |  |  | N10g |  |  | N |  |  | 1-1 |  |  | 3 |  |  |  |  |  | 500 – ICMS cobrado anteriormente por substituição tributária (substituído) ou por antecipação (v.2.0) |  |  |
| 245.50 | N26 |  |  | vBCSTRet |  |  | Valor da BC do ICMS ST retido |  |  | E |  |  | N10g |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor da BC do ICMS ST cobrado anteriormente por ST (v2.0) |  |  |
| 245.51 | N27 |  |  | vICMSSTRet |  |  | Valor do ICMS ST retido |  |  | E |  |  | N10g |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST cobrado anteriormente por ST (v2.0) |  |  |
| 245.52 | N10h |  |  | ICMSSN900 |  |  |  | TAG de Grupo CRT=1 – |  | CG |  |  | N01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Tributação do ICMS pelo |  |
|  |  |  |  |  |  |  |  | Simples Nacional e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | SIMPLES NACIONAL e |  |
|  |  |  |  |  |  |  |  | CSOSN=900 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | CSOSN=900 (v2.0) |  |
| 245.53 | N11 |  |  | Orig |  |  | Origem da mercadoria |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. (v2.0) |  |  |
| 245.54 | N12a |  |  | CSOSN |  |  | Código de Situação da Operação – SIMPLES NACIONAL |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | Tributação pelo ICMS 90 - Outros(v2.0) |  |  |
| 245.55 | N13 |  |  | modBC |  |  | Modalidade de determinação da BC do ICMS |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 - Margem Valor Agregado (%); 1 - Pauta (Valor); 2 - Preço Tabelado Máx. (valor); 3 - valor da operação. (v2.0) |  |  |
| 245.56 | N15 |  |  | vBC |  |  | Valor da BC do ICMS |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.57 | N14 |  |  | pRedBC |  |  | Percentual da Redução de BC |  |  | E |  |  | N10h |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.58 | N16 |  |  | pICMS |  |  | Alíquota do imposto |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.59 | N17 |  |  | vICMS |  |  | Valor do ICMS |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.60 | N18 |  |  | modBCST |  |  | Modalidade de determinação da BC do ICMS ST |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0 – Preço tabelado ou máximo sugerido; 1 - Lista Negativa (valor); 2 - Lista Positiva (valor); 3 - Lista Neutra (valor); |  |  |

Página 141 de 232


<!-- página 142 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 4 - Margem Valor Agregado (%); 5 - Pauta (valor); (v2.0) |  |  |
| 245.61 | N19 |  |  | pMVAST |  |  | Percentual da margem de valor Adicionado do ICMS ST |  |  | E |  |  | N10h |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.62 | N20 |  |  | pRedBCST |  |  | Percentual da Redução de BC do ICMS ST |  |  | E |  |  | N10h |  |  | N |  |  | 0-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.63 | N21 |  |  | vBCST |  |  | Valor da BC do ICMS ST |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.64 | N22 |  |  | pICMSST |  |  | Alíquota do imposto do ICMS ST |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.65 | N23 |  |  | vICMSST |  |  | Valor do ICMS ST |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor do ICMS ST retido(v2.0) |  |  |
| 245.52 | N29 |  |  | pCredSN |  |  | Alíquota aplicável de cálculo do crédito (SIMPLES NACIONAL). |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | (v2.0) |  |  |
| 245.53 | N30 |  |  | vCredICMSSN |  |  | Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL) |  |  | E |  |  | N10h |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | (v2.0) |  |  |
| O - Imposto sobre Produtos Industrializados |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 246 |  | O01 |  |  | IPI |  |  | Grupo do IPI |  |  | CG |  |  | M01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas quando o item |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | for sujeito ao IPI |  |
| 247 | O02 |  |  | clEnq |  |  | Classe de enquadramento do IPI para Cigarros e Bebidas |  |  | E |  |  | O01 |  |  | C |  |  | 0-1 |  |  | 5 |  |  |  |  |  | Preenchimento conforme Atos Normativos editados pela Receita Federal (Observação 2) |  |  |
| 248 | O03 |  |  | CNPJProd |  |  | CNPJ do produtor da mercadoria, quando diferente do emitente. Somente para os casos de exportação direta ou indireta. |  |  | E |  |  | O01 |  |  | C |  |  | 0-1 |  |  | 14 |  |  |  |  |  | Informar os zeros não significativos |  |  |
| 249 | O04 |  |  | cSelo |  |  | Código do selo de controle IPI |  |  | E |  |  | O01 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  | Preenchimento conforme Atos Normativos editados pela Receita Federal (Observação 3) |  |  |
| 250 | O05 |  |  | qSelo |  |  | Quantidade de selo de controle |  |  | E |  |  | O01 |  |  | N |  |  | 0-1 |  |  | 1-12 |  |  |  |  |  |  |  |  |
| 251 | O06 |  |  | cEnq |  |  | Código de Enquadramento Legal do IPI |  |  | E |  |  | O01 |  |  | C |  |  | 1-1 |  |  | 3 |  |  |  |  |  | Tabela a ser criada pela RFB, informar 999 enquanto a tabela |  |  |

Página 142 de 232


<!-- página 143 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | não for criada |  |  |
| 252 | O07 |  |  | IPITrib |  |  | Grupo do CST 00, 49, 50 e 99 |  |  | C G |  |  | O01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | Informar apenas um dos grupos |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | O07 ou O08 com base valor |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | atribuído ao campo O09 – CST |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | do IPI |  |
| 253 | O09 |  |  | CST |  |  | Código da situação tributária do IPI |  |  | E |  |  | O07 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 00-Entrada com recuperação de crédito 49-Outras entradas 50-Saída tributada 99-Outras saídas |  |  |
| 254 | O10 |  |  | vBC |  |  | Valor da BC do IPI |  |  | CE |  |  | O07 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar os campos O10 e O13 caso o cálculo do IPI seja por alíquota ou os campos O11 e O12 caso o cálculo do IPI seja valor por unidade. |  |  |
| 257 | O13 |  |  | pIPI |  |  | Alíquota do IPI |  |  | CE |  |  | O07 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 255 | O11 |  |  | qUnid |  |  | Quantidade total na unidade padrão para tributação (somente para os produtos tributados por unidade) |  |  | CE |  |  | O07 |  |  | N |  |  | 1-1 |  |  | 16 |  |  | 4 |  |  |  |  |  |

<!-- figura 5b0b9ec6324f -->

> **[Figura, página 143, descrita em texto a partir da imagem]**
>
> Diagrama: grupo IPITrib
>
> - `IPITrib` (em ordem)
>   - `CST`: Código da Situação Tributária do IPI: 00-Entrada com recuperação de crédito; 49 - Outras entradas; 50-Saída tributada; 99-Outras saídas
>   - um destes:
>     - grupo (em ordem):
>       - `vBC`: Valor da BC do IPI
>       - `pIPI`: Alíquota do IPI
>     - grupo (em ordem):
>       - `qUnid`: Quantidade total na unidade padrão para tributação
>       - `vUnid`: Valor por Unidade Tributável. Informar o valor do imposto Pauta por unidade de medida.
>   - `vIPI`: Valor do IPI

Página 143 de 232


<!-- página 144 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 256 | O12 |  |  | vUnid |  |  | Valor por Unidade Tributável |  |  | CE |  |  | O07 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |
| 259 | O14 |  |  | vIPI |  |  | Valor do IPI |  |  | E |  |  | O07 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 260 | O08 |  |  | IPINT |  |  |  | Grupo do CST 01, 02, 03, 04, |  |  | C |  | O01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | 51, 52, 53, 54 e 55 |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 261 | O09 |  |  | CST |  |  | Código da situação tributária do IPI |  |  | E |  |  | O08 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 01-Entrada tributada com alíquota zero 02-Entrada isenta 03-Entrada não-tributada 04-Entrada imune 05-Entrada com suspensão 51-Saída tributada com alíquota zero 52-Saída isenta 53-Saída não-tributada 54-Saída imune 55-Saída com suspensão |  |  |
| P - Imposto de Importação |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 262 |  | P01 |  |  | II |  |  | Grupo do Imposto de |  |  | CG |  |  | M01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas quando o item |  |
|  |  |  |  |  |  |  |  | Importação |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | for sujeito ao II |  |
| 263 | P02 |  |  | vBC |  |  | Valor da BC do Imposto de Importação |  |  | E |  |  | P01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 264 | P03 |  |  | vDespAdu |  |  | Valor das despesas aduaneiras |  |  | E |  |  | P01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 265 | P04 |  |  | vII |  |  | Valor do Imposto de Importação |  |  | E |  |  | P01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 266 | P05 |  |  | vIOF |  |  | Valor do Imposto sobre Operações Financeiras |  |  | E |  |  | P01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |

Página 144 de 232


<!-- página 145 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q – PIS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 267 |  | Q01 |  |  | PIS |  |  | Grupo do PIS |  |  | G |  |  | M01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | Informar apenas um dos grupos |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Q02, Q03, Q04 ou Q05 com |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | base valor atribuído ao campo |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Q06 – CST do PIS |  |
| 268 | Q02 |  |  | PISAliq |  |  |  | Grupo de PIS tributado pela |  |  | C |  | Q01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | CST = 01 e 02 |  |
|  |  |  |  |  |  |  |  | alíquota |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 269 | Q06 |  |  | CST |  |  | Código de Situação Tributária do PIS |  |  | E |  |  | Q02 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 01 – Operação Tributável (base de cálculo = valor da operação alíquota normal (cumulativo/não cumulativo)); |  |  |

<!-- figura 38fab508f03b -->

> **[Figura, página 145, descrita em texto a partir da imagem]**
>
> Diagrama: grupo PIS (Dados do PIS)
>
> - `nfe:PIS`: Dados do PIS
>   - um destes:
>     - `nfe:PISAliq` (com filhos, não abertos): Código de Situação Tributária do PIS. 01 – Operação Tributável - Base de Cálculo = Valor da Operação Alíquota Normal (Cumulativo/Não Cumulativo); 02 - Operação Tributável - Base de Calculo = Valor da Operação (Alíquota Diferenciada);
>     - `nfe:PISQtde` (com filhos, não abertos): Código de Situação Tributária do PIS. 03 - Operação Tributável - Base de Calculo = Quantidade Vendida x Alíquota por Unidade de Produto;
>     - `nfe:PISNT` (com filhos, não abertos): Código de Situação Tributária do PIS. 04 - Operação Tributável - Tributação Monofásica - (Alíquota Zero); 05 - Operação Tributável - Substituição Tributaria; 06 - Operação Tributável - Alíquota Zero; 07 - Operação Isenta da contribuição; 08 - Operação Sem Incidência da contribuição; 09 - Operação com suspensão da contribuição;
>     - `nfe:PISOutr` (com filhos, não abertos): Código de Situação Tributária do PIS. 99 - Outras Operações.

Página 145 de 232


<!-- página 146 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 02 - Operação Tributável (base de cálculo = valor da operação (alíquota diferenciada)); |  |  |
| 270 | Q07 |  |  | vBC |  |  | Valor da Base de Cálculo do PIS |  |  | E |  |  | Q02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 271 | Q08 |  |  | pPIS |  |  | Alíquota do PIS (em percentual) |  |  | E |  |  | Q02 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 272 | Q09 |  |  | vPIS |  |  | Valor do PIS |  |  | E |  |  | Q02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 273 | Q03 |  |  | PISQtde |  |  |  | Grupo de PIS tributado por |  |  | C |  | Q01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | CST = 03 |  |  |
|  |  |  |  |  |  |  |  | Qtde |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 274 | Q06 |  |  | CST |  |  | Código de Situação Tributária do PIS |  |  | E |  |  | Q03 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 03 - Operação Tributável (base de cálculo = quantidade vendida x alíquota por unidade de produto); |  |  |
| 275 | Q10 |  |  | qBCProd |  |  | Quantidade Vendida |  |  | E |  |  | Q03 |  |  | N |  |  | 1-1 |  |  | 16 |  |  | 4 |  |  |  |  |  |
| 276 | Q11 |  |  | vAliqProd |  |  | Alíquota do PIS (em reais) |  |  | E |  |  | Q03 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |
| 277 | Q09 |  |  | vPIS |  |  | Valor do PIS |  |  | E |  |  | Q03 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 278 | Q04 |  |  | PISNT |  |  | Grupo de PIS não tributado |  |  |  | C |  | Q01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | CST = 04, 06, 07, 08 ou 09 |  |  |
|  |  |  |  |  |  |  |  |  |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 279 | Q02 |  |  | CST |  |  | Código de Situação Tributária do PIS |  |  | E |  |  | Q04 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 04 - Operação Tributável (tributação monofásica (alíquota zero)); 06 - Operação Tributável (alíquota zero); 07 - Operação Isenta da Contribuição; 08 - Operação Sem Incidência da Contribuição; 09 - Operação com Suspensão da Contribuição; |  |  |
| 280 | Q05 |  |  | PISOutr |  |  |  | Grupo de PIS Outras |  |  | C |  | Q01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | CST = 99 |  |  |
|  |  |  |  |  |  |  |  | Operações |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 281 | Q06 |  |  | CST |  |  | Código de Situação Tributária do PIS |  |  | E |  |  | Q05 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 99 - Outras Operações; |  |  |
| 282 | Q07 |  |  | vBC |  |  | Valor da Base de Cálculo do PIS |  |  | CE |  |  | Q05 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar campos para cálculo do PIS em percentual (P07 e |  |  |

Página 146 de 232


<!-- página 147 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 283 | Q08 |  |  | pPIS |  |  | Alíquota do PIS (em percentual) |  |  | CE |  |  | Q05 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  | P08) ou campos para PIS em valor (P10 e P11). |  |  |
| 284 | Q10 |  |  | qBCProd |  |  | Quantidade Vendida |  |  | CE |  |  | Q05 |  |  | N |  |  | 1-1 |  |  | 16 |  |  | 4 |  |  |  |  |  |
| 285 | Q11 |  |  | vAliqProd |  |  | Alíquota do PIS (em reais) |  |  | CE |  |  | Q05 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |
| 286 | Q09 |  |  | vPIS |  |  | Valor do PIS |  |  | E |  |  | Q05 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| R – PIS ST |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 287 |  | R01 |  |  | PISST |  |  | Grupo de PIS Substituição |  |  | G |  |  | M01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | Tributária |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 288 | R02 |  |  | vBC |  |  | Valor da Base de Cálculo do PIS |  |  | CE |  |  | R01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar campos para cálculo do PIS em percentual (R02 e R03) ou campos para PIS em valor (R04 e R05). |  |  |
| 289 | R03 |  |  | pPIS |  |  | Alíquota do PIS (em percentual) |  |  | CE |  |  | R01 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 290 | R04 |  |  | qBCProd |  |  | Quantidade Vendida |  |  | CE |  |  | R01 |  |  | N |  |  | 1-1 |  |  | 16 |  |  | 4 |  |  |  |  |  |
| 291 | R05 |  |  | vAliqProd |  |  | Alíquota do PIS (em reais) |  |  | CE |  |  | R01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |
| 292 | R06 |  |  | vPIS |  |  | Valor do PIS |  |  | E |  |  | R01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| S – COFINS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 293 |  | S01 |  |  | COFINS |  |  | Grupo do COFINS |  |  | G |  |  | M01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | Informar apenas um dos grupos |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | S02, S03, S04 ou S04 com base |  |

<!-- figura 166d56f85dfc -->

> **[Figura, página 147, descrita em texto a partir da imagem]**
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

<!-- figura 166d56f85dfc -->

> **[Figura, página 147, descrita em texto a partir da imagem]**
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

Página 147 de 232


<!-- página 148 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | valor atribuído ao campo S06 – |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | CST do COFINS |  |
| 294 | S02 |  |  | COFINSAliq |  |  |  | Grupo de COFINS tributado |  |  | C |  | S01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  | CST = 01 ou 02 |  |
|  |  |  |  |  |  |  |  | pela alíquota |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 295 | S06 |  |  | CST |  |  | Código de Situação Tributária da COFINS |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 01 – Operação Tributável (base de cálculo = valor da operação alíquota normal (cumulativo/não cumulativo)); 02 - Operação Tributável (base de cálculo = valor da operação (alíquota diferenciada)); |  |  |
| 296 | S07 |  |  | vBC |  |  | Valor da Base de Cálculo da COFINS |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 297 | S08 |  |  | pCOFINS |  |  | Alíquota da COFINS (em |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |

<!-- figura 9db146fff389 -->

> **[Figura, página 148, descrita em texto a partir da imagem]**
>
> Diagrama: grupo COFINS (Dados do COFINS)
>
> - `nfe:COFINS`: Dados do COFINS
>   - um destes:
>     - `nfe:COFINSAliq` (com filhos, não abertos): Código de Situação Tributária do COFINS. 01 – Operação Tributável - Base de Cálculo = Valor da Operação Alíquota Normal (Cumulativo/Não Cumulativo); 02 - Operação Tributável - Base de Calculo = Valor da Operação (Alíquota Diferenciada);
>     - `nfe:COFINSQtde` (com filhos, não abertos): Código de Situação Tributária do COFINS. 03 - Operação Tributável - Base de Calculo = Quantidade Vendida x Alíquota por Unidade de Produto;
>     - `nfe:COFINSNT` (com filhos, não abertos): Código de Situação Tributária do COFINS. 04 - Operação Tributável - Tributação Monofásica - (Alíquota Zero); 05 - Operação Tributável - Substituição Tributaria; 06 - Operação Tributável - Alíquota Zero; 07 - Operação Isenta da contribuição; 08 - Operação Sem Incidência da contribuição; 09 - Operação com suspensão da contribuição;
>     - `nfe:COFINSOutr` (com filhos, não abertos): Código de Situação Tributária do COFINS. 99 - Outras Operações.

Página 148 de 232


<!-- página 149 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  | percentual) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 298 | S11 |  |  | vCOFINS |  |  | Valor da COFINS |  |  | E |  |  | S02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 299 | S03 |  |  | COFINSQtde |  |  |  | Grupo de COFINS tributado |  |  | C |  | S01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | CST = 03 |  |  |
|  |  |  |  |  |  |  |  | por Qtde |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 300 | S06 |  |  | CST |  |  | Código de Situação Tributária da COFINS |  |  | E |  |  | S03 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 03 - Operação Tributável (base de cálculo = quantidade vendida x alíquota por unidade de produto); |  |  |
| 301 | S09 |  |  | qBCProd |  |  | Quantidade Vendida |  |  | E |  |  | S03 |  |  | N |  |  | 1-1 |  |  | 16 |  |  | 4 |  |  |  |  |  |
| 302 | S10 |  |  | vAliqProd |  |  | Alíquota da COFINS (em reais) |  |  | E |  |  | S03 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |
| 303 | S11 |  |  | vCOFINS |  |  | Valor do COFINS |  |  | E |  |  | S03 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 304 | S04 |  |  | COFINSNT |  |  |  | Grupo de COFINS não |  |  | C |  | S01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | CST = 04, 06, 07, 08 ou 09 |  |  |
|  |  |  |  |  |  |  |  | tributado |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 305 | S06 |  |  | CST |  |  | Código de Situação Tributária da COFINS |  |  | E |  |  | S04 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 04 - Operação Tributável (tributação monofásica (alíquota zero)); 06 - Operação Tributável (alíquota zero); 07 - Operação Isenta da Contribuição; 08 - Operação Sem Incidência da Contribuição; 09 - Operação com Suspensão da Contribuição; |  |  |
| 306 | S05 |  |  | COFINSOutr |  |  |  | Grupo de COFINS Outras |  |  | C |  | S01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  | CST = 99 |  |  |
|  |  |  |  |  |  |  |  | Operações |  |  | G |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 307 | S06 |  |  | CST |  |  | Código de Situação Tributária da COFINS |  |  | E |  |  | S05 |  |  | N |  |  | 1-1 |  |  | 2 |  |  |  |  |  | 99 - Outras Operações; |  |  |
| 308 | S07 |  |  | vBC |  |  | Valor da Base de Cálculo da COFINS |  |  | CE |  |  | S05 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar campos para cálculo da COFINS em percentual (S07 e S08) ou campos para COFINS em valor (S09 e S10). |  |  |
| 309 | S08 |  |  | pCOFINS |  |  | Alíquota da COFINS (em percentual) |  |  | CE |  |  | S05 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 310 | S09 |  |  | qBCProd |  |  | Quantidade Vendida |  |  | CE |  |  | S05 |  |  | N |  |  | 1-1 |  |  | 16 |  |  | 4 |  |  |  |  |  |
| 311 | S10 |  |  | vAliqProd |  |  | Alíquota da COFINS (em reais) |  |  | CE |  |  | S05 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |

Página 149 de 232


<!-- página 150 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 312 | S11 |  |  | vCOFINS |  |  | Valor da COFINS |  |  | E |  |  | S05 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| T - COFINS ST |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 313 |  | T01 |  |  | COFINSST |  |  | Grupo de COFINS |  |  | G |  |  | M01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | Substituição Tributária |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 314 | T02 |  |  | vBC |  |  | Valor da Base de Cálculo da COFINS |  |  | CE |  |  | T01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Informar campos para cálculo do COFINS Substituição Tributária em percentual (T02 e T03) ou campos para COFINS em valor (T04 e T05). |  |  |
| 315 | T03 |  |  | pCOFINS |  |  | Alíquota da COFINS (em percentual) |  |  | CE |  |  | T01 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 316 | T04 |  |  | qBCProd |  |  | Quantidade Vendida |  |  | CE |  |  | T01 |  |  | N |  |  | 1-1 |  |  | 16 |  |  | 4 |  |  |  |  |  |
| 317 | T05 |  |  | vAliqProd |  |  | Alíquota da COFINS (em reais) |  |  | CE |  |  | T01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 4 |  |  |  |  |  |
| 318 | T06 |  |  | vCOFINS |  |  | Valor da COFINS |  |  | E |  |  | T01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| U - ISSQN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 319 |  | U01 |  |  | ISSQN |  |  | Grupo do ISSQN |  |  | CG |  |  | M01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar os campos para |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | cálculo do ISSQN nas NFe |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | conjugadas, onde há a |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | prestação de serviços sujeitos |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ao ISSQN e fornecimento de |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | peças sujeitas ao ICMS. |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | O grupo de ISSQN é |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | mutuamente exclusivo com os |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | grupos ICMS, IPI e II, isto é se |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ISSQN for informado os grupos |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ICMS, IPI e II não serão |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | informados e vice-versa (v2.0). |  |
| 320 | U02 |  |  | vBC |  |  | Valor da Base de Cálculo do ISSQN |  |  | E |  |  | U01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 321 | U03 |  |  | vAliq |  |  | Alíquota do ISSQN |  |  | E |  |  | U01 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 322 | U04 |  |  | vISSQN |  |  | Valor do ISSQN |  |  | E |  |  | U01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 323 | U05 |  |  | cMunFG |  |  | Código do município de ocorrência do fato gerador do ISSQN |  |  | E |  |  | U01 |  |  | N |  |  | 1-1 |  |  | 7 |  |  |  |  |  | Informar o município de ocorrência do fato gerador do ISSQN. Utilizar a Tabela do IBGE (Anexo VII - Tabela de UF, Município e País). |  |  |

Página 150 de 232


<!-- página 151 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | “Atenção, não vincular com os campos B12, C10 ou E10” v2.0 |  |  |
| 324 | U06 |  |  | cListServ |  |  | Item da Lista de Serviços |  |  | E |  |  | U01 |  |  | N |  |  | 1-1 |  |  | 3-4 |  |  |  |  |  | Informar o Item da lista de serviços da LC 116/03 em que se classifica o serviço. |  |  |
| 324a | U07 |  |  | cSitTrib |  |  | Código de Tributação do ISSQN |  |  | E |  |  | U01 |  |  | C |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Informar o código da tributação do ISSQN: N – NORMAL; R – RETIDA; S –SUBSTITUTA; I – ISENTA. (v.2.0) |  |  |
| V - Informações adicionais |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 325 | V01 |  |  | infAdProd |  |  | Informações Adicionais do Produto |  |  | E |  |  | H01 |  |  | C |  |  | 0-1 |  |  | 500 |  |  |  |  |  | Norma referenciada, informações complementares, etc. |  |  |
| W - Valores Totais da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 326 |  | W01 |  |  | total |  |  | Grupo de Valores Totais da |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 327 | W02 |  |  | ICMSTot |  |  |  | Grupo de Valores Totais |  | G |  |  | W01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | referentes ao ICMS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 328 | W03 |  |  | vBC |  |  | Base de Cálculo do ICMS |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 329 | W04 |  |  | vICMS |  |  | Valor Total do ICMS |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 330 | W05 |  |  | vBCST |  |  | Base de Cálculo do ICMS ST |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 331 | W06 |  |  | vST |  |  | Valor Total do ICMS ST |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 332 | W07 |  |  | vProd |  |  | Valor Total dos produtos e serviços |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 333 | W08 |  |  | vFrete |  |  | Valor Total do Frete |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 334 | W09 |  |  | vSeg |  |  | Valor Total do Seguro |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 335 | W10 |  |  | vDesc |  |  | Valor Total do Desconto |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 336 | W11 |  |  | vII |  |  | Valor Total do II |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 337 | W12 |  |  | vIPI |  |  | Valor Total do IPI |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 338 | W13 |  |  | vPIS |  |  | Valor do PIS |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 339 | W14 |  |  | vCOFINS |  |  | Valor do COFINS |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |

Página 151 de 232


<!-- página 152 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 340 | W15 |  |  | vOutro |  |  | Outras Despesas acessórias |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 341 | W16 |  |  | vNF |  |  | Valor Total da NF-e |  |  | E |  |  | W02 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 342 | W17 |  |  | ISSQNtot |  |  |  | Grupo de Valores Totais |  | G |  |  | W01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | referentes ao ISSQN |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 343 | W18 |  |  | vServ |  |  | Valor Total dos Serviços sob não-incidência ou não tributados pelo ICMS |  |  | E |  |  | W17 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 344 | W19 |  |  | vBC |  |  | Base de Cálculo do ISS |  |  | E |  |  | W17 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 345 | W20 |  |  | vISS |  |  | Valor Total do ISS |  |  | E |  |  | W17 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 346 | W21 |  |  | vPIS |  |  | Valor do PIS sobre serviços |  |  | E |  |  | W17 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 347 | W22 |  |  | vCOFINS |  |  | Valor do COFINS sobre serviços |  |  | E |  |  | W17 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 348 | W23 |  |  | retTrib |  |  |  | Grupo de Retenções de |  | G |  |  | W01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | Tributos |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 349 | W24 |  |  | vRetPIS |  |  | Valor Retido de PIS |  |  | E |  |  | W23 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  | Exemplos de atos normativos que definem obrigatoriedade da retenção de contribuições: a) IRPJ/CSLL/PIS/COFINS - Fonte - Recebimentos de Órgãos Públicos Federais Lei nº 9.430, de 27 de dezembro de 1996, art. 64 Lei nº 10.833/2003, art. 34 como normas infralegais, temos como exemplo: Instrução Normativa SRF nº 480/2004 e Instrução Normativa nº 539, de 25/04/2005. b) Retenção do Imposto de Renda pelas Fontes Pagadoras REMUNERAÇÃO DE SERVIÇOS PROFISSIONAIS PRESTADOS POR PESSOA JURÍDICA LEI Nº 7.450/85, ART. 52 |  |  |
| 350 | W25 |  |  | vRetCOFINS |  |  | Valor Retido de COFINS |  |  | E |  |  | W23 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 351 | W26 |  |  | vRetCSLL |  |  | Valor Retido de CSLL |  |  | E |  |  | W23 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 352 | W27 |  |  | vBCIRRF |  |  | Base de Cálculo do IRRF |  |  | E |  |  | W23 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 353 | W28 |  |  | vIRRF |  |  | Valor Retido do IRRF |  |  | E |  |  | W23 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 354 | W29 |  |  | vBCRetPrev |  |  | Base de Cálculo da Retenção da Previdência Social |  |  | E |  |  | W23 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 355 | W30 |  |  | vRetPrev |  |  | Valor da Retenção da Previdência Social |  |  | E |  |  | W23 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |

Página 152 de 232


<!-- página 153 -->

| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | c) IRPJ, CSLL, COFINS e PIS - Serviços Prestados por Pessoas Jurídicas - Retenção na Fonte Lei nº 10.833 de 29.12.2003, arts. 30, 31, 32, 35 e 36 |  |  |
| X - Informações do Transporte da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 356 |  |  |  | X01 |  |  | transp |  |  | Grupo de Informações do |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  | Transporte da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 357 |  |  | X02 |  |  | modFrete |  |  | Modalidade do frete |  |  | E |  |  | X01 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | 0- Por conta do emitente; 1- Por conta do destinatário/remetente; 2- Por conta de terceiros; 9- Sem frete. (V2.0) |  |  |
|  | 358 |  |  | X03 |  |  | transporta |  |  | Grupo Transportador |  |  | G |  |  | X01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
| 359 |  |  | X04 |  |  | CNPJ |  |  | CNPJ |  |  | CE |  |  | X03 |  |  | C |  |  | 0-1 |  |  | 14 |  |  |  |  |  | Informar o CNPJ ou o CPF do Transportador, preenchendo os zeros não significativos. |  |  |
| 360 |  |  | X05 |  |  | CPF |  |  | CPF |  |  | CE |  |  | X03 |  |  | C |  |  | 0-1 |  |  | 11 |  |  |  |  |  |  |  |  |
| 361 |  |  | X06 |  |  | xNome |  |  | Razão Social ou nome |  |  | E |  |  | X03 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 362 |  |  | X07 |  |  | IE |  |  | Inscrição Estadual |  |  | E |  |  | X03 |  |  | C |  |  | 0-1 |  |  | 0,2- 14 |  |  |  |  |  | Informar a IE quando o transportador for contribuinte do ICMS. Informar ISENTO quando o transportador for contribuinte do ICMS, mas não estiver obrigado à inscrição no cadastro de contribuintes do ICMS. Não informar o conteúdo da TAG se o transportador não for contribuinte do ICMS. Esta tag aceita apenas: . ausência de conteúdo (&lt;IE&gt;&lt;/IE&gt; ou &lt;IE/&gt;) para transportador não contribuinte do ICMS; . algarismos para transportador |  |  |

Página 153 de 232


<!-- página 154 -->

| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | contribuinte do ICMS, sem caracteres de formatação (ponto, barra, hífen, etc.); . literal “ISENTO” para transportador contribuintes do ICMS que são isentos de inscrição no cadastro de contribuintes do ICMS; A UF deve ser informada se informado uma IE. (v2.0) |  |  |
| 363 |  |  | X08 |  |  | xEnder |  |  | Endereço Completo |  |  | E |  |  | X03 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 364 |  |  | X09 |  |  | xMun |  |  | Nome do município |  |  | E |  |  | X03 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 365 |  |  | X10 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | X03 |  |  | C |  |  | 0-1 |  |  | 2 |  |  |  |  |  | A UF deve ser informada se informado uma IE. (v2.0) |  |  |
| 366 |  |  | X11 |  |  | retTransp |  |  |  | Grupo de Retenção do ICMS |  | G |  |  | X01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  | Informar o valor do ICMS do |  |
|  |  |  |  |  |  |  |  |  |  | do transporte |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | serviço de transporte retido. |  |
| 367 |  |  | X12 |  |  | vServ |  |  | Valor do Serviço |  |  | E |  |  | X11 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 368 |  |  | X13 |  |  | vBCRet |  |  | BC da Retenção do ICMS |  |  | E |  |  | X11 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 369 |  |  | X14 |  |  | pICMSRet |  |  | Alíquota da Retenção |  |  | E |  |  | X11 |  |  | N |  |  | 1-1 |  |  | 5 |  |  | 2 |  |  |  |  |  |
| 370 |  |  | X15 |  |  | vICMSRet |  |  | Valor do ICMS Retido |  |  | E |  |  | X11 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 371 |  |  | X16 |  |  | CFOP |  |  | CFOP |  |  | E |  |  | X11 |  |  | N |  |  | 1-1 |  |  | 4 |  |  |  |  |  | Utilizar Tabela de CFOP. |  |  |
| 372 |  |  | X17 |  |  | cMunFG |  |  | Código do município de ocorrência do fato gerador do ICMS do transporte |  |  | E |  |  | X11 |  |  | N |  |  | 1-1 |  |  | 7 |  |  |  |  |  | Informar o município de ocorrência do fato gerador do ICMS do transporte. Utilizar a Tabela do IBGE (Anexo VII - Tabela de UF, Município e País) |  |  |
|  | 373 |  |  | X18 |  |  | veicTransp |  |  | Grupo Veículo |  |  | GE |  |  | X01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar o veículo trator (v2.0) |  |
| 374 |  |  | X19 |  |  | placa |  |  | Placa do Veículo |  |  | E |  |  | X18 |  |  | C |  |  | 1-1 |  |  | 1-8 |  |  |  |  |  |  |  |  |
| 375 |  |  | X20 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | X18 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| 376 |  |  | X21 |  |  | RNTC |  |  | Registro Nacional de Transportador de Carga (ANTT) |  |  | E |  |  | X18 |  |  | C |  |  | 0-1 |  |  | 1-20 |  |  |  |  |  |  |  |  |
| 377 |  |  | X22 |  |  | reboque |  |  | Grupo Reboque |  |  | G |  |  | X01 |  |  |  |  |  | 0-5 |  |  |  |  |  |  |  |  |  | Informar os reboques/Dolly |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | (v2.0) |  |
| 378 |  |  | X23 |  |  | placa |  |  | Placa do Veículo |  |  | E |  |  | X22 |  |  | C |  |  | 1-1 |  |  | 1-8 |  |  |  |  |  |  |  |  |

Página 154 de 232


<!-- página 155 -->

| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 379 |  |  | X24 |  |  | UF |  |  | Sigla da UF |  |  | E |  |  | X22 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| 380 |  |  | X25 |  |  | RNTC |  |  | Registro Nacional de Transportador de Carga (ANTT) |  |  | E |  |  | X22 |  |  | C |  |  | 0-1 |  |  | 1-20 |  |  |  |  |  |  |  |  |
| 380a |  |  | X25a |  |  | vagao |  |  | Identificação do vagão |  |  | CE |  |  | X01 |  |  | C |  |  | 0-1 |  |  | 1-20 |  |  |  |  |  | (v2.0) |  |  |
| 380b |  |  | X25b |  |  | balsa |  |  | Identificação da balsa |  |  | CE |  |  | X01 |  |  | C |  |  | 0-1 |  |  | 1-20 |  |  |  |  |  | (v2.0) |  |  |
|  | 381 |  |  | X26 |  |  | vol |  |  | Grupo Volumes |  |  | G |  |  | X01 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  |  |  |
| 382 |  |  | X27 |  |  | qVol |  |  | Quantidade de volumes transportados |  |  | E |  |  | X26 |  |  | N |  |  | 0-1 |  |  | 1-15 |  |  |  |  |  |  |  |  |
| 383 |  |  | X28 |  |  | esp |  |  | Espécie dos volumes transportados |  |  | E |  |  | X26 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 384 |  |  | X29 |  |  | marca |  |  | Marca dos volumes transportados |  |  | E |  |  | X26 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 385 |  |  | X30 |  |  | nVol |  |  | Numeração dos volumes transportados |  |  | E |  |  | X26 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 386 |  |  | X31 |  |  | pesoL |  |  | Peso Líquido (em kg) |  |  | E |  |  | X26 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 3 |  |  |  |  |  |
| 387 |  |  | X32 |  |  | pesoB |  |  | Peso Bruto (em kg) |  |  | E |  |  | X26 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 3 |  |  |  |  |  |
|  | 387 |  | X33 |  |  | lacres |  |  | Grupo de Lacres |  |  | G |  |  | X26 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  |  |  |  |
|  | a |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 388 |  |  | X34 |  |  | nLacre |  |  | Número dos Lacres |  |  | E |  |  | X33 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| Y – Dados da Cobrança |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | 389 |  |  | Y01 |  |  | cobr |  |  | Grupo de Cobrança |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
|  | 390 |  |  | Y02 |  |  | fat |  |  | Grupo da Fatura |  |  | G |  |  | Y01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
| 391 |  |  | Y03 |  |  | nFat |  |  | Número da Fatura |  |  | E |  |  | Y02 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 392 |  |  | Y04 |  |  | vOrig |  |  | Valor Original da Fatura |  |  | E |  |  | Y02 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 393 |  |  | Y05 |  |  | vDesc |  |  | Valor do desconto |  |  | E |  |  | Y02 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| 394 |  |  | Y06 |  |  | vLiq |  |  | Valor Líquido da Fatura |  |  | E |  |  | Y02 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
|  | 395 |  |  | Y07 |  |  | dup |  |  | Grupo da Duplicata |  |  | G |  |  | Y01 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  |  |  |
| 396 |  |  | Y08 |  |  | nDup |  |  | Número da Duplicata |  |  | E |  |  | Y07 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| 397 |  |  | Y09 |  |  | dVenc |  |  | Data de vencimento |  |  | E |  |  | Y07 |  |  | D |  |  | 0-1 |  |  |  |  |  |  |  |  | Formato “AAAA-MM-DD” |  |  |
| 398 |  |  | Y10 |  |  | vDup |  |  | Valor da duplicata |  |  | E |  |  | Y07 |  |  | N |  |  | 0-1 |  |  | 15 |  |  | 2 |  |  |  |  |  |
| Z - Informações Adicionais da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 399 |  |  |  | Z01 |  |  | infAdic |  |  | Grupo de Informações |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  | Adicionais |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

Página 155 de 232


<!-- página 156 -->

| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 400 |  |  | Z02 |  |  | infAdFisco |  |  | Informações Adicionais de Interesse do Fisco |  |  | E |  |  | Z01 |  |  | C |  |  | 0-1 |  |  | 1- 2000 |  |  |  |  |  | (v2.0) |  |  |
| 401 |  |  | Z03 |  |  | infCpl |  |  | Informações Complementares de interesse do Contribuinte |  |  | E |  |  | Z01 |  |  | C |  |  | 0-1 |  |  | 1- 5000 |  |  |  |  |  |  |  |  |
| 401 a |  |  | Z04 |  |  | obsCont |  |  | Grupo do campo de uso livre do contribuinte |  |  | G |  |  | Z01 |  |  |  |  |  | 0-10 |  |  |  |  |  |  |  |  |  | Campo de uso livre do |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | contribuinte, |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | informar o nome do campo no |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | atributo xCampo |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | e o conteúdo do campo no |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | xTexto |  |
| 401 b |  |  | Z05 |  |  | xCampo |  |  | Identificação do campo |  |  | A |  |  | Z04 |  |  | C |  |  | 1-1 |  |  | 1-20 |  |  |  |  |  | Identificação do campo |  |  |
| 401 c |  |  | Z06 |  |  | xTexto |  |  | Conteúdo do campo |  |  | E |  |  | Z04 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Conteúdo do campo |  |  |
| 401 d |  |  | Z07 |  |  | obsFisco |  |  | Grupo do campo de uso livre do Fisco |  |  | G |  |  | Z01 |  |  |  |  |  | 0-10 |  |  |  |  |  |  |  |  |  | Campo de uso livre do Fisco |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Informar o nome do campo no |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | atributo xCampo |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | e o conteúdo do campo no |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | xTexto |  |
| 401 e |  |  | Z08 |  |  | xCampo |  |  | Identificação do campo |  |  | A |  |  | Z07 |  |  | C |  |  | 1-1 |  |  | 1-20 |  |  |  |  |  | Identificação do campo |  |  |
| 401f |  |  | Z09 |  |  | xTexto |  |  | Conteúdo do campo |  |  | E |  |  | Z07 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Conteúdo do campo |  |  |
|  | 401 |  | Z10 |  |  | procRef |  |  |  | Grupo do processo |  | G |  |  | Z01 |  |  |  |  |  | 0-N |  |  |  |  |  |  |  |  |  |  |  |
|  | g |  |  |  |  |  |  |  |  | referenciado |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 401 h |  |  | Z11 |  |  | nProc |  |  | Indentificador do processo ou ato concessório |  |  | E |  |  | Z10 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Identificador do processo ou ato concessório |  |  |
| 401i |  |  | Z12 |  |  | indProc |  |  | Indicador da origem do processo |  |  | E |  |  | Z10 |  |  | N |  |  | 1-1 |  |  | 1 |  |  |  |  |  | Origem do processo, informar com: 0 - SEFAZ; 1 - Justiça Federal; 2 - Justiça Estadual; 3 - Secex/RFB; 9 - Outros |  |  |
| ZA - Informações de Comércio Exterior |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | 402 |  |  | ZA01 |  |  | exporta |  |  | Grupo de Exportação |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informar apenas na exportação. |  |

Página 156 de 232


<!-- página 157 -->

| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 403 |  |  | ZA02 |  |  | UFEmbarq |  |  | Sigla da UF onde ocorrerá o Embarque dos produtos |  |  | E |  |  | ZA01 |  |  | C |  |  | 1-1 |  |  | 2 |  |  |  |  |  |  |  |  |
| 404 |  |  | ZA03 |  |  | xLocEmbarq |  |  | Local onde ocorrerá o Embarque dos produtos |  |  | E |  |  | ZA01 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  |  |  |  |
| ZB - Informações de Compras |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
|  | 405 |  |  | ZB01 |  |  | compra |  |  | Grupo de Compra |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informação adicional de compra |  |
| 406 |  |  | ZB02 |  |  | xNEmp |  |  | Nota de Empenho |  |  | E |  |  | ZB01 |  |  | C |  |  | 0-1 |  |  | 1-17 |  |  |  |  |  | Informar a identificação da Nota de Empenho, quando se tratar de compras públicas |  |  |
| 407 |  |  | ZB03 |  |  | xPed |  |  | Pedido |  |  | E |  |  | ZB01 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  | Informar o pedido. |  |  |
| 408 |  |  | ZB04 |  |  | xCont |  |  | Contrato |  |  | E |  |  | ZB01 |  |  | C |  |  | 0-1 |  |  | 1-60 |  |  |  |  |  | Informar o contrato de compra |  |  |
| ZC - Informações do Registro de Aquisição de Cana |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 409 |  |  |  | ZC01 |  |  | cana |  |  | Grupo de cana |  |  | G |  |  | A01 |  |  |  |  |  | 0-1 |  |  |  |  |  |  |  |  | Informações de registro |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | aquisições de cana v2.0 |  |
| 410 |  |  | ZC02 |  |  | safra |  |  | Identificação da safra |  |  | E |  |  | ZC01 |  |  | C |  |  | 1-1 |  |  | 4-9 |  |  |  |  |  | Informar a safra, AAAA ou AAAA/AAAA. v2.0 |  |  |
| 411 |  |  | ZC03 |  |  | ref |  |  | Mês e ano de referência |  |  | E |  |  | ZC01 |  |  | C |  |  | 1-1 |  |  | 6 |  |  |  |  |  | Informar o mês e ano de referência, MM/AAAA. v2.0 |  |  |
| 412 |  |  | ZC04 |  |  | forDia |  |  |  | Grupo de Fornecimento diário |  | G |  |  | ZC01 |  |  |  |  |  | 1-31 |  |  |  |  |  |  |  |  |  | Informar os fornecimentos |  |
|  |  |  |  |  |  |  |  |  |  | de cana |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | diários de cana v2.0 |  |
| 427 |  |  | ZC05 |  |  | dia |  |  | Dia |  |  | A |  |  | ZC04 |  |  | N |  |  | 1-1 |  |  | 1-2 |  |  |  |  |  | v2.0 |  |  |
| 414 |  |  | ZC06 |  |  | qtde |  |  | Quantidade |  |  | E |  |  | ZC04 |  |  | N |  |  | 1-1 |  |  | 1-11 |  |  | 10 |  |  | Quantidade em KG v2.0 |  |  |
| 415 |  |  | ZC07 |  |  | qTotMes |  |  | Quantidade Total do Mês |  |  | E |  |  | ZC01 |  |  | N |  |  | 1-1 |  |  | 1-11 |  |  | 10 |  |  | v2.0 |  |  |
| 416 |  |  | ZC08 |  |  | qTotAnt |  |  | Quantidade Total Anterior |  |  | E |  |  | ZC01 |  |  | N |  |  | 1-1 |  |  | 1-11 |  |  | 10 |  |  | v2.0 |  |  |
| 417 |  |  | ZC09 |  |  | qTotGer |  |  | Quantidade Total Geral |  |  | E |  |  | ZC01 |  |  | N |  |  | 1-1 |  |  | 1-11 |  |  | 10 |  |  | v2.0 |  |  |
| 418 |  |  | ZC10 |  |  | deduc |  |  |  | Grupo de Deduções – Taxas e |  | G |  |  | ZC01 |  |  |  |  |  | 0-10 |  |  |  |  |  |  |  |  |  | Informar as Deduções – Taxas |  |
|  |  |  |  |  |  |  |  |  |  | Contribuições |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | e Contribuições v2.0 |  |
| 419 |  |  | ZC11 |  |  | xDed |  |  | Descrição da Dedução |  |  | E |  |  | ZC10 |  |  | C |  |  | 1-1 |  |  | 1-60 |  |  |  |  |  | Informar a Descrição da Dedução e v2.0 |  |  |
| 420 |  |  | ZC12 |  |  | vDed |  |  | Valor da Dedução |  |  | E |  |  | ZC10 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | v2.0 |  |  |
| 421 |  |  | ZC13 |  |  | vFor |  |  | Valor dos Fornecimentos |  |  | E |  |  | ZC01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor dos Fornecimentos v2.0 |  |  |
| 422 |  |  | ZC14 |  |  | vTotDed |  |  | Valor Total da Dedução |  |  | E |  |  | ZC01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor das deduções v2.0 |  |  |

Página 157 de 232


<!-- página 158 -->

| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec. |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 423 | ZC15 |  |  | vLiqFor |  |  | Valor Líquido dos Fornecimentos |  |  | E |  |  | ZC01 |  |  | N |  |  | 1-1 |  |  | 15 |  |  | 2 |  |  | Valor Líquido dos Fornecimentos v2.0 |  |  |
| ZZ - Informações da Assinatura Digital |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| # |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai |  |  | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  |  | Observação |  |
| 999 |  | ZZ01 |  |  | Signature |  |  | Assinatura XML da NF-e |  |  | G |  |  | A01 |  |  |  |  |  | 1-1 |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | Segundo o Padrão XML Digital |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  | Signature |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

Página 158 de 232


<!-- página 159 -->

OBSERVAÇÕES:

1. Abreviações utilizadas nas colunas de cabeçalho do leiaute:

|  | # |  |  | ID |  |  | Campo |  |  | Descrição |  |  | Ele |  |  | Pai | Tipo |  |  | Ocorrência |  |  | tamanho |  |  | Dec |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 389 |  |  | Y01 |  |  | cobr |  |  | grupo de Cobrança |  |  | G |  |  | A01 |  |  |  | 0-1 |  |  |  |  |  |  |  |  |  |

a) coluna # : identificador da linha da tabela; b) coluna ID : identificação do campo, alguns campos relacionados com tributos podem aparecer mais de uma vez no leiaute em função da estrutura de grupos de choice baseados no CST – Código de Tributação do ICMS. Exemplo: O preenchimento dos campos de tributos relacionados com o “ICMS Normal e ST” depende do conteúdo informado no código de Tributação do ICMS (campo N12), que pode assumir um dos seguintes valores:

00 – Tributada integralmente; 10 - Tributada e com cobrança do ICMS por substituição tributária; 20 - Com redução de base de cálculo; 30 - Isenta ou não tributada e com cobrança do ICMS por substituição tributária; 40 - Isenta; 41 - Não tributada; 50 – Suspensão; 51 - Diferimento; 60 - ICMS cobrado anteriormente por substituição tributária; 70 - Com redução de base de cálculo e cobrança do ICMS por substituição tributária; 90 – Outros.

Assim, conforme o código de Tributação do ICMS aplicável para a situação, o grupo de tributo “ICMS Normal e ST” deverá ter os campos assinalados com ‘S’ ou ‘?’ da seguinte tabela:

| ID | Campo | Descrição | Tributação do ICMS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  | 00 |  |  | 10 |  |  | 20 | 30 |  |  | 40 |  |  | 41 |  |  | 50 |  | 51 |  |  | 60 |  |  | 70 |  |  | 90 |  |
| N11 | Orig | Origem da mercadoria | S |  |  | S |  |  | S |  | S |  | S |  |  | S |  |  | S |  |  | S |  | S |  |  | S |  |  | ? |  |  |
| N12 | CST | Tributação do ICMS | S |  |  | S |  |  | S |  | S |  | S |  |  | S |  |  | S |  |  | S |  | S |  |  | S |  |  | ? |  |  |
| N13 | modBC | Modalidade de determinação da BC do ICMS | S |  |  | S |  |  | S |  | N |  | N |  |  | N |  |  | N |  |  | ? |  | N |  |  | S |  |  | ? |  |  |

Página 159 de 232


<!-- página 160 -->

| N14 | pRedBC | Percentual da Redução de BC | N | N | S | N | N | N | N | ? | N | S | ? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N15 | vBC | Valor da BC do ICMS | S | S | S | N | N | N | N | ? | N | S | ? |
| N16 | pICMS | Alíquota do imposto | S | S | S | N | N | N | N | ? | N | S | ? |
| N17 | vICMS | Valor do ICMS | S | S | S | N | N | N | N | ? | N | S | ? |
| N18 | modBCST | Modalidade de determinação da BC do ICMS ST | N | S | N | S | N | N | N | N | N | S | ? |
| N19 | pMVAST | Percentual da margem de valor Adicionado do ICMS ST | N | S | N | S | N | N | N | N | N | S | ? |
| N20 | pRedBCST | Percentual da Redução de BC do ICMS ST | N | ? | N | ? | N | N | N | N | N | ? | ? |
| N21 | vBCST | Valor da BC do ICMS ST | N | S | N | S | N | N | N | N | S | S | ? |
| N22 | pICMSST | Alíquota do imposto do ICMS ST | N | S | N | S | N | N | N | N | N | S | ? |
| N23 | vICMSST | Valor do ICMS ST | N | S | N | S | N | N | N | N | S | S | ? |
| N24 | UFST | UF para qual é devido o ICMS ST | N | N | N | N | N | N | N | N | N | N | ? |
| N25 | pBCop | Percentual da BC operação própria | N | N | N | N | N | N | N | N | N | N | ? |
| N26 | vBCSTRet | Valor da BC do ICMS Retido Anteriormente | N | N | N | N | N | S | N | N | S | N | ? |
| N27 | vICMSSTRet | Valor do ICMS Retido Anteriormente | N | N | N | N | N | S | N | N | S | N | ? |
| N28 | motDesICMS | Motivo da desoneração do ICMS | N | N | N | N | N | N | N | N | N | N | ? |
| N31 | vBCSTDest | Valor da BC do ICMS ST da UF destino | N | N | N | N | N | S | N | N | N | N | N |
| N32 | vICMSSTDest | Valor do ICMS ST da UF destino | N | N | N | N | N | S | N | N | N | N | N |

* “S” – o campo deve ser informado, “N” – o campo não deve ser informado e “?” – a exigência do campo depende da situação fática. c) coluna campo: identificador do nome do campo, como a nomenclatura dos nomes dos campos foi padronizada, um nome de campo é utilizado para identificar campos diferentes, como por exemplo, a IE, que pode ser do emitente ou do destinatário. A diferenciação dos campos é realizada considerando as tags de grupo. d) coluna Ele:

Página 160 de 232


<!-- página 161 -->

A - indica que o campo é um atributo do Elemento

<!-- figura 0964981a2c58 -->

> **[Figura, página 161, descrita em texto a partir da imagem]**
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

anterior; E - indica que o campo é um Elemento; CE – indica que o campo é um Elemento que deriva

de uma Escolha (Choice); G – indica que o campo é um Elemento de Grupo; CG - indica que o campo é um Elemento de Grupo

que deriva de uma Escolha (Choice); ID – indica que o campo é um ID da XML 1.0; RC – indica que o campo é uma key constraint

(Restrição de Chave) para garantir a unicidade e presença do valor;

e) coluna Pai: indica qual é o elemento pai; f) coluna Tipo: N – campo numérico; C – campo alfanumérico; D – campo data; g) Coluna Ocorrência: x-y, onde x indica a ocorrência mínima e y a ocorrência máxima; h) Coluna tamanho: x-y, onde x indica o tamanho mínimo e y o tamanho máximo; a existência de um único valor indica que o campo tem tamanho fixo, devendo-se informar a quantidade de caracteres exigidos, preenchendo-se os zeros não significativos; tamanhos separados por vírgula indicam que o campo deve ter um dos tamanhos fixos da lista; i) coluna dec: indica a quantidade máxima de casas decimais do campo;

Página 161 de 232


<!-- página 162 -->

j) O tamanho máximo dos campos Tipo “C”, quando não especificado, é 60 posições; 2. A informação da Classe de enquadramento do IPI para Cigarros e Bebidas, quando aplicável, deve ser informada utilizando a codificação prevista nos Atos Normativos editados pela Receita Federal. Exemplo: tabela do artigo 149 do RIPI/2002 (Decreto nº 4.544 de 26.12.2002 D.O.U: 27.12.2002) :

| CÓDIGO NCM | DESCRIÇÃO |  | CLASSE POR CAPACIDADE (ml) DO |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  | RECIPIENTE |  |  |  |  |
|  |  | Até 180 |  | De 181 a 375 | De 376 a 670 | De 671 a 1000 |  |
| 2204.10.10 | Tipo Champanha ("Champagne") | E a H |  | J a M | K a P | L a Q |  |
| 2204.10.90 | Outros Espumantes | C a G |  | H a L | I a O | K a Q |  |
| 2204.2 | - Outros vinhos; mostos de uvas cuja fermentação tenha sido impedida ou interrompida por adição de álcool |  |  |  |  |  |  |
|  | 1. Vinhos da madeira, do porto e de xerez, de málaga e outros licorosos | E a F |  | J a K | K a L | L a O |  |
|  | 2. Mostos de uvas cuja fermentação tenha sido impedida ou interrompida por adição de álcool, compreendendo as mistelas | A a C |  | A a F | B a I | C a J |  |
|  | 3. Vinhos de mesa comum ou de consumo corrente produzidos com uvas de variedades americanas ou híbridas, incluídos os frisantes com gaseificação máxima de 2 atmosferas e mínima de meia atmosfera e graduação alcoólica não superior a 13 G.L. | A a B |  | A a D | B a G | C a J |  |
|  | 4. Vinhos de mesa finos ou nobres e especiais produzidos com uvas viníferas, incluídos os frisantes com gaseificação máxima de 2 atmosferas e mínima de meia atmosfera e graduação alcoólica não superior a 13 G.L. | C a E |  | E a F | G a I | H a J |  |
|  | 5. Outros vinhos | C a I |  | E a M | G a P | H a Q |  |

3. A informação do código de selo, quando aplicável, deve ser informada utilizando a codificação prevista nos Atos Normativos editados pela Receita Federal. Exemplo: Codificação utilizada no ATO DECLARATÓRIO EXECUTIVO COFIS Nº 8, DE 31 DE MARÇO DE 2005:

|  | Tipo/cor do selo |  |  | Código |  |
| --- | --- | --- | --- | --- | --- |
| Uísque Verde |  |  | 9729-11 |  |  |
| Uísque Azul |  |  | 9729-12 |  |  |
| Uísque Vermelho |  |  | 9729-13 |  |  |
| Uísque Amarelo |  |  | 9729-14 |  |  |
| Uísque Miniatura Verde |  |  | 9729-21 |  |  |
| Uísque Miniatura Azul |  |  | 9729-22 |  |  |
| Uísque Miniatura Vermelho |  |  | 9729-23 |  |  |

Página 162 de 232


<!-- página 163 -->

| Uísque Miniatura Amarelo | 9729-24 |
| --- | --- |
| Bebida Alcoólica Laranja | 9737-11 |
| Bebida Alcoólica Cinza | 9737-12 |
| Bebida Alcoólica Marrom | 9737-13 |
| Bebida Alcoólica Verde | 9737-14 |
| Bebida Alcoólica Vermelho | 9737-15 |
| Bebida Alcoólica Azul Marinho | 9737-16 |
| Bebida Alcoólica Miniatura Verde | 9737-21 |
| Bebida Alcoólica Miniatura Vermelho | 9737-22 |
| Bebida Alcoólica Miniatura Azul Marinho | 9737-23 |
| Aguardente Laranja | 9745-11 |
| Aguardente Azul | 9745-12 |
| Aguardente Violeta | 9745-13 |

4. Regras de preenchimento dos campos da Nota Fiscal Eletrônica: • Campos que representam códigos (CNPJ, CPF, CEP, CST, NCM, EAN, etc.) devem ser informados com o tamanho fixo previsto, sem formatação e com o preenchimento dos zeros não significativos; • Campos numéricos que representam valores e quantidades são de tamanho variável, respeitando o tamanho máximo previsto para o campo e a quantidade de casas decimais. O preenchimento de zeros não significativos causa erro de validação do Schema XML. Os campos numéricos devem ser informados sem o separador de milhar, com uso do ponto decimal para indicar a parte fracionária se existente respeitando-se a quantidade de dígitos prevista no leiaute; • O uso de caracteres acentuados e símbolos especiais para o preenchimento dos campos alfanuméricos devem ser evitados. Os espaços informados no início e no final do campo alfanumérico também devem ser evitados; • As datas devem ser informadas no formato “AAAA-MM-DD”; • A forma e a obrigatoriedade de preenchimento dos campos da Nota Fiscal Eletrônica estão previstas na legislação aplicável para a operação que se pretende realizar; • Inexistindo conteúdo (valor zero ou vazio) para um campo não obrigatório, a TAG deste campo não deverá ser informada no arquivo da NF-e; • Tratando-se de operações com o exterior, uma vez que o campo CNPJ é obrigatório não informar o conteúdo deste campo; • No caso das pessoas desobrigadas de inscrição no CNPJ/MF, deverá ser informado o CPF da pessoa, exceto nas operações com o exterior;

Página 163 de 232


<!-- página 164 -->

Anexo II – DANFE Tamanho A-4 em Modo Retrato, Folhas Soltas

<!-- figura 1fa1414a0c7c -->

> **[Figura, página 164, descrita em texto a partir da imagem]**
>
> Modelo: DANFE em formato retrato (formulário em branco)
>
> Blocos de cima para baixo. O canhoto fica no alto, com "NF-e", "Nº" e "SÉRIE:" à direita, separado do corpo.
>
> - Canhoto: "RECEBEMOS DE (RAZÃO SOCIAL DO EMITENTE), OS PRODUTOS E/OU SERVIÇOS CONSTANTES DA NOTA FISCAL ELETRÔNICA INDICADA AO LADO."; DATA DE RECEBIMENTO; IDENTIFICAÇÃO E ASSINATURA DO RECEBEDOR; quadro com o número da nota.
> - Emitente: LOGOTIPO; "Identificação do emitente (nome ou razão social, endereço, bairro, município, UF, telefone/fax e CEP)".
> - Quadro **DANFE**: DOCUMENTO AUXILIAR DE NOTA FISCAL ELETRÔNICA; 0 - ENTRADA / 1 - SAÍDA (caixa); Nº; SÉRIE; FOLHA.
> - CHAVE DE ACESSO (com espaços para códigos de barras); DADOS DA NF-e.
> - NATUREZA DA OPERAÇÃO; INSCRIÇÃO ESTADUAL; INSCR. ESTADUAL DO SUBST. TRIBUT.; CNPJ.
> - **DESTINATÁRIO / REMETENTE**: NOME / RAZÃO SOCIAL, C.N.P.J./C.P.F., DATA DA EMISSÃO; ENDEREÇO, BAIRRO / DISTRITO, CEP, DATA DA ENTRADA / SAÍDA; MUNICÍPIO, FONE / FAX, UF, INSCRIÇÃO ESTADUAL, HORA DA SAÍDA.
> - **FATURA / DUPLICATA**.
> - **CÁLCULO DO IMPOSTO**: BASE DE CÁLCULO DO I.C.M.S.; VALOR DO I.C.M.S.; BASE DE CÁLCULO I.C.M.S. ST; VALOR DO I.C.M.S. SUBSTITUIÇÃO; VALOR TOTAL DOS PRODUTOS; VALOR DO FRETE; VALOR DO SEGURO; DESCONTO; OUTRAS DESPESAS ACESSÓRIAS; VALOR TOTAL DO I.P.I.; VALOR TOTAL DA NOTA.
> - **TRANSPORTADOR / VOLUMES TRANSPORTADOS**: NOME / RAZÃO SOCIAL; FRETE POR CONTA (0 - EMITENTE, 1 - DESTINATÁRIO); CÓDIGO ANTT; PLACA DO VEÍCULO; UF; C.N.P.J./C.P.F.; ENDEREÇO; MUNICÍPIO; UF; INSCRIÇÃO ESTADUAL; QUANTIDADE; ESPÉCIE; MARCA; NÚMERO; PESO BRUTO; PESO LÍQUIDO.
> - **DADOS DOS PRODUTOS / SERVIÇOS** (colunas): CÓD. PROD.; DESCRIÇÃO DOS PRODUTOS / SERVIÇOS; NCM/SH; CST; CFOP; UNID.; QUANT.; VALOR UNITÁRIO; VALOR TOTAL; B.CÁLC. ICMS; VALOR ICMS; VALOR I.P.I.; ALÍQUOTAS (I.C.M.S., I.P.I.).
> - **CÁLCULO DO ISSQN**: INSCRIÇÃO MUNICIPAL; VALOR TOTAL DOS SERVIÇOS; BASE DE CÁLCULO DO ISSQN; VALOR DO ISSQN.
> - **DADOS ADICIONAIS**: INFORMAÇÕES COMPLEMENTARES; RESERVADO AO FISCO.

Página 164 de 232


<!-- página 165 -->

Anexo III – DANFE Tamanho A-4 em Modo Retrato, Formulário Contínuo

<!-- figura 8f1cb5ed7276 -->

> **[Figura, página 165, descrita em texto a partir da imagem]**
>
> Modelo: DANFE retrato em formulário contínuo (formulário em branco)
>
> Faixas de furos de tração nas laterais; o quadro LOGO é menor e o texto do emitente fica abaixo dele. Blocos de cima para baixo. O canhoto fica no alto, com "NF-e", "Nº" e "SÉRIE:" à direita, separado do corpo.
>
> - Canhoto: "RECEBEMOS DE (RAZÃO SOCIAL DO EMITENTE), OS PRODUTOS E/OU SERVIÇOS CONSTANTES DA NOTA FISCAL ELETRÔNICA INDICADA AO LADO."; DATA DE RECEBIMENTO; IDENTIFICAÇÃO E ASSINATURA DO RECEBEDOR; quadro com o número da nota.
> - Emitente: LOGOTIPO; "Identificação do emitente (nome ou razão social, endereço, bairro, município, UF, telefone/fax e CEP)".
> - Quadro **DANFE**: DOCUMENTO AUXILIAR DE NOTA FISCAL ELETRÔNICA; 0 - ENTRADA / 1 - SAÍDA (caixa); Nº; SÉRIE; FOLHA.
> - CHAVE DE ACESSO (com espaços para códigos de barras); DADOS DA NF-e.
> - NATUREZA DA OPERAÇÃO; INSCRIÇÃO ESTADUAL; INSCR. ESTADUAL DO SUBST. TRIBUT.; CNPJ.
> - **DESTINATÁRIO / REMETENTE**: NOME / RAZÃO SOCIAL, C.N.P.J./C.P.F., DATA DA EMISSÃO; ENDEREÇO, BAIRRO / DISTRITO, CEP, DATA DA ENTRADA / SAÍDA; MUNICÍPIO, FONE / FAX, UF, INSCRIÇÃO ESTADUAL, HORA DA SAÍDA.
> - **FATURA / DUPLICATA**.
> - **CÁLCULO DO IMPOSTO**: BASE DE CÁLCULO DO I.C.M.S.; VALOR DO I.C.M.S.; BASE DE CÁLCULO I.C.M.S. ST; VALOR DO I.C.M.S. SUBSTITUIÇÃO; VALOR TOTAL DOS PRODUTOS; VALOR DO FRETE; VALOR DO SEGURO; DESCONTO; OUTRAS DESPESAS ACESSÓRIAS; VALOR TOTAL DO I.P.I.; VALOR TOTAL DA NOTA.
> - **TRANSPORTADOR / VOLUMES TRANSPORTADOS**: NOME / RAZÃO SOCIAL; FRETE POR CONTA (0 - EMITENTE, 1 - DESTINATÁRIO); CÓDIGO ANTT; PLACA DO VEÍCULO; UF; C.N.P.J./C.P.F.; ENDEREÇO; MUNICÍPIO; UF; INSCRIÇÃO ESTADUAL; QUANTIDADE; ESPÉCIE; MARCA; NÚMERO; PESO BRUTO; PESO LÍQUIDO.
> - **DADOS DOS PRODUTOS / SERVIÇOS** (colunas): CÓD. PROD.; DESCRIÇÃO DOS PRODUTOS / SERVIÇOS; NCM/SH; CST; CFOP; UNID.; QUANT.; VALOR UNITÁRIO; VALOR TOTAL; B.CÁLC. ICMS; VALOR ICMS; VALOR I.P.I.; ALÍQUOTAS (I.C.M.S., I.P.I.).
> - **CÁLCULO DO ISSQN**: INSCRIÇÃO MUNICIPAL; VALOR TOTAL DOS SERVIÇOS; BASE DE CÁLCULO DO ISSQN; VALOR DO ISSQN.
> - **DADOS ADICIONAIS**: INFORMAÇÕES COMPLEMENTARES; RESERVADO AO FISCO.

Anexo IV – DANFE Tamanho A-4 em Modo Paisagem, Folhas Soltas

Página 165 de 232


<!-- página 166 -->

<!-- figura 97ba500fc832 -->

> **[Figura, página 166, descrita em texto a partir da imagem]**
>
> Modelo: DANFE em formato paisagem (formulário em branco)
>
> Figura girada 90°. O canhoto fica na lateral esquerda ("NOTA FISCAL Nº"); os títulos das seções ficam em faixas pretas verticais.
>
> - Canhoto: "RECEBEMOS DE (RAZÃO SOCIAL DO EMITENTE), OS PRODUTOS E/OU SERVIÇOS CONSTANTES DA NOTA FISCAL ELETRÔNICA INDICADA AO LADO"; DATA DE RECEBIMENTO; IDENTIFICAÇÃO E ASSINATURA DO RECEBEDOR; quadro com o número da nota.
> - Emitente: LOGOTIPO; "Identificação do emitente (nome ou razão social, endereço, bairro, município, UF, telefone/fax e CEP)".
> - Quadro **DANFE**: DOCUMENTO AUXILIAR DE NOTA FISCAL ELETRÔNICA; 0 - ENTRADA / 1 - SAÍDA (caixa); Nº; SÉRIE; FOLHA.
> - CHAVE DE ACESSO (com espaços para códigos de barras); DADOS DA NF-e.
> - NATUREZA DA OPERAÇÃO; INSCRIÇÃO ESTADUAL; INSCR. ESTADUAL DO SUBST. TRIBUT.; CNPJ.
> - **DESTINATÁRIO / REMETENTE**: NOME / RAZÃO SOCIAL, C.N.P.J./C.P.F., DATA DA EMISSÃO; ENDEREÇO, BAIRRO / DISTRITO, CEP, DATA DA ENTRADA / SAÍDA; MUNICÍPIO, FONE / FAX, UF, INSCRIÇÃO ESTADUAL, HORA DA ENTRADA / SAÍDA.
> - **FATURA / DUPLICATA**.
> - **CÁLCULO DO IMPOSTO**: BASE DE CÁLCULO DO I.C.M.S.; VALOR DO I.C.M.S.; BASE DE CÁLCULO I.C.M.S. ST; VALOR DO I.C.M.S. SUBSTITUIÇÃO; VALOR TOTAL DOS PRODUTOS; VALOR DO FRETE; VALOR DO SEGURO; DESCONTO; OUTRAS DESPESAS ACESSÓRIAS; VALOR TOTAL DO I.P.I.; VALOR TOTAL DA NOTA.
> - **TRANSPORTADOR / VOLUMES TRANSPORTADOS**: NOME / RAZÃO SOCIAL; FRETE POR CONTA (0 - EMITENTE, 1 - DESTINATÁRIO); CÓDIGO ANTT; PLACA DO VEÍCULO; UF; C.N.P.J./C.P.F.; ENDEREÇO; MUNICÍPIO; UF; INSCRIÇÃO ESTADUAL; QUANTIDADE; ESPÉCIE; MARCA; NÚMERO; PESO BRUTO; PESO LÍQUIDO.
> - **DADOS DOS PRODUTOS / SERVIÇOS** (colunas): CÓD. PROD.; DESCRIÇÃO DOS PRODUTOS / SERVIÇOS; NCM/SH; CST; CFOP; UNID.; QUANT.; VALOR UNITÁRIO; VALOR TOTAL; B.CÁLC. ICMS; BASE CÁLC. ICMS SUBST. TRIB.; VALOR ICMS SUBST. TRIB.; VALOR ICMS; VALOR I.P.I.; ALÍQUOTAS (I.C.M.S., I.P.I.).
> - **CÁLCULO DO ISSQN**: INSCRIÇÃO MUNICIPAL; VALOR TOTAL DOS SERVIÇOS; BASE DE CÁLCULO DO ISSQN; VALOR DO ISSQN.
> - **DADOS ADICIONAIS**: INFORMAÇÕES COMPLEMENTARES; RESERVADO AO FISCO.

Página 166 de 232


<!-- página 167 -->

Anexo V – DANFE Tamanho A-4 em Modo Paisagem, Formulário Contínuo

<!-- figura bf8c7ede1a90 -->

> **[Figura, página 167, descrita em texto a partir da imagem]**
>
> Modelo: DANFE paisagem em formulário contínuo (formulário em branco)
>
> Figura girada 90°, com faixas de furos de tração em cima e embaixo. Canhoto na lateral esquerda ("NOTA FISCAL Nº"); títulos das seções em faixas pretas verticais.
>
> - Canhoto: "RECEBEMOS DE (RAZÃO SOCIAL DO EMITENTE), OS PRODUTOS E/OU SERVIÇOS CONSTANTES DA NOTA FISCAL ELETRÔNICA INDICADA AO LADO"; DATA DE RECEBIMENTO; IDENTIFICAÇÃO E ASSINATURA DO RECEBEDOR; quadro com o número da nota.
> - Emitente: LOGOTIPO; "Identificação do emitente (nome ou razão social, endereço, bairro, município, UF, telefone/fax e CEP)".
> - Quadro **DANFE**: DOCUMENTO AUXILIAR DE NOTA FISCAL ELETRÔNICA; 0 - ENTRADA / 1 - SAÍDA (caixa); Nº; SÉRIE; FOLHA.
> - CHAVE DE ACESSO (com espaços para códigos de barras); DADOS DA NF-e.
> - NATUREZA DA OPERAÇÃO; INSCRIÇÃO ESTADUAL; INSCR. ESTADUAL DO SUBST. TRIBUT.; CNPJ.
> - **DESTINATÁRIO / REMETENTE**: NOME / RAZÃO SOCIAL, C.N.P.J./C.P.F., DATA DA EMISSÃO; ENDEREÇO, BAIRRO / DISTRITO, CEP, DATA DA ENTRADA / SAÍDA; MUNICÍPIO, FONE / FAX, UF, INSCRIÇÃO ESTADUAL, HORA DA ENTRADA / SAÍDA.
> - **FATURA / DUPLICATA**.
> - **CÁLCULO DO IMPOSTO**: BASE DE CÁLCULO DO I.C.M.S.; VALOR DO I.C.M.S.; BASE DE CÁLCULO I.C.M.S. ST; VALOR DO I.C.M.S. SUBSTITUIÇÃO; VALOR TOTAL DOS PRODUTOS; VALOR DO FRETE; VALOR DO SEGURO; DESCONTO; OUTRAS DESPESAS ACESSÓRIAS; VALOR TOTAL DO I.P.I.; VALOR TOTAL DA NOTA.
> - **TRANSPORTADOR / VOLUMES TRANSPORTADOS**: NOME / RAZÃO SOCIAL; FRETE POR CONTA (0 - EMITENTE, 1 - DESTINATÁRIO); CÓDIGO ANTT; PLACA DO VEÍCULO; UF; C.N.P.J./C.P.F.; ENDEREÇO; MUNICÍPIO; UF; INSCRIÇÃO ESTADUAL; QUANTIDADE; ESPÉCIE; MARCA; NÚMERO; PESO BRUTO; PESO LÍQUIDO.
> - **DADOS DOS PRODUTOS / SERVIÇOS** (colunas): CÓD. PROD.; DESCRIÇÃO DOS PRODUTOS / SERVIÇOS; NCM/SH; CST; CFOP; UNID.; QUANT.; VALOR UNITÁRIO; VALOR TOTAL; B.CÁLC. ICMS; BASE CÁLC. ICMS SUBST. TRIB.; VALOR ICMS SUBST. TRIB.; VALOR ICMS; VALOR I.P.I.; ALÍQUOTAS (I.C.M.S., I.P.I.).
> - **CÁLCULO DO ISSQN**: INSCRIÇÃO MUNICIPAL; VALOR TOTAL DOS SERVIÇOS; BASE DE CÁLCULO DO ISSQN; VALOR DO ISSQN.
> - **DADOS ADICIONAIS**: INFORMAÇÕES COMPLEMENTARES; RESERVADO AO FISCO.

Página 167 de 232


<!-- página 168 -->

Anexo VI – WS Disponíveis A relação dos Web Services em operação está disponível no Portal Nacional: WS de Homologação: http://hom.nfe.fazenda.gov.br/PORTAL/WebServices.aspx WS de Produção: http://www.nfe.fazenda.gov.br/portal/WebServices.aspx A documentação do WSDL pode ser obtida na internet acessando o endereço do Web Service desejado. Exemplificando, para obter o WSDL de cada um dos Web Services acione o navegador Web (Internet Explorer, por exemplo) e digite o endereço desejado seguido do literal ‘?WSDL’.

Página 168 de 232


<!-- página 169 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Anexo VII – Conjunto de Caracteres Código de Barras CODE-128C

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

| Valor CODE C | Combinação de Barras |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | B | S | B | S | B | S |
| 100 | 1 1 4 1 3 1 |  |  |  |  |  |
| 101 | 3 1 1 1 4 1 |  |  |  |  |  |
| 102 | 4 1 1 1 3 1 |  |  |  |  |  |
| 103 | 2 1 1 4 1 2 |  |  |  |  |  |
| 104 | 2 1 1 2 1 4 |  |  |  |  |  |

| Valor | Caractere de Início (START) |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | B | S | B | S | B | S |
| 105 | 2 1 1 2 3 2 |  |  |  |  |  |

| Caractere de Fim (STOP) |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| B | S | B | S | B | S | B |
| 2 3 3 1 1 1 2 |  |  |  |  |  |  |

Pág. 169 / 232


<!-- página 170 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Anexo VIII – Projeto Piloto da NF-e O Projeto Piloto da Nota Fiscal Eletrônica foi desenvolvido, de forma integrada, pelas Secretarias de Fazenda dos Estados da Bahia, Goiás, Maranhão, Rio Grande do Sul, Santa Catarina e São Paulo, Secretaria da Receita Federal do Brasil, Superintendência da Zona Franca de Manaus (SUFRAMA), Encontro Nacional de Coordenadores e Administradores Tributários Estaduais (ENCAT) e as seguintes empresas:

• Cervejarias Kaiser S.A. • Companhia Ultragaz S.A. • Dimed Distribuidora de Medicamentos S.A. • Eletropaulo Metropolitana Eletricidade de São Paulo S.A. • Eurofarma Laboratórios Ltda. • Ford Motor Company Brasil Ltda. • General Motors do Brasil Ltda. • Gerdau Aços Longos S.A. • Office Net do Brasil S.A. • Petrobrás - Distribuidora de Petróleo • Petrobrás - Petróleo Brasileiro S.A. • Robert Bosch Limitada • Sadia S.A. • Siemens VDO Automotive Ltda. • Souza Cruz S.A. • Telefônica - Telesp Telecomunicações de São Paulo S.A. • Toyota do Brasil • Volkswagen do Brasil Indústria de Veículos Automotores Ltda. • Wickbold &amp; Nosso Pão Indústrias Alimentícias Ltda.

Pág. 170 / 232


<!-- página 171 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Anexo IX – Tabelas de UF, Município e País

1. Tabela de Código de UF do IBGE A tabela de UF do IBGE está disponível em: ftp://geoftp.ibge.gov.br/Organizacao/Divisao_Territorial/2006/DTB_2006.zip

A seguinte codificação adotada pelo IBGE deverá ser utilizada para representar o código da UF:

| Região Norte | Região Nordeste |  | Região |  | Região Sul |  | Região Centro- |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  | Sudeste |  |  |  | Oeste |  |
| 11-Rondônia 12-Acre 13-Amazonas 14-Roraima 15-Pará 16-Amapá 17-Tocantins | 21-Maranhão 22-Piauí 23-Ceará 24-Rio Grande do Norte 25-Paraíba 26-Pernambuco 27-Alagoas 28-Sergipe 29-Bahia | 31-Minas Gerais 32-Espírito Santo 33-Rio de Janeiro 35-São Paulo |  |  | 41-Paraná 42-Santa Catarina 43-Rio Grande do Sul | 50-Mato Grosso do Sul 51-Mato Grosso 52-Goiás 53-Distrito Federal |  |  |

2. Tabela de Código de Município do IBGE

Os campos de códigos de municípios devem ser informados com a utilização da Tabela de código de Município mantida pelo IBGE disponível em: ftp://geoftp.ibge.gov.br/Organizacao/Divisao_Territorial/2008/DTB_2008.zip

O código de município é composto de 7 dígitos numéricos, com as duas primeiras representando a UF. Os códigos de município das capitais dos estados são:

|  | Município |  |  | código |  |  | Estado |  |  | código |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Aracaju |  |  | 2800308 |  |  | Sergipe |  |  | 28 |  |  |
| Belém |  |  | 1501402 |  |  | Pará |  |  | 15 |  |  |
| Belo Horizonte |  |  | 3106200 |  |  | Minas Gerais |  |  | 31 |  |  |
| Boa Vista |  |  | 1400100 |  |  | Roraima |  |  | 14 |  |  |
| Brasília |  |  | 5300108 |  |  | Distrito Federal |  |  | 53 |  |  |
| Campo Grande |  |  | 5002704 |  |  | Mato Grosso do Sul |  |  | 50 |  |  |
| Cuiabá |  |  | 5103403 |  |  | Mato Grosso |  |  | 51 |  |  |
| Curitiba |  |  | 4106902 |  |  | Paraná |  |  | 41 |  |  |
| Florianópolis |  |  | 4205407 |  |  | Santa Catarina |  |  | 42 |  |  |
| Fortaleza |  |  | 2304400 |  |  | Ceará |  |  | 23 |  |  |
| Goiânia |  |  | 5208707 |  |  | Goiás |  |  | 52 |  |  |
| João Pessoa |  |  | 2507507 |  |  | Paraíba |  |  | 25 |  |  |
| Macapá |  |  | 1600303 |  |  | Amapá |  |  | 16 |  |  |
| Maceió |  |  | 2704302 |  |  | Alagoas |  |  | 27 |  |  |
| Manaus |  |  | 1302603 |  |  | Amazonas |  |  | 13 |  |  |

Pág. 171 / 232


<!-- página 172 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  | Município |  |  | código |  |  | Estado |  |  | código |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Natal |  |  | 2408102 |  |  | Rio Grande do Norte |  |  | 24 |  |  |
| Palmas |  |  | 1721000 |  |  | Tocantins |  |  | 17 |  |  |
| Porto Alegre |  |  | 4314902 |  |  | Rio Grande do Sul |  |  | 43 |  |  |
| Porto Velho |  |  | 1100205 |  |  | Rondônia |  |  | 11 |  |  |
| Recife |  |  | 2611606 |  |  | Pernambuco |  |  | 26 |  |  |
| Rio Branco |  |  | 1200401 |  |  | Acre |  |  | 12 |  |  |
| Rio de Janeiro |  |  | 3304557 |  |  | Rio de Janeiro |  |  | 33 |  |  |
| Salvador |  |  | 2927408 |  |  | Bahia |  |  | 29 |  |  |
| São Luís |  |  | 2111300 |  |  | Maranhão |  |  | 21 |  |  |
| São Paulo |  |  | 3550308 |  |  | São Paulo |  |  | 35 |  |  |
| Teresina |  |  | 2211001 |  |  | Piauí |  |  | 22 |  |  |
| Vitória |  |  | 3205309 |  |  | Espírito Santo |  |  | 32 |  |  |

Informar o código 9999999 e o nome do município “EXTERIOR” para as operações que envolvam localidades do exterior.

Quando a operação envolver regiões administrativas (Ex. Cidades-satélites do DF), deve ser considerado o município sede como localidade da operação.

2.1 Validação do Código de Município O Código de Município do IBGE tem a composição que segue:

• Composição: UUNNNND • Onde: UU = Código da UF do IBGE NNNN = Número de ordem dentro da UF; D = Dígito de Controle módulo 10 Validação possível:

• Extensão máxima: 7 dígitos; • Extensão mínima: 7 dígitos; • Código da UF: deve ser válido, conforme Tabela de UF do IBGE; • Número de ordem dentro da UF: não pode ser zero; • Dígito de Controle: módulo 10 (pesos 2 e 1) Obs 1: Considerar a soma dos algarismos no somatório dos produtos dos pesos. Ou seja, se o produto for superior a 9 os dois algarismos devem ser somados. Obs 2: Se o resto da divisão for zero, considerar o dígito verificador igual a zero.

2.2 Exemplo de Cálculo do Dígito de Controle do Código de Município Exemplo 1: Código Município IBGE = 355030 D (Município de São Paulo)

| A. CÓDIGO MUN | 3 | 5 | 5 | 0 | 3 | 0 |
| --- | --- | --- | --- | --- | --- | --- |

Pág. 172 / 232


<!-- página 173 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| B. PESOS | 1 | 2 | 1 | 2 | 1 | 2 |
| --- | --- | --- | --- | --- | --- | --- |
| C. PONDERAÇÃO (A * B) | 3 | 10 | 5 | 0 | 3 | 0 |
| D. SOMA ALGARISMOS | 3 | 1 | 5 | 0 | 3 | 0 |

O somatório da soma dos algarismos é: 3 + 1 + 5 + 0 + 3 + 0 = 12 Dividindo o somatório por 10 teremos: 12 / 10 = 1, com um resto valendo 2 O dígito verificador é: DV = 10 – (resto da divisão), portanto 10 – 2 = 8 Neste caso, o Dígito Verificador = 8 Exemplo 2: Código Município IBGE = 211130 D (Município de São Luís)

| A. CÓDIGO MUN | 2 | 1 | 1 | 1 | 3 | 0 |
| --- | --- | --- | --- | --- | --- | --- |
| B. PESOS | 1 | 2 | 1 | 2 | 1 | 2 |
| C. PONDERAÇÃO (A * B) | 2 | 2 | 1 | 2 | 3 | 0 |
| D. SOMA ALGARISMOS | 2 | 2 | 1 | 2 | 3 | 0 |

O somatório da soma dos algarismos é: 2 + 2 + 1 + 2 + 3 + 0 = 10 Dividindo o somatório por 10 teremos: 10 / 10 = 1, com um resto valendo 0 O dígito verificador é: DV = 10 – (resto da divisão), portanto 10 – 0 = 10 Neste caso, o Dígito Verificador = 0 O código de Município do IBGE dos seguintes Municípios tem o DV - dígito verificador inválido:

• 4305871 - Coronel Barros/RS; • 2201919 - Bom Princípio do Piauí/PI; • 2202251 - Canavieira /PI; • 2201988 - Brejo do Piauí/PI; • 2611533 – Quixaba/PE; • 3117836 - Cônego Marinho/MG; • 3152131 - Ponto Chique/MG; • 5203939 - Buriti de Goiás/GO; • 5203962 – Buritinópolis/GO; As aplicações dos Estados e dos emissores devem utilizar os códigos de município do IBGE sem validação do DV – dígito verificador, da mesma forma como consta da tabela de código de município do IBGE.

3. Tabela de Código de País do BACEN

Para o preenchimento dos campos de códigos de países deve ser utilizada a Tabela de País do Banco Central do Brasil, disponível em:

http://www.bcb.gov.br/Rex/TabPaises/Ftp/paises.txt Exemplo de codificação:

|  | País |  |  | código |  |  | País |  |  | código |  | País |  |  | código |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Brasil |  |  | 1058 |  |  | Espanha |  |  | 2453 |  |  | Estados Unidos |  | 2496 |  |  |
| Argentina |  |  | 0639 |  |  | França |  |  | 2755 |  |  | China, República Popular, |  | 1600 |  |  |

Pág. 173 / 232


<!-- página 174 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| Chile | 1589 | Itália | 3867 | Coréia, República da, | 1902 |
| --- | --- | --- | --- | --- | --- |
| Paraguai | 5860 | Portugal | 6076 | Formosa | 1619 |
| Uruguai | 8451 | Reino Unido | 6289 | Japão | 3999 |

3.1 Validação do Código de País Composição do Código de País:

• NNND • Onde: NNN = Número de ordem do Código do País; D = Dígito de Controle módulo 11. Validação possível:

• Extensão máxima: 4 dígitos; • Extensão mínima: 2 dígitos; • Dígito de Controle: módulo 11, pesos 2 a 9 Obs.: Se o resto da divisão for zero ou 1, considerar o dígito verificador igual a zero.

3.2 Exemplo de Cálculo do Dígito de Controle do Código de País

Exemplo 1 – Código País = 105 D (Brasil):

|  | A. CÓDIGO PAÍS |  |  | 1 |  |  | 0 |  |  | 5 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B. PESOS |  |  | 4 |  |  | 3 |  |  | 2 |  |  |
| C. PRODUTOS (A * B) |  |  | 4 |  |  | 0 |  |  | 10 |  |  |

O somatório dos produtos é: 4 + 0 + 10 = 14 Dividindo o somatório por 11 teremos: 14 / 11 = 1, com resto valendo 3 Considerar: 11 – (resto da divisão), portanto: 11 – 3 = 8 Neste caso, o Dígito Verificador = 8 Exemplo 2 – Código País = 586 D (Paraguai):

|  | A. CÓDIGO PAÍS |  |  | 5 |  |  | 8 |  |  | 6 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B. PESOS |  |  | 4 |  |  | 3 |  |  | 2 |  |  |
| C. PRODUTOS (A * B) |  |  | 20 |  |  | 24 |  |  | 12 |  |  |

O somatório dos produtos é: 20 + 24 + 12 = 56 Dividindo o somatório por 11 teremos: 56 / 11 = 5, com resto valendo 1 Considerar: 11 – (resto da divisão), portanto: 11 – 1 = 10 Neste caso, o Dígito Verificador = 0 O código de País do BACEN dos seguintes países tem o DV - dígito verificador inválido:

• 1504 -GUERNSEY, ILHA DO CANAL (INCLUI ALDERNEY E SARK); • 1508 -JERSEY, ILHA DO CANAL; • 4525 -MADEIRA, ILHA DA; • 3595 -MAN, ILHA DE; • 4985 –MONTENEGRO;

Pág. 174 / 232


<!-- página 175 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• 6781 -SAINT KITTS E NEVIS; • 7370 – SERVIA; As aplicações dos Estados e dos emissores devem utilizar os códigos de País do BACEN sem validação do DV – dígito verificador, da mesma forma que consta da tabela de código de país do BACEN.

Pág. 175 / 232


<!-- página 176 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Pág. 176 / 232


<!-- página 177 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Anexo X – Manual de Contingência

Projeto Nota Fiscal Eletrônica

Manual de Emissão da NF-e em Contingência

Versão 1.01

Março 2009

Pág. 177 / 232


<!-- página 178 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Controle de Versões

|  | Versão |  |  | Data |  |
| --- | --- | --- | --- | --- | --- |

1.00 03/03/2009 – SP 1.01 11/03/2009 – ENCAT PE

Pág. 178 / 232


<!-- página 179 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Identificação e vigência do Manual

|  | Versão do manual |  |  | 1.01 |  |
| --- | --- | --- | --- | --- | --- |
|  | Data de divulgação do manual |  |  | Março/2009 |  |
|  | Pacote de liberação de Schemas XML |  |  | PL_DPEC_101 |  |
|  | Data de início de vigência no ambiente de homologação |  |  | 21/12/08 |  |
|  | Data de início de vigência no ambiente de produção |  |  | 19/01/09 |  |

Versões de leiautes do PL_DPEC_101

|  | Leiaute |  |  | versão |  |  | Schema XML |  |  | Observação |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| consDPEC |  |  | 1.01 |  |  | consDPEC_v1.01.xsd |  |  | Mensagem de consulta de DPEC registrado |  |  |
| envDPEC |  |  | 1.01 |  |  | envDPEC_v1.01.xsd |  |  | Mensagem de envio de DPEC |  |  |
| leiauteDPEC |  |  | 1.01 |  |  | leiauteDPEC_v1.00.xsd |  |  | Repositório de tipos utilizados no pacote |  |  |
| retDPEC |  |  | 1.01 |  |  | retDPEC_v1.00.xsd |  |  | Mensagem de retorno de processamento da DPEC |  |  |
| retConsDPEC |  |  | 1.01 |  |  | retConsDPEC_v1.00.xsd |  |  | Mensagem de retorno da consulta de DPEC registrado |  |  |
| xmldsig-core-schema |  |  | 1.01 |  |  | xmldsig-core-schema_v1.01.xsd |  |  | Schema da assinatura digital |  |  |

Pág. 179 / 232


<!-- página 180 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

1. Introdução Este documento tem o objetivo de orientar a emissão de NF-e em contingência, descrever e distinguir os diversos tipos de emissão em contingência, destacar as diferenças entre os dois tipos de formulários de segurança empregados para a impressão do DANFE e, especificamente, estabelecer as especificações e critérios técnicos necessários para implementação da modalidade Contingência Eletrônica da NF-e com o registro prévio do resumo da Nota Fiscal Eletrônica no Ambiente Nacional por meio de do envio da Declaração Prévia de Emissão em Contingência – DPEC para o Sistema de Contingência Eletrônica - SCE. Este documento substituiu o Manual de Contingência – Contribuinte – v 6.0.2 e o Manual do Sistema de Contingência Eletrônica – DPEC – versão 1.00 de 25/08/2008.

Pág. 180 / 232


<!-- página 181 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

2. Modelo Operacional de emissão da Nota Fiscal Eletrônica - NF-e O Projeto da NF-e é baseado no conceito de documento fiscal eletrônico: um arquivo eletrônico com as informações fiscais da operação comercial que tenha a assinatura digital do emissor. A validade de uma NF-e e do respectivo DANFE está condicionada à existência de uma autorização de uso da Nota Fiscal Eletrônica NF-e concedida pela Secretaria de Fazenda de localização do emissor ou pelo órgão por ela designado para autorizar a NF-e em seu nome, como são os casos da SEFAZ Virtual do Ambiente Nacional, da SEFAZ Virtual do Rio Grande do Sul e do Sistema de Contingência do Ambiente Nacional - SCAN. A obtenção da autorização de uso da NF-e é um processo que envolve diversos recursos de infra- estrutura, hardware e software. O mau funcionamento ou a indisponibilidade de qualquer um destes recursos pode prejudicar o processo de autorização da NF-e, com reflexos nos negócios do emissor da NF-e que fica impossibilitado de obter a prévia autorização de uso da NF-e exigida na legislação para a emissão do DANFE para acompanhar a circulação da mercadoria. A alta disponibilidade é uma das premissas básicas do sistema da NF-e e os sistemas de recepção de NF-e das UF foram construídos para funcionar em regime de 24x7, contudo, existem diversos outros componentes do sistema que podem apresentar falhas e comprometer a disponibilidade dos serviços, exigindo alternativas de emissão da NF-e em contingência. Atualmente existem as seguintes modalidades de emissão de NF-e:

a) Normal – é o procedimento padrão de emissão da NF-e com transmissão da NF-e para a

Secretaria de Fazenda de origem do emissor para obter a autorização de uso, o DANFE será impresso em papel comum após o recebimento da autorização de uso da NF-e;

Pág. 181 / 232


<!-- página 182 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

b) FS - Contingência com uso do Formulário de Segurança – é a alternativa mais simples

para a situação em que exista algum impedimento para obtenção da autorização de uso da NF-e, como por exemplo, um problema no acesso à internet ou a indisponibilidade da SEFAZ de origem do emissor. Neste caso, o emissor pode optar pela emissão da NF-e em contingência com a impressão do DANFE em Formulário de Segurança. O envio das NF-e emitidas nesta situação para SEFAZ de origem será realizado quando cessarem os problemas técnicos que impediam a sua transmissão. Somente as empresas que possuam estoque de Formulário de Segurança poderão utilizar este impresso fiscal para a emissão do DANFE, pois o Convênio ICMS 110/08 criou o impresso fiscal denominado Formulário de Segurança para impressão de Documento Auxiliar do Documento Fiscal eletrônico – FS-DA, não sendo mais possível a aquisição do Formulário de Segurança – FS para impressão do DANFE, a partir de 1º de agosto de 2009; c) FS-DA - Contingência com uso do Formulário de Segurança para impressão de

Documento Auxiliar do Documento Fiscal eletrônico – FS-DA – é um modelo operacional similar ao modelo operacional da contingência com uso de Formulário de Segurança – FS, A única diferença é a substituição do FS pelo FS-DA. O FS-DA foi criado para aumentar a capilaridade dos pontos de venda do Formulário de Segurança com a criação da figura do estabelecimento distribuidor do FS-DA que poderá adquirir FS-DA dos fabricantes para distribuir para os emissores de NF-e de sua região; d) SCAN – Sistema de Contingência do Ambiente Nacional – é a alternativa de emissão da

NF-e em contingência com transmissão da NF-e para o Sistema de Contingência do Ambiente Nacional (SCAN), nesta modalidade de contingência o DANFE pode ser impresso em papel comum e não existe necessidade de transmissão da NF-e para SEFAZ de origem quando cessarem os problemas técnicos que impediam a transmissão. Além do uso de série específica reservada para o SCAN (série 900-999), o Sistema de Contingência do Ambiente Nacional depende de ativação da SEFAZ de origem, o que significa dizer que o SCAN só entra em operação quando a SEFAZ de origem estiver com problemas técnicos que impossibilitam a recepção da NF-e; e) DPEC – Declaração Prévia de Emissão em Contingência – é alternativa de emissão de

NF-e em contingência com o registro prévio do resumo das NF-e emitidas. O registro prévio das NF-e permite a impressão do DANFE em papel comum. A validade do DANFE está condicionada à posterior transmissão da NF-e para a SEFAZ de Origem.

Pág. 182 / 232


<!-- página 183 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

2.1 Modalidades de Emissão de NF-e O AJUSTE SINIEF 07/05 e as legislações específicas de cada UF disciplinam e detalham as modalidades de emissão de NF-e que serão descritos de forma simplificada a seguir. Em um cenário de falha que impossibilite a emissão da NF-e na modalidade normal, o emissor deve escolher a modalidade de emissão de contingência que lhe for mais conveniente, ou até mesmo aguardar a normalização da situação para voltar a emitir a NF-e na modalidade normal, caso a emissão da NF-e não seja premente. Como não existe precedência ou hierarquia nas modalidades de emissão da NF-e em contingência, o emissor pode adotar uma, algumas ou todas as modalidades que tiver à sua disposição, ou não adotá-las.

2.1.1 Emissão Normal O processo de emissão normal é a situação desejada e mais adequada para o emissor, pois é a situação em que todos os recursos necessários para a emissão da NF-e estão operacionais e a autorização de uso da NF-e é concedida normalmente pela SEFAZ. Nesta situação a emissão das NF-e é realizada normalmente com a impressão do DANFE em papel comum, após o recebimento da autorização de uso da NF-e.

Pág. 183 / 232


<!-- página 184 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

2.1.2 Contingência em Formulário de Segurança - FS A contingência com o uso do formulário de segurança é o processo mais simples de implementar, sendo o processo de contingência que tem a menor dependência de recursos de infra-estrutura, hardware e software para ser utilizado. Sendo identificada a existência de qualquer incidente que prejudique ou impossibilite a transmissão das NF-e e/ou obtenção da autorização de uso da SEFAZ, a empresa pode adotar a Contingência com formulário de segurança que requer os seguintes procedimentos do emissor:

• alterar o campo tpEmis para “2”; • informar o motivo de entrada em contingência com data, hora com minutos e segundos do seu início, que devem ser impressas no DANFE; • regerar o XML da NF-e; • impressão de pelo menos duas vias do DANFE em formulário de segurança constando no corpo a expressão “DANFE em Contingência - impresso em decorrência de problemas técnicos”, tendo as vias a seguinte destinação: I - uma das vias permitirá o trânsito das mercadorias e deverá ser mantida em arquivo pelo destinatário pelo prazo estabelecido na legislação tributária para a guarda de documentos fiscais; II - outra via deverá ser mantida em arquivo pelo emitente pelo prazo estabelecido na legislação tributária para a guarda dos documentos fiscais. • transmitir as NF-e imediatamente após a cessação dos problemas técnicos que impediam a transmissão da NF-e, observando o prazo limite de transmissão na legislação; • tratar as NF-e transmitidas por ocasião da ocorrência dos problemas técnicos que estão pendentes de retorno.

Nota: Esta alternativa de contingência poderá ser utilizada até o término do estoque de Formulários de Segurança – FS autorizados, mediante PAFS, até 31/07/09,, desde que o Formulário de Segurança – FS tenha tamanho A4 e seja lavrado termo no livro RUDFTO, conforme dispõe a cláusula décima segunda do Convênio ICMS 110/08, a seguir transcrito:

Pág. 184 / 232


<!-- página 185 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

“Cláusula décima segunda Os formulários de segurança, obtidos em conformidade com o Convênio ICMS 58/95 e Ajuste SINIEF 07/05, em estoque, poderão ser utilizados pelo contribuinte credenciado como emissor de documento fiscal eletrônico, para fins de impressão dos documentos auxiliares dos documentos eletrônicos relacionados no § 1º da cláusula primeira, desde que:

I - o formulário de segurança tenha tamanho A4 para todas as vias;

II - seja lavrado, previamente, termo no livro Registro de Uso de Documentos Fiscais e Termos de Ocorrência - RUDFTO, modelo 6, contendo as informações de numeração e série dos formulários e, quando se tratar de formulários de segurança obtidos por regime especial, na condição de impressão autônomo, a data da opção pela nova finalidade.

Parágrafo único. Os formulários de segurança adquiridos na condição de impressor autônomo e que tenham sido destinados para impressão de documentos auxiliares de documentos fiscais eletrônicos, nos termos do item II acima, somente poderão ser utilizados para impressão de documentos auxiliares de documentos fiscais eletrônicos.”

Pág. 185 / 232


<!-- página 186 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

2.1.3

2.1.4 Contingência SCAN O Sistema de Contingência do Ambiente Nacional – SCAN é administrada pela Receita Federal do Brasil que pode assumir a recepção e autorização das NF-e de qualquer unidade da federação, quando solicitado pela UF interessada. O SCAN somente tratará NF-e emitidas com numeração nas séries 900 a 999, inclusive. Esta regra aplica-se a todos os serviços (autorização, cancelamento, inutilização e consulta situação da NF-e). Com esta restrição elimina-se a possibilidade de que, após a recuperação de uma falha, uma mesma NF-e tenha sido autorizada pelo SCAN e pela SEFAZ origem. Da mesma forma, a SEFAZ origem não autorizará, cancelará ou inutilizará numeração de NF-e nestas séries reservadas ao SCAN. A exceção a esta regra é o serviço de consulta à situação da NF-e, uma vez que a SEFAZ origem poderá responder à consulta de situação das NF-e das séries 900-999 que estejam em sua base de dados. A recepção das NF-e pelo SCAN é ativado pela UF interessada e uma vez acionada passa a recepcionar as NF-e de série 900 a 999 dos emissores credenciados para emitir NF-e na UF. Eventualmente um emissor credenciado recentemente pode não estar autorizado a emitir NF-e no SCAN caso o Cadastro Nacional de Emissores não tenha sido atualizado pela UF interessada. Ocorrendo a indisponibilidade, a SEFAZ origem acionará o SCAN para que ative o serviço de recepção e autorização de NF-e em seu lugar. Finda a indisponibilidade, a SEFAZ origem acionará novamente o SCAN, agora para desativar o serviço. A desativação do serviço de recepção e autorização de NF-e pelo SCAN será precedida por um período de 15 minutos, em que ambos os ambientes estarão simultaneamente disponíveis, de forma a minimizar o impacto da mudança para o Contribuinte. Inicialmente, o acionamento para ativação/desativação será baseado em interação humana, entre a operação da SEFAZ origem e a operação do SCAN. Apenas o serviço de recepção e autorização de NF-e pelo SCAN seguirá a sistemática de ativação/desativação. Os demais serviços (cancelamento, inutilização, consulta status de NF-e e consulta status do serviço) ficarão permanentemente ativos. Com isso o Contribuinte poderá, a qualquer momento, executar os cancelamentos, inutilizações e consultas necessárias à manutenção da integridade da seqüência de numeração das emissões de NF-e nas séries reservadas ao SCAN.

Após a recuperação da falha pela SEFAZ origem, as NF-e recebidas pelo SCAN (séries 900 a 999) serão transmitidas pelo Ambiente Nacional para a SEFAZ origem, de forma que, como as demais NF-e, elas ficarão disponíveis para consulta nos dois ambientes. A contingência SCAN deverá ser ativada com maior freqüência nas situações em que a indisponibilidade da recepção de NF-e pela SEFAZ de origem seja previsível e de longa duração como é o caso das interrupções programadas para manutenção preventiva da infra-estrutura de recepção da SEFAZ de origem. A identificação de que o SCAN foi ativado pela SEFAZ será através do serviço Consulta ao Status do SCAN que poderá retornar os seguintes códigos de situação:

• 107 - Serviço em Operação; • 113 - SCAN será desabilitado para a UF às hh:mm; • 114 - SCAN desabilitado pela SEFAZ Origem;

Pág. 186 / 232


<!-- página 187 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

A empresa pode acionar o SCAN somente quando obtiver o “status 107 - Serviço em Operação”, devendo adotar os seguintes procedimentos:

• Identificação de que o SCAN foi acionado pela SEFAZ; • geração de novo arquivo XML da NF-e com o campo tpEmis alterado para “3”; • alteração da série da NF-e para a faixa de uso exclusivo do SCAN (900 a 999), a alteração da série implica na adoção da numeração em uso da série escolhida o que implica na alteração do número da NF-e também; • transmissão da NF-e para o SCAN e obtenção da autorização de uso; • impressão do DANFE em papel comum; • lavratura de termo circunstanciado no livro Registro de Documentos Fiscais e Termos de Ocorrência – RUDFTO, modelo 6, para registro da contingência, informando: I - o motivo da entrada em contingência; II - a data, hora com minutos e segundos do seu início e seu término; III - a numeração e série da primeira e da última NF-e geradas neste período; IV – identificar a modalidade de contingência utilizada. • tratamento dos arquivos de NF-e transmitidos antes da ocorrência dos problemas técnicos e que estão pendentes de retorno, cancelando aquelas NF-e autorizadas e que foram substituídas pela seriação do SCAN ou inutilizando a numeração de arquivos não recebidos ou processados.

Web Service do ambiente de Homologação do SCAN:

• https://hom.nfe.fazenda.gov.br/SCAN/NfeCancelamento2/NfeCancelamento2.asmx • https://hom.nfe.fazenda.gov.br/SCAN/NfeConsulta2/NfeConsulta2.asmx • https://hom.nfe.fazenda.gov.br/SCAN/NfeInutilizacao2/NfeInutilizacao2.asmx • https://hom.nfe.fazenda.gov.br/SCAN/NfeRecepcao2/NfeRecepcao2.asmx • https://hom.nfe.fazenda.gov.br/SCAN/NfeRetRecepcao2/NfeRetRecepcao2.asmx • https://hom.nfe.fazenda.gov.br/SCAN/NfeStatusServico2/NfeStatusServico2.asmx

Pág. 187 / 232


<!-- página 188 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Web Service do ambiente de produção do SCAN:

• https://www.scan.fazenda.gov.br/NfeCancelamento2/NfeCancelamento2.asmx • https://www.scan.fazenda.gov.br/NfeConsulta2/NfeConsulta2.asmx • https://www.scan.fazenda.gov.br/NfeInutilizacao2/NfeInutilizacao2.asmx • https://www.scan.fazenda.gov.br/NfeRecepcao2/NfeRecepcao2.asmx • https://www.scan.fazenda.gov.br/NfeRetRecepcao2/NfeRetRecepcao2.asmx • https://www.scan.fazenda.gov.br/NfeStatusServico2/NfeStatusServico2.asmx

2.1.5 Contingência Eletrônica com o uso da Declaração Prévia de Emissão em Contingência – SCE/DPEC O modelo de Contingência Eletrônica foi idealizado como alternativa que permita a dispensa do uso do formulário de segurança para impressão do DANFE e a não alteração da série e numeração da NF-e emitida em contingência. Esta modalidade de contingência é baseada no conceito de Declaração Prévia de Emissão em Contingência – DPEC, que contem as principais informações da NF-e que serão emitidas em contingência, que será prestada pelo emissor para SEFAZ.

<!-- figura d12c9ccb42bd -->

> **[Figura, página 188, descrita em texto a partir da imagem]**
>
> Fluxo: Sistema de Contingência Eletrônica – SCE – visão geral
>
> Participantes: **Emissor de NF-e**, **Sistema de Recepção de NF-e da SEFAZ** e **Sistema de Contingência Eletrônica**.
>
> 1. Emissor de NF-e → gera as NF-e.
> 2. NF-e → Sistema de Recepção de NF-e da SEFAZ: seta partida ao meio, "Impossibilidade de transmissão".
> 3. NF-e → DPEC: "Gerar DPEC".
> 4. DPEC → Sistema de Contingência Eletrônica: "Transmissão da DPEC ao SCE" (sobre a seta, desenhos de um celular com teclado, um celular e um telefone fixo).

Sistema de Contingência Eletrônica – SCE – visão geral

NF-e

Impossibilidade de transmissão

Sistema de Recepção de

Emissor de NF-e

NF-e da SEFAZ

Gerar DPEC

DPEC

Transmissão da DPEC ao SCE

Sistema de Contingência Eletrônica

A Contingência Eletrônica poderá ser adotada por qualquer emissor que esteja impossibilitado de transmissão e/ou recepção das autorizações de uso de suas NF-e, adotando os seguintes passos:

• alterar o tpEmis das NF-e que deseja emitir para “4”; • informar o motivo de entrada em contingência na NF-e com data, hora com minutos e segundos do seu início, que devem ser impressas no DANFE; • regerar as notas fiscais e os lotes de NF-e; • gerar o arquivo XML de Declaração Prévia de Emissão em Contingência – DPEC, com as seguintes informações das NF-e que compõe um lote de NF-e: o chave de acesso; o CNPJ ou CPF do destinatário; o UF de localização do destinatário; o Valor Total da NF-e; o Valor Total do ICMS; o Valor Total do ICMS retido por Substituição Tributária.

Pág. 188 / 232


<!-- página 189 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• completar o arquivo gerado com outras informações de controle como o CNPJ, a IE e a UF de localização do contribuinte emissor e assinar o arquivo com o certificado digital do seu emissor; • enviar o arquivo XML da DPEC para a Receita Federal do Brasil via Web Service ou via upload através de página WEB do Portal Nacional da NF-e; • impressão dos DANFE das NF-e que constam da DPEC enviado ao SCE em papel comum, constando no corpo a expressão “DANFE impresso em contingência - DPEC regularmente recebida pela Receita Federal do Brasil”, tendo as vias a seguinte destinação: I - uma das vias permitirá o trânsito das mercadorias e deverá ser mantida em arquivo pelo destinatário pelo prazo estabelecido na legislação tributária para a guarda de documentos fiscais; II - outra via deverá ser mantida em arquivo pelo emitente pelo prazo estabelecido na legislação tributária para a guarda dos documentos fiscais. • Adotar as seguintes providências, após a cessação dos problemas técnicos que impediam a transmissão da NF-e para UF de origem:

o transmitir as NF-e emitidas em Contingência Eletrônica para a SEFAZ de origem,

observando o prazo limite de transmissão na legislação; o tratar as NF-e transmitidas por ocasião da ocorrência dos problemas técnicos que

estão pendentes de retorno;

WS da DPEC do ambiente de homologação:

• https://hom.nfe.fazenda.gov.br/SCERecepcaoRFB/SCERecepcaoRFB.asmx • https://hom.nfe.fazenda.gov.br/SCEConsultaRFB/SCEConsultaRFB.asmx Página Web da DPEC do ambiente de homologação:

• https://hom.nfe.fazenda.gov.br/PORTAL/DPEC/ConsultaDPEC.aspx • https://hom.nfe.fazenda.gov.br/PORTAL/DPEC/UploadDPEC.aspx WS de DPEC do ambiente de produção:

Pág. 189 / 232


<!-- página 190 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• https://www.nfe.fazenda.gov.br/SCERecepcaoRFB/SCERecepcaoRFB.asmx • https://www.nfe.fazenda.gov.br/SCEConsultaRFB/SCEConsultaRFB.asmx Página Web da DPEC do ambiente de produção:

• https://www.nfe.fazenda.gov.br/portal/DPEC/ConsultaDPEC.aspx • https://www.nfe.fazenda.gov.br/portal/DPEC/UploadDPEC.aspx

2.1.6 Contingência em Formulário de Segurança para impressão de Documento Auxiliar de Documento Fiscal Eletrônico – FS-DA Este procedimento de contingência será adotado pelos emissores que adquirirem o Formulário de Segurança para impressão de Documento Auxiliar de Documento Fiscal – FS-DA, e substitui a contingência com o uso do formulário de segurança. Sendo identificada a existência de qualquer fator que prejudique ou impossibilite a transmissão das NF-e e/ou obtenção da autorização de uso da SEFAZ, a empresa pode acionar a Contingência com FS-DA, adotando os seguintes passos:

• alterar o campo tpEmis para “5”; • informar o motivo de entrada em contingência com data, hora com minutos e segundos do

seu início, que devem ser impressas no DANFE; • regerar o XML da NF-e; • imprimir o DANFE em pelo menos duas vias do FS-DA constando no corpo a expressão

“DANFE em Contingência - impresso em decorrência de problemas técnicos”, tendo as vias a seguinte destinação: I - uma das vias permitirá o trânsito das mercadorias e deverá ser mantida em arquivo pelo destinatário pelo prazo estabelecido na legislação tributária para a guarda de documentos fiscais; II - outra via deverá ser mantida em arquivo pelo emitente pelo prazo estabelecido na legislação tributária para a guarda dos documentos fiscais. • transmitir as NF-e imediatamente após a cessação dos problemas técnicos que impediam a

transmissão da NF-e, observando o prazo limite de transmissão na legislação; • tratar as NF-e transmitidas por ocasião da ocorrência dos problemas técnicos que estão

pendentes de retorno.

Pág. 190 / 232


<!-- página 191 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Pág. 191 / 232


<!-- página 192 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

2.1.7 Quadro Resumo das modalidades de emissão da NF-e A seguir resumimos os principais procedimentos necessários para adequar a NF-e para a modalidade de emissão desejada.

<!-- figura b1340ae0fab8 -->

> **[Figura, página 192, descrita em texto a partir da imagem]**
>
> Fluxo: Quadro resumo das modalidades de emissão da NF-e
>
> Todas partem de "Geração da NF-e" e terminam em "Despacho Mercadoria", que vem depois do DANFE.
>
> **Normal (`tpEmis=1`)**
>
> 1. Transmissão da NF-e
> 2. DANFE Papel comum
> 3. Despacho Mercadoria
>
> **Contingência em Formulário de Segurança (`tpEmis=2`)**
>
> 1. Alteração Tipo de Emissão
> 2. Regeração da NF-e
> 3. Daqui saem dois caminhos:
>    - DANFE FS → Despacho Mercadoria; e DANFE FS → Arquivar uma via
>    - Transmissão da NF-e
>
> **Contingência SCAN (`tpEmis=3`)**
>
> 1. Alteração Tipo de Emissão
> 2. Alteração Série e Número
> 3. Regeração da NF-e
> 4. Transmissão da NF-e SCAN
> 5. DANFE Papel comum
> 6. Despacho Mercadoria
>
> **Contingência Eletrônica (`tpEmis=4`)**
>
> 1. Alteração Tipo de Emissão
> 2. Regeração da NF-e
> 3. Daqui saem dois caminhos:
>    - Geração DPEC → Transmissão DPEC → DANFE Papel comum → Despacho Mercadoria; e DANFE Papel comum → Arquivar uma via
>    - Transmissão da NF-e
>
> **Contingência em Formulário de Segurança – FS-DA (`tpEmis=5`)**
>
> 1. Alteração Tipo de Emissão
> 2. Regeração da NF-e
> 3. Daqui saem dois caminhos:
>    - DANFE FS-DA → Despacho Mercadoria; e DANFE FS-DA → Arquivar uma via
>    - Transmissão da NF-e

2.2 Documento Auxiliar da Nota Fiscal Eletrônica - DANFE O DANFE é um documento fiscal auxiliar que tem a finalidade de acobertar a circulação da mercadoria e não se confunde com a NF-e da qual é mera representação gráfica. A sua validade está condicionada à existência da NF-e que representa devidamente autorizada na SEFAZ de origem. O DANFE deverá ser impresso em papel, exceto papel jornal, no tamanho mínimo A4 (210 x 297 mm) e máximo ofício 2 (230 x 330 mm), podendo ser utilizadas folhas soltas, formulário de segurança, Formulário de Segurança para Impressão de Documento Auxiliar de Documento Fiscal Eletrônico (FS-DA), formulário contínuo ou formulário pré-impresso. As folhas soltas, formulário contínuo ou formulário pré-impresso são considerados papel comum e a sua aquisição ou confecção não está sujeito ao controle do fisco como ocorre com o formulário de segurança que é um impresso fiscal com normas rígidas de aquisição, controle e utilização. 2.2.1 Formulários de Segurança para Impressão do DANFE Atualmente existem os seguintes tipos de formulários de segurança:

• Formulário de Segurança – FS:, disciplinado pelos Convênios ICMS 58/95 e 131/95;

Pág. 192 / 232


<!-- página 193 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• Formulário de Segurança para Impressão de Documento Auxiliar de Documento Fiscal Eletrônico - FS-DA: disciplinado pelo Convênio ICMS 110/08 e Ato COTEPE 35/08. O uso do formulário de segurança - FS será permitido apenas para consumir os estoques existentes, pois sua aquisição para impressão de DANFE não será mais autorizada a partir de 01/08/2009. O FS e o FS-DA podem ser fabricados por estabelecimento industrial gráfico previamente credenciado junto à COTEPE/ICMS, porém somente este último tem a possibilidade de ser distribuído através de estabelecimento gráfico credenciado como distribuidor junto à UF de interesse, mediante a obtenção de credenciamento, concedido por regime especial, Os formulários de segurança são confeccionados com requisitos de segurança com o objetivo de dificultar falsificação e fraudes. Estes requisitos são adicionados ou por ocasião da fabricação do papel de segurança produzido pelo processo "mould made"ou por ocasião da impressão no caso do FS fabricado com papel dotado de estampa fiscal, com recursos de segurança impressos. Assim, a legislação tributária permite o uso de formulários de segurança que atendam os seguintes requisitos:

• FS com Estampa Fiscal – impresso com calcografia com microtexto e imagem latente na

área reservado ao fisco, o impresso deverá ter fundo numismático com tinta reagente a produtos químicos combinado com as Armas da República;

• FS em Papel de Segurança - com filigrana (marca d’água) produzida pelo processo "mould

made", fibras coloridas e luminescentes, papel não fluorescente, microcápsulas de reagente químico e microporos que aumentem a aderência do toner ao papel. Todos os formulários de segurança terão o número de controle do formulário com numeração sequencial de 000.000.001 a 999.999.999 e seriação de "AA" a "ZZ", impresso no quadro reservado ao fisco. A identificação do formulário de segurança com calcografia é mais simples pela existência da estampa fiscal localizada no quadro reservado ao fisco e pelo fundo numismático com cor característica associada ao brasão das Armas da República no corpo do formulário. A diferenciação entre o FS e FS-DA produzidos por calcografia é estabelecida simultaneamente pela cor utilizada no fundo numismático, pela estampa fiscal, pelas Armas da República e pelo logotipo característico de formulário destinado a impressão de documento fiscal eletrônico. O FS tem o fundo numismático impresso na cor de tonalidade predominante esverdeada combinada com as Armas da República e estampa fiscal na cor azul pantone. O FS-DA tem o fundo numismático impresso na cor de tonalidade predominante Salmão pantone nº 155 combinada com as Armas da República ao lado do logotipo que caracteriza o Documento Auxiliar de Documento Fiscal Eletrônico e estampa fiscal na cor Vinho Pantone, conforme exemplos visualizados na figura abaixo.

Pág. 193 / 232


<!-- página 194 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura a45e3504ea28 -->

> **[Figura, página 194, descrita em texto a partir da imagem]**
>
> Modelo: formulário de segurança – exemplo e medidas do Modelo Paisagem
>
> Duas imagens lado a lado.
>
> **Esquerda:** nota fiscal antiga em formulário de segurança (digitalização): "NOTA FISCAL SÉRIE [ilegível]", SAÍDA marcada, blocos DESTINATÁRIO / REMETENTE, DADOS DO PRODUTO, DESCRIÇÃO DOS SERVIÇOS, CÁLCULO DO IMPOSTO, TRANSPORTADOR/VOLUMES TRANSPORTADOS, DADOS ADICIONAIS, RESERVADO AO FISCO, selo "ESTAMPA FISCAL - REPÚBLICA FEDERATIVA DO BRASIL", "SÉRIE BA", "Nº 442339329", códigos de barras no rodapé. Dados preenchidos (dado de exemplo) [ilegível].
>
> **Direita:**
>
> - Título: **Modelo Paisagem**.
> - Largura: **297 mm**.
> - Altura: **210 mm, (com 10 mm de área branca no rodapé)**.
> - Brasão de fundo: largura **Aprox. 77 mm**, altura **Proxim. 83 mm**.
> - Área da estampa fiscal no canto inferior direito: **85mm** × **40mm** (largura × altura), com "ESTAMPA FISCAL - REPÚBLICA FEDERATIVA DO BRASIL", "SÉRIE XX", "Nº 000000000".
> - Faixa de rodapé de **10mm**, com o quadro "IMPRESSÃO DE CÓDIGO DE BARRAS MODELO CÓD. 39, POR IMPRESSÃO ELETRÔNICA DE DADOS VARIÁVEIS" apontando para um código de barras.

Exemplo de FS Exemplo de FS-DA A identificação do formulário de segurança fabricado em papel de segurança não é tão evidente como é o formulário com calcografia, pois a primeira vista é um papel branco facilmente confundido com um papel comum. A distinção deste papel de segurança deve ser feito pela filigrana (marca d’água) existente no seu corpo; pela seriação composta por duas letras e numeração seqüencial de nove números aposta no espaço normalmente reservado ao fisco; pela impressão da identificação do adquirente e pelo códigos de barras impressos no rodapé inferior. O FS possui filigrana caracterizada com o brasão de Armas da República intercalada com a expressão “NOTA FISCAL”, enquanto que o FS-DA possui filigrana caracterizada pelo brasão das Armas da República intercalada com o logotipo do Documento Auxiliar de Documentos Fiscais Eletrônicos. Estas filigranas somente se tornam visíveis contra a luz, conformes exemplos e modelos reproduzidos nas figuras abaixo

| Ex. FS com os detalhes da filigrana que só é visível contra luz. No FS-DA teremos o logotipo do Documento Auxiliar de Documentos Fiscais Eletrônicos no lugar da expressão “NOTA FISCAL”. |  |
| --- | --- |

<!-- figura 8ba75e25615d -->

> **[Figura, página 194, descrita em texto a partir da imagem]**
>
> Modelo: foto de nota fiscal impressa em formulário de segurança
>
> Foto de "NOTA FISCAL SÉRIE [ilegível]", SAÍDA marcada, com os blocos usuais (destinatário, dados do produto, serviços, cálculo do imposto, transportador, dados adicionais, reservado ao fisco), "SÉRIE FA", "Nº 030367366", uma anotação manuscrita [ilegível] no canto inferior esquerdo e códigos de barras. Dados preenchidos [ilegível].
>
> Nesta foto aparece a marca d'água de fundo do papel (brasões e o texto "NOTA FISCAL" [?]).

<!-- figura 45c908cb0a27 -->

> **[Figura, página 194, descrita em texto a partir da imagem]**
>
> Modelo: foto de nota fiscal impressa em formulário de segurança
>
> Foto de "NOTA FISCAL SÉRIE [ilegível]", SAÍDA marcada, com os blocos usuais (destinatário, dados do produto, serviços, cálculo do imposto, transportador, dados adicionais, reservado ao fisco), "SÉRIE FA", "Nº 030367366", uma anotação manuscrita [ilegível] no canto inferior esquerdo e códigos de barras. Dados preenchidos [ilegível].

Pág. 194 / 232


<!-- página 195 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 4971cebf5a19 -->

> **[Figura, página 195, descrita em texto a partir da imagem]**
>
> Modelo: Marca "DA-e" do FS-DA
>
> Marca gráfica "DA-e": letras "DA" e um "e" dentro de uma elipse inclinada, sobre o mapa do Brasil, em tons de cinza.

Modelo da filigrana característica do papel de segurança exclusivo para o FS-DA

<!-- figura 09413891e8a5 -->

> **[Figura, página 195, descrita em texto a partir da imagem]**
>
> Modelo: fundo (marca d'água) do FS-DA, com medidas
>
> Padrão repetido alternando o Brasão da República (com "República Federativa do Brasil" e "15 de Novembro de 1889") e o logotipo "DA-e". Cotas em vermelho:
>
> - **Aprox. 128 mm**: distância horizontal entre brasões.
> - **Aprox. 75 mm**: distância vertical indicada entre os brasões de fileiras vizinhas.
> - **Aprox. 40 mm**: altura indicada à direita.
> - **Aprox. 128 mm**: distância vertical entre brasões.
> - **Aprox. 52 mm**: largura do logotipo DA-e.
> - **Aprox. 68 mm**: largura do brasão.

Modelo das dimensões e posicionamento das filigranas no papel de segurança para FS-DA 2.2.2 localização da Estampa Fiscal no FS -DA A estampa fiscal é impressa na área reservado ao fisco que está localizada no canto inferior direito do formulário de segurança. Nesta mesma área também é impresso a série e o número de controle do impresso, assim, o emissor deve tomar os cuidados necessários para que o recibo do canhoto de entrega não utilize o

Pág. 195 / 232


<!-- página 196 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

espaço de 40 mm x 85 mm do canto inferior do impresso, deslocando-o para a parte superior do formulário

<!-- figura 71e08af1e6c4 -->

> **[Figura, página 196, descrita em texto a partir da imagem]**
>
> Modelo: DANFE retrato impresso em formulário de segurança FS-DA (exemplo)
>
> Blocos de cima para baixo: canhoto de recebimento com quadro "NF-e Nº 000.000.001 SÉRIE: 100"; identificação do emitente, quadro **DANFE** ("Documento Auxiliar da Nota Fiscal Eletrônica", Saída 1 / Entrada 2, caixa "1", "Nº 000.000.001", "SÉRIE: 100", "Página 1 / 1") e código de barras da chave de acesso; natureza da operação (VENDA), inscrições e chave; DESTINATÁRIO/REMETENTE; FATURA; CÁLCULO DO IMPOSTO; TRANSPORTADOR/VOLUMES TRANSPORTADOS; DADOS DO PRODUTO (seis itens, produtos de pão [?]); CÁLCULO DO ISSQN; DADOS ADICIONAIS e reservado ao fisco. No canto inferior direito, o selo "ESTAMPA FISCAL - REPÚBLICA FEDERATIVA DO BRASIL", "SÉRIE XX", "Nº 000000000", e abaixo um código de barras. Os demais valores são [ilegível].

<!-- figura 96047a7be63b -->

> **[Figura, página 196, descrita em texto a partir da imagem]**
>
> Modelo: formulário de segurança FS-DA, Modelo Retrato (medidas)
>
> - Título: **Modelo Retrato**.
> - Largura: **210 mm**.
> - Altura: **297 mm (com 10 mm de área branca no rodapé)**.
> - Brasão de fundo (marca d'água) no centro: largura **Aprox. 77 mm**, altura **Proxim. 83 mm**.
> - Área da estampa fiscal no canto inferior direito: **85mm** de largura por **40mm** de altura, com "ESTAMPA FISCAL - REPÚBLICA FEDERATIVA DO BRASIL", "SÉRIE XX", "Nº 000000000".
> - Faixa de rodapé de **10mm**, com o quadro "IMPRESSÃO DE CÓDIGO DE BARRAS MODELO CÓD. 39, POR IMPRESSÃO ELETRÔNICA DE DADOS VARIÁVEIS" apontando para um código de barras.

Ex. de DANFE com recibo deslocado para a parte superior. Importante destacar que o FS-DA tem um código de barras com a identificação da sua origem e seu usuário pré-impresso no rodapé inferior, que deve ser preservado, pois será utilizado na fiscalização de trânsito. 2.2.3 Impressão do DANFE em Contingência com Formulário de Segurança Quando a modalidade emissão de contingência for baseada no uso de formulário de segurança, o DANFE deve ser impresso no mesmo tipo de formulário de segurança declarado no campo tpEmis da NF-e. Nos casos de contingência com uso de formulário de segurança, a impressão do DANFE em papel comum contraria a legislação e ocasiona graves conseqüências ao emitente, pelo descumprimento de obrigação acessória, caracterizando ainda a inidoneidade do DANFE para efeito de circulação da mercadoria e de escrituração e aproveitamento do crédito pelo seu destinatário. O formulário de segurança pode ser utilizado para impressão do DANFE em qualquer modalidade de emissão, contudo, o emissor deverá formalizar a opção pelo uso do formulário de segurança em todas as operações no livro Registro de Documentos Fiscais e Termos de Ocorrência – RUDFTO, modelo 6.

| Impressão do DANFE |  | Modalidade de emissão da NF-e |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  | Normal |  |  | FS |  |  | FS-DA |  |  | SCAN |  |  | DPEC |  |

Pág. 196 / 232


<!-- página 197 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| em papel comum |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| em FS (Convênio ICMS 58/57) |  |  |  |  |  |
| em FS-DA (Convênio ICMS 110/08) |  |  |  |  |  |
| DANFE regular / DANFE irregular / DANFE regular, mas requer opção do emissor |  |  |  |  |  |

2.3 Ações que devem ser tomadas após a recuperação da falha A emissão de NF-e em contingência é um procedimento de exceção e existem algumas ações que devem ser tomadas após a recuperação da falha, a principal delas é a transmissão das NF-e emitidas em contingência para que sejam autorizadas.

2.3.1 Registro da Contingência no RUDFTO Qualquer que seja a hipótese de contingência, é necessário lavrar termo circunstanciado no livro Registro de Documentos Fiscais e Termos de Ocorrência – RUDFTO, modelo 6, para registro da contingência, informando:

I - o motivo da entrada em contingência; II - a data, hora com minutos e segundos do seu início e seu término; III - a numeração e série da primeira e da última NF-e geradas neste período; IV – identificar a modalidade de contingência utilizada.

2.3.2 Transmissão das NF-e emitidas em Contingência As notas fiscais emitidas em contingência FS, FS-DA e DPEC devem ser transmitidas imediatamente após a cessação dos problemas técnicos que impediam a transmissão da NF-e, observando o prazo limite de transmissão estabelecido na legislação. As NF-e emitidas no SCAN não precisam ser transmitidas para a SEFAZ de origem.

2.3.3 Rejeição de NF-e emitidas em Contingência Caso ocorra a rejeição de alguma NF-e emitida em contingência, o contribuinte deverá: I - gerar novamente o arquivo com a mesma numeração e série, sanando a irregularidade desde que não se altere:

a) as variáveis que determinam o valor do imposto tais como: base de cálculo, alíquota, diferença de preço, quantidade, valor da operação ou da prestação;

b) a correção de dados cadastrais que implique mudança do remetente ou do destinatário;

c) a data de emissão ou de saída;

II - solicitar Autorização de Uso da NF-e;

III - imprimir o DANFE correspondente à NF-e autorizada, no mesmo tipo de papel utilizado para imprimir o DANFE original;

Pág. 197 / 232


<!-- página 198 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

IV - providenciar, junto ao destinatário, a entrega da NF-e autorizada bem como do novo DANFE impresso nos termos do item III, caso a geração saneadora da irregularidade da NF-e tenha promovido alguma alteração no DANFE.

2.3.4 NF-e Pendentes de Retorno Quando ocorrer uma falha, seja ela no ambiente do Contribuinte, no ambiente da SEFAZ origem ou no ambiente do SCAN, há a probabilidade de existirem NF-e transmitidas pelo contribuinte e para as quais ele ainda não obteve o resultado do processamento. Estas NF-e são denominadas de “NF-e Pendentes de Retorno”. As NF-e Pendentes de Retorno podem não ter sido recebidas pela SEFAZ origem, estar na fila aguardando processamento, estar em processamento ou o processamento pode já ter sido concluído. Caso a falha tenha ocorrido na SEFAZ origem, ao retornar à operação normal, é possível que as NF-e que estavam em processamento sejam perdidas, e que as que estavam na fila tenham o seu processamento concluído normalmente. Cabe à aplicação do contribuinte tratar adequadamente a situação das NF-e Pendentes de Retorno e executar, imediatamente após o retorno à operação normal, as ações necessárias à regularização da situação destas NF-e, a saber:

a) Cancelar as NF-e Pendentes de Retorno que tenham sido autorizadas pela SEFAZ origem, mas que

tiveram as operações comerciais correspondentes registradas em NF-e emitidas em contingência.

b) Inutilizar a numeração das NF-e Pendentes de Retorno que não foram autorizadas ou denegadas.

Pág. 198 / 232


<!-- página 199 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

3. Arquitetura do Sistema Eletrônico de Contingência 3.1 Modelo Conceitual do SCE O Sistema de Contingência Eletrônica – SCE é o modelo de registro de Declaração Prévia de Emissão em Contingência - DPEC emitida pelo Emissor de NF-e em contingência. Esta modalidade de contingência prevê a elaboração de uma Declaração Prévia de Emissão em Contingência - DPEC que contem os resumos das NF-e emitidas pelo interessado e a emissão do DANFE em papel comum sem alteração da série da NF-e. Como a DPEC é um resumo das NF-e, o seu tamanho é bastante reduzido em comparação com a NF-e, sendo viável a transmissão para o Web Service do SCE por acesso discado ou através de upload em página WEB do Portal Nacional da NF-e (Ambiente Nacional). A opção de upload de arquivo é interessante por dispensar a exigência de uma aplicação cliente para consumir o Web Service, permitindo a transmissão da DPEC de qualquer equipamento que tenha acesso a Internet via browser. A consulta da DPEC existente no Sistema de Contingência Eletrônica – SCE poderá ser feita através de Web Service pelo emissor. A consulta pela chave de acesso da NF-e deverá disponibilizar as informações básicas da NF-e dando uma maior segurança para todos os envolvidos no processo de emissão da NF-e. 3.2 Padrões Técnicos

3.2.1 Padrão de documento XML

a) Padrão de Codificação

A especificação do documento XML adotada é a recomendação W3C para XML 1.0, disponível em www.w3.org/TR/REC-xml e a codificação dos caracteres será o UTF-8, assim todos os documentos XML serão iniciados com a seguinte declaração: &lt;?xml version="1.0" encoding="UTF-8"?&gt; OBS: Lembrando que cada arquivo XML somente poderá ter uma única declaração &lt;?xml version="1.0" encoding="UTF-8"?&gt;. Nas situações em que um documento XML pode conter outros documentos XML, como ocorre com o documento XML de retorno da DPEC, deve-se tomar o cuidado para que exista uma única declaração no início do arquivo.

b) Declaração namespace

O documento XML deverá ter uma única declaração de namespace no elemento raiz do documento com o seguinte padrão: &lt;envDPEC xmlns=”http://www.portalfiscal.inf.br/nfe” &gt; (exemplo para o XML de envio da DPEC)

O uso de declaração namespace diferente do padrão estabelecido é vedado.

A declaração do namespace da assinatura digital deverá ser realizada na própria tag &lt;Signature&gt;, conforme exemplo abaixo.

Pág. 199 / 232


<!-- página 200 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Cada documento XML deverá ter o seu namespace individual em seu elemento raiz. No caso específico do arquivo de retorno da DPEC, a DPEC enviada e o arquivo de retorno terão seu namespace individual, para possibilitar que a extração da DPEC enviada da mensagem de retorno se necessário. Segue abaixo um exemplo:

&lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;loteRFBNFe xmlns="http://www.portalfiscal.inf.br/nfe" versao="1.00"&gt; &lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe"&gt; &lt;infNFe Id="NFe31060243816719000108650000000010001234567890" versao="1.01"&gt; ... &lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#"&gt; …

&lt;/NFe&gt; &lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe"&gt; &lt;infNFe Id="NFe31060243816719000108650000000010011234567900" versao="1.01"&gt; ... &lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#"&gt; …

&lt;/NFe&gt; &lt;NFe xmlns="http://www.portalfiscal.inf.br/nfe"&gt; &lt;infNFe Id="NFe31060243816719000108650000000010021234567916" versao="1.01"&gt; ... &lt;Signature xmlns="http://www.w3.org/2000/09/xmldsig#"&gt; …

&lt;/NFe&gt; &lt;/loteRFBNFe&gt;

c) Prefixo de namespace

Não é permitida a utilização de prefixos de namespace. Essa restrição visa otimizar o tamanho do arquivo XML. Assim, ao invés da declaração: &lt;NFe xmlns:nfe=http://www.portalfiscal.inf.br/nfe&gt; (exemplo para o XML de NF-e com prefixo nfe) deverá ser adotado a declaração: &lt;NFe xmlns =”http://www.portalfiscal.inf.br/nfe” &gt;

d) Validação de Schema Para garantir minimamente a integridade das informações prestadas e a correta formação dos arquivos XML, as mensagens XML deverão ser submetidas ao respectivo Schema XML (XSD – XML Schema Definition).

3.2.2 Padrão de Comunicação A comunicação será baseada em Web Services disponibilizados pelo Sistema de Contingência Eletrônica. O meio físico de comunicação utilizado será a Internet, com o uso do protocolo SSL versão 3.0, com autenticação mútua, que além de garantir um duto de comunicação seguro na Internet, permite a

Pág. 200 / 232


<!-- página 201 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

identificação do servidor e do cliente através de certificados digitais, eliminando a necessidade de identificação do usuário através de nome ou código de usuário e senha. O modelo de comunicação segue o padrão de Web Services definido pelo WS-I Basic Profile. A troca de mensagens entre os Web Services do Ambiente Nacional e o aplicativo da administração tributária interessada será realizada no padrão SOAP versão 1.2, com troca de mensagens XML no padrão Style/Enconding: Document/Literal. A chamada de diferentes Web Services do Sistema de Contingência Eletrônica é realizado com o envio de uma mensagem XML através do parâmetro sceDadosMsg. A versão do leiaute da mensagem XML contida no parâmetro sceDadosMsg será informado no elemento versaoDados do tipo string localizados no elemento sceCabecMsg do SOAP Header. Exemplo de uma mensagem requisição padrão SOAP:

&lt;?xml version="1.0" encoding="utf-8"?&gt; &lt;soap12:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap12="http://www.w3.org/2003/05/soap- envelope"&gt; &lt;soap12:Header&gt; &lt;sceCabecMsg xmlns="http://www.portalfiscal.inf.br/sce/wsdl/SCERecepcaoRFB"&gt; &lt;versaoDados&gt;string&lt;/versaoDados&gt; &lt;/sceCabecMsg&gt; &lt;/soap12:Header&gt; &lt;soap12:Body&gt; &lt;scRecepcaoDPEC xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/SCERecepcaoRFB"&gt; &lt;nfeDadosMsg&gt;xml&lt;/nfeDadosMsg&gt; &lt;/nfeRecepcaoDPEC&gt;

&lt;/soap12:Body&gt; &lt;/soap12:Envelope&gt;

Exemplo de uma mensagem de retorno padrão SOAP:

&lt;?xml version="1.0" encoding="utf-8"?&gt;

&lt;soap12:Envelope xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:soap12="http://www.w3.org/2003/05/soap- envelope"&gt; &lt;soap12:Header&gt; &lt;sceCabecMsg xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/SCERecepcaoRFB"&gt; &lt;versaoDados&gt;string&lt;/versaoDados&gt; &lt;/sceCabecMsg&gt; &lt;/soap12:Header&gt; &lt;soap12:Body&gt; &lt;sceRecepcaoDPECResponse xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/SCERecepcaoRFB"&gt; &lt;sceRecepcaoDPECResult&gt;xml&lt;/sceRecepcaoDPECResult&gt; &lt;/sceRecepcaoDPECResponse&gt; &lt;/soap12:Body&gt; &lt;/soap12:Envelope&gt;

3.2.3 Padrão de Certificado Digital O certificado digital utilizado no estabelecimento da conexão segura com autenticação mútua será emitido por Autoridade Certificadora credenciada pela Infra-estrutura de Chaves Públicas Brasileira – ICP-Brasil, tipo A1 ou A3, devendo conter o CNPJ da pessoa jurídica titular do certificado digital no campo otherName OID =2.16.76.1.3.3 e ter a extensão Extended Key Usage com permissão de "Autenticação Cliente".

Pág. 201 / 232


<!-- página 202 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

3.2.4 Resumo dos Padrões Técnicos A tabela a seguir resume os principais padrões de tecnologia utilizados:

3.3 Padrão de mensagens dos Web Services As chamadas dos Web Services disponibilizados pelo Ambiente Nacional e os respectivos resultados do processamento são realizadas através das mensagens com o seguinte padrão:

Padrão de Mensagem de chamada/retorno de Web Service

| versaoDados |  | Estrutura XML definida na documentação do Web Service |
| --- | --- | --- |

Elemento sceCabecMsg (SOAP Header) Área de dados (SOAP Body)

• versaoDados - versão do leiaute da estrutura XML informado na área de dados. • Área de Dados – estrutura XML variável definida na documentação do Web Service acessado.

3.3.1 Informação de controle e área de dados das mensagens A identificação da versão da mensagem XML submetida ao Web Service será realizada através do campo versaoDados informado no elemento sceCabecMsg do SOAP Header:

&lt;soap12:Header&gt; &lt;sceCabecMsg xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/SCERecepcaoRFB"&gt; &lt;versaoDados&gt;string&lt;/versaoDados&gt; &lt;/sceCabecMsg&gt; &lt;/soap12:Header&gt;

A informação armazenada na área de dados é um documento XML que deve atender o leiaute definido na documentação do Web Service acessado: &lt;soap12:Body&gt; &lt;sceRecepcaoDPECResponse xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/SCERecepcaoRFB"&gt; &lt;nfeRetornoMsg&gt;xml&lt;/nfeRetornoMsg&gt; &lt;/sceRecepcaoDPECResponse&gt; &lt;/soap12:Body&gt;

3.3.2 Validação da estrutura XML das Mensagens dos Web Services

Pág. 202 / 232


<!-- página 203 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

As informações são enviadas ou recebidas dos Web Services através de mensagens no padrão XML definido na documentação de cada Web Service. As alterações de leiaute e da estrutura de dados XML realizadas nas mensagens são controladas através da atribuição de um número de versão para a mensagem. Um Schema XML é uma linguagem que define o conteúdo do documento XML, descrevendo os seus elementos e a sua organização, além de estabelecer regras de preenchimento de conteúdo e de obrigatoriedade de cada elemento ou grupo de informação. A validação da estrutura XML da mensagem é realizada por um analisador sintático (parser) que verifica se a mensagem atende as definições e regras de seu Schema XML. Qualquer divergência da estrutura XML da mensagem em relação ao seu Schema XML, provoca um erro de validação do Schema XML. A primeira condição para que a mensagem seja validada com sucesso é que ela seja submetida ao Schema XML correto. Assim, os aplicativos clientes devem estar preparados para gerar as mensagens no leiaute em vigor, devendo ainda informar a versão do leiaute da estrutura XML da mensagem no campo versaoDados do elemento sceCabecMsg do SOAP Header. &lt;soap12:Header&gt; &lt;sceCabecMsg xmlns="http://www.portalfiscal.inf.br/nfe/wsdl/SCERecepcaoRFB"&gt; &lt;versaoDados&gt;1.00&lt;/versaoDados&gt; &lt;/sceCabecMsg&gt; &lt;/soap12:Header&gt;

3.3.3 Schemas XML das Mensagens dos Web Services Qualquer alteração de leiaute das mensagens dos Web Services implica na atualização do seu respectivo Schema XML. A identificação da versão dos Schemas será realizada com o acréscimo do número da versão no nome do arquivo precedida da literal ‘_v’, como segue: envDPEC_v1.00.xsd (Schema XML da mensagem de envio da DPEC, versão 1.00); leiauteDPEC_v10.15.xsd (Schema XML dos tipos básicos da DPEC, versão 10.15). A maioria dos Schemas XML do Sistema de Contingência Eletrônica utiliza as definições de tipos básicos ou tipos complexos que estão definidos em outros Schemas XML (ex.: leiauteDPEC_v1.00.xsd, etc.), nestes casos, a modificação de versão do Schema básico será repercutida no Schema principal. Por exemplo, o tipo numérico de 15 posições com 2 decimais é definido no Schema leiuateDPEC_v1.00.xsd, caso ocorra alguma modificação na definição deste tipo, todos os Schemas que utilizam este tipo básico devem ter a sua versão atualizada e as declarações “import” ou “include” devem ser atualizadas com o nome do Schema básico atualizado.

|  |  | Exemplo de Schema XML |  |  |
| --- | --- | --- | --- | --- |
|  | &lt;?xml version="1.0" encoding="UTF-8"?&gt; &lt;xs:schema xmlns:ds="http://www.w3.org/2000/09/xmldsig#" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns="http://www.portalfiscal.inf.br/nfe" targetNamespace="http://www.portalfiscal.inf.br/nfe" elementFormDefault="qualified" attributeFormDefault="unqualified"&gt; &lt;xs:import namespace="http://www.w3.org/2000/09/xmldsig#" schemaLocation="xmldsig-core- |  |  |  |

Pág. 203 / 232


<!-- página 204 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

schema_v1.01.xsd"/&gt; &lt;xs:include schemaLocation="leiauteDPEC_v1.00.xsd"/&gt; &lt;xs:element name="envDPEC"&gt; &lt;xs:annotation&gt; &lt;xs:documentation&gt;mensagem de envio de DPEC&lt;/xs:documentation&gt; &lt;/xs:annotation&gt; As modificações de leiaute das mensagens dos Web Services podem ser causadas por necessidades técnicas ou em razão da modificação de alguma legislação. As modificações decorrentes de alteração da legislação deverão ser implementadas nos prazos previstos no ato normativo que introduziu a alteração. As modificações de ordem técnica serão divulgadas pela Coordenação Técnica do ENCAT e poderão ocorrer sempre que se fizerem necessárias. 3.4 Versão dos Schemas

3.4.1 Liberação das versões dos Schemas para o WS do Sistema de Contingência Eletrônico Os schemas válidos para o WS do Sistema de Contingência Eletrônico serão disponibilizados no sítio nacional do Projeto (www.nfe.fazenda.gov.br), e serão liberados após autorização da Coordenação Técnica do Projeto. A cada nova liberação será disponibilizado um arquivo compactado contendo o conjunto de schemas a serem utilizados pelos emissores de NF-e para a geração dos arquivos XML. Este arquivo será denominado “Pacote de Liberação” e terá a mesma numeração da versão do Manual que lhe é compatível. Os pacotes de liberação serão identificados pelas letras “PL_SCE”, seguida do número da versão do Manual do Sistema de Contingência Eletrônica correspondente. Exemplificando: O pacote PL_SCE_1.00.zip representa o “Pacote de Liberação” de schemas do WS do Sistema de Contingência Eletrônica compatíveis com o Manual de Sistema de Contingência Eletrônica – versão 1.00. Os schemas XML das mensagens XML do projeto são identificados pelo seu nome, seguido da versão do respectivo schema. Assim, para o schema XML de “Envio de Declaração Prévia de Emissão em Contingência”, corresponderá um arquivo com a extensão “.xsd”, que terá o nome de “envDPEC_v9.99.xsd”, onde v9.99, corresponde à versão do respectivo schema. Para identificar quais os schemas que sofreram alteração em um determinado pacote liberado, deve- se comparar o número da versão do schema deste pacote com o do pacote anterior. Exemplificando:

| PACOTE | PL_ SCE_ 1.00.ZIP | PL_SCE_ 1.01.ZIP |
| --- | --- | --- |
| DATA LIBERAÇÃO | 01/09/2008 | 01/10/2009 |
| SCHEMAS | envDPEC_v1.00.xsd | envDPEC_v1.30.xsd |
|  | retDPEC_v1.00.xsd | retDPEC_v1.00.xsd |
|  | leiauteDPEC_v1.00.xsd | leiauteDPEC_v1.01.xsd |

3.4.2 Pacote de Liberação Preliminar

Pág. 204 / 232


<!-- página 205 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Após a divulgação de uma nova versão do Manual de Sistema de Contingência Eletrônica, será divulgado um pacote de liberação preliminar com vigência limitada até o início da fase de disponibilização do ambiente de homologação. Durante este período, os novos Schemas XML serão avaliados e testados para a identificação de eventuais falhas de implementação das alterações realizadas na nova versão do Manual de Sistema de Contingência Eletrônica. O PL preliminar será identificado com o acréscimo do literal ‘pre’ na identificação do pacote, como por exemplo: PL_SCE_1.00pre.zip.

3.4.3 Pacote de Liberação de Homologação e Pacote de Liberação definitivo Para o ambiente de homologação será divulgado um pacote de liberação de homologação identificado com o acréscimo da literal ‘hom’ na identificação do pacote, como por exemplo: PL_SCE_100hom.zip. A principal característica do pacote de liberação de homologação é seu uso estar restrito ao ambiente de homologação por aceitar somente mensagens XML com tpAmb=2-homologação. O pacote de liberação definitivo será divulgado na véspera da data de início da vigência do ambiente de produção.

3.4.4 Correção de Pacote de Liberação Em algumas situações pode surgir a necessidade de correção de um Schema XML por um erro de implementação de regra de validação, obrigatoriedade de campo, nome de tag divergente do definido no leiaute da mensagem, que não modifica a estrutura do Schema XML e nem exige a alteração dos aplicativos da SEFAZ. Nesta situação, divulgaremos um novo pacote de liberação com o Schema XML corrigido, sem modificar o número da versão do PL para manter a compatibilidade com o Manual de Sistema de Contingência Eletrônica vigente. A identificação dos pacotes mais recentes se dará com o acréscimo de letra minúscula do alfabeto, como por exemplo: PL_SCE_1.00a.ZIP, indicando que se trata da primeira versão corrigida do PL_SCE_1.00.ZIP

3.4.5 Divulgação de novos Pacotes de Liberação A divulgação de novos pacotes de liberação ou atualizações de pacote de liberação será realizada através da publicação de Notas Técnicas pela Coordenação do ENCAT com as informações necessárias para a implementação dos novos pacotes de liberação.

3.4.6 Controle de Versão O controle de versão de cada um dos schemas válidos para o WS do Sistema de Contingência Eletrônica compreende uma definição nacional sobre:

• qual a versão vigente (versão mais atualizada);

Pág. 205 / 232


<!-- página 206 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• quais são as versões anteriores ainda suportadas. Este controle de versões permite a adaptação dos sistemas de informática dos emissores em diferentes datas. Ou seja, alguns emissores poderão estar com uma versão de leiaute mais atualizada, enquanto outros poderão ainda estar operando com mensagens em um leiaute anterior. Mensagens recebidas com uma versão de leiaute não suportada serão rejeitadas com uma mensagem de erro específica na versão do leiaute de resposta mais recente em uso.

Pág. 206 / 232


<!-- página 207 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4. Web Services Os Web Services disponibilizam os serviços que serão utilizados pelos aplicativos dos emissores de NF-e que desejam emitir a NF-e em contingência pelo Sistema de Contingência Eletrônica. O mecanismo de utilização dos Web Services segue as seguintes premissas:

a) Será disponibilizado um Web Service por serviço, existindo um método para cada tipo de

serviço; b) O envio da solicitação e a obtenção do retorno serão realizados na mesma conexão através de

um único método. c) As URL dos Web Services serão publicadas no portal do Ambiente Nacional. Acessando a

URL pode ser obtido o WSDL (Web Services Description Language) de cada Web Service. d) O processo de utilização dos Web Services sempre é iniciado pelo emissor da NF-e enviando

uma mensagem nos padrões XML e SOAP, através do protocolo SSL com autenticação mútua. e) A ocorrência de qualquer erro na validação dos dados recebidos interrompe o processo com a

disponibilização de uma mensagem contendo o código e a descrição do erro.

Pág. 207 / 232


<!-- página 208 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.1 Serviço de Recepção de DPEC

O Serviço de Recepção de DPEC é o serviço oferecido pelo WS do Sistema de Contingência Eletrônica para atualização do repositório de Declaração Prévia de Emissão em Contingência - DPEC emitidos por emissores de NF-e que emitam NF-e pelo Sistema de Contingência Eletrônica.

4.1.1 Web Service – SCERecepcaoRFB

Recepção Sistema de Contingência Eletrônica

<!-- figura 94b3eb8aa11d -->

> **[Figura, página 208, descrita em texto a partir da imagem]**
>
> Fluxo: Recepção Sistema de Contingência Eletrônica (SCERecepcaoRFB)
>
> Participantes: **Emissor NF-e** (Cliente) e **Receita Federal do Brasil** (Web Service `SCERecepcaoRFB`, método `sceRecepcaoDPEC`, e Aplicação SCE, com o bloco "Recepção").
>
> 1. Cliente → Web Service `SCERecepcaoRFB`, método `sceRecepcaoDPEC`: Envio de Declaração Prévia de Emissão em Contingência
> 2. Web Service → Aplicação SCE, bloco "Recepção": `Proc.` (com um documento de entrada)
> 3. Aplicação SCE → Web Service: `Ret` (com um documento de retorno)
> 4. Web Service → Cliente: Retorno

Receita Federal do Brasil

Emissor NF-e

Web Service : SCERecepcaoRFB

| Envio de Declaração Prévia de Emissão em Contingência |  |
| --- | --- |
| Retorno |  |

Proc.

|  | Recepção |
| --- | --- |

sceRecepcaoDPEC

Ret

Cliente

Aplicação SCE

Função: serviço destinado à recepção de mensagens de envio de DPEC. Processo: síncrono. Método: sceRecepcaoDPEC

4.1.2 Leiaute Mensagem de Entrada Entrada: Estrutura XML com a Declaração Prévia Emissão em Contingência - DPEC Schema XML: envDPEC_v9.99.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AP01 | envDPEC | Raiz | - | - | - | - |  | TAG raiz |
| AP02 | versao | A | AP01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| AP03 | infDPEC | G | AP01 |  | 1-1 |  |  | Tag de grupo com Informações da Declaração Prévia de |
|  |  |  |  |  |  |  |  | Emissão em Contingência |
| AP04 | Id | E | AP03 | C | 1-1 | 14 |  | Grupo de Identificação da TAG a ser assinada. Informar com a literal “DPEC” + CNPJ do emissor. |
| AP05 | ideDec | G | AP03 |  | 1-1 | - |  | Grupo de Identificação do Declarante, deve ser informado |
|  |  |  |  |  |  |  |  | com os dados do emissor das NF-e emitidas em |
|  |  |  |  |  |  |  |  | contingência eletrônica |
| AP06 | cUF | E | AP05 | N | 1-1 | 2 |  | Código da UF do emitente do Documento Fiscal. Utilizar a Tabela do IBGE. |
| AP07 | tpAmb | E | AP05 | N | 1-1 | 1 |  | Identificação do Ambiente: 1 - Produção 2 - Homologação |

Pág. 208 / 232


<!-- página 209 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AP08 | verProc | E | AP05 | C | 1-1 | 1-20 |  | versão do aplicativo utilizado no processo de emissão da DPEC |
| AP09 | CNPJ | E | AP05 | N | 1-1 | 14 |  | Número do CNPJ do emitente, vedada a formatação do campo. |
| AP10 | IE | E | AP05 | N | 1-1 | 2-14 |  | Número da Inscrição Estadual do emitente, vedada a formatação do campo |
| AP11 | resNFe | G | AP03 |  | 1-50 |  |  | Resumo das NF-e emitidas no Sistema de Contingência |
|  |  |  |  |  |  |  |  | Eletrônica (até 50 NF-e com tpEmiss = "4") |
| AP12 | chNFe | E | AP11 | N | 1-1 | 44 |  | Chave de Acesso da NF-e emitida em contingência eletrônica |
| AP13 | CNPJ | CE | AP11 | N | 1-1 | 14 |  | Informar o CNPJ ou o CPF do destinatário da NF-e, em caso de destinatário ou remetente estabelecido no exterior deverá ser informado a tag CNPJ sem conteúdo. |
| AP14 | CPF | CE | AP11 | N | 1-1 | 11 |  |  |
| AP15 | UF | E | AP11 | C | 1-1 | 2 |  | Sigla da UF de destino da mercadoria |
| AP16 | vNF | E | AP11 | N | 1-1 | 15 | 2 | Valor total da NF-e |
| AP17 | vICMS | E | AP11 | N | 1-1 | 15 | 2 | Valor Total do ICMS da operação própria |
| AP18 | vST | E | AP11 | N | 1-1 | 15 | 2 | Valor Total do ICMS retido por Substituição Tributária |
| AP19 | Signature | G | AP01 | G | 1-1 |  |  | Assinatura Digital do documento XML, a assinatura deverá |
|  |  |  |  |  |  |  |  | ser aplicada no elemento infDPEC. |

Diagrama simplificado do Schema XML: envDPEC_v9.99.xsd

Pág. 209 / 232


<!-- página 210 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 465408cd0d0e -->

> **[Figura, página 210, descrita em texto a partir da imagem]**
>
> Diagrama: envDPEC – envio da Declaração Prévia de Emissão em Contingência
>
> - `envDPEC` – Envio de Declaração Prévia de Emissão em Contingência - DPEC
>   - atributo `versao`
>   - Em ordem:
>     - `infDPEC` – Informações da Declaração Prévia de Emissão em Contingência
>       - atributo `Id`
>       - Em ordem:
>         - `ideDec` – Identificação do Declarante, deve ser informado com os dados do emissor das NF-e emitidas em contingência eletrônica. Em ordem:
>           - `cUF` – Código da UF do emitente do Documento Fiscal. Utilizar a Tabela do IBGE.
>           - `tpAmb` – Identificação do Ambiente: 1 - Produção; 2 - Homologação
>           - `verProc` – versão do aplicativo utilizado no processo de emissãodo DPEC
>           - `CNPJ` – Número do CNPJ do emitente
>           - `IE` – Inscrição Estadual do emitente
>         - `resNFe` (`1..50`) – Resumo das NF-e emitidas no Sistema de Contingência Eletrônica (até 50 NF-e com tpEmiss = "4"). Em ordem:
>           - `chNFe` – Chave de Acesso da NF-e emitida em contingência eletrônica
>           - Identificação do Destinatário (um destes):
>             - `CNPJ` – CNPJ do destinatário
>             - `CPF` – CPF do destintário
>           - `UF` – Sigla da UF de destinto da mercadoria
>           - `vNF` – Valor Total da NF-e
>           - `vICMS` – Valor Total do ICMS da operação própria
>           - `vST` – Valor Total do ICMS retido por Subsituição Tributária
>     - `ds:Signature` (recolhido)

Pág. 210 / 232


<!-- página 211 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.1.3 Leiaute Mensagem de Retorno Retorno: Estrutura XML com a mensagem do resultado da transmissão. Schema XML: retDPEC_v9.99.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AR01 | retDPEC | Raiz | - | - | - | - |  | TAG raiz do Resultado da Transmissão |
| AR02 | versao | A | AR01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| AR03 | infDPECReg | G | AR01 |  | 1-1 |  |  | Grupo de informações do resultado da transmissão da |
|  |  |  |  |  |  |  |  | DPEC |
| AR04 | Id | E | AR03 | C | 1-1 | 14 |  | Grupo de Identificação da TAG a ser assinada. Informar com a literal “RETDPEC” + CNPJ do emissor. |
| AR05 | tpAmb | E | AR03 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 - Homologação |
| AR06 | verAplic | E | AR03 | C | 1-1 | 1-20 |  | Versão da aplicação do AN. |
| AR07 | cStat | E | AR03 | N | 1-1 | 3 |  | Código do status da resposta (vide item 5.1.1) |
| AR08 | xMotivo | E | AR03 | C | 1-1 | 1-255 |  | Descrição literal do status da resposta |
| As tags AR09, AR10 e AR11 só existirão se a DPEC for processada com sucesso |  |  |  |  |  |  |  |  |
| AR09 | dhRegDPEC | E | AR03 | D | 1-1 | - |  | Data e Hora de registro da DPEC |
| AR10 | nRegDPEC | E | AR03 | N | 1-1 | 15 |  | Número de registro da DPEC |
| AR11 | envDPEC | G | AR03 | xml | 1-1 |  |  | Mensagem de Declaração Prévia de Emissão em |
|  |  |  |  |  |  |  |  | Contingência transmitida |
| A tag chNFe só existirá no caso de DPEC inconsistente por falha na validação da chave de acesso da NF-e |  |  |  |  |  |  |  |  |
| AR12 | chNFe | E | AR03 | N | 1-1 | 44 |  | Chave de Acesso da 1ª NF-e que provocou o erro de |
|  |  |  |  |  |  |  |  | validação |
| AR13 | Signature | G | AR01 | G | 1-1 |  |  | Assinatura Digital do documento XML, a assinatura deverá |
|  |  |  |  |  |  |  |  | ser aplicada no elemento infDPECReg. |

Pág. 211 / 232


<!-- página 212 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Diagrama Simplificado do retorno

Pág. 212 / 232


<!-- página 213 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.1.4 Descrição do Processo de Geração da Declaração Prévia de Emissão em Contingência - DPEC Ao optar por adotar o uso do Sistema de Contingência Eletrônica, o emissor de NF-e deve executar os seguintes procedimentos: a) Geração da DPEC

• alterar o tpEmis das NF-e que deseja emitir em Sistema de Contingência Eletrônica para “4”; • regerar as notas fiscais e os lotes de NF-e; • gerar o arquivo XML de Declaração Prévia de Emissão em Contingência – DPEC, com as seguintes informações das NF-e que compõe um lote de NF-e:

o chave de acesso; o CNPJ ou CPF do destinatário; o UF de localização do destinatário; o Valor Total da NF-e; o Valor Total do ICMS; o Valor Total do ICMS ST; o o arquivo gerado deve ser complementado com outras informações de controle como

o CNPJ, a IE e a UF de localização do contribuinte e assinado digitalmente com o certificado digital do emissor dos documentos contidos no arquivo; A adoção do mesmo critério de formação de lotes para formar a Declaração Prévia de Emissão em Contingência é recomendada para facilitar a posterior transmissão da NF-e. O contribuinte deve manter um rígido controle de transmissão das NF-e emitidas no Sistema de Contingência Eletrônica, para evitar que venha a ser penalizado pela não transmissão das NF-e emitidas em contingência. b) Informações de controle A informação da versão do leiaute dos dados será informada no elemento sceCabecMsg do SOAP Header (para maiores detalhes vide item 3.4). c) envio das informações A mensagem do lote será transmitida através do Web Service do Sistema de Contingência Eletrônica. URL de Envio de DPEC do ambiente de homologação: https://hom.nfe.fazenda.gov.br/SCERecepcaoRFB/SCERecepcaoRFB.asmx URL de Envio de DPEC do ambiente de produção: https://www.nfe.fazenda.gov.br/SCERecepcaoRFB/SCERecepcaoRFB.asmx

4.1.5 Descrição do Processo de Recepção da Declaração Prévia de Emissão em Contingência

Pág. 213 / 232


<!-- página 214 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

O WS do Sistema de Contingência Eletrônica é acionado pelo emissor ou pela aplicação Web da Receita Federal (opção de envio da DPEC via formulário WEB) que devem enviar uma Declaração Prévia de Emissão em Contingência que atenda os padrões estabelecidos neste manual.

4.1.6 Validação do Certificado de Transmissão

| Validação do Certificado Digital do Transmissor (protocolo SSL |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| A01 | Certificado de Transmissor Inválido: - Certificado de Transmissor inexistente na mensagem - Versão difere "3" - Se informado o Basic Constraint deve ser true (não pode ser Certificado de AC) - KeyUsage não define "Autenticação Cliente" | Obrig. | 280 | Rej. |
| A02 | Validade do Certificado (data início e data fim) | Obrig. | 281 | Rej. |
| A03 | Verifica a Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 283 | Rej. |
| A04 | LCR do Certificado de Transmissor - Falta o endereço da LCR (CRL DistributionPoint) - LCR indisponível - LCR inválida | Obrig. | 286 | Rej. |
| A05 | Certificado do Transmissor revogado | Obrig. | 284 | Rej. |
| A06 | Certificado Raiz difere da "ICP-Brasil" | Obrig. | 285 | Rej. |
| A07 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 282 | Rej. |

As validações de A01, A02, A03, A04 e A05 são realizadas pelo protocolo SSL e não precisam ser implementadas. A validação A06 também pode ser realizada pelo protocolo SSL, mas pode falhar se existirem outros certificados digitais de Autoridade Certificadora Raiz que não sejam “ICP-Brasil” no repositório de certificados digitais do servidor de Web Service do Ambiente Nacional.

4.1.7 Validação Inicial da Mensagem no Web Service

| Validação Inicial da Mensagem no Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| B01 | Tamanho do XML de Dados superior a 50 KB | Obrig. | 214 | Rej. |
| B02 | XML de Dados Mal Formado | Obrig. | 243 | Rej. |
| B03 | Verifica se o Servidor de Processamento está Paralisado Momentaneamente | Obrig. | 108 | Rej. |
| B04 | Verifica se o Servidor de Processamento está Paralisado sem Previsão | Obrig. | 109 | Rej. |

A mensagem será descartada se o tamanho exceder o limite previsto (50 KB). A aplicação do Emissor não poderá permitir a geração de mensagem com tamanho superior a 50 KB. Caso isto ocorra, a conexão poderá ser interrompida sem retorno da mensagem de erro se o controle do tamanho da mensagem for implementado por configurações do ambiente de rede do Sistema de Contingência Eletrônica (ex.: controle no firewall). No caso do controle de tamanho ser implementado por aplicativo teremos a devolução da mensagem de erro 214.

Pág. 214 / 232


<!-- página 215 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Caso o Web Service fique disponível, mesmo quando o serviço estiver paralisado, deverão implementar as verificações 108 e 109. Estas validações poderão ser dispensadas se o Web Service não ficar disponível quando o serviço estiver paralisado.

4.1.8 Validação das informações de controle da chamada ao Web Service

| Validação das informações de controle da chamada ao Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| C01 | Elemento sceCabecMsg inexistente no SOAP Header | Obrig. | 409 | Rej. |
| C02 | Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 412 | Rej. |
| C03 | Versão dos Dados informada é superior à versão vigente | Facult. | 238 | Rej. |
| C04 | Versão dos Dados não suportada | Obrig. | 239 | Rej. |

A informação da versão do leiaute da DPEC é informada no elemento sceCabecMsg do SOAP Header (para maiores detalhes vide item 3.4). A aplicação deverá validar o campo de versão da mensagem (versaoDados), rejeitando a solicitação recebida em caso de informações inexistentes ou inválidas.

4.1.9 Validação da área de Dados a) Validação de forma da área de dados A validação de forma da área de dados da mensagem é realizada com a aplicação da seguinte regra:

| Validação da área de dados da mensagem |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| D01 | Verifica Schema XML da Área de Dados | Obrig. | 215 | Rej. |
| D02 | Verifica o uso de prefixo no namespace | Obrig. | 404 | Rej. |
| D03 | XML utiliza codificação diferente de UTF-8 | Obrig. | 402 | Rej. |

Como a validação do Schema XML é realizada em toda mensagem de entrada, a existência de um erro em um dos Resumos de NF-e implica na rejeição de toda a DPEC. b) Validação do Certificado Digital de Assinatura A seguir será validada a assinatura digital da DPEC:

| Validação do Certificado Digital utilizado na Assinatura Digital da DPEC |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| E01 | Certificado de Assinatura inválido: - Certificado de Assinatura inexistente na mensagem (*validado também pelo Schema) - Versão difere "3" - Se informado o Basic Constraint deve ser true (não pode ser Certificado de AC) | Obrig. | 290 | Rej. |

Pág. 215 / 232


<!-- página 216 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

|  | - KeyUsage não define "Assinatura Digital" e “Não Recusa” |  |  |  |
| --- | --- | --- | --- | --- |
| E02 | Validade do Certificado (data início e data fim) | Obrig. | 291 | Rej. |
| E03 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 292 | Rej. |
| E04 | Verifica Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 293 | Rej. |
| E05 | LCR do Certificado de Assinatura: - Falta o endereço da LCR (CRLDistributionPoint) - Erro no acesso a LCR ou LCR inexistente | Obrig. | 296 | Rej. |
| E06 | Certificado de Assinatura revogado | Obrig. | 294 | Rej. |
| E07 | Certificado Raiz difere da “ICP-Brasil” | Obrig. | 295 | Rej. |

c) Validação da Assinatura Digital

| Validação da Assinatura Digital da DPEC |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| F01 | Assinatura difere do padrão do Projeto: - Não assinado o atributo "Id" (falta "Reference URI" na assinatura) (*validado também pelo Schema) - Faltam os "Transform Algorithm" previstos na assinatura ("C14N" e "Enveloped") Estas validações são implementadas pelo Schema XML da Signature | Obrig. | 298 | Rej. |
| F02 | Valor da assinatura (SignatureValue) difere do valor calculado | Obrig. | 297 | Rej. |
| F03 | CNPJ-Base do Emitente difere do CNPJ-Base do Certificado Digital | Obrig. | 213 | Rej. |
| F04 | CNPJ do Certificado Digital difere do CNPJ da Matriz e do CNPJ do Emitente | Facult. | 244 | Rej. |

d) Validação de regras de negócios da DPEC

| Validação da DPEC – Regras de Negócios |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| G01 | Tipo do ambiente da DPEC difere do ambiente do Web Service | Obrig. | 252 | Rej. |
| G02 | CNPJ do emitente informado inválido (DV ou zeros) | Obrig. | 207 | Rej. |
| G03 | IE do emitente informado inválido (DV ou zeros) | Obrig. | 209 | Rej. |
| G04 | Emitente não credenciado como emissor da NF-e na UF informada | Obrig. | 203 | Rej. |
| G05 | IE do emitente não vinculado ao CNPJ | Obrig. | 231 | Rej. |
| G06 | Emissor em situação irregular perante o fisco | Obrig. | 479 | Rej. |
| G07 | CNPJ da Chave de acesso da NF-e informada diverge do CNPJ do emitente | Obrig. | 480 | Rej. |
| G08 | UF da Chave de acesso diverge do código da UF informada | Obrig. | 481 | Rej. |
| G09 | AA da Chave de acesso inválida (valores válidos: ano atual ou ano atual – 1, se mês atual = 01) | Obrig. | 482 | Rej. |

Pág. 216 / 232


<!-- página 217 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| Validação da DPEC – Regras de Negócios |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| G10 | MM da chave de acesso inválido (valores válidos: mês atual ou mês atual -1, se dia atual = 01) | Obrig. | 483 | Rej. |
| G11 | DV da Chave de acesso inválida | Obrig. | 484 | Rej. |
| G12 | CNPJ do destinatário inválido | Obrig. | 208 | Rej. |
| G13 | Chave de acesso já existe no cadastro de DPEC | Obrig. | 485 | Rej. |

A existência de um erro na chave de acesso da NF-e de qualquer um dos Resumos de NF-e, interrompe a validação dos Resumos de NF-e, resultando na rejeição de todos os Resumos de NF-e existentes na DPEC.

4.1.10 Final do Processamento do Lote A validação da DPEC poderá resultar em:

• Rejeição – a DPEC será descartada, com retorno do código do status do motivo da rejeição - o motivo da rejeição poderá ser de forma (validações dos blocos A, B, C, D, E, F e G01 a G06) ou violação das regras de negócios dos resumos da NF-e (validações G07 a G13); • Recebido pelo Sistema de Contingência Eletrônica – a DPEC será armazenada no repositório do Sistema de Contingência Eletrônica (cStat=124); O Sistema de Contingência Eletrônica deve atribuir um número de Registro da DPEC (nRegDPEC) para todos os DPEC recepcionados, independentemente da forma de recepção (WS do Sistema de Contingência Eletrônica ou Página WEB de upload da DPEC). A regra de formação do número de Registro de DPEC é:

| 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tipo de Autorizador | ano |  | seqüencial de 12 posições |  |  |  |  |  |  |  |  |  |  |  |

• 1 posição com o Tipo de Autorizador (9-Sistema de Contingência Eletrônica); • 2 posições para ano; • 12 posições para o seqüencial no ano. Importante ressaltar que o serviço de consulta das DPEC poderá ser feito pelo número de Registro da DPEC ou pela chave de acesso das NF-e vinculadas à DPEC. A mensagem de retorno do processamento será sempre assinada digitalmente pelo Sistema de Contingência Eletrônico e nos casos de DPEC ser aceita pelo Sistema de Contingência Eletrônica, a mensagem de envio da DPEC fará parte da mensagem de retorno da DPEC recebida. Diagrama Simplificado do retorno em caso de Falha na validação do Schema XML, Assinatura Digital, etc. (validações dos blocos A, B, C, D, E, F e G01 a G06)

Pág. 217 / 232


<!-- página 218 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

<!-- figura 476dde37079d -->

> **[Figura, página 218, descrita em texto a partir da imagem]**
>
> Diagrama: Estrutura XML retDPEC
>
> `retDPEC` — Retorno da Declaração Prévia de Emissão em Contignência DPEC
>
> - attributes: `versao`
> - filhos em ordem:
>   - `infDPECReg`
>     - attributes: `Id`
>     - em ordem:
>       - `tpAmb`: Identificação do Ambiente: 1 - Produção; 2 - Homologação
>       - `verAplic`: Versão do Aplicativo que recebeu o DPEC
>       - `cStat`: Código do status da recepção do DPEC
>       - `xMotivo`: Descrição literal do status da recepção do DPEC
>   - `ds:Signature` (referência, não expandida)

Pág. 218 / 232


<!-- página 219 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Diagrama simplificado de retorno na Falha na validação das regras de negócios relacionadas com o resumo da NF-e contidas na DPEC (regras G07 a G13)

<!-- figura 1212672444e0 -->

> **[Figura, página 219, descrita em texto a partir da imagem]**
>
> Diagrama: Estrutura XML retDPEC (com chNFe)
>
> `retDPEC` — Retorno da Declaração Prévia de Emissão em Contignência DPEC
>
> - attributes: `versao`
> - filhos em ordem:
>   - `infDPECReg`
>     - attributes: `Id`
>     - em ordem:
>       - `tpAmb`: Identificação do Ambiente: 1 - Produção; 2 - Homologação
>       - `verAplic`: Versão do Aplicativo que recebeu o DPEC
>       - `cStat`: Código do status da recepção do DPEC
>       - `xMotivo`: Descrição literal do status da recepção do DPEC
>       - `chNFe`: Chave de Acesso da primeira NF-e que causou o erro
>   - `ds:Signature` (referência, não expandida)

Pág. 219 / 232


<!-- página 220 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Diagrama simplificado do retorno da DPEC processada com sucesso

Pág. 220 / 232


<!-- página 221 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.2 Serviço de Consulta de DPEC O Serviço de Consulta de DPEC é o serviço oferecido pelo Sistema de Contingência Eletrônica que permite a consulta das DPEC existentes no Sistema de Contingência Eletrônica. A DPEC poderá ser consultada pelo um número de Registro de DPEC (nRegDPEC) ou pela chave de Acesso da NF-e.

4.2.1 Web Service – SCEConsultaRFB

Consulta do Sistema de Contingência

<!-- figura 8bd2f5bb0b6d -->

> **[Figura, página 221, descrita em texto a partir da imagem]**
>
> Fluxo: Consulta do Sistema de Contingência (SCEConsultaRFB)
>
> Participantes: **Emissor NF-e** (Cliente) e **Receita Federal do Brasil** (no original o rótulo do quadro sai cortado, "Receita Federal do"; Web Service `SCEConsultaRFB`, método `sceConsultaDPEC`, e Aplicação SCE, com o bloco "Consulta").
>
> 1. Cliente → Web Service `SCEConsultaRFB`, método `sceConsultaDPEC`: Solicitação de Consulta de DPEC
> 2. Web Service → Aplicação SCE, bloco "Consulta": `Proc.` (com um documento de entrada)
> 3. Aplicação SCE → Web Service: `Ret` (com um documento de retorno)
> 4. Web Service → Cliente: Retorno (DPEC)

Receita Federal do

Emissor NF-e

Web Service : SCEConsultaRFB

|  | Solicitação de Consulta de DPEC |  |
| --- | --- | --- |
|  | Retorno (DPEC) |  |

Proc.

|  | Consulta |
| --- | --- |

sceConsultaDPEC

Ret

Cliente

Aplicação SCE

Função: serviço destinado à consulta de DPEC. Processo: síncrono.

4.2.2 Leiaute Mensagem de Entrada Entrada: Estrutura XML com o pedido de consulta de DPEC

Schema XML: distNFe_v9.99.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BP01 | consDPEC | Raiz | - | - | - | - |  | TAG raiz |
| BP02 | versao | A | BP01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| BP03 | tpAmb | E | BP01 | N | 1-1 | 1 |  | Identificação do Ambiente: 1 - Produção 2 – Homologação |
| BP04 | verAplic | E | BP01 | C | 1-1 | 1-20 |  | Versão do Aplicativo que solicitou a consulta |
| BP05 | chNFe | CE | BP01 | N | 1-1 | 44 |  | Chave de Acesso da NF-e |
| BP06 | nRegDPEC | CE | BP01 | N | 1-1 | 15 |  | Número de registro da DPEC |

Pág. 221 / 232


<!-- página 222 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Diagrama simplificado do Schema XML: consNFe_v9.99.xsd

<!-- figura d79e258a010e -->

> **[Figura, página 222, descrita em texto a partir da imagem]**
>
> Diagrama: Consulta de DPEC (`consDPEC`)
>
> - `consDPEC`: Consulta Declaração prévia de Emissão em Contingência - DPEC
>   - Atributos (não mostrados)
>   - Em ordem:
>     - `tpAmb`: Identificação do Ambiente: 1 - Produção; 2 - Homologação
>     - `verAplic`: Versão do Aplicativo que solicitou a Consulta
>     - Um destes:
>       - `chNFe`: Chave de Acesso da NF-e
>       - `nRegDPEC`: Número de registro do DPEC

4.2.3 Leiaute Mensagem de Retorno Retorno: Estrutura XML de retorno, pode conter uma DPEC localizada. Schema XML: retConsDPEC_v9.99.xsd

| # | Campo | Ele | Pai | Tipo | Ocor. | Tam. | Dec. | Descrição/Observação |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR01 | retDistNFe | Raiz | - | - | - | - |  | TAG raiz da Resposta |
| BR02 | versao | A | BR01 | N | 1-1 | 1-4 | 2 | Versão do leiaute |
| BR03 | tpAmb | E | BR01 | N | 1-1 | 1 |  | Identificação do Ambiente: |
|  |  |  |  |  |  |  |  | 1 – Produção / 2 - Homologação |
| BR04 | verAplic | E | BR01 | C | 1-1 | 1-20 |  | Versão do Aplicativo do SCE. |
| BR05 | cStat | E | BR01 | N | 1-1 | 3 |  | Código do status da resposta |
| BR06 | xMotivo | E | BR01 | C | 1-1 | 1-255 |  | Descrição literal do status da resposta |
| BR07 | DPEC | G | BR01 | Xml | 0-1 |  |  | DPEC localizado tem a mesma estrutura do retDPEC |

Pág. 222 / 232


<!-- página 223 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Diagrama simplificado do Schema XML: retConsDPEC_v9.99.xsd

<!-- figura 0ed38849b3dc -->

> **[Figura, página 223, descrita em texto a partir da imagem]**
>
> Diagrama: retConsDPEC – retorno da consulta da DPEC
>
> - `retConsDPEC` – Tipo Retorno da Consulta da Declaração Prévia de Emissão em Contignência - DPEC
>   - atributo `versao`
>   - Em ordem:
>     - `tpAmb` – Identificação do Ambiente: 1 - Produção; 2 - Homologação
>     - `verAplic` – Versão do Aplicativo que recebeu o DPEC
>     - `cStat` – Código do status da recepção do DPEC
>     - `xMotivo` – Descrição literal do status da recepção do DPEC
>     - `retDPEC` (opcional) – DPEC localizado (tipo `TRetDPEC`)
>       - atributos (recolhido)
>       - Em ordem:
>         - `infDPECReg`
>           - atributo `Id`
>           - Em ordem:
>             - `tpAmb` – Identificação do Ambiente: 1 - Produção; 2 - Homologação
>             - `verAplic` – Versão do Aplicativo que recebeu o DPEC
>             - `cStat` – Código do status da recepção do DPEC
>             - `xMotivo` – Descrição literal do status da recepção do DPEC
>             - Um destes (grupo opcional):
>               - Sequência:
>                 - `dhRegDPEC` – Data e Hora de registro da DPEC
>                 - `nRegDPEC` – Número do registro do DPEC
>                 - `envDPEC` – Declaração Prévia de Emissão em Contingência (recolhido)
>               - Sequência:
>                 - `chNFe` – Chave de Acesso da primeira NF-e que causou o erro, se aplicável
>         - `ds:Signature` (recolhido)

Pág. 223 / 232


<!-- página 224 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

4.2.4 Descrição do Processo de Consulta de DPEC Este serviço pode ser consumido por qualquer UF que desejar acessar as DPEC existentes no Sistema de Contingência Eletrônico e pelo emissor de NF-e que gerou a DPEC. a) Geração do pedido de Consulta A aplicação cliente do WS deve gerar uma mensagem informando o número de registro da DPEC ou a chave de acesso da NF-e. b) Informações de controle A versão do leiaute dos dados será informada no elemento nfeCabecMsg do SOAP Header (para maiores detalhes vide item 3.4). c) Envio das informações O pedido de consulta será transmitido através de requisição SOAP, com autenticação mútua, sendo necessário que o CNPJ utilizado na transmissão pela SEFAZ interessada esteja previamente cadastrada no Sistema de Contingência Eletrônica caso o CNPJ seja divergente do emissor da DPEC. URL de Consulta de DPEC do ambiente de homologação: https://hom.nfe.fazenda.gov.br/SCEConsultaRFB/SCEConsultaRFB.asmx URL de Consulta de DPEC do ambiente de produção: https://www.nfe.fazenda.gov.br/SCEConsultaRFB/SCEConsultaRFB.asmx

4.2.5 Descrição do Processo de Consulta DPEC O WS do Ambiente Nacional é acionado pelo interessado na consulta que deve enviar uma consulta DPEC por Número de Registro da DPEC ou chave de acesso da NF-e que atenda os padrões estabelecidos neste manual.

4.2.6 Validação do Certificado de Transmissão

| Validação do Certificado Digital do Transmissor (protocolo SSL) |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| A01 | Certificado de Transmissor Inválido: - Certificado de Transmissor inexistente na mensagem - Versão difere "3" - Se informado o Basic Constraint deve ser true (não pode ser Certificado de AC) - KeyUsage não define "Autenticação Cliente" | Obrig. | 280 | Rej. |
| A02 | Validade do Certificado (data início e data fim) | Obrig. | 281 | Rej. |

Pág. 224 / 232


<!-- página 225 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| A03 | Verifica a Cadeia de Certificação: - Certificado da AC emissora não cadastrado na SEFAZ - Certificado de AC revogado - Certificado não assinado pela AC emissora do Certificado | Obrig. | 283 | Rej. |
| --- | --- | --- | --- | --- |
| A04 | LCR do Certificado de Transmissor - Falta o endereço da LCR (CRL DistributionPoint) - LCR indisponível - LCR inválida | Obrig. | 286 | Rej. |
| A05 | Certificado do Transmissor revogado | Obrig. | 284 | Rej. |
| A06 | Certificado Raiz difere da "ICP-Brasil" | Obrig. | 285 | Rej. |
| A07 | Falta a extensão de CNPJ no Certificado (OtherName - OID=2.16.76.1.3.3) | Obrig. | 282 | Rej. |

As validações de A01, A02, A03, A04 e A05 são realizadas pelo protocolo SSL e não precisam ser implementadas. A validação A06 também pode ser realizada pelo protocolo SSL, mas pode falhar se existirem outros certificados digitais de Autoridade Certificadora Raiz que não sejam “ICP-Brasil” no repositório de certificados digitais do servidor de Web Service do Ambiente Nacional.

4.2.7 Validação Inicial da Mensagem no Web Service

| Validação Inicial da Mensagem no Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| B01 | Tamanho do XML de Dados superior a 10 KB | Obrig. | 214 | Rej. |
| B02 | XML de Dados Mal Formado | Obrig. | 243 | Rej. |
| B03 | Verifica se o Servidor de Processamento está Paralisado Momentaneamente | Obrig. | 108 | Rej. |
| B04 | Verifica se o Servidor de Processamento está Paralisado sem Previsão | Obrig. | 109 | Rej. |

A mensagem será descartada se o tamanho exceder o limite previsto (10 KB). A aplicação da Secretaria de Fazenda não poderá permitir a geração de mensagem com tamanho superior a 10 KB. Caso isto ocorra, a conexão poderá ser interrompida sem retorno da mensagem de erro se o controle do tamanho da mensagem for implementado por configurações do ambiente de rede do Ambiente Nacional (ex.: controle no firewall). No caso do controle de tamanho ser implementado por aplicativo teremos a devolução da mensagem de erro 214.

Caso o Web Service fique disponível, mesmo quando o serviço estiver paralisado, deverão implementar as verificações 108 e 109. Estas validações poderão ser dispensadas se o Web Service não ficar disponível quando o serviço estiver paralisado.

4.2.8 Validação das informações de controle da chamada ao Web Service Validação das informações de controle da chamada ao Web Service

| Validação das informações de controle da chamada ao Web Service |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| C01 | Elemento nfeCabecMsg inexistente no SOAP Header | Obrig. | 409 | Rej. |
| C02 | Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header | Obrig. | 412 | Rej. |
| C03 | Versão dos Dados informada é superior à versão vigente | Facult. | 238 | Rej. |

Pág. 225 / 232


<!-- página 226 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| C04 | Versão dos Dados não suportada | Obrig. | 239 | Rej. |
| --- | --- | --- | --- | --- |

A informação da versão do leiaute do lote será informada no elemento sceCabecMsg do SOAP Header (para maiores detalhes vide item 3.4).

4.2.9 Validação da área de Dados a) Validação de forma da área de dados A validação de forma da área de dados da mensagem é realizada pelo WS do Ambiente Nacional com a aplicação da seguinte regra:

Validação da área de dados da mensagem

| Validação da área de dados da mensagem |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| D01 | Verifica Schema XML da Área de Dados | Obrig. | 215 | Rej. |
| D02 | Verifica o uso de prefixo no namespace | Obrig. | 404 | Rej. |
| D03 | XML utiliza codificação diferente de UTF-8 | Obrig. | 402 | Rej. |

b) Validação de regras de negócios da Consulta DPEC

| Validação da Consulta DPEC – Regras de Negócios |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Aplic. | Msg | Efeito |
| H01 H02 H03 H04 H05 | Tipo do ambiente do SCE difere do ambiente do Web Service Validar DV da Chave de Acesso da DPEC se informado o número do registro da DPEC como argumento de pesquisa - Consultar DPEC por número do registro da DPEC se informada chave de acesso da NF-e como argumento de pesquisa – Consultar DPEC por chave de acesso da NF-e se solicitante da consulta não for órgão conveniado (vide Anexo I - Tabela de órgãos conveniados), validar se o CNPJ do requisitante da consulta é o emissor da DPEC | Obrig. Obrig Obrig Obrig Obrig | 252 484 486 487 488 | Rej. Rej. Rej. Rej. Rej. |

4.2.10 Processamento da consulta A aplicação deve localizar a DPEC pela chave de acesso da NF-e ou pelo número de registro da DPEC. Após a localização da DPEC, verificar se o CNPJ do solicitante tem o mesmo CNPJ do emissor da DPEC, em caso negativo, verificar se o CNPJ pertence a um órgão conveniado (vide Anexo I - Tabela de órgãos conveniados). A resposta do WS do Ambiente Nacional pode ser:

• rejeição - com a devolução da mensagem com o motivo da falha informado no cStat.

Pág. 226 / 232


<!-- página 227 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

• DPEC não localizado – não existe DPEC para o número de registro de DPEC informado – cStat = 126 ou não existe DPEC para a chave de acesso da NF-e informada – cStat = 127. • DPEC localizado – com a devolução da DPEC encontrado – cStat = 125;

Pág. 227 / 232


<!-- página 228 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

5. Web Services – Informações Adicionais

5.1 Regras de validação As regras de validação aplicadas nos Web Services estão agrupadas da seguinte forma:

|  | Grupo |  |  |  | Aplicação |  |
| --- | --- | --- | --- | --- | --- | --- |
| A |  | Validação do Certificado Digital utilizada no protocolo SSL |  | geral |  |  |
| B |  | Validação da Mensagem |  | geral |  |  |
| C |  | Validação das informações de controle da chamada ao Web Service |  | geral |  |  |
| D |  | Validação da área de dados da Mensagem XML |  | geral |  |  |
| E |  | Validação do Certificado Digital utilizada na Assinatura Digital |  | geral |  |  |
| F |  | Validação da Assinatura Digital |  | geral |  |  |
| G |  | Validação do Lote de DF-e |  | específica |  |  |
| H |  | Validação do Pedido de Distribuição de DF-e |  | específica |  |  |

As regras do grupo A, B, C, D, E e F são de aplicação geral e aplicadas em todos os Web Services existentes, as regras do grupo G, H são específicos de cada Web Service existente.

5.1.1 Tabela de códigos de erros e descrições de mensagens de erros

|  | CÓDIGO |  |  | RESULTADO DO PROCESSAMENTO DA SOLICITAÇÃO |
| --- | --- | --- | --- | --- |
| 108 |  |  | Serviço Paralisado Momentaneamente (curto prazo) |  |
| 109 |  |  | Serviço Paralisado sem Previsão |  |
| 124 |  |  | DPEC recebido pelo Sistema de Contingência Eletrônica |  |
| 125 |  |  | DPEC localizado |  |
| 126 |  |  | Inexiste DPEC para o número de registro de DPEC informado |  |
| 127 |  |  | Inexiste DPEC para a chave de acesso da NF-e informada |  |
|  | CÓDIGO |  |  | MOTIVOS DE NÃO ATENDIMENTO DA SOLICITAÇÃO |
| 203 |  |  | Rejeição: Emissor não habilitado para emissão d NF-e |  |
| 207 |  |  | Rejeição: CNPJ do emitente inválido |  |
| 208 |  |  | Rejeição: CNPJ do destinatário inválido |  |
| 209 |  |  | Rejeição: IE do emitente inválida |  |
| 213 |  |  | Rejeição: CNPJ-Base do Emitente difere do CNPJ-Base do Certificado Digital |  |
| 214 |  |  | Rejeição: Tamanho da mensagem excedeu o limite estabelecido |  |
| 215 |  |  | Rejeição: Falha no schema XML |  |
| 238 |  |  | Rejeição: Cabeçalho - Versão do arquivo XML superior a Versão vigente |  |
| 239 |  |  | Rejeição: Cabeçalho - Versão do arquivo XML não suportada |  |
| 243 |  |  | Rejeição: XML Mal Formado |  |
| 244 |  |  | Rejeição: CNPJ do Certificado Digital difere do CNPJ da Matriz e do CNPJ do Emitente |  |
| 252 |  |  | Rejeição: Ambiente informado diverge do Ambiente de recebimento |  |
| 280 |  |  | Rejeição: Certificado Transmissor inválido |  |
| 281 |  |  | Rejeição: Certificado Transmissor Data Validade |  |
| 282 |  |  | Rejeição: Certificado Transmissor sem CNPJ |  |
| 283 |  |  | Rejeição: Certificado Transmissor - erro Cadeia de Certificação |  |
| 284 |  |  | Rejeição: Certificado Transmissor revogado |  |
| 285 |  |  | Rejeição: Certificado Transmissor difere ICP-Brasil |  |
| 286 |  |  | Rejeição: Certificado Transmissor erro no acesso a LCR |  |
| 290 |  |  | Rejeição: Certificado Assinatura inválido |  |
| 291 |  |  | Rejeição: Certificado Assinatura Data Validade |  |
| 292 |  |  | Rejeição: Certificado Assinatura sem CNPJ |  |

Pág. 228 / 232


<!-- página 229 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

| 293 | Rejeição: Certificado Assinatura - erro Cadeia de Certificação |
| --- | --- |
| 294 | Rejeição: Certificado Assinatura revogado |
| 295 | Rejeição: Certificado Assinatura difere ICP-Brasil |
| 296 | Rejeição: Certificado Assinatura erro no acesso a LCR |
| 297 | Rejeição: Assinatura difere do calculado |
| 298 | Rejeição: Assinatura difere do padrão do Projeto |
| 402 | Rejeição: XML da área de dados com codificação diferente de UTF-8 |
| 404 | Rejeição: Uso de prefixo de namespace não permitido |
| 409 | Rejeição: Elemento nfeCabecMsg inexistente no SOAP Header |
| 412 | Rejeição: Campo versaoDados inexistente no elemento nfeCabecMsg do SOAP Header |
| 479 | Rejeição: Emissor em situação irregular perante o fisco |
| 480 | Rejeição: CNPJ da Chave de acesso da NF-e informada diverge do CNPJ do emitente |
| 481 | Rejeição: UF da Chave de acesso diverge do código da UF informada |
| 482 | Rejeição: AA da Chave de acesso inválida |
| 483 | Rejeição: MM da chave de acesso inválido |
| 484 | Rejeição: DV da Chave de acesso inválida |
| 485 | Rejeição: Chave de acesso já existe no cadastro de DPEC |
| 486 | Rejeição: DPEC não localizada para o número de registro de DPEC informado |
| 487 | Rejeição: Nenhuma DPEC localizada para a chave de acesso informada |
| 488 | Rejeição: Requisitante de Consulta não tem o mesmo CNPJ base do emissor da DPEC |

OBS.: 1. Recomendamos a não utilização de caracteres especiais ou acentuação nos textos das mensagens de erro. 2. Recomendamos que o campo xMotivo da mensagem de erro para o código 999 seja informado com a mensagem de erro do aplicativo ou do sistema que gerou a exceção não prevista.

Pág. 229 / 232


<!-- página 230 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

6. Consumo dos Web Services através de páginas WEB O Sistema de Contingência Eletrônica – SCE deverá oferecer a possibilidade de consumir os Web Services através de páginas WEB para permitir que um emissor consiga transmitir ou consultar a DPEC em qualquer ambiente que ofereça acesso WEB.

6.1 Envio de DPEC via página WEB O envio de DPEC por página WEB será viabilizado com o oferecimento de uma página WEB que permitirá realizar o envio da DPEC elaborado nos padrões descritos neste manual. A aplicação deve permitir a indicação de um dispositivo para leitura do arquivo DPEC e realizar o envio deste arquivo para o Web Service de recepção de DPEC, mostrando a mensagem de resultado do processamento da DPEC. O resultado do processamento será apresentado na tela e haverá uma opção para gravar o resultado do processamento no padrão XML definido no projeto no dispositivo de gravação que o usuário indicar. Não será necessário realizar a autenticação do usuário, pois a autoria do documento será verificada pela assinatura digital da DPEC, sendo requerido apenas o uso de Código de Verificação (CAPCHA ) para restringir a consulta por robôs. URL da página web para envio de DPEC do ambiente de homologação: https://hom.nfe.fazenda.gov.br/PORTAL/DPEC/UploadDPEC.aspx URL da página web para envio de DPEC do ambiente de produção: https://www.nfe.fazenda.gov.br/portal/DPEC/UploadDPEC.aspx

Pág. 230 / 232


<!-- página 231 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

6.2 Consulta de DPEC por página WEB O controle de acesso à consulta de DPEC por página WEB será realizado através da exigência do certificado digital do usuário. A verificação da legitimidade da consulta será realizada através da comparação do CNPJ base do certificado digital utilizado com o CNPJ base do emissor da DPEC consultado. A consulta poderá ser realizada por número de registro da DPEC ou pela chave de acesso da NF-e. No caso de consulta por chave de acesso da NF-e, a aplicação WEB deverá verificar se o CNPJ base da chave de acesso da NF-e consultada e o CNPJ base do titular do certificado digital utilizado na autenticação do usuário são iguais. URL da página web para consulta de DPEC do ambiente de homologação: https://hom.nfe.fazenda.gov.br/PORTAL/DPEC/ConsultaDPEC.aspx URL da página web para consulta de DPEC do ambiente de produção: https://www.nfe.fazenda.gov.br/portal/DPEC/ConsultaDPEC.aspx

Pág. 231 / 232


<!-- página 232 -->

Nota Fiscal Eletrônica

Manual de Integração - Contribuinte

Pág. 232 / 232
