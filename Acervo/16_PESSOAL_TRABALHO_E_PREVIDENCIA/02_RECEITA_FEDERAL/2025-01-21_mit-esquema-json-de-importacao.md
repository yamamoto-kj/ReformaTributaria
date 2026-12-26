---
titulo: "MIT: esquema (JSON Schema) do arquivo de importação"
norma: "MIT: esquema (JSON Schema) do arquivo de importação"
area: "DCTFWeb e MIT"
aplicacao_pratica: "Departamento pessoal, folha de pagamento, controle de ponto, contabilidade, advocacia trabalhista e previdenciária"
otimizado_para_ia: true
orgao: "Receita Federal do Brasil"
fonte: "https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/declaracoes-e-demonstrativos/DCTFWeb/arquivos/mit_esquema_json_importacao.pdf"
baixado_em: "2026-12-26"
versao_texto: "arquivo de 21/01/2025, em vigor na página oficial em 26/12/2026"
situacao: "vigente"
palavras_chave:
  - mit
  - json
  - esquema
---

# MIT: esquema (JSON Schema) do arquivo de importação

<!-- página 1 -->



DCTFWeb Declaração de Débitos e Créditos Tributários Federais

MIT Módulo de Inclusão de Tributos

2025 Arquivo JSON de Importação:

Esquema 1.0


<!-- página 2 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

{ "$schema": "http://json-schema.org/draft-07/schema#", "type": "object", "properties": { "PeriodoApuracao": { "type": "object", "properties": { "MesApuracao": { "type": "integer", "minimum": 1, "maximum": 12 }, "AnoApuracao": { "type": "integer", "minimum": 2025 } }, "required": ["MesApuracao", "AnoApuracao"] }, "ListaEventosEspeciais": { "type": "array", "items": { "type": "object", "properties": { "IdEvento": { "type": "integer", "minimum": 1, "maximum": 5 }, "DiaEvento": { "type": "integer", "minimum": 1, "maximum": 31 }, "TipoEvento": { "type": "integer", "minimum": 1, "maximum": 6 } }, "required": ["IdEvento", "DiaEvento", "TipoEvento"] } }, "DadosIniciais": { "type": "object", "properties": { "SemMovimento": { "type": "boolean" }, "QualificacaoPj": { "type": "integer", "minimum": 1, "maximum": 12 }, "TributacaoLucro": { "type": "integer", "minimum": 1, "maximum": 7 },

2 de 13


<!-- página 3 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"VariacoesMonetarias": { "type": "integer", "mininum": 1, "maximum": 3 }, "RegimePisCofins": { "type": "integer", "minimum": 1, "maximum": 4 }, "ResponsavelApuracao": { "type": "object", "properties": { "CpfResponsavel": { "type": "string" }, "TelResponsavel": { "type": "object", "properties": { "Ddd": { "type": "string" }, "NumTelefone": { "type": "string" } }, "required": ["Ddd", "NumTelefone"] }, "EmailResponsavel": { "type": "string" }, "RegistroCrc": { "type": "object", "properties": { "UfRegistro": { "type": "string" }, "NumRegistro": { "type": "string" } }, "required": ["UfRegistro", "NumRegistro"] } }, "required": ["CpfResponsavel"] } }, "required": ["SemMovimento", "QualificacaoPj", "ResponsavelApuracao"] }, "Debitos": { "type": "object", "properties": { "BalancoLucroReal": { "type": "boolean" }, "Irpj": { "type": "object", "properties": { "ListaDebitos": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "IdEventoDebito": { "type": "integer", "minimum": 1,

3 de 13


<!-- página 4 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"maximum": 5 }, "CodigoDebito": { "type": "string" }, "AnoPostergado": { "type": "integer" }, "TrimPostergado": { "type": "integer", "minimum": 1, "maximum": 4 }, "AnoDebito": { "type": "integer" }, "CnpjScp": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } }, "ListaDebitosAposEvento": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "CodigoDebito": { "type": "string" }, "AnoPostergado": { "type": "integer" }, "TrimPostergado": { "type": "integer", "minimum": 1, "maximum": 4 }, "AnoDebito": { "type": "integer" }, "CnpjScp": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } } } }, "Csll": { "type": "object", "properties": { "ListaDebitos": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "IdEventoDebito": { "type": "integer", "minimum": 1,

4 de 13


<!-- página 5 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"maximum": 5 }, "CodigoDebito": { "type": "string" }, "AnoPostergado": { "type": "integer" }, "TrimPostergado": { "type": "integer", "minimum": 1, "maximum": 4 }, "AnoDebito": { "type": "integer" }, "CnpjScp": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } }, "ListaDebitosAposEvento": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "CodigoDebito": { "type": "string" }, "AnoPostergado": { "type": "integer" }, "TrimPostergado": { "type": "integer", "minimum": 1, "maximum": 4 }, "AnoDebito": { "type": "integer" }, "CnpjScp": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } } } }, "Irrf": { "type": "object", "properties": { "ListaDebitos": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "IdEventoDebito": { "type": "integer", "minimum": 1,

5 de 13


<!-- página 6 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"maximum": 5 }, "CodigoDebito": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } }, "ListaDebitosAposEvento": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "CodigoDebito": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } } } }, "Ipi": { "type": "object", "properties": { "ListaDebitos": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "IdEventoDebito": { "type": "integer", "minimum": 1, "maximum": 5 }, "CodigoDebito": { "type": "string" }, "CnpjEstabelecimento": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "CnpjEstabelecimento", "ValorDebito"] } }, "ListaDebitosAposEvento": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer",

