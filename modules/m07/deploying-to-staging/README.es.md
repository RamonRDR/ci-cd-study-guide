# Despliegue en staging

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Desplegar una imagen por digest en un staging desechable y registrar qué se está ejecutando

## Prerrequisitos

[Entornos y aprobación](../environments-and-approval/README.es.md), con los entornos `staging` y `production`, e `image.yml` publicando desde `main`, como en [Etiquetas, digests y labels](../../m05/tags-digests-and-labels/README.es.md).

## Conceptos

Staging es el lugar donde una versión se ejecuta antes de producción, con la misma imagen y otra configuración. Un buen despliegue en staging responde dos preguntas, hoy y dentro de tres meses.

**¿Qué imagen?** El job que publica conoce el digest, así que entrega el nombre completo, `ghcr.io/ana/stockline-practice@sha256:...`, como output. El job siguiente lo recibe, y nadie copia nada. Con la etiqueta `main`, otro push podría cambiar la imagen entre los dos jobs.

**¿Qué se está ejecutando?** Pregunta al contenedor, no al workflow. Lo que pidió el archivo y lo que se ejecuta pueden ser diferentes, y solo lo segundo importa cuando algo se rompe. Registra tres cosas:

- el digest, que dice exactamente qué imagen es;
- la versión, que las personas entienden;
- el commit, que viene del label `revision` y lleva al código.

GitHub también guarda su propio registro. Un job con `environment` crea un deployment, y la página [Deployments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/view-deployment-history) del repositorio los muestra. Ese registro tiene el commit de la ejecución y no conoce tu digest, así que necesitas los dos.

## Ejemplos

En una rama nueva, cambia `image.yml` en tres lugares. Primero, el job `publish` recibe un output, antes de sus `steps`:

```yaml
    outputs:
      image: ${{ steps.digest.outputs.image }}
```

Segundo, su último paso recibe un `id` y una línea más al final:

```yaml
      - name: Move the tag main and record the digest
        id: digest
        env:
          IMAGE: ${{ steps.name.outputs.image }}
        run: |
          docker tag "$IMAGE" "${IMAGE%:*}:main"
          docker push "${IMAGE%:*}:main"
          digest="$(docker buildx imagetools inspect "$IMAGE" --format '{{.Manifest.Digest}}')"
          echo "Published: ${IMAGE%:*}@$digest" >> "$GITHUB_STEP_SUMMARY"
          echo "image=${IMAGE%:*}@$digest" >> "$GITHUB_OUTPUT"
```

Tercero, un job nuevo al final del archivo:

```yaml
  staging:
    needs: publish
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      contents: read
      packages: read
    environment: staging
    concurrency:
      group: stockline-staging
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ needs.publish.outputs.image }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Put the image to run
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Record what is running
        run: |
          container="$(docker compose ps --quiet api)"
          image="$(docker inspect --format '{{.Config.Image}}' "$container")"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$container")"
          version="$(curl -sS -f http://127.0.0.1:8090/version)"
          echo "### Running in staging" >> "$GITHUB_STEP_SUMMARY"
          echo "- Image: $image" >> "$GITHUB_STEP_SUMMARY"
          echo "- Commit: $commit" >> "$GITHUB_STEP_SUMMARY"
          echo "- Version: $version" >> "$GITHUB_STEP_SUMMARY"
      - name: Show the log of the container
        if: failure()
        run: docker compose logs
      - name: Remove the container and its data
        if: always()
        run: docker compose down --volumes
```

El checkout está aquí por `compose.yaml`, no para construir. `packages: read` basta para descargar la imagen. Este staging es un contenedor dentro del runner: existe unos segundos, empieza con el inventario vacío y no tiene dirección en internet.

## Resultados esperados

El workflow se ejecutó con act y un registry en nuestro propio equipo, con su dirección en lugar de `ghcr.io` y copias en lugar del artefacto. Este es el resumen del job, con los números largos acortados:

```text
### Running in staging
- Image: 127.0.0.1:5007/ana/stockline-practice@sha256:e30044e294ba...
- Commit: a9b82ce498d3...
- Version: {"version": "0.2.0"}
```

El digest es el mismo que `publish` escribió en su resumen. Compara los dos en tu ejecución y después busca el despliegue en la página Deployments, que act no tiene.

## Errores comunes

Poner `STOCKLINE_IMAGE` solo en el paso que arranca: `docker compose down` lee el mismo archivo, también necesita la variable, y la limpieza falla. Dar al entorno una `url` con `127.0.0.1`: el enlace abre el equipo de quien hace clic, no el runner. Construir otra vez la imagen en este job porque "el código ya está aquí": staging aprobaría una imagen que nadie publicó.

## Seguridad

El job que despliega solo puede leer. Si también tuviera `packages: write`, un error en él podría reemplazar la imagen que debe probar. Nunca copies datos reales de producción a staging: allí los ven más personas y más programas.

## Actividad guiada

`practice/m07/deploying-to-staging/start/image.yml` también despliega, y está verde la mayoría de los días. En la carpeta de la guía:

```bash
python practice/check.py m07/deploying-to-staging
```

```text
Checking practice/m07/deploying-to-staging/start/image.yml
problem: missing command: docker compose up --detach --wait --wait-timeout 60
problem: jobs.publish.outputs.image: expected ${{ steps.digest.outputs.image }}, found (nothing)
problem: jobs.staging.permissions: expected {"contents": "read", "packages": "read"}, found {"contents": "read", "packages": "write"}
problem: jobs.staging.environment: expected staging, found (nothing)
problem: jobs.staging.env.STOCKLINE_IMAGE: expected ${{ needs.publish.outputs.image }}, found ghcr.io/ana/stockline-practice:main
problem: jobs.staging.steps.5.if: expected always(), found (nothing)
Result: 6 problem(s).
```

1. Dos cambios llegan a `main` con un minuto de diferencia. Describe cómo el staging del primero puede probar la imagen del segundo. ¿Qué dice la página de la ejecución?
2. Sin `--wait`, ¿qué paso queda en rojo cuando el programa tarda cinco segundos en arrancar?
3. ¿En qué lugar de GitHub no aparece este despliegue?

Repara el archivo y compara con la [respuesta](../answers/README.es.md#despliegue-en-staging).

## Resumen

El job que publica entrega el digest al job que despliega. Arranca exactamente esa imagen, espera hasta que esté sana, pregunta al contenedor qué se ejecuta, registra digest, versión y commit, y limpia.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Entornos y aprobación](../environments-and-approval/README.es.md) · [Siguiente: Comprobaciones después del despliegue](../checks-after-deployment/README.es.md)
