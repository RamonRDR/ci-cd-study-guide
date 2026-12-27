# Chaves de workflow e job

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Chaves no nível do workflow e do job, do nome de um check até a máquina que o executa.

## name

Dá um nome legível a um workflow, a um job ou a uma etapa. O nome do job também é o nome do check dele no pull request.

**Sintaxe**

```yaml
name: TEXT
```

**Exemplo**

```yaml
name: Tests
on:
  pull_request:
```

**Cuidado:** Se um ruleset exige um check e você renomeia o job dele, o nome antigo nunca responde e todo pull request fica esperando. Mude os dois juntos.

**Aprenda:** [Checks obrigatórios](../../modules/m03/required-checks/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idname)

## permissions

Decide o que o `GITHUB_TOKEN` pode fazer, no workflow inteiro ou em um job.

**Sintaxe**

```yaml
permissions:
  SCOPE: read
```

**Exemplo**

```yaml
permissions:
  contents: read
```

**Cuidado:** A lista de um job substitui a lista do workflow; as duas não são somadas. Um escopo que você não escreve vira `none`.

**Aprenda:** [Permissões do token](../../modules/m04/token-permissions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions)

## env

Define variáveis de ambiente para o workflow, um job ou uma etapa. O nível mais próximo da etapa vence.

**Sintaxe**

```yaml
env:
  NAME: VALUE
```

**Exemplo**

```yaml
- name: Run the tests
  env:
    STOCKLINE_DB: step.db
  run: python -m unittest discover -s tests
```

**Cuidado:** Os valores não são secretos. Passe um segredo pelo `env` da única etapa que o usa, nunca pelo `env` do workflow.

