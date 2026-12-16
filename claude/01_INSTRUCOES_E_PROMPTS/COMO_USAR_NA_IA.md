# Como usar a Legislação Tributária e a Reforma Tributária na sua inteligência artificial

Cada arquivo é uma norma inteira em Markdown, com cabeçalho YAML: título, área, palavras-chave, fonte oficial, data da conferência e, nos atos atingidos pela reforma, o dispositivo que os atingiu, a data de efeito e se o texto já traz a mudança. Isso deixa a IA achar o artigo certo, citar sem inventar e avisar quando o texto ainda não mostra a redação nova.

## 1. Claude (Projects)

1. Crie um projeto (ex.: `Tributário e Reforma IA`).
2. Em **Project Knowledge**, suba sempre `00_INSTRUCOES_E_PROMPTS/INDEX_AI.md`, a LC 214/2025, a Constituição e o CTN. Acrescente o regulamento do tributo (CBS, IBS, IR, IPI) e as leis da sua demanda.
3. Em **Custom Instructions**, cole o prompt do seu perfil em `SYSTEM_PROMPTS_TRIBUTARIOS.md`.

## 2. Google NotebookLM

Crie um caderno e adicione os arquivos `.md` (pelo Drive ou por upload). A resposta traz a nota que leva ao trecho da norma. O limite de fontes por caderno depende do plano: comece pelo roteador, a LC 214/2025, a Constituição, o CTN e as normas do tema.

## 3. ChatGPT

GPT personalizado: prompt do perfil em Instructions, normas em Knowledge. Na conversa comum, arraste o arquivo da norma e pergunte.

## 4. Cursor, VS Code e IA local

Abra a pasta como workspace e cite o arquivo com `@` (ex.: `@2025-01-16_lc-214-2025-ibs-cbs-e-imposto-seletivo.md como funciona o split payment?`).

## Boas práticas

- Peça a norma e o artigo em cada afirmação.
- Peça que a IA leia `impacto_da_reforma` e `compilacao_com_a_reforma` no cabeçalho antes de citar lei alterada pela reforma.
- Informe a data dos fatos: a reforma muda o direito aplicável ano a ano durante a transição.
- Confira a data de conferência no cabeçalho antes de usar o texto em peça ou parecer.
- Use a pasta 12 (material de apoio) para entender a orientação do fisco, nunca como fundamento.
