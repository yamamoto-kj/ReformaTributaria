# Regras de validação da NF-e e da NFC-e por UF (ENCAT)

- **Fonte:** https://nfce.encat.org/wp-content/uploads/2024/07/regra_validacao_geral-20240703-PB-BA3.xlsx (Portal Nacional da NFC-e, Desenvolvedor, Regras de Validação)
- **Data:** 03/07/2024 (nome do arquivo e propriedades)
- **Consulta:** 26/12/2026
- **Situação:** é a mais nova que se consegue baixar, mas não é a última: a página aponta para a de 07/10/2024 (`regra_validacao_geral-20241007-BA-SP.xlsx`), que dá erro 404. Antiga para decidir sozinha.
- **Observação:** a aba "RV 55e65" é a atualizada; a aba "Regra de Validação SVRS" guarda informações antigas, com alterações anotadas entre 2016 e 2022. Valores transcritos como estão, agrupados por UF.

## Aba "RV 55e65"

### B25b-30 (rejeição 785, modelo 65, NT2013.005)

Parâmetros: 0=Não; 1=Aceita venda entrega a Domicílio;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, AL, AM, AP, BA, CE, DF, ES, GO, MG, MS, MT, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| ~~Regra 785 não implementada. Não aceita modelo 65.~~ | MA |
| NFC | PE |

### BA20-30 (rejeição 924, modelo 55, NT2019.001)

Parâmetros: 0=Não; 1=Rejeita informado Cupom Fiscal referenciado;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AP, BA, CE, DF, ES, GO, MG, MS, PA, PR, PI, RN, RO, RR, RS, SC, SE, SP, TO |
| 1=Rejeita | AM, MT, PB, RJ |
| Regra 924 facultativa não implementada. | MA |
| 1-Rejeita | PE |

### C18-14 (rejeição 347, modelo 55, NT2015.002)

Parâmetros: 0=Não; 1=Aceita IE-ST em Op. Interna ou Op. Exterior;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, ES, MA, MG, MS, MT, PB, PR, PI, RJ, RN, RS, SC, SE, SP, TO |
| 1=Aceita | DF, GO, PA, RO, RR |
| 0, a nota é rejeitada. A única exceção é para operação interna e o emitente for a FIAT | PE |

### C21-10 (rejeição 812, modelo 55/65, NT2015.002)

Parâmetros: 0=Não; 1=Aceita CRT=2 (excesso Sublimite);

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| 1 - não implementamos a regra | PE |

### E16a-30, E16a-35 (rejeição 805, modelo 55, NT2015.003)

Parâmetros: 0=Não; 1=Aceita Op. Interestadual; 2=Aceita Op. Interestadual e Op. Interna; 3=Aceita Op. Interna;

| Valor informado | UF |
|---|---|
| 2=Aceita em OIE e Op. Interna | AC, AL, AP, DF, ES, PR, PI, RJ, RO, RR, RS, SC, TO |
| 0=Não | AM, CE, GO, MG, MS, MT, PB, RN, SE, SP |
| 3=Aceita Op. Interna; | BA |
| Se o parâmetro for em relação às UF que não permitem operação interestadual ou interna, então o parâmetro para UF=MA seria 0=Não pois não está na lista que está na regra de negócios (AM, BA, CE, GO, MG, MS, MT, PA, PE, RN, SE, SP). | MA |
| 3=Aceita em Op. Interna | PA |
| 3 - não implementamos a regra para operação interna | PE |

### H02-10 (rejeição 927, modelo 55/65, NT2019.001)

Parâmetros: 0=Não; 1=Rejeita número Item não sequencial e contínuo;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AP, BA, CE, DF, ES, GO, MG, MS, PA, PB, PI, RN, RO, RR, RS, SC, SE, TO |
| 1-Rejeita | AM |
| 1=Rejeita número Item não sequencial e contínuo | MA |
| 1=Rejeita | MT, PR, RJ, SP |
| 0 - não implementamos a regra | PE |

### I08-90 (rejeição 523, modelo 55, NT2010.010)

Parâmetros: 0=Não; 1=Valida

| Valor informado | UF |
|---|---|
| 1-Valida | AC, AL, AM, AP, BA, CE, DF, ES, GO, MG, MS, MT, PA, PB, PI, RN, RO, RR, RS, SE, TO |
| 0=Não | MA, SP |
| 0-Não | PR, RJ, SC |
| 1 - valida | PE |

### I08-180 (rejeição 375, modelo 55, NT2015.002)

Parâmetros: 0=Não; 1=Rejeita CFOP 5929 com NFC-e Referenciada;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, PA, PB, PR, PI, RN, RO, RR, RS, SE, SP, TO |
| 1=Rejeita CFOP 5929 e 6929 | MT |
| 0 - Só rejeita com CFOP 6929 | PE |
| 1=Rejeita | RJ, SC |

### I08-194 (rejeição 475, modelo 55, NT2022.003)

Parâmetros: 0=Não; 1=Rejeita CFOP Venda p/ nContrib

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, DF, ES, GO, MA, MG, MS, MT, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| 1=Sim | CE |
| 0 - não implementamos a regra | PE |

### I08-198 (rejeição 475, modelo 55, NT2022.003)

Parâmetros: 0=Não; 1=Rejeita CFOP Outros p/ nContrib

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, DF, ES, GO, MA, MG, MS, MT, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| 1=Sim | CE |
| 0 - não implementamos a regra | PE |

### I52-10 (rejeição 340, modelo 55, NT2013.005)

Parâmetros: 0=Não; 1=Obriga grupo exportação indireta;

| Valor informado | UF |
|---|---|
| 1=Obriga | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MS, MT, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, SP |
| 0=Não | MG, TO |
| 1 - implementada | PE |

### K01-10 (rejeição 840, modelo 55, NT2021.004)

Parâmetros: 0=Não; 1=Obriga grupo Medicamentos, cfme NCM

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, CE, DF, ES, GO, MG, MS, MT, PA, PB, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| 1=Obriga grupo Medicamentos, cfme NCM | BA |
| 0=Não. | MA |
| REGRA DESABILITADA | PR |
| 0 - não implementamos a regra | PE |

