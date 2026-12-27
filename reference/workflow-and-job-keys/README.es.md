# Claves de workflow y job

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Claves en el nivel del workflow y del job, desde el nombre de un check hasta la máquina que lo ejecuta.

## name

Da un nombre legible a un workflow, a un job o a un paso. El nombre del job también es el nombre de su check en el pull request.

**Sintaxis**

```yaml
name: TEXT
```

**Ejemplo**

```yaml
name: Tests
on:
  pull_request:
```

**Cuidado:** Si un ruleset exige un check y cambias el nombre de su job, el nombre antiguo nunca responde y cada pull request queda esperando. Cambia los dos juntos.

**Aprende:** [Checks obligatorios](../../modules/m03/required-checks/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idname)

## permissions

Decide qué puede hacer el `GITHUB_TOKEN`, en todo el workflow o en un job.

**Sintaxis**

```yaml
permissions:
  SCOPE: read
```

**Ejemplo**

```yaml
permissions:
  contents: read
```

**Cuidado:** La lista de un job reemplaza la lista del workflow; las dos no se suman. Un alcance que no escribes pasa a ser `none`.

**Aprende:** [Permisos del token](../../modules/m04/token-permissions/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions)

## env

Define variables de entorno para el workflow, un job o un paso. Gana el nivel más cercano al paso.

**Sintaxis**

```yaml
env:
  NAME: VALUE
```

**Ejemplo**

```yaml
- name: Run the tests
  env:
    STOCKLINE_DB: step.db
  run: python -m unittest discover -s tests
```

**Cuidado:** Los valores no son secretos. Pasa un secreto por el `env` del único paso que lo usa, nunca por el `env` del workflow.

