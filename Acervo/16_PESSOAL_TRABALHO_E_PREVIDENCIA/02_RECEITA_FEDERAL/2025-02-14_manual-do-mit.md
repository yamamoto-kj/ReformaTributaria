---
titulo: "Manual do Módulo de Inclusão de Tributos (MIT) da DCTFWeb, v. 1.0"
norma: "Manual do Módulo de Inclusão de Tributos (MIT) da DCTFWeb, v. 1.0"
area: "DCTFWeb e MIT"
aplicacao_pratica: "Departamento pessoal, folha de pagamento, controle de ponto, contabilidade, advocacia trabalhista e previdenciária"
otimizado_para_ia: true
orgao: "Receita Federal do Brasil"
fonte: "https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/manuais/modulo-de-inclusao-de-tributos-mit/manual-mit-1-0-14-02.pdf"
baixado_em: "2026-12-26"
versao_texto: "v. 1.0, de 14/02/2025"
situacao: "vigente"
natureza: "orientação oficial do órgão (não é norma)"
palavras_chave:
  - dctfweb
  - mit
  - inclusao de tributos
  - debitos
  - suspensao
---

# Manual do Módulo de Inclusão de Tributos (MIT) da DCTFWeb, v. 1.0

<!-- página 1 -->



DCTFWeb Declaração de Débitos e Créditos Tributários Federais

MIT Módulo de Inclusão de Tributos

Manual de Orientação

do MIT

Janeiro de 2025


<!-- página 2 -->

Manual do MIT – janeiro/2025

1. SUMÁRIO 1. SUMÁRIO ................................................................................................... 2 2. MÓDULO DE INCLUSÃO DE TRIBUTOS – INFORMAÇÕES INICIAIS ... 3 2.1 O que deve ser informado no MIT ............................................................ 3 2.2 Acesso ao Sistema ................................................................................... 5 2.3 Filtros de Consultas .................................................................................. 7 2.4 Gerar uma Nova Apuração ....................................................................... 8 3. NOVA APURAÇÃO – DADOS INICIAIS ..................................................... 8 3.1 Qualificação da pessoa jurídica ................................................................ 9 3.2 Forma de Tributação do Lucro ................................................................ 10 3.3 Critério de Reconhecimento de Variações Monetárias ........................... 10 3.4 Regime de Apuração (PIS/PASEP – COFINS) ........................................11 3.5 Responsável pelo Preenchimento da Apuração ..................................... 12 3.6 Verificação de Pendências ...................................................................... 12 4. NOVA APURAÇÃO – DÉBITOS ............................................................... 12 4.1 Periodicidade dos Tributos ...................................................................... 14 4.2 Tributos com Atributos Adicionais ........................................................... 15 4.3 Balanço de suspensão ou redução ......................................................... 15 4.4 Débitos Divisíveis em Quotas ................................................................. 15 5. NOVA APURAÇÃO – SUSPENSÃO ........................................................ 16 6. NOVA APURAÇÃO - PENDÊNCIAS ........................................................ 18 7. NOVA APURAÇÃO - ENCERRAMENTO ................................................. 19 8. NOVA APURAÇÃO - SITUAÇÕES ESPECÍFICAS .................................. 20 8.1 Eventos Especiais................................................................................... 20 8.2 Informação de Ausência de Movimento na DCTFWeb ........................... 22 8.3 Exportação de Arquivo ............................................................................ 24 8.4 Retificação da Apuração ......................................................................... 24 9. IMPORTAÇÃO DE ARQUIVO .................................................................. 25 9.1 Retificação de Arquivo ............................................................................ 26 10. REGRAS E TABELAS DE RELACIONAMENTO ..................................... 27 10.1 Tabela de Códigos de Receita .............................................................. 27

2


<!-- página 3 -->

Manual do MIT – janeiro/2025

2. MÓDULO DE INCLUSÃO DE TRIBUTOS – INFORMAÇÕES INICIAIS O Módulo de Inclusão de Tributos – MIT, é um serviço integrado à Declaração de Débitos e Créditos Tributários Federais - DCTFWeb para recepção de débitos e créditos relativos a tributos administrados pela Receita Federal do Brasil – RFB que ainda não são transmitidos para a DCTFWeb por meio de uma escrituração fiscal específica.

O MIT pode ser preenchido diretamente no Atendimento Virtual (e-CAC) da Receita Federal, acessível pelo endereço https://www.gov.br/receitafederal/pt-br/canais_atendimento/atendimento-virtual ou por meio de importação de arquivo previamente preparado no ambiente do próprio contribuinte.

Após o encerramento do MIT, suas informações são transmitidas para a DCTFWeb para integrar, junto com os tributos escriturados no eSocial ou na EFD-Reinf, a declaração mensal de confissão de débitos do contribuinte.

O MIT foi desenvolvido no intuito de simplificar o cumprimento de obrigações acessórias, reduzindo a quantidade de declarações e uniformizando o tratamento do crédito tributário. 2.1 O que deve ser informado no MIT Devem ser informados pelo MIT, a partir do período de apuração igual a 01/2025, os seguintes tributos: I - Imposto sobre a Renda da Pessoa Jurídica - IRPJ; II - Imposto sobre a Renda Retido na Fonte - IRRF; III - Imposto sobre Produtos Industrializados - IPI; IV - Imposto sobre Operações de Crédito, Câmbio e Seguro, ou relativas a Títulos ou Valores Mobiliários - IOF; V - Contribuição Social sobre o Lucro Líquido - CSLL; VI - Contribuição para os Programas de Integração Social e de Formação do Patrimônio do Servidor Público - PIS/Pasep; VII - Contribuição para o Financiamento da Seguridade Social - Cofins; VIII - Contribuição de Intervenção no Domínio Econômico incidente sobre a importação e a comercialização de petróleo e seus derivados, gás natural e seus derivados e álcool etílico combustível - Cide-Combustíveis; IX - Contribuição de Intervenção no Domínio Econômico destinada a financiar o Programa de Estímulo à Interação Universidade-Empresa para o Apoio à

3


<!-- página 4 -->

Manual do MIT – janeiro/2025

Inovação - Cide-Remessas; X - Contribuição para o Desenvolvimento da Indústria Cinematográfica Nacional - Condecine; XI - Contribuição social incidente sobre a modalidade lotérica denominada aposta de quota fixa; XII - Contribuição para o Plano de Seguridade Social do Servidor – CPSS.

O Imposto de Renda da Pessoa Jurídica (IRPJ), a Contribuição Social sobre o Lucro Líquido (CSLL), bem como a Contribuição para o PIS/Pasep e a Cofins retidas na fonte, deverão continuar a ser escriturados na EFD-Reinf.

A Contribuição para o PIS/Pasep incidente sobre a folha de salários deve ser apurada no eSocial.

Os valores de IRRF a serem informados no MIT são apenas aqueles de que trata o art. 2º da Instrução Normativa SRF nº 137, de 23 de novembro de 1998. Os valores apurados pelo Regime de Tributação Específica do Futebol - TEF, a que está sujeita a Sociedade Anônima do Futebol SAF constituída de acordo com o disposto na Lei nº 14.193, de 6 de agosto de 2021, deverão ser informados no MIT no grupo "RET/Pagamento Unificado".

As pessoas jurídicas optantes pelo Simples Nacional que apurarem os tributos abaixo elencados, deverão incluí-los no MIT:

I - Imposto sobre Operações de Crédito, Câmbio e Seguro, ou Relativas a Títulos ou Valores Mobiliários - IOF;

II - Contribuição para o PIS/Pasep, Cofins e IPI incidentes na importação de bens e serviços;

III - Imposto de Renda, relativo aos rendimentos ou ganhos líquidos auferidos em aplicações de renda fixa ou variável;

IV - Imposto de Renda relativo aos ganhos de capital auferidos na alienação de bens do ativo permanente;

V - Contribuição de Intervenção no Domínio Econômico incidente sobre a importação e a comercialização de petróleo e seus derivados, gás natural e seus derivados e álcool etílico combustível - Cide-Combustíveis; VI - Contribuição de Intervenção no Domínio Econômico destinada a financiar o Programa de Estímulo à Interação Universidade-Empresa para o Apoio à Inovação - Cide-Remessas;

4


<!-- página 5 -->

Manual do MIT – janeiro/2025

VII - Contribuição para o Desenvolvimento da Indústria Cinematográfica Nacional - Condecine; VIII - contribuição social incidente sobre a modalidade lotérica denominada aposta de quota fixa; IX - Contribuição Provisória sobre Movimentação ou Transmissão de Valores e de Créditos e Direitos de Natureza Financeira – CPMF. 2.2 Acesso ao Sistema O MIT está hospedado no ambiente da DCTFWeb e deve ser acessado no Portal e-CAC utilizando a conta GOV.BR.

<!-- figura f6e874672fbf -->

> **[Figura, página 5, descrita em texto a partir da imagem]**
>
> Tela: Acesso ao e-CAC (Centro Virtual de Atendimento) com Gov.br
>
> "Para cadastrar um procurador, o contribuinte pode utilizar:
> - a opção "Procuração Eletrônica", disponível no Portal e-CAC (o contribuinte e seu procurador precisam ter Conta GovBr com nível de confiabilidade Prata ou Ouro);
> - a opção "Solicitação de Procuração para a Receita Federal", disponível fora do Portal e-CAC (apenas o procurador precisa ter Conta GovBr com nível de confiabilidade Prata ou Ouro).
>
> Restrições de Acesso:
> Visando maior estabilidade do sistema, foram adotadas medidas de controle de acesso ao e-CAC:
> - durante o período das 8:00 às 18:00, serão permitidos acessos realizados por aplicações robotizadas que realizem volume de acesso considerados aceitável, ou seja, 500 requisições por segundo, da mesma origem;
> - após as 18 horas, serão liberados os acessos robotizados de grande volume;
> - acessos por humanos podem ser efetuados sem restrição de horário."
>
> Quadro "ACESSO GOVBR": "O GovBR é um serviço online de identificação e autenticação digital do cidadão em único meio, para acesso aos diversos serviços públicos digitais." Botão "Entrar com gov.br"; link "Saiba mais sobre GOV.BR".

No e-CAC, o usuário deve acessar o menu &lt;Declarações e Demonstrativos &gt; em seguida &lt;Assinar e Transmitir DCTFWeb&gt;.

<!-- figura c00391efe46a -->

> **[Figura, página 5, descrita em texto a partir da imagem]**
>
> Tela inicial do e-CAC: campo "Localizar serviço", "Alterar perfil de acesso" e "Você tem uma nova mensagem". Menus: Cadastros; Certidões e Situação Fiscal; Cobrança e Fiscalização; Declarações e Demonstrativos (destacado em vermelho, com uma seta); Dívida Ativa da União; Legislação e Processo; Pagamentos e Parcelamentos; Restituição e Compensação; Senhas e Procurações; Outros.

5


<!-- página 6 -->

Manual do MIT – janeiro/2025

<!-- figura 8f6e92376bb7 -->

> **[Figura, página 6, descrita em texto a partir da imagem]**
>
> Menu "Declarações e Demonstrativos" do e-CAC:
>
> - Consulta Rendimentos Informados por Fontes Pagadoras
> - Cópia de Declaração
> - DIPJ - Declaração de Informações Econômico-Fiscais da PJ: Extrato do Processamento da DIPJ
> - SPED - Sistema Público de Escrituração Digital: Acessar EFD-Reinf
> - DCTF – Declaração de Débitos e Créditos Tributários Federais: Assinar e Transmitir DCTFWeb (destacado em vermelho, com uma seta); Extrato do Processamento – DCTF
> - DIRF – Declaração do Imposto de Renda Retido na Fonte: Extrato do Processamento da DIRF

Ao acessar a tela inicial de sua DCTFWeb, o MIT estará disponível na tela inicial no canto superior direito [botão "Módulo de Inclusão de Tributos"].

<!-- figura a3b7bb1de5f1 -->

> **[Figura, página 6, descrita em texto a partir da imagem]**
>
> Tela inicial da DCTFWeb. Filtros: Período Apuração Inicial e Final, Data Transmissão Inicial e Final, Categoria Declaração, Situação Declaração (no exemplo, "Em andamento, Ativa") e "Exibir Condições Adicionais". Botão Pesquisar. Abaixo, "Relação de Declarações". No canto superior direito, destacado em vermelho, o botão "Módulo de Inclusão de Tributos".

Importante destacar que, em caso de acesso ao MIT por procurador, este deve selecionar um único outorgante antes de clicar no botão “Módulo de Inclusão de Tributos”.

Ao acessar o MIT, a tela inicial apresenta a Relação de Apurações mais recentes do contribuinte.

<!-- figura 7db3c01377cc -->

> **[Figura, página 6, descrita em texto a partir da imagem]**
>
> Tela inicial do MIT, "Apurações". Botão "Portal DCTFWeb" no alto e o CNPJ do contribuinte. Filtros: ano (2025), Mês e Situação. Botões "Importar Apuração" e "Nova Apuração".
>
> | Período | ID da Apuração | Situação | Data de Encerramento | Evento Especial | Total Apurado | Ações |
> |---|---|---|---|---|---|---|
> | Mar/2025 | (número) | Encerrada (ícone cinza) | 13/01/2025 | Não | R$ 20.000,00 | visualizar, retificar, baixar XML |
> | Mar/2025 | (número) | Encerrada (ícone verde) | 07/02/2025 | Não | R$ 10.000,00 | visualizar, retificar, baixar XML |
> | Mar/2025 | (número) | Encerrada (ícone cinza) | 04/02/2025 | Não | R$ 63.000,00 | visualizar, retificar, baixar XML |
> | Jan/2025 | (número) | Encerrada (ícone verde) | 11/02/2025 | Não | R$ 1.565,59 | visualizar, retificar, baixar XML |

Cada apuração listada na relação é identificada com os seguintes atributos:

6


<!-- página 7 -->

Manual do MIT – janeiro/2025

<!-- figura 004a6015f0df -->

> **[Figura, página 7, descrita em texto a partir da imagem]**
>
> Cabeçalho da relação de apurações: Período, ID da Apuração, Situação, Data de Encerramento, Evento Especial, Total Apurado e Ações.

