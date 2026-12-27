# Una sola fuente de la versión

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Detener una release cuando la etiqueta, el código y el changelog no coinciden

## Prerrequisitos

[Elegir una versión](../choosing-a-version/README.es.md) y el repositorio de práctica con el ruleset de [Checks obligatorios](../../m03/required-checks/README.es.md).

## Conceptos

El mismo número aparece en varios lugares: la etiqueta, el código, el changelog, el paquete, el label de la imagen. Si las personas lo escriben en cada uno, un día no coinciden. Entonces un archivo llamado 0.3.0 responde "0.2.0", y nadie sabe qué se está ejecutando.

Da un papel a cada lugar:

- **Una fuente:** en Stockline, `__version__` en `app/__init__.py`. Cambia en un pull request, así que alguien la revisa.
- **Copias hechas por un programa:** el paquete contiene `app`, así que lleva el número consigo. El `VERSION` de la imagen también debe leerse del código, nunca escribirse a mano.
- **Lugares que escribe una persona:** la etiqueta y el changelog. Un programa no puede inventarlos, pero puede compararlos con la fuente y detenerse.

Algunas herramientas hacen lo contrario y toman el número de la etiqueta. También funciona. Lo que no funciona es tener dos fuentes.

## Ejemplos

Stockline tiene un pequeño programa para esto, `tools/check_release.py`, y un `CHANGELOG.md`. Si tu repositorio de práctica no los tiene, crea una rama y copia el proyecto otra vez, con el comando de [Pruebas en el pipeline](../../m03/tests-in-the-pipeline/README.es.md). En `stockline-practice`, pregunta tres veces:

```bash
python tools/check_release.py v0.2.0
python tools/check_release.py v0.3.0
python tools/check_release.py 0.2.0
```

En un workflow que empieza por una etiqueta, la etiqueta viene de GitHub, por `env`:

```yaml
      - name: The tag, the code and the changelog must agree
        env:
          TAG: ${{ github.ref_name }}
        run: python tools/check_release.py "$TAG"
```

`github.ref_name` es el nombre corto, `v0.2.0`. `github.ref` es el largo, `refs/tags/v0.2.0`, y el programa lo rechaza.

## Resultados esperados

El primer comando termina con código 0 y los otros dos con código 1, en un equipo Linux:

```text
v0.2.0: the tag, the code and the changelog agree
release stopped: the tag says 0.3.0, but app/__init__.py says 0.2.0 and the top of CHANGELOG.md says 0.2.0
release stopped: the tag must be like v0.2.0, found '0.2.0'
```

El mensaje nombra cada lugar que no coincide. Solo con "error de versión", la siguiente persona tendría que abrir tres archivos.

## Errores comunes

Dejar que el pipeline cambie el número y haga push de un commit: `main` rechaza un push directo, y el commit probado deja de ser el publicado. Comprobar al final, cuando el paquete ya existe: hazlo primero, porque tarda menos de un segundo. Crear la etiqueta antes de integrar el pull request que sube el número: la comprobación la detiene, y te queda una etiqueta incorrecta por borrar.

## Seguridad

El nombre de una etiqueta es un texto que alguien eligió. Pásalo por `env` y entre comillas, nunca con `${{ }}` en medio de un comando. El programa además acepta una sola forma, una `v` y tres números.

## Actividad guiada

Un equipo escribió `practice/m06/one-source-of-version/start/release-check.yml`. Durante meses estuvo siempre verde y, aun así, la etiqueta v0.3.0 entregó un programa que dice 0.2.0. En la carpeta de la guía:

```bash
python practice/check.py m06/one-source-of-version
```

```text
Checking practice/m06/one-source-of-version/start/release-check.yml
problem: on.push.tags: expected ["v*"], found (nothing)
problem: on.push.branches: expected (nothing), found ["main"]
problem: jobs.check.steps.2.env.TAG: expected ${{ github.ref_name }}, found (nothing)
Result: 3 problem(s).
```

1. ¿De dónde saca el archivo inicial su `TAG`, y qué compara en realidad?
2. ¿Qué desacuerdo puede encontrar todavía ese archivo?
3. Repáralo. ¿Por qué la comprobación debe ir antes del paquete?

Compara con la [respuesta](../answers/README.es.md#una-sola-fuente-de-la-versión).

## Resumen

Un lugar es dueño del número, los programas lo copian y una comprobación compara lo que escriben las personas. Una comprobación necesita dos valores independientes: si ambos vienen del mismo archivo, siempre está verde.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Elegir una versión](../choosing-a-version/README.es.md) · [Siguiente: Changelog y notas de release](../changelog-and-notes/README.es.md)