### LA01-20 (rejeição 660, modelo 55/65, NT2017.002)

Parâmetros: 0=Não; 1=Obriga grupo de combustível; 2=Obriga info do Encerrante;

| Valor informado | UF |
|---|---|
| 1=Obriga Grupo | AC, AP, ES, GO, MA, MS, PI, RO, RR, RS, SE |
| 2=Obriga Encerrante | AL, SC, TO |
| 0=Não | AM, CE, DF, PA, PB, RJ, RN |
| 1=Obriga grupo de combustível | BA |
| 2=Obriga info do Encerrante na NFC-e | MG |
| Para NF-e (55): 1=Obriga; para NFC-e (65): 0=Não | MT |
| 2=Obriga info do Encerrante; | PR |
| 1 - implementada | PE |
| 1=Obriga | SP |

### LA11-10 (rejeição 378, modelo 65, NT2015.002)

Parâmetros: Vide LA01-20.

| Valor informado | UF |
|---|---|
| -x- | AC, AL, AM, AP, CE, DF, ES, GO, MG, MS, PA, PB, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| 1=Obriga grupo de combustível | BA |
| ~~Regra 378 não implementada. Modelo 65 não aceito.~~ | MA |
| 0=Não | MT |
| (em branco) | PR |
| NFC | PE |

### N12-30 (rejeição 766, modelo 65, NT2015.002)

Parâmetros: 0=Não; 1=Aceita CST 90;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, BA, PR, RO |
| 0=Não | AL, AM, AP, CE, DF, ES, GO, MG, MS, PA, PB, PI, RJ, RN, RR, RS, SC, SE, SP, TO |
| ~~Regra 766 não implementada. Modelo 65 não aceito.~~ | MA |
| 1=Aceita CST 90 e 61 | MT |
| NFC | PE |

### N12-70 (rejeição 508, modelo 55, NT2017.002)

Parâmetros: 0=Não; 1=Aceita CST 10;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AP, CE, DF, GO, MA, MG, MS, MT, PA, PR, PI, RJ, RO, RR, RS, SC, SE, SP, TO |
| 1=Aceita | AM, BA, ES, PB, RN |
| 1 - aceita CST 10 na operação interna | PE |

### N12-80 (rejeição 529, modelo 55, NT2016.002)

Parâmetros: 0=Não; 1=Aceita CST 51; 2=Aceita CST 50 e 51;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, CE, DF, ES, GO, MA, MG, MS, MT, PB, RN, RO, RR, RS, SC, SE, SP, TO |
| 2=Aceita CST 50 e 51 | BA, PA |
| 1=Aceita CST51 | PR |
| 2 - Aplicamos a exceção 3 e 4 | PE |
| 1=Aceita | PI, RJ |

### N12-81, N12a-50 (rejeição 938, modelo 55, NT2018.005)

Parâmetros: 0=Não; 1=Obriga campos ICMS Substituto CST-60; 2=CSOSN-500; 3=CST-60 e CSOSN-500;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PI, RJ, RN, RO, RR, SE, TO |
| 3=CST-60 e CSOSN-500; | PR |
| 0 - não implementamos a regra | PE |
| 1=Obriga no CST 60 | RS |
| 2=Obriga | SC |
| 1=Obriga | SP |

### N12-82, N12a-60 (rejeição 906, modelo 55/65, NT2018.005)

Parâmetros: 0=Não; 1=Obriga campos ICMS Efetivo CST-60; 2=CSOSN-500; 3=CST-60 e CSOSN-500;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| 3=CST-60 e CSOSN-500; | BA |
| 0 - não implementamos a regra | PE |

### N12-85 (rejeição 930, modelo 55/65, NT2019.001)

Parâmetros: 0=Não; 1=Não informado cBenef; 55=Só na NF-e; 65=Só na NFC-e;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PI, RN, RO, RR, RS, SC, SE, SP, TO |
| 1=Não informado cBenef | PR |
| 0 - não implementamos a regra | PE |
| 1=Rejeita | RJ |

### N12-86 (rejeição 928, modelo 55/65, NT2019.001)

Parâmetros: 0=Não; 1=CST sem cBenef; 55=Só na NF-e; 65=Só na NFC-e;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PI, RN, RO, RR, SC, SE, SP, TO |
| 1=CST sem cBenef | PR |
| 0 - não implementamos a regra | PE |
| 1=Rejeita | RJ, RS |

### N12-90 (rejeição 934, modelo 55/65, NT2019.001)

Parâmetros: 0=Não; 1=Rejeita não informado ICMS Deson; 55=p/ NF-e; 65=p/ NFC-e;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PR, PI, RN, RO, RR, RS, SC, SE, SP, TO |
| 0 - não implementamos a regra | PE |
| 1=Rejeita | RJ |

### N12-94 (rejeição 931, modelo 55/65, NT2019.001)

Parâmetros: 0=Não; 1=cBenef e CST incompatíveis; 55=Só na NF-e; 65=Só na NFC-e;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PI, RN, RO, RR, RS, SC, SE, SP, TO |
| 1=cBenef e CST incompatíveis | PR |
| 0 - não implementamos a regra | PE |
| 1=Rejeita | RJ |

### N12-97 (rejeição 929, modelo 55, NT2019.001)

Parâmetros: 0=Não; 1=Rejeita não info ICMS diferido (CST=51);

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PI, RN, RO, RR, RS, SC, SE, SP, TO |
| 1=Rejeita não info ICMS diferido (CST=51) | PR |
| 0 - não implementamos a regra | PE |
| 1=Rejeita | RJ |

### N12-98 (rejeição 946, modelo 55/65, NT2019.001)

Parâmetros: 0=Não; 1=cBenef inexistente; 55=Só na NF-e; 65=Só na NFC-e;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, ES, GO, MA, MG, MS, MT, PA, PB, PI, RN, RO, RR, SC, SE, SP, TO |
| 1=Rejeita | DF, RJ, RS |
| 1=cBenef inexistente | PR |
| 0 - não implementamos a regra | PE |

