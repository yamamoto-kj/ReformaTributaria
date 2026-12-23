# MOC_MDFe_Anexo-II---DAMDFE_v3.00b

> Conversão automática do Word original `MOC_MDFe_Anexo-II---DAMDFE_v3.00b.docx` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

Projeto Manifesto Eletrônico de Documentos Fiscais

Manual de Orientação do Contribuinte Anexo II – Manual de Especificações Técnicas do DAMDFE

Versão 3.00B – agosto (2021)

Sumário

Controle de Versões

| Versão | Publicação | Descrição |
| --- | --- | --- |
| 3.00a | 04/2019 | Criação deste manual como documento anexo do MOC. Corresponde ao Anexo II do MOC 3.00a, que trata das especificações técnicas do DAMDFE. |
| 3.00b | 08/2021 | Consolidação do MOC |

## Histórico de Alterações / Cronograma

| Versão | Histórico de atualizações | Implantação Homologação | Implantação Produção |
| --- | --- | --- | --- |
| 3.00a | Criação do MOC DAMDFE | - | - |
| 3.00b | Consolidação MOC | XX/2021 | XX/2021 |

## Introdução

Este documento é parte integrante do Manual de Orientação do Contribuinte (MOC) e por objetivo a definição das especificações técnicas do Documento Auxiliar do Manifesto Eletrônico de Documentos Fiscais - DAMDFE.

O Manual de Orientação do Contribuinte 3.00b é composto pelos seguintes documentos:

MOC – Visão Geral

MOC – Anexo I – Leiaute e Regras de Validação do MDF-e

MOC – Anexo II – Manual de Especificações Técnicas do DAMDFE

## Documento Auxiliar de MDF-e – DAMDFE

O DAMDFE é uma representação gráfica resumida do MDF-e, impressa em papel comum, para acompanhar o transporte da carga, permitindo o acesso ao arquivo do MDF-e pela fiscalização de mercadorias em trânsito.

### Leiaute de Impressão DAMDFE

Este capítulo descreve o leiaute de impressão do Documento Auxiliar do MDF-e pelo contribuinte, chamado de DAMDFE, assim como os requisitos mínimos do que poderá constar do DAMDFE.

Algumas considerações acerca da impressão do DAMDFE:

O DAMDFE é um documento fiscal auxiliar, sendo apenas uma representação simplificada em papel do transporte de carga, de forma a facilitar a consulta do documento fiscal eletrônico, no ambiente da SEFAZ, pela fiscalização de trânsito de mercadorias;

A impressão do DAMDFE é efetuada diretamente pelo aplicativo do contribuinte em impressora comum (não fiscal), com base nas informações do arquivo eletrônico XML do MDF-e;

No DAMDFE não devem ser inseridas informações que não constem do respectivo arquivo eletrônico XML do MDF-e, exceto o protocolo de autorização de uso do MDF-e;

A legislação poderá facultar que, por opção do emitente, o DAMDFE não seja impresso, desde que seja possível sua apresentação de forma eletrônica para a fiscalização;

O DAMDFE poderá ter tantas folhas quantas forem necessárias para discriminação da documentação fiscal eletrônica, conforme leiaute descrito nesse manual;

Havendo necessidade e interesse por parte do emitente do MDF-e, poderá acrescentar campos no leiaute do DAMDFE, desde que sejam colocados abaixo do leiaute padrão, constante deste manual. Ainda, até 50% do verso de qualquer folha do DAMDFE poderá ser utilizado para continuação destes novos campos ou exclusivamente para outras informações de interesse da empresa. O restante do verso deverá ser deixado sem nenhum tipo de impressão;

Sempre que o verso do DAMDFE for utilizado, a informação “CONTINUA NO VERSO” deverá constar no anverso, ao final do quadro “Observação”;

A legibilidade do texto impresso no DAMDFE, assim como a durabilidade do papel empregado, deverá ser garantida, no mínimo, pelo prazo de (12) doze meses.

### Código de Barras

O padrão de código de barras a ser impresso no DAMDFE é o CODE-128C. O código de barras deverá representar a chave de acesso do MDF-e em emissão normal ou contingência.

A impressão do código de barras no DAMDFE tem a finalidade de facilitar e agilizar a captura de dados para consulta nos portais estaduais e no portal nacional do MDF-e disponibilizado na SVRS. Com a chave de acesso é possível realizar a consulta resumida de um MDF-e e sua situação, bem como visualizar a autorização de uso do mesmo.

