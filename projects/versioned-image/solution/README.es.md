# Versioned Image: solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Archivos

[`versioned-image.yml`](../../../practice/m09/versioned-image/answer/versioned-image.yml)

```yaml
name: Versioned image
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  image:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    outputs:
      version: ${{ steps.source.outputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Read the version
        id: source
        run: echo "version=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"
      - name: Build the only image of this run
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: docker build --tag stockline:candidate --build-arg VERSION="$VERSION" --build-arg REVISION="$GITHUB_SHA" --label org.opencontainers.image.source="$GITHUB_SERVER_URL/$GITHUB_REPOSITORY" .
      - name: Start it and wait until it is healthy
        run: |
          docker run --detach --name stockline --publish 127.0.0.1:8090:8090 stockline:candidate
          timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
      - name: Try one real operation
        env:
          VERSION: ${{ steps.source.outputs.version }}
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Show the log of the container
        if: failure()
        run: docker logs stockline
      - name: Remove the container
        if: always()
        run: docker rm --force --volumes stockline
      - name: Save the tested image
        run: docker save --output image.tar stockline:candidate
      - name: Keep the tested image
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: image
          path: image.tar
          if-no-files-found: error
          retention-days: 1

  publish:
    needs: image
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      packages: write
    outputs:
      image: ${{ steps.push.outputs.image }}
    steps:
      - name: Bring the tested image
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: image
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Choose a name that no other run can have
        id: name
        env:
          VERSION: ${{ needs.image.outputs.version }}
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$VERSION-${GITHUB_SHA::12}-$GITHUB_RUN_NUMBER.$GITHUB_RUN_ATTEMPT" >> "$GITHUB_OUTPUT"
      - name: Take the tested image
        run: docker load --input image.tar
      - name: Publish it and keep its digest
        id: push
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag stockline:candidate "$IMAGE"
          docker push "$IMAGE"
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "image=${IMAGE%:*}@$digest" >> "$GITHUB_OUTPUT"

  trace:
    needs: [image, publish]
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      packages: read
    env:
      IMAGE: ${{ needs.publish.outputs.image }}
      VERSION: ${{ needs.image.outputs.version }}
    steps:
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Run what was published
        run: |
          docker run --detach --name stockline --publish 127.0.0.1:8090:8090 "$IMAGE"
          timeout 60 sh -c 'until docker inspect --format "{{.State.Health.Status}}" stockline | grep -x healthy; do sleep 1; done'
      - name: Go from the container back to the commit
        run: |
          image="$(docker inspect --format '{{.Config.Image}}' stockline)"
          label="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.version"}}' stockline)"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' stockline)"
          answer="$(curl -sS -f http://127.0.0.1:8090/version)"
          [[ "$image" == *@sha256:* ]]
          echo "| Question to the container | Answer |" >> "$GITHUB_STEP_SUMMARY"
          echo "|---|---|" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which image? | $image |" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which version, by the label? | $label |" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which version, by the program? | $answer |" >> "$GITHUB_STEP_SUMMARY"
          echo "| Which commit? | $GITHUB_SERVER_URL/$GITHUB_REPOSITORY/commit/$commit |" >> "$GITHUB_STEP_SUMMARY"
          test "$answer" = "{\"version\": \"$VERSION\"}"
          test "$label $commit" = "$VERSION $GITHUB_SHA"
      - name: Remove the container
        if: always()
        run: docker rm --force --volumes stockline
```

## Verificación

```bash
python practice/check.py m09/versioned-image --answer
```

```text
Checking practice/m09/versioned-image/answer/versioned-image.yml
Result: no problem found.
```

Los tres jobs corrieron con act y un registro en nuestra propia máquina, con su dirección en lugar de `ghcr.io` y una copia a una carpeta en lugar del artefacto. Esta es la tabla de `trace`, con los números largos acortados:

```text
| Which image? | 127.0.0.1:5009/ana/stockline-practice@sha256:03a2e223... |
| Which version, by the label? | 0.2.0 |
| Which version, by the program? | {"version": "0.2.0"} |
| Which commit? | https://github.com/ana/stockline-practice/commit/ad34075b... |
```

## Decisiones

- **De dónde viene cada respuesta.** El archivo inicial llenaba la fila del commit con `$GITHUB_SHA`. Ese es el commit de la ejecución, no el de la imagen. Cuando lo ejecutamos, los tres jobs quedaron en verde y la tabla mostraba un commit perfecto, mientras el label de la imagen decía `unknown`. Ahora el valor viene del label, y solo la última línea lo compara con la ejecución.
- **El digest tiene su propia prueba.** `[[ "$image" == *@sha256:* ]]` detiene el job si alguien vuelve a poner una etiqueta en el output. La etiqueta es para personas, el digest es para máquinas.
- **Una etiqueta que no se repite.** Primero pensamos en preguntarle al registro si `0.2.0` ya existe. Pero "no existe" y "no pude preguntar" son los dos errores, y dos ejecuciones pueden preguntar en el mismo momento. El número de la ejecución y el del intento evitan la pregunta, y además llevan al log.
- **Un job separado para `trace`.** Empieza en una máquina limpia, sin el código y sin la imagen local. Si la imagen publicada estuviera incompleta o inaccesible para otros, solo un job así lo notaría.

Para la prueba de las dos horas bastan dos comandos. Pon el nombre o número de tu contenedor y después el commit que recibas:

```bash
docker inspect --format '{{json .Config.Labels}}' CONTAINER
git show COMMIT
```

## Lo que quedó fuera

La imagen no está firmada, y la versión sigue diciendo `0.2.0` en todas las imágenes hasta que alguien la suba: esa decisión pertenece a una release. `trace` corre después de la publicación, así que una imagen mala queda en el registro, sin usarse. Borrarla automáticamente exigiría un permiso que preferimos no dar.

## Extensiones

1. Puede existir para una demostración, si ningún despliegue ni documento de producción la usa. Escríbelo junto al comando. Si no puedes garantizarlo, ofrece el nombre completo de la última release.
2. Primero lista lo que está corriendo y la versión anterior de cada entorno, por digest: esas se quedan, y también las imágenes de releases. Borra imágenes viejas de commits comunes, de a pocas. Una etiqueta que parece vieja puede apuntar al digest que usa producción.
3. Una attestation firmada, verificada con el nombre del repositorio y del workflow, como en [Atestaciones de procedencia](../../../modules/m05/provenance-attestations/README.es.md). Un label es una afirmación de quien construyó; una attestation es una afirmación que otros pueden verificar.

---

[Guía](../../../docs/localized/README.es.md) · [Volver al proyecto](../README.es.md)
