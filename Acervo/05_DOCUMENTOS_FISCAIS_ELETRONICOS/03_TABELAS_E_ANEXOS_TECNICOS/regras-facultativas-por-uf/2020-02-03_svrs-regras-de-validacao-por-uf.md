# Regra de Validação SVRS, por UF

- **Fonte:** https://portalsped.fazenda.mg.gov.br/spedmg/export/sites/spedmg/nfe/download/NT-2018.005.xlsx (publicada pela SEF/MG)
- **Data:** 03/02/2020 (propriedades do arquivo)
- **Consulta:** 26/12/2026
- **Situação:** **ANTIGA.** Não decide sozinha: já não bate com as páginas de SP, MG e PR.

### I08-180 (modelo 55 (65))

- Indicativo: CFOP 5.929 com NFC-e referenciada
- 0=Não;
- 1=Aceita CFOP 5929 com NFC-e referenciada;
- Observação: Autoriza por interpretação da legislação existente sobre Cupom Fiscal. Portaria CAT 12/2015.

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, AL, AM, BA, MG, PA, PB, PR, RO, RR, SP, SE, TO |
| 1= Aceita | AP, ES, MA, MS, PI, RN, RS |
| (em branco) | CE, GO |
| 1=AceitaAutoriza por interpretação da legislação existente sobre Cupom Fiscal. Inciso II, § 2º, Art. 88-A do Decreto nº 18.955/1997. Portaria SEF nº 234/2014. | DF |
| 0=Não | MT, PE, RJ |

### I52-10 (modelo 55)

- Indicativo: Chave de Acesso na Exportação Indireta da NF-e.
- 0=Não;
- 1=Obriga grupo para exportação indireta, com as Chaves de Acesso das
- NF-e enviadas para exportação;
- Observação: Deve ser obrigatório o uso da NF-e na expotação, mas algumas UF ainda aceitam a exportação com NF modelo 4 – Produtor Rural (por exemplo: MT).

| Valor informado | UF |
|---|---|
| 1=obriga | AC, AL, ES, MA, MT, PA, PB, PI, RO, RR, SP, SE |
| 1= Obriga | AP, DF, MS, RJ, RS |
| 0=Não | AM, MG, PR |
| 1=Obriga | BA, PE |
| (em branco) | CE, GO |
| 2= Obriga | RN |
| 0=Não Alterado em 23/08/2018 | TO |

### W04-20 (modelo 55)

- Valor Limite (Teto) do total de ICMS da NF-e

| Valor informado | UF |
|---|---|
| 16,5 milhões | AC |
| 5 bilhões | AL, AP, BA, DF, ES, MA, PA, PB, PE, PI, RJ, RN, RS, RO, RR, SE, TO |
| 1 bilhão | AM |
| (em branco) | CE, GO, MS, MT |
| 60 mil | MG |
| 150 milhões Alterado em 29/11/2017 | PR |
| 75 milhões (300.000.000,00 * 0,25) | SP |

### W06-20 (modelo 55)

- Valor Limite (Teto) do total de ICMS-ST da NF-e

| Valor informado | UF |
|---|---|
| 33 milhões | AC |
| 5 bilhões | AL, AP, BA, DF, ES, MA, PA, PB, PE, PI, RJ, RN, RS, RO, RR, SE, TO |
| 1 bilhão | AM |
| (em branco) | CE, GO, MS, MT |
| 200 mil | MG |
| 100 milhões Alterado em 29/11/2017 | PR |
| 75 milhões (300.000.000,00 * 0,25) | SP |

### W16-20 (modelo 55)

- Valor Limite (Teto) do total da NF-e

| Valor informado | UF |
|---|---|
| 50 milhões | AC |
| 5 bilhões | AL, AP, BA, DF, ES, MA, PA, PB, PE, PI, RJ, RN, RS, RO, RR, SE, TO |
| 1 bilhão | AM |
| (em branco) | CE, GO, MS, MT |
| 170 milhões | MG |
| 500 milhões Alterado em 29/11/2017 | PR |
| 300000000 | SP |