### N12a-20 (rejeição 383, modelo 65, NT2015.002)

Parâmetros: 0=Não; 1=Aceita CSOSN 900;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, BA, MT, PR, RO |
| 0=Não | AL, AM, AP, CE, DF, ES, GO, MG, MS, PA, PB, PI, RJ, RN, RR, RS, SC, SE, SP, TO |
| ~~Regra 383 não implementada. Modelo 65 não aceito.~~ | MA |
| NFC | PE |

### N12a-30 (rejeição 384, modelo 65, NT2015.002)

Parâmetros: 0=Não; 1=Aceita CSOSN 103 e 400;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, AL, AM, AP, BA, DF, ES, GO, MS, MT, PA, PB, PR, PI, RN, RO, RR, RS, SC, SE, TO |
| 0=Não | CE, MG, RJ, SP |
| ~~Regra 384 não implementada. Modelo 65 não aceito.~~ | MA |
| NFC | PE |

### N18-10, N18-20 (rejeição 932, 933, modelo 55, NT2019.001)

Parâmetros: 0=Não; 1=Ver pMVAST, conforme modBCST;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AP, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PI, RN, RO, RR, RS, SC, SE, SP, TO |
| 1=Ver pMVAST, conforme modBCST | AM |
| 1=Ver pMVAST, conforme modBCST; | BA, PR |
| 0 - não implementamos a regra. Retirada a pedido da gestão | PE |
| 1=Verifica | RJ |

### N23d-10 (rejeição 860, modelo 55, NT2016.002)

Parâmetros: 0=Não; 1=Valida cálculo FCP-ST;

| Valor informado | UF |
|---|---|
| -x- | AC, AL, AP, CE, DF, ES, GO, MG, MS, PA, PB, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| (em branco) | AM |
| 1=Valida cálculo FCP-ST; | BA, MA |
| Para NF-e (55): 1=Valida; Para NFC-e (65): 1=Valida | MT |
| 0=Não; | PR |
| 1 - implementada | PE |

### U01-20 (rejeição 592, modelo 55/65, NT2013.005)

Parâmetros: 0=Não; 1=Aceita item de Serviço; 2=Aceita item de Serviço somente na NF-e conjugada;

| Valor informado | UF |
|---|---|
| 2=Aceita Item de Serviço na NF-e Conjugada | AC, AL, PB, RJ, RN, SE, TO |
| (em branco) | AM |
| 1=Aceita | AP, CE, DF, ES, GO, MA, MG, MS, PA, PI, RO, RR, RS, SC, SP |
| 1=Aceita item de Serviço | BA |
| 0=Não | MT, PR |
| 0 - não aplicamos a exceção | PE |

### W03-20 (rejeição 935, modelo 55/65, NT2019.001)

Parâmetros: Vide valor limite BC NF-e / NFC-e;

| Valor informado | UF |
|---|---|
| -x- | AC, AL, AP, BA, CE, DF, ES, GO, MG, MS, MT, PA, PB, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| Não valida | AM |
| 0=Não | MA |
| NFC-e: Não NF-e: 500MI | PR |
| Implementamos essa regra. Atualmento o valor está em R$ 1.100.000.000,00 | PE |

### W04-20 (rejeição 417, modelo 55/65, NT2013.005)

Parâmetros: Valor limite total de ICMS;

| Valor informado | UF |
|---|---|
| 16.5 MI | AC |
| 5 BI | AL, AP, CE, DF, ES, GO, MG, MS, PA, PB, PI, RJ, RN, RO, RR, RS, SC, SE, TO |
| Não valida | AM |
| 8.670.000,00 | BA |
| Regra facultativa não implementada. | MA |
| Não | MT |
| NFC-e: 1MI NF-e: 100MI | PR |
| não implementamos a regra | PE |
| 75.000.000,00/50.000,00 | SP |

### W06-20 (rejeição 418, modelo 55/65, NT2013.005)

Parâmetros: Valor limite total de ICMS-ST;

| Valor informado | UF |
|---|---|
| 33 MI | AC |
| 5 BI | AL, AP, CE, DF, ES, GO, MG, MS, PA, PB, PI, RJ, RN, RO, RR, RS, SC, SE, TO |
| Não valida | AM |
| 5.100.000,00 | BA |
| Regra facultativa não implementada. | MA |
| Não | MT |
| NFC-e: Não se aplica. NF-e: 100MI | PR |
| não implementamos a regra | PE |
| 75.000.000,00/50.000,00 | SP |

### W16-20 (rejeição 628, modelo 55, NT2011.004)

Parâmetros: Valor limite total da NF-e;

| Valor informado | UF |
|---|---|
| 106 MI | AC |
| 5 BI | AL, AP, CE, DF, ES, GO, MA, MG, MS, PA, PB, PI, RN, RO, RR, SC, SE, TO |
| Não valida | AM |
| 51.000.000,00 | BA |
| Valor 100.000.000 | MT |
| 500MI | PR |
| Implementamos essa regra. Atualmento o valor está em R$ 1.100.000.000,00 | PE |
| 300 MI | RJ |
| 150 MI | RS |
| 300.000.000,00 | SP |

### W16-30 (rejeição 780, modelo 65, NT2013.005)

Parâmetros: Valor limite total da NFC-e;

| Valor informado | UF |
|---|---|
| 100 mil | AC |
| 200 mil | AL, AM, AP, BA, CE, DF, ES, GO, MG, MS, MT, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| ~~Regra 780 não implementada. Modelo 65 não aceito.~~ | MA |
| NFC | PE |

### W16-40 (rejeição 750, modelo 65, NT2015.002)

Parâmetros: Valor limite total da NFC-e sem identificação do destinatário;

| Valor informado | UF |
|---|---|
| 10 mil | AC, AL, AM, AP, BA, CE, DF, ES, GO, MG, MS, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SP, TO |
| ~~Regra 750 não implementada. Modelo 65 não aceito.~~ | MA |
| 1000 | MT |
| NFC | PE |
| 5 mil | SE |

### W16-50, W16-60 (rejeição 751, 752, modelo 65, NT2015.002)

