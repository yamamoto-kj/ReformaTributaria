# Orientacao-de-Preenchimento-da-NF-e---versao-1.05

> Conversão automática do PDF original `Orientacao-de-Preenchimento-da-NF-e---versao-1.05.pdf` para facilitar a busca. Tabelas e quebras de linha podem ter erros: em caso de dúvida, vale o original.


<!-- página 1 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Projeto Nota Fiscal Eletrônica Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012 Divulga orientação sobre como gerar a NF-e em situações específicas que têm suscitado dúvidas pelos Contribuintes do ICMS.

Novembro-2012

_________________________________________________________________________________________

Pág. 1 / 51


<!-- página 2 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Sumário

Orientação para informar o grupo ICMS na operação com Diferimento Parcial do ICMS...................................... 3

Dispensa da emissão da DI, DSI ou outro documento controlado pela RFB ........................................................... 4

Transferência de crédito ......................................................................................................................................... 6

NF-e Complementar .............................................................................................................................................. 12

Ressarcimento de ST ............................................................................................................................................. 18

Venda de Mercadoria a Pessoa Física Estrangeira ................................................................................................ 22

Mercadoria com unidade comercial diferente da unidade tributada. .................................................................. 25

NF-e destinada a Zona Franca de Manaus (ZFM) ................................................................................................. 28

Simples Nacional ................................................................................................................................................... 32

_________________________________________________________________________________________

Pág. 2 / 51


<!-- página 3 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Orientação para informar o grupo ICMS na operação com Diferimento Parcial do ICMS O Diferimento Parcial do ICMS é uma técnica de tributação que adia o pagamento de uma parcela do imposto devido na operação para uma etapa posterior, prevista na legislação ou no Regime Especial concedido pela unidade da Federação. Exemplo de demonstração do cálculo do ICMS de uma operação com diferimento parcial: Valor da Mercadoria R$ 1.000,00 (a) Alíquota do ICMS 18% (b) Valor do ICMS da operação (18% de R$ 1.000,00) R$ 180,00 (c) = (a) x (b) Percentual do ICMS diferido 33,33% (Previsto na legislação do Estado ou no Regime Especial concedido) (d) Valor do ICMS diferido (33,33% de R$ 180,00) R$ 60,00 (e) = (c) x (d) Valor do ICMS devido (R$ 180,00 – R$ 60,00) R$ 120,00 (f) = (c) – (d) O valor do ICMS da operação é R$ 180,00, mas a legislação permite o diferimento parcial de 33,33% deste valor, sendo devido o ICMS no valor de R$ 120,00, que corresponde à diferença do ICMS da operação (R$ 180,00) e a parcela do ICMS diferido (R$ 60,00). A informação da operação sujeita ao Diferimento Parcial no grupo ICMS51 – CST 51 – diferimento fica prejudicada, pois as informações deste grupo devem ser preenchidas somente com os dados do ICMS que está sendo diferido, não existindo campos para informar o valor do ICMS da operação, o percentual de diferimento e o valor do ICMS devido na operação. Exemplo de preenchimento do exemplo no grupo ICMS51, seguindo as regras atuais de preenchimento: &lt;ICMS&gt; &lt;ICMS51&gt; &lt;orig&gt;0&lt;/orig&gt; &lt;CST&gt;51&lt;/CST&gt; &lt;modBC&gt;3&lt;/modBC&gt; &lt;vBC&gt;1000.00&lt;/vBC&gt; &lt;pICMS&gt;18.00&lt;/pICMS&gt; &lt;vICMS&gt;60.00&lt;/vICMS&gt; este campo deve ser informado com o valor do ICMS diferido, &lt;/ICMS51&gt; não existem campos para as demais informações: ICMS devido e percentual diferido &lt;/ICMS&gt; A estrutura do grupo ICMS 51 – Diferimento deveria ter a seguinte estrutura para registrar corretamente os valores da operação: &lt;ICMS&gt; &lt;ICMS51&gt; &lt;orig&gt;0&lt;/orig&gt; &lt;CST&gt;51&lt;/CST&gt; &lt;modBC&gt;3&lt;/modBC&gt; &lt;vBC&gt;1000.00&lt;/vBC&gt; &lt;pICMS&gt;18.00&lt;/pICMS&gt;

_________________________________________________________________________________________

Pág. 3 / 51


<!-- página 4 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

&lt;vICMSOp&gt;180.00&lt;/vICMSOp&gt; Valor do ICMS da Operação (campo novo) &lt;pDif&gt;33.33&lt;/pDif &gt; Percentual de diferimento (campo novo) &lt;vICMSDif&gt;60.00&lt;/vICMSDif&gt; Valor do ICMS diferido (campo novo) &lt;vICMS&gt;120.00&lt;/vICMS&gt; Valor do ICMS devido &lt;ICMS51&gt; &lt;ICMS&gt; Assim, enquanto não houver a adequação da estrutura do ICMS 51 – Diferimento, os casos de diferimento parcial devem ser informados no grupo ICMS90 da seguinte forma: &lt;ICMS&gt; &lt;ICMS90&gt; &lt;orig&gt;0&lt;/orig&gt; &lt;CST&gt;90&lt;/CST&gt; &lt;modBC&gt;3&lt;/modBC&gt; &lt;vBC&gt;1000.00&lt;/vBC&gt; &lt;pICMS&gt;18.00&lt;/pICMS&gt; &lt;vICMS&gt;120.00&lt;/vICMS&gt; Este campo deve ser informado com o valor do ICMS devido &lt;/ICMS90&gt; &lt;/ICMS&gt; A informação de que o imposto foi parcialmente diferido e o seu valor seguido do correspondente dispositivo legal deve ser informado na tag infCpl: &lt;infAdic&gt; &lt;infCpl&gt;Operação com diferimento parcial do imposto no valor de R$ 60,00 ( 33,33% de R$ 180,00) nos termos do inciso I do art.96 do Decreto n° 1.980/07 (RICMS/PR). &lt;/infCpl&gt; &lt;/infAdic&gt;

Dispensa da emissão da DI, DSI ou outro documento controlado pela RFB

Nos casos específicos de emissão de NF-e com CFOP iniciado com 3 que não constem da exceção à regra de validação disposta abaixo, deverão ser informados os números de referência ao processo de importação (DI, DSI, NTS, etc.) ou a expressão “NIHIL” caso não haja documento de referência:

<!-- figura 3e17d7ca930c -->

> **[Figura, página 4, descrita em texto a partir da imagem]**
>
> Tabela: Regra de validação GI08.7 (CFOP de importação sem DI)
>
> | Regra | Campo | Descrição da regra | Aplic. | cStat | Efeito | Mensagem |
> |---|---|---|---|---|---|---|
> | GI08.7 | I08 | CFOP de Importação (inicia por 3) e não informado a tag DI. Exceção: a regra não se aplica para os seguintes CFOP: 3.201 - Devolução de venda de produção do estabelecimento; 3.202 - Devolução de venda de mercadoria adquirida ou recebida de terceiros; 3.211 - Devolução de venda de produção do estabelecimento sob o regime de “drawback”; 3.503 - Devolução de mercadoria exportada que tenha sido recebida com fim específico de exportação; 3.553 - Devolução de venda de bem do ativo imobilizado (NT 2010.007) | Facult. | 525 | Rej. | Rejeição: CFOP de Importação e não informado dados da DI |
>
> (A linha continua na figura seguinte; o texto foi reunido aqui. Os nomes das colunas não aparecem na figura.)

Com isso, os contribuintes que emitirem nota fiscal eletrônica referente às mercadorias importadas dispensadas da emissão da DI ou DSI deverão preencher os campos da seguinte forma:

_________________________________________________________________________________________

Pág. 4 / 51


<!-- página 5 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Recomendações de preenchimento

1. Na TAG Declaração de Importação informar: Os números de referência ao processo de importação (NTS, etc.) ou a expressão “NIHIL” no campo “Número DI/DSI/DA/DRI-E”; A data da emissão da NF-e “dd/mm/aaaa” no campo “Data Registro”; No campo “Local”, a unidade de retirada; O código “999” no campo “Número” da TAG “Adição” (o campo “Desconto” não deverá ser preenchido). Exemplo de XML: - &lt;DI&gt; &lt;nDI&gt;NIHIL&lt;/nDI&gt;

&lt;dDI&gt;2011-11-08&lt;/dDI&gt;

&lt;xLocDesemb&gt;locao de retirada&lt;/xLocDesemb&gt;

&lt;UFDesemb&gt;MG&lt;/UFDesemb&gt;

&lt;dDesemb&gt;2011-11-08&lt;/dDesemb&gt;

&lt;cExportador&gt;Fornecedor1&lt;/cExportador&gt;

- &lt;adi&gt;

&lt;nAdicao&gt;999&lt;/nAdicao&gt;

&lt;nSeqAdic&gt;1&lt;/nSeqAdic&gt;

&lt;cFabricante&gt;Fabricante1&lt;/cFabricante&gt;

&lt;/adi&gt;

&lt;/DI&gt;

Ou seja, se tiver NTS (Nota de Tributação Simplificada) ou qualquer outro documento com registro no SISCOMEX, deverá ser digitado esse número no campo "Número DI/DSI/DA/DRI- E". Fora dessas situações, aí sim o campo "Número DI/DSI/DA/DRI-E" será preenchido com a expressão "NIHIL".

2. No grupo de Informações Adicionais: Informar a justificativa da não existência de número de referência para emissão da NF-e.

_________________________________________________________________________________________

Pág. 5 / 51


<!-- página 6 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Transferência de crédito A nota fiscal eletrônica (NF-e) também será emitida nas hipóteses de transferências de crédito acumulado de ICMS em razão de exportação, diferimento ou redução da base de cálculo. De acordo com a legislação, há regras a serem observadas para a emissão da NF-e referente a essa transferência de crédito. Resumidamente, alguns procedimentos comuns que poderão ser seguidos. Para emitir a NF-e, é necessário informar nos campos próprios: 1. Como destinatário, o nome, o endereço e os números de inscrição estadual e no Cadastro Nacional de Pessoa Jurídica (CNPJ) do contribuinte ao qual se está efetuando a transferência; 2. Nas Informações Complementares do quadro “Dados Adicionais”, a expressão “Transferência de crédito acumulado de ICMS, nos termos (indicar o base legal da transferência)” e o valor, por extenso, do crédito transferido. No aplicativo gratuito emissor da NF-e, essa informação constará no campo “Informações Complementares de interesse do contribuinte” da aba “Informações Adicionais”; 3. No local destinado ao valor da operação do quadro “Cálculo do Imposto”, o valor do crédito acumulado transferido (no aplicativo gratuito de NF-e, esse valor será informado no Valor Total bruto). Nos demais campos, preencher com “0” (zero) para todos locais numéricos e obrigatórios nos quais não consta orientação específica - apenas um dígito “0” em cada, pois a NF-e trabalha com campo preenchido; 4. Como natureza da operação: “Transferência de Crédito Acumulado de ICMS”; 5. No campo “Finalidade de emissão” informar “NF-e de Ajuste”; 6. Os CFOP e CST serão os códigos 5.601/5.602 e 090, respectivamente; 7. A Nomenclatura Comum do MERCOSUL (NCM) será informada a expressão numérica “00”; 8. A “Descrição do Produto” será informada a expressão “Transferência de Crédito Acumulado de ICMS”; 9. A situação tributária do PIS e da COFINS será “Operação sem incidência da Contribuição; e 10. A “Modalidade do frete” indicar “Sem frete”.

_________________________________________________________________________________________

Pág. 6 / 51


<!-- página 7 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Atenção: Certas situações específicas disciplinadas na legislação serão informadas no quadro “Dados do Produto” da nota fiscal eletrônica. No aplicativo gratuito do emissor da NF-e, essas informações específicas abaixo relacionadas poderão ser preenchidas nas “Informações Adicionais” da aba “Produtos e Serviços”: a) O número do processo tributário administrativo do destinatário e o respectivo valor que será pago com o crédito transferido; b) O número da Declaração de Importação (DI) do destinatário e o respectivo valor do ICMS devido na importação a ser pago com o crédito transferido; c) O número, a série, a data e o valor do documento relativo à aquisição da mercadoria ou do bem. Instruções Específicas para o preenchimento dos seguintes campos da NF-e A) Identificação da Nota Fiscal eletrônica: Informar a Natureza da operação = Transferência de crédito acumulado de ICMS. Página 149 do Manual de Integração:

<!-- figura 150a5d09cdfa -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Tabela: Campo B04 natOp
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 8 | B04 | natOp | Descrição da Natureza da Operação | E | B01 | C | 1-1 | 1-60 |  | Informar a natureza da operação de que decorrer a saída ou a entrada, tais como: venda, compra, transferência, devolução, importação, consignação, remessa (para fins de demonstração, de industrialização ou outra), conforme previsto na alínea 'i', inciso I, art. 19 do CONVÊNIO S/Nº, de 15 de dezembro de 1970. |

Informar a Finalidade da emissão = “3 - NF-e de ajuste”. Página 152 do Manual de Integração:

<!-- figura b1709e457eec -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Tabela: Campo B25 finNFe
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 29 | B25 | finNFe | Finalidade de emissão da NF-e | E | B01 | N | 1-1 | 1 |  | 1- NF-e normal/ 2-NF-e complementar / 3 – NF-e de ajuste |

_________________________________________________________________________________________

Pág. 7 / 51


<!-- página 8 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

B) Produtos e Serviços da NF-e 1. Código do Produto – utilizar a expressão “CFOP” + o código do CFOP. Ex.: CFOP=5601, Código do produto = “CFOP5601”. Página 160 do Manual de Integração:

<!-- figura d348974c372f -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Tabela: Campo I02 cProd
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 101 | I02 | cProd | Código do produto ou serviço | E | I01 | C | 1-1 | 1-60 |  | Preencher com CFOP, caso se trate de itens não relacionados com mercadorias/produtos e que o contribuinte não possua codificação própria. Formato ”CFOP9999” |

2. Descrição do produto – preencher com “Transferência de crédito”. Caso o regulamento obrigue mais informações, complementar no próprio campo ou em Informações Adicionais do produto. Exemplo: Quando o crédito for ser utilizado para quitar um Processo Tributário Administrativo (PTA) = “Transferência de crédito” + texto complementar “– PTA nº xxx123456 – R$ 23.000,00 , PTA nº xxx123457 – R$ 12.000,00”. Página 160 do Manual de Integração:

<!-- figura f83da03c0541 -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Tabela: Campo I04 xProd
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 103 | I04 | xProd | Descrição do produto ou serviço | E | I01 | C | 1-1 | 1-120 |  |  |

Página 194 do Manual de Integração:

<!-- figura dc5f14190c33 -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Tabela: Grupo V - Informações adicionais do produto
>
> **V - Informações adicionais**
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 325 | V01 | infAdProd | Informações Adicionais do Produto | E | H01 | C | 0-1 | 500 |  | Norma referenciada, informações complementares, etc. |

3. Campo Código Fiscal de Operações e Prestações – informar o CFOP “5601”. Página 197 do Manual de Integração:

<!-- figura 14f57dec71e3 -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Tabela: Leiaute do campo CFOP
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 107 | I08 | CFOP | Código Fiscal de Operações e Prestações | E | I01 | N | 1-1 | 4 | | Utilizar Tabela de CFOP. |
>
> Os títulos das colunas não aparecem no recorte.

_________________________________________________________________________________________

Pág. 8 / 51


<!-- página 9 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

4. Código NCM – informar “00”. Página 160 do Manual de Integração:

<!-- figura c58d95b3eb0b -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Tabela: Campo I05 NCM
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 104 | I05 | NCM | Código NCM com 8 dígitos ou 2 dígitos (gênero) | E | I01 | N | 1-1 | 2, 8 |  | Código NCM (8 posições), informar o gênero (posição do capítulo do NCM) quando a operação não for de comércio exterior (importação/exportação) ou o produto não seja tributado pelo IPI. Em caso de item de serviço ou item que não tenham produto (Ex. transferência de crédito, crédito do ativo imobilizado, etc.), informar o código 00 (zeros) (v2.0) |

5. A Unidade Comercial, a Quantidade Comercial e o Valor Unitário de Comercialização serão informados com o dígito “0” (zero). Página 161 do Manual de Integração:

<!-- figura ed0d6304cae1 -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Tabela: Linha de títulos de leiaute (sem dados)
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura e1c0bfc3f149 -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Tabela: Campos I09, I10 e I10a (unidade, quantidade e valor unitário comercial)
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 108 | I09 | uCom | Unidade Comercial | E | I01 | C | 1-1 | 1-6 |  | Informar a unidade de comercialização do produto. |
> | 109 | I10 | qCom | Quantidade Comercial | E | I01 | N | 1-1 | 15 | 0-4 | Informar a quantidade de comercialização do produto (v2.0). |
> | 109a | I10a | vUnCom | Valor Unitário de Comercialização | E | I01 | N | 1-1 | 21 | 0-10 | Informar o valor unitário de comercialização do produto, campo meramente informativo, o contribuinte pode utilizar a precisão desejada (0-10 decimais). Para efeitos de cálculo, o valor unitário será obtido pela divisão do valor do produto pela quantidade comercial. (v2.0) |
>
> (As linhas 109 e 109a estão em azul.)

6. Valor Total Bruto dos Produtos ou Serviços – informar o valor total da transferência. Página 161 do Manual de Integração:

_________________________________________________________________________________________

Pág. 9 / 51


<!-- página 10 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

<!-- figura ea2e004a3739 -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Tabela: Leiaute do campo vProd
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 110 | I11 | vProd | Valor Total Bruto dos Produtos ou Serviços | E | I01 | N | 1-1 | 15 | 2 | |
>
> A coluna Observação está vazia.

7. A Unidade Tributável, a Quantidade Tributável e o Valor Unitário de tributação serão informados com o dígito “0” (zero). Página 161 do Manual de Integração:

<!-- figura 8bb02c3ead8f -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Tabela: Campos I13, I14 e I14a (unidade, quantidade e valor unitário tributável)
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 112 | I13 | uTrib | Unidade Tributável | E | I01 | C | 1-1 | 1-6 |  |  |
> | 113 | I14 | qTrib | Quantidade Tributável | E | I01 | N | 1-1 | 15 | 0-4 | Informar a quantidade de tributação do produto (v2.0). |
> | 113a | I14a | vUnTrib | Valor Unitário de tributação | E | I01 | N | 1-1 | 21 | 0-10 | Informar o valor unitário de tributação do produto, campo meramente informativo, o contribuinte pode utilizar a precisão desejada (0-10 decimais). Para efeitos de cálculo, o valor unitário será obtido pela divisão do valor do produto pela quantidade tributável. |
>
> (As linhas 113 e 113a estão em azul.)

8. Código de Situação Tributária – informar “90”. Página 168 do Manual de Integração:

<!-- figura 6491ece43ac6 -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Tabela: Origem da mercadoria e CST 90 do ICMS (N11 e N12)
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 233 | N11 | orig | Origem da mercadoria | E | N10 | N | 1-1 | 1 |  | Origem da mercadoria: 0 – Nacional; 1 – Estrangeira – Importação direta; 2 – Estrangeira – Adquirida no mercado interno. |
> | 234 | N12 | CST | Tributação do ICMS = 90 | E | N10 | N | 1-1 | 2 |  | Tributação pelo ICMS 90 - Outros |
>
> ("= 90" está em azul.)

9. Código de Situação Tributária de PIS e de COFINS – informar a não incidência destes tributos na operação.

_________________________________________________________________________________________

Pág. 10 / 51


<!-- página 11 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Páginas 185 e 190 do Manual de Integração:

<!-- figura 11b05d5810af -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Tabela: Campo Q02 CST do PIS
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 279 | Q02 | CST | Código de Situação Tributária do PIS | E | Q04 | N | 1-1 | 2 |  | 04 - Operação Tributável (tributação monofásica (alíquota zero)); 06 - Operação Tributável (alíquota zero); 07 - Operação Isenta da Contribuição; 08 - Operação Sem Incidência da Contribuição; 09 - Operação com Suspensão da Contribuição; |

<!-- figura 38ae6bb8d052 -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Tabela: Campo S06 CST da COFINS
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 305 | S06 | CST | Código de Situação Tributária da COFINS | E | S04 | N | 1-1 | 2 |  | 04 - Operação Tributável (tributação monofásica (alíquota zero)); 06 - Operação Tributável (alíquota zero); 07 - Operação Isenta da Contribuição; 08 - Operação Sem Incidência da Contribuição; 09 - Operação com Suspensão da Contribuição; |

C) Informações do Transportes da NF-e Informar a modalidade sem frete. Página 196 do Manual de Integração:

<!-- figura 7c1272d85cf0 -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Tabela: Grupo X - Informações do Transporte da NF-e
>
> **X - Informações do Transporte da NF-e**
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 356 | X01 | transp | Grupo de Informações do Transporte da NF-e | G | A01 |  | 1-1 |  |  |  |
> | 357 | X02 | modFrete | Modalidade do frete | E | X01 | N | 1-1 | 1 |  | 0- Por conta do emitente; 1- Por conta do destinatário/remetente; 2- Por conta de terceiros; 9- Sem frete. (V2.0) |
>
> (A linha 357 está em azul.)

_________________________________________________________________________________________

Pág. 11 / 51


<!-- página 12 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

NF-e Complementar

A Nota Fiscal Complementar é emitida para acrescentar dados e valores antes não informados no documento fiscal original, observando as definições da legislação no reajustamento de preço em razão de contrato escrito ou de qualquer outra circunstância que implique aumento no valor original da operação ou prestação tais como:

Na exportação, se o valor resultante do contrato de câmbio acarretar acréscimo ao valor da operação constante na Nota Fiscal;

Na regularização em virtude de diferença no preço, em operação ou prestação, ou na quantidade de mercadoria, quando efetuada no período de apuração do imposto em que tiver sido emitido o documento fiscal original;

Para lançamento do imposto, não efetuado em época própria, em virtude de erro de cálculo ou de classificação fiscal, ou outro, quando a regularização ocorrer no período de apuração do imposto em que tiver sido emitido o documento fiscal original.

Desse modo, o contribuinte deverá emitir nota fiscal eletrônica complementar quando o documento fiscal original consignar quantidade de mercadoria e/ou valor inferior ao da efetiva operação. Assim, essa NF-e corresponderá a diferença de quantidade ou de valor, fazendo constar na mesma o motivo de sua emissão e o número e a data da nota fiscal original, devendo o emitente escriturá-la no livro Registro de Saída no período em que for emitida. Neste documento constará também a mesma informação sobre o tipo de tributação ocorrida na operação original, ou seja, tributação normal, diferimento e outros.

Instruções Específicas para o preenchimento dos seguintes campos da NF-e (com base na versão 5.00 do Manual de Integração que contempla a versão 2.0 do XML e Notas Técnicas): O contribuinte preencherá o dado não informado na nota fiscal original e, para os demais, o complemento ou o dígito “0” (zero) nos campos numéricos e obrigatórios para os quais não constar orientação específica.

A) Identificação da Nota Fiscal eletrônica:

1. Informar a finalidade da emissão = “NF-e Complementar”. Página 152 do Manual de Orientação Contribuinte Versão 5.00:

_________________________________________________________________________________________

Pág. 12 / 51


<!-- página 13 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

<!-- figura 761ddf269d8a -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Tabela: Campo B25 finNFe
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 29 | B25 | finNFe | Finalidade de emissão da NF-e | E | B01 | N | 1-1 | 1 |  | 1- NF-e normal/ 2-NF-e complementar / 3 – NF-e de ajuste |