Período: Mês/ano a que se refere a apuração, no formato MMM/AAAA. Também mencionado neste manual como Período de Apuração – PA. ID da Apuração: Sequencial que identifica a apuração. É gerado pela aplicação e será exibido nos relatórios da DCTFWeb. Situação: Situação da apuração, que pode estar “Em Edição” ou “Encerrada”. Data de Encerramento: Data do encerramento da apuração. Evento Especial: Informação acerca da existência ou não de evento de reorganização ou extinção societária. Total Apurado: Valor total dos débitos incluídos na apuração. Ações: Serviços aplicáveis à apuração. São ações customizadas conforme à situação da apuração, quais sejam:

Visualizar Apuração – Visualiza a apuração selecionada. Opção disponível apenas para a apuração já encerrada;

Retificar – Inicia a retificação da apuração selecionada. O sistema abre uma cópia da apuração na situação “Em Edição”. Opção disponível para apuração encerrada;



Editar – Edita a apuração na situação “Em Edição”, permitindo a inclusão de débitos e créditos;

Excluir – Exclui a apuração “Em Edição”;

Baixar XML – Permite baixar o arquivo da apuração encerrada. 2.3 Filtros de Consultas A tela inicial permite ao usuário consultar apurações específicas mediante a inserção de dados identificadores (Ano, Mês e Situação).

7


<!-- página 8 -->

Manual do MIT – janeiro/2025

<!-- figura 08290d493d02 -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Filtros da tela "Apurações": ano (2025), Mês e Situação.

2.4 Gerar uma Nova Apuração Por fim, a tela inicial permite ao usuário a inclusão de novas apurações que podem ser feitas mediante o preenchimento das informações diretamente na aplicação ou por meio da importação de arquivo previamente preparado no ambiente do contribuinte, conforme disposto no item 9.

<!-- figura c324e4b9149b -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Botões "Importar Apuração" e "Nova Apuração".

Para iniciar o preenchimento de uma nova apuração diretamente no Portal eCac, acione o botão [Nova Apuração] na tela inicial do MIT. O sistema exibirá a tela abaixo para identificação geral da apuração.

Informe o período de apuração (mês e ano) e acione a opção “Confirmar”.

<!-- figura 0625597467e8 -->

> **[Figura, página 8, descrita em texto a partir da imagem]**
>
> Janela "Nova Apuração": Mês (Janeiro) e Ano (2025), destacados em vermelho; chave "Com Evento Especial", desligada; botões Cancelar e Confirmar (destacado em vermelho).

Iniciada uma Nova Apuração, os dados nela consignados não podem ser editados (Mês; Ano; Evento Especial). Caso os dados estejam errados, a apuração que se encontrará na situação “Em Edição” deve ser excluída para que uma nova apuração seja aberta.

3. NOVA APURAÇÃO – DADOS INICIAIS Preenchidos os dados da apuração, o sistema exibirá a tela inicial aberta na aba “DADOS INICIAIS” do menu de navegação.

8


<!-- página 9 -->

Manual do MIT – janeiro/2025

<!-- figura e3452ec81a3c -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Alto da tela "MIT - Módulo de Inclusão de Tributos", com as abas DADOS INICIAIS, DÉBITOS, SUSPENSÕES, PENDÊNCIAS e ENCERRAMENTO, a faixa com nome da empresa, CNPJ e período da apuração, e os botões Verificar Pendências, Salvar, Exportar Apuração e Sair. Uma seta aponta a aba DADOS INICIAIS. A aba SUSPENSÕES está desabilitada.

Nesta tela serão preenchidas as informações gerais da pessoa jurídica, quais sejam Qualificação da pessoa Jurídica, Forma de Tributação do Lucro, Critério de Reconhecimento das Variações Monetárias, Regime de Apuração Pis/Pasep – Cofins, além dos Dados do Responsável pelo Preenchimento da Apuração. 3.1 Qualificação da pessoa jurídica

<!-- figura 4be8f4067607 -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Campo de seleção "Qualificação da Pessoa Jurídica", com "PJ em geral".

O sistema exibe, por padrão, a qualificação da pessoa jurídica como “PJ em geral”. Se esta não for a classificação correta, o usuário deve selecionar a qualificação apropriada dentre as opções disponíveis. As opções são:

<!-- figura cad0c552bdcc -->

> **[Figura, página 9, descrita em texto a partir da imagem]**
>
> Opções do campo "Qualificação da Pessoa Jurídica":
>
> - PJ em geral
> - Agência de Fomento, Banco ou outra PJ de que trata o § 1º do art. 22 da Lei nº 8.212/1991
> - Cooperativa de Crédito
> - Sociedade Corretora de Seguros
> - Sociedade Seguradora e de Capitalização ou Entidade Aberta de Previdência Complementar com fins lucrativos
> - Entidade Fechada de Previdência Complementar ou Entidade Aberta de Previdência Complementar sem fins lucrativos
> - Sociedade Cooperativa
> - Sociedade Cooperativa de Produção Agropecuária ou de Consumo
> - Autarquia ou Fundação Pública
> - Empresa Pública, Sociedade de Economia Mista ou PJ de que trata o inc. III do art. 34 da Lei nº 10.833/2003
> - Estado, Distrito Federal, Município ou Órgão Público da Administração Direta
> - Mais de uma qualificação durante o mês

A opção “Mais de uma qualificação durante o mês” deve ser utilizada nos casos em que houve alteração da atividade da pessoa jurídica durante o mês, desde que isso implique em alteração da qualificação da pessoa jurídica a ser

9


<!-- página 10 -->

Manual do MIT – janeiro/2025

informada.

Cada qualificação da pessoa jurídica está relacionada à forma de tributação do lucro ou ao regime de apuração do PIS/PASEP e COFINS ou ainda às permissões para inclusão de débitos na apuração.. 3.2 Forma de Tributação do Lucro

<!-- figura ce3412dfeae6 -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Campo de seleção "Forma de Tributação do Lucro", com "Real Anual".

Deve ser informada a forma de tributação do lucro da pessoa jurídica. A forma de tributação padrão adotada pela aplicação é a “Real Anual”. Não se tratando desta forma de tributação, o usuário deve selecionar a informação correta dentre as opções disponíveis, quais sejam:

<!-- figura d748a34be8e7 -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Opções do campo "Forma de Tributação do Lucro":
>
> - Real Anual
> - Real Trimestral
> - Presumido
> - Arbitrado
> - Imune do IRPJ
> - Isenta do IRPJ
> - Optante pelo Simples Nacional

Cada forma de tributação do lucro está relacionada com a qualificação da pessoa jurídica ou com o regime de apuração do PIS/PASEP e COFINS e pode definir a permissão de utilização de determinados códigos de receita. Estas medidas visam reduzir a ocorrência de erros na identificação dos códigos de receitas que devem ser utilizados pela pessoa jurídica. 3.3 Critério de Reconhecimento de Variações Monetárias

<!-- figura 83ca83e66c3c -->

> **[Figura, página 10, descrita em texto a partir da imagem]**
>
> Campo de seleção "Critério de Reconhecimento das Variações Monetárias", com "Regime de Caixa".

Esta indicação é restrita aos casos em que a pessoa jurídica queira optar pelo critério de reconhecimento das variações monetárias dos direitos de crédito e das obrigações do contribuinte, em função da taxa de câmbio, segundo o

10


<!-- página 11 -->

Manual do MIT – janeiro/2025

regime de competência.

O direito de optar pelo regime de competência somente pode ser exercido no mês de janeiro ou no mês do início de atividade ou nos casos de exclusão do Simples Nacional ou nas situações de surgimento de nova PJ em razão de fusão ou cisão ou, no caso de pessoa jurídica que estava inativa, no mês em que retornar à atividade.

Adotada a opção pelo regime de competência, o direito de sua alteração para o regime de caixa, no decorrer do ano-calendário, é restrito aos casos em que ocorra elevada oscilação da taxa de câmbio.

Assim, o Critério de Reconhecimento de Variações Monetárias padrão é o Regime de Caixa. 3.4 Regime de Apuração (PIS/PASEP – COFINS)

<!-- figura 71d07854d31d -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Campo de seleção "Regime de Apuração (PIS/Pasep - Cofins)", com "Não-cumulativa".

Informar o regime de apuração do PIS/PASEP – COFINS. O regime padrão adotado é o “Não Cumulativo”. Não se tratando deste regime padrão, o usuário deve selecionar a correta dentre as opções disponíveis, quais sejam:

<!-- figura 6ea60d62122c -->

> **[Figura, página 11, descrita em texto a partir da imagem]**
>
> Opções do campo "Regime de Apuração (PIS/Pasep - Cofins)":
>
> - Cumulativa
> - Não-cumulativa
> - Cumulativa e Não-cumulativa
> - Não se aplica

A aplicação mantém uma correlação entre a forma de tributação do lucro e o regime de apuração do PIS/PASEP – COFINS, evitando erros no preenchimento em casos de situações legais pré-determinadas.

11


<!-- página 12 -->

Manual do MIT – janeiro/2025

3.5 Responsável pelo Preenchimento da Apuração

<!-- figura b8c769929827 -->

> **[Figura, página 12, descrita em texto a partir da imagem]**
>
> Quadro "Dados do responsável pelo preenchimento da apuração", com os campos CPF, Nome, DDD, Telefone, Correio Eletrônico, UF CRC (seleção) e Registro CRC.

Informar os dados do responsável pelo preenchimento, considerando: I - CPF: CPF existente na base da RFB; II - Nome: Preenchido automaticamente pelo sistema; III - DDD: Numérico com 2 posições; IV - Telefone: Numérico com 8 ou 9 posições; V - Correio Eletrônico: Alfanumérico de até 40 posições; VI - UF CRC: Selecionar a unidade da federação; VII - CRC: Alfanumérico com até 11 posições;

Apenas o número do CPF do responsável pelo preenchimento é obrigatório. 3.6 Verificação de Pendências Preenchidos os Dados Iniciais, o botão [Verificar Pendências] na parte superior direita permite a identificação de erros no preenchimento da apuração e os exibe para correção. IMPORTANTE: Esta versão não possui salvando automático. Assim, sempre que concluir uma etapa de preenchimento, utilize o botão [Salvar] para salvar os itens digitados.

4. NOVA APURAÇÃO – DÉBITOS

Na aba “DÉBITOS” serão informados os tributos apurados no PA.

<!-- figura d2606cc04025 -->

> **[Figura, página 12, descrita em texto a partir da imagem]**
>
> Alto da tela "MIT - Módulo de Inclusão de Tributos", com as abas DADOS INICIAIS, DÉBITOS, SUSPENSÕES, PENDÊNCIAS e ENCERRAMENTO, a faixa com nome da empresa, CNPJ e período da apuração, e os botões Verificar Pendências, Salvar, Exportar Apuração e Sair. Uma seta aponta a aba DÉBITOS, selecionada. A aba SUSPENSÕES está desabilitada.

12


<!-- página 13 -->

Manual do MIT – janeiro/2025

A aplicação exibe a lista de tributos que podem ser informados na apuração.

<!-- figura c89f27d5ac88 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Abas dos tributos dentro de DÉBITOS, destacadas em vermelho: IRPJ, CSLL, IRRF, IPI, IOF, PIS/PASEP, COFINS, CONTRIBUIÇÕES DIVERSAS, CPSS (desabilitada) e RET/PAGAMENTO UNIFICADO.

Basta selecionar o tributo que deseja informar e acionar o botão [Incluir débito].

<!-- figura b0fb6deccbbd -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Aba DÉBITOS com o tributo IRPJ selecionado e o botão "Incluir débito", os dois destacados em vermelho. Tabela "Débitos - Imposto sobre a Renda da Pessoa Jurídica (IRPJ)", com as colunas Código de Receita, Período de Apuração, Valor do Débito, Valor Suspenso e Saldo; sem débitos cadastrados.

A aplicação exibe a tela para seleção do código de receita. Para cada tributo a aplicação lista os códigos de receitas elegíveis para serem informados pelo contribuinte.

Para evitar a inclusão de códigos de receita indevidos, a aplicação estabelece relacionamentos com as informações preenchidas na aba “DADOS INICIAIS”, exibindo apenas os códigos que correspondem aos atributos definidos nessa seção.

<!-- figura a78b68cf5e27 -->

> **[Figura, página 13, descrita em texto a partir da imagem]**
>
> Inclusão de débito de IRPJ. Caixa "PJ levantou balanço/balancete de suspensão ou redução no mês", marcada; botão Cancelar. A lista do campo "Código de Receita/Denominação" está aberta e continua além do que a tela mostra:
>
> - 0220-01 - IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINANCEIRA - APURAÇÃO TRIMESTRAL
> - 0220-08 - IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINANCEIRA - APURAÇÃO TRIMESTRAL - SCP
> - 0220-10 - IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINANCEIRA - APURAÇÃO TRIMESTRAL - IMPOSTO DE RENDA POSTERGADO DE PERIODOS DE APURAÇÃO ANTERIORES
> - 0220-12 - IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINANCEIRA - APURAÇÃO TRIMESTRAL - DIFERENÇA APURADA PELO CANCELAMENTO DA HABILITAÇÃO NO ROTA 2030
> - 0231-01 - IRPJ - GANHOS LIQUIDOS EM OPERAÇÕES NA BOLSA - LUCRO PRESUMIDO OU ARBITRADO
> - 0507-01 - IRPJ - GANHO DE CAPITAL - ALIENAÇÃO DE ATIVOS - ME/EPP OPTANTE PELO SIMPLES NACIONAL

Deve-se selecionar o código de receita e informar o valor do débito.

O usuário pode também iniciar a digitação do nome ou do código de receita que o sistema autocompleta a seleção.

Preenchidos os dados do código de receita, o usuário deve acionar o botão [Confirmar] para que o tributo seja incluído na apuração.

13


<!-- página 14 -->

Manual do MIT – janeiro/2025

<!-- figura 892e61174b4c -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Aba DÉBITOS, tributo IRPJ, com o débito já incluído:
>
> | Código de Receita | Período de Apuração | Valor do Débito | Valor Suspenso | Saldo |
> |---|---|---|---|---|
> | 2319-01 | 01/2025 | R$ 1.000.000,00 | - | R$ 1.000.000,00 |
>
> O valor do débito pode ser editado na linha. Botões: Incluir débito, Excluir Débitos (desabilitado), Verificar Pendências, Salvar, Exportar Apuração e Sair.