Parâmetros: 0=Não; 1=Se valor acima do teto, obriga CPF/CNPJ e Nome Destinatário; 2=Idem, obriga também o Endereço;

| Valor informado | UF |
|---|---|
| 2=Obriga Nome e Ender. | AC, AL, AM, AP, CE, DF, ES, GO, MS, PA, PB, PR, PI, RN, RO, RR, RS, SC, SP |
| 0=Não | BA, RJ, SE, TO |
| ~~Regra 751, 752 não implementada. Modelo 65 não aceito.~~ | MA |
| 2=Idem, obriga também o Endereço | MG |
| 2=Idem, obriga também o Endereço; | MT |
| NFC | PE |

### X02-20 (rejeição 868, modelo 55, NT2016.002)

Parâmetros: 0=Não; 1=Rejeita NF-e com dados de Transporte em operação Interna

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AP, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, TO |
| 1=Rejeita | AM, SP |
| 1=Rejeita NF-e com dados de Transporte em operação Interna | BA |
| 1 - aplicamos a regra para rejeitar nas operações internas se UF emi <> UF dest | PE |

### Z13-10 (rejeição 941, modelo 55/65, NT2021.004)

Parâmetros: 0=Não; 1=Valida formato nProc, na UF

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| 1=Valida formato nProc, na UF | PR |
| 0 - não implementamos a regra | PE |

### YA04-10, YA04a-20, YA05-10 (rejeição 391, 737, 392, modelo 55/65, NT2015.002)

Parâmetros: 0=Não; 2=Pgto com cartão, obriga grupo "card"; 3=Obriga também dados credenciadora (CNPJ e cAut); 4=Obriga também pgto integrado (tpIntegra=1);

| Valor informado | UF |
|---|---|
| 1=Obriga grupo pag | AC |
| 3=Obriga CNPJ Credenciadora | AL, RJ, RN, SP, TO |
| 0=Não | AM, AP, CE, DF, ES, GO, MS, PA, PI, RO, RR, RS, SC, SE |
| 0=Não a partir 01/07/24 | BA, PB |
| 391 = não implementada / 392 = Sim, está aplicando / 737 = Não. | MA |
| 3=Obriga também dados credenciadora (CNPJ e cAut) | MG |
| 3=Obriga também dados credenciadora (CNPJ e cAut) e além disso tBand | MT |
| PR valida somente a YA05-10 (Rej. 392) | PR |
| 3 - Só implementamos a 392. Não implementamos a regra 391. A 737 foi retirada a pedido da gestão. | PE |

### ZD01-10 (rejeição 972, modelo 55/65, NT2018.005)

Parâmetros: 0=Não; 1=Obriga dados do RT; 5=Obriga CSRT e Hash CSRT; 6=Valida CSRT com Cadastro;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AP, CE, DF, ES, GO, MA, MG, MT, PA, PB, PI, RJ, RN, RO, RR, RS, SE, SP, TO |
| 1-Valida grupo de informações do responsável técnico | AM |
| 1=Obriga dados do RT | BA |
| 1=Obriga RT | MS, PR, SC |
| 1 - regra implementada | PE |

### ZD07-10 (rejeição 975, modelo 55/65, NT2018.005)

Parâmetros: Vide ZD01-10.

| Valor informado | UF |
|---|---|
| -x- | AC, AL, AM, AP, CE, DF, ES, GO, MG, MS, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| 0=Não | BA, MT |
| 0=Não. | MA |
| 0 - não implementamos a regra | PE |

### ZX02-20 (rejeição 395, modelo 65, NT2015.002)

Parâmetros: 0=Não; 1=Valida URL consulta QR-Code;

| Valor informado | UF |
|---|---|
| 1=Valida | AC, AL, AM, BA, PB, RJ, RN, RO, RS, SE, SP, TO |
| 0=Não | AP, CE, DF, ES, GO, MS, MT, PA, PI, RR, SC |
| ~~Regra 395 não implementada. Modelo 65 não aceito.~~ | MA |
| 1=Valida URL consulta QR-Code; | MG |
| 0=Não; | PR |
| NFC | PE |

### ZX02-104, ZX02-108, ZX02-120 (rejeição 462, 463, 464, modelo 65, NT2016.002)

Parâmetros: 0=Não; 1=Valida CSC e Hash do QR-Code;

| Valor informado | UF |
|---|---|
| 1=Valida | AC, AL, BA, MT, PB, RJ, RN, RO, RS, SE, SP, TO |
| 1-Valida | AM |
| 0=Não | AP, CE, DF, ES, GO, MS, PA, PI, RR, SC |
| ~~Regra 462, 463, 464 não implementada. Modelo 65 não aceito.~~ | MA |
| 1=Valida CSC e Hash do QR-Code; | MG |
| QR-CODE 100 não é mais válido vide RV ZX02-15 | PR |
| NFC | PE |

### ZX03-20 (rejeição 878, modelo 65, NT2016.002)

Parâmetros: 0=Não; 1=Valida URL consulta Chave Acesso;

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, BA, CE, DF, ES, GO, MS, PA, PB, PI, RJ, RN, RO, RR, RS, SC, SE, TO |
| ~~Regra 878 não implementada. Modelo 65 não aceito.~~ | MA |
| 1=Valida URL consulta Chave Acesso; | MG |
| 1=Valida | MT, SP |
| 1=Valida URL consulta Chave Acesso | PR |
| NFC | PE |

### 1C17-50 (rejeição 307, modelo 55, NT2020.005)

Parâmetros: 0=Não; 1=Valida Emitente bloqueado pela UF Destino (Legislação Nacional)

| Valor informado | UF |
|---|---|
| 1=Valida | AC, AL, AM, AP, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| 1 - implementada | PE |

### 7C21-10 (rejeição 481, modelo 55/65, NT2022.003)

Parâmetros: 0=Não; 1=Valida CRT do Emitente

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AM, AP, DF, ES, GO, MA, MG, MS, MT, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, TO |
| 1=Valida CRT do Emitente | BA |
| 1=Sim | CE |
| 0 - não implementamos a regra | PE |
| 1=Valida | SP |