**Aprende:** [Variables y contextos](../../modules/m02/variables-and-contexts/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#env)

## defaults

Elige de una vez el shell y la carpeta de cada paso con `run`, en el workflow o en un job.

**Sintaxis**

```yaml
defaults:
  run:
    shell: SHELL
    working-directory: FOLDER
```

**Ejemplo**

```yaml
defaults:
  run:
    shell: bash
```

**Cuidado:** Un paso con su propio `shell` ignora el valor predeterminado. Los pasos con `uses` no se ven afectados.

**Aprende:** [Steps y shells](../../modules/m01/steps-and-shells/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#defaultsrun)

## concurrency

Pone ejecuciones o jobs en un grupo donde solo uno se ejecuta a la vez.

**Sintaxis**

```yaml
concurrency:
  group: NAME
  cancel-in-progress: false
```

**Ejemplo**

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

**Cuidado:** El grupo vale para todo el repositorio, así que un nombre fijo hace que pull requests distintos se cancelen entre sí. Nunca canceles un despliegue a medias.

**Aprende:** [Concurrencia](../../modules/m02/concurrency/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#concurrency)

## jobs

Contiene los jobs del workflow. Cada clave debajo de ella es el identificador de un job, y los jobs empiezan juntos por defecto.

**Sintaxis**

```text
jobs:
  JOB:
    runs-on: LABEL
    timeout-minutes: NUMBER
    steps:
      - run: COMMAND
```

**Ejemplo**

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

**Cuidado:** La posición en el archivo no define un orden. Cada job tiene su propia máquina, así que los archivos no pasan de uno a otro.

**Aprende:** [Anatomía de un workflow](../../modules/m01/anatomy-of-a-workflow/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobs)

## runs-on

Elige la máquina del job por una etiqueta.

**Sintaxis**

```yaml
runs-on: LABEL
```

**Ejemplo**

```yaml
runs-on: ubuntu-latest
```

**Cuidado:** Una etiqueta que termina en `latest` pasa un día a un sistema más nuevo. Fija la versión de las herramientas que importan, como Python.

**Aprende:** [Jobs y runners](../../modules/m01/jobs-and-runners/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idruns-on)

## needs

Indica los jobs que deben tener éxito antes de que este empiece y da acceso a sus outputs.

**Sintaxis**

```yaml
needs: [JOB, JOB]
```

**Ejemplo**

```yaml
needs: [lint, test]
```

**Cuidado:** Si un job de la lista falla o se omite, este también se omite. Lleva orden y outputs, no archivos.

**Aprende:** [Dependencias entre jobs](../../modules/m02/job-dependencies/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds)

## timeout-minutes

Detiene un job, o un paso, que tarda más que este número de minutos.

**Sintaxis**

```yaml
timeout-minutes: NUMBER
```

**Ejemplo**

```yaml
timeout-minutes: 5
```

**Cuidado:** Sin ella, un job atascado puede ejecutarse durante 360 minutos. Toma la ejecución normal más lenta y deja un margen, por ejemplo el doble de ese tiempo.

**Aprende:** [Timeouts y fallos](../../modules/m02/timeouts-and-failures/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idtimeout-minutes)

## matrix

Crea un job por cada combinación de los valores de la lista. Va dentro de `strategy`.

**Sintaxis**

```yaml
strategy:
  matrix:
    NAME: [VALUE, VALUE]
```

**Ejemplo**

```yaml
runs-on: ${{ matrix.os }}
strategy:
  matrix:
    os: [ubuntu-latest, windows-latest]
    python: ["3.12", "3.13"]
```

**Cuidado:** La lista no cambia nada por sí sola: el job debe usar cada valor, como hace `runs-on` aquí. Escribe las versiones entre comillas, porque `3.10` se convierte en 3.1.

**Aprende:** [Matriz de ejecuciones](../../modules/m02/matrix-builds/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstrategymatrix)

## fail-fast

Decide si una falla en un job de la matriz cancela los demás. Viene activado por defecto.

**Sintaxis**

```yaml
strategy:
  fail-fast: false
  matrix:
    NAME: [VALUE, VALUE]
```

**Ejemplo**

```yaml
strategy:
  fail-fast: false
  matrix:
    python: ["3.12", "3.13", "3.14"]
```

**Cuidado:** Con el valor predeterminado, una falla en Python 3.12 oculta si 3.13 también falla. Para pruebas, `false` suele dar un mejor diagnóstico.

**Aprende:** [Matriz de ejecuciones](../../modules/m02/matrix-builds/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstrategyfail-fast)

## services

Inicia contenedores junto al job, como una base de datos, y los elimina al final.

**Sintaxis**

```yaml
services:
  NAME:
    image: IMAGE:TAG@sha256:DIGEST
    ports:
      - "PORT:PORT"
```

**Ejemplo**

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

**Cuidado:** Un contenedor que inició puede no responder todavía, así que conserva la verificación de salud. Los pasos llegan a él por `127.0.0.1` y el puerto, no por el nombre `db`.

**Aprende:** [Contenedores de servicio](../../modules/m03/service-containers/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idservices)

## outputs

Publica textos pequeños de un job, para que los jobs que lo necesitan puedan leerlos.

**Sintaxis**

```yaml
outputs:
  NAME: ${{ steps.ID.outputs.NAME }}
```

**Ejemplo**

```yaml
outputs:
  checksum: ${{ steps.build.outputs.checksum }}
```

**Cuidado:** El paso necesita un `id`, y el otro job necesita `needs`. Si falta uno, el valor llega vacío y nada queda en rojo.

**Aprende:** [Outputs de steps y jobs](../../modules/m02/step-and-job-outputs/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idoutputs)

## jobs.JOB.uses

Ejecuta un workflow reutilizable completo como un job, en lugar de `runs-on` y `steps`.

**Sintaxis**

```text
JOB:
  uses: ./.github/workflows/FILE.yml
  with:
    INPUT: VALUE
```

**Ejemplo**

```yaml
test:
  permissions:
    contents: read
  uses: ./.github/workflows/stockline-tests.yml
  with:
    python-version: "3.12"
```

**Cuidado:** El workflow llamado solo puede reducir los permisos de quien llama. Pasa cada secreto por su nombre; `secrets: inherit` los entrega todos.

**Aprende:** [Workflows reutilizables](../../modules/m08/reusable-workflows/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_iduses)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Disparadores de workflow](../workflow-triggers/README.es.md) · [Siguiente: Claves de step](../step-keys/README.es.md)