O contribuinte deve fazer este procedimento para cada tributo que tenha informação a ser prestada. IMPORTANTE: Esta versão não possui salvando automático. Assim, sempre que concluir uma etapa de preenchimento, utilize o botão [Salvar] para salvar os itens digitados. 4.1 Periodicidade dos Tributos

O sistema recupera automaticamente a periodicidade do tributo no momento de seleção do código de receita. Entretanto, há casos em que a periodicidade deve ser informada pelo usuário, quais sejam: I – IRPJ ou CSLL postergado de períodos anteriores – Informar cada trimestre ou ano em que houve apuração do tributo postergado.

<!-- figura 24f9044164b1 -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Tabela "Débitos - Imposto sobre a Renda da Pessoa Jurídica (IRPJ)", com IRPJ postergado de dois trimestres:
>
> | Código de Receita | Período de Apuração | Valor do Débito | Valor Suspenso | Saldo |
> |---|---|---|---|---|
> | 0220-10 | 3º Trimestre - 2024 | R$ 20.000,00 | - | R$ 20.000,00 |
> | 0220-10 | 4º Trimestre - 2024 | R$ 15.000,00 | - | R$ 15.000,00 |

II – Tributos com periodicidade diária ou decendial – Preencher o dia ou o decêndio conforme a periodicidade de cada código de receita.

<!-- figura c0704cd154d0 -->

> **[Figura, página 14, descrita em texto a partir da imagem]**
>
> Inclusão de débito com periodicidade decendial. Código de Receita/Denominação: "1150-04 - IOF - OPERAÇÕES DE MÚTUO - TOMADOR PESSOA JURÍDICA - ART. 13 LEI 9779/1999". Periodicidade: Decendial. Decêndio: 1 (destacado em vermelho). Mês: 1. Ano: 2025. Valor do Débito: R$ 10.000,00. Botão Confirmar.

III – Registro AnoDébito – IRPJ ou CSLL – Preencher o ano ao qual se refere o débito.

Os débitos de IRPJ (2390, 2430, 2456, 7756) e de CSLL (6758, 6773, 7837) com periodicidade anual são declarados no período de apuração igual a

14


<!-- página 15 -->

Manual do MIT – janeiro/2025

março do ano seguinte. Entretanto, existindo algum evento especial nos três pri- meiros meses do ano, deve haver a apuração dos tributos na data do evento, incluindo os de periodicidade anual. 4.2 Tributos com Atributos Adicionais Há tributos ou códigos de receita que têm atributos adicionais aos débitos informados, quais sejam: I - IPI e CONTRIBUIÇÕES DIVERSAS (exceto código de receita 9197-01) – Deve ser identificado o estabelecimento a que se refere o débito (preencher com os números após a raiz do CNPJ). O sistema exibirá o município em que o estabelecimento está sediado, mediante integração com o cadastro do CNPJ. II - RET/PAGAMENTO UNIFICADO (exceto código de receita 6177-01) - Deve ser identificado o estabelecimento relativo à incorporação. Preencher com os números após a raiz do CNPJ. Caso seja um débito vinculado a outro CNPJ raiz (SCP) a aplicação permite a inserção do CNPJ completo da incorporação (14 dígitos). III - SOCIEDADES EM CONTA DE PARTICIPAÇÃO (SCP) – Os tributos IRPJ, CSLL, PIS e a COFINS têm códigos específicos e devem ser atribuídos ao CNPJ de cada SCP da qual o declarante seja o sócio ostensivo. IV - CÓDIGO DE RECEITA 4028-02 - IOF - OPERAÇÕES COM OURO - ATIVO FINANCEIRO – Deve ser identificado o município sede do estabelecimento produtor. 4.3 Balanço de suspensão ou redução Para contribuintes com a forma de tributação do lucro igual a “REAL ANUAL”, ao selecionar os tributos IRPJ ou CSLL a aplicação exibe a opção de marcação da existência de levantamento de balanço/balancete de suspensão ou redução no período de apuração.

<!-- figura e2dbf421f380 -->

> **[Figura, página 15, descrita em texto a partir da imagem]**
>
> Aba do IRPJ em DÉBITOS, com a caixa "PJ levantou balanço/balancete de suspensão ou redução no mês", marcada, e o botão "Incluir débito".

Neste caso, quando esta opção não é ativada, há a obrigatoriedade da informação de código de receita relativo ao débito decorrente da apuração das estimativas mensais desses tributos. 4.4 Débitos Divisíveis em Quotas

O contribuinte que, no mês final do período de apuração trimestral,

15


<!-- página 16 -->

Manual do MIT – janeiro/2025

informar débito de IRPJ ou de CSLL passíveis de divisão em quotas poderá manifestar o interesse em efetuar a divisão e emitir os DARF na DCTFWeb deste PA, após o encerramento do MIT.

No Manual da DCTFWeb constam as informações necessárias para a divisão em quotas e emissão dos documentos de arrecadação.

5. NOVA APURAÇÃO – SUSPENSÃO Caso o contribuinte tenha algum processo judicial ou administrativo que suspenda a exigibilidade do crédito tributário, deve informar os dados do processo para que o MIT os envie para a DCTFWeb.

<!-- figura de57a50c3655 -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Alto da tela "MIT - Módulo de Inclusão de Tributos", com as abas DADOS INICIAIS, DÉBITOS, SUSPENSÕES, PENDÊNCIAS e ENCERRAMENTO, a faixa com nome da empresa, CNPJ e período da apuração, e os botões Verificar Pendências, Salvar e Exportar Apuração. Uma seta aponta a aba SUSPENSÕES, selecionada.

Para iniciar o preenchimento da suspensão acione o botão [Incluir Suspensão]

<!-- figura f81341da0c52 -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Aba SUSPENSÕES (destacada em vermelho), com o botão "Incluir Suspensão", também destacado. Tabela com as colunas Número do Processo, Tipo, Motivo da Suspensão, Autoria da Ação, Depósito?, Valor Suspensão e Ações; sem registros. Botões: Excluir Suspensões (desabilitado), Verificar Pendências, Salvar e Exportar Apuração.

A aplicação exibe a tela da primeira etapa de preenchimento em que são exigidos os dados do processo (tipo, motivo da suspensão, número do processo, autoria, data da decisão, vara, município e existência de depósito).

<!-- figura 9c2925cd4ffe -->

> **[Figura, página 16, descrita em texto a partir da imagem]**
>
> Janela "Incluir Suspensão", ETAPA 1 de 3: "Informe os dados da suspensão". Campos:
>
> - Tipo: Judicial (marcado) ou Administrativa
> - Motivo da Suspensão (seleção)
> - Número do Processo
> - Autoria da ação: Ação do Contribuinte (marcado) ou Ação de Terceiros
> - Data da decisão
> - Vara Judicial
> - UF (seleção) e Município da Vara Judicial (seleção)
> - Com depósito (chave, desligada)
>
> Botão "Próxima Etapa", destacado em vermelho.

16


<!-- página 17 -->

Manual do MIT – janeiro/2025

Ao final do preenchimento acionar o botão [Próxima Etapa].

Na segunda etapa do preenchimento, são exibidos os códigos de receita informados na aba “DÉBITOS”. Selecione na caixa à direita os códigos que estejam com a exigibilidade suspensa e em seguida acione o botão [Próxima Etapa].

<!-- figura 97e591d8a004 -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Janela "Incluir Suspensão", ETAPA 2 de 3: "Selecione um ou mais códigos de receita para suspensão":
>
> | Marcado | Código de Receita | Período de Apuração | Informações detalhadas | Débito Apurado |
> |---|---|---|---|---|
> | Não | 2319-01 IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE FINANCEIRA - ESTIMATIVA MENSAL | 03/2024 | Mensal; CNPJ do Estabelecimento: (vazio) | R$ 100.000,00 |
> | Sim (destacado em vermelho) | 2484-01 CSLL - LUCRO REAL - ENTIDADE NÃO FINANCEIRA - ESTIMATIVA MENSAL | 03/2024 | Mensal; CNPJ do Estabelecimento: (vazio) | R$ 80.000,00 |
> | Não | 0668-03 IPI - BEBIDAS (CAPITULO 22 DA TIPI) | 03/2024 | Mensal; CNPJ do Estabelecimento: (preenchido) | R$ 200.000,00 |
>
> Botões "Anterior" e "Próxima Etapa" (destacado em vermelho).

Na última etapa, a aplicação apresenta a tela para o preenchimento do valor suspenso, o qual deve ser maior que zero e menor ou igual ao débito informado.

Após o preenchimento, para concluir a suspensão, acione o botão [Incluir Suspensão].

<!-- figura 1497ae23a4cb -->

> **[Figura, página 17, descrita em texto a partir da imagem]**
>
> Janela "Incluir Suspensão", ETAPA 3 de 3: "Informe os valores para suspensão":
>
> | Código de Receita | Período de Apuração | Débito Apurado | Valor de Suspensão |
> |---|---|---|---|
> | 2484-01 | 03/2024 | R$ 80.000,00 | R$ 8.650,00 (campo destacado em vermelho) |
>
> Cada linha tem um ícone para excluir. Botões "Anterior" e "Incluir Suspensão" (destacado em vermelho).

A inclusão da suspensão é concluída e são exibidos os dados principais informados.

17


<!-- página 18 -->

Manual do MIT – janeiro/2025

<!-- figura 847e96448e04 -->

> **[Figura, página 18, descrita em texto a partir da imagem]**
>
> Aba SUSPENSÕES depois da inclusão, com a mensagem "Nova suspensão incluída com sucesso!":
>
> | Número do Processo | Tipo | Motivo da Suspensão | Autoria da Ação | Depósito? | Valor Suspensão | Ações |
> |---|---|---|---|---|---|---|
> | (número) | Judicial | Antecipação de tutela | Próprio contribuinte | Sem depósito | R$ 8.650,00 | editar |
>
> Botões: Incluir Suspensão, Excluir Suspensões (desabilitado), Verificar Pendências, Salvar e Exportar Apuração.

As suspensões informadas no MIT são enviadas para a DCTFWeb após o encerramento da apuração e necessitam ser vinculadas na declaração, na forma prevista em seu Manual, para que surtam os efeitos necessários.

A suspensão incluída pode ser visualizada junto ao débito informado na aba “DÉBITOS”.

<!-- figura 5a6fba1a72bd -->

> **[Figura, página 18, descrita em texto a partir da imagem]**
>
> Tabela "Débitos - Imposto sobre a Renda da Pessoa Jurídica (IRPJ)", com a linha do débito aberta:
>
> | Código de Receita | Período de Apuração | Valor do Débito | Valor Suspenso | Saldo |
> |---|---|---|---|---|
> | 2362-01 | 01/2025 | R$ 20.000,00 | R$ 3.000,00 | R$ 17.000,00 |
>
> Tributo: IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINANCEIRA - ESTIMATIVA MENSAL. Periodicidade: Mensal. Suspensões:
>
> | Número do Processo | Tipo | Motivo da Suspensão | Valor Suspenso |
> |---|---|---|---|
> | (número) | Judicial | Liminar em Mandado de Segurança | R$ 3.000,00 |

6. NOVA APURAÇÃO - PENDÊNCIAS

<!-- figura 471ca3935f0c -->

> **[Figura, página 18, descrita em texto a partir da imagem]**
>
> Alto da tela do MIT, com as abas DADOS INICIAIS, DÉBITOS, SUSPENSÕES, PENDÊNCIAS e ENCERRAMENTO. Uma seta aponta a aba PENDÊNCIAS, selecionada. Botão "Exportar Apuração".

Antes do encerramento, o usuário pode acionar o botão [Verificar Pendências] na parte superior direita para identificar erros no preenchimento da apuração.

A verificação de pendências também é acionada, automaticamente, quando se seleciona o botão [Salvar].

Os erros são exibidos na aba “PENDÊNCIAS” e nas abas em que foram identificados. Corrija-os antes de avançar para o encerramento da apuração.

18


<!-- página 19 -->

Manual do MIT – janeiro/2025

<!-- figura 6116d2c42667 -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Aba PENDÊNCIAS do MIT, com a mensagem "Não existe pendência." Botões: Verificar Pendências, Salvar e Exportar Apuração.

7. NOVA APURAÇÃO - ENCERRAMENTO Informados os débitos e as suspensões (se houver), basta o contribuinte efetuar o encerramento do MIT.

<!-- figura 4e4d8a563959 -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Alto da tela "MIT - Módulo de Inclusão de Tributos", com as abas DADOS INICIAIS, DÉBITOS, SUSPENSÕES, PENDÊNCIAS e ENCERRAMENTO, a faixa com nome da empresa, CNPJ e período da apuração, e os botões Verificar Pendências, Salvar e Exportar Apuração. Uma seta aponta a aba ENCERRAMENTO, selecionada.

A aplicação exibe o resumo dos débitos informados por grupo de tributos e o total do débito apurado e dos valores suspensos informados na apuração.

<!-- figura 0cc674e48322 -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Quadro "Resumo dos Débitos Apurados":
>
> | Grupo de tributos | Valor |
> |---|---|
> | IRPJ | R$ 10.000,00 |
> | CSLL | R$ 20.000,00 |
> | IRRF | R$ 0,00 |
> | IPI | R$ 70.000,00 |
> | IOF | R$ 0,00 |
> | PIS/PASEP | R$ 0,00 |
> | COFINS | R$ 0,00 |
> | Contribuições Diversas | R$ 0,00 |
> | CPSS | R$ 0,00 |
> | RET/Pagamento Unificado | R$ 0,00 |
> | Total Apurado | R$ 100.000,00 |
> | Suspensões | R$ 39.000,00 |

Conferidos os dados informados, basta salvar a apuração [Salvar] e em seguida encerrá-la [Encerrar Apuração].

<!-- figura 81ad92096b46 -->

> **[Figura, página 19, descrita em texto a partir da imagem]**
>
> Aba ENCERRAMENTO do MIT. Quadro "Fluxo da Apuração", em etapas: 1. Iniciada em 26/12/2024; 2. Sem pendências impeditivas; 3. Encerrada (ainda não alcançada). Destacados em vermelho, os botões "Salvar" e "Encerrar Apuração". Outros botões: Verificar Pendências e Exportar Apuração.

