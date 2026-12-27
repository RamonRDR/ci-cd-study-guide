# Releases que se pueden repetir

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Hacer que una release que falló a mitad pueda ejecutarse otra vez con seguridad

## Prerrequisitos

[Promover el mismo artefacto](../promoting-the-same-artifact/README.es.md), con el workflow `release.yml` de [Una release desde una etiqueta](../release-from-a-tag/README.es.md). Los grupos de una ejecución están en [Concurrencia](../../m02/concurrency/README.es.md).

## Conceptos

Una release es una secuencia: crear la página, enviar un archivo, enviar otro, publicar. La red puede fallar entre dos pasos cualesquiera. Lo que queda es una release a medias, y la reacción natural es pulsar "Re-run jobs". Una repetición usa [el mismo commit y la misma etiqueta](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs), pero no borra lo que dejó el primer intento.

Un paso seguro no dice "crea". Dice "asegúrate de que existe" y mira antes de actuar:

| Qué existe para esta etiqueta | Qué hace la ejecución |
|---|---|
| Nada | Crea el borrador y envía los archivos |
| Un borrador, completo o no | Envía todos los archivos otra vez |
| Una release publicada con los mismos archivos | Nada, y termina verde |
| Una release publicada con otros archivos | No cambia nada, y termina en rojo |

El borrador es el espacio donde repetir no cuesta nada. Después de la publicación, las personas pueden tener ya el archivo, así que no debe cambiar. GitHub puede garantizarlo: con las [releases inmutables](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases), los archivos y la etiqueta de una release publicada quedan bloqueados, mientras que el título y las notas todavía se pueden editar.

## Ejemplos

En `release.yml`, añade esto en el nivel de `on` y `jobs`:

```yaml
concurrency:
  group: release-${{ github.ref }}
  cancel-in-progress: false
```

Dos ejecuciones de la misma etiqueta ahora se esperan, y ninguna se corta a la mitad. Dos etiquetas distintas no se esperan. Después, reemplaza el job `release`:

```yaml
  release:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      contents: write
    env:
      GH_TOKEN: ${{ github.token }}
      GH_REPO: ${{ github.repository }}
      TAG: ${{ github.ref_name }}
    steps:
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: Check the files that arrived
        working-directory: dist
        run: sha256sum --check SHA256SUMS
      - name: Look at what already exists
        id: state
        run: |
          DRAFT="$(gh release list --limit 100 --json tagName,isDraft --jq '.[] | select(.tagName == env.TAG) | .isDraft')"
          echo "draft=$DRAFT" >> "$GITHUB_OUTPUT"
      - name: Create the draft only if nothing exists
        if: steps.state.outputs.draft == ''
        run: gh release create "$TAG" --verify-tag --draft --title "Stockline $TAG" --notes-file dist/notes.md
      - name: Put every file in the draft
        if: steps.state.outputs.draft != 'false'
        run: gh release upload "$TAG" dist/stockline.pyz dist/SHA256SUMS --clobber
      - name: A published release must have the same files
        if: steps.state.outputs.draft == 'false'
        run: |
          gh release download "$TAG" --pattern stockline.pyz --pattern SHA256SUMS --dir published
          cmp published/SHA256SUMS dist/SHA256SUMS
          cmp published/stockline.pyz dist/stockline.pyz
```

¿Por qué no `gh release view "$TAG"`? Termina con error cuando la release no existe y también cuando falla la red, y los dos casos necesitan respuestas distintas. La lista da un texto vacío solo cuando pudo mirar y no encontró nada entre las 100 releases más nuevas. El valor va a una variable antes de `echo`, porque un error dentro de `echo "$( )"` no detendría el paso.

## Resultados esperados

Las dos versiones del workflow se ejecutaron con act y con nuestro pequeño script en lugar de `gh`, que copia el comportamiento que leímos en el código de `gh` 2.89.0. Hicimos que el script fallara al enviar `SHA256SUMS` y ejecutamos todo otra vez. Esto es lo que quedó:

```text
release.yml of the lesson "A Release from a Tag"
  first run, red:    draft v0.2.0 with stockline.pyz
  second run, green: draft v0.2.0 with stockline.pyz
                     draft v0.2.0 with stockline.pyz and SHA256SUMS
release.yml of this lesson
  first run, red:    draft v0.2.0 with stockline.pyz
  second run, green: draft v0.2.0 with stockline.pyz and SHA256SUMS
```

Con `--draft`, `gh release create` no busca un borrador anterior, así que la primera versión deja dos con el mismo nombre. Uno está incompleto, y una persona cansada puede publicar justo ese.

Después de marcar el borrador como publicado, una tercera ejecución terminó en verde sin modificarlo. act no hace que dos ejecuciones se esperen, así que el grupo viene de la documentación. Con otro checksum en la página, la tercera ejecución terminó en rojo. Lo mismo ocurrió con la lista correcta y un paquete modificado o ausente, y por eso el paso compara los dos archivos. Este es el primer caso:

```text
published/SHA256SUMS dist/SHA256SUMS differ: byte 1, line 1
```

## Errores comunes

Esconder con `|| true` el error de un archivo que ya existe: un fallo real también queda verde. Usar `--clobber` en una release publicada: borra el archivo antes de enviar el nuevo, así que un fallo deja el lugar vacío. Esperar demasiado: una ejecución se puede repetir [durante 30 días](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs) después de la primera.

## Seguridad

Para bloquear lo que publicas, abre Settings, busca la sección Releases y activa [Enable release immutability](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/prevent-release-changes). Solo vale para las releases publicadas desde ese momento, así que tu v0.2.0 no queda bloqueada. GitHub también firma una declaración con la etiqueta, el commit y los archivos, y `gh release verify` la comprueba. Estas reglas se leyeron en diciembre de 2026 y no se probaron aquí.

## Actividad guiada

`practice/m06/repeatable-releases/start/release.yml` fue "mejorado" por alguien, y mira el estado sin usarlo. En la carpeta de la guía:

```bash
python practice/check.py m06/repeatable-releases
```

```text
Checking practice/m06/repeatable-releases/start/release.yml
problem: concurrency.group: expected release-${{ github.ref }}, found release
problem: concurrency.cancel-in-progress: expected false, found true
problem: jobs.release.steps.3.if: expected steps.state.outputs.draft == '', found (nothing)
problem: jobs.release.steps.4.if: expected steps.state.outputs.draft != 'false', found (nothing)
problem: jobs.release.steps.4.run: expected gh release upload "$TAG" dist/stockline.pyz dist/SHA256SUMS --clobber, found gh release upload "$TAG" dist/stockline.pyz dist/SHA256SUMS
problem: jobs.release.steps.5.if: expected steps.state.outputs.draft == 'false', found (nothing)
Result: 6 problem(s).
```

Predice qué queda en cada caso, con el archivo inicial y con el corregido:

1. La etiqueta v0.2.1 llega mientras la release de v0.2.0 está enviando sus archivos.
2. El borrador tiene uno de los dos archivos, y alguien ejecuta el job otra vez.
3. La release se publicó ayer, y alguien ejecuta el job otra vez por error.

Compara con la [respuesta](../answers/README.es.md#releases-que-se-pueden-repetir).

## Resumen

Mira lo que existe, haz solo lo que falta y nunca cambies lo publicado. Trabaja en un borrador, una ejecución a la vez por etiqueta, y un fallo a la mitad cuesta solo una ejecución más.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Promover el mismo artefacto](../promoting-the-same-artifact/README.es.md) · [Siguiente: Corregir una release](../correcting-a-release/README.es.md)
