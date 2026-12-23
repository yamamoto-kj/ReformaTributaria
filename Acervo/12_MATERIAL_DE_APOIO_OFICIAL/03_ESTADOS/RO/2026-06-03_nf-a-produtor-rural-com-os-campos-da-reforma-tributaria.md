---
titulo: "NF-A (Produtor Rural) com os campos da Reforma Tributária"
natureza: "material de apoio oficial (não é norma)"
orgao: "SEFIN-RO, Gerência de Fiscalização, Núcleo SPED e Doc Fiscais"
ente: "Estado RO"
tipo_documento: "manual"
aplicacao_pratica: "Advocacia tributária (contencioso e consultivo), contabilidade e departamento fiscal, planejamento tributário, fisco, procuradoria e julgadores administrativos"
otimizado_para_ia: true
fonte: "https://reformatributaria.sefin.ro.gov.br/rails/active_storage/blobs/proxy/eyJfcmFpbHMiOnsiZGF0YSI6MTgyLCJwdXIiOiJibG9iX2lkIn19--69f7f9984b0df77df1cab5bde6fb4f7e80c6faf7/Emissor-NFAe-Campos-IBS_CBS.pdf?disposition=attachment"
data: "2026-06-03"
baixado_em: "2026-11-23"
sha256_fonte: "c4e43f2e5cb9edeab731a9663abfb54d9fae48d0a4653adad37f65a13dfcf1ee"
extracao_metodo: "texto do PDF (PyMuPDF 1.28.2), 17 página(s)"
coleta: "reforma-tributaria-2026-11"
aviso:
  - "Material de apoio oficial, não é norma. É a conversão fiel do documento publicado pelo órgão indicado em orgao, na data da coleta. Serve para entender a orientação do órgão; para fundamentar, cite a norma (pastas 01 a 11), nunca este texto."
palavras_chave:
  - material de apoio
  - reforma tributaria
  - estado ro
  - manual
---

# NF-A (Produtor Rural) com os campos da Reforma Tributária

<!-- página 1 -->
NF-A (PRODUTOR RURAL)
COM OS CAMPOS DA REFORMA 
TRIBUTÁRIA
GERÊNCIA DE FISCALIZAÇÃO – SEFIN/RO
NÚCLEO SPED E DOC FISCAIS
GERÊNCIA DE FISCALIZAÇÃO

<!-- página 2 -->
Novos campos (tributação)

<!-- página 3 -->
CST
Indica como a operação é tributada, especificando o 
tratamento fiscal aplicado e informando se há benefícios, 
como redução de alíquota, isenção ou imunidade.

<!-- figura 444c1bbe1759 -->

> **[Figura, página 3, descrita em texto a partir da imagem]**
>
> Tabela: CST do IBS/CBS (códigos e descrições)
>
> | Código | Descrição |
> |---|---|
> | 000 | Tributação integral |
> | 010 | Tributação com alíquotas uniformes |
> | 011 | Tributação com alíquotas uniformes reduzidas |
> | 200 | Alíquota reduzida |
> | 220 | Alíquota fixa |
> | 221 | Alíquota fixa proporcional |
> | 222 | Redução de Base de Cálculo |
> | 400 | Isenção |
> | 410 | Imunidade e não incidência |
> | 510 | Diferimento |
> | 515 | Diferimento com redução de alíquota |
> | 550 | Suspensão |
> | 620 | Tributação Monofásica |
> | 800 | Transferência de crédito |
> | 810 | Ajuste de IBS na ZFM |
> | 811 | Ajustes |
> | 820 | Tributação em declaração de regime específico |
> | 830 | Exclusão da Base de Cálculo |

<!-- figura 059e3630d36d -->