Encerrada a apuração, o sistema gera o identificador da apuração (ID) e a envia para a DCTFWeb para compor a declaração em andamento do contribuinte.

19


<!-- página 20 -->

Manual do MIT – janeiro/2025

Para acessar a DCTFWeb mensal, basta acionar o botão [Acessar DCTFWeb].

<!-- figura 214d87d5e40f -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Quadro "Fluxo da Apuração" depois do encerramento: 1. Iniciada em 26/12/2024; 2. Sem pendências impeditivas; 3. Encerrada em 26/12/2024. Botão "Acessar DCTFWeb", destacado em vermelho.

8. NOVA APURAÇÃO - SITUAÇÕES ESPECÍFICAS 8.1 Eventos Especiais Quando houver ocorrido algum evento de reorganização ou extinção societária – Evento Especial, o usuário deve, no cadastramento da Nova Apuração, acionar a opção [Com Evento Especial].

Em seguida, selecionar o evento especial ocorrido e informar a data de sua ocorrência.

<!-- figura a0681a3d0ae5 -->

> **[Figura, página 20, descrita em texto a partir da imagem]**
>
> Janela "Nova Apuração": Mês (Janeiro), Ano (2025), chave "Com Evento Especial" ligada (destacada em vermelho), Data do Evento (01/01/2025, destacada) e Evento, com a lista aberta (destacada):
>
> - Extinção
> - Fusão
> - Cisão Total
> - Cisão Parcial
> - Incorporação (incorporada)
> - Incorporação (incorporadora)
>
> Botões Cancelar e Confirmar.

20


<!-- página 21 -->

Manual do MIT – janeiro/2025

Caso tenha ocorrido mais de um evento especial no mês, todos devem ser informados utilizando o botão [+].

<!-- figura 6112490c6a86 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Janela "Nova Apuração", Janeiro de 2025, chave "Com Evento Especial" ligada, com dois eventos:
>
> | Data do Evento | Evento |
> |---|---|
> | 10/01/2025 | Cisão Parcial |
> | 21/01/2025 | Incorporação (incorporadora) |
>
> Botões: "+" (novo evento), excluir, Cancelar e Confirmar.

Selecionado o tipo de evento especial, acione o botão [Confirmar] para criar a apuração.

<!-- figura bc8d55aa23d6 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Janela "Nova Apuração": Mês (Janeiro), Ano (2025), chave "Com Evento Especial" ligada, Data do Evento (01/01/2025), Evento (Cisão Parcial), botão "+". Botões Cancelar e Confirmar (destacado em vermelho).

Confirmada a abertura da Nova Apuração, a tela de DADOS INICIAIS é alimentada com a informação do evento especial.

<!-- figura db44359de889 -->

> **[Figura, página 21, descrita em texto a partir da imagem]**
>
> Aba DADOS INICIAIS com o quadro "Eventos Especiais", destacado em vermelho: Data 15/01/2025, Evento Cisão Parcial. Abaixo, a chave "Apuração Sem Movimento" (desligada) e os campos Qualificação da Pessoa Jurídica (PJ em geral), Forma de Tributação do Lucro (Real Anual), Critério de Reconhecimento das Variações Monetárias (Regime de Caixa) e Regime de Apuração (PIS/Pasep - Cofins) (Não-cumulativa).

Na aba DÉBITOS, a aplicação exibe os períodos correspondentes para informação dos débitos.

No caso de Cisão Parcial ou Incorporação (declaração da incorporadora) haverá informação antes e depois do evento especial.

21


<!-- página 22 -->

Manual do MIT – janeiro/2025

<!-- figura 14365122ce98 -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Aba DÉBITOS de uma apuração com evento especial. Destacadas em vermelho, as abas dos tributos (IRPJ e CSLL com um ponto vermelho) e as duas seções: "Débitos apurados até a data da Cisão Parcial (01/01/2025 - 15/01/2025)", aberta, e "Débitos apurados após a Cisão Parcial (16/01/2025 - 31/01/2025)", fechada. A seção aberta traz a tabela de débitos do IRPJ, sem débitos cadastrados, e os botões Incluir débito e Excluir Débitos (desabilitado).

O usuário deve navegar em cada um dos períodos, informando todos os débitos apurados.

<!-- figura 7bec2965b25f -->

> **[Figura, página 22, descrita em texto a partir da imagem]**
>
> Aba DÉBITOS da mesma apuração, com a segunda seção aberta, "Débitos apurados após a Cisão Parcial (16/01/2025 - 31/01/2025)". Caixa "PJ levantou balanço/balancete de suspensão ou redução no mês", marcada, e botão "Incluir débito". Tabela "Débitos - Imposto sobre a Renda da Pessoa Jurídica (IRPJ)":
>
> | Código de Receita | Período de Apuração | Valor do Débito | Valor Suspenso | Saldo |
> |---|---|---|---|---|
> | 5993-01 | 01/2025 | R$ 30.000,00 | - | R$ 30.000,00 |

Nesta primeira versão do MIT, a aba SUSPENSÃO permanecerá desabilitada para inclusão de suspensão quando houver evento especial. Caso o contribuinte tenha processos que suspendam a exigibilidade de tributos, estes devem ser informados diretamente na DCTFWeb, após o encerramento do MIT. 8.2 Informação de Ausência de Movimento na DCTFWeb Quando houver a necessidade de envio de uma DCTFWeb sem movimento, esta pode ser elaborada a partir do MIT. IMPORTANTE: Não é obrigatória a geração de MIT sem movimento. A funcionalidade visa suprir eventual necessidade de geração da DCTFWeb sem movimento.

Para gerar o MIT sem movimento, o usuário deve, após a etapa de

22


<!-- página 23 -->

Manual do MIT – janeiro/2025

identificação da apuração (mês e ano), acionar na aba “DADOS INICIAIS” a

opção [Apuração Sem Movimento].

<!-- figura c98e6bc09ef2 -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Aba DADOS INICIAIS do MIT, com a chave "Apuração Sem Movimento" ligada e destacada em vermelho. As abas DADOS INICIAIS e DÉBITOS mostram a contagem de pendências (1 e 3). Abaixo da chave, o campo Qualificação da Pessoa Jurídica (PJ em geral).

A aplicação gerará mensagem de inabilitação das abas de “DÉBITOS” e “SUSPENSÃO” para confirmação.

<!-- figura 1ce36f95902e -->

> **[Figura, página 23, descrita em texto a partir da imagem]**
>
> Mensagem "Apuração Sem Movimento": "Esta indicação desabilitará as abas "DÉBITOS" e "SUSPENSÕES", apagando eventuais informações preenchidas anteriormente. Deseja continuar?" Botões Não e Sim.

Confirme a geração da apuração sem movimento e vá para a aba “ENCERRAMENTO”. Salve e em seguida encerre a apuração.

23


<!-- página 24 -->

Manual do MIT – janeiro/2025

<!-- figura e750f52d4128 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Aba ENCERRAMENTO de uma apuração sem movimento; as abas DÉBITOS e SUSPENSÕES estão desabilitadas. "Fluxo da Apuração": 1. Iniciada em 26/12/2024; 2. Sem pendências impeditivas; 3. Encerrada (ainda não alcançada). Botão "Encerrar Apuração" e a caixa "Transmissão Imediata", desmarcada. "Resumo dos Débitos Apurados": R$ 0,00 em IRPJ, CSLL, IRRF, IPI, IOF, PIS/PASEP, COFINS, Contribuições Diversas, CPSS e RET/Pagamento Unificado; Total Apurado R$ 0,00; Suspensões R$ 0,00.

Será gerada uma apuração sem movimento que será enviada para a DCTFWeb com indicador de transmissão direta da declaração.

A DCTFWeb sem movimento originada do MIT pode ser transmitida com a conta GOV.BR (prata ou ouro) do responsável pelo CNPJ perante a RFB.

Neste caso, após acessar o portal do eCac com o CPF do responsável pelo CNPJ, deve alterar o perfil de acesso para “Responsável Legal do CNPJ perante a RFB”. 8.3 Exportação de Arquivo A opção de exportação de arquivo [Exportar Apuração] gera um arquivo no formato JSON e no mesmo leiaute do arquivo de importação.

O contribuinte pode internalizar este arquivo em seu ambiente para inserção de dados e eventual importação ou ainda para opção de arquivamento em ambiente diverso da aplicação da DCTFWeb. 8.4 Retificação da Apuração Caso o contribuinte necessite efetuar a retificação de uma apuração encerrada, basta selecioná-la na lista de apurações e acionar o botão [ícone de retificar].

<!-- figura 210fbc00e6c3 -->

> **[Figura, página 24, descrita em texto a partir da imagem]**
>
> Relação de apurações. O ícone de retificar da primeira linha está destacado em vermelho:
>
> | Período | ID da Apuração | Situação | Data de Encerramento | Evento Especial | Total Apurado | Ações |
> |---|---|---|---|---|---|---|
> | Jan/2025 | (número) | Encerrada (ícone verde) | 11/02/2025 | Não | R$ 20.000,00 | visualizar, retificar, baixar XML |
> | Jan/2025 | (número) | Encerrada (ícone cinza) | 11/02/2025 | Não | R$ 0,00 | visualizar, retificar, baixar XML |

Será gerada uma nova apuração na situação “Em Edição” que, após o

24


<!-- página 25 -->

Manual do MIT – janeiro/2025

encerramento, será enviada para a DCTFWeb em substituição à apuração anterior.

Caso já exista uma apuração na situação “Em Edição”, o usuário receberá mensagem com esta informação para que ele opte por retomar o preenchimento da apuração ou a exclua. A aplicação mantém apenas uma apuração na situação “Em Edição” em cada período de apuração.

<!-- figura a760cc74dda4 -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
>
> Mensagem "Apuração Em Edição": "Já existe uma apuração em edição para Janeiro/2025. Você deve excluí-la para iniciar, importar ou retificar uma apuração referente ao mesmo período. Deseja retomar o preenchimento da apuração em edição?" Botões Não e Sim.

Havendo mais de uma apuração encerrada para o mesmo período, a aplicação exibe a apuração mais recente em destaque das demais (cor verde do ícone).

<!-- figura 466b2c5c6b6b -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
>
> Duas apurações encerradas do mesmo período. O ícone verde da primeira está destacado em vermelho:
>
> | Período | ID da Apuração | Situação | Data de Encerramento |
> |---|---|---|---|
> | Mar/2025 | (número) | Encerrada (ícone verde) | 07/02/2025 |
> | Mar/2025 | (número) | Encerrada (ícone cinza) | 04/02/2025 |

9. IMPORTAÇÃO DE ARQUIVO Além da digitação das informações diretamente na aplicação, o contribuinte tem a opção de transmitir o MIT por meio da importação de um arquivo previamente preparado em se ambiente. O leiaute do arquivo de importação do MIT está disponível para download no endereço eletrônico https://www.gov.br/receitafederal/pt-br/assuntos/orientacao- tributaria/declaracoes-e- demonstrativos/DCTFWeb/arquivos/mit_leiaute_json_importacao.pdf.

Para a incluir uma Nova Apuração por meio da importação de arquivo previamente preparado, o contribuinte deve acessar o MIT na página inicial de sua DCTFWeb e acionar o botão [Importar Apuração].

<!-- figura fe735055bd9b -->

> **[Figura, página 25, descrita em texto a partir da imagem]**
>
> Botões "Importar Apuração" e "Nova Apuração".

25


<!-- página 26 -->

Manual do MIT – janeiro/2025

A aplicação exibirá a tela de seleção do arquivo em formato JSON previamente preenchido no ambiente do contribuinte, conforme leiaute disponível em mit_leiaute_json_importacao_retificado.pdf.

<!-- figura 0f42df2b4b81 -->

> **[Figura, página 26, descrita em texto a partir da imagem]**
>
> Janela "Importar Apuração": botão "Selecionar Arquivo JSON", link "Instruções de Importação" e botões Cancelar e Confirmar (desabilitado).

Selecionado o arquivo, acione o botão [Confirmar].

O sistema importará o arquivo e gerará uma apuração na situação “Em Edição”. É importante ressaltar que a importação bem-sucedida não finaliza o procedimento automaticamente. É necessária a intervenção do usuário para encerrar a apuração, permitindo que ela seja enviada para a DCTFWeb. O usuário também pode editar a apuração importada antes de seu encerramento.

Havendo erros no arquivo que impeçam a importação, o usuário receberá uma mensagem informando os registros e os erros identificados, os quais devem ser corrigidos para uma nova importação.

Os erros no arquivo que não impeçam a importação serão exibidos na aba “PENDÊNCIAS” para as devidas correções. 9.1 Retificação de Arquivo

Havendo uma apuração encerrada para determinado período de apuração, o envio de novo arquivo de importação será considerado um arquivo retificador. Será gerada uma nova apuração na situação “Em Edição” que, após o encerramento, será enviada para a DCTFWeb em substituição à apuração anterior.

Caso já exista uma apuração na situação “Em Edição”, o usuário receberá mensagem com esta informação para que ele opte por retomar o preenchimento da apuração ou a exclua. A aplicação mantém apenas uma apuração na situação “Em Edição”.

26


<!-- página 27 -->

Manual do MIT – janeiro/2025

