---
titulo: "MIT: exemplos do arquivo JSON de importação"
norma: "MIT: exemplos do arquivo JSON de importação"
area: "DCTFWeb e MIT"
aplicacao_pratica: "Departamento pessoal, folha de pagamento, controle de ponto, contabilidade, advocacia trabalhista e previdenciária"
otimizado_para_ia: true
orgao: "Receita Federal do Brasil"
fonte: "https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/declaracoes-e-demonstrativos/DCTFWeb/arquivos/retificacao_mit_exemplos_json_importacao.pdf"
baixado_em: "2026-12-26"
versao_texto: "arquivo de 16/01/2025, em vigor na página oficial em 26/12/2026"
situacao: "vigente"
palavras_chave:
  - mit
  - json
  - exemplos
---

# MIT: exemplos do arquivo JSON de importação

<!-- página 1 -->



DCTFWeb Declaração de Débitos e Créditos Tributários Federais

MIT Módulo de Inclusão de Tributos

2025 Exemplos JSON de Importação

&lt; Ex. 4 RETIFICADO &gt;


<!-- página 2 -->

DCTFWeb/MIT - JSON de Importação - Exemplos

Ex. 1 - Apuração sem movimento e sem ocorrência de evento especial

{ "PeriodoApuracao": { "MesApuracao": 8, "AnoApuracao": 2025 }, "DadosIniciais": { "SemMovimento": true, "QualificacaoPj": 11, "ResponsavelApuracao": { "CpfResponsavel": "12345678900" } } } Ex. 2 - Apuração sem movimento e com ocorrência de evento especial

{ "PeriodoApuracao": { "MesApuracao": 3, "AnoApuracao": 2025 }, "ListaEventosEspeciais": [ { "IdEvento": 1, "DiaEvento": 12, "TipoEvento": 4 }, { "IdEvento": 2, "DiaEvento": 21, "TipoEvento": 2 } ], "DadosIniciais": { "SemMovimento": true, "QualificacaoPj": 8, "ResponsavelApuracao": { "CpfResponsavel": "12345678900", "TelResponsavel": { "Ddd": "31", "NumTelefone": "999999999" }, "EmailResponsavel": "responsavel@mail.com" } } }

2 de 7


<!-- página 3 -->

DCTFWeb/MIT - JSON de Importação - Exemplos

Ex. 3 - Apuração com débitos e suspensões e sem ocorrência de evento especial

{ "PeriodoApuracao": { "MesApuracao": 12, "AnoApuracao": 2025 }, "DadosIniciais": { "SemMovimento": false, "QualificacaoPj": 2, "TributacaoLucro": 2, "VariacoesMonetarias": 1, "RegimePisCofins": 1, "ResponsavelApuracao": { "CpfResponsavel": "12345678900", "RegistroCrc": { "UfRegistro": "SP", "NumRegistro": "123456O3TMG" } } }, "Debitos": { "Irpj": { "ListaDebitos": [ { "IdDebito": 1, "CodigoDebito": "159901", "ValorDebito": 24000.00 } ] }, "Csll": { "ListaDebitos": [ { "IdDebito": 2, "CodigoDebito": "203001", "ValorDebito": 14000.00 } ] }, "Iof": { "ListaDebitos": [ { "IdDebito": 3, "CodigoDebito": "115003", "PaDebito": 3, "ValorDebito": 4000.00 }, { "IdDebito": 4, "CodigoDebito": "402802", "PaDebito": 1, "CodigoMunicipioOuro": "3550308", "ValorDebito": 880.00 }

3 de 7


<!-- página 4 -->

DCTFWeb/MIT - JSON de Importação - Exemplos

] }, "Cofins": { "ListaDebitos": [ { "IdDebito": 5, "CodigoDebito": "585601", "ValorDebito": 1000.00 } ] }, "ContribuicoesDiversas": { "ListaDebitos": [ { "IdDebito": 6, "CodigoDebito": "874101", "CnpjEstabelecimento": "000100", "ValorDebito": 300.00 } ] } }, "ListaSuspensoes": [ { "TipoSuspensao": 2, "MotivoSuspensao": 1, "ComDeposito": true, "NumeroProcesso": "98765431220251017777", "ProcessoTerceiro": false, "DataDecisao": 20240920, "VaraJudiciaria": 1, "CodigoMunicipioSj": "5002704", "ListaDebitosSuspensos": [ { "IdDebitoSuspenso": 3, "ValorSuspenso": 2000.00 }, { "IdDebitoSuspenso": 5, "ValorSuspenso": 800.00 } ] }, { "TipoSuspensao": 1, "NumeroProcesso": "12345987654202450", "ListaDebitosSuspensos": [ { "IdDebitoSuspenso": 6, "ValorSuspenso": 300.00 } ] } ] }

