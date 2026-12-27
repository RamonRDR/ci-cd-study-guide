# Matriz de ejecuciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar las mismas comprobaciones en varios sistemas y versiones sin repetir el job

## Prerrequisitos

[Dependencias entre jobs](../job-dependencies/README.es.md).

## Conceptos

Un programa puede funcionar en Ubuntu con Python 3.12 y romperse en Windows o en la próxima versión. Copiar el job para cada caso funciona hasta que alguien cambia una copia y olvida las otras. Una matriz es una lista de valores con la que GitHub crea un job para cada combinación.

| Clave en `strategy` | Qué hace |
|---|---|
| `matrix` | Enumera los valores; dos sistemas y tres versiones dan seis jobs |
| `exclude`, dentro de `matrix` | Quita combinaciones |
| `include`, dentro de `matrix` | Añade una combinación, o un valor a las que existen |
| `fail-fast` | Cuando un job falla, cancela los demás. Está activado por defecto |

Cada job lee sus propios valores en el contexto `matrix`, por ejemplo `${{ matrix.os }}`. La lista sola no cambia nada: el job debe usar cada valor en algún lugar.

`fail-fast` ahorra tiempo, pero oculta información: con un fallo en Windows, no sabes si Ubuntu también falla. Para las pruebas, `fail-fast: false` suele dar un mejor diagnóstico. En diciembre de 2026, el [límite](https://docs.github.com/en/actions/reference/limits) es de 256 jobs por matriz en una ejecución. Tu paciencia se acaba mucho antes.

## Ejemplos

Esta matriz empieza con cuatro combinaciones, pierde una y gana otra. El job solo imprime sus valores:

```yaml
name: Matrix
on: push

permissions:
  contents: read

jobs:
  test:
    runs-on: ${{ matrix.os }}
    timeout-minutes: 5
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
        python: ["3.12", "3.13"]
        exclude:
          - os: windows-latest
            python: "3.13"
        include:
          - os: ubuntu-latest
            python: "3.14"
    steps:
      - name: Show the combination
        shell: bash
        env:
          OS: ${{ matrix.os }}
          PYTHON: ${{ matrix.python }}
        run: echo "os=$OS python=$PYTHON"
```

En un job real, `matrix.python` va a `python-version` de `actions/setup-python`, y las pruebas vienen después.

## Resultados esperados

act creó cuatro jobs. Aquí están en orden, porque se ejecutan al mismo tiempo y el log los mezcla:

```text
os=ubuntu-latest python=3.12
os=ubuntu-latest python=3.13
os=windows-latest python=3.12
os=ubuntu-latest python=3.14
```

Para esta prueba, las dos etiquetas apuntaban al mismo contenedor Linux. Eso demuestra la lista de combinaciones, no que algo funcione en Windows.

## Errores comunes

Escribir una versión sin comillas: YAML lee `3.10` como el número 3.1. Declarar `os` y dejar `runs-on: ubuntu-latest`: todos los jobs se ejecutan en Ubuntu. Esperar un output para cada combinación: todas escriben en el mismo nombre, y gana la última. Probar todas las combinaciones de todo: elige las que tienen tus usuarios.

## Seguridad

Una matriz multiplica todo lo que hay en el job, incluidos los errores. Un paso que publica un paquete se ejecutaría una vez por combinación. Deja la publicación en un job separado, con `needs` hacia la matriz; espera todas las combinaciones.

## Actividad guiada

`practice/m02/matrix-builds/start/matrix.yml` debería probar Stockline en Ubuntu y en Windows con Python 3.12 y 3.13, y en Ubuntu también con 3.14. Un fallo no debe cancelar los demás jobs. Alguien lo escribió, vio todo verde y cerró la tarea. Lee el archivo y responde antes de usar el verificador:

1. ¿Cuántos jobs crea?
2. ¿Cuántas combinaciones distintas prueba de verdad?

```bash
python practice/check.py m02/matrix-builds
```

```text
Checking practice/m02/matrix-builds/start/matrix.yml
problem: jobs.test.runs-on: expected ${{ matrix.os }}, found ubuntu-latest
problem: jobs.test.strategy.fail-fast: expected false, found (nothing)
problem: jobs.test.strategy.matrix.include.0.os: expected ubuntu-latest, found (nothing)
problem: jobs.test.steps.1.with.python-version: expected ${{ matrix.python }}, found 3.12
Result: 4 problem(s).
```

Repara el archivo. Después explica qué ocurriría si corrigieras `runs-on` y olvidaras `include`. Compara con la [respuesta](../answers/README.es.md#matriz-de-ejecuciones).

## Resumen

Una matriz crea un job por combinación, `exclude` quita e `include` añade. Los valores solo importan donde el job los usa. Elige `fail-fast: false` cuando quieras ver todos los fallos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Dependencias entre jobs](../job-dependencies/README.es.md) · [Siguiente: Timeouts y fallos](../timeouts-and-failures/README.es.md)