10. REGRAS E TABELAS DE RELACIONAMENTO 10.1 Tabela de Códigos de Receita

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 1 |  |  | IRPJ |  |  | 0220-01 |  |  | TR |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - APURAÇÃO TRIMESTRAL |  |  |
| 2 |  |  | IRPJ |  |  | 0220-08 |  |  | TR |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - APURAÇÃO TRIMESTRAL - SCP |  |  |
| 3 |  |  | IRPJ |  |  | 0220-10 |  |  | TR |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - APURAÇAO TRIMESTRAL - IMPOSTO DE RENDA POSTER- GADO DE PERIODOS DE APURAÇAO ANTERIORES |  |  |
| 4 |  |  | IRPJ |  |  | 0220-12 |  |  | TR |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - APURAÇÃO TRIMESTRAL - DIFERENÇA APURADA PELO CANCELAMENTO DA HABILITAÇÃO NO ROTA 2030 |  |  |
| 5 |  |  | IRPJ |  |  | 0231-01 |  |  | ME |  |  | IRPJ - GANHOS LIQUIDOS EM OPERAÇOES NA BOLSA - LUCRO PRESUMIDO OU ARBITRADO |  |  |
| 6 |  |  | IRPJ |  |  | 0507-01 |  |  | ME |  |  | IRPJ - GANHO DE CAPITAL - ALIENAÇÃO DE ATIVOS - ME/EPP OPTANTE PELO SIMPLES NACIONAL |  |  |
| 7 |  |  | IRPJ |  |  | 1599-01 |  |  | TR |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE FINANCEIRA - APURAÇÃO TRIMESTRAL |  |  |
| 8 |  |  | IRPJ |  |  | 1599-10 |  |  | TR |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE FINANCEIRA - APURAÇAO TRIMESTRAL - IMPOSTO DE RENDA POSTERGADO DE PERIODOS DE APURAÇAO ANTERIORES |  |  |
| 9 |  |  | IRPJ |  |  | 2089-01 |  |  | TR |  |  | IRPJ - LUCRO PRESUMIDO |  |  |
| 10 |  |  | IRPJ |  |  | 2089-02 |  |  | TR |  |  | IRPJ - LUCRO PRESUMIDO - PJ EXCLUSIVAMENTE PRESTADORA DE SERVIÇOS - DIFERENÇA DO IMPOSTO POSTERGADO APU- RADA NO MÊS EM QUE FOR EXCEDIDO O LIMITE DE RECEITA BRUTA |  |  |
| 11 |  |  | IRPJ |  |  | 2089-08 |  |  | TR |  |  | IRPJ - LUCRO PRESUMIDO - SCP |  |  |
| 12 |  |  | IRPJ |  |  | 2089-09 |  |  | TR |  |  | IRPJ - PJ EXCLUSIVAMENTE PRESTADORA DE SERVIÇOS - DIFE- RENÇA DO IMPOSTO POSTERGADO APURADA NO MÊS EM QUE FOR EXCEDIDO O LIMITE DE RECEITA BRUTA - SCP |  |  |
| 13 |  |  | IRPJ |  |  | 2089-10 |  |  | TR |  |  | IRPJ - LUCRO PRESUMIDO - IMPOSTO DE RENDA POSTERGADO DE PERIODOS DE APURAÇAO ANTERIORES |  |  |
| 14 |  |  | IRPJ |  |  | 2089-12 |  |  | TR |  |  | IRPJ - LUCRO PRESUMIDO - DIFERENÇA APURADA PELO CAN- CELAMENTO DA HABILITAÇÃO NO ROTA 2030 |  |  |
| 15 |  |  | IRPJ |  |  | 2319-01 |  |  | ME |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE FINANCEIRA - ESTIMATIVA MENSAL |  |  |
| 16 |  |  | IRPJ |  |  | 2362-01 |  |  | ME |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - ESTIMATIVA MENSAL |  |  |
| 17 |  |  | IRPJ |  |  | 2362-02 |  |  | ME |  |  | IRPJ - PJ EXCLUSIVAMENTE PRESTADORA DE SERVIÇOS OBRI- GADA AO LUCRO REAL - ENTIDADE NÃO FINANCEIRA - DIFE- RENCA DO IMPOSTO POSTERGADO APURADA NO MÊS EM QUE FOR EXCEDIDO O LIMITE DE RB |  |  |
| 18 |  |  | IRPJ |  |  | 2362-08 |  |  | ME |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - ESTIMATIVA MENSAL - SCP |  |  |

27


<!-- página 28 -->

Manual do MIT – janeiro/2025

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 19 |  |  | IRPJ |  |  | 2362-09 |  |  | ME |  |  | IRPJ - PJ EXCL. PRESTADORA DE SERVIÇOS OBRIGADA AO LU- CRO REAL - ENTIDADE NÃO FINANCEIRA - EST. MENSAL - DIF. DO IR POSTERGADO APURADA NO MÊS EM QUE FOR EXCEDIDO O LIMITE DE RB -SCP |  |  |
| 20 |  |  | IRPJ |  |  | 2362-12 |  |  | ME |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - ESTIMATIVA MENSAL - DIFERENÇA APURADA PELO CANCELAMENTO DA HABILITAÇÃO NO ROTA 2030 |  |  |
| 21 |  |  | IRPJ |  |  | 2390-01 |  |  | AN |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE FINANCEIRA - SALDO DECORRENTE DO AJUSTE A SER PAGO EM QUOTA ÚNICA |  |  |
| 22 |  |  | IRPJ |  |  | 2390-10 |  |  | AN |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE FINANCEIRA - IMPOSTO DE RENDA POSTERGADO DE PERIODOS DE APURA- ÇAO ANTERIORES |  |  |
| 23 |  |  | IRPJ |  |  | 2430-01 |  |  | AN |  |  | IRPJ - PJ OBRIGADA LUCRO REAL - ENTIDADE NÃO FINANCEIRA - SALDO DECORRENTO DO AJUSTE A SER PAGO EM QUOTA ÚNICA |  |  |
| 24 |  |  | IRPJ |  |  | 2430-08 |  |  | AN |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - SALDO DECORRENTE DO AJUSTE A SER PAGO EM QUOTA ÚNICA - SCP |  |  |
| 25 |  |  | IRPJ |  |  | 2430-10 |  |  | AN |  |  | IRPJ - PJ OBRIGADA AO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - IMPOSTO POSTERGADO DE PERIODOS DE APURAÇAO ANTERIORES |  |  |
| 26 |  |  | IRPJ |  |  | 2456-01 |  |  | AN |  |  | IRPJ - PJ OPTANTE PELO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - SALDO DECORRENTE DO AJUSTE A SER PAGO EM QUOTA ÚNICA |  |  |
| 27 |  |  | IRPJ |  |  | 2456-08 |  |  | AN |  |  | IRPJ - PJ OPTANTE PELO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - SALDO DECORRENTE DO AJUSTE A SER PAGO EM QUOTA ÚNICA - SCP |  |  |
| 28 |  |  | IRPJ |  |  | 2456-10 |  |  | AN |  |  | IRPJ - PJ OPTANTE PELO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - IMPOSTO POSTERGADO DE PERÍODOS DE APURAÇÃO ANTERIORESDE PERIODOS DE APURAÇAO ANTERIORES |  |  |
| 29 |  |  | IRPJ |  |  | 3225-01 |  |  | ME |  |  | IRPJ - GANHOS LÍQUIDOS EM OPERAÇÕES NA BOLSA - SIMPLES NACIONAL |  |  |
| 30 |  |  | IRPJ |  |  | 3317-01 |  |  | ME |  |  | IRPJ - GANHOS LÍQUIDOS EM OPERAÇÕES NA BOLSA - LUCRO REAL |  |  |
| 31 |  |  | IRPJ |  |  | 3373-01 |  |  | TR |  |  | IRPJ - PJ OPTANTE PELO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - APURAÇÃO TRIMESTRAL |  |  |
| 32 |  |  | IRPJ |  |  | 3373-08 |  |  | TR |  |  | IRPJ - PJ OPTANTE PELO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - APURAÇÃO TRIMESTRAL - SCP |  |  |
| 33 |  |  | IRPJ |  |  | 3373-10 |  |  | TR |  |  | IRPJ - PJ OPTANTE PELO LUCRO REAL - APURAÇAO TRIMESTRAL - IMPOSTO POSTERGADO DE PERIODOS DE APURAÇAO ANTERI- ROES |  |  |
| 34 |  |  | IRPJ |  |  | 3373-12 |  |  | TR |  |  | IRPJ - PJ OPTANTE PELO LUCRO REAL - APURAÇÃO TRIMESTRAL - DIFERENÇA APURADA PELO CANCELAMENTO DA HABILITA- ÇÃO NO ROTA 2030 |  |  |
| 35 |  |  | IRPJ |  |  | 5625-01 |  |  | TR |  |  | IRPJ - LUCRO ARBITRADO |  |  |
| 36 |  |  | IRPJ |  |  | 5625-02 |  |  | TR |  |  | IRPJ - LUCRO ARBITRADO - PJ EXCLUSIVAMENTE PRESTADORAS DE SERVICOS - DIFERENCA DO IMPOSTO POSTERGADO APU- RADA NO MÊS EM QUE FOR EXCEDIDO O LIMITE DE RECEITA BRUTA |  |  |
| 37 |  |  | IRPJ |  |  | 5625-08 |  |  | TR |  |  | IRPJ - LUCRO ARBITRADO - SCP |  |  |

28


<!-- página 29 -->

Manual do MIT – janeiro/2025

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 38 |  |  | IRPJ |  |  | 5625-09 |  |  | TR |  |  | IRPJ - LUCRO ARBITRADO - PJ EXCLUSIVAMENTE PRESTADORA DE SERVIÇOS - DIFERENÇA DO IMPOSTO POSTERGADO APU- RADA NO MÊS EM QUE FOR EXCEDIDO O LIMITE DE RB - SCP |  |  |
| 39 |  |  | IRPJ |  |  | 5625-10 |  |  | TR |  |  | IRPJ - LUCRO ARBITRADO - PJ EXCLUSIVAMENTE PRESTADORA DE SERVIÇOS - IMPOSTO DE RENDA POSTERGADO DE PERIO- DOS DE APURAÇAO ANTERIORES |  |  |
| 40 |  |  | IRPJ |  |  | 5625-12 |  |  | TR |  |  | IRPJ - LUCRO ARBITRADO - DIFERENÇA APURADA PELO CANCE- LAMENTO DA HABILITAÇÃO NO ROTA 2030 |  |  |
| 41 |  |  | IRPJ |  |  | 5993-01 |  |  | ME |  |  | IRPJ - PJ OPTANTE PELO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - ESTIMATIVA MENSAL |  |  |
| 42 |  |  | IRPJ |  |  | 5993-02 |  |  | ME |  |  | IRPJ - PJ EXCL. PRESTADORA DE SERV. OPTANTE PELO LUCRO REAL - ENT. NÃO FINANCEIRA - ESTIMATIVA MENSAL - DIF. DO IMP. POSTERGADO APURADA NO MÊS EM QUE FOR EXCEDIDO O LIMITE DE RB |  |  |
| 43 |  |  | IRPJ |  |  | 5993-08 |  |  | ME |  |  | IRPJ - PJ OPTANTE PELO LUCRO REAL - ENTIDADE NÃO FINANA- CEIRA - ESTIMATIVA MENSAL - SCP |  |  |
| 44 |  |  | IRPJ |  |  | 5993-09 |  |  | ME |  |  | IRPJ - PJ EXCL. PRESTADORA DE SERVIÇOS OPTANTE PELO L. REAL - ENT. NÃO FINANCEIRA - ESTIMATIVA MENSAL - DIF. DO IMP. POSTERGADO APURADA NO MÊS EM QUE FOR EXC. O LI- MITE DE RB - SCP |  |  |
| 45 |  |  | IRPJ |  |  | 5993-12 |  |  | ME |  |  | IRPJ - PJ OPTANTE PELO LUCRO REAL - ENTIDADE NÃO FINAN- CEIRA - ESTIMATIVA MENSAL - DIFERENÇA APURADA PELO CANCELAMENTO DA HABILITAÇÃO NO ROTA 2030 |  |  |
| 46 |  |  | IRPJ |  |  | 7756-01 |  |  | TR |  |  | IRPJ - LUCRO REAL - APURAÇÃO TRIMESTRAL - TRANS NAVIOS |  |  |
| 47 |  |  | IRPJ |  |  | 7756-02 |  |  | ME |  |  | IRPJ - LUCRO REAL - APURAÇÃO ANUAL - ESTIMATIVA - TRANS NAVIOS |  |  |
| 48 |  |  | IRPJ |  |  | 7756-03 |  |  | AN |  |  | IRPJ - LUCRO REAL - AJUSTE ANUAL - TRANS NAVIOS |  |  |
| 49 |  |  | IRPJ |  |  | 7756-04 |  |  | TR |  |  | IRPJ - LUCRO PRESUMIDO - TRANS NAVIOS |  |  |
| 50 |  |  | IRPJ |  |  | 7756-05 |  |  | TR |  |  | IRPJ - LUCRO ARBITRADO - TRANS NAVIOS |  |  |
| 51 |  |  | IRPJ |  |  | 9086-01 |  |  | ME |  |  | IRPJ - GANHOS LÍQUIDOS OPERAÇÕES BOLSA INVESTIMENTOS DE PAÍS C/ TRIBUTAÇÃO FAVORECIDA |  |  |
| 52 |  |  | CSLL |  |  | 2030-01 |  |  | TR |  |  | CSLL DAS ENTIDADES FINANCEIRAS QUE APURAM O IRPJ COM BASE NO LUCRO REAL TRIMESTRAL |  |  |
| 53 |  |  | CSLL |  |  | 2030-10 |  |  | TR |  |  | CSLL - PJ QUE APURA O IRPJ COM BASE NO LUCRO REAL - ENTI- DADE FINANCEIRA - APURAÇAO TRIMESTRAL - POSTERGADA DE PERIODOS DE APURAÇAO ANTERIORES |  |  |
| 54 |  |  | CSLL |  |  | 2372-01 |  |  | TR |  |  | CSLL - LUCRO PRESUMIDO OU ARBITRADO - ENTIDADE NÃO FI- NANCEIRA |  |  |
| 55 |  |  | CSLL |  |  | 2372-03 |  |  | TR |  |  | CSLL - LUCRO ARBITRADO - ENTIDADE FINANCEIRA |  |  |
| 56 |  |  | CSLL |  |  | 2372-08 |  |  | TR |  |  | CSLL - LUCRO PRESUMIDO OU ARBITRADO - SCP |  |  |
| 57 |  |  | CSLL |  |  | 2372-10 |  |  | TR |  |  | CSLL - LUCRO PRESUMIDO OU ARBITRADO - POSTERGADA DE PERIODOS DE APURAÇAO ANTERIORES |  |  |
| 58 |  |  | CSLL |  |  | 2372-12 |  |  | TR |  |  | CSLL - LUCRO PRESUMIDO OU ARBITRADO - ENTIDADE NÃO FI- NANCEIRA - DIFERENÇA APURADA EM DECORÊNCIA DO CAN- CELAMENTO DA HABILITAÇÃO NO PROGRAMA ROTA 2030 |  |  |
| 59 |  |  | CSLL |  |  | 2469-01 |  |  | ME |  |  | CSLL DAS ENTIDADES FINANCEIRAS QUE APURAM O IRPJ COM BASE EM ESTIMATIVA MENSAL |  |  |
| 60 |  |  | CSLL |  |  | 2484-01 |  |  | ME |  |  | CSLL - LUCRO REAL - ENTIDADE NÃO FINANCEIRA - ESTIMATIVA MENSAL |  |  |
| 61 |  |  | CSLL |  |  | 2484-08 |  |  | ME |  |  | CSLL - LUCRO REAL - ENTIDADE NÃO FINANCEIRA - ESTIMATIVA MENSAL - SCP |  |  |