### 7ZD02-10, 7ZD08-10, 7ZD08-20, 7ZD09-10 (rejeição 974, 976, 977, 978, modelo 55/65, NT2018.005)

Parâmetros: Vide ZD01-10.

| Valor informado | UF |
|---|---|
| -x- | AC, AL, AM, AP, CE, DF, ES, GO, MG, MS, PA, PB, PR, PI, RJ, RN, RO, RR, RS, SC, SE, SP, TO |
| 0=Não | BA, MT |
| Regras facultativas 974, 976, 977 e 978 não implementadas. | MA |
| 0 - não implementamos a regra | PE |

### W16a-10 (rejeição 685, modelo 55/65, NT2013.003)

Parâmetros: 0=Não;1=Valida

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, CE, DF, ES, GO, MS, PA, PB, PI, RJ, RN, RO, RR, RS, SC, SE, TO |
| 0=Não | AM |
| 1=Valida | BA, MG, MT, PR |
| 1-Valida. | MA |
| 1 - implementada | PE |
| 1=valida | SP |

## Aba "Regra de Validação SVRS" (antiga)

### TODAS (modelo 55/65)

- AMBIENTE DE HOMOLOGAÇÃO DISPONÍVEL PARA EMPRESAS DESENVOLVEDORAS
- Observação: SIM ou NÃO - canal de solicitação
- Comentário na célula C2: MT informou em 14/04/2020

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, BA, CE, DF, ES, GO, MA, MG, PA, PB, PR, PE, PI, RN, RS, RO, RR, SC, SP, SE, TO |
| SIM - http://portalnfce.sefaz.am.gov.br/desenvolvedor/ambiente-de-homologacao-para-desenvolvedores/ - 27/11/2019 | AM |
| NÃO - (pelo menos a médio e curto prazos) - informação prestada em ter 10/12/2019 | MS |
| Para a realização de testes, tanto na NF-e como na NFC-e, a empresa deve usar a inscrição estadual e o CSC genérico abaixo: - IE genérica: 139999990; - CSC genérico (no caso de NFC-e): tokenficticioparahomologacaonfce - O CNPJ ou CPF do emissor pode ser o da empresa ou algum outro número de documento válido. O desenvolvedor deve ter um certificado válido. Depois, solicitamos nos informar se o teste da empresa foi bem sucedido. | MT |
| SIM - dfe@fazenda.rj.gov.br - 21/11/2019 | RJ |

### I08-180 (NT 2015.002) (modelo 55 (65))

- Indicativo: CFOP 5.929 com NFC-e referenciada
- 0=Não;
- 1=Aceita CFOP 5929 com NFC-e referenciada;
- Observação: Autoriza por interpretação da legislação existente sobre Cupom Fiscal. Portaria CAT 12/2015.

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, AL, AM, BA, MG, PA, PB, PR, RO, RR, SP, SE, TO |
| 1= Aceita | AP, ES, MA, PI, RN, RS |
| (em branco) | CE, GO |
| 1=AceitaAutoriza por interpretação da legislação existente sobre Cupom Fiscal. Inciso II, § 2º, Art. 88-A do Decreto nº 18.955/1997. Portaria SEF nº 234/2014. | DF |
| 1= Aceita - Regra aplicada na NF-e | MS |
| 0=Não | MT, PE, RJ, SC |

### I52-10 (NT 2013/005 v 1.10) (modelo 55)

- Indicativo: Chave de Acesso na Exportação Indireta da NF-e.
- 0=Não;
- 1=Obriga grupo para exportação indireta, com as Chaves de Acesso das
- NF-e enviadas para exportação;
- Observação: Deve ser obrigatório o uso da NF-e na expotação, mas algumas UF ainda aceitam a exportação com NF modelo 4 – Produtor Rural (por exemplo: MT).

| Valor informado | UF |
|---|---|
| 1=obriga | AC, AL, ES, MA, MT, PA, PB, PI, RO, RR, SP, SE |
| (em branco) | AP, CE, GO |
| 0=Não | AM, MG, PR |
| 1=Obriga | BA, PE |
| 1= Obriga | DF, RJ, RS, SC |
| 1= Obriga Regra aplicada na NFC-e | MS |
| 2= Obriga | RN |
| 0=Não Alterado em 23/08/2018 | TO |

### W03-20 (NT2019.001) (modelo 55/65)

- Valor total da Base de Cálculo superior ao valor limite estabelecido
- Observação: 0=Não; - 1=Sim.
- Comentário na célula B10: RS alterou a partir de 19/05/2020 para 150 milhoes

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, AM, BA, CE, DF, GO, MA, MG, MS, PA, PB, PE, PI, RN, RO, RR, SC, SP, SE, TO |
| 0=Não | ES, MT, PR |
| implementada para 55 e 65 5bilhões | RJ |
| 150 milhões - a partir 19/05/2020 | RS |

### W04-20 (modelo 55)

- Valor Limite (Teto) do total de ICMS da NF-e
- Comentário na célula B11: RS alterou a partir de 19/05/2020 para 150 milhoes

| Valor informado | UF |
|---|---|
| 16,5 milhões | AC |
| 5 bilhões | AL, AP, BA, DF, ES, MA, PA, PB, PE, PI, RJ, RN, RO, RR, SC, SE, TO |
| 1 bilhão | AM |
| (em branco) | CE, GO, MS, MT |
| 60 mil | MG |
| 150 milhões Alterado em 29/11/2017 | PR |
| 150 milhões - a partir 19/05/2020 | RS |
| 75 milhões (300.000.000,00 * 0,25) | SP |

### W06-20 (modelo 55)

- Valor Limite (Teto) do total de ICMS-ST da NF-e
- Comentário na célula B12: RS alterou a partir de 19/05/2020 para 150 milhoes

| Valor informado | UF |
|---|---|
| 33 milhões | AC |
| 5 bilhões | AL, AP, BA, DF, ES, MA, PA, PB, PE, PI, RJ, RN, RO, RR, SC, SE, TO |
| 1 bilhão | AM |
| (em branco) | CE, GO, MS, MT |
| 200 mil | MG |
| 100 milhões Alterado em 29/11/2017 | PR |
| 150 milhões - a partir 19/05/2020 | RS |
| 75 milhões (300.000.000,00 * 0,25) | SP |