2. Os dados de identificação do documento fiscal original, que está sendo complementado, deverão ser informados na NF-e Complementar na aba “Notas e Conhecimentos Fiscais Referenciados”. A chave de acesso deverá ser informada quando a nota fiscal original for NF- e. A partir da página 150 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura f54f509f6ca5 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Tabela: Grupo NFref - documentos fiscais referenciados (B12a a B19)
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 16a | B12a | NFref | Grupo de informação das NF/NF-e referenciadas | G | B01 |  | 0-N |  |  | Grupo com as informações das NF/NF-e /NF de produtor/ Cupom Fiscal referenciadas. Esta informação será utilizada nas hipóteses previstas na legislação. (Ex.: Devolução de Mercadorias, Substituição de NF cancelada, Complementação de NF, etc.). (v.2.0) |
> | 17 | B13 | refNFe | Chave de acesso da NF-e referenciada | CE | B12a | N | 1-1 | 44 |  | Utilizar esta TAG para referenciar uma Nota Fiscal Eletrônica emitida anteriormente, vinculada a NF-e atual. |
> | 18 | B14 | refNF | Grupo de informação da NF modelo 1/1A referenciada | CG | B12a |  | 1-1 |  |  |  |
> | 19 | B15 | cUF | Código da UF do emitente do Documento Fiscal | E | B14 | N | 1-1 | 2 |  | Utilizar a Tabela do IBGE (Anexo IX - Tabela de UF, Município e País) |
> | 20 | B16 | AAMM | Ano e Mês de emissão da NF-e | E | B14 | N | 1-1 | 4 |  | AAMM da emissão da NF |
> | 21 | B17 | CNPJ | CNPJ do emitente | E | B14 | C | 1-1 | 14 |  | Informar o CNPJ do emitente da NF |
> | 22 | B18 | mod | Modelo do Documento Fiscal | E | B14 | N | 1-1 | 2 |  | Informar o código do modelo do Documento fiscal: 01 – modelo 01 |
> | 23 | B19 | serie | Série do Documento Fiscal | E | B14 | N | 1-1 | 1-3 |  | Informar a série do documento fiscal (informar zero se |

_________________________________________________________________________________________

Pág. 13 / 51


<!-- página 14 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

<!-- figura d2c502ed188e -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Tabela: Documentos referenciados (B20 a B20k): NF de produtor, CT-e e Cupom Fiscal
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> |  |  |  |  |  |  |  |  |  |  | inexistente). |
> | 24 | B20 | nNF | Número do Documento Fiscal | E | B14 | N | 1-1 | 1-9 |  | 1 – 999999999 |
> | 24a | B20a | refNFP | Grupo de informações da NF de produtor rural referenciada | CG | B12a |  | 1-1 |  |  |  |
> | 24b | B20b | cUF | Código da UF do emitente do Documento Fiscal | E | B20a | N | 1-1 | 2 |  | Utilizar a Tabela do IBGE (Anexo IX - Tabela de UF, Município e País) (v2.0) |
> | 24c | B20c | AAMM | Ano e Mês de emissão da NF-e | E | B20a | N | 1-1 | 4 |  | AAMM da emissão da NF de produtor (v2.0) |
> | 24d | B20d | CNPJ | CNPJ do emitente | CE | B20a | C | 1-1 | 14 |  | Informar o CNPJ do emitente da NF de produtor (v2.0) |
> | 24e | B20e | CPF | CPF do emitente | CE | B20a | C | 1-1 | 11 |  | Informar o CPF do emitente da NF de produtor (v2.0) |
> | 24f | B20f | IE | IE do emitente | E | B20a | C | 1-1 | 1-14 |  | Informar a IE do emitente da NF de Produtor ou “ISENTO” (v2.0) |
> | 24g | B20g | mod | Modelo do Documento Fiscal | E | B20a | N | 1-1 | 2 |  | Informar o código 04 – NF de Produtor ou 01- para NF avulsa (v2.0) |
> | 24h | B20h | serie | Série do Documento Fiscal | E | B20a | N | 1-1 | 1-3 |  | Informar a série do documento fiscal (informar zero se inexistente) (v2.0). |
> | 24ha | B20ha | nNF | Número do Documento Fiscal | E | B20a | N | 1-1 | 1-6 |  | 1 – 999999999 |
> | 24i | B20i | refCTe | Chave de acesso do CT-e referenciada | CE | B12a | N | 1-1 | 44 |  | Utilizar esta TAG para referenciar um CT-e emitido anteriormente, vinculada a NF-e atual - (v2.0). |
> | 24j | B20j | refECF | Informações do Cupom Fiscal referenciado | CG | B12a |  | 1-1 |  |  | Grupo do Cupom Fiscal vinculado à NF-e (v2.0). |
> | 24k | B20k | mod | Modelo do Documento Fiscal | E | B20j | C | 1-1 | 2 |  | Preencher com "2B", quando se tratar de Cupom Fiscal emitido por máquina registradora (não ECF), com "2C", quando se tratar de Cupom Fiscal PDV, ou "2D", quando se tratar de |

<!-- figura 7d0ca791c740 -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Tabela: Cupom Fiscal referenciado (continuação: B20l e B20m)
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> |  |  |  |  |  |  |  |  |  |  | Cupom Fiscal (emitido por ECF) (v2.0). |
> | 24l | B20l | nECF | Número de ordem sequencial do ECF | E | B20j | N | 1-1 | 3 |  | Informar o número de ordem sequencial do ECF que emitiu o Cupom Fiscal vinculado à NF-e (v2.0). |
> | 24m | B20m | nCOO | Número do Contador de Ordem de Operação - COO | E | B20j | N | 1-1 | 6 |  | Informar o Número do Contador de Ordem de Operação - COO vinculado à NF-e (v2.0). |

_________________________________________________________________________________________

Pág. 14 / 51


<!-- página 15 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

B) Produtos e Serviços da NF-e

1. Caso algum produto venha a ter complemento de quantidade, deverá ser informado o respectivo código e o correspondente valor do complemento. Se o complemento não se referir a algum produto, deverá ser criado código “escritural” para identificação do complemento. Exemplo: CFOP=5.949, Código do produto = “CFOP5.949”.

Página 160 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 9f04987a7020 -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Tabela: Cabeçalho das colunas do leiaute
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura ae66802bafb8 -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Tabela: Campo I02 cProd
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 101 | I02 | cProd | Código do produto ou serviço | E | I01 | C | 1-1 | 1-60 |  | Preencher com CFOP, caso se trate de itens não relacionados com mercadorias/produtos e que o contribuinte não possua codificação própria. Formato ”CFOP9999” |

2. Caso o complemento não se refira a algum produto, deverá ser informada uma descrição “escritural” para identificação do complemento. Exemplo: “Nota Fiscal Complementar referente à falta de destaque do valor do ICMS na nota fiscal original”.

3. Entretanto, há situações relacionadas à alteração de preço da mercadoria, sem alteração de quantidade, que poderão afetar escrituração fiscal em um sistema integrado. Neste caso, sugere-se que o contribuinte utilize a descrição exata da mercadoria e informe o dígito “0” (zero) nos campos de quantidade. Para facilitar o entendimento, abaixo um exemplo do XML: - &lt;prod&gt; &lt;cProd&gt;0&lt;/cProd&gt; &lt;cEAN /&gt; [preencher o código EAN, se houver] &lt;xProd&gt;Descrição Exata da Mercadoria&lt;/xProd&gt; &lt;NCM&gt;Classificação Fiscal da Mercadoria&lt;/NCM&gt; &lt;CFOP&gt;5949&lt;/CFOP&gt; &lt;uCom&gt;0&lt;/uCom&gt; &lt;qCom&gt;0.0000&lt;/qCom&gt; &lt;vUnCom&gt;10.0000000000&lt;/vUnCom&gt; &lt;vProd&gt;10.00&lt;/vProd&gt; &lt;cEANTrib /&gt;

_________________________________________________________________________________________

Pág. 15 / 51


<!-- página 16 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

&lt;uTrib&gt;0&lt;/uTrib&gt; &lt;qTrib&gt;0.0000&lt;/qTrib&gt; &lt;vUnTrib&gt;10.0000000000&lt;/vUnTrib&gt; &lt;indTot&gt;1&lt;/indTot&gt; &lt;/prod&gt; - &lt;imposto&gt; - &lt;ICMS&gt; - &lt;ICMS00&gt; &lt;orig&gt;0&lt;/orig&gt; &lt;CST&gt;00&lt;/CST&gt; &lt;modBC&gt;3&lt;/modBC&gt; &lt;vBC&gt;10.00&lt;/vBC&gt; &lt;pICMS&gt;18.00&lt;/pICMS&gt; &lt;vICMS&gt;1.80&lt;/vICMS&gt; &lt;/ICMS00&gt; &lt;/ICMS&gt;

Página 160 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura b6269bd6b4a9 -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Tabela: Cabeçalho das colunas do leiaute
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura 077a6a8cc1bb -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Tabela: Campo I04 xProd
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 103 | I04 | xProd | Descrição do produto ou serviço | E | I01 | C | 1-1 | 1-120 |  |  |

EAN - preencher o código EAN, se houver

4. Código NCM – informar “00” quando não for indicar produto ou mercadoria. Do contrário, informar a classificação fiscal do produto ou mercadoria descrita. Página 160 do Manual de Orientação Contribuinte Versão 5.00:

_________________________________________________________________________________________

Pág. 16 / 51


<!-- página 17 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

<!-- figura c58d95b3eb0b -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Tabela: Campo I05 NCM
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 104 | I05 | NCM | Código NCM com 8 dígitos ou 2 dígitos (gênero) | E | I01 | N | 1-1 | 2, 8 |  | Código NCM (8 posições), informar o gênero (posição do capítulo do NCM) quando a operação não for de comércio exterior (importação/exportação) ou o produto não seja tributado pelo IPI. Em caso de item de serviço ou item que não tenham produto (Ex. transferência de crédito, crédito do ativo imobilizado, etc.), informar o código 00 (zeros) (v2.0) |

Observação: Para todos os outros campos numéricos e obrigatórios, para os quais não constar orientação específica, preencher com o dígito “0” (zero).

C) Informações Adicionais da NF-e: O contribuinte indicará o dispositivo legal neste campo e as demais informações do documento fiscal original de interesse do contribuinte.

Página 198 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura bff14ae85efb -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Tabela: Título do grupo Z e cabeçalho do leiaute
>
> **Z - Informações Adicionais da NF-e**
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura 5956a35b2e6e -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Tabela: Campo Z03 infCpl
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 401 | Z03 | infCpl | Informações Complementares de interesse do Contribuinte | E | Z01 | C | 0-1 | 1-5000 |  |  |

D) Informações do Transporte da NF-e

Informar a modalidade sem frete, código “9”. Página 196 do Manual de Orientação Contribuinte Versão 5.00:

_________________________________________________________________________________________

Pág. 17 / 51


<!-- página 18 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

<!-- figura 5272a3d8386a -->

> **[Figura, página 18, descrita em texto a partir da imagem]**
>
> Tabela: X - Informações do Transporte da NF-e
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 356 | X01 | transp | Grupo de Informações do Transporte da NF-e | G | A01 | | 1-1 | | | |
> | 357 | X02 | modFrete | Modalidade do frete | E | X01 | N | 1-1 | 1 | | 0- Por conta do emitente; 1- Por conta do destinatário/remetente; 2- Por conta de terceiros; 9- Sem frete. (V2.0) |

Ressarcimento de ST

Há na legislação as hipóteses de restituição de indébito e a de restituição de ICMS-ST.

A restituição de indébito do ICMS, por exemplo, é o pagamento a maior do imposto ou o pagamento deste por um contribuinte não responsável pelo seu recolhimento, ocorrendo assim o fato gerador do tributo. Enquanto a restituição de ICMS-ST, esta acontece quando o fato gerador presumido não se realizou.

As orientações de preenchimento desta nota técnica serão referente ao direito à restituição do ICMS- ST.

O direito à restituição do ICMS-ST para o estabelecimento que receber mercadoria sujeita a substituição tributária somente ocorre quando o fato gerador presumido NÃO se realizou que, taxativamente, estão discriminadas na legislação as seguintes situações:

- Saída para estabelecimento de contribuinte situado em outra unidade da Federação; - Saída amparada por isenção ou não-incidência; - Perecimento, furto, roubo ou qualquer outro tipo de perda.

Com isso, o valor do imposto poderá ser restituído mediante:

- Ressarcimento junto a sujeito passivo por substituição inscrito no Cadastro de Contribuintes do ICMS deste Estado; - Abatimento de imposto devido pelo próprio contribuinte a título de substituição tributária; - Creditamento na escrita fiscal do contribuinte.

Portanto, ao preencher uma NF-e, é importante observar qual o tipo de restituição que o contribuinte está interessado: a de indébito ou a de ICMS-ST.

