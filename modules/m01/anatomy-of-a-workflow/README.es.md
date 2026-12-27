# Anatomía de un workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Nombrar las partes de un archivo de workflow y predecir el orden en que se ejecutan

## Prerrequisitos

[De un check fallido a la corrección](../../m00/a-failing-check/README.es.md), con el workflow `tests.yml` en tu repositorio de práctica.

## Conceptos

Un archivo de workflow tiene tres niveles, y la indentación dice a qué nivel pertenece una clave. Cuando conoces el nivel, sabes qué puede cambiar la clave.

| Nivel | Claves comunes | Pregunta que responde |
|---|---|---|
| Workflow | `name`, `on`, `permissions`, `jobs` | ¿Cuándo se ejecuta y qué puede tocar? |
| Job | `runs-on`, `timeout-minutes`, `needs`, `steps` | ¿En qué máquina, durante cuánto tiempo, después de qué job? |
| Paso | `name`, `uses` o `run`, `with` | ¿Qué se hace ahora? |

El orden tiene dos reglas:

- **Los pasos** de un job se ejecutan de arriba abajo, uno a la vez. Si uno falla, los siguientes normalmente no se ejecutan.
- **Los jobs** se ejecutan [en paralelo por defecto](https://docs.github.com/en/actions/get-started/understand-github-actions). Su posición en el archivo no significa nada. Un job solo espera a otro si lo dice con `needs`, que estudia el próximo módulo.

El nombre que le das a un job, como `test`, es su identificador. Si el job no tiene `name`, ese identificador es lo que ves en el pull request.

## Ejemplos

Este workflow tiene dos jobs. Antes de seguir, decide cuál termina primero:

```yaml
name: Anatomy
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -m unittest discover -s tests
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Show the version
        run: python -m app.server --version
```

## Resultados esperados

Estas líneas vienen de una ejecución con [act](https://github.com/nektos/act), un programa que imita GitHub Actions en contenedores. Están abreviadas, y nada se ejecutó en GitHub:

```text
[Anatomy/version]   | stockline 0.1.0
[Anatomy/version]   Job succeeded
[Anatomy/test   ]   | Ran 9 tests in 1.124s
[Anatomy/test   ]   Job succeeded
```

`version` es el segundo en el archivo y terminó primero, porque su comando es más rápido. Otra ejecución puede dar otro orden. Cada job repite el checkout, porque cada uno tiene su propia máquina.

## Errores comunes

Poner un job "deploy" al final del archivo y creer que espera: sin `needs`, empieza junto con las pruebas. Escribir `timeout-minutes` en el nivel del workflow: la clave solo existe en un job o en un paso, y GitHub rechaza el archivo. Juntar `uses` y `run` en un paso: cada paso hace solo uno de los dos.

## Seguridad

Busca `permissions` en dos niveles. En el nivel del workflow vale para todos los jobs, y un job puede tener los suyos. Una revisión que lee solo el principio del archivo puede no ver un job que pide más.

## Actividad guiada

Lee este workflow. Cada letra es una línea en un log:

```yaml
name: Order
on: push

permissions:
  contents: read

jobs:
  one:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "A"
      - run: echo "B"
  two:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "C"
  three:
    needs: one
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "D"
```

Para cada frase, responde siempre, a veces o nunca:

1. A aparece antes que B.
2. C aparece antes que A.
3. D aparece antes que B.
4. D aparece antes que C.
5. Si el paso de A falla, C aparece de todos modos.
6. Si el paso de A falla, D aparece de todos modos.

Después guárdalo como `.github/workflows/order.yml` en tu repositorio de práctica, haz el push y mira la hora de inicio de cada job. Compara con la [respuesta](../answers/README.es.md#anatomía-de-un-workflow).

## Resumen

Workflow, job y paso son tres niveles, cada uno con sus propias claves. Los pasos siguen el orden del archivo. Los jobs empiezan juntos, salvo cuando uno declara que necesita a otro.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Eventos y filtros](../events-and-filters/README.es.md)