### W16-20 (NT 2011/004) (modelo 55)

- Valor Limite (Teto) do total da NF-e
- Comentário na célula B13: RS alterou a partir de 19/05/2020 para 150 milhoes

| Valor informado | UF |
|---|---|
| 50 milhões | AC |
| 5 bilhões | AL, AP, BA, DF, ES, MA, PA, PB, PE, PI, RJ, RN, RO, RR, SC, SE, TO |
| 1 bilhão | AM |
| (em branco) | CE, GO, MT |
| 170 milhões | MG |
| Regra aplicada na NF-e | MS |
| 500 milhões Alterado em 29/11/2017 | PR |
| 150 milhões - a partir 19/05/2020 | RS |
| 300000000 | SP |

### U01-20 (NT 2010/010) alterada pela NT 2022.004 (modelo 55 (65))

- Indicativo: Somente itens de Serviço na NF-e / NFC-e.
- 0=Não aceita item de Serviço;
- 1=Aceita itens de Serviço; 2=Aceita item de Serviço somente na NF-e/NFC-e conjugada (que contenha também itens de ICMS).
- Observação: 1=Aceita itens de Serviço;
- Comentário na célula B14: RV alterada a partir 01/01/2023

| Valor informado | UF |
|---|---|
| 2 - Aceita item de serviço somente na NF-e conjugada | AC, AL, AM, BA, PB, PR, PE, RJ, RN, SE, TO |
| 1=Aceita item de Serviço | AP, ES, MA, MT, PA, PI, RS, RO, RR, SC |
| 2=Aceita item de Serviço somente na NF-e/NFC-e conjugada (que contenha também itens de ICMS)" OBS: somente aceita mediante convênio estabelecido com o município interessado. | CE |
| 0=Não aceita item de Serviço | DF |
| 2=Aceita item de Serviço somente na NF-e/NFC-e conjugada (que contenha também itens de ICMS) | GO, MG |
| 2 - Aceita item de serviço somente na NF-e conjugada - Regra aplicada na NF-e e NFC-e | MS |
| NFC-e - 0=Não aceita item de Serviço; NF-e: RV desabilitada | SP |

### B25b-30 (NT 2016.002) (modelo 65)

- Indicativo: Entrega a Domicílio na NFC-e
- 0=Não;
- 1=Aceita venda com entrega à domicílio;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, AL, AM, MG, PR, PE |
| 1= Aceita | AP, BA, DF, ES, MA, MT, PA, PB, PI, RJ, RN, RS, RO, RR, SC, SP, SE, TO |
| (em branco) | CE, GO |
| 1=Aceita – Regra executando na NFC-e | MS |

### LA01-20, LA11-10 (NT 2016.002/ NT 2015.002) (modelo 65)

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
| 2=Obriga Encerrante - LA01-20 aplicada na NF-e e NFC-e, e LA11-10 aplicada na NFC-e | MS |
| 0= Não | PA |
| 0= Não obriga | PB |
| 2= Obriga | PR |
| 1=Obriga | RS, RO |
| 2= Obriga encerrante | SC |
| 1= Obriga 2= Obriga Alterado em 16/11/2017 | TO |

### N12-30 . (NT 2015.002) (modelo 65)

- Indicativo: CST=90 para a NFC-e.
- 0=Não;
- 1=Aceita CST 90;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, BA, MT, PR, RO, SP |
| 0=Não | AL, AM, CE, ES, MA, MG, PA, PB, PE, PI, RJ, RN, RS, RR, SC, SE, TO |
| 0= Não | AP, DF |
| (em branco) | GO |
| 0=Não – Aplicada na NFC-e | MS |

### N12a-20 (NT 2015.002) (modelo 65)

- Indicativo: CSOSN=900 para a NFC-e.
- 0=Não;
- 1=Aceita CSOSN 900;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, BA, MT, PR, RO, SP |
| 0=Não | AL, AM, CE, ES, MA, MG, PA, PB, PE, PI, RJ, RN, RS, RR, SC, SE, TO |
| 0= Não | AP, DF |
| (em branco) | GO |
| 0=Não - Aplicada na NFC-e | MS |

### N12a-30 (NT 2015.002) (modelo 65)

- Indicativo: CSOSN 103 e 400 para a NFC-e.
- 0=Não;
- 1=Aceita CSON 103 e 400;

| Valor informado | UF |
|---|---|
| 1=Aceita | AC, AL, AM, BA, ES, MA, MG, MT, PA, PB, PR, PE, PI, RN, RS, RO, RR, SC, SE, TO |
| 1= Aceita | AP, DF |
| 0=Não | CE, RJ |
| (em branco) | GO |
| 1=Aceita - Aplicada na NFC-e | MS |
| 0= Não | SP |

### N12-81 e N12a-50 - a Nota Técnica 2018.005 – v 1.20 excluiu a aplicação destass regras de validação para o Modelo 65 (modelo 65/55)

- Obriga o preenchimento dos campos vBCSTRet, pST, vICMSSubstituto e vICMSSTRet se indFinal=0 (id:B25a) e informado CST = 60 ou CSOSN=500.
- Observação: 0=Não; - 1=Sim.

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AP, AM, BA, CE, DF, ES, GO, MA, MG, MT, PA, PB, PR, PE, PI, RJ, RN, RS, RO, RR, SP, SE, TO |
| 0=Não – Regra não aplicada na NF-e e NFC-e | MS |
| 1= Sim | SC |

### N12-82 e N12a-60 (NT 2018.005) (modelo 65/55)

- Obriga o preenchimento dos campos do grupo opcional para Informações do ICMS Efetivo se indFinal=1 (id:B25a) e informado CST = 60 ou CSOSN=500
- Observação: 0=Não; - 1=Sim.