Instruções Específicas para o preenchimento dos seguintes campos da NF-e (com base na versão 5.00 do Manual de Integração que contempla a versão 2.0 do XML e Notas Técnicas):

_________________________________________________________________________________________

Pág. 18 / 51


<!-- página 19 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

O contribuinte preencherá o dado exigido pela legislação e, para os demais, o dígito “0” (zero) nos campos numéricos e obrigatórios os quais não constar orientação específica.

A) Identificação da Nota Fiscal eletrônica:

1. Informar a finalidade da emissão = “NF-e de Ajuste”. Página 152 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 761ddf269d8a -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Tabela: Campo B25 finNFe
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 29 | B25 | finNFe | Finalidade de emissão da NF-e | E | B01 | N | 1-1 | 1 |  | 1- NF-e normal/ 2-NF-e complementar / 3 – NF-e de ajuste |

2. Informar a Natureza da operação = “Ressarcimento de ICMS-ST” Página 149 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 150a5d09cdfa -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Tabela: Campo B04 natOp
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 8 | B04 | natOp | Descrição da Natureza da Operação | E | B01 | C | 1-1 | 1-60 |  | Informar a natureza da operação de que decorrer a saída ou a entrada, tais como: venda, compra, transferência, devolução, importação, consignação, remessa (para fins de demonstração, de industrialização ou outra), conforme previsto na alínea 'i', inciso I, art. 19 do CONVÊNIO S/Nº, de 15 de dezembro de 1970. |

B) Produtos e Serviços da NF-e

1. Código do Produto – utilizar o código do CFOP.

Exemplo: CFOP=5.603, Código do produto = “CFOP5603”.

Página 160 do Manual de Orientação Contribuinte Versão 5.00:

_________________________________________________________________________________________

Pág. 19 / 51


<!-- página 20 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

<!-- figura 9f04987a7020 -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tabela: Cabeçalho das colunas do leiaute
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura ae66802bafb8 -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tabela: Campo I02 cProd
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 101 | I02 | cProd | Código do produto ou serviço | E | I01 | C | 1-1 | 1-60 |  | Preencher com CFOP, caso se trate de itens não relacionados com mercadorias/produtos e que o contribuinte não possua codificação própria. Formato ”CFOP9999” |

2. Descrição do produto – preencher com a expressão “Ressarcimento de ICMS-ST”. Página 160 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura b6269bd6b4a9 -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tabela: Cabeçalho das colunas do leiaute
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura 077a6a8cc1bb -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tabela: Campo I04 xProd
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 103 | I04 | xProd | Descrição do produto ou serviço | E | I01 | C | 1-1 | 1-120 |  |  |

3. Código NCM – no caso de ressarcimento de ICMS-ST informar “00” Página160 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 31c8cb009e38 -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Tabela: Cabeçalho das colunas do leiaute
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

_________________________________________________________________________________________

Pág. 20 / 51


<!-- página 21 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

<!-- figura cc713a2e3659 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tabela: Campo I05 NCM
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 104 | I05 | NCM | Código NCM com 8 dígitos ou 2 dígitos (gênero) | E | I01 | N | 1-1 | 2, 8 |  | Código NCM (8 posições), informar o gênero (posição do capítulo do NCM) quando a operação não for de comércio exterior (importação/exportação) ou o produto não seja tributado pelo IPI. Em caso de item de serviço ou item que não tenham produto (Ex. transferência de crédito, crédito do ativo imobilizado, etc.), informar o código 00 (zeros) (v2.0) |

Observação: Para todos os outros campos numéricos e obrigatórios, para os quais não constar orientação específica, preencher com o dígito “0” (zero). 4. Valor Total Bruto dos Produtos ou Serviços – informar o valor total do ressarcimento.

Página 161 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 71151d608df9 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tabela: Campo I11 vProd
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 110 | I11 | vProd | Valor Total Bruto dos Produtos ou Serviços | E | I01 | N | 1-1 | 15 | 2 |  |

C) Informações Adicionais da NF-e: O contribuinte indicará o dispositivo legal neste campo e as demais informações de interesse do contribuinte.

Página 198 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura bff14ae85efb -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tabela: Título do grupo Z e cabeçalho do leiaute
>
> **Z - Informações Adicionais da NF-e**
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura 5956a35b2e6e -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Tabela: Campo Z03 infCpl
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 401 | Z03 | infCpl | Informações Complementares de interesse do Contribuinte | E | Z01 | C | 0-1 | 1-5000 |  |  |

D) F- Informações do Transporte da NF-e

Informar a modalidade sem frete, código “9”. Página 196 do Manual de Orientação Contribuinte Versão 5.00:

_________________________________________________________________________________________

Pág. 21 / 51


<!-- página 22 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

<!-- figura 5272a3d8386a -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Tabela: X - Informações do Transporte da NF-e
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 356 | X01 | transp | Grupo de Informações do Transporte da NF-e | G | A01 | | 1-1 | | | |
> | 357 | X02 | modFrete | Modalidade do frete | E | X01 | N | 1-1 | 1 | | 0- Por conta do emitente; 1- Por conta do destinatário/remetente; 2- Por conta de terceiros; 9- Sem frete. (V2.0) |

Venda de Mercadoria a Pessoa Física Estrangeira A NF-e emitida para turista estrangeiro não inscrito no Cadastro de Pessoa Física (CPF) deve seguir a mesma forma adotada para a natureza da operação como se fosse destinada ao cidadão brasileiro consumidor final. O contribuinte emitirá uma nota fiscal eletrônica de venda utilizando um CFOP de operação interna e informar os dados e o endereço original do consumidor estrangeiro: - na tag "PAÍS" o país de origem; - na tag "UF" a sigla "EX"; e - na tag "Município" selecionar a palavra EXTERIOR. Com esses procedimentos, o campo "CPF" do destinatário da NF-e será desativado para incluir esta informação. Instruções Específicas para o preenchimento dos seguintes campos da NF-e (com base na versão 5.00 do Manual de Integração que contempla a versão 2.0 do XML e Notas Técnicas):

A) Identificação do Emitente da Nota Fiscal eletrônica:

1. Informar a finalidade da emissão = “NF-e normal”. Página 152 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 761ddf269d8a -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Tabela: Campo B25 finNFe
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 29 | B25 | finNFe | Finalidade de emissão da NF-e | E | B01 | N | 1-1 | 1 |  | 1- NF-e normal/ 2-NF-e complementar / 3 – NF-e de ajuste |

2. Informar a Natureza da operação

_________________________________________________________________________________________

Pág. 22 / 51


<!-- página 23 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Página 152 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 150a5d09cdfa -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Tabela: Campo B04 natOp
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 8 | B04 | natOp | Descrição da Natureza da Operação | E | B01 | C | 1-1 | 1-60 |  | Informar a natureza da operação de que decorrer a saída ou a entrada, tais como: venda, compra, transferência, devolução, importação, consignação, remessa (para fins de demonstração, de industrialização ou outra), conforme previsto na alínea 'i', inciso I, art. 19 do CONVÊNIO S/Nº, de 15 de dezembro de 1970. |

3. Informar o Regime Tributário do estabelecimento. Página 155 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 31c8cb009e38 -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Tabela: Cabeçalho das colunas do leiaute
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura 1874cc3dd72f -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Tabela: Campo C21 CRT - Código de Regime Tributário
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 49a | C21 | CRT | Código de Regime Tributário | E | C01 | N | 1-1 | 1 |  | Este campo será obrigatoriamente preenchido com: 1 – Simples Nacional; 2 – Simples Nacional – excesso de sublimite de receita bruta; 3 – Regime Normal. (v2.0). |

B) Identificação do Destinatário da Nota Fiscal Eletrônica

Informar o nome do País de origem do turista estrangeiro, a expressão “EXTERIOR” no campo “Nome do Município” e a sigla “EX” na “UF” (Unidade da Federação). Página 156 do Manual de Orientação Contribuinte Versão 5.00:

_________________________________________________________________________________________

Pág. 23 / 51


<!-- página 24 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

<!-- figura 911445bb3f13 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Tabela: Grupo E - Identificação do Destinatário
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 62 | E01 | dest | Grupo de identificação do Destinatário da NF-e | G | A01 |  | 1-1 |  |  |  |
> | 63 | E02 | CNPJ | CNPJ do destinatário | CE | E01 | C | 1-1 | 0 ou14 |  | Informar o CNPJ ou o CPF do destinatário, preenchendo os zeros não significativos. Não informar o conteúdo da TAG se a operação for realizada com o exterior. (diagrama: escolha entre `nfe:CNPJ` - Número do CNPJ e `nfe:CPF` - Número do CPF) |
> | 64 | E03 | CPF | CPF do destinatário | CE | E01 | C | 1-1 | 11 |  | (mesma observação da linha 63) |
> | 65 | E04 | xNome | Razão Social ou nome do destinatário | E | E01 | C | 1-1 | 2-60 |  |  |
> | 66 | E05 | enderDest | Grupo de endereço do Destinatário da NF-e | G | E01 |  | 1-1 |  |  |  |
> | 67 | E06 | xLgr | Logradouro | E | E05 | C | 1-1 | 2-60 |  |  |
> | 68 | E07 | nro | Número | E | E05 | C | 1-1 | 1-60 |  |  |
> | 69 | E08 | xCpl | Complemento | E | E05 | C | 0-1 | 1-60 |  |  |
> | 70 | E09 | xBairro | Bairro | E | E05 | C | 1-1 | 1-60 |  |  |
> | 71 | E10 | cMun | Código do município | E | E05 | N | 1-1 | 7 |  | Utilizar a Tabela do IBGE (Anexo IX - Tabela de UF, Município e País). Informar ‘9999999 ‘para operações com o exterior. |
> | 72 | E11 | xMun | Nome do município | E | E05 | C | 1-1 | 2-60 |  | Informar ‘EXTERIOR ‘para operações com o exterior. |
> | 73 | E12 | UF | Sigla da UF | E | E05 | C | 1-1 | 2 |  | Informar ‘EX’ para operações com o exterior. |
> | 74 | E13 | CEP | Código do CEP | E | E05 | N | 0-1 | 8 |  | Informar os zeros não significativos. |

C) Produtos e Serviços da NF-e

1. Código Fiscal de Operações e Prestações– utilizar o código do CFOP de operação interna (5.xxx) de acordo com a legislação.

Página 160 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 9f04987a7020 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Tabela: Cabeçalho das colunas do leiaute
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura ba07bd1a845c -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Tabela: Leiaute do campo CFOP
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 107 | I08 | CFOP | Código Fiscal de Operações e Prestações | E | I01 | N | 1-1 | 4 | | Utilizar Tabela de CFOP. |
>
> Os títulos das colunas não aparecem no recorte.

D) Informações do Transporte da NF-e

_________________________________________________________________________________________

Pág. 24 / 51


<!-- página 25 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Informar a modalidade do frete Página 196 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 5272a3d8386a -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
>
> Tabela: X - Informações do Transporte da NF-e
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 356 | X01 | transp | Grupo de Informações do Transporte da NF-e | G | A01 | | 1-1 | | | |
> | 357 | X02 | modFrete | Modalidade do frete | E | X01 | N | 1-1 | 1 | | 0- Por conta do emitente; 1- Por conta do destinatário/remetente; 2- Por conta de terceiros; 9- Sem frete. (V2.0) |

E) Informações Adicionais da NF-e:

O contribuinte indicará o dispositivo legal neste campo e as demais informações de interesse do contribuinte.

Página 198 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura bff14ae85efb -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
>
> Tabela: Título do grupo Z e cabeçalho do leiaute
>
> **Z - Informações Adicionais da NF-e**
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura 5956a35b2e6e -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
>
> Tabela: Campo Z03 infCpl
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 401 | Z03 | infCpl | Informações Complementares de interesse do Contribuinte | E | Z01 | C | 0-1 | 1-5000 |  |  |