### U01-20 (modelo 55 (65))

- Indicativo: Somente itens de Serviço na NF-e / NFC-e.
- 0=Não;
- 1=Aceita NF-e com somente itens de Serviço;

| Valor informado | UF |
|---|---|
| 0= não | AC |
| 0=Não | AL, AM, MG, MS, PB, PR, PE, RJ, SE |
| 1= Aceita | AP, DF, ES, MA, MT, PA, PI, RS, RO, RR |
| 0= Não | BA |
| (em branco) | CE, GO |
| 0=Não Alteração válida a partir de 18/06/2018. | RN |
| Modelos 55 e 65 -> 0=Não | SP |
| 0=Não Alterado em 16/11/2017 | TO |

### B25b-30 (modelo 65)

- Indicativo: Entrega a Domicílio na NFC-e
- 0=Não;
- 1=Aceita venda com entrega à domicílio;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, AL, AM, MG, MS, PR, PE |
| 1= Aceita | AP, BA, DF, ES, MA, MT, PA, PB, PI, RJ, RN, RS, RO, RR, SP, SE, TO |
| (em branco) | CE, GO |

### LA01-20, LA11-10 (modelo 65)

- Indicativo: Grupo de Combustível para a NFC-e.
- 0=Não obriga grupo de combustíveis para NFC-e com CFOP de combustível;
- 1= Obriga grupo de combustíveis para NFC-e com CFOP de combustível;
- 2= Obriga informação do Encerrante na venda de combustivel;

| Valor informado | UF |
|---|---|
| 1=obriga | AC, ES, MA, PI |
| 2=obriga Alterado em 15/06/2016 | AL |
| 1= Obriga | AP, PE, RR, SE |
| 0=Não obriga | AM, CE, MT, RJ, RN, SP |
| 2=Obriga encerrante | BA |
| 0=Não | DF |
| (em branco) | GO |
| 2=Obriga | MG |
| 2=Obriga Encerrante | MS |
| 0= Não | PA |
| 0= Não obriga | PB |
| 2= Obriga | PR |
| 1=Obriga | RS, RO |
| 1= Obriga 2= Obriga Alterado em 16/11/2017 | TO |

### N12-30 (modelo 65)

- Indicativo: CST=90 para a NFC-e.
- 0=Não;
- 1=Aceita CST 90;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, BA, MT, PR, RO, SP |
| 0=Não | AL, AM, CE, ES, MA, MG, MS, PA, PB, PE, PI, RJ, RN, RS, RR, SE, TO |
| 0= Não | AP, DF |
| (em branco) | GO |

### N12a-20 (modelo 65)

- Indicativo: CSOSN=900 para a NFC-e.
- 0=Não;
- 1=Aceita CSOSN 900;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, BA, MT, PR, RO, SP |
| 0=Não | AL, AM, CE, ES, MA, MG, MS, PA, PB, PE, PI, RJ, RN, RS, RR, SE, TO |
| 0= Não | AP, DF |
| (em branco) | GO |

### N12a-30 (modelo 65)

- Indicativo: CSOSN 103 e 400 para a NFC-e.
- 0=Não;
- 1=Aceita CSON 103 e 400;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, AL, AM, BA, ES, MA, MG, MS, MT, PA, PB, PR, PE, PI, RN, RS, RO, RR, SE, TO |
| 1= Aceita | AP, DF |
| 0=Não | CE, RJ |
| (em branco) | GO |
| 0= Não | SP |

### N12-81 e N12a-50 (modelo 65/55)

- Obriga o preenchimento dos campos vBCSTRet, pST, vICMSSubstituto e vICMSSTRet se indFinal=0 (id:B25a) e informado CST = 60 ou CSOSN=500.
- Observação: 0=Não; - 1=Sim.

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AP, AM, BA, CE, DF, ES, MA, MS, MT, PA, PR, PE, PI, RJ, RN, RO, RR, SP, SE, TO |
| (em branco) | GO |
| 1=Sim | MG, PB |
| 1=Sim. a partir de 29/04/2019 | RS |