Dentre outras finalidades do código, destacam-se o registro do trânsito de mercadorias nos Postos Fiscais e, a critério de cada unidade federada, a disponibilização do arquivo do MDF-e consultado.

O conjunto de caracteres representativos do Código de Barras CODE-128C segue ao final deste manual.

O código de barras deverá representar apenas a chave de acesso do MDF-e de 44 posições. Para a impressão do mesmo será considerada a seguinte estrutura de simbolização:

<!-- figura 84f90a9bdb64 -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Diagrama: estrutura do código de barras do DAMDFE
>
> Da esquerda para a direita: Margem clara | Start C | Chave de acesso do MDF-e | DV | Stop | Margem clara.

Margem Clara: Espaço claro, que não contém nenhuma marca legível por máquina, existente à esquerda e à direita do código para evitar interferência na decodificação da simbologia. A margem clara também é chamada de "área livre", "zona de silêncio" ou "margem de silêncio".

Start C: inicia a codificação dos dados CODE-128C de acordo com o conjunto de caracteres. O Start C não representa nenhum caractere.

Chave de acesso do MDF-e: representa conjunto de 44 caracteres da chave de acesso do MDF-e.

DV: dígito verificador da simbologia.

Stop: caractere de parada, indica o final do código ao leitor óptico.

O código de barras deverá ser impresso com resolução mínima de 300 dpi, devendo ser observada a área reservada no DAMDFE de 3 x 9 cm.

Altura da barra: no intuito de propiciar melhor área de leitura, a altura da barra não poderá ser inferior a 1,5 cm e nem superior a 2,5 cm.

Largura da barra: considerando que para cada símbolo da barra são codificados dois caracteres, então teremos:

Tamanho do campo chave de acesso = 44 (caracteres) / 2 = 22 (símbolos)

Considerando que cada símbolo possui 11 (módulos) * 22 (símbolos) = 242 posições

Margem clara = deve ter no mínimo a dimensão de 10 (módulos) * 2 = 20 posições

Start C = 11 (módulos) = 11 posições

DV = 11 (módulos) = 11 posições

Stop = 13 (módulos) = 13 posições

Tamanho total da simbologia = 242 + 20 + 11 + 11 + 13 = 297 (posições)

Largura máxima de cada módulo da barra = 9 cm / 297 (posições) = 0,03 cm

#### Cálculo do dígito verificador do CODE-128C

O dígito verificador é baseado em um cálculo do módulo 103 considerando a soma ponderada dos valores de cada um dos dígitos na mensagem que está sendo codificada, incluindo o valor do caractere de início (start).

Exemplo: consideremos que a chave de acesso fosse apenas de oito caracteres e contivesse o seguinte número: 09758364

| Chave de acesso | START | 09 | 75 | 83 | 64 |  |
| --- | --- | --- | --- | --- | --- | --- |
| Sequência | A |  | 1 | 2 | 3 | 4 |
| Valor do caractere | B | 105 | 9 | 75 | 83 | 64 |
| Valor Ponderado (A X B) | C | 105 | 9 | 150 | 249 | 256 |

Na linha valor do caractere foi incluso o valor 105 que corresponde ao valor do caractere de início (start) para o padrão Code C.

Excetuando o caractere de start, os demais valores dos caracteres coincidem com os valores da chave de acesso, isto porque estamos utilizando o padrão Code C de codificação que é exclusivamente numérico.

O dígito verificador do código será o resto da divisão da somatória dos valores ponderados dividido por 103 (módulo 103).

Assim o dígito verificador será:

Valor da soma ponderada = (1x105) +(1x9) +(2x75) +(3x83) +(4x64) = 769

769/103 = 7 resta 48, assim o DV é 48

#### Representação simbólica do código

<!-- figura 24e8d553dc9b -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Tabela: representação simbólica do código, exemplo da chave 09758364
>
> B = barra preta; S = espaço (barra branca). Os números são a largura de cada barra ou espaço, na ordem em que saem.
>
> | Símbolo | Sequência | Larguras |
> |---|---|---|
> | START | B S B S B S | 2 1 1 2 3 2 |
> | 09 | B S B S B S | 2 2 1 2 1 3 |
> | 75 | B S B S B S | 2 4 1 2 1 1 |
> | 83 | B S B S B S | 1 1 4 2 1 2 |
> | 64 | B S B S B S | 1 1 1 4 2 2 |
> | DV = 48 | B S B S B S | 3 1 3 1 2 1 |
> | STOP | B S B S B S B | 2 3 3 1 1 1 2 |

B = barra preta

S = espaço ou barra branca