Mercadoria com unidade comercial diferente da unidade tributada. As empresas nas suas relações comerciais efetivam a negociação através de unidades de medidas já costumeiras no mercado. Tal linguagem mercantil facilita o entendimento entre as partes e agiliza o consenso na interação para a venda-compra da mercadoria. Muitas vezes a unidade de comercialização diverge da unidade apresentada ao fisco na informação do cálculo do ICMS-ST. Por isso, a Receita precisa identificar o fator de conversão entre a unidade comercial e a unidade tributária ( utilizada para o cálculo do ICMS-ST), que é obtida pela relação das unidades comerciais e tributárias. É o caso, por exemplo, da unidade comercial ser acordada como

_________________________________________________________________________________________

Pág. 25 / 51


<!-- página 26 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

“tonelada” e nos registros fiscais a unidade tributada ser adotada como “quilograma”. Isso também ocorre nas grandezas barril, fardo, arroba e outras. Com isso, conceituam-se a “Unidade Tributada” como sendo a medida quantitativa utilizada para o cálculo do ICMS-ST; e a “Unidade Comercial” aquela medida quantitativa que usualmente já vem sendo utilizada no ambiente da negociação (costume). Tais unidades devem ser vinculadas com o objetivo de alcançar a mesma quantidade envolvida na operação (exemplo: 01 (uma) tonelada representa 1.000 (mil) quilogramas). Desse modo, é importante observar que o valor unitário dessas grandezas não serão idênticos, pois o valor total bruto dos mercadorias consignado na NF-e é o mesmo para cada medida quantitativa: - 01 (uma) tonelada com preço de venda unitário de R$ 10.000,00 é o mesmo que 1.000 (mil) quilogramas com preço de venda unitário de R$ 10,00. Portanto, abaixo procedimentos específicos para emissão da nota fiscal eletrônica deverão ser observados. Instruções Específicas para o preenchimento dos seguintes campos da NF-e (com base na versão 5.00 do Manual de Integração que contempla a versão 2.0 do XML e Notas Técnicas):

A) Produtos e Serviços da NF-e 1. Na descrição do produto, o contribuinte indicará a mercadoria envolvida na operação. Página 160 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura b6269bd6b4a9 -->

> **[Figura, página 26, descrita em texto a partir da imagem]**
>
> Tabela: Cabeçalho das colunas do leiaute
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

<!-- figura 077a6a8cc1bb -->

> **[Figura, página 26, descrita em texto a partir da imagem]**
>
> Tabela: Campo I04 xProd
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 103 | I04 | xProd | Descrição do produto ou serviço | E | I01 | C | 1-1 | 1-120 |  |  |

2. Informar a unidade de medida costumeiramente utilizada no mercado (exemplo: tonelada, barril, fardo, arroba, quilograma, litro e outras), a quantidade vendida e o seu valor unitário que estão diretamente vinculados a esta medida de grandeza.

Página 161 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura 7c8427999e7d -->

> **[Figura, página 26, descrita em texto a partir da imagem]**
>
> Tabela: Cabeçalho das colunas do leiaute
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|

_________________________________________________________________________________________

Pág. 26 / 51


<!-- página 27 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

<!-- figura b7ab9a3eaced -->

> **[Figura, página 27, descrita em texto a partir da imagem]**
>
> Tabela: Campos I09, I10 e I10a (unidade, quantidade e valor unitário comercial)
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 108 | I09 | uCom | Unidade Comercial | E | I01 | C | 1-1 | 1-6 |  | Informar a unidade de comercialização do produto. |
> | 109 | I10 | qCom | Quantidade Comercial | E | I01 | N | 1-1 | 15 | 0-4 | Informar a quantidade de comercialização do produto (v2.0). |
> | 109a | I10a | vUnCom | Valor Unitário de Comercialização | E | I01 | N | 1-1 | 21 | 0-10 | Informar o valor unitário de comercialização do produto, campo meramente informativo, o contribuinte pode utilizar a precisão desejada (0-10 decimais). Para efeitos de cálculo, o valor unitário será obtido pela divisão do valor do produto pela quantidade comercial. (v2.0) |

3. .Informar a unidade de medida utilizada para o cálculo do ICMS-ST, a quantidade vendida e seu valor unitário que estão diretamente vinculados a esta medida de grandeza. Página 161 do Manual de Orientação Contribuinte Versão 5.00:

<!-- figura e74081988375 -->

> **[Figura, página 27, descrita em texto a partir da imagem]**
>
> Tabela: Campos I13, I14 e I14a (unidade, quantidade e valor unitário tributável)
>
> | # | ID | Campo | Descrição | Ele | Pai | Tipo | Ocorrência | tamanho | Dec. | Observação |
> |---|---|---|---|---|---|---|---|---|---|---|
> | 112 | I13 | uTrib | Unidade Tributável | E | I01 | C | 1-1 | 1-6 |  |  |
> | 113 | I14 | qTrib | Quantidade Tributável | E | I01 | N | 1-1 | 15 | 0-4 | Informar a quantidade de tributação do produto (v2.0). |
> | 113a | I14a | vUnTrib | Valor Unitário de tributação | E | I01 | N | 1-1 | 21 | 0-10 | Informar o valor unitário de tributação do produto, campo meramente informativo, o contribuinte pode utilizar a precisão desejada (0-10 decimais). Para efeitos de cálculo, o valor unitário será obtido pela divisão do valor do produto pela quantidade tributável. |

_________________________________________________________________________________________

Pág. 27 / 51


<!-- página 28 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

NF-e destinada a Zona Franca de Manaus (ZFM) ORIENTAÇÕES PARA PREENCHIMENTO A emissão NF-e para acobertar operações incentivadas destinadas à Zona Franca de Manaus (ZFM) e Áreas de Livre Comércio (ALC) deverá observar, para o preenchimento dos campos do documento fiscal, as recomendações que seguem:

Os exemplos de preenchimento tomam com base a seguinte operação hipotética:

UF do remetente: MG (alíquota interestadual de 7%) Valor bruto do produto sem descontos: R$ 1.000,00 Desconto comercial: R$ 200,00 Base de Cálculo do ICMS para fins de cálculo do abatimento: R$ 800,00 (R$ 1.000,00 – R$ 200,00) Valor do ICMS abatido: R$ 56,00 (7% sobre R$ 800,00) Valor da Nota: R$ 744,00 (R$ 1.000,00 – R$ 200,00 – R$ 56,00) Observação: Essa orientação não se aplica aos casos de isenção do ICMS das operações próprias e tributação pelo ICMS-ST (CST = 30). 1) Grupo de Identificação do Destinatário

Informar obrigatoriamente a Inscrição na SUFRAMA. 2) Grupo do Detalhamento de Produtos e Serviços

2.1 Informar um dos seguintes CFOP: 1203, 1204, 1208, 1209, 2203, 2204, 2208, 2209, 5109, 5110, 5151, 5152, 6109, 6110, 6122, 6123, 6151 e 6152. 2.2 Informar no campo “Valor Total Bruto dos Produtos ou Serviços” o valor do produto sem a desoneração do ICMS.

Exemplo de XML: &lt;vProd&gt;1000.00&lt;/vProd&gt; 2.3. Informar no campo “Valor do Desconto” o valor da desoneração do ICMS e demais descontos. Exemplo de XML:

&lt;vDesc&gt;256.00&lt;/vDesc&gt; Obs. R$ 200,00 referentes ao desconto comercial e R$ 56,00 de abatimento do ICMS 2.4. Informar no campo “Informações adicionais do produto” o valor da desoneração do ICMS e demais descontos. Exemplo de XML: &lt;infAdProd&gt;Valor do ICMS abatido: R$ 56,00 (7% sobre R$ 800,00) . Valor do desconto comercial: R$ 200,00.&lt;/infAdProd&gt; Obs. R$ 200,00 referentes ao desconto comercial e R$ 56,00 de abatimento do ICMS 3) Grupo de Tributação do ICMS

_________________________________________________________________________________________

Pág. 28 / 51


<!-- página 29 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

3.1 Preencher o grupo de tributação do ICMS 40 Origem da Mercadoria: “0” (“nacional”) CST: “40” (“isenta”) Valor do ICMS: informar o valor do ICMS que foi abatido na operação. Motivo da desoneração do ICMS: “7” (“SUFRAMA”) Exemplo de XML: &lt;ICMS40&gt; &lt;orig&gt;0&lt;/orig&gt; &lt;CST&gt;40&lt;/CST&gt; &lt;vICMS&gt;56.00&lt;/vICMS&gt; &lt;motDesICMS&gt;7&lt;/motDesICMS&gt; &lt;/ICMS40&gt; 4) Grupo de Tributação do PIS

Preencher o grupo de tributação do PIS não tributado CST: 06 – Operação Tributável (alíquota zero) Exemplo de XML: &lt;PISNT&gt; &lt;CST&gt;06&lt;/CST&gt; &lt;PISNT&gt; 5) Grupo de Tributação da COFINS

Preencher o grupo de tributação da COFINS não tributada CST: 06 – Operação Tributável (alíquota zero) Exemplo de XML: &lt;COFINSNT&gt; &lt;CST&gt;06&lt;/CST&gt; &lt;/COFINSNT&gt; 6) Grupo de Valores Totais da NF-e Valor Total do ICMS: &lt;ICMSTot&gt; &lt;vBC&gt;0.00&lt;/vBC&gt; &lt;vICMS&gt;0.00&lt;/vICMS&gt; &lt;vProd&gt;1000.00&lt;/vProd&gt; &lt;vDesc&gt;256.00&lt;/vDesc&gt; &lt;vIPI&gt;0.00&lt;/vIPI&gt; &lt;vPIS&gt;0.00&lt;/vPIS&gt; &lt;vCOFINS&gt;0.00&lt;/vCOFINS&gt; &lt;vNF&gt;744.00&lt;/vNF&gt; &lt;/ICMSTot&gt; 7) Grupo de Informações Adicionais

Informações Adicionais de Interesse do Fisco:

_________________________________________________________________________________________

Pág. 29 / 51


<!-- página 30 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

“Remessa para Zona Franca de Manaus ou Área de Livre Comércio. Isenção de ICMS (Convênio ICMS 65/88). Isenção de IPI (Art. 81 do RIPI - Decreto 7.212 de 15 de junho de 2010). Redução a zero das alíquotas do PIS e COFINS (art. 2º da Lei 10.996, de 15/12/2004).” ORIENTAÇÕES COMPLEMENTARES

Operações Internas no Estado do Amazonas ou nos Estados que possuam Área de Livre Comércio (ALC)

Informar um dos seguintes CFOP:

5.109 (Venda de produção do estabelecimento destinada à Zona Franca de Manaus ou Áreas de Livre Comércio); 5.110 (Venda de mercadoria, adquirida ou recebida de terceiros, destinada à Zona Franca de Manaus ou Áreas de Livre Comercio); 5.151 (Transferência de produção do estabelecimento: os produtos industrializados ou produzidos pelo estabelecimento em transferência para outro estabelecimento da mesma empresa); 5.152 (Transferência de mercadoria adquirida ou recebida de terceiros: as mercadorias adquiridas ou recebidas de terceiros para industrialização, comercialização ou para utilização na prestação de serviços e que não tenham sido objeto de qualquer processo industrial no estabelecimento, transferidas para outro estabelecimento da mesma empresa).

Operações com cobrança de ICMS por Substituição Tributária (ST)

Utilizar o grupo de CST 30 (“Tributação do ICMS 30 - Isenta e com cobrança de ICMS por ST”); Informar CFOP do grupo 6400 ou 5400 (“Saídas de mercadorias sujeitas ao regime de ST”) adequado ao tipo de operação (ex. 6401, 6403 etc); Incluir o valor do abatimento do ICMS no campo “Valor do Desconto” do produto; Seguir as demais orientações desta Nota Técnica.

Operações de devolução

Na emissão de NF-e de entrada, referente a mercadoria retornada de ZFM ou ALC, utilizar os seguintes CFOP:

Operações internas:

o 1.203 (Devolução de venda de produção do estabelecimento, destinada à Zona

Franca de Manaus ou Áreas de Livre Comércio); o 1.204 (Devolução de venda de mercadoria adquirida ou recebida de terceiros,

destinada à Zona Franca de Manaus ou Áreas de Livre Comércio); o 1.208 (Devolução de produção do estabelecimento, remetida em transferência); o 1.209 (Devolução de mercadoria adquirida ou recebida de terceiros e remetida em

transferência). Operações Interestaduais:

_________________________________________________________________________________________

Pág. 30 / 51


<!-- página 31 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

o 2.203 (Devolução de venda de produção do estabelecimento destinada à Zona Franca

de Manaus ou Áreas de Livre Comércio); o 2.204 (Devolução de venda de mercadoria adquirida ou recebida de terceiros,

destinada à Zona Franca de Manaus ou Áreas de Livre Comércio); o 2.208 (Devolução de produção do estabelecimento, remetida em transferência); o 2.209 (Devolução de mercadoria adquirida ou recebida de terceiros e remetida em

transferência).

Obs. Não será necessário informar a Inscrição SUFRAMA em NF-e de entrada.

Operações específicas que não estejam abrangidas pelos CFOPS previstos nesta Nota Técnica

Informar Motivo da Desoneração do ICMS: “9” (“outros”); Informar o CFOP adequado ao tipo de operação; Seguir as demais orientações desta Nota Técnica.

_________________________________________________________________________________________

Pág. 31 / 51


<!-- página 32 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Simples Nacional Orientações de preenchimento da NF-e para contribuintes do Simples Nacional A NF-e emitida por Microempresa (ME) ou Empresa de Pequeno Porte (EPP) optante pelo Simples Nacional deve observar as disposições da Seção VIII, Subseção I da Resolução CGSN nº 94 de 29 de novembro de 2011 e do Ajuste SINIEF nº 3, de 09/07/2010. Sem prejuízo dos demais campos obrigatórios, a emissão da NF-e por estabelecimento de ME/EPP optante pelo Simples Nacional deverá observar as recomendações desta Nota Técnica. Recomendações para o preenchimento da NF-e por ME/EPP optante pelo Simples Nacional:

1) Grupo de tributos de PIS Informar o código “99” (“outras operações”) no campo CST. Exemplo de XML: &lt;PISOutr&gt; &lt;CST&gt;99&lt;/CST&gt; &lt;qBCProd&gt;0.0000&lt;/qBCProd&gt; &lt;vAliqProd&gt;0.0000&lt;/vAliqProd&gt; &lt;vPIS&gt;0.00&lt;/vPIS&gt; &lt;/PISOutr&gt;

* Situação Tributária: PIS 99 – Outras Operações * Tipo de Cálculo: Percentual * Valor da Base de Cálculo: 0,00 * Alíquota: 0,00 * Valor do PIS: 0,00

2) Grupo de tributos de COFINS

Informar o código “99” (“outras operações”) no campo CST.

Exemplo de XML:

&lt;COFINSOutr&gt;

* Situação Tributária: COFINS 99 – Outras Operações

&lt;CST&gt;99&lt;/CST&gt;

* Tipo de Cálculo: Percentual

&lt;qBCProd&gt;0.0000&lt;/qBCProd&gt;

* Valor da Base de Cálculo: 0,00

&lt;vAliqProd&gt;0.0000&lt;/vAliqProd&gt;

* Alíquota: 0,00

&lt;vCOFINS&gt;0.00&lt;/vCOFINS&gt;

* Valor do PIS: 0,00

&lt;/COFINSOutr&gt;

_________________________________________________________________________________________

Pág. 32 / 51


<!-- página 33 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

3) Grupo de tributos de ICMS (Normal ou ST) TABELA “A” - Código de Regime Tributário – CRT

1 - Simples Nacional

2 - Simples Nacional - excesso de sublimite da receita bruta

3 - Regime Normal

O código “1” será preenchido pelo contribuinte quando for optante pelo Simples Nacional.

O código “2” será preenchido pelo contribuinte optante pelo Simples Nacional, mas que tiver ultrapassado o sublimite de receita bruta fixado pelo estado/DF e estiver impedido de recolher o ICMS/ISS por esse regime, conforme arts. 19 e 20 da LC 123/06.

O código “3” será preenchido pelo contribuinte que não estiver na situação 1 ou 2.

Informar o CRT = “1” (Simples Nacional) e no campo “Situação Tributária” = o CSOSN correspondente a operação, na sub-aba “ICMS” da aba “Tributos” do Aplicativo Emissor da NF-e. CRT = “2 e 3” (Operações fora Simples Nacional) informar CST.

TABELA B - Código de Situação da Operação no Simples Nacional – CSOSN

101 – Tributada pelo Simples Nacional com permissão de crédito;

102 – Tributada pelo Simples Nacional sem permissão de crédito;

103 – Isenção do ICMS no Simples Nacional para faixa de receita bruta;

201 – Tributada pelo Simples Nacional com permissão de crédito e com cobrança do ICMS por substituição tributária;

202 – Tributada pelo Simples Nacional sem permissão de crédito e com cobrança do ICMS por substituição tributária;

203 – Isenção do ICMS no Simples Nacional para faixa de receita bruta e com cobrança do ICMS por substituição tributária;

300 – Imune;

400 – Não tributada pelo Simples Nacional;

500 – ICMS cobrado anteriormente por substituição tributária (substituído) ou por antecipação;

_________________________________________________________________________________________

Pág. 33 / 51


<!-- página 34 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

900 – Outros.

OBS: Na emissão de Nota Fiscal Eletrônica (NF-e), modelo 55, a base de cálculo e o ICMS porventura devido serão indicados nos campos próprios, conforme estabelecido no Manual de Orientação do Contribuinte da NF-e, nos termos do Ajuste SINIEF que instituiu o referido documento eletrônico (art. 57 § 7º da Resolução CGSN nº 94/11).

3.1) Operações normais

3.1.1) Emissão de NF-e em operação tributada pelo Simples Nacional e com permissão de crédito de ICMS (art. 58 da Resolução CGSN nº 94/2011):

O código “101” será utilizado nos casos em que a operação incida tributação do ICMS no regime Simples Nacional, quando for permitido ao remetente emitir Nota Fiscal com direito ao crédito do ICMS, conforme estabelecido no art. 58 da Resolução do CGSN nº 94/11.

3.1.1.1) Informar o código “101” (“Tributada pelo Simples Nacional com permissão de crédito”) no campo CSOSN.

Exemplo de XML:

&lt;ICMSSN101&gt;

Informar:

Origem (orig) da mercadoria: 0 (Nacional) ou 1 (Estrangeira – Importação Direta) ou 2 (Estrangeira – Adquirida no Mercado Interno);

&lt;orig&gt;?&lt;/orig&gt;

&lt;CSOSN&gt;101&lt;/CSOSN&gt;

&lt;pCredSN&gt;?&lt;/pCredSN&gt;

CSOSN (CSOSN): 101 (Tributada pelo Simples Nacional com permissão de crédito);

&lt;vCredICMSSN&gt;?&lt;/vCredICMSSN&gt;

&lt;ICMSSN101&gt;

*Alíquota (pCredSN) percentual aplicável no cálculo do crédito;

* Crédito (vCredICMSSN) valor do

_________________________________________________________________________________________

Pág. 34 / 51


<!-- página 35 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

ICMS que pode ser aproveitado:

3.1.1.2) A ME ou EPP optante pelo Simples Nacional emitirá nota fiscal com direito ao crédito estabelecido no § 1º do art. 23 da Lei Complementar nº 123, de 2006, desde que as mercadorias sejam destinadas à comercialização ou industrialização, consignará no campo informações complementares a expressão (art. 58 da Resolução CGSN nº 94/11):

"DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

“NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI.”

"PERMITE O APROVEITAMENTO DO *CRÉDITO DE ICMS NO VALOR DE R$......; CORRESPONDENTE À *ALÍQUOTA DE...%, NOS TERMOS DO ART. 23 DA LEI COMPLEMENTAR Nº 123, DE 2006".

OBS: Percentual* - percentual da alíquota utilizado para cálculo do ICMS no DAS do mês anterior.

3.1.2) Emissão de NF-e em operação tributada pelo Simples Nacional e sem permissão de crédito de ICMS (art. 59, da Resolução CGSN nº 94/2011):

3.1.2.1) Informar o código “102” (“Tributada pelo Simples Nacional sem permissão de crédito”) no campo CSOSN.

_________________________________________________________________________________________

Pág. 35 / 51

> **Riscado no original (texto retirado nesta versão):** º · nº

<!-- página 36 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

O código “102” refere-se às operações tributadas pelo ICMS no Simples Nacional, quando não for permitido ao remetente emitir Nota Fiscal com direito ao crédito do ICMS (art. 59, incisos I,II e V da Resolução do CGSN nº 94/11).

Exemplos de não concessão de crédito pelo remetente nesse código:

- estiver sujeita à tributação do ICMS no Simples Nacional por valores fixos mensais;

- tratar-se de operação de venda ou revenda de mercadorias em que o ICMS não é devido na forma do Simples Nacional;

- considerar, por opção, que a base de cálculo do Simples Nacional será representada pela receita recebida no mês (Regime de Caixa);

Exemplo de XML:

&lt;ICMSSN102&gt;

Informar:

* Origem (orig) da mercadoria: 0 (Nacional) ou 1 (Estrangeira –Importação Direta) ou 2 (Estrangeira – Adquirida no Mercado Interno);

&lt;orig&gt;?&lt;/orig&gt;

&lt;CSOSN&gt;102&lt;/CSOSN&gt;

&lt;ICMSSN102&gt;

* CSOSN (CSOSN): 102 – Tributada pelo Simples Nacional sem permissão de crédito.

A ME ou EPP optante pelo Simples Nacional não poderá consignar no documento fiscal a expressão mencionada no caput do art. 58 da Resolução, CGSN nº 94/11 (art. 59 da Resolução CGSN nº 94/11).

3.1.2.2) Indicar, no campo de Informações Complementares da Nota Fiscal, as expressões:

“DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

“NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI.”;

_________________________________________________________________________________________

Pág. 36 / 51


<!-- página 37 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

3.1.3) Emissão de NF-e em operação com isenção concedida pelo Estado ou Distrito Federal ( art. 31, inciso I da Resolução do CGSN nº 94/11):

3.1.3.1) Informar o código “103” (“Isenção do ICMS no Simples Nacional para faixa de receita bruta”) no campo CSOSN.

O código “103” refere-se às operações isentas do ICMS no Simples Nacional, sobre a parcela das receitas brutas sujeitas a isenção onde serão desconsiderados os percentuais do ICMS, consequentemente o remetente não poderá conceder o crédito do ICMS (art. 35, inciso I c/c art. 59, inciso III da Resolução do CGSN nº 94/11).

Exemplo de XML:

&lt;ICMSSN103&gt;

Informar:

Origem (orig) da mercadoria: 0 (Nacional) ou 1 (Estrangeira –Importação Direta) ou 2 (Estrangeira – Adquirida no Mercado Interno);

&lt;orig&gt;?&lt;/orig&gt;

&lt;CSOSN&gt;103&lt;/CSOSN&gt;

&lt;ICMSSN103&gt;

CSOSN (CSOSN): 103 – Isenção do ICMS no Simples Nacional para faixa de receita bruta.

3.1.3.2) Indicar, no campo de Informações Complementares da Nota Fiscal as expressões:

“DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

_________________________________________________________________________________________

Pág. 37 / 51


<!-- página 38 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

“NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI.”;

3.2) Operações com substituição tributária

- Na hipótese de a ME ou EPP optante pelo Simples Nacional se encontrar na condição de substituta tributária (art. 28 da Resolução do CGSN nº 94/11):

Art. 28 da Resolução CGSN nº 94/11.

(...)

“§ 1º Na hipótese do caput, a ME ou EPP optante pelo Simples Nacional deverá recolher a parcela dos tributos devidos por responsabilidade tributária diretamente ao ente detentor da respectiva competência tributária.

§ 2º Em relação ao ICMS, no que tange ao disposto no § 1º, o valor do imposto devido por substituição tributária corresponderá à diferença entre:

I - o valor resultante da aplicação da alíquota interna do ente a que se refere o § 1º sobre o preço máximo de venda a varejo fixado pela autoridade competente ou sugerido pelo fabricante, ou sobre o preço a consumidor usualmente praticado; e

II - o valor resultante da aplicação da alíquota interna ou interestadual sobre o valor da operação ou prestação própria do substituto tributário.”