> **[Figura, página 3, descrita em texto a partir da imagem]**
>
> Exemplo: XML de NF-e com o grupo IBSCBS
>
> Destaques em amarelo em `<det nItem="1">` e `<IBSCBS>`; seta vermelha para `<CST>`.
>
> ```xml
> <NFe xmlns="http://www.portalfiscal.inf.br/nfe">
>   <infNFe Id="(chave de exemplo)" versao="4.00">
>     <ide> <cUF>11</cUF> ... 1.0</verProc> </ide>
>     <emit> <CNPJ>(dado de exemplo) ... <CRT>3</CRT> </emit>
>     <dest> <CNPJ>(dado de exemplo) ... .com</email> </dest>
>     <det nItem="1">
>       <prod> <cProd>97626< ... t>1</indTot> </prod>
>       <imposto>
>         <ICMS> <ICMS51> <ori ... C> </ICMS51> </ICMS>
>         <IPI> <cEnq>999</cEn ... CST> </IPINT> </IPI>
>         <PIS> <PISOutr> <CST ... S> </PISOutr> </PIS>
>         <COFINS> <COFINSOutr ... OFINSOutr> </COFINS>
>         <IBSCBS>
>           <CST>200</CST>
>           <cClassTrib>200036</cClassTrib>
>           <gIBSCBS> <vBC>28538 ... > </gCBS> </gIBSCBS>
>         </IBSCBS>
>       </imposto>
>       <infAdProd>Qtde apresentacao=88 //</infAdProd>
>     </det>
>     <total>
> ```

<!-- página 4 -->
cClassTrib
Estabelece a ligação com os dispositivos da LC 214/2025, 
auxiliando na interpretação da operação realizada pelo 
contribuinte e esclarecendo o enquadramento conforme a 
legislação aplicável.

<!-- figura 3826ca083840 -->

> **[Figura, página 2, descrita em texto a partir da imagem]**
>
> Diagrama: XML da NF-e, grupo IBSCBS dentro de imposto
>
> Três blocos ligados por setas azuis: `imposto` → `IBSCBS` (destacado em amarelo, com seta vermelha) → `gIBSCBS` (destacado) → `gIBSUF`, `gIBSMun` e `gCBS` (destacados), que apontam para o mesmo grupo de filhos.
>
> Ocorrências numéricas e descrições não aparecem; "opcional" = caixa tracejada.
>
> - `prod` (recolhido)
> - `imposto` (em ordem)
>   - `vTotTrib` (opcional)
>   - grupo de escolha, sem nome visível (opcional, recolhido)
>   - `PIS` (opcional)
>   - `PISST` (opcional)
>   - `COFINS` (opcional)
>   - `COFINSST` (opcional)
>   - `ICMSUFDest` (opcional)
>   - `IS` (opcional)
>   - `IBSCBS` (opcional), em ordem:
>     - `CST`
>     - `cClassTrib`
>     - `indDoacao` (opcional)
>     - escolha opcional (um destes):
>       - `gIBSCBS`, em ordem:
>         - `vBC`
>         - sequência:
>           - `gIBSUF`
>           - `gIBSMun`
>           - `vIBS`
>         - `gCBS`
>         - `gTribRegular` (opcional)
>         - `gTribCompraGov` (opcional)
>       - `gIBSCBSMono`
>       - `gTransfCred`
>       - `gAjusteCompet`
>     - `gEstornoCred` (opcional)
>     - escolha opcional (um destes):
>       - `gCredPresOper`
>       - `gCredPresIBSZFM`
> - `impostoDevol` (opcional)
>
> Grupo detalhado à direita (apontado por `gIBSUF`, `gIBSMun` e `gCBS`; nomes mostrados os do IBS UF), em ordem: `pIBSUF`, `gDif` (opcional), `gDevTrib` (opcional), `gRed` (opcional), `vIBSUF`.

<!-- figura 839c8a13241b -->

