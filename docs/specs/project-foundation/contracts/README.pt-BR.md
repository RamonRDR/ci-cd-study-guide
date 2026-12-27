# Contratos preliminares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Versão 0.1.0. Nenhuma integração está ativa.

## Manifesto do currículo

O [manifesto](../../../../curriculum/manifest.json) é o inventário planejado, conferido com o seu [schema](../../../../schemas/curriculum-manifest.schema.json).

- Os IDs das entradas seguem `mNN.semantic-slug` e não mudam com títulos ou traduções.
- A ordem é a de navegação. Os pré-requisitos só apontam para módulos e entradas anteriores, então ciclos são impossíveis.
- Títulos e objetivos existem em `en`, `pt-BR` e `es`, com o mesmo número de objetivos.
- Um caminho planejado ainda não pode existir. Uma entrada publicada precisa dos três arquivos, e uma aula publicada também precisa da estrutura fixa de seções.

## Referência

Doze categorias, com 100 registros no total. O número de registros de cada categoria é o `targetEntries` do manifesto. Cada categoria é um arquivo em [`reference`](../../../../reference/README.pt-BR.md), e cada registro tem um título único e estes campos, nesta ordem: o que faz, sintaxe, exemplo, cuidado e links para a aula e para a documentação oficial. O código é igual nos três idiomas. [`tests/test_reference.py`](../../../../tests/test_reference.py) prova este contrato.

## Stockline

O [Stockline](../../../../stockline/app/server.py) 0.2.0 escuta na porta 8090 e oferece `GET /health`, `GET /version`, `GET /stock` e `POST /movements`. Uma movimentação tem um `sku` e um `change` diferente de zero; a quantidade de um `sku` é a soma das movimentações dele. Movimentações inválidas devolvem 422, uma retirada maior que o estoque, 409, caminhos desconhecidos, 404, e corpos acima de 4096 bytes, 413. `STOCKLINE_HOST`, `STOCKLINE_PORT` e `STOCKLINE_DB` configuram o processo: o último é um arquivo SQLite ou um endereço `postgresql://`, que precisa dos pacotes de `stockline/requirements/postgres.txt`. Além disso, `--version` mostra a versão e sai. A versão tem uma só fonte: `app/__init__.py`. `python tools/package.py` escreve `dist/stockline.pyz` e `dist/SHA256SUMS`, com os mesmos bytes em qualquer sistema. O `Dockerfile` constrói uma imagem que roda sem root, responde a uma verificação de saúde e recebe `VERSION` e `REVISION` como labels. `python tools/check_release.py v0.2.0` para quando a tag, o código e o topo do `CHANGELOG.md` não concordam. O `compose.yaml` roda a imagem de `STOCKLINE_IMAGE` em `127.0.0.1`, com os dados em um volume. `python tools/check_deployment.py URL VERSION` termina com 1 quando o serviço não está saudável, tem outra versão ou não consegue registrar uma movimentação. Os próximos sprints ampliam este contrato por versão.

## Prática

Cada exercício é uma pasta `practice/mNN/slug-da-aula` com `start`, `answer` e `exercise.json`: os gatilhos, comandos e permissões de que o workflow precisa, os problemas esperados no início e os defeitos plantados, cada um com os problemas exatos que deve causar. Ele também pode dar valores exatos para caminhos do arquivo (`values`), os sistemas em que os comandos rodam (`systems`), valores para expressões (`expressions`) e as etapas que só o GitHub pode executar, com o motivo (`notRun`). [`practice/check.py`](../../../../practice/check.py) lê o arquivo do aluno e nunca o executa. Ele recusa texto de fora (`github.event.*`, `github.head_ref`, `github.ref_name`, `inputs.*`) e segredos escritos dentro de `run`, e `pull_request_target` ou `workflow_run` com o código de um pull request. Ele também lê uma action composta (`action.yml`) e um job que chama um workflow reutilizável, que precisa de SHA completo e de segredos pelo nome. [`scripts/practice_contract.py`](../../../../scripts/practice_contract.py) prova o verificador no CI e executa os comandos de cada resposta em uma cópia do Stockline. [`scripts/external_checkers.py`](../../../../scripts/external_checkers.py) acrescenta o actionlint 1.7.12 e o zizmor 1.33.1. [`scripts/postgres_smoke.py`](../../../../scripts/postgres_smoke.py) executa os testes do Stockline com PostgreSQL em um container descartável, no Linux. [`scripts/image_smoke.py`](../../../../scripts/image_smoke.py) constrói a imagem e testa um container, no Linux. [`scripts/deployment_smoke.py`](../../../../scripts/deployment_smoke.py) faz o deploy, encontra uma versão ruim e volta atrás com o Compose, no Linux. `also` confere mais arquivos do mesmo exercício, cada um com o que se espera dele, e `kind: data` lê um arquivo YAML que não é um workflow, como o `dependabot.yml`. Um defeito pode indicar outro `file`. Com `--answer`, o verificador lê a resposta publicada.

## Projetos e avaliações

Cada projeto é uma pasta de `projects` com o enunciado, a `solution` e um exercício em `practice/m09`. [`scripts/projects.py`](../../../../scripts/projects.py) confere as seções e se o código da página é igual aos arquivos.

Os arquivos de [`assessments`](../../../../assessments/quizzes.json) são a fonte de `quizzes`, `challenges` e `interviews`. Ninguém edita essas páginas à mão: `python -m scripts.assessments --write` as cria, o CI recusa uma página diferente, e `--run` prova os quizzes que têm uma conferência. Cada registro tem um ID que não muda e pelo menos uma aula.

## Learning Hub

Um site usa um único commit aprovado, com um lock que ele mesmo guarda. O [contrato](../../../../integration/contract.json) lista os arquivos de dados e os caminhos congelados, a [página de entrega](../../../learning-hub/handoff.pt-BR.md) tem as regras, e o [consumidor de referência](../../../../scripts/consumer.py) as aplica. O CI confere que ele recusa cada caso inválido.
