# Cobertura e informes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar la cobertura de una ejecución y explicar qué no demuestra un porcentaje mínimo

## Prerrequisitos

[Contenedores de servicio](../service-containers/README.es.md), con el entorno virtual activo y `requirements/dev.txt` instalado.

## Conceptos

La cobertura dice qué líneas se ejecutaron mientras corrían las pruebas. Es útil en una dirección: una línea que nunca se ejecutó seguro que no se probó. Lo contrario no es cierto. Una línea que se ejecutó puede tener un resultado incorrecto que ninguna prueba miró.

En el pipeline, separa dos cosas:

- **El informe** es para las personas. Pon la tabla en el resumen de la ejecución y guarda las páginas detalladas como artefacto.
- **El mínimo** es para el código de salida. `coverage report --fail-under=80` termina con código 2 cuando el total es menor. Detecta que un trozo grande de código llegó sin pruebas, y poco más.

Escribe el informe antes de exigir el mínimo. Cuando el mínimo falla, el informe es lo que lo explica. Cómo diseñar pruebas que miren los resultados es tema de la [guía de Pruebas de Software](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m07/what-coverage-misses/README.es.md).

## Ejemplos

Crea `.github/workflows/coverage.yml` en tu repositorio de práctica:

```yaml
name: Coverage
on:
  pull_request:

permissions:
  contents: read

jobs:
  coverage:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/dev.txt
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Run the tests and measure
        run: python -W error -m coverage run --source app -m unittest discover -s tests
      - name: Write the reports
        if: ${{ !cancelled() }}
        run: |
          coverage report --format=markdown >> "$GITHUB_STEP_SUMMARY"
          coverage html
      - name: Keep the detailed pages
        if: ${{ !cancelled() }}
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: coverage
          path: htmlcov
      - name: Require the minimum
        run: coverage report --fail-under=80
```

`--source app` deja las pruebas fuera de la cuenta, porque siempre se ejecutan y subirían el número. La condición `!cancelled()`, del módulo anterior, escribe el informe también cuando una prueba falla.

## Resultados esperados

`coverage report -m` muestra en tu equipo los mismos números del resumen, y también las líneas que no se ejecutaron:

```text
Name              Stmts   Miss  Cover   Missing
-----------------------------------------------
app/__init__.py       1      0   100%
app/server.py        69     13    81%   56, 72-89, 93
app/stock.py         42      3    93%   39, 47-49
-----------------------------------------------
TOTAL               112     16    86%
```

La lista es más útil que el porcentaje. Las líneas 47 a 49 de `stock.py` abren PostgreSQL, y el job `postgres` las prueba en otra ejecución. Las líneas 72 a 89 de `server.py` inician el servidor real, y ninguna prueba de esta carpeta hace eso. El job se ejecutó con act sin el paso de subida, que solo se comprobó en la documentación de la action.

## Errores comunes

Exigir 100%: la gente escribe pruebas que ejecutan líneas y no comprueban nada. Subir el mínimo en el mismo pull request que quita código: el número cambia sin ninguna prueba nueva. Comparar el porcentaje de dos proyectos: cada uno cuenta cosas distintas.

## Seguridad

Las páginas detalladas contienen tu código fuente, y en un repositorio público una persona con sesión iniciada puede descargar el artefacto. Tampoco necesitas un servicio externo ni su token para tener un informe: el resumen de la ejecución basta para empezar.

## Actividad guiada

En `stockline-practice`, en una rama limpia, mide una vez y anota el total:

```bash
coverage run --source app -m unittest discover -s tests
coverage report
```

1. En `tests/test_stock.py`, borra la prueba `test_simultaneous_withdrawals_never_go_below_zero`. En `app/stock.py`, borra la línea que empieza con `connection.execute("LOCK TABLE`, que contiene el bloqueo de las dos bases.
2. Predice el nuevo total y el color del job. Después mide de nuevo.
3. Recupera solo la prueba con `git restore tests` y ejecuta las pruebas cinco veces. ¿Qué muestra que el porcentaje no mostró?

Termina con `git restore .` y compara con la [respuesta](../answers/README.es.md#cobertura-e-informes).

## Resumen

Publica el informe donde la gente mira, usa el mínimo solo como alarma y lee las líneas que nunca se ejecutaron. El porcentaje cuenta líneas que se ejecutaron, no promesas que se comprobaron.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Contenedores de servicio](../service-containers/README.es.md) · [Siguiente: Checks obligatorios](../required-checks/README.es.md)