> **[Figura, página 4, descrita em texto a partir da imagem]**
>
> Tabela: cClassTrib do CST 410 (Imunidade e não incidência)
>
> Linha do CST: `410` Imunidade e não incidência, linha expandida (ícone cinza "não" na coluna seguinte, cortada).
>
> | Código | Descrição Reduzida |
> |---|---|
> | 410001 | Fornecimento de bonificações quando constem no documento fiscal e que não dependam de evento posterior |
> | 410002 | Transferências entre estabelecimentos pertencentes ao mesmo contribuinte |
> | 410003 | Doações sem contraprestação em benefício do doador |
> | 410004 | Exportações de bens e serviços |
> | 410005 | Fornecimentos realizados pela União, pelos Estados, pelo Distrito Federal e pelos Municípios |
> | 410006 | Fornecimentos realizados por entidades religiosas e templos de qualquer culto |
> | 410007 | Fornecimentos realizados por partidos políticos |
> | 410008 | Fornecimentos de livros, jornais, periódicos e do papel destinado a sua impressão |
> | 410009 | Fornecimentos de fonogramas e videofonogramas musicais produzidos no Brasil |

<!-- figura 059e3630d36d -->

> **[Figura, página 4, descrita em texto a partir da imagem]**
>
> Exemplo: XML de NF-e com o grupo IBSCBS
>
> Destaques em amarelo em `<det nItem="1">` e `<IBSCBS>`; seta vermelha para `<CST>`.
>
> ```xml
> <NFe xmlns="http://www.portalfiscal.inf.br/nfe">
>   <infNFe Id="(chave de exemplo)" versao="4.00">
>     <ide> <cUF>11</cUF> ... 1.0</verProc> </ide>
>     <emit> <CNPJ>(dado de exemplo) ... <CRT>3</CRT> </emit>
>     <dest> <CNPJ>(dado de exemplo) ... .com</email> </dest>
>     <det nItem="1">
>       <prod> <cProd>97626< ... t>1</indTot> </prod>
>       <imposto>
>         <ICMS> <ICMS51> <ori ... C> </ICMS51> </ICMS>
>         <IPI> <cEnq>999</cEn ... CST> </IPINT> </IPI>
>         <PIS> <PISOutr> <CST ... S> </PISOutr> </PIS>
>         <COFINS> <COFINSOutr ... OFINSOutr> </COFINS>
>         <IBSCBS>
>           <CST>200</CST>
>           <cClassTrib>200036</cClassTrib>
>           <gIBSCBS> <vBC>28538 ... > </gCBS> </gIBSCBS>
>         </IBSCBS>
>       </imposto>
>       <infAdProd>Qtde apresentacao=88 //</infAdProd>
>     </det>
>     <total>
> ```

<!-- página 5 -->
Portal da Conformidade Fácial – SVRS:  https://dfe-portal.svrs.rs.gov.br/
Onde consultar CST e cClassTrib

<!-- página 6 -->
Portal da Conformidade Fácial – SVRS:  https://dfe-portal.svrs.rs.gov.br/
Onde consulta CST e cClassTrib

<!-- página 7 -->
Onde consulta CST e cClassTrib
Portal da Conformidade Fácial – SVRS:  https://dfe-portal.svrs.rs.gov.br/

<!-- figura 5cc9d8230bfc -->

> **[Figura, página 5, descrita em texto a partir da imagem]**
>
> Tela: Portal da Conformidade Fácil
>
> Menu: Home, Sobre, Avisos, Notícias, Serviços, Documentos, Legislação.
>
> - **Sobre:** "Conformidade Fácil é um projeto das Administrações Tributárias que tem por objetivo fornecer mecanismos e ferramentas que auxiliam os contribuintes emissores de documentos fiscais e integradores de sistemas a obterem com sucesso a autorização dos documentos fiscais em conformidade com as regras de validação dos sistemas de autorização." Botão `Mais informações`.
> - **Avisos:** SVRS 03/03/2026, "Implantação no ambiente de produção da versão 1.13 da NT da Reforma Tributária"; Coordenação Técnica do ENCAT 02/03/2026, "Atualização das Notas Técnicas 2026.001"; SEFAZ Virtual RS 28/10/2025, "Melhoria na Consulta do CCC". `Mais avisos`.
> - **Notícias** (Coordenação Técnica do ENCAT): 12/12/2025, "CGIBS e Receita Federal publicam documentação técnica oficial da Declaração de Regimes Específicos (DeRE)"; 02/12/2025, "Comitê Gestor do IBS e Receita Federal divulgam orientações sobre a entrada em vigor da CBS e do IBS em 1º de janeiro de 2026"; 14/11/2025, "Comitê Gestor lança cartilha para orientar a emissão da Nota Fiscal Eletrônica do IBS". `Mais notícias`.
> - **Serviços:** Assistente para Classificação Tributária; Conformidade Fácil; Conformidade Fácil - NFe/NFCe; Relação dos Serviços Web; **Tabela Classificação Tributária** (destacado com caixa e seta laranja); Tabela Crédito Presumido.

