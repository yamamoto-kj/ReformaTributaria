---
titulo: "Nota Técnica EFD-Reinf 01/2026 republicada (ajustes nos leiautes da versão 2.1.2)"
norma: "Nota Técnica EFD-Reinf 01/2026 republicada (ajustes nos leiautes da versão 2.1.2)"
area: "Obrigações Acessórias: manuais e leiautes oficiais"
aplicacao_pratica: "Advocacia tributária (contencioso e consultivo), contabilidade e departamento fiscal, planejamento tributário, fisco, procuradoria e julgadores administrativos"
otimizado_para_ia: true
ementa: "Nota Técnica EFD-Reinf 01/2026 republicada (ajustes nos leiautes da versão 2.1.2)"
orgao: "RFB (portal SPED)"
fonte: "http://sped.rfb.gov.br/estatico/0F/0508F1D4C64E67C775110FFEF7C49015CA7619/Nota%20t%c3%a9cnica%20EFD-Reinf%201-2026%20v2.pdf"
versao_texto: "publicação oficial"
situacao: "versão mais recente listada no portal em 23/11/2026"
palavras_chave:
  - manual oficial
  - leiaute
  - sped
  - esocial
  - efd-reinf
  - dctfweb
  - obrigacoes acessorias
  - manual leiaute nota tecnica efd reinf 01 2026 repu f01fc3 nu
---

# Nota Técnica EFD-Reinf 01/2026 republicada (ajustes nos leiautes da versão 2.1.2)

NOTA TÉCNICA EFD-REINF 01/2026 Essa Nota Técnica tem como objetivo apresentar os seguintes ajustes nos leiautes da versão 2.1.2 da EFD-Reinf:

Leiaute do R-9001: Campo {CRComl} do grupo {RComl}: alterações das alíquotas a partir de 04/2026.

<!-- figura 2b96bb8981b9 -->

> **[Figura, página 1, descrita em texto a partir da imagem]**
>
> Tabela: leiaute da EFD-Reinf, linha 54 (CRComl)
>
> | # | Elemento | Pai | ELE | TIPO | OCOR. | TAM. | DEC. | Descrição |
> |---|---|---|---|---|---|---|---|---|
> | 54 | CRComl | RComl | E | N | 1-1 | 006 | - | ver abaixo |
>
> (Os nomes das colunas não aparecem na figura.)
>
> Descrição:
> Código de Receita - CR relativo à contribuição social devida à Previdência Social sobre Comercialização de Produção, calculada segundo as regras estabelecidas na legislação em vigor.
> Validação: Deve ser um código válido, compatível com as informações prestadas nos demais eventos, observando o que segue:
> - 165701 - {classTrib} = [7] e {indCom} = [1]; alíquota = 1,7%
> - 165702 - {classTrib} <> [7] e {indCom} = [1]; alíquota = 2,5%
> - 164605 - {classTrib} = [7] e {indCom} = [1]; alíquota = 0,1%
> - 164606 - {classTrib} <> [7] e {indCom} = [1]; alíquota = 0,1%
> - 121302 - {classTrib} = [7] e {indCom} = [1, 7, 9]; alíquota = 0,25%
> - 121304 - {classTrib} <> [7] e {indCom} = [1, 7, 9]; alíquota = 0,25%
>
> A partir de 04/2026:
> - 165701 - {classTrib} = [7] e {indCom} = [1]; alíquota = 1,87%
> - 164605 - {classTrib} = [7] e {indCom} = [1]; alíquota = 0,11%
>
> Valores válidos: 165701, 165702, 164605, 164606, 121302, 121304.

<!-- figura 380644378c22 -->

