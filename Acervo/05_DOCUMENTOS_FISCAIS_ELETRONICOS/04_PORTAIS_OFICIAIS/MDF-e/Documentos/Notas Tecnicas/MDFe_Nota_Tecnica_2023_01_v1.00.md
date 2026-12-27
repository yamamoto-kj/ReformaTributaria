# MDFe_Nota_Tecnica_2023_01_v1.00

> Conversão automática do PDF original `MDFe_Nota_Tecnica_2023_01_v1.00.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.

> **Tabelas: leia no PDF.** Na conversão, linhas de tabela se partiram ou células se juntaram (página 4): a linha com o código pode trazer só o começo da regra, e a exceção, a condição ou o valor fica nas linhas de baixo, sem o código. Este documento tem tabelas sem linhas desenhadas, e a verificação não enxerga todas: a lista de páginas pode estar incompleta. Leia todas as tabelas no PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

> **Texto riscado sem marca.** O que o PDF risca foi retirado e não vale. Na conversão, parte desse texto ficou sem a marca ~~assim~~ (página 5) e parece vigente. Confira na linha "Riscado no original", no fim da página: ela traz o que o PDF risca ali. Na dúvida, vale o PDF. Páginas contadas pelo arquivo PDF; verificado em 26/12/2026.

<!-- página 1 -->

Projeto Manifesto Eletrônico de Documentos Fiscais Nota Técnica 2023.001

Permitir Encerramento e Consulta Não Encerrados independente da

Situação do Emitente

Versão 1.00 – março de 2023


<!-- página 2 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2023.001 v1.00

Sumário

Controle de Versões ............................................................................................................................. 3

Histórico de Alterações / Cronograma .................................................................................................. 4

1 Resumo ......................................................................................................................................... 5

2 Desativação da rejeição da Situação do Emitente no encerramento ............................................. 5

3 Desativação da rejeição da Situação do Emitente no serviço de consulta MDFe não encerrados . 5

4 Correção da Observação do MOC Anexo I em relação ao tamanho do campo placa no modal rodoviário ............................................................................................................................................. 6

Página 2 / 6


<!-- página 3 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2023.001 v1.00

Controle de Versões

Versão Publicação Descrição

| 1.00 | 03/2023 | Versão inicial da NT |
| --- | --- | --- |

Página 3 / 6


<!-- página 4 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2023.001 v1.00

Histórico de Alterações / Cronograma

Versão Histórico de atualizações Implantação Homologação

Implantação

Produção

| 1.00 |  |  Desativar rejeição da situação do emitente no encerramento do MDFe |  | 03/2023 | 04/2023 |
| --- | --- | --- | --- | --- | --- |
|  |  |  Desativar rejeição da situação do emitente na consulta MDFe não |  |  |  |
|  |  | encerrados |  |  |  |
|  |  |  Correção do tamanho da placa no leiaute do MDFe |  |  |  |

Página 4 / 6


<!-- página 5 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2023.001 v1.00

1 Resumo

Esta Nota Técnica modifica a regra de validação do evento de encerramento do MDFe para permitir

que filiais possam encerrar os MDFe mesmo que em situação cadastral diferente de ativo no CCC.

O serviço de eventos já garante que o autor e o CNPJ do certificado de transmissão sejam do mesmo

CNPJ base, portanto, impedir que um MDFe seja encerrado por filiais que deixaram de operar gera

apenas dificuldade operacional e necessidade de atendimento especializado do fisco para resolver o

problema de forma manual.

A NT também permite que os emitentes possam consultar MDFe não encerrados sem considerar a

situação cadastral da filial.

Com essa modificação, o MDFe busca trazer simplificação para as empresas de transporte.

2 Desativação da rejeição da Situação do Emitente no

encerramento

K05 ~~Emitente deve estar habilitado na base de~~ ~~dados para emissão do MDFe~~ ~~Exceção: Esta regra não será aplicada quando~~ ~~a forma de emissão do MDFe (tpEmis) for~~ ~~Regime Especial da Nota Fiscal Fácil (3)~~ ~~Observação: Se evento gerado por PAA (grupo:~~ ~~infPAA) verificar se o CNPJ do emitente está em~~ ~~situação ativa no cadastro do CNPJ MEI da RFB~~

Obrig. 203 Rej. ~~Rejeição: Emissor não habilitado para~~ emissão do MDFe

3 Desativação da rejeição da Situação do Emitente no serviço de

consulta MDFe não encerrados

H06 ~~Emitente não credenciado a emissão de MDFe~~ ~~Exceção: Esta regra não se aplica a CNPJ~~ ~~Emitente que possui vínculo ativo no cadastro de~~ ~~PAA da SVRS~~

Obrig. 203 Rej. ~~Rejeição: Emissor não habilitado para~~ emissão do MDFe

Página 5 / 6

> **Riscado no original (texto retirado nesta versão):** K05 · Emitente deve estar habilitado na base de · dados para emissão do MDFe · Exceção: Esta regra não será aplicada quando · a forma de emissão do MDFe (tpEmis) for · Regime Especial da Nota Fiscal Fácil (3) · Observação: Se evento gerado por PAA (grupo: · infPAA) verificar se o CNPJ do emitente está em · situação ativa no cadastro do CNPJ MEI da RFB · Obrig. · 203 · Rej. · Rejeição: Emissor não habilitado para · emissão do MDFe · H06 · Emitente não credenciado a emissão de MDFe · Exceção: Esta regra não se aplica a CNPJ · Emitente que possui vínculo ativo no cadastro de · PAA da SVRS · Obrig. · 203 · Rej. · Rejeição: Emissor não habilitado para · emissão do MDFe

<!-- página 6 -->

Projeto Manifesto Eletrônico de Documentos Fiscais NT 2023.001 v1.00

4 Correção da Observação do MOC Anexo I em relação ao

tamanho do campo placa no modal rodoviário

Corrige-se no MOC Anexo I 3.00b a definição do tamanho do campo placa do veículo de tração e carretas para o tamanho de 7 caracteres: Grupo veicTracao

| 51 |  | placa | 2 | Placa do veículo | E | C | 1 - 1 | 7 |  |  | ER40 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Grupo veicReboque

| 72 |  | placa | 2 | Placa do veículo | E | C | 1 - 1 |  | 7 |  | ER40 |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Página 6 / 6