6 de 13


<!-- página 7 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"minimum": 1 }, "CodigoDebito": { "type": "string" }, "CnpjEstabelecimento": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "CnpjEstabelecimento", "ValorDebito"] } } } }, "Iof": { "type": "object", "properties": { "ListaDebitos": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "IdEventoDebito": { "type": "integer", "minimum": 1, "maximum": 5 }, "CodigoDebito": { "type": "string" }, "PaDebito": { "type": "integer", "minimum": 1, "maximum": 3 }, "CodigoMunicipioOuro": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } }, "ListaDebitosAposEvento": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "CodigoDebito": { "type": "string" }, "PaDebito": { "type": "integer", "minimum": 1, "maximum": 3 },

7 de 13


<!-- página 8 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"CodigoMunicipioOuro": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } } } }, "PisPasep": { "type": "object", "properties": { "ListaDebitos": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "IdEventoDebito": { "type": "integer", "minimum": 1, "maximum": 5 }, "CodigoDebito": { "type": "string" }, "PaDebito": { "type": "integer", "minimum": 1, "maximum": 31 }, "CnpjScp": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } }, "ListaDebitosAposEvento": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "CodigoDebito": { "type": "string" }, "PaDebito": { "type": "integer", "minimum": 1, "maximum": 31 }, "CnpjScp": { "type": "string" }, "ValorDebito": { "type": "number" } },

8 de 13


<!-- página 9 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"required": ["IdDebito", "CodigoDebito", "ValorDebito"] } } } }, "Cofins": { "type": "object", "properties": { "ListaDebitos": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "IdEventoDebito": { "type": "integer", "minimum": 1, "maximum": 5 }, "CodigoDebito": { "type": "string" }, "PaDebito": { "type": "integer", "minimum": 1, "maximum": 31 }, "CnpjScp": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } }, "ListaDebitosAposEvento": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "CodigoDebito": { "type": "string" }, "PaDebito": { "type": "integer", "minimum": 1, "maximum": 31 }, "CnpjScp": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } } } },

9 de 13


<!-- página 10 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"ContribuicoesDiversas": { "type": "object", "properties": { "ListaDebitos": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "IdEventoDebito": { "type": "integer", "minimum": 1, "maximum": 5 }, "CodigoDebito": { "type": "string" }, "PaDebito": { "type": "integer", "minimum": 1, "maximum": 31 }, "CnpjEstabelecimento": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } }, "ListaDebitosAposEvento": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "CodigoDebito": { "type": "string" }, "PaDebito": { "type": "integer", "minimum": 1, "maximum": 31 }, "CnpjEstabelecimento": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } } } }, "Cpss": { "type": "object", "properties": { "ListaDebitos": { "type": "array",

10 de 13


<!-- página 11 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "IdEventoDebito": { "type": "integer", "minimum": 1, "maximum": 5 }, "CodigoDebito": { "type": "string" }, "PaDebito": { "type": "integer", "minimum": 1, "maximum": 3 }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } }, "ListaDebitosAposEvento": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "CodigoDebito": { "type": "string" }, "PaDebito": { "type": "integer", "minimum": 1, "maximum": 3 }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } } } }, "RetPagamentoUnificado": { "type": "object", "properties": { "ListaDebitos": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 },

11 de 13


<!-- página 12 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"IdEventoDebito": { "type": "integer", "minimum": 1, "maximum": 5 }, "CodigoDebito": { "type": "string" }, "CnpjIncorporacao": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } }, "ListaDebitosAposEvento": { "type": "array", "items": { "type": "object", "properties": { "IdDebito": { "type": "integer", "minimum": 1 }, "CodigoDebito": { "type": "string" }, "CnpjIncorporacao": { "type": "string" }, "ValorDebito": { "type": "number" } }, "required": ["IdDebito", "CodigoDebito", "ValorDebito"] } } } } } }, "ListaSuspensoes": { "type": "array", "items": { "type": "object", "properties": { "TipoSuspensao": { "type": "integer", "minimum": 1, "maximum": 2 }, "MotivoSuspensao": { "type": "integer", "enum": [1, 2, 4, 5, 8, 9, 10, 11, 12, 13] }, "ComDeposito": { "type": "boolean" }, "NumeroProcesso": { "type": "string" }, "ProcessoTerceiro": { "type": "boolean" }, "DataDecisao": { "type": "integer" }, "VaraJudiciaria": { "type": "integer", "minimum": 1 }, "CodigoMunicipioSj": { "type": "string" }, "ListaDebitosSuspensos": { "type": "array",

12 de 13


<!-- página 13 -->

DCTFWeb/MIT - JSON de Importação - Esquema 1.0

"items": { "type": "object", "properties": { "IdDebitoSuspenso": { "type": "integer", "minimum": 1 }, "ValorSuspenso": { "type": "number" } }, "required": ["IdDebitoSuspenso", "ValorSuspenso"] } } }, "required": ["TipoSuspensao", "NumeroProcesso", "ListaDebitosSuspensos"] } } }, "required": ["PeriodoApuracao", "DadosIniciais"] }

13 de 13
