# Tu primer workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir un workflow que ejecuta las pruebas de Stockline y encontrar su resultado en GitHub

## Prerrequisitos

[Tu repositorio de práctica](../practice-repository/README.es.md), con Stockline ya enviado a GitHub.

## Conceptos

En GitHub Actions, un archivo de pipeline se llama workflow. Es un archivo YAML dentro de la carpeta `.github/workflows`; si YAML es nuevo para ti, la guía de Git tiene [una lección breve](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/ci-cd/02-yaml-fundamentals/README.es.md). Cinco palabras bastan para leer uno:

- **Evento:** lo que lo inicia, por ejemplo un push. Está en `on`.
- **Job:** un grupo de pasos que se ejecutan en una misma máquina.
- **Runner:** esa máquina. GitHub entrega una nueva a cada job y la descarta al final.
- **Step:** un comando (`run`) o una action (`uses`).
- **Action:** un programa listo que alguien publicó para usarse como paso.

## Ejemplos

En `stockline-practice`, crea el archivo `.github/workflows/tests.yml`:

```yaml
name: Tests
on:
  push:
    branches: [main]
  pull_request:

# The job only reads the code.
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
```

El runner empieza vacío. El primer paso trae el código, el segundo instala la versión de Python, y solo entonces pueden ejecutarse las pruebas. El número largo después de `@` es el commit exacto de la action, así que nadie puede cambiar lo que se ejecuta. `permissions` limita el job a leer, y `persist-credentials: false` no deja una clave de acceso en la carpeta.

```bash
git add .github
git commit -m "ci: run the tests"
git push
```

## Resultados esperados

Abre la pestaña Actions, luego la ejecución, el job `test` y el paso "Run the tests". Una ejecución verde contiene estas líneas, entre otras:

```text
Contents: read
Image: ubuntu-26.04
Ran 9 tests in 1.101s
OK
```

Esas líneas vienen del pipeline de esta guía, que ejecutó los mismos tres pasos en GitHub el 27 de diciembre de 2026. El archivo del ejemplo se comprobó, pero no se inició en GitHub. `ubuntu-latest` es un nombre que cambia de destino, así que tu imagen puede ser otra.

## Errores comunes

Nada aparece en la pestaña Actions: comprueba el nombre de la carpeta, `.github/workflows`, y el nombre de la rama en `on`. "Invalid workflow file": YAML depende de la indentación, con espacios y nunca con tabuladores. Las pruebas no se encuentran: el paso que trae el código falta o viene después.

## Seguridad

Una action se ejecuta en la misma máquina que tu código, con el mismo acceso. Usa pocas, de quienes conozcas, y siempre con el commit completo. Define siempre `timeout-minutes`: sin él, un job atascado puede ejecutarse [hasta 6 horas](https://docs.github.com/en/actions/reference/limits).

## Actividad guiada

El archivo `practice/m00/first-workflow/start/tests.yml`, en la carpeta de la guía, parece casi igual. Tiene tres problemas. Compáralo con el ejemplo sin ejecutar nada y escribe qué causaría cada problema. Después pregunta al verificador de la guía, que solo lee el archivo:

```bash
python practice/check.py m00/first-workflow
```

Su primera respuesta es:

```text
Checking practice/m00/first-workflow/start/tests.yml
problem: missing trigger: pull_request
problem: permissions are not declared
problem: job test, step 2: the code is not on the runner yet
Result: 3 problem(s).
```

Repara el archivo hasta que no quede ningún problema. Compara con la [respuesta](../answers/README.es.md#tu-primer-workflow).

## Resumen

Un evento inicia el workflow, cada job recibe una máquina nueva, y los pasos se ejecutan en orden. Un buen primer workflow trae el código, fija las versiones, lee solo lo que necesita y tiene un límite de tiempo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tu repositorio de práctica](../practice-repository/README.es.md) · [Siguiente: Comprobar workflows localmente](../checking-workflows-locally/README.es.md)