**Aprenda:** [Variáveis e contextos](../../modules/m02/variables-and-contexts/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#env)

## defaults

Escolhe de uma vez o shell e a pasta de toda etapa com `run`, no workflow ou em um job.

**Sintaxe**

```yaml
defaults:
  run:
    shell: SHELL
    working-directory: FOLDER
```

**Exemplo**

```yaml
defaults:
  run:
    shell: bash
```

**Cuidado:** Uma etapa com o próprio `shell` ignora o padrão. Etapas com `uses` não são afetadas.

**Aprenda:** [Steps e shells](../../modules/m01/steps-and-shells/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#defaultsrun)

## concurrency

Coloca execuções ou jobs em um grupo em que só um roda por vez.

**Sintaxe**

```yaml
concurrency:
  group: NAME
  cancel-in-progress: false
```

**Exemplo**

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

**Cuidado:** O grupo vale para o repositório inteiro, então um nome fixo faz pull requests diferentes cancelarem uns aos outros. Nunca cancele um deploy pela metade.

**Aprenda:** [Concorrência](../../modules/m02/concurrency/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#concurrency)

## jobs

Contém os jobs do workflow. Cada chave abaixo dela é o identificador de um job, e os jobs começam juntos por padrão.

**Sintaxe**

```text
jobs:
  JOB:
    runs-on: LABEL
    timeout-minutes: NUMBER
    steps:
      - run: COMMAND
```

**Exemplo**

```yaml
name: Version
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - run: python3 -m app.server --version
```

**Cuidado:** A posição no arquivo não define ordem. Cada job tem a própria máquina, então os arquivos não passam de um para outro.

**Aprenda:** [Anatomia de um workflow](../../modules/m01/anatomy-of-a-workflow/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobs)

## runs-on

Escolhe a máquina do job por um rótulo.

**Sintaxe**

```yaml
runs-on: LABEL
```

**Exemplo**

```yaml
runs-on: ubuntu-latest
```

**Cuidado:** Um rótulo que termina em `latest` um dia passa para um sistema mais novo. Fixe a versão das ferramentas que importam, como o Python.

**Aprenda:** [Jobs e runners](../../modules/m01/jobs-and-runners/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idruns-on)

## needs

Indica os jobs que precisam ter sucesso antes de este começar e dá acesso aos outputs deles.

**Sintaxe**

```yaml
needs: [JOB, JOB]
```

**Exemplo**

```yaml
needs: [lint, test]
```

**Cuidado:** Se um job da lista falha ou é pulado, este também é pulado. Ele leva ordem e outputs, não arquivos.

**Aprenda:** [Dependências entre jobs](../../modules/m02/job-dependencies/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds)

## timeout-minutes

Interrompe um job, ou uma etapa, que demora mais do que este número de minutos.

**Sintaxe**

```yaml
timeout-minutes: NUMBER
```

**Exemplo**

```yaml
timeout-minutes: 5
```

**Cuidado:** Sem ele, um job travado pode rodar por 360 minutos. Pegue a execução normal mais lenta e deixe uma folga, por exemplo o dobro desse tempo.

**Aprenda:** [Timeouts e falhas](../../modules/m02/timeouts-and-failures/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idtimeout-minutes)

## matrix

Cria um job para cada combinação dos valores listados. Fica dentro de `strategy`.

**Sintaxe**

```yaml
strategy:
  matrix:
    NAME: [VALUE, VALUE]
```

**Exemplo**

```yaml
runs-on: ${{ matrix.os }}
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest]
    python: ["3.12", "3.13"]
```

**Cuidado:** A lista não muda nada sozinha: o job precisa usar cada valor, como `runs-on` faz aqui. Escreva as versões entre aspas, porque `3.10` vira 3.1.

**Aprenda:** [Matriz de execuções](../../modules/m02/matrix-builds/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstrategymatrix)

## fail-fast

Decide se uma falha em um job da matriz cancela os outros. Vem ligado por padrão.

**Sintaxe**

```yaml
strategy:
  fail-fast: false
  matrix:
    NAME: [VALUE, VALUE]
```

**Exemplo**

```yaml
strategy:
  fail-fast: false
  matrix:
    python: ["3.12", "3.13", "3.14"]
```

**Cuidado:** Com o padrão, uma falha no Python 3.12 esconde se o 3.13 também falha. Para testes, `false` costuma dar um diagnóstico melhor.

**Aprenda:** [Matriz de execuções](../../modules/m02/matrix-builds/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstrategyfail-fast)

## services

Inicia containers ao lado do job, como um banco de dados, e os remove no final.

**Sintaxe**

```yaml
services:
  NAME:
    image: IMAGE:TAG@sha256:DIGEST
    ports:
      - "PORT:PORT"
```

**Exemplo**

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    env:
      POSTGRES_PASSWORD: only-for-this-test
    ports:
      - "5432:5432"
    options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
```

**Cuidado:** Um container que iniciou pode ainda não responder, então mantenha a verificação de saúde. As etapas chegam a ele por `127.0.0.1` e pela porta, não pelo nome `db`.

**Aprenda:** [Containers de serviço](../../modules/m03/service-containers/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idservices)

## outputs

Publica textos pequenos de um job, para que os jobs que precisam dele possam ler.

**Sintaxe**

```yaml
outputs:
  NAME: ${{ steps.ID.outputs.NAME }}
```

**Exemplo**

```yaml
outputs:
  checksum: ${{ steps.build.outputs.checksum }}
```

**Cuidado:** A etapa precisa de um `id`, e o outro job precisa de `needs`. Se um falta, o valor chega vazio e nada fica vermelho.

**Aprenda:** [Outputs de steps e jobs](../../modules/m02/step-and-job-outputs/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idoutputs)

## jobs.JOB.uses

Executa um workflow reutilizável inteiro como um job, no lugar de `runs-on` e `steps`.

**Sintaxe**

```text
JOB:
  uses: ./.github/workflows/FILE.yml
  with:
    INPUT: VALUE
```

**Exemplo**

```yaml
test:
  permissions:
    contents: read
  uses: ./.github/workflows/stockline-tests.yml
  with:
    python-version: "3.12"
```

**Cuidado:** O workflow chamado só pode reduzir as permissões de quem chama. Passe cada segredo pelo nome; `secrets: inherit` entrega todos.

**Aprenda:** [Workflows reutilizáveis](../../modules/m08/reusable-workflows/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_iduses)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Gatilhos de workflow](../workflow-triggers/README.pt-BR.md) · [Próxima: Chaves de step](../step-keys/README.pt-BR.md)
