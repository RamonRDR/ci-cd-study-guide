# Una release desde una etiqueta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Publicar una release desde una etiqueta con los archivos que el pipeline probó

## Prerrequisitos

[Changelog y notas de release](../changelog-and-notes/README.es.md), con `tools/check_release.py` y `CHANGELOG.md` en la `main` de tu repositorio de práctica. La guía de Git muestra [una release hecha a mano](https://github.com/RamonRDR/git-study-guide/blob/v1.0.0/github/07-tags-and-releases/README.es.md).

## Conceptos

Una release hecha a mano depende de lo que hay en el portátil de una persona: un archivo que no se incluyó en un commit, un paquete viejo en `dist`, una prueba que se omitió. En esta lección, una persona solo decide el momento, con una etiqueta. El pipeline hace el resto a partir de ese commit.

El workflow tiene dos jobs, porque necesitan permisos distintos:

- **`package`** ejecuta el código del proyecto: la comprobación de la versión, las pruebas y la construcción. Solo puede leer.
- **`release`** tiene `contents: write`, necesario para crear una release. No descarga el código ni lo ejecuta. Recibe los archivos terminados y publica esos mismos.

La release empieza como borrador (draft), que solo ven las personas con acceso de escritura. Alguien lee la página y entonces la publica.

## Ejemplos

En una rama nueva de `stockline-practice`, crea `.github/workflows/release.yml`:

```yaml
name: Release
on:
  push:
    tags: ["v*"]

permissions:
  contents: read

jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: The tag, the code and the changelog must agree
        env:
          TAG: ${{ github.ref_name }}
        run: python tools/check_release.py "$TAG" --notes dist/notes.md
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package once
        run: python tools/package.py
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: release
          path: dist
          if-no-files-found: error

  release:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: write
    steps:
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: Check the files that arrived
        working-directory: dist
        run: sha256sum --check SHA256SUMS
      - name: Create the draft with every file
        env:
          GH_TOKEN: ${{ github.token }}
          GH_REPO: ${{ github.repository }}
          TAG: ${{ github.ref_name }}
        run: gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md dist/stockline.pyz dist/SHA256SUMS
```

`gh` es el comando de GitHub y ya está en el runner. Lee el token y el repositorio de `GH_TOKEN` y `GH_REPO`. Con `--verify-tag`, se detiene si la etiqueta no existe; sin eso, `gh` crea por su cuenta la etiqueta que falta, en el último commit de `main`.

Integra el archivo en `main` con un pull request. Después, haz tu primera release:

```bash
git switch main
git pull
python tools/check_release.py v0.2.0
git tag -a v0.2.0 -m "Stockline 0.2.0"
git push origin v0.2.0
```

Cuando la ejecución esté verde, abre Releases en la página del repositorio, lee el borrador, edítalo y elige "Publish release".

## Resultados esperados

Los comandos se ejecutaron con act y una etiqueta v0.2.0. Se reemplazaron dos cosas: la subida y la descarga del artefacto, por una copia a una carpeta, y `gh`, por un pequeño script nuestro que guarda la "release" en una carpeta. Así que esto prueba el orden y los archivos, no el permiso ni la página de GitHub:

```text
[Release/package]   | v0.2.0: the tag, the code and the changelog agree
[Release/package]   | Ran 9 tests in 1.088s
[Release/package]   | c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390  stockline.pyz
[Release/release]   | stockline.pyz: OK
[Release/release]   Success - Main Create the draft with every file
```

Si tu código es Stockline 0.2.0 sin cambios, tu `SHA256SUMS` tiene el mismo número. Compáralo en la página de la release.

## Errores comunes

Enviar todas las etiquetas locales con `git push --tags`: también van las viejas, y con más de tres a la vez GitHub [no inicia nada](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#push). Crear la etiqueta en tu rama, antes del merge: el commit publicado no es el de `main`. Esperar que una release publicada por el workflow inicie otro workflow: lo que se hace con `GITHUB_TOKEN` no inicia ninguna ejecución, con pocas excepciones.

## Seguridad

Una etiqueta puede apuntar a un commit que nadie revisó. Por eso las pruebas se ejecutan otra vez aquí, y por eso el job que puede escribir no ejecuta código del proyecto. Quien puede enviar una etiqueta puede iniciar una release, así que la última lección de este módulo protege las etiquetas.

## Actividad guiada

Otro equipo escribió `practice/m06/release-from-a-tag/start/release.yml`. También crea una release con el paquete. En la carpeta de la guía:

```bash
python practice/check.py m06/release-from-a-tag
```

```text
Checking practice/m06/release-from-a-tag/start/release.yml
problem: permissions: expected {"contents": "read"}, found {"contents": "write"}
problem: jobs.release.permissions: expected {"contents": "write"}, found (nothing)
problem: jobs.release.needs: expected package, found (nothing)
problem: jobs.release.steps.0.uses: expected actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333, found actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
problem: jobs.release.steps.1.run: expected sha256sum --check SHA256SUMS, found (nothing)
problem: jobs.release.steps.2.run: expected gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md dist/stockline.pyz dist/SHA256SUMS, found python tools/package.py
Result: 6 problem(s).
```

Predice qué reciben los usuarios en cada caso, con el archivo inicial:

1. La etiqueta apunta a un commit con una prueba que falla.
2. La etiqueta es v0.3.0, y el código todavía dice 0.2.0.
3. Todo está bien. ¿El archivo publicado es el que guardó el job `package`?

Repara el archivo y compara con la [respuesta](../answers/README.es.md#una-release-desde-una-etiqueta).

## Resumen

Una persona envía la etiqueta. Un job comprueba, prueba y construye con acceso de lectura. Otro recibe esos archivos, con permiso de escritura, y deja un borrador para que una persona lo publique.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Changelog y notas de release](../changelog-and-notes/README.es.md) · [Siguiente: Promover el mismo artefacto](../promoting-the-same-artifact/README.es.md)
