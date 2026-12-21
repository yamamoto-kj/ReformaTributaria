# Instruções para o Claude neste repositório

## Verificação diária dos documentos fiscais eletrônicos (DF-e)

Uma vez por dia, na primeira interação da sessão, confira se saiu nota técnica, informe técnico, manual, schema, tabela ou norma nova (ou nova versão de uma existente) para os DF-e da pasta `Acervo/05_DOCUMENTOS_FISCAIS_ELETRONICOS/`.

1. Leia a data em `claude/ultima_verificacao_dfe.txt`. Se for a de hoje, não repita. Se o arquivo não existir, é a primeira verificação.
2. Rode `python3 claude/scripts/baixar_documentacao_dfe.py`. Ele baixa dos portais da NF-e, DF-e SVRS (CT-e, MDF-e) e NFS-e, e registra tudo em `04_PORTAIS_OFICIAIS/manifesto.tsv`.
3. Veja o que mudou com `git status` e `git diff` no `manifesto.tsv`.
4. Para cada arquivo novo:
   - converta em `.md` (use `claude/scripts/converter_pdfs_md.py`);
   - se for uma versão mais nova de um documento, mova a anterior para `Nao vigentes/` e deixe a nova em `Vigentes/`;
   - atualize as contagens e as tabelas da seção 05 do `README.md`.
5. Grave a data de hoje em `claude/ultima_verificacao_dfe.txt`.
6. Documento novo obriga a rever o código: abra uma linha por documento em `../countify-dfe/specs/revisao-da-documentacao.md` e siga o "Como revisar" de lá.
7. Diga ao usuário, em poucas linhas, o que chegou e o que mudou de versão vigente. Se não houve nada, diga isso.

Regras:
- Não faça commit nem push sem o usuário pedir.
- Se um portal estiver fora do ar ou o download falhar, avise qual e siga. Não invente documento.
- Em `04_PORTAIS_OFICIAIS/` o `.pdf` original fica ao lado do `.md`. Siga o que a pasta já faz.
