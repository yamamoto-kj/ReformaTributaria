# Como manter a cópia local atualizada

A versão em vigor está sempre no topo do `📌_ATUALIZACOES_E_CHANGELOG.md`, com a lista dos arquivos que entraram, mudaram ou saíram. Os IDs das pastas no Google Drive não mudam entre versões: cada atualização troca os arquivos dentro das mesmas pastas.

## Como conferir se o seu computador recebeu a versão

1. Abra o changelog no seu computador e veja o número da versão no topo. Compare com o mesmo arquivo aberto no navegador, em drive.google.com. Se o do computador for mais antigo, a sincronização parou.
2. Para conferir arquivo a arquivo, use o `_MANIFESTO_DA_VERSAO.txt` desta pasta: ele traz o caminho, o tamanho em bytes e o sha256 de cada arquivo da versão.

## Se a cópia local parou

- **Google Drive para computador, com atalho:** a pasta do acervo é compartilhada com você, e o app só a leva ao computador por um atalho no Meu Drive. Quando as mudanças deixam de chegar, apague o atalho, crie de novo pelo navegador (em "Compartilhados comigo", botão direito na pasta, "Organizar", "Adicionar atalho") e marque outra vez a opção de deixar disponível off-line.
- **Não use "Fazer uma cópia":** a cópia vira uma pasta sua e não recebe as atualizações.
- **Sem depender da sincronização:** na pasta `_DOWNLOAD_VERSAO_COMPLETA` fica a versão inteira em um arquivo compactado, com o número da versão no nome. Baixe, descompacte numa pasta sua e troque pela próxima quando sair versão nova. O arquivo traz os mesmos arquivos da pasta, inclusive este guia e o manifesto.