29


<!-- página 30 -->

Manual do MIT – janeiro/2025

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 62 |  |  | CSLL |  |  | 2484-12 |  |  | ME |  |  | CSLL - LUCRO REAL - ENTIDADE NÃO FINANCEIRA - ESTIMATIVA MENSAL - DIFERENÇA APURADA EM DECORRÊNCIA DO CAN- CELAMENTO DA HABILITAÇÃO NO PROGRAMA ROTA 2030 |  |  |
| 63 |  |  | CSLL |  |  | 6012-01 |  |  | TR |  |  | CSLL - LUCRO REAL - ENTIDADE NÃO FINANCEIRA - APURAÇÃO TRIMESTRAL |  |  |
| 64 |  |  | CSLL |  |  | 6012-08 |  |  | TR |  |  | CSLL - LUCRO REAL - ENTIDADE NÃO FINANCEIRA - APURAÇÃO TRIMESTRAL - SCP |  |  |
| 65 |  |  | CSLL |  |  | 6012-10 |  |  | TR |  |  | CSLL - LUCRO REAL - ENTIDADE NÃO FINANCEIRA - APURAÇAO TRIMESTRAL - POSTERGADA DE PERIODOS DE APURAÇAO AN- TERIORES |  |  |
| 66 |  |  | CSLL |  |  | 6012-12 |  |  | TR |  |  | CSLL - LUCRO REAL - ENTIDADE NÃO FINANCEIRA - APURAÇÃO TRIMESTRAL - DIFERENÇA APURADA EM DECORRÊNCIA DO CANCELAMENTO DA HABILITAÇÃO NO PROGRAMA ROTA 2030 |  |  |
| 67 |  |  | CSLL |  |  | 6758-01 |  |  | AN |  |  | CSLL - ENTIDADES FINANCEIRAS/DECLARACAO DE AJUSTE |  |  |
| 68 |  |  | CSLL |  |  | 6758-10 |  |  | AN |  |  | CSLL - PJ QUE APURA O IRPJ COM BASE NO LUCRO REAL - ENTI- DADE FINANCEIRA - POSTERGADA DE PERIODOS DE APURA- ÇAO ANTERIORES |  |  |
| 69 |  |  | CSLL |  |  | 6773-01 |  |  | AN |  |  | CSLL DEMAIS DECLARACAO DE AJUSTE |  |  |
| 70 |  |  | CSLL |  |  | 6773-08 |  |  | AN |  |  | CSLL - DEMAIS PJ QUE APURAM O IRPJ COM BASE EM ESTIMA- TIVA MENSAL/AJUSTE ANUAL/SCP |  |  |
| 71 |  |  | CSLL |  |  | 6773-10 |  |  | AN |  |  | CSLL - PJ QUE APURA O IRPJ COM BASE NO LUCRO REAL - DE- MAIS ENTIDADES - POSTERGADA DE PERIODOS DE APURAÇAO ANTERIORES |  |  |
| 72 |  |  | CSLL |  |  | 7837-01 |  |  | TR |  |  | CSLL - LUCRO REAL - APURAÇÃO TRIMESTRAL - TRANS NAVIOS |  |  |
| 73 |  |  | CSLL |  |  | 7837-02 |  |  | ME |  |  | CSLL - LUCRO REAL - APURAÇÃO ANUAL - ESTIMATIVA - TRANS NAVIOS |  |  |
| 74 |  |  | CSLL |  |  | 7837-03 |  |  | AN |  |  | CSLL - LUCRO REAL - AJUSTE ANUAL - TRANS NAVIOS |  |  |
| 75 |  |  | CSLL |  |  | 7837-04 |  |  | TR |  |  | CSLL - LUCRO PRESUMIDO OU ARBITRADO - TRANS NAVIOS |  |  |
| 76 |  |  | IRRF |  |  | 7769-01 |  |  | ME |  |  | IRRF - TRABALHO ASSALARIADO - TRANS NAVIOS |  |  |
| 77 |  |  | IRRF |  |  | 7769-02 |  |  | ME |  |  | IRRF - TRABALHO SEM VÍNCULO EMPREGATÍCIO - TRANS NA- VIOS |  |  |
| 78 |  |  | IRRF |  |  | 7769-03 |  |  | ME |  |  | IRRF - REMUNERAÇÃO DE SERVIÇOS PRESTADOS POR PJ - TRANS NAVIOS |  |  |
| 79 |  |  | IPI |  |  | 0668-03 |  |  | ME |  |  | IPI - BEBIDAS (CAPITULO 22 DA TIPI) |  |  |
| 80 |  |  | IPI |  |  | 0676-02 |  |  | ME |  |  | IPI - VEICULOS DAS POSIÇOES 87.03 E 87.06 DA TIPI |  |  |
| 81 |  |  | IPI |  |  | 0676-16 |  |  | ME |  |  | IPI - VEICULOS DAS POSIÇOES 87.03 E 87.06 DA TIPI - PERDA DE ISENÇÃO, SUSPENSÃO, REDUÇÃO DE ALÍQUOTAS OU NÃO- INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGI- DAS PARA O BENEFÍCIO |  |  |
| 82 |  |  | IPI |  |  | 0821-02 |  |  | ME |  |  | IPI - TRIBUTAÇÃO DE BEBIDAS FRIAS - CERVEJAS |  |  |
| 83 |  |  | IPI |  |  | 0838-02 |  |  | ME |  |  | IPI - TRIBUTAÇÃO DE BEBIDAS FRIAS - DEMAIS BEBIDAS |  |  |
| 84 |  |  | IPI |  |  | 1020-05 |  |  | ME |  |  | IPI - CIGARROS DO CÓDIGO 2402.20.00 DA TIPI |  |  |
| 85 |  |  | IPI |  |  | 1020-06 |  |  | ME |  |  | IPI - REGIME ESPECIAL DE TRIBUTAÇÃO - CIGARROS DO CÓ- DIGO 2402.20.00 DA TIPI (ART. 17, LEI 12.546/2011) |  |  |
| 86 |  |  | IPI |  |  | 1097-05 |  |  | ME |  |  | IPI - MÁQUINAS, APARELHOS E MATERIAL DE TRANSPORTE |  |  |
| 87 |  |  | IPI |  |  | 1097-16 |  |  | ME |  |  | IPI - MÁQUINAS, APARELHOS E MATERIAL DE TRANSPORTE - PERDA DE ISENÇÃO, SUSPENSÃO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDI- ÇÕES EXIGIDAS PARA O BENEFÍCIO |  |  |

30


<!-- página 31 -->

Manual do MIT – janeiro/2025

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 88 |  |  | IPI |  |  | 2401-02 |  |  | ME |  |  | IPI - BEBIDAS DO CAPÍTULO 22 DA TIPI - OPERAÇÕES INTRA-OR- ÇAMENTÁRIAS |  |  |
| 89 |  |  | IPI |  |  | 2410-03 |  |  | ME |  |  | IPI - MÁQUINAS, APARELHOS E MATERIAL DE TRANSPORTE - OPERAÇÕES INTRA-ORÇAMENTÁRIAS |  |  |
| 90 |  |  | IPI |  |  | 2410-04 |  |  | ME |  |  | IPI - DEMAIS PRODUTOS - OPERAÇÕES INTRA - ORÇAMENTÁ- RIAS |  |  |
| 91 |  |  | IPI |  |  | 5110-01 |  |  | ME |  |  | IPI - TABACO E SEUS SUCEDÂNEOS MANUFATURADOS, EXCETO CIGARROS CONTENDO TABACO |  |  |
| 92 |  |  | IPI |  |  | 5123-01 |  |  | ME |  |  | IPI - DEMAIS PRODUTOS |  |  |
| 93 |  |  | IPI |  |  | 5123-16 |  |  | ME |  |  | IPI - DEMAIS PRODUTOS - PERDA DE ISENÇÃO, SUSPENSÃO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO |  |  |
| 94 |  |  | IOF |  |  | 1150-02 |  |  | ME |  |  | IOF - OPERAÇÕES DE MÚTUO - TOMADOR PESSOA JURÍDICA - ART 13 LEI 9779/99 - APURAÇÃO DA BASE DE CÁLCULO NO ÚL- TIMO DIA DO MÊS |  |  |
| 95 |  |  | IOF |  |  | 1150-03 |  |  | DC |  |  | IOF - OPERAÇÕES DE CRÉDITO - TOMADOR PESSOA JURÍDICA |  |  |
| 96 |  |  | IOF |  |  | 1150-04 |  |  | DC |  |  | IOF - OPERAÇÕES DE MÚTUO - TOMADOR PESSOA JURÍDICA - ART. 13 LEI 9779/1999 |  |  |
| 97 |  |  | IOF |  |  | 1150-05 |  |  | ME |  |  | IOF - OPERAÇÕES DE CRÉDITO - TOMADOR PESSOA JURÍDICA - APURAÇÃO DA BASE DE CÁLCULO NO ÚLTIMO DIA DO MÊS |  |  |
| 98 |  |  | IOF |  |  | 2927-02 |  |  | ME |  |  | IOF - CONTRATO DE DERIVATIVOS |  |  |
| 99 |  |  | IOF |  |  | 2927-10 |  |  | ME |  |  | IOF - CONTRATO DE DERIVATIVOS - PERDA DE ISENÇÃO, SUS- PENSÃO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENE- FÍCIO |  |  |
| 100 |  |  | IOF |  |  | 3467-02 |  |  | DC |  |  | IOF - OPERAÇÕES DE SEGURO |  |  |
| 101 |  |  | IOF |  |  | 4028-02 |  |  | DC |  |  | IOF - OPERAÇÕES COM OURO - ATIVO FINANCEIRO |  |  |
| 102 |  |  | IOF |  |  | 4290-02 |  |  | DC |  |  | IOF - OPERAÇÕES DE CÂMBIO - ENTRADA DE MOEDA |  |  |
| 103 |  |  | IOF |  |  | 5220-02 |  |  | DC |  |  | IOF - OPERAÇÕES DE CÂMBIO - SAÍDA DE MOEDA |  |  |
| 104 |  |  | IOF |  |  | 6854-02 |  |  | DC |  |  | IOF - APLICAÇÕES FINANCEIRAS (PORT. MF 341-A/97) |  |  |
| 105 |  |  | IOF |  |  | 6895-02 |  |  | DC |  |  | IOF - FACTORING (ART. 58, LEI Nº 9.532/97) |  |  |
| 106 |  |  | IOF |  |  | 7893-02 |  |  | ME |  |  | IOF - OPERACÕES DE MÚTUO - TOMADOR PESSOA FÍSICA - ART 13 LEI 9779/99 - APURAÇÃO DA BASE DE CÁLCULO NO ÚLTIMO DIA DO MÊS |  |  |
| 107 |  |  | IOF |  |  | 7893-03 |  |  | DC |  |  | IOF - OPERAÇÕES DE CRÉDITO - TOMADOR PESSOA FÍSICA |  |  |
| 108 |  |  | IOF |  |  | 7893-04 |  |  | DC |  |  | IOF - OPERACÕES DE MÚTUO - TOMADOR PESSOA FÍSICA - ART 13 LEI 9779/99 |  |  |
| 109 |  |  | IOF |  |  | 7893-05 |  |  | ME |  |  | IOF - OPERAÇÕES DE CRÉDITO - TOMADOR PESSOA FÍSICA - APURAÇÃO DA BASE DE CÁLCULO NO ÚLTIMO DIA DO MÊS |  |  |
| 110 |  |  | PIS/PASEP |  |  | 0679-03 |  |  | ME |  |  | PIS - TRIBUTAÇÃO DE BEBIDAS FRIAS - CERVEJAS |  |  |
| 111 |  |  | PIS/PASEP |  |  | 0679-04 |  |  | ME |  |  | PIS - TRIBUTAÇÃO DE BEBIDAS FRIAS - CERVEJAS - SCP |  |  |
| 112 |  |  | PIS/PASEP |  |  | 0691-03 |  |  | ME |  |  | PIS - TRIBUTAÇÃO DE BEBIDAS FRIAS - DEMAIS BEBIDAS |  |  |
| 113 |  |  | PIS/PASEP |  |  | 0691-04 |  |  | ME |  |  | PIS - TRIBUTAÇÃO DE BEBIDAS FRIAS - DEMAIS BEBIDAS - SCP |  |  |
| 114 |  |  | PIS/PASEP |  |  | 0906-01 |  |  | ME |  |  | PIS - REGIME ESPECIAL DE APURAÇAO E PAGAMENTO - AL- COOL |  |  |
| 115 |  |  | PIS/PASEP |  |  | 0906-02 |  |  | ME |  |  | PIS - REGIME ESPECIAL DE APURAÇÃO E PAGAMENTO (RECOB) - ÁLCOOL - SCP |  |  |
| 116 |  |  | PIS/PASEP |  |  | 1921-01 |  |  | ME |  |  | PIS - VENDAS A ZFM/SUBSTITUIÇÃO TRIBUTÁRIA (ART. 64, LEI N. 11.196/2005) |  |  |

31


<!-- página 32 -->

