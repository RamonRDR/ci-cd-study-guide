# Instalar dependencias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Instalar versiones exactas con hashes para que cada ejecución pruebe los mismos paquetes

## Prerrequisitos

[Lint y formato](../linting-and-formatting/README.es.md), con el entorno virtual activo en `stockline-practice`.

## Conceptos

Cada job empieza sin tus paquetes y los instala de nuevo. Si la lista solo dice `psycopg`, la ejecución de hoy y la del próximo mes pueden probar código distinto. Entonces aparece un fallo en un pull request que no tiene nada que ver.

Hay tres niveles de precisión:

- **Un nombre:** recibes la versión más nueva del momento.
- **Una versión, `==3.3.10`:** fijas ese paquete, pero no los que instala junto con él.
- **Una versión y un hash para cada paquete:** pip rechaza un archivo cuyo contenido no es uno de los que registraste.

Stockline usa el tercer nivel, con dos archivos para cada grupo. Tú escribes el corto, `requirements/postgres.in`, con una línea. Una herramienta resuelve el resto y escribe `requirements/postgres.txt`. Los dos van al repositorio, y el pipeline instala solo a partir del segundo.

## Ejemplos

Esta es la única línea de `postgres.in` y, después, las primeras líneas de `postgres.txt`:

```text
psycopg[binary]==3.3.10
```

```text
psycopg==3.3.10 \
    --hash=sha256:29583a16c32c3472839df753e4297ce1b02511b3b0204d7f8e90c53de6a1d972 \
    --hash=sha256:a0c6910e905c0bf28ece8a5c6374ecacdb21c32938dc376090add4b59b433440
```

El archivo largo lo escribió [uv](https://docs.astral.sh/uv/). Solo necesitas este comando para cambiar una versión. La opción `--universal` mantiene los paquetes de Linux y de Windows en el mismo archivo:

```bash
uv pip compile --universal --python-version 3.12 --generate-hashes requirements/postgres.in -o requirements/postgres.txt
```

Todos instalan de la misma forma, en el portátil y en el job:

```bash
python -m pip install --require-hashes -r requirements/postgres.txt
```

## Resultados esperados

En un job ejecutado con act, con Python 3.12, el paso muestra, entre otras líneas:

```text
Ignoring tzdata: markers 'sys_platform == "win32"' don't match your environment
Successfully installed psycopg-3.3.10 psycopg-binary-3.3.10 typing-extensions-4.16.0
```

Pediste un paquete y recibiste tres. En Windows hay un cuarto, `tzdata`. Los cuatro están en el archivo.

## Errores comunes

Generar el archivo con `pip freeze`: registra lo que tiene tu equipo, incluso cosas que el proyecto no usa, y no escribe hashes. Editar el archivo largo a mano: cambia el corto y genera de nuevo. Instalar un paquete más en un comando separado, sin hash: ese paquete escapa de la regla.

## Seguridad

Un hash demuestra que el archivo es el que registraste. No demuestra que el archivo fuera bueno ese día. Antes de aceptar una versión nueva, lee qué cambió. La [documentación de pip](https://pip.pypa.io/en/stable/topics/secure-installs/) explica este modo y sus límites.

## Actividad guiada

Este comando comprueba todo y no instala nada:

```bash
python -m pip install --dry-run --ignore-installed --require-hashes -r requirements/postgres.txt
```

Haz cada cambio de abajo en `requirements/postgres.txt`, uno por vez. Predice si pip lo acepta, ejecuta el comando y deshazlo con `git restore requirements`:

1. Cambia `psycopg==3.3.10` por `psycopg==3.3.9` y conserva los hashes.
2. Añade la línea `idna==3.10` al final del archivo.
3. Borra el primer hash de `psycopg`, la línea que contiene `29583a16`.

Compara con la [respuesta](../answers/README.es.md#instalar-dependencias).

## Resumen

Escribe los pocos paquetes que quieres, deja que una herramienta registre cada versión y hash, e instala solo a partir de ese registro. Así, dos ejecuciones del mismo commit prueban los mismos paquetes.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Lint y formato](../linting-and-formatting/README.es.md) · [Siguiente: Caché de dependencias](../caching-dependencies/README.es.md)