4 de 7


<!-- página 5 -->

DCTFWeb/MIT - JSON de Importação - Exemplos

Ex. 4 - Apuração com débitos e com ocorrência de eventos especiais

{ "PeriodoApuracao": { "MesApuracao": 2, "AnoApuracao": 2025 }, "ListaEventosEspeciais": [ { "IdEvento": 1, "DiaEvento": 8, "TipoEvento": 4 }, { "IdEvento": 2, "DiaEvento": 18, "TipoEvento": 6 } ], "DadosIniciais": { "SemMovimento": false, "QualificacaoPj": 1, "TributacaoLucro": 1, "VariacoesMonetarias": 2, "RegimePisCofins": 3, "ResponsavelApuracao": { "CpfResponsavel": "12345678900", "TelResponsavel": { "Ddd": "31", "NumTelefone": "999999999" }, "EmailResponsavel": "responsavel@mail.com", "RegistroCrc": { "UfRegistro": "SP", "NumRegistro": "123456O3TMG" } } }, "Debitos": { "BalancoLucroReal": false, "Irpj": { "ListaDebitos": [ { "IdDebito": 1, "IdEventoDebito": 1, "CodigoDebito": "243001", "AnoDebito": 2024, "ValorDebito": 3000.00 },

5 de 7


<!-- página 6 -->

DCTFWeb/MIT - JSON de Importação - Exemplos

{ "IdDebito": 2, "IdEventoDebito": 1, "CodigoDebito": "243010", "AnoPostergado": 2020, "ValorDebito": 1000.00 } ], "ListaDebitosAposEvento": [ { "IdDebito": 3, "CodigoDebito": "236201", "ValorDebito": 6000.00 }, { "IdDebito": 4, "CodigoDebito": "236208", "CnpjScp": "12345678000195", "ValorDebito": 2000.00 } ] }, "Csll": { "ListaDebitosAposEvento": [ { "IdDebito": 5, "CodigoDebito": "248401", "ValorDebito": 5000.00 } ] }, "PisPasep": { "ListaDebitos": [ { "IdDebito": 6, "IdEventoDebito": 1, "CodigoDebito": "543401", "PaDebito": 6, "ValorDebito": 3000.00 }, { "IdDebito": 7, "IdEventoDebito": 2, "CodigoDebito": "543401", "PaDebito": 12, "ValorDebito": 300.00 } ] },

6 de 7


<!-- página 7 -->

DCTFWeb/MIT - JSON de Importação - Exemplos

"RetPagamentoUnificado": { "ListaDebitos": [ { "IdDebito": 8, "IdEventoDebito": 1, "CodigoDebito": "409501", "CnpjIncorporacao": "002112", "ValorDebito": 10000.00 }, { "IdDebito": 9, "IdEventoDebito": 2, "CodigoDebito": "106802", "ValorDebito": 8000.00 } ], "ListaDebitosAposEvento": [ { "IdDebito": 10, "CodigoDebito": "409502", "CnpjIncorporacao": "12345678000344", "ValorDebito": 8000.00 } ] } } }

7 de 7
