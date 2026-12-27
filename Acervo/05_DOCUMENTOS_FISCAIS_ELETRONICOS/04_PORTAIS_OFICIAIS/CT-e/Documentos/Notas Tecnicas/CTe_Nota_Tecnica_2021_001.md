# CTe_Nota_Tecnica_2021_001

> Conversão automática do PDF original `CTe_Nota_Tecnica_2021_001.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Na conversão, linhas de tabela se partiram ou células se juntaram (página 4): a linha com o código pode trazer só o começo da regra, e a exceção, a condição ou o valor fica nas linhas de baixo, sem o código. Este documento tem tabelas sem linhas desenhadas, e a verificação não enxerga todas: a lista de páginas pode estar incompleta. Leia todas as tabelas no PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

> **Texto riscado sem marca.** O que o PDF risca foi retirado e não vale. Na conversão, parte desse texto ficou sem a marca ~~assim~~ (página 6) e parece vigente. Confira na linha "Riscado no original", no fim da página: ela traz o que o PDF risca ali. Na dúvida, vale o PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->

<!-- figura 89d67b2aad7b -->

> **[Figura, página 1, descrita em texto a partir da imagem]**
>
> Texto: Capa da Nota Técnica 2021.001 do CT-e
>
> Logotipos: CTe (Conhecimento de Transporte Eletrônico), GTVe (Guia de Transporte de Valores Eletrônico), CTeOS (Conhecimento de Transporte Eletrônico - Outros serviços) e ENCAT.
>
> Projeto Conhecimento de Transporte Eletrônico
> Nota Técnica 2021.001
> Versão 1.00 – janeiro de 2021

Projeto Conhecimento de Transporte Eletrônico Nota Técnica 2021.001

Versão 1.00 – janeiro de 2021


<!-- página 2 -->

Página 2 de 7

Sumário

Controle de Versões ............................................................................................................................. 3

Histórico de Alterações / Cronograma .................................................................................................. 4

1 Resumo ......................................................................................................................................... 5

2 Validação de duplicidade da chave natural .................................................................................... 5

3 Desativação da rejeição para numeração inutilizada ..................................................................... 6

4 Alterações no Schema XML .......................................................................................................... 6

2


<!-- página 3 -->

Página 3 de 7

Controle de Versões

Versão Publicação Descrição

| 1.00 |  | 01/2021 |  |  | Versão inicial da NT |  |
| --- | --- | --- | --- | --- | --- | --- |

3


<!-- página 4 -->

Página 4 de 7

Histórico de Alterações / Cronograma

Versão Histórico de atualizações Implantação Homologação

Implantação

Produção

| 1.00 |  |  Observação sobre a formação da chave de unicidade de um CT-e / CTeOS |  | 05/04/2021 | 02/05/2021 |
| --- | --- | --- | --- | --- | --- |
|  |  | / GTVe; |  |  |  |
|  |  |  Tornar a UF da placa opcional em virtude da nova placa padrão Mercosul; |  |  |  |
|  |  |  Exclusão da RV de rejeição para autorização de numeração inutilizada. |  |  |  |

4


<!-- página 5 -->

Página 5 de 7

1 Resumo

| Esta Nota Técnica promove ajustes no leiaute do CT-e, CT-e OS e GTVe para adequação ao novo |  |
| --- | --- |
| padrão de placas do Mercosul que não traz mais no registro do licenciamento a informação da UF de |  |
| emplacamento do veículo, tornando facultativo o preenchimento desse campo. |  |

| Também promove uma nota explicativa sobre a regra de validação da duplicidade de chaves de acesso |  |
| --- | --- |
| visando padronizar o entendimento em todos os DF-e. |  |

| E por fim, a desativação da validação que impede autorização de CT-e cuja numeração encontra-se |  |
| --- | --- |
| inutilizada. |  |

2 Validação de duplicidade da chave natural

A Autorização de CT-e, CT-e OS e GTVe apresenta uma regra de validação que garante a unicidade da chave natural do Documento Fiscal Eletrônico composta por CNPJ/CPF, Modelo, Série e Número. Essa validação, no entanto, tolera a autorização em duplicidade em ambiente de contingência SVC desde que a chave de acesso seja diferenciada pela Forma de Emissão SVC. Prevendo a possibilidade futura de existirem múltiplos ambientes de autorização ativos, faz-se necessário esclarecer que essa validação, de modo geral, deve considerar o ambiente de autorização para o qual o documento foi transmitido, identificado pela Forma de Emissão e endereço do serviço de recepção acionado. Em caso de autorização da mesma numeração em sites distintos, cabe ao emitente tomar as providências em relação a duplicidade ou não do fato gerador representado pela numeração dos DF-e autorizados.

| Validações das Regras de Negócio CT-e |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| G181 Acessar BD CTE (Chave: CNPJ Emit, Modelo, Série, Nro): - Verificar Duplicidade de CT-e Retornar Protocolo e data de autorização. [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]. Observação: Esta validação leva em consideração o ambiente de autorização do DF-e Obrig. 204 Rej. |  |  |  |  |
| N104 Acessar BD CTE (Chave: CNPJ Emit, Modelo, Série, Nro): - Verificar Duplicidade de CT-e Retornar Protocolo e data de autorização. [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]. Observação: Esta validação leva em consideração o ambiente de autorização do DF-e Obrig. 204 Rej. |  |  |  |  |
| Q57 Acessar BD CTE (Chave: CNPJ Emit, Modelo, Série, Nro): - Verificar Duplicidade de GTVe Retornar Protocolo e data de autorização. [nProt:999999999999999][dhAut: AAAA-MM-DDTHH:MM:SS TZD]. Observação: Esta validação leva em consideração o ambiente de autorização do DF-e Obrig. 204 Rej. |  |  |  |  |

5


<!-- página 6 -->

Página 6 de 7

3 Desativação da rejeição para numeração inutilizada

As seguintes regras de validação deixam de ser aplicadas, valendo o entendimento de que a solicitação de autorização de uso se sobrepõe à inutilização numérica previamente registrada.

| Validações das Regras de Negócio CT-e |  |  |  |  |
| --- | --- | --- | --- | --- |
| # | Regra de Validação | Crítica | Msg | Efeito |
| G184 ~~Se Tipo de Emissão diferente de EPEC (tpEmis&lt;&gt;4):~~ ~~Acessar BD CTE-Inutilização~~ ~~- Número do CT-e não deve estar inutilizado~~ Obrig. 206 Rej. |  |  |  |  |
| N107 ~~Acessar BD CTE-Inutilização~~ ~~- Número do CT-e não deve estar inutilizado~~ Obrig. 206 Rej. |  |  |  |  |

4 Alterações no Schema XML

As tags de UF de emplacamento de veículo do leiaute do CT-e OS rodoviário e da GTVe passam a ser de preenchimento opcional em virtude dessa informação não existir mais no emplacamento de veículo para a placa padrão Mercosul.

<!-- figura ddfe04508f89 -->

> **[Figura, página 6, descrita em texto a partir da imagem]**
>
> Diagrama: Grupo `rodoOS` (modal rodoviário do CT-e OS), com `UF` do veículo opcional
>
> Uma seta vermelha aponta para a `UF` de `veic`, destacada em azul e desenhada como opcional (caixa tracejada).
>
> - `rodoOS`: Informações do modal Rodoviário. Filhos em ordem:
>   - escolha, um destes:
>     - `TAF`: Termo de Autorização de Fretamento – TAF
>     - `NroRegEstadual`: Número do Registro Estadual
>   - `veic` (opcional): Dados do Veículo. Filhos em ordem:
>     - `placa`: Placa do veículo
>     - `RENAVAM` (opcional): RENAVAM do veículo
>     - `prop` (opcional): Proprietário ou possuidor do Veículo. Só preenchido quando o veículo não pertencer à empresa emitente do CT-e OS. Filhos em ordem:
>       - escolha, um destes:
>         - `CPF`: Número do CPF
>         - `CNPJ`: Número do CNPJ
>       - escolha, um destes:
>         - `TAF`: Termo de Autorização de Fretamento – TAF
>         - `NroRegEstadual`: Número do Registro Estadual
>       - `xNome`: Razão Social ou Nome do proprietário
>       - sequência opcional:
>         - `IE`: Inscrição Estadual
>         - `UF`: UF
>       - `tpProp`: Tipo Proprietário ou possuidor
>     - `UF` (opcional; destacado): UF em que veículo está licenciado
>   - `infFretamento` (opcional; tem filhos não mostrados; descrição cortada na figura)

6

> **Riscado no original (texto retirado nesta versão):** G184 · Se Tipo de Emissão diferente de EPEC (tpEmis&lt;&gt;4): · Acessar BD CTE-Inutilização · - Número do CT-e não deve estar inutilizado · Obrig. · 206 · Rej. · N107 · Acessar BD CTE-Inutilização · - Número do CT-e não deve estar inutilizado · Obrig. · 206 · Rej.

<!-- página 7 -->

Página 7 de 7

<!-- figura 41f04848ddd5 -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Diagrama: Estrutura da GTV-e (`TGTVe`), com `UF` do veículo opcional
>
> Recorte da árvore, cortada em cima e embaixo. Uma seta vermelha aponta para a `UF` de `infVeiculo`, destacada em azul e desenhada como opcional (caixa tracejada).
>
> - `TGTVe`: Tipo Guia de Transporte de Valores Eletrônica (Modelo 64). Sequência, com outros filhos cortados na figura:
>   - `infCte`: Informações do CT-e do tipo GTV-e. Filhos em ordem:
>     - `ide`: Identificação da GTV-e
>     - `compl` (opcional): Dados complementares da GTV-e para fins operacionais ou comerciais
>     - `emit`: Identificação do Emitente da GTV-e
>     - `rem`: Informações do Remetente
>     - `dest`: Informações do Destinatário
>     - `origem` (opcional): Informações do endereço da origem do serviço
>     - `destino` (opcional): Informações do endereço do destino do serviço
>     - `detGTV`: Grupo de informações detalhadas da GTV-e. Filhos em ordem:
>       - `infEspecie` (`1..∞`): Informações das Espécies transportadas (tem filhos não mostrados)
>       - `qCarga`: Quantidade de volumes/malotes
>       - `infVeiculo` (`1..∞`): Grupo de informações dos veículos utilizados no transporte de valores. Filhos em ordem:
>         - `placa`: Placa do veículo
>         - `UF` (opcional; destacado): UF em que veículo está licenciado
>         - `RNTRC` (opcional): RNTRC do transportador
>     - `autXML` (opcional, `0..10`): Autorizados para download do XML do DF-e
>     - `infRespTec` (opcional): Informações do Responsável Técnico pela emissão do DF-e

7