| Valor informado | UF |
|---|---|
| 0=Não | AC, AL, AP, AM, BA, CE, DF, ES, MA, MG, MT, PA, PB, PR, PE, PI, RJ, RN, RO, RR, SP, SE, TO |
| (em branco) | GO |
| 0=Não – Regra não aplicada na NF-e e NFC-e | MS |
| 1=Sim, a partir de 29/04/2019 | RS |
| 0 = Não | SC |

### N12-85 (NT 2019.001) (modelo 65/55)

- CST com benefício fiscal e não informado o código de benefício fiscal [nItem: nnn]
- Observação: 0=Não; - 1=Sim.

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, AM, BA, CE, DF, GO, MA, MG, MS, PA, PB, PE, PI, RN, RO, RR, SP, SE, TO |
| 0=Não | ES, SC |
| 0=Não Regra de Validação (RV) - implementação futura (será avisado pela UF) | MT |
| 1=Sim - 02/09/2019 | PR |
| 1=Sim Anexo XVIII da Parte II da Resolução SEFAZ nº 720/14, incluído pela Resolução SEFAZ nº 13/19. CST 20, 30, 40, 70 e 90 ) - 1º de outubro de 2019 | RJ |
| 1=Sim | RS |

### N12-86 (NT 2019.001) (modelo 65/55)

- Informado código de benefício fiscal para CST sem benefício fiscal
- Observação: 0=Não; - 1=Sim.

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, AM, BA, CE, DF, GO, MA, MG, MS, PA, PB, PE, PI, RN, RO, RR, SP, SE, TO |
| 0=Não | ES, SC |
| 0=Não Regra de Validação (RV) - implementação futura (será avisado pela UF) | MT |
| 1=Sim - 02/09/2019 | PR |
| 1=Sim CST 20 , 30, 40, 70 e 90 - 1º de outubro de 2019 | RJ |
| 1=Sim | RS |

### N12-90 (NT 2019.001) (modelo 65/55)