> **[Figura, página 1, descrita em texto a partir da imagem]**
>
> Tabela: leiaute da EFD-Reinf, linha 58 (CRAquis)
>
> | # | Elemento | Pai | ELE | TIPO | OCOR. | TAM. | DEC. | Descrição |
> |---|---|---|---|---|---|---|---|---|
> | 58 | CRAquis | RAquis | E | N | 1-1 | 006 | - | ver abaixo |
>
> (Os nomes das colunas não aparecem na figura.)
>
> Descrição:
> Código de Receita - CR relativo a contribuição social devida à Previdência Social sobre aquisição de produção, calculada nos casos em que {indOpcCP} não for informado, segundo as regras estabelecidas na legislação em vigor, observando o que segue:
> - 165601 - {indAquis} = [1] e {tpInsc} = [1]; alíquota = 1,2%;
> - 165602 - {indAquis} = [1] e {tpInsc} = [2]; alíquota = 1,2%;
> - 165603 - {indAquis} = [2]; alíquota = 1,2%;
> - 165604 - {indAquis} = [3]; alíquota = 1,7%;
> - 164603 - {indAquis} = [1] e {tpInsc} = [1]; alíquota = 0,1%;
> - 164604 - {indAquis} = [1] e {tpInsc} = [2]; alíquota = 0,1%;
> - 164607 - {indAquis} = [2]; alíquota = 0,1%;
> - 164608 - {indAquis} = [3]; alíquota = 0,1%;
> - 121306 - {indAquis} = [1, 4, 7] e {tpInsc} = [1]; alíquota = 0,2%;
> - 121307 - {indAquis = [1, 4] e {tpInsc} = [2]; alíquota = 0,2%.
> - 121308 - {indAquis} = [2, 5] e {tpInsc} = [1]; alíquota = 0,2%;
> - 121309 - {indAquis} = [3, 6] e {tpInsc} = [1]; alíquota = 0,25%;
>
> A partir de 04/2026:
> - 165601 - {indAquis} = [1] e {tpInsc} = [1]; alíquota = 1,2% (segurado especial) ou 1,32% (produtor rural pessoa física);
> - 165602 - {indAquis} = [1] e {tpInsc} = [2]; alíquota = 1,2% (segurado especial) ou 1,32% (produtor rural pessoa física);
> - 165603 - {indAquis} = [2]; alíquota = 1,2% (segurado especial) ou 1,32% (produtor rural pessoa física);
> - 165604 - {indAquis} = [3]; alíquota = 1,87%;
> - 164603 - {indAquis} = [1] e {tpInsc} = [1]; alíquota = 0,1% (segurado especial) ou 0,11% (produtor rural pessoa física);
> - 164604 - {indAquis} = [1] e {tpInsc} = [2]; alíquota = 0,1% (segurado especial) ou 0,11% (produtor rural pessoa física);
> - 164607 - {indAquis} = [2]; alíquota = 0,1% (segurado especial) ou 0,11% (produtor rural pessoa física);
> - 164608 - {indAquis} = [3]; alíquota = 0,11%;
>
> Valores válidos: 165601, 165602, 165603, 165604, 164603, 164604, 164607, 164608, 121306, 121307, 121308, 121309.

Campo {CRAquis} do grupo {RAquis}: alterações das alíquotas a partir de 04/2026.

Campo {vlrCRAquis} do grupo {RAquis}: Inclusão da regra de valor informado.

<!-- figura 761d13942fe9 -->

> **[Figura, página 2, descrita em texto a partir da imagem]**
>
> Tabela: leiaute da EFD-Reinf, linha 59 (vlrCRAquis)
>
> | # | Elemento | Pai | ELE | TIPO | OCOR. | TAM. | DEC. | Descrição |
> |---|---|---|---|---|---|---|---|---|
> | 59 | vlrCRAquis | RAquis | E | N | 1-1 | 014 | 2 | Valor da contribuição previdenciária correspondente ao Código de Receita - CR informado em {CRAquis}, apurado de acordo com a legislação em vigor na competência. A partir de 04/2026, valor informado nos campos {vlrCPDescPR}, {vlrRatDescPR} e {vlrSenarDesc}. Origem: R-2055. |
>
> (Os nomes das colunas não aparecem na figura.)