Manual do MIT – janeiro/2025

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 117 |  |  | PIS/PASEP |  |  | 1921-02 |  |  | ME |  |  | PIS - VENDAS A ZFM/SUBSTITUIÇÃO TRIBUTÁRIA (ART. 65, LEI N. 11.196/2005) |  |  |
| 118 |  |  | PIS/PASEP |  |  | 1921-03 |  |  | ME |  |  | PIS/PASEP - SUBSTITUIÇÃO TRIBUTÁRIA NA REVENDA DE PRO- DUTOS SUJEITOS A ALÍQUOTAS DIFERENCIADAS (ART. 64 DA LEI Nº 11.196/2005)/SCP |  |  |
| 119 |  |  | PIS/PASEP |  |  | 1921-04 |  |  | ME |  |  | PIS/PASEP - SUBSTITUIÇÃO TRIBUTÁRIA NA REVENDA DE PRO- DUTOS SUJEITOS A ALÍQUOTAS DIFERENCIADAS (ART. 65 DA LEI Nº 11.196/2005)/SCP |  |  |
| 120 |  |  | PIS/PASEP |  |  | 3121-02 |  |  | DI |  |  | PIS-OPERAÇÕES INTRA-ORÇAMENTÁRIAS |  |  |
| 121 |  |  | PIS/PASEP |  |  | 3703-01 |  |  | ME |  |  | PIS/PASEP - PESSOA JURIDICA DE DIREITO PUBLICO |  |  |
| 122 |  |  | PIS/PASEP |  |  | 4574-01 |  |  | ME |  |  | PIS - ENTIDADES FINANCEIRAS EQUIPARADAS |  |  |
| 123 |  |  | PIS/PASEP |  |  | 5434-01 |  |  | DI |  |  | PIS/PASEP - IMPORTAÇÃO DE SERVIÇOS |  |  |
| 124 |  |  | PIS/PASEP |  |  | 5434-08 |  |  | DI |  |  | PIS/PASEP - IMPORTAÇÃO DE SERVIÇOS/SCP |  |  |
| 125 |  |  | PIS/PASEP |  |  | 5434-10 |  |  | DI |  |  | PIS/PASEP - IMPORTAÇAO DE SERVIÇOS - PERDA DE ISENÇÃO, SUSPENSÃO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO |  |  |
| 126 |  |  | PIS/PASEP |  |  | 5434-11 |  |  | DI |  |  | PIS/PASEP - IMPORTAÇAO DE SERVIÇOS - PERDA DE ISENÇÃO, SUSPENSAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO - SCP |  |  |
| 127 |  |  | PIS/PASEP |  |  | 6824-01 |  |  | ME |  |  | PIS - COMBUSTÍVEIS |  |  |
| 128 |  |  | PIS/PASEP |  |  | 6824-08 |  |  | ME |  |  | PIS/PASEP - COMBUSTÍVEIS/SCP |  |  |
| 129 |  |  | PIS/PASEP |  |  | 6912-01 |  |  | ME |  |  | PIS/PASEP - NÃO CUMULATIVO - LEI 10.637/2002 |  |  |
| 130 |  |  | PIS/PASEP |  |  | 6912-08 |  |  | ME |  |  | PIS/PASEP - NÃO CUMULATIVO/SCP |  |  |
| 131 |  |  | PIS/PASEP |  |  | 6912-16 |  |  | ME |  |  | PIS/PASEP - NAO CUMULATIVO - PERDA DE ISENÇÃO, SUSPEN- SAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO |  |  |
| 132 |  |  | PIS/PASEP |  |  | 6912-17 |  |  | ME |  |  | PIS/PASEP - NAO CUMULATIVO - PERDA DE ISENÇÃO, SUSPEN- SAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO - SCP |  |  |
| 133 |  |  | PIS/PASEP |  |  | 7797-01 |  |  | ME |  |  | PIS - CUMULATIVO - TRANS NAVIOS |  |  |
| 134 |  |  | PIS/PASEP |  |  | 7797-02 |  |  | ME |  |  | PIS - NÃO CUMULATIVO - TRANS NAVIOS |  |  |
| 135 |  |  | PIS/PASEP |  |  | 8109-02 |  |  | ME |  |  | PIS - FATURAMENTO - PJ EM GERAL |  |  |
| 136 |  |  | PIS/PASEP |  |  | 8109-03 |  |  | DI |  |  | PIS - FATURAMENTO - EMPRESA COMERCIAL EXPORTADORA - PRODUTOS NÃO EXPORTADOS |  |  |
| 137 |  |  | PIS/PASEP |  |  | 8109-07 |  |  | ME |  |  | PIS/PASEP - SUBSTITUIÇÃO TRIBUTÁRIA NA COMERCIALIZAÇÃO DE CIGARROS |  |  |
| 138 |  |  | PIS/PASEP |  |  | 8109-08 |  |  | ME |  |  | PIS/PASEP - FATURAMENTO - PJ EM GERAL - SCP |  |  |
| 139 |  |  | PIS/PASEP |  |  | 8109-09 |  |  | ME |  |  | PIS/PASEP - SUBSTITUIÇÃO TRIBUTÁRIA NA COMERCIALIZAÇÃO DE CIGARROS - SCP |  |  |
| 140 |  |  | PIS/PASEP |  |  | 8109-16 |  |  | ME |  |  | PIS/PASEP - FATURAMENTO - PJ EM GERAL - PERDA DE ISEN- ÇÃO, SUSPENSAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCI- DÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO |  |  |

32


<!-- página 33 -->

Manual do MIT – janeiro/2025

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 141 |  |  | PIS/PASEP |  |  | 8109-17 |  |  | ME |  |  | PIS/PASEP - FATURAMENTO - PJ EM GERAL - PERDA DE ISEN- ÇÃO, SUSPENSAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCI- DÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO - SCP |  |  |
| 142 |  |  | PIS/PASEP |  |  | 8496-01 |  |  | ME |  |  | PIS - FABRICACAO E IMPORTACAO DE VEICULOS EM SUBSTI- TUICAO TRIBUTARIA |  |  |
| 143 |  |  | PIS/PASEP |  |  | 8496-08 |  |  | ME |  |  | PIS/PASEP - SUBSTITUIÇÃO NA FABRICAÇÃO E IMPORTAÇÃO DE VEÍCULOS/SCP |  |  |
| 144 |  |  | COFINS |  |  | 0760-03 |  |  | ME |  |  | COFINS - TRIBUTAÇÃO DE BEBIDAS FRIAS - CERVEJAS |  |  |
| 145 |  |  | COFINS |  |  | 0760-04 |  |  | ME |  |  | COFINS - TRIBUTAÇÃO DE BEBIDAS FRIAS - CERVEJAS - SCP |  |  |
| 146 |  |  | COFINS |  |  | 0776-03 |  |  | ME |  |  | COFINS - TRIBUTAÇÃO DE BEBIDAS FRIAS - DEMAIS BEBIDAS |  |  |
| 147 |  |  | COFINS |  |  | 0776-04 |  |  | ME |  |  | COFINS - TRIBUTAÇÃO DE BEBIDAS FRIAS - DEMAIS BEBIDAS - SCP |  |  |
| 148 |  |  | COFINS |  |  | 0929-01 |  |  | ME |  |  | COFINS - REGIME ESPECIAL DE APURAÇAO E PAGAMENTO - AL- COOL |  |  |
| 149 |  |  | COFINS |  |  | 0929-02 |  |  | ME |  |  | COFINS - REGIME ESPECIAL DE APURAÇÃO E PAGAMENTO (RE- COB) - ÁLCOOL - SCP |  |  |
| 150 |  |  | COFINS |  |  | 1840-01 |  |  | ME |  |  | COFINS - VENDAS A ZFM/SUBSTITUIÇÃO TRIBUTÁRIA (ART. 64, LEI N. 11.196/2005) |  |  |
| 151 |  |  | COFINS |  |  | 1840-02 |  |  | ME |  |  | COFINS - VENDAS A ZFM/SUBSTITUIÇÃO TRIBUTÁRIA (ART. 65, LEI N. 11.196/2005) |  |  |
| 152 |  |  | COFINS |  |  | 1840-03 |  |  | ME |  |  | COFINS - SUBSTITUIÇÃO TRIBUTÁRIA NA REVENDA DE PRODU- TOS SUJEITOS A ALÍQUOTAS DIFERENCIADAS (ART. 64 DA LEI Nº 11.196/2005)/SCP |  |  |
| 153 |  |  | COFINS |  |  | 1840-04 |  |  | ME |  |  | COFINS - SUBSTITUIÇÃO TRIBUTÁRIA NA REVENDA DE PRODU- TOS SUJEITOS A ALÍQUOTAS DIFERENCIADAS (ART. 65 DA LEI Nº 11.196/2005)/SCP |  |  |
| 154 |  |  | COFINS |  |  | 2172-01 |  |  | ME |  |  | COFINS - FATURAMENTO/PJ EM GERAL |  |  |
| 155 |  |  | COFINS |  |  | 2172-02 |  |  | DI |  |  | COFINS - FATURAMENTO - EMPRESA COMERCIAL EXPORTA- DORA - PRODUTOS NÃO EXPORTADOS |  |  |
| 156 |  |  | COFINS |  |  | 2172-04 |  |  | ME |  |  | COFINS - SUBSTITUIÇÃO TRIBUTÁRIA NA COMERCIALIZAÇÃO DE CIGARROS |  |  |
| 157 |  |  | COFINS |  |  | 2172-08 |  |  | ME |  |  | COFINS - FATURAMENTO/PJ EM GERAL/SCP |  |  |
| 158 |  |  | COFINS |  |  | 2172-09 |  |  | ME |  |  | COFINS - SUBSTITUIÇÃO TRIBUTÁRIA NA COMERCIALIZAÇÃO DE CIGARROS/SCP |  |  |
| 159 |  |  | COFINS |  |  | 2172-16 |  |  | ME |  |  | COFINS - FATURAMENTO - PJ EM GERAL - PERDA DE ISENÇÃO, SUSPENSAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO |  |  |
| 160 |  |  | COFINS |  |  | 2172-17 |  |  | ME |  |  | COFINS - FATURAMENTO - PJ EM GERAL - PERDA DE ISENÇÃO, SUSPENSAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO-SCP |  |  |
| 161 |  |  | COFINS |  |  | 5442-01 |  |  | DI |  |  | COFINS - IMPORTAÇÃO DE SERVIÇOS |  |  |
| 162 |  |  | COFINS |  |  | 5442-08 |  |  | DI |  |  | COFINS - IMPORTAÇÃO DE SERVIÇOS/SCP |  |  |
| 163 |  |  | COFINS |  |  | 5442-10 |  |  | DI |  |  | COFINS - IMPORTAÇAO DE SERVIÇOS - PERDA DE ISEÇÃO, SUSPENSAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO |  |  |

33


<!-- página 34 -->

Manual do MIT – janeiro/2025

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 164 |  |  | COFINS |  |  | 5442-11 |  |  | DI |  |  | COFINS - IMPORTAÇAO DE SERVIÇOS - PERDA DE ISENÇÃO, SUSPENSAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO-SCP |  |  |
| 165 |  |  | COFINS |  |  | 5856-01 |  |  | ME |  |  | COFINS - NÃO CUMULATIVA |  |  |
| 166 |  |  | COFINS |  |  | 5856-08 |  |  | ME |  |  | COFINS - NÃO CUMULATIVO/SCP |  |  |
| 167 |  |  | COFINS |  |  | 5856-16 |  |  | ME |  |  | COFINS - NAO CUMULATIVA - PERDA DE ISENÇÃO, SUSPEN- SAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO |  |  |
| 168 |  |  | COFINS |  |  | 5856-17 |  |  | ME |  |  | COFINS - NAO CUMULATIVA - PERDA DE ISENÇÃO, SUSPEN- SAO, REDUÇÃO DE ALÍQUOTAS OU NÃO-INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGIDAS PARA O BENEFÍCIO - SCP |  |  |
| 169 |  |  | COFINS |  |  | 6840-01 |  |  | ME |  |  | COFINS - COMBUSTÍVEIS |  |  |
| 170 |  |  | COFINS |  |  | 6840-08 |  |  | ME |  |  | COFINS - COMBUSTÍVEIS/SCP |  |  |
| 171 |  |  | COFINS |  |  | 7784-01 |  |  | ME |  |  | COFINS - CUMULATIVA - TRANS NAVIOS |  |  |
| 172 |  |  | COFINS |  |  | 7784-02 |  |  | ME |  |  | COFINS - NÃO CUMULATIVA - TRANS NAVIOS |  |  |
| 173 |  |  | COFINS |  |  | 7987-01 |  |  | ME |  |  | COFINS - ENTIDADES FINANCEIRAS |  |  |
| 174 |  |  | COFINS |  |  | 8645-01 |  |  | ME |  |  | COFINS - FABRICACAO E IMPORTACAO DE VEICULOS EM SUBS- TITUICAO TRIBUTARIA |  |  |
| 175 |  |  | COFINS |  |  | 8645-08 |  |  | ME |  |  | COFINS - SUBSTITUIÇÃO NA FABRICAÇÃO E IMPORTAÇÃO DE VEÍCULOS/SCP |  |  |
| 176 |  |  | Cont. Diversas |  |  | 8536-02 |  |  | DC |  |  | CPMF - ACAO JUDICIAL (ARTS 45 E 46 DA MP 2.037-21/00) |  |  |
| 177 |  |  | Cont. Diversas |  |  | 8741-01 |  |  | ME |  |  | CIDE - REMESSAS AO EXTERIOR - LEI Nº 10.332/2001 |  |  |
| 178 |  |  | Cont. Diversas |  |  | 8741-11 |  |  | ME |  |  | CIDE - REMESSAS AO EXTERIOR - LEI Nº 10.332/2001 - PERDA DE ISENÇÃO, SUSPENSÃO, REDUÇÃO DE ALÍQUOTAS OU NÃO- INCIDÊNCIA POR NÃO CUMPRIMENTO DAS CONDIÇÕES EXIGI- DAS PARA O BENEFÍCIO |  |  |
| 179 |  |  | Cont. Diversas |  |  | 9013-01 |  |  | DI |  |  | CONDECINE - PGTO/CREDITO/REMESSA P/ EXTERIOR - MP 2.228-1/2001, ART.33, § 2º |  |  |
| 180 |  |  | Cont. Diversas |  |  | 9331-01 |  |  | ME |  |  | CIDE - COMBUSTÍVEIS - MERCADO INTERNO - LEI 10.336/2001, ART. 5º, INC.I - GASOLINA |  |  |
| 181 |  |  | Cont. Diversas |  |  | 9331-03 |  |  | ME |  |  | CIDE-COMBUSTÍVEIS-MERCADO INTERNO-LEI 10.336/2001,ART.10,§ 4º-PERDA DE ISENÇÃO/SUSPENSÃO/RE- DUÇÃO DE ALÍQUOTAS/NÃO INCIDÊNCIA POR DESCUMPRI- MENTO DAS COND. EXIGIDAS PARA O BENEFÍCIO |  |  |
| 182 |  |  | Cont. Diversas |  |  | 9331-04 |  |  | ME |  |  | CIDE - COMBUSTÍVEIS - MERCADO INTERNO - LEI Nº 10.336/2001, ART. 5º, INC. II - DIESEL |  |  |
| 183 |  |  | Cont. Diversas |  |  | 9331-05 |  |  | ME |  |  | CIDE - COMBUSTÍVEIS - MERCADO INTERNO - LEI Nº 10.336/2001, ART. 5º, INC. III - QAV |  |  |
| 184 |  |  | Cont. Diversas |  |  | 9331-06 |  |  | ME |  |  | CIDE - COMBUSTÍVEIS - LEI Nº 10.336/2001, ART. 5º, INC. IV - OUTROS QUEROSENES |  |  |
| 185 |  |  | Cont. Diversas |  |  | 9331-07 |  |  | ME |  |  | CIDE - COMBUSTÍVEIS - MERCADO INTERNO - LEI Nº 10.336/2001, ART. 5º, INC. V - FUEL OIL |  |  |
| 186 |  |  | Cont. Diversas |  |  | 9331-08 |  |  | ME |  |  | CIDE - COMBUSTÍVEIS - MERCADO INTERNO - LEI Nº 10.336/2001, ART. 5º, INC. VI - GLP |  |  |
| 187 |  |  | Cont. Diversas |  |  | 9331-09 |  |  | ME |  |  | CIDE - COMBUSTÍVEIS - MERCADO INTERNO - LEI Nº 10.336/2001, ART. 5º, INC. VII - ÁLCOOL |  |  |

