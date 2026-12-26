---
titulo: "Nota Técnica EFD-Reinf nº 02/2026"
norma: "Nota Técnica EFD-Reinf nº 02/2026"
area: "EFD-Reinf"
aplicacao_pratica: "Departamento pessoal, folha de pagamento, controle de ponto, contabilidade, advocacia trabalhista e previdenciária"
otimizado_para_ia: true
orgao: "Receita Federal do Brasil"
fonte: "http://sped.rfb.gov.br/arquivo/download/8180"
baixado_em: "2026-12-26"
versao_texto: "publicada em 08/05/2026"
situacao: "vigente"
palavras_chave:
  - efd-reinf
  - nota tecnica
  - lucros e dividendos
  - 12001
  - r-4010
---

# Nota Técnica EFD-Reinf nº 02/2026

<!-- página 1 -->

NOTA TÉCNICA EFD-REINF 02/2026

Essa Nota Técnica tem como objetivo apresentar os seguintes ajustes nos leiautes da versão 2.1.2 da EFD-Reinf:

Leiaute do R-4010:

Campo {tpIsencao} do grupo {rendIsento}: inclusão do tipo de isenção “12 - Lucros e dividendos distribuídos nos termos do § 3º do art. 6º‑A da Lei nº 9.250/1995”.

<!-- figura 17775bee0680 -->

> **[Figura, página 1, descrita em texto a partir da imagem]**
>
> (A figura não traz os títulos das colunas; os daqui seguem os leiautes da EFD-Reinf.)
>
> | # | Registro/campo | Registro pai | Ele | Tipo | Ocorr | Tam | Dec | Descrição |
> |---|---|---|---|---|---|---|---|---|
> | 54 | rendIsento | infoPgto | G | - | 0-25 | - | - | Rendimentos isentos ou não tributáveis. |
> | 55 | tpIsencao | rendIsento | E | N | 1-1 | 002 | - | Tipo de Isenção: 1 - Parcela isenta 65 anos; 2 - Diária de viagem; 3 - Indenização e rescisão de contrato, inclusive a título de PDV e acidentes de trabalho; 4 - Abono pecuniário; 5 - Valores pagos a titular ou sócio de microempresa ou empresa de pequeno porte, exceto pró-labore, alugueis e serviços prestados; 6 - Pensão, aposentadoria ou reforma por moléstia grave ou acidente em serviço; 7 - Complementação de aposentadoria, correspondente às contribuições efetuadas no período de 01/01/1989 a 31/12/1995; 8 - Ajuda de custo; 10 - Juros de mora recebidos, devidos pelo atraso no pagamento de remuneração por exercício de emprego, cargo ou função; 11 - Resgate de previdência complementar por portador de moléstia grave; 12 - Lucros e dividendos distribuídos nos termos do § 3º do art. 6º-A da Lei nº 9.250/1995; 99 - Outros (especificar). Validação: Vide regras na Tabela 01 - Regras para utilização dos tipos de isenção, na coluna "Rendimentos isentos". Só é permitido informar [5, 6, 7, 11, 12] se o declarante for PJ ({ideContri/tpInsc} = [1]). Valores válidos: 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 99. |

“Tabela 01 – Natureza de Rendimentos” do anexo I dos leiautes:

a) Exclusão do tipo de isenção “5 - Valores pagos a titular ou sócio de microempresa ou empresa de

pequeno porte, exceto pró-labore, alugueis e serviços prestados” do código de natureza de rendimento “10001 – Rendimento decorrente do trabalho com vínculo empregatício” com vigência a partir de 05/2026.

<!-- figura 363b64a25134 -->

> **[Figura, página 1, descrita em texto a partir da imagem]**
>
> Grupo 10 - Rendimento do Trabalho e da Previdência Social
>
> | Cód. da natureza do rendimento | Natureza de rendimento | FCI | 13o | RRA | Deduções | Rendim. isento | País exterior PF | País exterior PJ | Declarante | Tributo | Início da Vigência | Fim da Vigência |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 10001 | Rendimento decorrente do trabalho com vínculo empregatício | Não | Sim | Sim | 1, 2, 3, 4, 5, 7, 8 | 1, 2, 3, 4, 5, 6, 8, 10, 99 | F | N/A | PF/PJ | IR | 01/09/2023 | 30/04/2026 |
> | 10001 | Rendimento decorrente do trabalho com vínculo empregatício | Não | Sim | Sim | 1, 2, 3, 4, 5, 7, 8 | 1, 2, 3, 4, 6, 8, 10, 99 | F | N/A | PF/PJ | IR | 01/05/2026 |  |

1


<!-- página 2 -->

b) Inclusão do tipo de isenção “12 – Lucros e dividendos distribuídos nos termos do § 3º do art. 6º‑A da Lei

nº 9.250/1995” no código de natureza de rendimento “12001 – Lucro e dividendo” com vigência a partir de 01/2026.

<!-- figura 616eba0999e7 -->

> **[Figura, página 2, descrita em texto a partir da imagem]**
>
> Grupo 12 - Rendimento do Capital. (A figura não repete os títulos das colunas; são os da tabela do Grupo 10.)
>
> | Cód. da natureza do rendimento | Natureza de rendimento | FCI | 13o | RRA | Deduções | Rendim. isento | País exterior PF | País exterior PJ | Declarante | Tributo | Início da Vigência | Fim da Vigência |
> |---|---|---|---|---|---|---|---|---|---|---|---|---|
> | 12001 | Lucro e Dividendo | Não | Não | Não |  |  | F | F | PJ |  | 01/09/2023 | 31/12/2025 |
> | 12001 | Lucro e Dividendo | Não | Não | Não |  | 12 | F | F | PJ | IR | 01/01/2026 |  |

2
