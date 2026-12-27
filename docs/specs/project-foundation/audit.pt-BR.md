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

## Sprint 4

O Sprint 3 foi encerrado em 27/12/2026: o PR 4 entrou por squash como `b48ebf3`, com os quatro checks obrigatórios verdes na `main`.

Conferido localmente em 27/12/2026 no Linux:

- O verificador aceita as 32 respostas e recusa os 32 inícios e os 190 defeitos plantados, 75 deles novos.
- O pacote do Stockline tem o mesmo checksum com Python 3.12 e 3.13. A imagem foi construída, ficou saudável, respondeu de fora e foi removida.
- Os workflows das aulas rodaram com o act 0.2.99, exceto onde a aula diz o contrário. O envio e o download de artefatos foram trocados por cópias, o registry do GitHub por um local com login, o `gh` por um pequeno script que imita as releases dele, e o serviço de identidade por um servidor local.
- O changelog diz que um arquivo SQLite da 0.1.0 funciona com a 0.2.0. Isso foi testado com as duas versões.

Não verificado: nada destes módulos foi iniciado no GitHub. Forks, Dependabot, a extensão do lockfile, a assinatura e a verificação dela, a publicação no `ghcr.io`, uma release real, as releases imutáveis, os rulesets de tags e os grupos de concorrência vêm da documentação e do código-fonte lidos em dezembro de 2026. Os comandos PowerShell foram executados com o PowerShell 7 no Linux.

## Sprint 5

O Sprint 4 foi encerrado em 27/12/2026: o PR 5 entrou por squash como `9190f8a`, com os quatro checks obrigatórios verdes na `main`.

Conferido localmente em 27/12/2026 no Linux:

- O verificador aceita as 40 respostas e recusa os 40 inícios e os 241 defeitos plantados, 51 deles novos.
- O `scripts/deployment_smoke.py` fez o deploy do Stockline com o Compose, fez o deploy de uma versão saudável e inútil, recusou essa versão com a verificação, voltou atrás e encontrou os dados de antes.
- Os workflows das aulas rodaram com o act 0.2.99, exceto onde a aula diz o contrário. O registry do GitHub foi trocado por um local, e a transferência de artefatos, por cópias.
- Os 100 registros da referência têm o mesmo código nos três idiomas. Os exemplos YAML deles foram aceitos pelo actionlint, dentro de workflows completos.

Não verificado: nada destes módulos foi iniciado no GitHub. Ambientes, aprovações, a página Deployments, novas execuções, grupos de concorrência, permissões, cobrança e agendamentos vêm da documentação lida em dezembro de 2026. A forma nova `$/` para actions e workflows locais é explicada e não é usada, porque o actionlint 1.7.12 e o act 0.2.99 a recusam. Os comandos do `gh` na referência foram comparados com o manual dele.

## Sprint 6

O Sprint 5 foi encerrado em 27/12/2026: o PR 6 entrou por squash como `ec677c2`, com os quatro checks obrigatórios verdes na `main`.

Conferido localmente em 27/12/2026 no Linux:

- O verificador aceita as 60 respostas e recusa os 60 inícios e os 386 defeitos plantados. Os projetos têm 75 deles e os desafios, 70.
- As respostas de 13 quizzes foram provadas com comandos, e o CI repete isso nos dois sistemas. As outras foram revisadas por leitura, com a documentação ou com uma execução no act.
- As saídas mostradas nos projetos vêm de execuções dos inícios e das soluções com o act 0.2.99. Cada solução diz o que foi adaptado: cópias no lugar dos artefatos, um registry local e um programa no lugar do `gh`.
- Os casos das entrevistas são fictícios. Os logs vêm de execuções reais e foram encurtados; os tempos da entrevista Mid-level são inventados, e o texto diz isso.

Não verificado: nenhum destes workflows foi iniciado no GitHub. Ambientes, aprovações, a ordem de uma matriz, permissões, o registry, o `runner.temp` no Windows e o Dependabot vêm da documentação lida em dezembro de 2026. Duas versões do Python e o Windows do projeto da matriz não foram vistos verdes. O verificador do projeto da imagem não percebe dois defeitos, e o enunciado diz isso. Nenhuma outra pessoa fez os projetos do início ao fim, e nenhuma pessoa externa revisou as respostas-modelo.

## Sprint 7