- A diferença entre a alíquota interna e a interestadual do ICMS será calculada tomando-se por base as alíquotas aplicáveis às pessoas jurídicas não optantes pelo Simples Nacional. (Lei Complementar nº 123, de 2006, art. 13, § 5º)

- Quando a ME ou EPP revestir-se da condição de responsável, inclusive de substituto tributário, fará a indicação alusiva à base de cálculo e ao imposto retido no campo próprio (Art. 57 § 4º da Resolução 94/11).

_________________________________________________________________________________________

Pág. 38 / 51

> **Riscado no original (texto retirado nesta versão):** º · º · º · º · º · º)

<!-- página 39 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

- Cálculo da ST - Aplicar a MVA Original no cálculo da Substituição Tributária para os optantes pelo Simples Nacional.

A partir de 01/06/11, nas operações interestaduais com mercadorias sujeitas à substituição tributária, quando remetidas por contribuinte optante pelo Simples Nacional, para obtenção da base de cálculo da substituição tributária será aplicada, em vez da “MVA ajustada”, a “MVA ST original”, estabelecida em Convênio e Protocolo, ou a MVA para as operações internas, prevista na legislação deste Estado (Convênio ICMS 35/11).

Tabela para aplicação da “MVA original” sendo o remetente optante pelo Simples Nacional

| ACORDO INTERESTADUAL | REMETENTE | DESTINATÁRIO | OPERAÇÃO INTERESTADUAL | MVA UTILIZADA |
| --- | --- | --- | --- | --- |
| SIM – CONV. OU PROT. | SIMPLES NACIONAL | NORMAL | SIM | ORIGINAL |
| SIM – CONV. OU PROT. | SIMPLES NACIONAL | SIMPLES NACIONAL | SIM | ORIGINAL |
| SIM – CONV. OU PROT. | NORMAL | NORMAL | SIM | AJUSTADA |
| SIM – CONV. OU PROT. | NORMAL | SIMPLES NACIONAL | SIM | AJUSTADA |
| SEM ACORDO | SIMPLES NACIONAL | NORMAL | SIM | ORIGINAL |
| SEM ACORDO | SIMPLES NACIONAL | SIMPLES NACIONAL | SIM | ORIGINAL |
| SEM ACORDO | NORMAL | NORMAL | SIM | AJUSTADA |
| SEM ACORDO | NORMAL | SIMPLES NACIONAL | SIM | AJUSTADA |

3.2.1) Emissão de NF-e em operação com substituição tributária, pelo contribuinte substituto, tributada pelo Simples Nacional e com permissão de crédito de ICMS(art. 57, § 4º, da Resolução CGSN nº 94/2011).

_________________________________________________________________________________________

Pág. 39 / 51


<!-- página 40 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

O código “201” poderá ser utilizado na operação com mercadoria sujeita à Substituição Tributária, tributada pelo Simples Nacional, e a legislação do Estado ou DF exigir a cobrança do ICMS do substituto tributário.

3.2.1.1) Informar o código “201” (“Tributada pelo Simples Nacional com permissão de crédito e com cobrança do ICMS por substituição tributária”) no campo CSOSN.

Exemplo de XML:

&lt;ICMSSN201&gt;

Informar:

Origem (orig) da mercadoria: 0 (Nacional) ou 1 (Estrangeira – Importação Direta) ou 2 (Estrangeira – Adquirida no Mercado Interno);

&lt;orig&gt;?&lt;/orig&gt;

&lt;CSOSN&gt;201&lt;/CSOSN&gt;

&lt;pCredSN&gt;?&lt;/pCredSN&gt;

CSOSN (CSOSN): 201 – Tributada pelo Simples Nacional com permissão de crédito e com cobrança do ICMS por substituição tributária

&lt;vCredICMSSN&gt;?&lt;/vCredICMSSN&gt;

&lt;modBCST&gt;?&lt;/modBCST&gt; &lt;vBCST&gt;?&lt;/vBCST&gt;

Alíquota (pCredSN) *percentual aplicável no cálculo do crédito do SN;

&lt;pICMSST&gt;?&lt;/pICMSST&gt; &lt;vICMSST&gt;?&lt;/vICMSST&gt;

* Crédito (vCredICMSSN) do ICMS do SN que pode ser aproveitado.

&lt;ICMSSN201&gt;

Modalidade de BC ICMS ST (modBCST): informar uma das seguintes modalidades de Base de cálculo do ICMS ST = 0 (Preço tabelado ou máximo sugerido) ou 1 (Lista Negativa) ou 2 (Lista Positiva) ou 3 (Lista Neutra) ou 4 (Margem Valor Agregado) ou 5 (Pauta);

* Base de Cálculo do ICMS ST (vBCST): informar a BC do ICMS ST;

_________________________________________________________________________________________

Pág. 40 / 51


<!-- página 41 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

* Alíquota do ICMS ST (pICMSST): informar a alíquota do ICMS interna do ente destinatário.

* ICMS ST (vICMSST): **corresponderá à diferença entre: o valor resultante da aplicação da alíquota interna do ente sobre a BC da ST e o valor resultante da aplicação da alíquota interna ou interestadual sobre o valor da operação ou prestação própria do substituto tributário;

Obs.: Em algumas operações serão exigidas também:

Percentual da margem de

valor Adicionado do ICMS ST

Percentual da Redução de BC

do ICMS ST.

3.2.1.2) Indicar, no campo de Informações Complementares, da Nota Fiscal as expressões:

"DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

“NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI.”

"PERMITE O APROVEITAMENTO DO *CRÉDITO DE ICMS NO VALOR DE R$......; CORRESPONDENTE À *ALÍQUOTA DE...%, NOS TERMOS DO ART. 23 DA LEI COMPLEMENTAR Nº 123, DE 2006".

3.2.1.3) - Devem ser indicados, nos respectivos campos, o valor do ICMS utilizado no cálculo e o *percentual da alíquota utilizado para cálculo do ICMS no DAS do mês anterior.

_________________________________________________________________________________________

Pág. 41 / 51

> **Riscado no original (texto retirado nesta versão):** º

<!-- página 42 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

* *Para o cálculo da substituição tributária poderá ser utilizado à diferença entre a alíquota interna e a interestadual do ICMS, tomando-se por base as alíquotas aplicáveis às pessoas jurídicas não optantes pelo Simples Nacional. (Lei Complementar nº 123, de 2006, art. 13, § 5º).

3.2.2) Emissão de NF-e em operação sujeita a substituição tributária, por contribuinte substituto, tributada pelo Simples Nacional e sem permissão de crédito de ICMS (art. 57, § 4º, da Resolução CGSN nº 94/2011):

O código “202” será utilizado na operação com mercadoria sujeita à Substituição Tributária, pelo contribuinte substituto, tributada pelo Simples Nacional, nas hipóteses em que o remetente não possa conceder o crédito do ICMS.

3.2.2.1) Informar o código “202” (“Tributada pelo Simples Nacional sem permissão de crédito e com cobrança do ICMS por substituição tributária”) no campo CSOSN.

Exemplo de XML:

&lt;ICMSSN202&gt;

Informar:

Origem (orig) da mercadoria: 0 (Nacional) ou 1 (Estrangeira –Importação Direta) ou 2 (Estrangeira – Adquirida no Mercado Interno);

&lt;orig&gt;?&lt;/orig&gt;

&lt;CSOSN&gt;202&lt;/CSOSN&gt;

&lt;modBCST&gt;?&lt;/modBCST&gt; &lt;vBCST&gt;?&lt;/vBCST&gt;

CSOSN (CSOSN): 202 – Tributada pelo Simples Nacional sem permissão de crédito e com cobrança do ICMS por substituição tributária

&lt;pICMSST&gt;?&lt;/pICMSST&gt; &lt;vICMSST&gt;?&lt;/vICMSST&gt;

&lt;ICMSSN202&gt;

Modalidade de BC ICMS ST (modBCST): informar uma das seguintes modalidades de Base de cálculo do ICMS ST = 0 (Preço tabelado ou máximo sugerido) ou 1 (Lista Negativa) ou 2 (Lista Positiva) ou 3 (Lista Neutra) ou 4 (Margem Valor Agregado) ou 5 (Pauta);

Base de Cálculo do ICMS ST (vBCST): informar a BC do ICMS ST;

_________________________________________________________________________________________

Pág. 42 / 51

> **Riscado no original (texto retirado nesta versão):** º · º)

<!-- página 43 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Alíquota do ICMS ST (pICMSST): informar a alíquota do ICMS interna do ente destinatário.

**ICMS ST (vICMSST): corresponderá à diferença entre: o valor resultante da aplicação da alíquota interna do ente sobre a BC da ST e o valor resultante da aplicação da alíquota interna ou interestadual sobre o valor da operação ou prestação própria do substituto tributário;

Obs.: Em algumas operações serão exigidas também:

Percentual da margem de

valor Adicionado do ICMS ST

Percentual da Redução de BC

do ICMS ST.

3.2.2.2) Indicar, no campo de Informações Complementares, as expressões:

"DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

“NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI.”

* *Para o cálculo da substituição tributária poderá ser utilizado à diferença entre a alíquota interna e a interestadual do ICMS, tomando-se por base as alíquotas aplicáveis às pessoas jurídicas não optantes pelo Simples Nacional. (Lei Complementar nº 123, de 2006, art. 13, § 5º).

3.2.3) Emissão de NF-e em operação sujeita a substituição tributária, por contribuinte substituto tributário, com isenção do ICMS estabelecida pelo Estado ou Distrito Federal a que a ME ou EPP esteja sujeita no mês da operação (art. 57, § 4º, c/c art. 35, I da Resolução CGSN nº 94/2011 c/c ):

_________________________________________________________________________________________

Pág. 43 / 51

> **Riscado no original (texto retirado nesta versão):** º · º)

<!-- página 44 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

O código “203” será utilizado na operação com mercadoria sujeita à Substituição Tributária, pelo contribuinte substituto tributário, com isenção do ICMS estabelecida pelo Estado ou DF, consequentemente o remetente não poderá conceder o crédito do ICMS.

3.2.3.1) Informar o código “203” (“Isenção do ICMS no Simples Nacional para faixa de receita bruta e com cobrança do ICMS por substituição tributária”) no campo CSOSN.

Exemplo de XML:

&lt;ICMSSN203&gt;

Informar:

Origem (orig) da mercadoria: 0 (Nacional) ou 1 (Estrangeira –Importação Direta) ou 2 (Estrangeira – Adquirida no Mercado Interno);

&lt;orig&gt;?&lt;/orig&gt;

&lt;CSOSN&gt;203&lt;/CSOSN&gt;

&lt;modBCST&gt;?&lt;/modBCST&gt; &lt;vBCST&gt;?&lt;/vBCST&gt;

CSOSN (CSOSN): 203 – Isenção do ICMS no Simples Nacional para faixa de receita bruta e com cobrança do ICMS por substituição tributária

&lt;pICMSST&gt;?&lt;/pICMSST&gt; &lt;vICMSST&gt;?&lt;/vICMSST&gt;

&lt;ICMSSN203&gt;

Modalidade de BC ICMS ST (modBCST): informar uma das seguintes modalidades de Base de cálculo do ICMS ST = 0 (Preço tabelado ou máximo

sugerido) ou 1 (Lista Negativa) ou 2 (Lista Positiva) ou 3 (Lista Neutra) ou 4 (Margem Valor Agregado) ou 5 (Pauta);

Base de Cálculo do ICMS ST (vBCST): informar a BC do ICMS ST;

Alíquota do ICMS ST (pICMSST): informar a alíquota do ICMS interna do ente destinatário.

**ICMS ST (vICMSST): corresponderá à diferença entre: o valor resultante da aplicação da alíquota interna do ente sobre a BC da ST e o valor resultante da aplicação da alíquota interna ou

_________________________________________________________________________________________

Pág. 44 / 51


<!-- página 45 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

interestadual sobre o valor da operação ou prestação própria do substituto tributário;

Obs.: Em algumas operações serão exigidas também:

* Percentual da margem de

valor Adicionado do ICMS ST

* Percentual da Redução de BC

do ICMS ST.

3.2.3.2) Indicar, no campo de Informações Complementares, as expressões:

"DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

“NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI.”