A numeração acima indica quantas vezes a barra deverá ser impressa no símbolo.

### Informações da consulta via QR Code

A imagem do QR Code impressa no DAMDFE deve ter tamanho mínimo 25 mm x 25 mm, sendo 22mm de conteúdo para 3mm de margem segura (quiet zone), para dimensões superiores a 25mm, considerar a margem segura de 10% da dimensão total.

O conteúdo QR Code deverá ser informado no arquivo XML do manifesto em campo específico, conforme descrito no MOC (tag: qrCodMDFe), levando em consideração as especificações para a geração do QR Code para MDF-e com emissão normal e as modificações necessárias para a emissão em contingência.

<!-- figura d2a566edf4b2 -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Exemplo: imagem de um QR Code, sem nada escrito junto.

### MDF-e emitido em contingência

Quando em decorrência de problemas técnicos não for possível a emissão do MDF-e, o emitente do MDF-e deve imprimir o DAMDFE em papel comum, observando que o documento foi emitido em contingência, sendo que nesse documento obrigatoriamente conterá a chave de acesso dos documentos eletrônicos que o manifesto agrega ou informações pertinentes aos documentos em papel.

<!-- figura 1cce7571059d -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Modelo: quadro "Informações da Composição da Carga" do DAMDFE em contingência
>
> | Informações dos documentos fiscais vinculados ao manifesto | Informações da unidade de transporte | Informações da unidade de transporte (assim no original; nos modelos do fim do manual, a coluna é "unidade de carga") |
> |---|---|---|
> | CTe - chave de 44 dígitos, em 11 blocos de 4 | Rodoviário Tração | Container |
> | CTe - chave de 44 dígitos | Rodoviário Tração | Container |
> | CTe - chave de 44 dígitos | Rodoviário Tração | Container |

A transmissão para o Ambiente Autorizador deverá ser feita logo que esteja cessada a contingência, observando o prazo limite de 168 horas a partir da emissão do documento.

Na hipótese de emissão de MDF-e em contingência é obrigatório imprimir em destaque o texto: “EMISSÃO EM CONTINGÊNCIA”. O texto deve ser exibido no local destinado a impressão do Protocolo de Autorização do MDF-e.

<!-- figura 48d21eabee37 -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Modelo: quadro do protocolo no DAMDFE em contingência
>
> Título "Protocolo de autorização". Embaixo, tarja preta com letra branca: "**EMISSÃO EM CONTINGÊNCIA.** Obrigatória a autorização em 168 horas após esta emissão (DD/MM/AAAA HH:MM)".

### MDF-e emitido em ambiente de homologação

Já na hipótese de se tratar de um MDF-e emitido em ambiente de homologação é obrigatório imprimir nesta área, de forma centralizada e em caixa alta, o seguinte texto: “EMITIDO EM AMBIENTE DE HOMOLOGAÇÃO – SEM VALOR FISCAL”.

### Configurações da Impressão

#### Requisitos do Papel do DAMDFE

Na impressão do DAMDFE deve ser utilizado papel comum nas orientações retrato ou paisagem. O papel utilizado deve garantir a legibilidade das informações impressas por, no mínimo, doze meses.

#### Dimensões mínimas do QR Code

A dimensão mínima para a imagem do QR Code será 25mm X 25mm (sendo 22mm de conteúdo para 3 mm de margem segura (quiet zone)), tendo em vista ter sido a menor dimensão que se conseguiu leitura em dispositivos móveis que não possuem zoom (aproximação de imagem). Para dimensões superiores a 25mm, considerar a margem segura de 10% da dimensão total.

A margem de segurança é necessária para a melhor leitura do QR Code, caso ela não seja respeitada podem ocorrer erros de leitura.

### Modelos de Impressão do DAMDFE

#### Modal rodoviário (emissão normal)