34


<!-- página 35 -->

Manual do MIT – janeiro/2025

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 188 |  |  | Cont. Diversas |  |  | 9331-10 |  |  | ME |  |  | CIDE-COMBUSTÍVEIS-MERCADO INTERNO-LEI 10.336/2001,ART. 10,§ 1º-PERDA DE ISENÇÃO/SUSPEN- SÃO/REDUÇÃO DE ALÍQUOTAS/NÃO INCIDÊNCIA POR DES- CUMPRIMENTO DAS COND. EXIGIDAS PARA O BENEFÍCIO |  |  |
| 189 |  |  | Cont. Diversas |  |  | 9197-01 |  |  | ME |  |  | CONTRIBUIÇÃO SOBRE A RECEITA DE LOTERIA DE APOSTAS DE QUOTA FIXA |  |  |
| 190 |  |  | CPSS |  |  | 1661-01 |  |  | DC |  |  | CPSS - SERVIDOR CIVIL ATIVO |  |  |
| 191 |  |  | CPSS |  |  | 1684-03 |  |  | DC |  |  | CPSS - SERVIDOR CIVIL LICENCIADO/AFASTADO |  |  |
| 192 |  |  | CPSS |  |  | 1700-01 |  |  | DC |  |  | CPSS - SERVIDOR CIVIL INATIVO |  |  |
| 193 |  |  | CPSS |  |  | 1717-01 |  |  | DC |  |  | CPSS - PENSIONISTA CIVIL |  |  |
| 194 |  |  | CPSS |  |  | 1723-03 |  |  | DC |  |  | CPSS - SERVIDOR CIVIL ATIVO - PRECATÓRIO JUDICIAL E RE- QUISIÇAÕ DE PEQUENO VALOR |  |  |
| 195 |  |  | CPSS |  |  | 1730-03 |  |  | DC |  |  | CPSS - SERVIDOR CIVIL INATIVO - PRECATÓRIO JUDICIAL E RE- QUISIÇÃO DE PEQUENO VALOR |  |  |
| 196 |  |  | CPSS |  |  | 1752-03 |  |  | DC |  |  | CPSS - PENSIONISTA - PRECATÓRIO JUDICIAL E REQUISIÇÃO DE PEQUENO VALOR |  |  |
| 197 |  |  | CPSS |  |  | 1769-01 |  |  | DC |  |  | CPSS - PATRONAL - SERVIDOR CIVIL ATIVO - OPERAÇÃO INTRA - ORÇAMENTÁRIA |  |  |
| 198 |  |  | CPSS |  |  | 1781-02 |  |  | ME |  |  | CPSS - PATRONAL - SERVIDOR CIVIL LICENCIADO/AFASTADO - OPERAÇÃO INTRA-ORÇAMENTÁRIA |  |  |
| 199 |  |  | CPSS |  |  | 1781-04 |  |  | DC |  |  | CPSS - PATRONAL - SERVIDOR CIVIL LICENCIADO |  |  |
| 200 |  |  | CPSS |  |  | 1814-01 |  |  | DC |  |  | CPSS - PATRONAL - SERVIDOR NO EXTERIOR - OPERAÇÃO IN- TRA - ORÇAMENTÁRIA |  |  |
| 201 |  |  | CPSS |  |  | 1837-04 |  |  | ME |  |  | CPSS - PATRONAL - PRECATÓRIO JUDCIAL - OPERAÇÃO INTRA - ORÇAMENTÁRIA |  |  |
| 202 |  |  | CPSS |  |  | 5492-01 |  |  | DC |  |  | CPSS/FCDF - SERVIDOR CIVIL ATIVO |  |  |
| 203 |  |  | CPSS |  |  | 5502-01 |  |  | DC |  |  | CPSS/FCDF - SERVIDOR CIVIL INATIVO/PENSIONISTA |  |  |
| 204 |  |  | CPSS |  |  | 5519-01 |  |  | DC |  |  | CPSS/FCDF - PATRONAL |  |  |
| 205 |  |  | RET |  |  | 1068-01 |  |  | ME |  |  | RET -INCORPORAÇÃO IMOBILIÁRIA - PMCMV - PAGAMENTO UNIFICADO |  |  |
| 206 |  |  | RET |  |  | 1068-02 |  |  | ME |  |  | RET - CONTRATO DE CONSTRUÇÃO - PMCMV - PAGAMENTO UNIFICADO |  |  |
| 207 |  |  | RET |  |  | 1068-05 |  |  | ME |  |  | RET - CONSTRUÇÃO/REFORMA DE CRECHES E PRÉ-ESCOLAS - PAGAMENTO UNIFICADO |  |  |
| 208 |  |  | RET |  |  | 1068-06 |  |  | ME |  |  | RET - CONTRATO DE ALIENAÇÃO - PMCMV - PAGAMENTO UNIFI- CADO |  |  |
| 209 |  |  | RET |  |  | 1068-07 |  |  | ME |  |  | RET -INCORPORAÇÃO IMOBILIÁRIA - PMCMV - PAGAMENTO UNIFICADO - SCP |  |  |
| 210 |  |  | RET |  |  | 4095-01 |  |  | ME |  |  | RET - INCORPORAÇÃO IMOBILIÁRIA - PAGAMENTO UNIFICADO |  |  |
| 211 |  |  | RET |  |  | 4095-02 |  |  | ME |  |  | RET - INCORPORAÇÃO IMOBILIÁRIA - PAGAMENTO UNIFICADO - SCP |  |  |
| 212 |  |  | RET |  |  | 4112-01 |  |  | ME |  |  | RET/IRPJ - INCORPORAÇÃO IMOBILIÁRIA - PAGAMENTO UNIFI- CADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 213 |  |  | RET |  |  | 4112-02 |  |  | ME |  |  | RET/IRPJ - INCORPORAÇÃO IMOBILIÁRIA - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |

35


<!-- página 36 -->

Manual do MIT – janeiro/2025

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 214 |  |  | RET |  |  | 4112-03 |  |  | ME |  |  | RET/IRPJ - CONTRATO DE CONSTRUÇÃO - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 215 |  |  | RET |  |  | 4112-05 |  |  | ME |  |  | RET/IRPJ - CONSTRUÇÃO/REFORMA DE CRECHES E PRÉ-ESCO- LAS - PAGAMENTO UNIFICADO - PJ AMPARADA PELA SUSPEN- SÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 216 |  |  | RET |  |  | 4112-06 |  |  | ME |  |  | RET/IRPJ - CONTRATO DE ALIENAÇÃO - PMCMV - PAGAMENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILI- DADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 217 |  |  | RET |  |  | 4112-07 |  |  | ME |  |  | RET/IRPJ - INCORPORAÇÃO IMOBILIÁRIA - PAGAMENTO UNIFI- CADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO - SCP |  |  |
| 218 |  |  | RET |  |  | 4112-08 |  |  | ME |  |  | RET/IRPJ - INCORPORAÇÃO IMOBILIÁRIA - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO - SCP |  |  |
| 219 |  |  | RET |  |  | 4138-01 |  |  | ME |  |  | RET/PIS - INCORPORAÇÃO IMOBILIÁRIA - PAGAMENTO UNIFI- CADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 220 |  |  | RET |  |  | 4138-02 |  |  | ME |  |  | RET/PIS - INCORPORAÇÃO IMOBILIÁRIA - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 221 |  |  | RET |  |  | 4138-03 |  |  | ME |  |  | RET/PIS - CONTRATO DE CONSTRUÇÃO - PMCMV - PAGAMENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILI- DADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 222 |  |  | RET |  |  | 4138-05 |  |  | ME |  |  | RET/PIS - CONSTRUÇÃO/REFORMA DE CRECHES E PRÉ-ESCO- LAS - PAGAMENTO UNIFICADO - PJ AMPARADA PELA SUSPEN- SÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 223 |  |  | RET |  |  | 4138-06 |  |  | ME |  |  | RET/PIS - CONTRATO DE ALIENAÇÃO - PMCMV - PAGAMENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILI- DADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 224 |  |  | RET |  |  | 4138-07 |  |  | ME |  |  | RET/PIS - INCORPORAÇÃO IMOBILIÁRIA - PAGAMENTO UNIFI- CADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO - SCP |  |  |
| 225 |  |  | RET |  |  | 4138-08 |  |  | ME |  |  | RET/PIS - INCORPORAÇÃO IMOBILIÁRIA - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO - SCP |  |  |
| 226 |  |  | RET |  |  | 4153-01 |  |  | ME |  |  | RET/CSLL - INCORPORAÇÃO IMOBILIÁRIA - PAGAMENTO UNIFI- CADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 227 |  |  | RET |  |  | 4153-02 |  |  | ME |  |  | RET/CSLL - INCORPORAÇÃO IMOBILIÁRIA - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 228 |  |  | RET |  |  | 4153-03 |  |  | ME |  |  | RET/CSLL - CONTRATO DE CONSTRUÇÃO - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 229 |  |  | RET |  |  | 4153-05 |  |  | ME |  |  | RET/CSLL - CONSTRUÇÃO/REFORMA DE CRECHES E PRÉ-ES- COLAS - PAGAMENTO UNIFICADO - PJ AMPARADA PELA SUS- PENSÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 230 |  |  | RET |  |  | 4153-06 |  |  | ME |  |  | RET/CSLL - CONTRATO DE ALIENAÇÃO - PMCMV - PAGAMENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILI- DADE DO CRÉDITO TRIBUTÁRIO |  |  |

36


<!-- página 37 -->

Manual do MIT – janeiro/2025

|  | Códigos de Receita - MIT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Item |  |  | Grupo |  |  | CR |  |  | Periodicidade |  |  | Descrição |  |
| 231 |  |  | RET |  |  | 4153-07 |  |  | ME |  |  | RET/CSLL - INCORPORAÇÃO IMOBILIÁRIA - PAGAMENTO UNIFI- CADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO - SCP |  |  |
| 232 |  |  | RET |  |  | 4153-08 |  |  | ME |  |  | RET/CSLL - INCORPORAÇÃO IMOBILIÁRIA - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO - SCP |  |  |
| 233 |  |  | RET |  |  | 4166-01 |  |  | ME |  |  | RET/COFINS - INCORPORAÇÃO IMOBLIÁRIA - PAGAMENTO UNI- FICADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 234 |  |  | RET |  |  | 4166-02 |  |  | ME |  |  | RET/COFINS - INCORPORAÇÃO IMOBLIÁRIA - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 235 |  |  | RET |  |  | 4166-03 |  |  | ME |  |  | RET/COFINS - CONTRATO DE CONSTRUÇÃO - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 236 |  |  | RET |  |  | 4166-05 |  |  | ME |  |  | RET/COFINS - CONSTRUÇÃO/REFORMA DE CRECHES E PRÉ- ESCOLAS - PAGAMENTO UNIFICADO - PJ AMPARADA PELA SUS- PENSÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 237 |  |  | RET |  |  | 4166-06 |  |  | ME |  |  | RET/COFINS - CONTRATO DE ALIENAÇÃO - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO |  |  |
| 238 |  |  | RET |  |  | 4166-07 |  |  | ME |  |  | RET/COFINS - INCORPORAÇÃO IMOBLIÁRIA - PAGAMENTO UNI- FICADO - PJ AMPARADA PELA SUSPENSÃO DA EXIGIBILIDADE DO CRÉDITO TRIBUTÁRIO - SCP |  |  |
| 239 |  |  | RET |  |  | 4166-08 |  |  | ME |  |  | RET/COFINS - INCORPORAÇÃO IMOBLIÁRIA - PMCMV - PAGA- MENTO UNIFICADO - PJ AMPARADA PELA SUSPENSÃO DA EXI- GIBILIDADE DO CRÉDITO TRIBUTÁRIO - SCP |  |  |
| 240 |  |  | RET |  |  | 6177-01 |  |  | ME |  |  | PAGAMENTO UNIFICADO - REGIME DE TRIBUTAÇÃO ESPECÍ- FICA DO FUTEBOL (TEF) |  |  |

37
