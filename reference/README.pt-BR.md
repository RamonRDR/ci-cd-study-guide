# Referência de CI/CD

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

- [Gatilhos de workflow](workflow-triggers/README.pt-BR.md): Eventos que iniciam um workflow e os filtros que limitam esses eventos.
- [Chaves de workflow e job](workflow-and-job-keys/README.pt-BR.md): Chaves no nível do workflow e do job, do nome de um check até a máquina que o executa.
- [Chaves de step](step-keys/README.pt-BR.md): Chaves de uma etapa: o que ela executa, onde, com quais valores e quando.
- [Contextos](contexts/README.pt-BR.md): Grupos de valores que o GitHub Actions conhece sobre a execução e que você lê com `${{ }}`.
- [Expressões e funções](expressions-and-functions/README.pt-BR.md): Como comparar valores e as funções que decidem se uma etapa ou um job roda.
- [Arquivos de ambiente e comandos](environment-files-and-commands/README.pt-BR.md): Arquivos, variáveis e linhas especiais que uma etapa usa para falar com o GitHub.
- [Permissões](permissions/README.pt-BR.md): O que o token de um job pode fazer. Comece com `contents: read` e adicione um escopo no único job que o usa.
- [Actions comuns](common-actions/README.pt-BR.md): As actions que este guia usa, cada uma com o commit, as principais entradas e o limite.
- [Artefatos, cache e pacotes](artifacts-cache-and-packages/README.pt-BR.md): Como guardar arquivos, provar que não mudaram e publicar e encontrar uma imagem.
- [Ambientes e deploys](environments-and-deployments/README.pt-BR.md): O ambiente de um job e as regras que decidem quem e o que chega até ele.
- [Actions na linha de comando](actions-command-line/README.pt-BR.md): Comandos do `gh`, a linha de comando do GitHub, para iniciar, ler e publicar do seu terminal ou de um job.
- [Erros comuns](common-errors/README.pt-BR.md): Mensagens que você vai encontrar, o que as causa e o que escrever no lugar.

[Guia](../docs/localized/README.pt-BR.md)
