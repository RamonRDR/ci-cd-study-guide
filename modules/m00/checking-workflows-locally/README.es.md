# Comprobar workflows localmente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comprobar un workflow en tu equipo y decir qué no demuestra una comprobación local

## Prerrequisitos

[Tu primer workflow](../first-workflow/README.es.md), con una ejecución verde en tu repositorio de práctica.

## Conceptos

Enviar un commit para descubrir un error de escritura lleva minutos y llena el historial de mensajes "fix ci". Muchos errores pueden encontrarse antes, en tu equipo. Hay tres tipos de comprobación local:

- **Leer las reglas de un equipo:** el verificador de esta guía pide permisos, límite de tiempo y actions fijadas. GitHub no te obliga a tenerlos.
- **Leer el lenguaje de GitHub Actions:** [actionlint](https://github.com/rhysd/actionlint/blob/main/docs/install.md) es un programa gratuito que conoce las claves, los valores y las expresiones válidas.
- **Ejecutar los comandos:** ejecuta tú cada línea de `run`, en la misma carpeta.

Ninguna inicia el workflow, así que ninguna demuestra que el evento ocurre, que el runner tiene las herramientas o que los permisos bastan. Solo una ejecución en GitHub lo demuestra.

## Ejemplos

Instala actionlint según la página oficial, por ejemplo con `winget install actionlint` en Windows o `brew install actionlint` en macOS. Los ejemplos usan la versión 1.7.12. En tu repositorio de práctica, encuentra los workflows solo:

```bash
actionlint
```

En la carpeta de la guía, el verificador lee cualquier workflow por su ruta:

```bash
python practice/check.py --file ../stockline-practice/.github/workflows/tests.yml
```

## Resultados esperados

actionlint no muestra nada cuando no encuentra nada, y su código de salida es 0. El verificador dice:

```text
Checking ../stockline-practice/.github/workflows/tests.yml
Result: no problem found.
```

En CI, esta guía ejecuta ambos en sus propios workflows y en todas las respuestas.

## Errores comunes

Confiar en una sola herramienta: cada una conoce una parte distinta. Instalar una herramienta copiando un comando de un foro: usa la página oficial. Esperar que una comprobación local encuentre un nombre de rama incorrecto en `on`: `branches: [master]` es válido y simplemente nunca se inicia en un repositorio cuya rama es `main`.

## Seguridad

Leer un workflow es seguro. Ejecutar sus comandos no siempre lo es: antes de ejecutar una línea de un archivo que no escribiste, entiende qué hace. Los pasos que publican o borran algo no deben probarse en tu equipo.

## Actividad guiada

El archivo `practice/m00/checking-workflows-locally/start/tests.yml` tiene dos jobs y tres errores. Esto es lo que cada herramienta dice sobre él, con las líneas de actionlint abreviadas:

```bash
actionlint -oneline practice/m00/checking-workflows-locally/start/tests.yml
python practice/check.py m00/checking-workflows-locally
```

```text
tests.yml:14:5: unexpected key "timeout-minute" for "job" section. expected one of ...
tests.yml:25:3: job "version" needs job "tests" which does not exist in this workflow
```

```text
Checking practice/m00/checking-workflows-locally/start/tests.yml
problem: job test: unknown key: timeout-minute
problem: job test: no timeout-minutes
problem: job version: needs a job that does not exist: tests
problem: missing command: python -m unittest discover -s tests
Result: 4 problem(s).
```

1. ¿Qué error no vio actionlint, y por qué?
2. ¿Qué tipo de comprobación local encuentra ese error sin el verificador de la guía?
3. Repara el archivo hasta que ninguno se queje. Escribe dos cosas que todavía no están demostradas.

Compara con la [respuesta](../answers/README.es.md#comprobar-workflows-localmente).

## Resumen

Comprueba las reglas, el lenguaje y los comandos en tu equipo, porque es rápido. Después di lo que falta: una comprobación local demuestra que el archivo está bien escrito, no que se ejecuta en GitHub.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tu primer workflow](../first-workflow/README.es.md) · [Siguiente: De un check fallido a la corrección](../a-failing-check/README.es.md)
