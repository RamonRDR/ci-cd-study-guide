# Variables y contextos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir el alcance correcto de un valor y distinguir una variable del shell de un contexto del workflow

## Prerrequisitos

[Revisar un workflow](../../m01/reviewing-a-workflow/README.es.md). También ayuda saber qué es una variable de entorno; la guía de Terminal tiene [una lección sobre eso](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m03/environment/README.es.md).

## Conceptos

Un valor repetido en cinco pasos algún día estará mal en uno de ellos. `env` le da un nombre, en tres niveles: todo el workflow, un job o un paso. Si el mismo nombre existe en más de un nivel, gana el más cercano al paso.

Hay dos formas de leer un valor, y ocurren en momentos distintos:

| Escribes | Quién lo sustituye | Dónde funciona |
|---|---|---|
| `$NAME` en Bash, `$env:NAME` en PowerShell | El shell, mientras se ejecuta el comando | Solo dentro de `run` |
| `${{ env.NAME }}` | GitHub Actions, antes de que empiece el shell | En muchas claves, como `if`, `with` y `env` de un paso |

El `env` de la última línea es un contexto: un grupo de valores que GitHub Actions conoce. Otros son `github` (evento, rama, commit), `runner` (la máquina) y `vars`. Los valores de `vars` se crean en la página del repositorio, en Settings, Secrets and variables, Actions, pestaña Variables. Cambian sin un commit. Uno que no se creó es un texto vacío, no un error.

No toda clave puede leer todo contexto. Por ejemplo, el `if` de un job se decide antes de que exista una máquina, así que no puede leer `env`; puede leer `github`, `needs`, `vars` e `inputs`. La [tabla oficial](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#context-availability), leída en diciembre de 2026, muestra cada clave.

## Ejemplos

Este workflow solo imprime valores. Léelo y busca el nivel de cada uno:

```yaml
name: Variables
on: push

permissions:
  contents: read

env:
  STOCKLINE_DB: shared.db

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8091"
    steps:
      - name: First
        env:
          STOCKLINE_DB: step.db
          BRANCH: ${{ github.ref_name }}
        run: |
          echo "1: db=$STOCKLINE_DB port=$STOCKLINE_PORT branch=$BRANCH"
      - name: Second
        run: |
          echo "2: db=$STOCKLINE_DB port=$STOCKLINE_PORT branch=$BRANCH"
      - name: Third
        env:
          WAREHOUSE: ${{ vars.WAREHOUSE || 'north' }}
        run: |
          echo "STOCKLINE_PORT=8092" >> "$GITHUB_ENV"
          echo "3: port=$STOCKLINE_PORT warehouse=$WAREHOUSE"
      - name: Fourth
        run: |
          echo "4: port=$STOCKLINE_PORT"
```

## Resultados esperados

Esta es la salida con act, un programa que imita GitHub Actions en contenedores en tu propio equipo. La variable `WAREHOUSE` no existía:

```text
1: db=step.db port=8091 branch=main
2: db=shared.db port=8091 branch=
3: port=8091 warehouse=north
4: port=8092
```

En la línea 2, el valor del paso desapareció con él, y `BRANCH` quedó como un texto vacío sin ningún aviso. En la línea 3, `||` dio un valor por defecto a la variable que faltaba. Escribir en el archivo `GITHUB_ENV` cambia el valor solo para los pasos siguientes, por eso la línea 3 todavía muestra 8091.

## Errores comunes

Escribir `$STOCKLINE_PORT` en un paso con PowerShell: el resultado es vacío, porque PowerShell necesita `$env:STOCKLINE_PORT`. Escribir `$NAME` en `if` o en `with`: ningún shell lee esas claves, así que usa un contexto. Definir un valor en un paso y leerlo en otro: muévelo al job. Poner todo al principio del archivo: después nadie sabe qué job usa qué.

## Seguridad

`env` y `vars` no son secretos: quien puede leer el archivo o el log puede verlos. Las contraseñas tienen otro lugar, que se enseña en un módulo posterior. Fíjate también en que el ejemplo pasa el nombre de la rama por `env` y nunca escribe `${{ }}` dentro de `run`: un texto que eligen otras personas podría convertirse en un comando.

## Actividad guiada

Primera parte. Escribe las tres líneas que imprime este workflow después de un push en `main`. Un nombre tiene un error de escritura; ¿qué ocurre con él?

```yaml
name: Predict
on: push

permissions:
  contents: read

env:
  STOCKLINE_DB: main.db

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8090"
    steps:
      - name: One
        env:
          STOCKLINE_PORT: "9000"
        run: |
          STOCKLINE_DB=test.db
          echo "1: $STOCKLINE_DB $STOCKLINE_PORT"
      - name: Two
        run: |
          echo "STOCKLINE_DB=late.db" >> "$GITHUB_ENV"
          echo "2: $STOCKLINE_DB $STOCKLINE_PORT"
      - name: Three
        env:
          BRANCH: ${{ github.ref_name }}
        run: |
          echo "3: $STOCKLINE_DB $STOCKLINE_PORT $BRNCH"
```

Segunda parte. Di dónde debe estar cada valor y por qué:

1. El nombre de una base de datos temporal que usa un solo paso.
2. El nombre del almacén que se muestra en un informe. El equipo lo cambia cada mes y no quiere un commit para eso.
3. Un interruptor, encendido o apagado, que el `if` de un job debe leer.

Compara con la [respuesta](../answers/README.es.md#variables-y-contextos).

## Resumen

Pon cada valor en el nivel más pequeño que sirva a todos los que lo leen. Dentro de `run`, el shell lee variables; en las demás claves, GitHub Actions lee contextos. Un nombre incorrecto da un texto vacío, no un error.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Expresiones y condiciones](../expressions-and-conditions/README.es.md)
