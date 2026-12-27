# Lint y formato

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Añadir una comprobación de estilo con versión fijada que falla sin cambiar el código

## Prerrequisitos

[Pruebas en el pipeline](../tests-in-the-pipeline/README.es.md), con Stockline 0.2.0 completo ya en un commit en tu repositorio de práctica.

## Conceptos

Las personas deben revisar qué hace un cambio, no dónde va un espacio. Dos programas pueden responder antes las preguntas pequeñas:

- **Linter:** lee el código sin ejecutarlo y señala errores probables, como un import que nadie usa.
- **Formateador:** reescribe el código en un estilo fijo, y nadie vuelve a discutir el estilo.

[Ruff](https://docs.astral.sh/ruff/) hace las dos cosas. Cada comando tiene un modo que cambia archivos y otro que solo responde:

| En tu equipo, para reparar | En el pipeline, para juzgar |
|---|---|
| `ruff check --fix` | `ruff check` |
| `ruff format` | `ruff format --check` |

La versión también debe ser fija. En julio de 2026, [Ruff 0.16](https://astral.sh/blog/ruff-v0.16.0) pasó de 59 a 413 reglas activas por defecto. Un pipeline que instala "la más nueva" puede quedar en rojo un día así, sin ningún cambio en el código del proyecto.

## Ejemplos

Crea un entorno virtual en `stockline-practice` e instala las herramientas en las versiones del proyecto. La próxima lección explica el último comando. En Bash:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes -r requirements/dev.txt
```

En PowerShell, solo la activación es distinta:

```powershell
.venv/Scripts/Activate.ps1
```

Después añade este job a `tests.yml`, dentro de `jobs` y al lado de `test`:

```yaml
  lint:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Look for errors
        run: ruff check
      - name: Compare the format
        run: ruff format --check
```

La configuración de Stockline es una línea, en `ruff.toml`: `line-length = 120`. Todo lo demás es el valor por defecto de la versión fijada.

## Resultados esperados

El job se ejecutó con act. Los dos últimos pasos muestran:

```text
All checks passed!
10 files already formatted
```

## Errores comunes

Dejar que el pipeline repare el código: la reparación queda en una máquina que se descarta, y la ejecución queda verde mientras la rama sigue mal. Empezar con una lista larga de reglas en un proyecto antiguo: empieza con pocas, o nadie lee el resultado. Silenciar una regla en todo el proyecto por una sola línea: Ruff acepta `# noqa: F401` en esa línea, con el motivo al lado.

## Seguridad

Un job que solo juzga necesita solo leer. Si el pipeline enviara sus reparaciones, necesitaría permiso de escritura en el repositorio, y cualquier código que se ejecuta en ese job también lo tendría.

## Actividad guiada

Primera parte. Crea el archivo `app/report.py` con este contenido, que funciona pero tiene dos problemas:

```python
import os


def total( values ):
    return sum(values)
```

Predice qué comando encuentra cada problema: `ruff check` o `ruff format --check`. Ejecuta los dos, después repara con los dos comandos de la columna izquierda y borra el archivo.

Segunda parte. El job en `practice/m03/linting-and-formatting/start/tests.yml` quedaba siempre verde, incluso con ese archivo. En la carpeta de la guía:

```bash
python practice/check.py m03/linting-and-formatting
```

```text
Checking practice/m03/linting-and-formatting/start/tests.yml
problem: missing command: python -m pip install --require-hashes -r requirements/dev.txt
problem: missing command: ruff check
problem: missing command: ruff format --check
Result: 3 problem(s).
```

Repara el archivo y explica por qué quedaba verde. Compara con la [respuesta](../answers/README.es.md#lint-y-formato).

## Resumen

El linter busca errores, y el formateador fija el estilo. En tu equipo pueden cambiar archivos. En el pipeline solo responden, con una versión fija, y la respuesta es el código de salida.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Pruebas en el pipeline](../tests-in-the-pipeline/README.es.md) · [Siguiente: Instalar dependencias](../installing-dependencies/README.es.md)