<!-- figura 67a146095b5a -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Modelo: DAMDFE, modal rodoviário, emissão normal
>
> Folha em retrato. Blocos, de cima para baixo:
>
> - **Emitente:** quadro do logotipo à esquerda; ao lado, nome da empresa, endereço, cidade, UF e CEP, `CNPJ`, `IE` e `RNTRC`.
> - **QR Code** no canto superior direito.
> - **Título:** "DAMDFE - Documento Auxiliar de Manifesto Eletrônico de Documentos Fiscais".
> - **Faixa azul:** Modelo (58), Série, Número; FL (1/1); Data e hora de Emissão; UF Carreg.; UF Descarreg.
> - **"Modelo Rodoviário de Carga"**, à esquerda, com os quadros Qtd. CTe, Qtd. NFe e Peso total (Kg).
> - **"CONTROLE DO FISCO"**, à direita: código de barras; embaixo dele, Chave de Acesso (11 blocos de 4 dígitos) e "Consulte em https://dfe-portal.sefazvirtual.rs.gov.br/MDFe/consulta".
> - **Protocolo de autorização**, à esquerda: número, data, hora e fuso (`150170000005220 - 21/10/2018 às 16:58:03-03:00`).
> - **Veículo** (à esquerda): Placa e RNTRC, uma linha por veículo.
> - **Condutor** (à direita): CPF e Nome, uma linha por condutor.
> - **Vale Pedágio** (à esquerda, abaixo de Veículo): Responsável CNPJ, Fornecedor CNPJ e N° Comprovante.
> - **Observações**, no fim da folha.

#### Modal Rodoviário (emissão em contingência)

<!-- figura 85fed84602c1 -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Modelo: DAMDFE, modal rodoviário, emissão em contingência
>
> Folha em retrato. Blocos, de cima para baixo:
>
> - **Emitente:** quadro do logotipo à esquerda; ao lado, nome da empresa, endereço, cidade, UF e CEP, `CNPJ`, `IE` e `RNTRC`.
> - **QR Code** no canto superior direito.
> - **Título:** "DAMDFE - Documento Auxiliar de Manifesto Eletrônico de Documentos Fiscais".
> - **Faixa azul:** Modelo (58), Série, Número; FL (1/1); Data e hora de Emissão; UF Carreg.; UF Descarreg.
> - **"Modelo Rodoviário de Carga"**, à esquerda, com os quadros Qtd. CTe, Qtd. NFe e Peso total (Kg).
> - **"CONTROLE DO FISCO"**, à direita: código de barras; embaixo dele, Chave de Acesso (11 blocos de 4 dígitos) e "Consulte em https://dfe-portal.sefazvirtual.rs.gov.br/MDFe/consulta".
> - **Protocolo de autorização**, à esquerda: no lugar do número, tarja preta com letra branca: "**EMISSÃO EM CONTINGÊNCIA.** Obrigatória a autorização em 168 horas após esta emissão (DD/MM/AAAA HH:MM)".
> - **Veículo** (à esquerda): Placa e RNTRC, uma linha por veículo.
> - **Condutor** (à direita): CPF e Nome, uma linha por condutor.
> - **Vale Pedágio** (à esquerda, abaixo de Veículo): Responsável CNPJ, Fornecedor CNPJ e N° Comprovante.
> - **"Informações da Composição da Carga":** três colunas: Informações dos documentos fiscais vinculados ao manifesto (`CTe - ` e a chave de 44 dígitos, um por linha); Informações da unidade de transporte (ex.: Rodoviário Tração); Informações da unidade de carga (ex.: Container).
> - **Observações**, no fim da folha.

#### Modal aéreo (emissão normal)

<!-- figura 9d1b2dae2793 -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Modelo: DAMDFE, modal aéreo, emissão normal
>
> Folha em retrato. Blocos, de cima para baixo:
>
> - **Emitente:** quadro do logotipo à esquerda; ao lado, nome da empresa, endereço, cidade, UF e CEP, `CNPJ`, `IE`.
> - **QR Code** no canto superior direito.
> - **Título:** "DAMDFE - Documento Auxiliar de Manifesto Eletrônico de Documentos Fiscais".
> - **Faixa azul:** Modelo (58), Série, Número; FL (1/1); Data e hora de Emissão; UF Carreg.; UF Descarreg.
> - **"Modelo Aéreo de Carga"**, à esquerda, com os quadros Qtd. CTe, Qtd. NFe e Peso total (Kg).
> - **"CONTROLE DO FISCO"**, à direita: código de barras; embaixo dele, Chave de Acesso (11 blocos de 4 dígitos) e "Consulte em https://dfe-portal.sefazvirtual.rs.gov.br/MDFe/consulta".
> - **Protocolo de autorização**, à esquerda: número, data, hora e fuso (`150170000005220 - 21/10/2018 às 16:58:03-03:00`).
> - **Aeronave** (à esquerda): Marca de Nacionalidade e Marca de Matrícula.
> - **Voo** (à direita): Número e Data.
> - **Aeródromo:** Embarque e Destino.
> - **Observações**, no fim da folha.

#### Modal aéreo (emissão em contingência)

