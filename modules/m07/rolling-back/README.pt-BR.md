# Voltar atrás

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Voltar ao digest anterior e provar que o serviço funciona de novo

## Pré-requisitos

[Verificações depois do deploy](../checks-after-deployment/README.pt-BR.md), com os jobs `staging` e `production` no `image.yml`.

## Conceitos

A verificação diz que a produção está ruim. Agora há dois caminhos: consertar o programa ou rodar de novo a imagem anterior. O segundo é um rollback. Em geral ele é mais rápido, porque essa imagem já existe, foi testada e funcionava uma hora atrás. Você procura a causa depois, sem ninguém esperando.

Um rollback é um deploy, só que com um digest antigo. Então ele precisa das mesmas coisas:

- **A imagem exata.** Você acha o digest no resumo do último deploy bom. É por isso que ele é registrado.
- **A mesma porta.** O ambiente, a aprovação e o grupo de concorrência dele.
- **A mesma verificação.** "Voltamos" é uma intenção. "A versão antiga responde e registra uma movimentação" é uma prova.

Um rollback muda o programa, não os dados. O que a versão ruim registrou continua lá, certo ou errado.

## Exemplos

Prepare o caminho de volta antes de precisar dele. Em uma branch nova, crie `.github/workflows/rollback.yml`. Uma pessoa escreve o digest, então o primeiro job confere a forma dele antes de pedir a aprovação de alguém:

```yaml
name: Rollback
run-name: Roll back production to ${{ inputs.version }}
on:
  workflow_dispatch:
    inputs:
      digest:
        description: Digest of the image, sha256 and 64 characters
        type: string
        required: true
      version:
        description: Version that this image must answer, like 0.2.0
        type: string
        required: true

permissions:
  contents: read

jobs:
  request:
    runs-on: ubuntu-latest
    timeout-minutes: 2
    outputs:
      image: ${{ steps.image.outputs.image }}
    steps:
      - name: Accept only sha256 and 64 characters
        env:
          DIGEST: ${{ inputs.digest }}
        run: |
          [[ "$DIGEST" =~ ^sha256:[0-9a-f]{64}$ ]]
      - name: Name the image
        id: image
        env:
          DIGEST: ${{ inputs.digest }}
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}@$DIGEST" >> "$GITHUB_OUTPUT"
```

O nome da imagem é fixo no arquivo, então só uma imagem do seu próprio repositório pode rodar. Depois copie o job `production` do `image.yml` para baixo dele, com quatro mudanças:

1. `needs: request`.
2. `STOCKLINE_IMAGE` recebe `${{ needs.request.outputs.image }}`.
3. `VERSION`, na verificação, recebe `${{ inputs.version }}`.
4. O título do resumo é "Rolled back in production".

Mantenha o grupo `stockline-production`. Um rollback não pode rodar ao lado de um deploy.

## Resultados esperados

O arquivo rodou três vezes com o act, com o registry na nossa máquina. Com um digest bom e `0.2.0`:

```text
ok  healthy
ok  version 0.2.0
ok  one movement in and one out
The deployment works.
```

Com a palavra `main` no lugar do digest, "Accept only sha256 and 64 characters" falhou, e `production` não começou. Com um digest bom e a versão `0.1.0`, a imagem iniciou e a verificação parou tudo:

```text
ok  healthy
deployment refused: expected version 0.1.0, found {'version': '0.2.0'}
```

É por isso que o formulário pede os dois. Um digest longo não diz nada a uma pessoa, e a versão mostra que você copiou a linha errada. Na página Deployments, esta execução aparece com o commit mais novo da `main`, embora o programa seja mais antigo. O resumo tem o commit verdadeiro.

## Erros comuns

Executar de novo a última execução boa do `image.yml`: ela constrói uma imagem nova, que ninguém testou antes. Apagar imagens antigas do registry para economizar espaço: o caminho de volta some com elas. Voltar e juntar a próxima mudança à `main` sem tirar o erro: o próximo deploy traz o erro de volta. Testar o rollback pela primeira vez no dia ruim.

## Segurança

Uma imagem antiga pode ter uma vulnerabilidade antiga. Antes de voltar, pergunte se a versão ruim fechou alguma. Se fechou, voltar abre de novo, e uma correção pequena pode ser o melhor caminho. A última aula deste módulo trata disso.

## Atividade guiada

Primeira parte, na sua máquina. Crie uma versão 0.2.1 ruim: em `app/__init__.py`, escreva `0.2.1`, e em `app/stock.py`, na linha com `INSERT INTO`, troque `(sku, change))` por `(sku, change * 2))`. Construa a imagem e desfaça as duas mudanças:

```bash
docker build --tag stockline:bad .
git restore app
```

Faça o deploy de `stockline:local` como na primeira aula e registre 10 parafusos. Depois faça o deploy da versão ruim, registre mais 5 e verifique. No PowerShell, dê o valor à variável com `$env:STOCKLINE_IMAGE = "stockline:bad"` e use `Invoke-RestMethod`:

```bash
export STOCKLINE_IMAGE=stockline:bad
docker compose up --detach --wait
curl -X POST http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 5}'
python tools/check_deployment.py http://127.0.0.1:8090 0.2.1
```

Agora volte para `stockline:local` e verifique se ela responde 0.2.0. Antes de abrir o `/stock`, preveja o número de parafusos. Ele está certo? O que você faz a respeito?

Segunda parte. Alguém da equipe escreveu um rollback "para emergências". O arquivo é vulnerável de propósito: não copie para um repositório antes de consertar. Na pasta do guia:

```bash
python practice/check.py m07/rolling-back
```

```text
Checking practice/m07/rolling-back/start/rollback.yml
problem: job request, step 1: text from outside inside the command: inputs.digest
problem: missing command: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
problem: jobs.request.steps.0.run: expected [[ "$DIGEST" =~ ^sha256:[0-9a-f]{64}$ ]], found echo "image=ghcr.io/${GITHUB_REPOSITORY,,}@${{ inputs.digest }}" >> "$GITHUB_OUTPUT"
problem: jobs.production.environment: expected production, found (nothing)
problem: jobs.production.concurrency.group: expected stockline-production, found rollback
Result: 5 problem(s).
```

Diga quanto custa cada problema em um momento ruim. Conserte o arquivo, execute `docker compose down --volumes` e compare com a [resposta](../answers/README.pt-BR.md#voltar-atrás).

## Resumo

Um rollback é um deploy do digest anterior, com a mesma aprovação e a mesma verificação. Ele traz o programa de volta em minutos. Os dados ficam, então olhe o que a versão ruim gravou.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Verificações depois do deploy](../checks-after-deployment/README.pt-BR.md) · [Próxima: Mudanças no banco](../database-changes/README.pt-BR.md)
