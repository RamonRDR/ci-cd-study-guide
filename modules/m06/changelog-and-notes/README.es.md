# Changelog y notas de release

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir notas que dicen al usuario qué cambió, qué puede romperse y qué hacer

## Prerrequisitos

[Una sola fuente de la versión](../one-source-of-version/README.es.md).

## Conceptos

Los commits se escriben para quien mantiene el código. Las notas se escriben para quien usa el programa y tiene cinco minutos antes de actualizar. Esa persona tiene tres preguntas:

1. ¿Qué cambió para mí?
2. ¿Qué puede dejar de funcionar?
3. ¿Qué tengo que hacer, y cuándo?

El changelog es un archivo del repositorio con una sección por versión, la más nueva arriba. [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) sugiere títulos comunes, como Added, Changed, Fixed y Security. Stockline añade "What to do" (qué hacer) para la tercera pregunta.

Las notas de release son la sección de una versión, mostrada en la página de la release. No las escribas dos veces: el pipeline recorta la sección del archivo. Así, las notas se revisaron en el mismo pull request que el código y dicen lo mismo en ambos lugares.

GitHub también puede [generar notas](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes): una lista de los pull requests integrados y de quién contribuyó. Es un buen recordatorio para ti, antes de escribir. No responde las preguntas 2 y 3.

## Ejemplos

El mismo cambio, como commit y como nota:

```text
commit: refactor(server): wrap quantities in items
note:   May break your client: /stock now answers {"items": {"BOLT-M8": 10}}.
        Before, the quantities were at the first level.
        If you read /stock, read the field items before you update.
```

Ahora recorta las notas de la 0.2.0 del changelog de Stockline, en `stockline-practice`:

```bash
python tools/check_release.py v0.2.0 --notes dist/notes.md
```

## Resultados esperados

El archivo `dist/notes.md` tiene solo la sección superior, sin su título:

```text
### Added

- Stockline can keep its data in PostgreSQL: put an address that starts with `postgresql://` in `STOCKLINE_DB` and install `requirements/postgres.txt`.

### What to do

- Nothing, if you use SQLite. The file `stockline.db` of version 0.1.0 still works, and no library is needed.
- Stockline does not copy data from SQLite to PostgreSQL. A new database starts empty.
```

"Nada" también es una respuesta, y a menudo es la que la gente busca. La frase sobre `stockline.db` se probó: un archivo escrito por la 0.1.0 fue leído y modificado por la 0.2.0. La última línea dice lo que el programa no hace, antes de que alguien lo descubra con datos reales.

## Errores comunes

Copiar la lista de commits: quien lee tiene que adivinar qué importa. "Varias correcciones y mejoras": dice que algo cambió y esconde qué. Poner la ruptura al final, después de diez elementos pequeños: va primero o en negrita. Dejar las notas para el día de la release: escribe cada línea en el pull request que hace el cambio, mientras lo recuerdas.

## Seguridad

Las notas son públicas. Cuando corriges una vulnerabilidad, di qué versiones están afectadas y cuál es segura, pero no des una receta para explotarla. Nunca copies en ellas el nombre de un cliente, una dirección interna o una línea de log con datos.

## Actividad guiada

Estos son los commits desde la 0.2.0, inventados para esta actividad:

```text
feat(server): list movements with GET /movements, newest first
refactor(server): wrap quantities in items
fix(server): answer 503 in /health when the database cannot be read
test: cover the largest movement
ci: cache pip downloads
```

1. Decide la versión y qué commits no deben aparecer en las notas.
2. En `stockline-practice`, en una rama nueva, escribe la sección nueva al principio de `CHANGELOG.md`, con la fecha de hoy en la forma `2026-12-27`. Responde las tres preguntas.
3. Predice qué dice ahora `check_release.py` con tu etiqueta nueva y ejecútalo con `--notes notes.md`. Cambia lo que falta y ejecútalo otra vez.

Estos cambios no existen en el código, así que no los publiques. Termina con `git restore .` y borra `notes.md`. Compara con la [respuesta](../answers/README.es.md#changelog-y-notas-de-release).

## Resumen

Escribe cada nota en el pull request de su cambio, para quien va a actualizar: qué cambió, qué puede romperse y qué hacer. El pipeline copia esa sección a la release y nunca la escribe por ti.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Una sola fuente de la versión](../one-source-of-version/README.es.md) · [Siguiente: Una release desde una etiqueta](../release-from-a-tag/README.es.md)