<!-- figura fbefdbc1a380 -->

> **[Figura, página 6, descrita em texto a partir da imagem]**
>
> Tela: Reforma Tributária do Consumo - Visão Agrupada por Código de Situação Tributária (CST)
>
> Situação (CST), destacada com caixa vermelha. Colunas: Código, Descrição, Indicadores (Exige Tributação; Reduções: BC, Alíquota; Transferência de Crédito; Diferimento; Monofásica; Crédito Presumido IBS ZFM; Ajuste de Crédito).
>
> | CST | Descrição | Exige Tributação | Red. BC | Red. Alíquota | Transf. Crédito | Diferimento | Monofásica | Créd. Presumido IBS ZFM | Ajuste de Crédito |
> |---|---|---|---|---|---|---|---|---|---|
> | 200 | Alíquota reduzida | Sim | Não | Sim | Não | Não | Não | Não | Não |
>
> Classificação (cClassTrib). Indicadores: Reduções percentuais (IBS, CBS), Tributação Regular, Crédito Presumido, Estorno de Crédito; mais Tipo de Alíquota, DFes Relacionados, Nº Anexo e ícones de legislação e visualização.
>
> | Código | Descrição Reduzida | IBS | CBS | Trib. Regular | Créd. Presumido | Estorno | Tipo de Alíquota | DFes | Nº Anexo |
> |---|---|---|---|---|---|---|---|---|---|
> | 200001 | Aquisições realizadas entre empresas autorizadas a operar em zonas de processamento de exportação | 100.00 | 100.00 | Não | Não | Não | 2 - Padrão | CTE, NFE, NFSE | - |
> | 200002 | Fornecimento ou importação para produtor rural não contribuinte ou TAC | 100.00 | 100.00 | Não | Não | Não | 2 - Padrão | NFCE, NFE | - |
> | 200003 | Vendas de produtos destinados à alimentação humana (Anexo I) | 100.00 | 100.00 | Não | Não | Não | 2 - Padrão | NFCE, NFE | 1 |
> | 200004 | Venda de dispositivos médicos (Anexo XII) | 100.00 | 100.00 | Não | Não | Não | 2 - Padrão | NFCE, NFE, NFSE | 12 |

<!-- figura fbefdbc1a380 -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Tela: Reforma Tributária do Consumo - Visão Agrupada por Código de Situação Tributária (CST)
>
> Situação (CST), destacada com caixa vermelha. Colunas: Código, Descrição, Indicadores (Exige Tributação; Reduções: BC, Alíquota; Transferência de Crédito; Diferimento; Monofásica; Crédito Presumido IBS ZFM; Ajuste de Crédito).
>
> | CST | Descrição | Exige Tributação | Red. BC | Red. Alíquota | Transf. Crédito | Diferimento | Monofásica | Créd. Presumido IBS ZFM | Ajuste de Crédito |
> |---|---|---|---|---|---|---|---|---|---|
> | 200 | Alíquota reduzida | Sim | Não | Sim | Não | Não | Não | Não | Não |
>
> Classificação (cClassTrib). Indicadores: Reduções percentuais (IBS, CBS), Tributação Regular, Crédito Presumido, Estorno de Crédito; mais Tipo de Alíquota, DFes Relacionados, Nº Anexo e ícones de legislação e visualização.
>
> | Código | Descrição Reduzida | IBS | CBS | Trib. Regular | Créd. Presumido | Estorno | Tipo de Alíquota | DFes | Nº Anexo |
> |---|---|---|---|---|---|---|---|---|---|
> | 200001 | Aquisições realizadas entre empresas autorizadas a operar em zonas de processamento de exportação | 100.00 | 100.00 | Não | Não | Não | 2 - Padrão | CTE, NFE, NFSE | - |
> | 200002 | Fornecimento ou importação para produtor rural não contribuinte ou TAC | 100.00 | 100.00 | Não | Não | Não | 2 - Padrão | NFCE, NFE | - |
> | 200003 | Vendas de produtos destinados à alimentação humana (Anexo I) | 100.00 | 100.00 | Não | Não | Não | 2 - Padrão | NFCE, NFE | 1 |
> | 200004 | Venda de dispositivos médicos (Anexo XII) | 100.00 | 100.00 | Não | Não | Não | 2 - Padrão | NFCE, NFE, NFSE | 12 |