- Não informado valor do ICMS desonerado ou o Motivo de desoneração
- Observação: 0=Não; - 1=Sim.

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, AM, BA, CE, DF, GO, MA, MG, MS, PA, PB, PE, PI, RN, RS, RO, RR, SP, SE, TO |
| 0=Não | ES, PR, SC |
| 0=Não Regra de Validação (RV) - implementação futura (será avisado pela UF) | MT |
| 1=Sim CST 20, 40, 70 (para 90 ver exceção na NT - 1º de outubro de 2019 | RJ |

### N12-94 (NT 2019.001) (modelo 65/55)

- Informado código de benefício fiscal para CST sem benefício fiscal
- Observação: 0=Não; - 1=Sim.

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, AM, BA, CE, DF, GO, MA, MG, MS, PA, PB, PE, PI, RN, RO, RR, SP, SE, TO |
| 0=Não | ES, SC |
| 0=Não Regra de Validação (RV) - implementação futura (será avisado pela UF) | MT |
| 1=Sim - 1º de outubro de 2019 | PR |
| 1=Sim CST 20, 30, 40, 70 e 90 - 1º de outubro de 2019 | RJ |
| 1=Sim | RS |

### W16-30 (modelo 65)

- Valor Limite (Teto) do total da NFC-e

| Valor informado | UF |
|---|---|
| 100 mil | AC |
| 200 mil | AL, AP, BA, DF, ES, MA, MG, MT, PA, PB, PR, PE, PI, RJ, RN, RS, RO, RR, SC, SP, SE, TO |
| Atualmente não tem limite | AM |
| (em branco) | CE, GO |
| 200 mil – Regra aplicada na NFC-e | MS |

### W16-40 (NT 2015.002) (modelo 65)

- Valor Limite (Teto) do total da NFC-e sem identificação do destinatário
- Comentário na célula B40: MG alteroru em 07/04/2022 PE alterou em 27/05/2022

| Valor informado | UF |
|---|---|
| 10 mil | AC, AL, AP, AM, BA, DF, ES, MA, MG, PA, PB, PR, PI, RJ, RN, RS, RO, RR, SC |
| (em branco) | CE, GO |
| 10 mil – Regra aplicada na NFC-e | MS |
| R$ 1.000,00 a partir de 1º/04/20 | MT |
| 5 mil Alteração válida a partir de 27/05/2022. | PE |
| 10mil | SP |
| 5 mil Alteração válida a partir de 15/01/2018 | SE |
| 10 mil Alteração válida a partir de 15/08/2019 | TO |

### W16-50, W16-60 (NT 2015.002) (modelo 65)

- Indicativo: Identificação de Nome / Endereço do destinatário na NFC-e com valor acima do Teto
- 0=não;
- 1=Obriga Nome do destinatário se valor aciima do Teto;
- 2=Obriga Nome e Endereço do destinatário se valor acima do Teto;

| Valor informado | UF |
|---|---|
| 2=Obriga | AC, AL, CE, DF, ES, MA, PA, PB, PI, RN, RS, RO, RR, SC |
| 2= Obriga | AP |
| 0=Não Obs.: valor acima de 10.000 é exigido apenas o CPF | AM |
| 0=Não | BA, RJ, SE, TO |
| (em branco) | GO |
| 1=Obriga (alterado em 08/04/19) | MG |
| 2=Obriga – W16-50 e W16-60 aplicada na NFC-e | MS |
| 2=Obriga - só exige o preenchimento do CNPJ ou CPF ou, tratando-se de estrangeiro, documento de identificação admitido na legislação civil. | MT |
| 1=Obriga | PR |
| 0=Não Alteração válida a partir de 01/07/2018. | PE |
| 2=obriga | SP |

### YA04-10, YA05-10 (NT 2015.002) (modelo 65)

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
| 1= Obriga; 2 = Obriga; 3 = Obriga | ES |
| 0= Não Obriga | MA |
| 2=Obriga | MG |
| 3=Obriga – As três regras aplicadas na NFC-e | MS |
| 0=Não Obriga | PA |
| 3=Obriga | PB, PR, PE, RN |
| Obriga a partir de 2005/2019 - YA04-10 (para modelo 65) e YA05-10 (para modelo 55/65) | RJ |
| 0=Não | RS, RO, RR, SC |
| 1 = obriga | SP |
| 1= Obriga 2= Obriga 3= Obriga Alterado em 16/11/2017 | TO |

### YA04a-20 (NT 2016.002 / NT 2015.002) (modelo 65)

- Informado o tipo de integração como pagamento não integrado com o sistema de automação da empresa (tag: tpIntegra=2) para UF que não aceita esse tipo de integração.
- Observação: 0=Não; 2=Pgto com cartão, obriga grupo "card"; 3=Obriga também dados credenciadora (CNPJ e cAut); 4=Obriga também pgto integrado (tpIntegra=1);

| Valor informado | UF |
|---|---|
| 1=Obriga grupo pag | AC |
| 3=Obriga CNPJ Credenciadora | AL, BA, PB, PE, RJ, RN |
| 0=Não | AP, AM, CE, DF, ES, GO, MA, MG, MT, PA, PR, PI, RS, RO, RR, SC, SE |
| Regras não aplicadas na NF-e/NFC-e | MS |
| Regra não implementada. | SP |
| Não obriga Incluído em 16/11/2017 | TO |

### ZD01-10 e ZD02-10 (NT 2018.005 v 1.30) (modelo não informado)

- Identificar o responsável técnico (CNPJ e demais dados para contato)

| Valor informado | UF |
|---|---|
| (em branco) | AC, AP, CE, DF, GO, MA, MT, PA, PB, PR, PI, RN, RS, RO, RR, SC, SP, SE |
| 0=Não (alterado em 23/04/2019) | AL |
| 1-Valida | AM |
| 0=Não | BA, MG, RJ |
| Não implementada OBS: será implementada em maio/19 | ES |
| Regras não aplicadas na NF-e/NFC-e | MS |
| 1=Valida | PE, TO |

### ZD07-10, 7ZD02-10, 7ZD08-10, 7ZD08-20 e 7ZD09-10 (NT 2018.005 v1.30) (modelo não informado)

- Manter cadastro do Responsável técnico (dados do RT e o CSRT)

| Valor informado | UF |
|---|---|
| 0=Não IMPLEMENTAÇÃO FUTURA | AC, AL, AP, AM, BA, CE, DF, ES, GO, MA, MG, MT, PA, PB, PR, PE, PI, RJ, RN, RS, RO, RR, SC, SP, SE, TO |
| 1=Valida – ZX02-104, ZX02-108, ZX02-120 apicadas na NFC-e. ZX02-300, ZX02-308, ZX02-320 não aplicadas na NF-e e nem na NFC-e | MS |

### ZX02-104, ZX02-300 ZX02-108, ZX02-308 ZX02-120, ZX02-320 (NT 2016.002 / NT 2015.002) (modelo 65)

- Indicativo: Validação do Hash do QR-Code na NFC-e.
- 0=Não;
- 1=Valida as informações do CSC e do Hash do QR-Code;
- Observação: Atualmente a SVRS não tem a informação do CSC fornecido pela UF para Empresa, inviabilizando esta validação.

| Valor informado | UF |
|---|---|
| 1=Valida | AC, AM, MG, MS, MT, PB, PR, PE, RS, SC |
| 1=Valida Alterado em 05/09/2016 | AL |
| 0= Não | AP |
| 1= Valida | BA |
| (em branco) | CE, GO |
| 0 = Não | DF |
| 0=Não OBS: será implementada em maio/19 | ES |
| 0=Não | MA, PA, PI, RR |
| 1=Valida A partir 01/11/2016 Alterado em 02/05/2016 | RJ |
| 1=Valida Alteração válida a partir de 18/06/2018. | RN |
| 1= Valida Alterado em 14/12/2017 | RO |
| 1 = Todas as regras estão ativas | SP |
| 1= Valida A partir de 12/06/2017 | SE |
| 1= Valida A partir de 16/04/2018 | TO |

### ZX02-20 (NT 2015.002) (modelo 65)

- Indicativo: Validação da URL no QR-Code para a NFC-e.
- 0=Não;
- 1=Valida URL informada no QR-Code;

| Valor informado | UF |
|---|---|
| 1=Valida | AC, BA, MG, MT, PB, PR, PE, RS, SC, SP, SE |
| (em branco) | AL, CE, GO |
| 0= Não | AP, DF |
| 0=Não | AM, MA, PA, RR |
| 0=Não OBS: será implementada em maio/19 | ES |
| 1=Valida – Aplicada na NFC-e | MS |
| 1=Valida A partir de 02/04/2019 Alterado em 31/10/2018 | PI |
| 1=Valida A partir de 01/11/2016 Alterado em 24/06/2016 | RJ |
| 1=Valida Alteração válida a partir de 18/06/2018. | RN |
| 1= Valida Alterado em 14/12/2017 | RO |
| 1= Valida A partir de 16/04/2018 | TO |

### ZX03-20 (NT 2016.002) (modelo 65)

- Texto com a URL de consulta por chave de acesso a ser impressa no DANFE NFC-e. URLs, por UF, utilizadas para consulta por chave de acesso acesse: nfce.encat.org/consumidor/consulte-nota/
- Observação: 0=Não; - 1=Valida URL informada.

| Valor informado | UF |
|---|---|
| 1=Valida URL - a partir de 22/04/2019 ambiente HOMOLOGAÇÃO e a partir de 20/05/2019 ambiente PRODUÇÃO | AC, ES, MA, PE, RJ, RN, RS, RO, SC, SE, TO |
| 0=Não | AL, AP, BA, CE, DF, PA, PB, SP |
| 1=Valida URL informada; | AM, MT, PR |
| (em branco) | GO, PI, RR |
| 1= Valida | MG |
| 1=Valida URL informada; - Aplicada na NFC-e | MS |

### ~~1C03-10 RV removida (NT2019.001 v1.20)~~ (modelo 55/65)

- Razão Social do emitente diverge do informado no cadastro da SEFAZ
- Observação: 0=Não; - 1=Sim.

| Valor informado | UF |
|---|---|
| (em branco) | AC, AL, AP, AM, BA, CE, DF, ES, GO, MA, MG, MS, MT, PA, PB, PR, PE, PI, RJ, RN, RS, RO, RR, SC, SP, SE, TO |