<!-- figura 707e905daacb -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Modelo: DAMDFE, modal aéreo, emissão em contingência
>
> Folha em retrato. Blocos, de cima para baixo:
>
> - **Emitente:** quadro do logotipo à esquerda; ao lado, nome da empresa, endereço, cidade, UF e CEP, `CNPJ`, `IE`.
> - **QR Code** no canto superior direito.
> - **Título:** "DAMDFE - Documento Auxiliar de Manifesto Eletrônico de Documentos Fiscais".
> - **Faixa azul:** Modelo (58), Série, Número; FL (1/1); Data e hora de Emissão; UF Carreg.; UF Descarreg.
> - **"Modelo Aéreo de Carga"**, à esquerda, com os quadros Qtd. CTe, Qtd. NFe e Peso total (Kg).
> - **"CONTROLE DO FISCO"**, à direita: código de barras; embaixo dele, Chave de Acesso (11 blocos de 4 dígitos) e "Consulte em https://dfe-portal.sefazvirtual.rs.gov.br/MDFe/consulta".
> - **Protocolo de autorização**, à esquerda: no lugar do número, tarja preta com letra branca: "**EMISSÃO EM CONTINGÊNCIA.** Obrigatória a autorização em 168 horas após esta emissão (DD/MM/AAAA HH:MM)".
> - **Aeronave** (à esquerda): Marca de Nacionalidade e Marca de Matrícula.
> - **Voo** (à direita): Número e Data.
> - **Aeródromo:** Embarque e Destino.
> - **"Informações da Composição da Carga":** três colunas: Informações dos documentos fiscais vinculados ao manifesto (`CTe - ` e a chave de 44 dígitos, um por linha); Informações da unidade de transporte (ex.: Aeronave); Informações da unidade de carga (ex.: Outros).
> - **Observações**, no fim da folha.

#### Modal Aquaviário (emissão normal)

<!-- figura 440b4b2e6f88 -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Modelo: DAMDFE, modal aquaviário, emissão normal
>
> Folha em retrato. Blocos, de cima para baixo:
>
> - **Emitente:** quadro do logotipo à esquerda; ao lado, nome da empresa, endereço, cidade, UF e CEP, `CNPJ`, `IE`.
> - **QR Code** no canto superior direito.
> - **Título:** "DAMDFE - Documento Auxiliar de Manifesto Eletrônico de Documentos Fiscais".
> - **Faixa azul:** Modelo (58), Série, Número; FL (1/1); Data e hora de Emissão; UF Carreg.; UF Descarreg.
> - **Embarcação** (faixa cinza sob a azul): código e nome.
> - **"Modelo Aquaviário de Carga"**, à esquerda, com os quadros Qtd. CTe, Qtd. NFe e Qtd. MDFe Ref. e, na linha de baixo, Peso total (Kg).
> - **"CONTROLE DO FISCO"**, à direita: código de barras; embaixo dele, Chave de Acesso (11 blocos de 4 dígitos) e "Consulte em https://dfe-portal.sefazvirtual.rs.gov.br/MDFe/consulta".
> - **Protocolo de autorização**, à esquerda: número, data, hora e fuso (`150170000005220 - 21/10/2018 às 16:58:03-03:00`).
> - **Dados do Terminal:** Carregamento (à esquerda) e Descarregamento (à direita), cada um com código e nome do terminal, um por linha.
> - **"Informações da Composição da Carga":** Unidade de Transporte e Unidade de Carga (quantidade), em dois pares de colunas lado a lado.
> - **Observações**, no fim da folha.

#### Modal Aquaviário (emissão contingência)

<!-- figura 13cac0462ca1 -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Modelo: DAMDFE, modal aquaviário, emissão em contingência
>
> Folha em retrato. Blocos, de cima para baixo:
>
> - **Emitente:** quadro do logotipo à esquerda; ao lado, nome da empresa, endereço, cidade, UF e CEP, `CNPJ`, `IE`.
> - **QR Code** no canto superior direito.
> - **Título:** "DAMDFE - Documento Auxiliar de Manifesto Eletrônico de Documentos Fiscais".
> - **Faixa azul:** Modelo (58), Série, Número; FL (1/1); Data e hora de Emissão; UF Carreg.; UF Descarreg.
> - **Embarcação** (faixa cinza sob a azul): código e nome.
> - **"Modelo Aquaviário de Carga"**, à esquerda, com os quadros Qtd. CTe, Qtd. NFe e Qtd. MDFe Ref. e, na linha de baixo, Peso total (Kg).
> - **"CONTROLE DO FISCO"**, à direita: código de barras; embaixo dele, Chave de Acesso (11 blocos de 4 dígitos) e "Consulte em https://dfe-portal.sefazvirtual.rs.gov.br/MDFe/consulta".
> - **Protocolo de autorização**, à esquerda: no lugar do número, tarja preta com letra branca: "**EMISSÃO EM CONTINGÊNCIA.** Obrigatória a autorização em 168 horas após esta emissão (DD/MM/AAAA HH:MM)".
> - **Dados do Terminal:** Carregamento (à esquerda) e Descarregamento (à direita), cada um com código e nome do terminal, um por linha.
> - **"Informações da Composição da Carga":** três colunas: Informações dos documentos fiscais vinculados ao manifesto (`CTe - ` e a chave de 44 dígitos, um por linha); Informações da unidade de transporte (ex.: Navio, Balsa); Informações da unidade de carga (ex.: Outros).
> - **Observações**, no fim da folha.