<!-- figura c57043232331 -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Tela: cClassTrib 200003 e a lista de NCM do anexo
>
> No topo, CST 200 (Alíquota reduzida): Exige Tributação sim, Redução de Alíquota sim, demais indicadores não.
>
> Linha destacada em vermelho: `200003`, "Vendas de produtos destinados à alimentação humana (Anexo I)", redução IBS 100.00, CBS 100.00, Tributação Regular/Crédito Presumido/Estorno: não, Tipo de Alíquota "2 - Padrão", DFes "NFCE, NFE", Anexo 1.
>
> Balões:
> - Sobre os percentuais: "Percentuais de redução permitidos pela LC 214/2025. O emissor da NFA-e já utilizará tais percentuais na apuração da alíquota efetiva."
> - Sobre o anexo: "Lista de NCM que são **permitidos** ou **vedados** para aquele cClassTrib. Estão relacionados nos anexos da LC 214/2025."
>
> Janela "Anexo: 1", Legislação: https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm#art125
>
> | Tipo de Código | Código | Vigência: Início | Vigência: Fim | Permissão |
> |---|---|---|---|---|
> | NCM | 03024700 | 01/01/2026 | - | PERMITIDO |
> | NCM | 03024910 | 01/01/2026 | - | PERMITIDO |
> | NCM | 03021900 | 01/01/2026 | - | VEDADO |

<!-- página 8 -->
Onde consulta CST e cClassTrib
Portal da Conformidade Fácial – SVRS:  https://dfe-portal.svrs.rs.gov.br/

<!-- página 9 -->
Emissor NFA-e
Janela de inserção do 
produto:
Dados do produto e 
tributação do ICMS 
segue como antes.
Campos IBS x CBS: 
selecionar para preencher
Seja produtor contribuinte 
ou não.

<!-- figura 2c34df05b329 -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Tela: NFe Avulsa (emissão)
>
> - Endereço: `*UF` (Rondônia), `*Município` (ROLIM DE MOURA).
> - **PRODUTOS:** colunas Descrição, Unidade, Quantidade, Valor Unitário, Alíquota ICMS(%), IBS CBS, Valor Total, Ação; botão `ADICIONAR PRODUTO` (cursor sobre ele).
> - **FRETE:** `*Frete` ("9 - Sem frete").
> - **DADOS DE PAGAMENTO:** `*Forma de Pagamento` (vazio).
> - **TOTAL:** Total da Base de cálculo ICMS (0,00), Valor Total do ICMS (0,00), Valor Total de Produtos e serviços, Valor Total da NF-e.

<!-- página 10 -->
Emissor NFA-e
Janela de inserção do produto:
Campos IBS x CBS: selecionar o 
CST e o cClassTrib
CST do ICMS é diferente do CST 
do IBS (ainda que possuam 
códigos semelhantes).

<!-- figura 4a22e0106d10 -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Tela: emissor NFA-e, janela "Informações do produto"
>
> "Documentos de Referência": 1. Tabela Resumo de Benefícios Tributários Concedidos à Produção Rural; 2. Pauta e Boletim de Preços.
>
> Campos (exemplo preenchido): `*Utilizar dados da pauta` = Sim; `*Seção` = PECUÁRIA; `*Grupo/Tipo` = BOVINO DE CORTE; `*Descrição` = Bovino, Macho (0 a 12 meses); `*Código da Operação` = 5949 - Outra saída de mercadoria ou prestação de serviço não especificado; `Código do Produto` = 1; `NCM` = 01022990; `*Unidade comercial` = Unidade (UN); `*Quantidade comercial` = 1; `*Valor unitário(0,0000)` = 3.000,0000; `Valor do Frete` = 500; `Valor do Seguro` = 300; `Valor do Desconto` = 200.