### N12-82 e N12a-60 (modelo 65/55)

- Obriga o preenchimento dos campos do grupo opcional para Informações do ICMS Efetivo se indFinal=1 (id:B25a) e informado CST = 60 ou CSOSN=500
- Observação: 0=Não; - 1=Sim.

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AP, AM, BA, CE, DF, ES, MA, MG, MS, MT, PA, PB, PR, PE, PI, RJ, RN, RO, RR, SP, SE, TO |
| (em branco) | GO |
| 1=Sim, a partir de 29/04/2019 | RS |

### W16-30 (modelo 65)

- Valor Limite (Teto) do total da NFC-e

| Valor informado | UF |
|---|---|
| 100 mil | AC |
| 200 mil | AL, AP, BA, DF, ES, MA, MG, MS, MT, PA, PB, PR, PE, PI, RJ, RN, RS, RO, RR, SP, SE, TO |
| Atualmente não tem limite | AM |
| (em branco) | CE, GO |

### W16-40 (modelo 65)

- Valor Limite (Teto) do total da NFC-e sem identificação do destinatário

| Valor informado | UF |
|---|---|
| 10 mil | AC, AL, AP, AM, BA, DF, ES, MA, MS, MT, PA, PB, PR, PI, RJ, RN, RS, RO, RR |
| (em branco) | CE, GO |
| 3 mil | MG |
| 1 mil Alteração válida a partir de 01/07/2018. | PE |
| 10mil | SP |
| 5 mil Alteração válida a partir de 15/01/2018 | SE |
| 3 mil Alterado em 16/11/2017 | TO |

### W16-50, W16-60 (modelo 65)

- Indicativo: Identificação de Nome / Endereço do destinatário na NFC-e com valor acima do Teto
- 0=não;
- 1=Obriga Nome do destinatário se valor aciima do Teto;
- 2=Obriga Nome e Endereço do destinatário se valor acima do Teto;

| Valor informado | UF |
|---|---|
| 2=Obriga | AC, AL, CE, DF, ES, MA, MG, MS, MT, PA, PB, PI, RN, RS, RO, RR |
| 2= Obriga | AP |
| 0=Não Obs.: valor acima de 10.000 é exigido apenas o CPF | AM |
| 0=Não | BA, RJ, SE |
| (em branco) | GO |
| 1=Obriga | PR |
| 0=Não Alteração válida a partir de 01/07/2018. | PE |
| 2=obriga | SP |
| 2= obriga | TO |

### YA01-20, YA04-10, YA05-10 (modelo 65)

- Indicativo: Formas de Pagamento para a NFC-e.
- 0=Não obriga;
- 1=Obriga grupo de Formas de Pagamento (tag:pag);
- 2=Idem acima e Obriga grupo de cartão de crédito/debito (tag:card);
- 3=Obriga dados da credenciadora de cartão (tag:card/CNPJ e card/cAut);

| Valor informado | UF |
|---|---|
| 1= Obriga grupo de formas de pagamento (tag:pag) | AC |
| 3=Obriga Alterado em 23/05/2016 | AL |
| 0= Não | AP, DF, PI, SE |
| 1=Obriga grupo de Pagamento (tag:pag) | AM |
| 3= Obriga | BA |
| (em branco) | CE, GO, MT |
| 0= Não Obriga | ES, MA |
| 2=Obriga | MG |
| 3=Obriga | MS, PB, PR, PE, RN |
| 0=Não Obriga | PA |
| 0=Não obriga | RJ |
| 0=Não | RS, RO, RR |
| 1 = obriga | SP |
| 1= Obriga 2= Obriga 3= Obriga Alterado em 16/11/2017 | TO |

### YA04a-20 (modelo 65)