#### Modal Ferroviário (emissão normal)

<!-- figura cc87e033880f -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Modelo: DAMDFE, modal ferroviário, emissão normal
>
> Folha em retrato. Blocos, de cima para baixo:
>
> - **Emitente:** quadro do logotipo à esquerda; ao lado, nome da empresa, endereço, cidade, UF e CEP, `CNPJ`, `IE`.
> - **QR Code** no canto superior direito.
> - **Título:** "DAMDFE - Documento Auxiliar de Manifesto Eletrônico de Documentos Fiscais".
> - **Faixa azul:** Modelo (58), Série, Número; FL (1/1); Data e hora de Emissão; UF Carreg.; UF Descarreg.
> - **Informações da composição do trem** (faixa cinza sob a azul): Prefixo do trem; Data e hora; Origem do trem; Destino do trem; Qtd. de vagões carregados.
> - **"Modelo Ferroviário de Carga"**, à esquerda, com os quadros Qtd. CTe, Qtd. NFe e Peso total (Kg).
> - **"CONTROLE DO FISCO"**, à direita: código de barras; embaixo dele, Chave de Acesso (11 blocos de 4 dígitos) e "Consulte em https://dfe-portal.sefazvirtual.rs.gov.br/MDFe/consulta".
> - **Protocolo de autorização**, à esquerda: número, data, hora e fuso (`150170000005220 - 21/10/2018 às 16:58:03-03:00`).
> - **Informações dos vagões**, em dois blocos lado a lado: Série de ident., Núm. ident., Seq e Ton. Útil, uma linha por vagão.
> - **Observações**, no fim da folha.

#### Modal Ferroviário (emissão contingência)

<!-- figura 95005be05224 -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Modelo: DAMDFE, modal ferroviário, emissão em contingência
>
> Folha em retrato. Blocos, de cima para baixo:
>
> - **Emitente:** quadro do logotipo à esquerda; ao lado, nome da empresa, endereço, cidade, UF e CEP, `CNPJ`, `IE`.
> - **QR Code** no canto superior direito.
> - **Título:** "DAMDFE - Documento Auxiliar de Manifesto Eletrônico de Documentos Fiscais".
> - **Faixa azul:** Modelo (58), Série, Número; FL (1/1); Data e hora de Emissão; UF Carreg.; UF Descarreg.
> - **Informações da composição do trem** (faixa cinza sob a azul): Prefixo do trem; Data e hora; Origem do trem; Destino do trem; Qtd. de vagões carregados.
> - **"Modelo Ferroviário de Carga"**, à esquerda, com os quadros Qtd. CTe, Qtd. NFe e Peso total (Kg).
> - **"CONTROLE DO FISCO"**, à direita: código de barras; embaixo dele, Chave de Acesso (11 blocos de 4 dígitos) e "Consulte em https://dfe-portal.sefazvirtual.rs.gov.br/MDFe/consulta".
> - **Protocolo de autorização**, à esquerda: no lugar do número, tarja preta com letra branca: "**EMISSÃO EM CONTINGÊNCIA.** Obrigatória a autorização em 168 horas após esta emissão (DD/MM/AAAA HH:MM)".
> - **Informações dos vagões**, em dois blocos lado a lado: Série de ident., Núm. ident., Seq e Ton. Útil, uma linha por vagão.
> - **"Informações da Composição da Carga":** três colunas: Informações dos documentos fiscais vinculados ao manifesto (`CTe - ` e a chave de 44 dígitos, um por linha); Informações da unidade de transporte (ex.: no original está "Aeronave", resto do modelo aéreo); Informações da unidade de carga (ex.: Outros).
> - **Observações**, no fim da folha.

