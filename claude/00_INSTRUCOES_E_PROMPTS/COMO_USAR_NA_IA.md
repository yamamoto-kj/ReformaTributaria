---
titulo: "Como usar o acervo na IA"
produto: "Jurisprudência Tributária Administrativa (CARF e Receita Federal)"
versao: "2026.2.0"
gerado_em: "2026-11-28"
---

# Como usar este acervo na IA

Todos os arquivos são Markdown com cabeçalho YAML (metadados para a IA). As coleções têm até 2 MB cada, para caber no Claude Projects e no NotebookLM. Não suba tudo de uma vez: escolha pelo tema e pelo período.

## Por onde começar

1. Suba sempre `00_INSTRUCOES_E_PROMPTS/INDEX_AI.md` (o roteador) e `01_SUMULAS_CARF/sumulas-carf-consolidadas.md`.
2. Acrescente as coleções do tributo e dos anos da sua demanda (ex.: para PIS e Cofins na 3ª Seção em 2024, os arquivos `carf-2024-3a-secao-pis-pasep*` e `carf-2024-3a-secao-cofins*`).
3. Para jurisprudência da Câmara Superior, use a coleção `carf-<ano>-csrf*` ou os arquivos de `03_CSRF_ATOMIZADA/`.
4. Para a posição da Receita Federal, suba as coleções de `05_SOLUCOES_DE_CONSULTA_RFB/01_COLECOES_POR_ASSUNTO/` do assunto e dos anos.

## Claude (Projects)

Em **Project Knowledge**, suba o roteador, as súmulas e as coleções do tema. Em **Custom Instructions**, cole o prompt do seu perfil (`SYSTEM_PROMPTS.md`).

## Google NotebookLM

Crie um caderno por tema e adicione os arquivos `.md` (pelo Drive ou por upload). O número de fontes por caderno depende do plano: comece pelo roteador, as súmulas e as coleções do tributo e do período.

## ChatGPT

GPT personalizado: prompt do perfil em Instructions, coleções do tema em Knowledge. Na conversa comum, arraste o arquivo e pergunte.

## RAG, Cursor, VS Code e IA local

Use o zip `04_ATOMIZADO_COMPLETO_PARA_RAG/ementas-carf-atomizadas-2012-2026.zip`: um arquivo por acórdão (pastas `<ano>/<seção ou csrf-turma>/`), cada um com o cabeçalho completo (processo, sessão, colegiado, tributo, resultado, votação, link do PDF, fonte e licença). Descompacte numa pasta local e indexe. As soluções de consulta já estão uma por arquivo em `05_SOLUCOES_DE_CONSULTA_RFB/02_POR_ORGAO/`.

## Boas práticas

- Peça o número do acórdão, a data da sessão e o colegiado em cada afirmação.
- Peça que a IA diga quando não encontrou: ausência no acervo não prova que não exista precedente (o acervo vai até a sessão de 11/11/2026).
- Antes de usar um acórdão em peça, abra o PDF oficial pelo link e leia o voto.
- Confira a situação da súmula (vigente ou revogada) e o efeito vinculante na nota oficial.
- Separe a posição do CARF (julgamento) da posição da Receita Federal (solução de consulta): são coisas diferentes.