- Informado o tipo de integração como pagamento não integrado com o sistema de automação da empresa (tag: tpIntegra=2) para UF que não aceita esse tipo de integração.

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PR, PE, PI, RJ, RN, RS, RO, RR, SE |
| Não Implementada | AM |
| Regra não implementada. | SP |
| Não obriga Incluído em 16/11/2017 | TO |

### ZD01-10 e ZD02-10 (modelo não informado)

- Identificar o responsável técnico (CNPJ e demais dados para contato)

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, CE, DF, ES, GO, MA, MT, PA, PB, PR, PE, PI, RJ, RN, RS, RO, RR, SP, SE, TO |
| 1-Valida | AM |
| 1=Valida | BA, MS |
| 0=Não | MG |

### ZD07-10, 7ZD02-10, 7ZD08-10, 7ZD08-20 e 7ZD09-10 (modelo não informado)

- Manter cadastro do Responsável técnico (dados do RT e o CSRT)

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, CE, DF, ES, GO, MA, PA, PR, PI, RJ, RN, RS, RO, RR, SP, SE, TO |
| 1-Valida Obs.: ainda sob análise se inicia após um período para a formação do cadastro. | AM |
| 0=Não | BA, MG, MS, MT, PB, PE |

### ZX02-104, ZX02-300 ZX02-108, ZX02-308 ZX02-120, ZX02-320 (modelo 65)

- Indicativo: Validação do Hash do QR-Code na NFC-e.
- 0=Não;
- 1=Valida as informações do CSC e do Hash do QR-Code;
- Observação: Atualmente a SVRS não tem a informação do CSC fornecido pela UF para Empresa, inviabilizando esta validação.

| Valor informado | UF |
|---|---|
| 1=Valida | AC, AM, MG, MS, MT, PB, PR, PE, RS |
| 1=Valida Alterado em 05/09/2016 | AL |
| 0= Não | AP |
| 1= Valida | BA |
| (em branco) | CE, GO |
| 0 = Não | DF |
| 0=Não | ES, MA, PA, PI, RR |
| 1=Valida A partir 01/11/2016 Alterado em 02/05/2016 | RJ |
| 1=Valida Alteração válida a partir de 18/06/2018. | RN |
| 1= Valida Alterado em 14/12/2017 | RO |
| 1 = Todas as regras estão ativas | SP |
| 1= Valida A partir de 12/06/2017 | SE |
| 1= Valida A partir de 16/04/2018 | TO |

### ZX02-20 (modelo 65)

- Indicativo: Validação da URL no QR-Code para a NFC-e.
- 0=Não;
- 1=Valida URL informada no QR-Code;

| Valor informado | UF |
|---|---|
| 1=Valida | AC, BA, MG, MS, MT, PB, PR, PE, RS, SP, SE |
| (em branco) | AL, CE, GO |
| 0= Não | AP, DF |
| 0=Não | AM, ES, MA, PA, RR |
| 1=Valida A partir de 02/04/2019 Alterado em 31/10/2018 | PI |
| 1=Valida A partir de 01/11/2016 Alterado em 24/06/2016 | RJ |
| 1=Valida Alteração válida a partir de 18/06/2018. | RN |
| 1= Valida Alterado em 14/12/2017 | RO |
| 1= Valida A partir de 16/04/2018 | TO |

### ZX03-20 (modelo 65)

- Texto com a URL de consulta por chave de acesso a ser impressa no DANFE NFC-e. URLs, por UF, utilizadas para consulta por chave de acesso acesse: nfce.encat.org/consumidor/consulte-nota/
- Observação: 0=Não; - 1=Valida URL informada.

| Valor informado | UF |
|---|---|
| 1=Valida URL informada; | AC, AM, ES, MA, MS, MT, PR, PE, RJ, RN, RO, SE |
| 0=Não | AL, AP, BA, CE, DF, PA, PB, SP |
| (em branco) | GO, PI, RS, RR |
| 1= Valida | MG |
| 1=Valida URL informada (a partir de 03/12/2018) | TO |
