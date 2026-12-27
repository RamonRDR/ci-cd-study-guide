# O que um deploy muda

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diferenciar release e deploy e listar o que muda quando uma versão entra no ar

## Pré-requisitos

[Corrigir uma release](../../m06/correcting-a-release/README.pt-BR.md). Para o exemplo, o Docker na sua máquina; sem ele, dá para acompanhar lendo.

## Conceitos

Uma release deixa uma versão disponível. Ninguém é obrigado a usá-la. Um deploy coloca uma versão para rodar em um lugar, e a partir desse momento as pessoas sentem a diferença. Dá para fazer uma release sem deploy, e dá para fazer de novo o deploy da mesma versão sem release nenhuma.

Antes de um deploy, escreva o que ele muda. Quatro perguntas cobrem a maioria dos casos:

| Pergunta | Exemplo | Para voltar |
|---|---|---|
| Qual imagem? | De um digest para outro | Rodar o digest anterior |
| Qual configuração? | A porta, o endereço do banco | Recolocar o valor antigo, se alguém anotou |
| Quais dados? | Uma coluna nova, movimentações registradas pela versão nova | Muitas vezes, trocar a imagem não resolve |
| Quem é afetado? | Todos durante uma parada curta, ou só um cliente | Avisar antes e de novo depois |

Este guia não tem um servidor de verdade. No pipeline, o "servidor" é um container que vive alguns segundos dentro do job. No seu computador, é um container que fica até você parar. As etapas são as de um deploy real, mas a máquina, os usuários e os dados não são.

## Exemplos

O Stockline tem dois arquivos novos para este módulo. O `compose.yaml` descreve como rodá-lo: a imagem, a porta e um volume, que é um lugar para dados que sobrevive ao container. O Docker Compose, uma parte do Docker, lê esse arquivo. O `tools/check_deployment.py` aparece mais adiante. Em uma branch nova, a partir da pasta que contém os dois repositórios:

```bash
cp ci-cd-study-guide/stockline/compose.yaml stockline-practice
cp ci-cd-study-guide/stockline/tools/check_deployment.py stockline-practice/tools
```

Leve os dois para a `main` por pull request. Depois, no `stockline-practice`, construa uma imagem e faça seu primeiro deploy. No Bash:

```bash
docker build --tag stockline:local --build-arg VERSION=0.2.0 .
export STOCKLINE_IMAGE=stockline:local
docker compose up --detach --wait
curl -X POST http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
```

No PowerShell, a segunda e a última linhas são diferentes:

```powershell
$env:STOCKLINE_IMAGE = "stockline:local"
Invoke-RestMethod http://127.0.0.1:8090/movements -Method Post -Body '{"sku": "BOLT-M8", "change": 10}'
```

`--detach` devolve o terminal, e `--wait` espera até o `HEALTHCHECK` da imagem dizer que ela está saudável.

## Resultados esperados

Em uma máquina Linux, as últimas linhas foram:

```text
 Container stockline-api-1 Started
 Container stockline-api-1 Waiting
 Container stockline-api-1 Healthy
{"sku": "BOLT-M8", "quantity": 10}
```

Uma versão está rodando, e nenhuma release foi feita. Se você esquecer a variável, o Compose para e pergunta qual imagem rodar. O arquivo não tem um valor padrão de propósito: "a de sempre" não é uma resposta em um deploy.

## Erros comuns

Dizer "foi lançada" querendo dizer "está rodando": duas pessoas ficam esperando uma pela outra. Listar só a imagem: muitos problemas vêm de uma variável que mudou no mesmo minuto. Esquecer que a versão nova grava dados: a imagem volta, e o que ela gravou fica.

## Segurança

`docker compose down` remove o container e mantém o volume. Com `--volumes`, ele também apaga os dados. Neste guia os dados são inventados, então você pode usar a opção para limpar. Em um servidor de verdade, ela apaga o estoque da empresa.

## Atividade guiada

Primeira parte. Para cada acontecimento, diga se é uma release, um deploy, os dois ou nenhum, e qual das quatro respostas muda:

1. Você publica a página da v0.2.1, e a produção continua rodando a 0.2.0.
2. A produção volta da 0.2.1 para a 0.2.0.
3. No registry, a tag `main` agora aponta para outra imagem.
4. A versão 0.3.0 começa a rodar em produção e acrescenta uma coluna à tabela.

Segunda parte. Com o container do exemplo ainda rodando, coloque `8095` na variável `STOCKLINE_PORT`, do mesmo jeito que a outra, e execute `docker compose up --detach --wait` de novo. Antes de perguntar, preveja: qual versão responde na 8095, quantos parafusos o `/stock` mostra ali e o que responde na 8090?

Termine com `docker compose down --volumes` e abra outro terminal, para que as variáveis desapareçam. Compare com a [resposta](../answers/README.pt-BR.md#o-que-um-deploy-muda).

## Resumo

Uma release deixa uma versão disponível, e um deploy faz com que ela rode. Antes de cada deploy, escreva qual imagem, qual configuração, quais dados e quais pessoas mudam, e como cada um volta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Ambientes e aprovação](../environments-and-approval/README.pt-BR.md)