### Conjunto de caracteres Código de Barras CODE-128C

<!-- figura 4dfb95bcc7bd -->

> **[Figura, descrita em texto a partir da imagem]**
>
> Tabela: conjunto de caracteres representativos do código de barras CODE-128C
>
> B = barra preta; S = espaço (barra branca). Cada número diz quantos módulos a barra ou o espaço ocupa.
>
> | Valor | B | S | B | S | B | S |
> |---|---|---|---|---|---|---|
> | 00 | 2 | 1 | 2 | 2 | 2 | 2 |
> | 01 | 2 | 2 | 2 | 1 | 2 | 2 |
> | 02 | 2 | 2 | 2 | 2 | 2 | 1 |
> | 03 | 1 | 2 | 1 | 2 | 2 | 3 |
> | 04 | 1 | 2 | 1 | 3 | 2 | 2 |
> | 05 | 1 | 3 | 1 | 2 | 2 | 2 |
> | 06 | 1 | 2 | 2 | 2 | 1 | 3 |
> | 07 | 1 | 2 | 2 | 3 | 1 | 2 |
> | 08 | 1 | 3 | 2 | 2 | 1 | 2 |
> | 09 | 2 | 2 | 1 | 2 | 1 | 3 |
> | 10 | 2 | 2 | 1 | 3 | 1 | 2 |
> | 11 | 2 | 3 | 1 | 2 | 1 | 2 |
> | 12 | 1 | 1 | 2 | 2 | 3 | 2 |
> | 13 | 1 | 2 | 2 | 1 | 3 | 2 |
> | 14 | 1 | 2 | 2 | 2 | 3 | 1 |
> | 15 | 1 | 1 | 3 | 2 | 2 | 2 |
> | 16 | 1 | 2 | 3 | 1 | 2 | 2 |
> | 17 | 1 | 2 | 3 | 2 | 2 | 1 |
> | 18 | 2 | 2 | 3 | 2 | 1 | 1 |
> | 19 | 2 | 2 | 1 | 1 | 3 | 2 |
> | 20 | 2 | 2 | 1 | 2 | 3 | 1 |
> | 21 | 2 | 1 | 3 | 2 | 1 | 2 |
> | 22 | 2 | 2 | 3 | 1 | 1 | 2 |
> | 23 | 3 | 1 | 2 | 1 | 3 | 1 |
> | 24 | 3 | 1 | 1 | 2 | 2 | 2 |
> | 25 | 3 | 2 | 1 | 1 | 2 | 2 |
> | 26 | 3 | 2 | 1 | 2 | 2 | 1 |
> | 27 | 3 | 1 | 2 | 2 | 1 | 2 |
> | 28 | 3 | 2 | 2 | 1 | 1 | 2 |
> | 29 | 3 | 2 | 2 | 2 | 1 | 1 |
> | 30 | 2 | 1 | 2 | 1 | 2 | 3 |
> | 31 | 2 | 1 | 2 | 3 | 2 | 1 |
> | 32 | 2 | 3 | 2 | 1 | 2 | 1 |
> | 33 | 1 | 1 | 1 | 3 | 2 | 3 |
> | 34 | 1 | 3 | 1 | 1 | 2 | 3 |
> | 35 | 1 | 3 | 1 | 3 | 2 | 1 |
> | 36 | 1 | 1 | 2 | 3 | 1 | 3 |
> | 37 | 1 | 3 | 2 | 1 | 1 | 3 |
> | 38 | 1 | 3 | 2 | 3 | 1 | 1 |
> | 39 | 2 | 1 | 1 | 3 | 1 | 3 |
> | 40 | 2 | 3 | 1 | 1 | 1 | 3 |
> | 41 | 2 | 3 | 1 | 3 | 1 | 1 |
> | 42 | 1 | 1 | 2 | 1 | 3 | 3 |
> | 43 | 1 | 1 | 2 | 3 | 3 | 1 |
> | 44 | 1 | 3 | 2 | 1 | 3 | 1 |
> | 45 | 1 | 1 | 3 | 1 | 2 | 3 |
> | 46 | 1 | 1 | 3 | 3 | 2 | 1 |
> | 47 | 1 | 3 | 3 | 1 | 2 | 1 |
> | 48 | 3 | 1 | 3 | 1 | 2 | 1 |
> | 49 | 2 | 1 | 1 | 3 | 3 | 1 |
> | 50 | 2 | 3 | 1 | 1 | 3 | 1 |
> | 51 | 2 | 1 | 3 | 1 | 1 | 3 |
> | 52 | 2 | 1 | 3 | 3 | 1 | 1 |
> | 53 | 2 | 1 | 3 | 1 | 3 | 1 |
> | 54 | 3 | 1 | 1 | 1 | 2 | 3 |
> | 55 | 3 | 1 | 1 | 3 | 2 | 1 |
> | 56 | 3 | 3 | 1 | 1 | 2 | 1 |
> | 57 | 3 | 1 | 2 | 1 | 1 | 3 |
> | 58 | 3 | 1 | 2 | 3 | 1 | 1 |
> | 59 | 3 | 3 | 2 | 1 | 1 | 1 |
> | 60 | 3 | 1 | 4 | 1 | 1 | 1 |
> | 61 | 2 | 2 | 1 | 4 | 1 | 1 |
> | 62 | 4 | 3 | 1 | 1 | 1 | 1 |
> | 63 | 1 | 1 | 1 | 2 | 2 | 4 |
> | 64 | 1 | 1 | 1 | 4 | 2 | 2 |
> | 65 | 1 | 2 | 1 | 1 | 2 | 4 |
> | 66 | 1 | 2 | 1 | 4 | 2 | 1 |
> | 67 | 1 | 4 | 1 | 1 | 2 | 2 |
> | 68 | 1 | 4 | 1 | 2 | 2 | 1 |
> | 69 | 1 | 1 | 2 | 2 | 1 | 4 |
> | 70 | 1 | 1 | 2 | 4 | 1 | 2 |
> | 71 | 1 | 2 | 2 | 1 | 1 | 4 |
> | 72 | 1 | 2 | 2 | 4 | 1 | 1 |
> | 73 | 1 | 4 | 2 | 1 | 1 | 2 |
> | 74 | 1 | 4 | 2 | 2 | 1 | 1 |
> | 75 | 2 | 4 | 1 | 2 | 1 | 1 |
> | 76 | 2 | 2 | 1 | 1 | 1 | 4 |
> | 77 | 4 | 1 | 3 | 1 | 1 | 1 |
> | 78 | 2 | 4 | 1 | 1 | 1 | 2 |
> | 79 | 1 | 3 | 4 | 1 | 1 | 1 |
> | 80 | 1 | 1 | 1 | 2 | 4 | 2 |
> | 81 | 1 | 2 | 1 | 1 | 4 | 2 |
> | 82 | 1 | 2 | 1 | 2 | 4 | 1 |
> | 83 | 1 | 1 | 4 | 2 | 1 | 2 |
> | 84 | 1 | 2 | 4 | 1 | 1 | 2 |
> | 85 | 1 | 2 | 4 | 2 | 1 | 1 |
> | 86 | 4 | 1 | 1 | 2 | 1 | 2 |
> | 87 | 4 | 2 | 1 | 1 | 1 | 2 |
> | 88 | 4 | 2 | 1 | 2 | 1 | 1 |
> | 89 | 2 | 1 | 2 | 1 | 4 | 1 |
> | 90 | 2 | 1 | 4 | 1 | 2 | 1 |
> | 91 | 4 | 1 | 2 | 1 | 2 | 1 |
> | 92 | 1 | 1 | 1 | 1 | 4 | 3 |
> | 93 | 1 | 1 | 1 | 3 | 4 | 1 |
> | 94 | 1 | 3 | 1 | 1 | 4 | 1 |
> | 95 | 1 | 1 | 4 | 1 | 1 | 3 |
> | 96 | 1 | 1 | 4 | 3 | 1 | 1 |
> | 97 | 4 | 1 | 1 | 1 | 1 | 3 |
> | 98 | 4 | 1 | 1 | 3 | 1 | 1 |
> | 99 | 1 | 1 | 3 | 1 | 4 | 1 |
> | 100 | 1 | 1 | 4 | 1 | 3 | 1 |
> | 101 | 3 | 1 | 1 | 1 | 4 | 1 |
> | 102 | 4 | 1 | 1 | 1 | 3 | 1 |
> | 103 | 2 | 1 | 1 | 4 | 1 | 2 |
> | 104 | 2 | 1 | 1 | 2 | 1 | 4 |
>
> No original, a linha do valor 71 está impressa como "61", erro de impressão: fica entre a 70 e a 72.
>
> **Caractere de início (START), valor 105:** B 2, S 1, B 1, S 2, B 3, S 2.
>
> **Caractere de fim (STOP):** B 2, S 3, B 3, S 1, B 1, S 1, B 2.