<!-- página 11 -->
Emissor NFA-e
CST X CLASSTRIB IMPLEMENTADOS
000 – Tributação Integral
000001 → Tributação normal de IBS e CBS. 
200 – Alíquota Zero / Regimes Favorecidos
200003 → Cesta Básica Nacional. 
200014 → Hortaliças, frutas e ovos. 
200034 → Alimentos do Anexo VII. 
200036 → Produtos agropecuários e extrativistas in natura. 
200038 → Insumos agropecuários e aquícolas. 
410 – Não Incidência
410001 → Bonificações. 
410002 → Transferências entre estabelecimentos do mesmo titular. 
410014 → Produtor rural não contribuinte. 
410029 → Operações apenas com obrigação acessória do ICMS. 
410031 → Operações anteriores à vigência do IBS/CBS. 
410999 → Demais operações não onerosas sem tributação prevista.

<!-- página 12 -->
Emissor NFA-e 
Detalhe da tributação IBS 
e CBS:
Cada item terá um 
componente de 
detalhamento.

<!-- figura 6c918a1501a1 -->

> **[Figura, página 12, descrita em texto a partir da imagem]**
>
> Tela: NFe Avulsa com produto incluído
>
> Endereço: `CEP`, `Telefone`, `*UF` (Rondônia), `*Município` (ROLIM DE MOURA).
>
> **PRODUTOS:**
>
> | Descrição | Unidade | Quantidade | Valor Unitário | Alíquota ICMS(%) | IBS CBS | Valor Total | Ação |
> |---|---|---|---|---|---|---|---|
> | Bovino, Macho (0 a 12 meses) | UN | 1 | 3.000,0000 | | `Ver detalhes` | 3.000,00 | `alterar` / `remover` |
>
> Botão `ADICIONAR PRODUTO`. Seções FRETE (`*Frete`, vazio) e DADOS DE PAGAMENTO (`*Forma de Pagamento`, vazio).

<!-- página 13 -->
Emissor NFA-e 
PRODUTOR CONTRIBUINTE
Além dos valores individuais (por item), o sistema totalizará os 
valores da tributação (considerando todos os itens da NFA-e).

<!-- página 14 -->
Emissor NFA-e 
PRODUTOR NÃO CONTRIBUINTE
Além dos valores individuais (por item), o sistema totalizará os 
valores da tributação (considerando todos os itens da NFA-e).

<!-- figura 04a4ea1f2cc9 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Tela: Detalhamento IBS/CBS (CST 200, redução de 60%)
>
> | Campo | Valor |
> |---|---|
> | **Base de Cálculo (vBC)** | 3.600,00 |
> | Redução de Alíquota IBS % | 60,00 |
> | Alíquota IBS (UF) % | 0,1000 |
> | Alíquota Efetiva IBS (UF) % | 0,04 |
> | Valor do IBS (UF) | 1,44 |
> | Alíquota IBS (Município) % | 0,0000 |
> | Alíquota Efetiva IBS (Município) % | 0,00 |
> | Valor do IBS (Município) | 0,00 |
> | **Total do IBS (UF + Município)** (destacado em vermelho) | 1,44 |
> | Alíquota CBS % | 0,9000 |
> | Redução de Alíquota CBS % | 60,00 |
> | Alíquota Efetiva CBS % | 0,36 |
> | **Valor CBS** (destacado em vermelho) | 12,96 |
> | CST | 200 |
> | cClassTrib | 200036 |
>
> Botão `FECHAR`.