* *Para o cálculo da substituição tributária poderá ser utilizado à diferença entre a alíquota interna e a interestadual do ICMS, tomando-se por base as alíquotas aplicáveis às pessoas jurídicas não optantes pelo Simples Nacional. (Lei Complementar nº 123, de 2006, art. 13, § 5º).

3.2.4) Emissão de NF-e em operação sujeita a substituição tributária, por contribuinte substituído ou nas operações em que o imposto já tenha sido retido anteriormente.

O código “500” será utilizado na operação em que o contribuinte remetente, esteja na condição de substituído tributário, tendo sido o ICMS recolhido anteriormente, por substituição tributária ou por antecipação com encerramento de fase, sendo segregada da receita bruta de revenda de mercadoria do Simples Nacional, desconsiderando-se os percentuais do ICMS.

3.2.4.1) Informar o código “500” (“ICMS cobrado anteriormente por substituição tributária (substituído ou por antecipação”) no campo CSOSN.

_________________________________________________________________________________________

Pág. 45 / 51

> **Riscado no original (texto retirado nesta versão):** º · º)

<!-- página 46 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Exemplo de XML:

&lt;ICMSSN500&gt;

Informar:

* Origem (orig) da mercadoria: 0 (Nacional) ou 1 (Estrangeira –Importação Direta) ou 2 (Estrangeira – Adquirida no Mercado Interno);

&lt;orig&gt;?&lt;/orig&gt;

&lt;CSOSN&gt;500&lt;/CSOSN&gt;

&lt;vBCSTRet&gt;?&lt;/vBCSTRet&gt; &lt;vICMSSTRet&gt;?&lt;/vICMSSTRet&gt;

* CSOSN (CSOSN): 500 – ICMS cobrado anteriormente por substituição tributária (substituído) ou por antecipação, alguns Estados exigem essas informações:

&lt;ICMSSN500&gt;

* Base de Cálculo do ICMS ST (vBCSTRet): informar a BC do ICMS ST retido;

* ICMS ST (vICMSST): informar o valor do ICMS ST retido.

3.2.4.2) Indicar, no campo de Informações Complementares da Nota Fiscal, as expressões:

"DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

“NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI.”

OBS: Na hipótese de a ME ou EPP optante pelo Simples Nacional se encontrar na condição de substituída tributária (art. 29 da Resolução do CGSN nº 94/11):

Art. 29, Resolução CGSN nº 94/11.

(...)

“Na hipótese de a ME ou EPP optante pelo Simples Nacional se encontrar na condição de substituída tributária, as receitas decorrentes: (Lei Complementar nº 123, de 2006, art. 2º, inciso I e § 6º; art. 18, §§ 4º, inciso IV, 12, 13 e 14)

_________________________________________________________________________________________

Pág. 46 / 51

> **Riscado no original (texto retirado nesta versão):** º · º · º; · 4º,

<!-- página 47 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

I - da revenda de mercadorias sujeitas à substituição tributária deverão ser segregadas na forma da alínea "b" do inciso I do art. 25.”

3.3) Operações não tributadas

3.3.1) Emissão de NF-e em operação imune:

O código “300” refere-se a operações imunes de tributação pelo ICMS, no Simples Nacional, tais como operações com livros, jornais, periódicos e o papel destinado à sua impressão e operações destinadas ao exterior (exportações), inclusive por meio de trade company (art. 30 da Resolução CGSN nº 94/11).

3.3.1.1) Informar o código “300” (“Imune”) no campo CSOSN.

Exemplo de XML:

&lt;ICMSSN300&gt;

Informar:

Origem (orig) da mercadoria: 0 (Nacional) ou 1 (Estrangeira –Importação Direta) ou 2 (Estrangeira – Adquirida no Mercado Interno);

&lt;orig&gt;?&lt;/orig&gt;

&lt;CSOSN&gt;300&lt;/CSOSN&gt;

&lt;ICMSSN300&gt;

CSOSN (CSOSN): 300 – Imune.

3.3.1.2) Indicar, no campo de Informações Complementares da Nota Fiscal, as expressões:

“DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

“NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI.”;

_________________________________________________________________________________________

Pág. 47 / 51


<!-- página 48 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Art. 59 da Resolução CGSN nº 94/11.

(...)

A ME ou EPP optante pelo Simples Nacional não poderá consignar no documento fiscal a expressão mencionada no caput do art. 58, ou caso já consignada, deverá inutilizá-la, quando: (Lei Complementar nº 123, de 2006, art. 23, §§ 1º, 2º e 4º; art. 26, inciso I e § 4º)

(...)

IV - a operação for imune ao ICMS;

3.3.2) Emissão de NF-e em operação não tributada pelo Simples Nacional:

O código “400” refere-se a quaisquer operações realizadas que não gerem receita bruta nos termos da LC 123/06, consequentemente, não serão tributadas no Simples Nacional.

Alguns exemplos:

- operações de remessa de um modo geral (remessa para industrialização por encomenda, remessa para utilização em prestação de serviço, remessa para locação, remessa para beneficiamento, remessa em comodato, remessa em demonstração, remessa para conserto);

- operações realizadas a título gratuito (amostras, bonificações, doações, brindes);

- operações de transferência de mercadorias entre matriz e filial mesmo que entre Unidades da Federação distintas;

- operações de transferência de propriedade (onde exista o sucessor e o sucedido).

3.3.2.1) Informar o código “400” (“Não tributada pelo Simples Nacional”) no campo CSOSN.

_________________________________________________________________________________________

Pág. 48 / 51

> **Riscado no original (texto retirado nesta versão):** nº · 2º · º; · º)

<!-- página 49 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

Exemplo de XML:

&lt;ICMSSN400&gt;

Informar:

Origem (orig) da mercadoria: 0 (Nacional) ou 1 (Estrangeira –Importação Direta) ou 2 (Estrangeira – Adquirida no Mercado Interno);

&lt;orig&gt;?&lt;/orig&gt;

&lt;CSOSN&gt;400&lt;/CSOSN&gt;

&lt;ICMSSN400&gt;

CSOSN (CSOSN): 400 – Não tributada pelo Simples Nacional.

3.3.2.2) Indicar, no campo de Informações Complementares da Nota Fiscal, as expressões:

“DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

“NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI.”;

3.3.3) Emissão de NF-e na situação de outras operações ou prestações:

O código “900” será utilizado nos casos que não se enquadrem nos códigos anteriores.

Alguns exemplos:

- Importações de mercadorias, NF-e (Entrada) em que o ICMS é pago por fora do regime Simples Nacional;

- Demais hipóteses de emissão de NF-e (Entrada) pelo contribuinte optante pelo Simples Nacional, na condição de destinatário da operação, não se enquadrando esta operação nos demais códigos;

- Devolução de mercadorias para contribuinte não optante pelo Simples Nacional;

_________________________________________________________________________________________

Pág. 49 / 51


<!-- página 50 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

3.3.3.1) Informar o código “900” (“outros”) no campo CSOSN.

Exemplo de XML:

CSOSN&gt;900&lt;/CSOSN&gt; &lt;modBC&gt;?&lt;/modBC&gt; &lt;vBC&gt;?&lt;/vBC&gt; &lt;pRedBC&gt;?&lt;/pRedBC&gt; &lt;pICMS&gt;?&lt;/pICMS&gt; &lt;vICMS&gt;?&lt;/vICMS&gt; &lt;modBCST&gt;?&lt;/modBCST&gt; &lt;pMVAST&gt;?&lt;/pMVAST&gt; &lt;pRedBCST&gt;?&lt;/pRedBCST&gt; &lt;vBCST&gt;?&lt;/vBCST&gt; &lt;pICMSST&gt;?&lt;/pICMSST&gt; &lt;vICMSST&gt;?&lt;/vICMSST&gt; &lt;pCredSN&gt;?&lt;/pCredSN&gt;

Informar: Origem (orig) da mercadoria: 0 (Nacional) ou 1 (Estrangeira –Importação Direta) ou 2 (Estrangeira – Adquirida no Mercado Interno); CSOSN (CSOSN): 900 – Outros; Obs.1: Nesse código a emissão da NF-e obedecerá a legislação de cada ente. Obs.2: Em algumas operações serão exigidas também: *2.1)No cálculo do ICMS no Simples Nacional, o preenchimento dos campos:

Alíquota: pCredSN&gt; Alíquota aplicável de cálculo do crédito (SIMPLES NACIONAL); Crédito: vCredICMSSN&gt;Valor crédito do ICMS que pode ser aproveitado nos termos do art. 23 da LC 123 (SIMPLES NACIONAL). **2.2) No cálculo do ICMS Normal, a exemplo de Devoluções e importações, preenchimento dos campos próprios da NF- e: modBC&gt; Modalidade de determinação da BC do ICMS; vBC&gt; BC do ICMS; pRedBC&gt; Percentual da Redução de BC, se for o caso; pICMS&gt; Alíquota do imposto; vICMS&gt; Valor do ICMS. ** 2.3) No cálculo do ICMS ST, nas hipóteses de importação de mercadorias do exterior sujeitas a ST, preenchimento dos campos próprios da NF-e: &lt;modBCST&gt; Modalidade de determinação da BC do ICMS ST; &lt;pMVAST&gt; Percentual da margem de valor Adicionado do ICMS ST; &lt;pRedBCST&gt; Percentual da Redução de BC do ICMS ST, se for o caso; &lt;vBCST&gt; Valor da BC do ICMS ST; &lt;pICMSST&gt; Alíquota do imposto do ICMS ST; &lt;vICMSST&gt; Valor do ICMS ST.

vCredICMSSN&gt;?&lt;/vCredICMSSN&gt; &lt;/ICMSSN900&gt;

_________________________________________________________________________________________

Pág. 50 / 51


<!-- página 51 -->

Nota Fiscal Eletrônica

Orientação de Preenchimento da NF-e - versão 1.05 – 22/11/2012

*3.3.3.2) Indicar, no campo de Informações Complementares, as expressões:

"DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

“NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI.”

"PERMITE O APROVEITAMENTO DO *CRÉDITO DE ICMS NO VALOR DE R$......; CORRESPONDENTE À *ALÍQUOTA DE...%, NOS TERMOS DO ART. 23 DA LEI COMPLEMENTAR Nº 123, DE 2006".

** Na hipótese de emissão de Nota Fiscal de devolução de compra e ou de NF de entrada de mercadoria, através de Nota Fiscal Eletrônica (NF-e), modelo 55, não se aplicará o disposto nos §§ 5º e 6º do art. 57 da Resolução CGSN nº 94/11, devendo a base de cálculo e o ICMS, porventura devidos serem indicados nos campos próprios, conforme estabelecido em manual de especificações e critérios técnicos da NF-e, baixado nos termos do Ajuste SINIEF que instituiu o referido documento eletrônico (art.57 § 7º da Resolução CGSN nº 94/11).

3.4) Operações tributadas fora do Simples Nacional

Informar o CRT = “2” - O código 2 será preenchido pelo contribuinte optante pelo Simples Nacional que tiver ultrapassado o sublimite de receita bruta fixado pelo Estado ou DF e estiver impedido de recolher o ICMS/ISS por esse regime, conforme arts. 19 e 20 da LC 123/06.

3.4.1) Emissão de NF-e por estabelecimento impedido de recolher o ICMS por ultrapassagem do sub-limite estadual de receita bruta (art. 57, § 3º, da Resolução CGSN nº 94/2011):

3.4.1.1) Os campos da NF-e deverão ser preenchidos como se o emitente não fosse optante pelo Simples Nacional, isto é, com os CST aplicáveis à operação (00, 10, 20, 30, 40, 41, 50, 51, 60, 70 ou 90, conforme o caso) e o preenchimento dos demais campos pertinentes;

3.4.1.2) Indicar, no campo de Informações Complementares, as expressões:

“DOCUMENTO EMITIDO POR ME OU EPP OPTANTE PELO SIMPLES NACIONAL";

"ESTABELECIMENTO IMPEDIDO DE RECOLHER O ICMS/ISS PELO SIMPLES NACIONAL, NOS TERMOS DO § 1º DO ART. 20 DA LC 123/2006";

"NÃO GERA DIREITO A CRÉDITO FISCAL DE IPI".

_________________________________________________________________________________________

Pág. 51 / 51

> **Riscado no original (texto retirado nesta versão):** º

