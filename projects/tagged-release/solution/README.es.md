# Tagged Release: solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Archivos

[`release.yml`](../../../practice/m09/tagged-release/answer/release.yml)

```yaml
name: Release
on:
  push:
    tags: ["v*"]

permissions:
  contents: read

concurrency:
  group: release-${{ github.ref }}
  cancel-in-progress: false

jobs:
  candidate:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      TAG: ${{ github.ref_name }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          fetch-depth: 0
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: The commit must be in the history of main
        run: git merge-base --is-ancestor HEAD origin/main
      - name: The tag, the code and the changelog must agree
        run: python tools/check_release.py "$TAG" --notes notes.md
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package once
        run: python tools/package.py
      - name: The package must answer the version of the tag
        run: test "$(python dist/stockline.pyz --version)" = "stockline ${TAG#v}"
      - name: Write where the package came from
        working-directory: dist
        run: |
          echo "commit $GITHUB_SHA" > BUILD.txt
          echo "run $GITHUB_SERVER_URL/$GITHUB_REPOSITORY/actions/runs/$GITHUB_RUN_ID attempt $GITHUB_RUN_ATTEMPT" >> BUILD.txt
          sha256sum BUILD.txt >> SHA256SUMS
      - name: Put the notes beside the files
        run: cp notes.md dist
      - name: Keep the candidate
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: candidate
          path: dist
          if-no-files-found: error

  draft:
    needs: candidate
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: write
    env:
      GH_TOKEN: ${{ github.token }}
      GH_REPO: ${{ github.repository }}
      TAG: ${{ github.ref_name }}
    steps:
      - name: Bring the candidate
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: candidate
          path: dist
      - name: Check every file that arrived
        working-directory: dist
        run: sha256sum --check --strict SHA256SUMS
      - name: Look for a release of this tag
        id: found
        run: |
          DRAFT="$(gh release list --limit 100 --json tagName,isDraft --jq '.[] | select(.tagName == env.TAG) | .isDraft')"
          echo "draft=$DRAFT" >> "$GITHUB_OUTPUT"
      - name: Never touch a release that is public
        if: steps.found.outputs.draft == 'false'
        run: echo "::error title=Already published::$TAG is public. Correct it with a new version." && exit 1
      - name: Throw away the draft of an earlier attempt
        if: steps.found.outputs.draft == 'true'
        run: gh release delete "$TAG" --yes
      - name: Create the draft with every file
        run: gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md dist/stockline.pyz dist/BUILD.txt dist/SHA256SUMS
      - name: Bring back what GitHub received
        run: gh release download "$TAG" --dir received
      - name: It must be equal to the candidate
        run: cmp received/SHA256SUMS dist/SHA256SUMS && cd received && sha256sum --check --strict SHA256SUMS
```

## Verificación

```bash
python practice/check.py m09/tagged-release --answer
```

```text
Checking practice/m09/tagged-release/answer/release.yml
Result: no problem found.
```

Lo ejecutamos con act, con una copia a una carpeta en lugar del artefacto y un pequeño script nuestro en lugar de `gh`, que guarda "releases" en una carpeta. Así que esto demuestra el orden y las decisiones, no el permiso ni la página de GitHub. Estos fueron los casos:

| Caso | Resultado |
|---|---|
| No existe nada | En verde, un borrador con tres archivos |
| El envío falla en `SHA256SUMS` | En rojo, medio borrador |
| La misma etiqueta otra vez | En verde, el medio borrador fue reemplazado por uno completo |
| La release es pública | En rojo, y todos sus archivos quedaron iguales |
| La etiqueta está en un commit fuera de `main` | En rojo antes de construir nada |

El archivo inicial, con una release pública, la borró, creó otra con el mismo nombre, la publicó enseguida y quedó en verde. Esa fue la llamada de noviembre. El código de `gh` que leímos en diciembre de 2026 confirma que `delete` y `download` también encuentran un borrador por su etiqueta.

## Decisiones

- **Detenerse, y no comparar.** En [Releases que se pueden repetir](../../../modules/m06/repeatable-releases/README.es.md), una ejecución sobre una release pública comparaba los archivos, porque la construcción daba los mismos bytes. `BUILD.txt` tiene el número de la ejecución, así que una comparación quedaría siempre en rojo y no diría nada. Un mensaje claro es mejor.
- **Rehacer el borrador.** Nadie usa un borrador, así que borrarlo no daña a nadie, y una sola ejecución escribe todos sus archivos. Enviar solo el archivo que falta mezclaría el `BUILD.txt` de dos ejecuciones. Lo que se pierde es cualquier texto que una persona editó en el borrador: las notas pertenecen a `CHANGELOG.md`.
- **La historia de `main`.** La etiqueta es un nombre que cualquiera con acceso de escritura puede poner en cualquier commit. `git merge-base --is-ancestor HEAD origin/main` hace la única pregunta que importa: ¿este commit pasó por los pull requests?
- **Preguntarle al paquete.** `check_release.py` lee la versión en el código fuente. El paso después de construir le pregunta al archivo que ejecutarán los clientes. Lo primero trata de la intención, lo segundo del resultado.

## Lo que quedó fuera

Un administrador todavía puede borrar una release pública a mano. Un ruleset de etiquetas protege la etiqueta, y [Corregir una release](../../../modules/m06/correcting-a-release/README.es.md) lo crea. La lista de releases lee las 100 más nuevas: en un repositorio con más, sube el número. Los archivos no están firmados.

## Extensiones

1. La ejecución en rojo tiene razón. Publica una versión nueva con la corrección, y marca la página anterior para que nadie la instale. El checksum que anotó un cliente debe seguir siendo cierto, también para una versión mala.
2. Sí, solo con el commit y la versión, que son iguales en cada ejecución. Pierdes el enlace al log. Es una elección justa: un día GitHub borra las ejecuciones viejas, y el commit queda.

---

[Guía](../../../docs/localized/README.es.md) · [Volver al proyecto](../README.es.md)
