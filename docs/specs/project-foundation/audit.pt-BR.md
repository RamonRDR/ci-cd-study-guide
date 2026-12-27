# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Conferido localmente em 27/12/2026 no Linux:

- O validador da fundação, o validador do currículo e os testes unitários passam, só com a biblioteca padrão.
- O Stockline 0.1.0 passa nos testes. O pacote dele é idêntico em duas construções, inicia, informa a versão, registra uma movimentação e para de forma limpa.
- Todo link do mapa de sobreposição leva a um arquivo que existe na release publicada, nos três idiomas.

Repositório conferido por leitura em 27/12/2026: público, MIT, `main` em `8e09c19`. O ruleset `main protection` (30489913) está ativo e exige os quatro checks em modo estrito.

Este registro não verifica: Windows e o Codex Review. A evidência deles fica no PR.

## Sprint 2

O Sprint 1 foi encerrado em 27/12/2026: o PR 2 entrou por squash como `21e8c01`, com os quatro checks obrigatórios verdes na `main`.

Conferido localmente em 27/12/2026 no Linux, com Python 3.13:

- Os comandos locais do M00 foram executados, e as saídas mostradas vêm deles. As linhas de log do primeiro workflow vêm da execução deste repositório na `main` em `21e8c01`.
- O verificador aceita as três respostas e recusa os três inícios e os 23 defeitos plantados. O leitor de workflows dá o mesmo resultado que o PyYAML em todos os workflows do repositório.
- O actionlint 1.7.12 e o zizmor 1.33.1 não apontam nada nos workflows corretos. O actionlint acha dois dos três erros do exercício sobre conferência local, como a aula diz.

Não verificado: os workflows de exemplo não foram iniciados no GitHub, as etapas nas páginas do GitHub foram lidas na documentação e não testadas com uma conta nova, e os comandos PowerShell das aulas foram executados com o PowerShell 7 no Linux, não no Windows.

## Sprint 3

O Sprint 2 foi encerrado em 27/12/2026: o PR 3 entrou por squash como `6d8d395`, com os quatro checks obrigatórios verdes na `main`.

Conferido localmente em 27/12/2026 no Linux:

- O verificador aceita as 18 respostas e recusa os 18 inícios e os 115 defeitos plantados, 92 deles novos.
- Os workflows de exemplo das aulas rodaram com o act 0.2.99, que imita o GitHub Actions em containers, exceto onde a aula diz o contrário. As saídas mostradas vêm dessas execuções ou dos comandos locais.
- O Stockline 0.2.0 passa nos 9 testes com SQLite e nos 5 testes com PostgreSQL 17. Sem a trava, o teste de retiradas simultâneas falha na maioria das execuções, mas não em todas.
- Todo pacote de `stockline/requirements` tem versão exata e hashes.

Não verificado: nada destes módulos foi iniciado no GitHub. O act não imita grupos de concorrência, rulesets, as páginas de uma execução nem runners Windows, e não conseguiu concluir o envio de um artefato; essas partes vêm da documentação lida em dezembro de 2026. Os comandos PowerShell foram executados com o PowerShell 7 no Linux.