O Sprint 6 foi encerrado em 27/12/2026: o PR 7 entrou por squash como `ef3e44f`, com os quatro checks obrigatórios verdes na `main`.

Conferido localmente em 27/12/2026 no Linux:

- Lidos em português: as aulas e respostas do M00 ao M08 e a referência. Os exemplos de código mais longos foram cortados nesta leitura, porque os verificadores e as execuções dos sprints anteriores os cobrem. Lidos em inglês durante o Sprint 6 e terminados agora: os projetos, quizzes, desafios, perguntas e entrevistas simuladas. Lidos por amostra: cinco aulas, um projeto, um quiz e a maior parte dos desafios em espanhol, e cinco aulas em inglês.
- Uma comparação das 142 páginas que existem em três idiomas encontrou o mesmo código, os mesmos títulos, listas e tabelas. As 16 diferenças que restam são nomes de exemplo traduzidos, páginas oficiais em outro idioma e uma palavra marcada como código. Todas foram revisadas.
- Corrigido: quatro exercícios que colocam texto de fora ou um token em um comando não eram chamados de vulneráveis no arquivo, e cinco páginas não diziam isso ao lado do exercício. Agora um teste exige as duas marcas. As páginas em português e espanhol usam uma só palavra, "output", para os valores de etapas e jobs.
- Os 69 links para outros guias de estudo apontam para arquivos que existem na tag publicada de cada guia.
- O consumidor de referência aceita os arquivos congelados desta versão e recusa cada caso inválido dos testes. Ele lê o conteúdo e nunca o executa.

Não verificado: os links externos de documentação foram lidos nos sprints anteriores e não foram abertos de novo. Nenhum site usa o conteúdo ainda, então ninguém o viu lá. Nenhuma pessoa seguiu o guia do início ao fim, e podem restar erros nas páginas em espanhol e inglês que não foram relidas. O ensaio no GitHub, com ambientes, aprovação e rollback, está planejado para o Sprint 9.

## Sprint 8

O Sprint 7 foi encerrado em 27/12/2026: o PR 8 entrou por squash como `0a7aa00`, com os quatro checks obrigatórios verdes na `main`.

Conferido localmente em 27/12/2026 no Linux:

- O mantenedor escolheu o símbolo A, um laço contínuo com uma seta, e o cobre `#C26A2D` em uma prancha com quatro símbolos e três cores.
- O cobre tem contraste de 4,87:1 com o fundo azul-marinho e de 3,55:1 com o claro, então serve para formas, não para texto pequeno. Em 24 pixels, a seta, o livro e o símbolo de código perdem detalhe.
- Os 27 badges compartilhados são iguais, byte a byte, aos do Learning Hub no commit registrado na proveniência.
- O README foi visto em uma simulação do GitHub, em larguras de computador e celular, claro e escuro. Os badges técnicos eram aproximações, porque o site deles não estava acessível dali.
- Os números dos badges técnicos vêm dos logs da execução na `main` que o README indica: 98 testes do repositório, 60 exercícios, 13 quizzes provados e 17 conferências do pipeline, das quais seis são do pacote, seis da imagem e cinco do deploy.
- O README não tem link para o guia de Docker, porque a versão 1.0.0 dele ainda não foi publicada.

Este registro não verifica: o README no próprio GitHub, como cada site mostra a imagem de prévia, que o mantenedor envia nas configurações do GitHub, e o Windows e o Codex Review, que pertencem ao PR.

## Sprint 9

O Sprint 8 foi encerrado em 27/12/2026: o mantenedor aprovou a arte e o README, e o PR 9 entrou por squash como `7f51d62`, com os quatro checks obrigatórios verdes na `main`.

Conferido em 27/12/2026:

- O README agora usa os números dessa execução na `main`: 109 testes do repositório, 60 exercícios, 13 quizzes provados e 17 conferências do pipeline.
- Os números das notas da versão são comparados com o currículo e as avaliações, e um teste prova que um número errado é encontrado.
- A descrição, o site, a licença MIT e os 20 tópicos do repositório correspondem ao conteúdo e não precisam mudar.
- Este sprint muda só a apresentação, as notas, os registros e as verificações deles. Os caminhos congelados são iguais aos de `7f51d62`.

Este registro faz parte da versão, então foi escrito antes da tag. A tag, a release e a imagem de prévia são conferidas depois da publicação, fora deste arquivo.