<!-- figura 6494d73deb8d -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Tela: totais da NFA-e com IBS/CBS
>
> **TOTAL:** Total da Base de cálculo ICMS 0,00; Valor Total do ICMS 0,00; Valor Total de Produtos e serviços 3.000,00; Valor Total da NF-e 3.600,00.
>
> **TOTAL IBS CBS:** Valor Total do IBS UF 1,44; Valor Total do IBS Município 0,00. Destacados em vermelho: Valor Total IBS 1,44; Valor Total CBS 12,96; Valor Total Base de cálculo IBS CBS 3.600,00.

<!-- figura 5c51c653890d -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Tela: Detalhamento IBS/CBS (CST 410, sem tributação)
>
> | Campo | Valor |
> |---|---|
> | **Base de Cálculo (vBC)** (destacado em vermelho) | 0,00 |
> | Redução de Alíquota IBS % | 0,00 |
> | Alíquota IBS (UF) % | 0,1000 |
> | Alíquota Efetiva IBS (UF) % | 0,00 |
> | Valor do IBS (UF) | 0,00 |
> | Alíquota IBS (Município) % | 0,0000 |
> | Alíquota Efetiva IBS (Município) % | 0,00 |
> | Valor do IBS (Município) | 0,00 |
> | **Total do IBS (UF + Município)** (destacado) | 0,00 |
> | Alíquota CBS % | 0,9000 |
> | Redução de Alíquota CBS % | 0,00 |
> | Alíquota Efetiva CBS % | 0,00 |
> | **Valor CBS** (destacado) | 0,00 |
> | CST | 410 |
> | cClassTrib | 410014 |
>
> Botão `FECHAR`.

<!-- figura c8cb5be995cf -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Tela: totais da NFA-e zerados
>
> **TOTAL:** Total da Base de cálculo ICMS 0,00; Valor Total do ICMS 0,00; Valor Total de Produtos e serviços 0,00; Valor Total da NF-e 0,00.
>
> **TOTAL IBS CBS:** Valor Total do IBS UF 0,00; Valor Total do IBS Município 0,00. Destacados em vermelho: Valor Total IBS 0,00; Valor Total CBS 0,00; Valor Total Base de cálculo IBS CBS 0,00.

<!-- figura 04a4ea1f2cc9 -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Tela: Detalhamento IBS/CBS (CST 200, redução de 60%)
>
> | Campo | Valor |
> |---|---|
> | **Base de Cálculo (vBC)** | 3.600,00 |
> | Redução de Alíquota IBS % | 60,00 |
> | Alíquota IBS (UF) % | 0,1000 |
> | Alíquota Efetiva IBS (UF) % | 0,04 |
> | Valor do IBS (UF) | 1,44 |
> | Alíquota IBS (Município) % | 0,0000 |
> | Alíquota Efetiva IBS (Município) % | 0,00 |
> | Valor do IBS (Município) | 0,00 |
> | **Total do IBS (UF + Município)** (destacado em vermelho) | 1,44 |
> | Alíquota CBS % | 0,9000 |
> | Redução de Alíquota CBS % | 60,00 |
> | Alíquota Efetiva CBS % | 0,36 |
> | **Valor CBS** (destacado em vermelho) | 12,96 |
> | CST | 200 |
> | cClassTrib | 200036 |
>
> Botão `FECHAR`.

<!-- figura 925792ad954c -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Tabela: alíquotas de IBS e CBS, 2026 a 2029
>
> | | 2026 | 2027 | 2028 | 2029 |
> |---|---|---|---|---|
> | IBS UF | 0,1% | 0,05% | 0,05% | Aguardar legislação |
> | IBS MUN | 0,0% | 0,05% | 0,05% | Aguardar legislação |
> | CBS | 0,9% | Aguardar legislação | Aguardar legislação | Aguardar legislação |

<!-- página 15 -->
Emissor NFA-e 
ALÍQUOTAS

<!-- figura 54c79c659813 -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Tela: cClassTrib 200036 na tabela de CST (redução de 60%)
>
> "Reforma Tributária do Consumo - Visão Agrupada por Código de Situação Tributária (CST)". CST `200` Alíquota reduzida: Exige Tributação sim; Redução BC não; Redução Alíquota sim; Transferência de Crédito, Diferimento, Monofásica, Crédito Presumido IBS ZFM e Ajuste de Crédito não.
>
> Classificação (cClassTrib); setas vermelhas apontam para os percentuais de redução (60.00 / 60.00):
>
> | Código | Descrição Reduzida | Red. IBS % | Red. CBS % | Trib. Regular | Créd. Presumido | Estorno | Tipo de Alíquota | DFes Relacionados | Nº Anexo |
> |---|---|---|---|---|---|---|---|---|---|
> | 200036 | Fornecimento de produtos agropecuários, aquícolas, pesqueiros, florestais e extrativistas vegetais in natura | 60.00 | 60.00 | Não | Não | Não | 2 - Padrão | NFCE, NFE | - |
>
> "Exibindo 1 de 54 registros".

<!-- página 16 -->
Emissor NFA-e 
PERCENTUAIS DE REDUÇÃO DE ALÍQUOTA
Utilizados os percentuais do cClassTrib.

<!-- figura 04a4ea1f2cc9 -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Tela: Detalhamento IBS/CBS (CST 200, redução de 60%)
>
> | Campo | Valor |
> |---|---|
> | **Base de Cálculo (vBC)** | 3.600,00 |
> | Redução de Alíquota IBS % | 60,00 |
> | Alíquota IBS (UF) % | 0,1000 |
> | Alíquota Efetiva IBS (UF) % | 0,04 |
> | Valor do IBS (UF) | 1,44 |
> | Alíquota IBS (Município) % | 0,0000 |
> | Alíquota Efetiva IBS (Município) % | 0,00 |
> | Valor do IBS (Município) | 0,00 |
> | **Total do IBS (UF + Município)** (destacado em vermelho) | 1,44 |
> | Alíquota CBS % | 0,9000 |
> | Redução de Alíquota CBS % | 60,00 |
> | Alíquota Efetiva CBS % | 0,36 |
> | **Valor CBS** (destacado em vermelho) | 12,96 |
> | CST | 200 |
> | cClassTrib | 200036 |
>
> Botão `FECHAR`.

<!-- página 17 -->
Obrigatoriedade novos campos
Nota Técnica NF-e 2025.002 v.1.40 (25/05/2026)  
Não haverá aplicação de 
penalidades pela falta de 
preenchimento dos 
campos de IBS/CBS nos 
documentos fiscais até o 
primeiro dia do quarto 
mês subsequente à 
publicação da parte 
comum dos 
regulamentos. 
Ato Conjunto 
RFB/CGIBS nº 1/2025

<!-- figura 2035d184264a -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Tabela: regra de validação UB12-10 (modelos 55/65)
>
> | Regra | Modelo | Descrição |
> |---|---|---|
> | UB12-10 | 55/65 (destacado em vermelho) | Não informado grupo de imposto IBS e CBS (tag: det/imposto/IBSCBS) |
>
> **Exceção 1**: Não se aplica à NFe de devolução de mercadorias (tag: finNFe = 4) ou NFe complementar (tag: finNFe = 2) que referencia NFe com data de emissão anterior a 2026.
>
> **Exceção 2** (realce verde): Não se aplica caso informado campo cProdANP (id: LA02) e produto está presente na Tabela de Combustíveis Sujeitos à Tributação Monofásica (coluna cProdANP).
>
> ~~Observação 1: implementação futura para homologação.~~ (riscado)
>
> **Observação 1** (verde): implementação em **homologação** para NFe com data de emissão maior ou igual a 01/07/2026 e emitente com CRT 3=Regime Normal.
>
> ~~Observação 2: implementação futura para produção.~~ (riscado)
>
> **Observação 2** (verde): implementação em **produção** para NFe com data de emissão maior ou igual a 03/08/2026 (data destacada em vermelho) e emitente com CRT 3=Regime Normal.

<!-- figura 08cefcf3e4df -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Tabela: rejeição 1115
>
> | Aplicação | cStat | Mensagem |
> |---|---|---|
> | Obrig. | 1115 | Rejeição: IBS/CBS não informado [nItem: 999] |
>
> (Linha destacada em vermelho, com seta apontando para ela.)
