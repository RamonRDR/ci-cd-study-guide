# Controlled Deployment: solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Archivos

[`deploy.yml`](../../../practice/m09/controlled-deployment/answer/deploy.yml)

```yaml
name: Deploy
run-name: Deploy ${{ inputs.version }}
on:
  workflow_dispatch:
    inputs:
      digest:
        description: Digest of the published image, sha256 and 64 characters
        type: string
        required: true
      version:
        description: Version that this image must answer, like 0.2.1
        type: string
        required: true

permissions:
  contents: read

jobs:
  request:
    runs-on: ubuntu-latest
    timeout-minutes: 2
    outputs:
      image: ${{ steps.image.outputs.image }}
    steps:
      - name: Refuse a request with another form
        env:
          DIGEST: ${{ inputs.digest }}
          VERSION: ${{ inputs.version }}
        run: |
          [[ "$DIGEST" =~ ^sha256:[0-9a-f]{64}$ && "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
      - name: Name the image
        id: image
        env:
          DIGEST: ${{ inputs.digest }}
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}@$DIGEST" >> "$GITHUB_OUTPUT"

  staging:
    needs: request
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
      STOCKLINE_IMAGE: ${{ needs.request.outputs.image }}
      VERSION: ${{ inputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Start with the version that people use today
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Record a delivery with it
        run: |
          curl -sS -f http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
      - name: Put the new version
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Rehearse the way back
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
          VERSION: ${{ vars.CURRENT_VERSION }}
        run: docker compose up --detach --wait --wait-timeout 60 && python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: The delivery must still be there
        run: |
          curl -sS -f http://127.0.0.1:8090/stock | grep -F '"BOLT-M8": 10'
      - name: Show the log of the container
        if: failure()
        run: docker compose logs
      - name: Remove the container and its data
        if: always()
        run: docker compose down --volumes

  production:
    needs: [request, staging]
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      contents: read
      packages: read
    environment: production
    concurrency:
      group: stockline-production
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ needs.request.outputs.image }}
      VERSION: ${{ inputs.version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Start with the version that people use today
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Record a delivery with it
        run: |
          curl -sS -f http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 10}'
      - name: Put the new version
        id: new
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Go back if the new version is not good
        if: failure() && steps.new.outcome != 'skipped'
        env:
          STOCKLINE_IMAGE: ${{ vars.CURRENT_IMAGE }}
          VERSION: ${{ vars.CURRENT_VERSION }}
        run: docker compose up --detach --wait --wait-timeout 60 && python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Record what is running
        if: ${{ !cancelled() }}
        run: |
          container="$(docker compose ps --quiet api)"
          image="$(docker inspect --format '{{.Config.Image}}' "$container")"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$container")"
          version="$(curl -sS -f http://127.0.0.1:8090/version)"
          echo "### Running in production" >> "$GITHUB_STEP_SUMMARY"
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

[`rollback.yml`](../../../practice/m09/controlled-deployment/answer/rollback.yml)

```yaml
name: Rollback
run-name: Roll back production
on:
  workflow_dispatch:
    inputs:
      reason:
        description: What the users see, in one sentence
        type: string
        required: true

permissions:
  contents: read

jobs:
  production:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    permissions:
      contents: read
      packages: read
    environment: production
    concurrency:
      group: stockline-production
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ vars.PREVIOUS_IMAGE }}
      VERSION: ${{ vars.PREVIOUS_VERSION }}
    steps:
      - name: The previous image must have a digest
        run: |
          [[ "$STOCKLINE_IMAGE" =~ @sha256:[0-9a-f]{64}$ ]]
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Put the previous version
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
      - name: Write the reason
        env:
          REASON: ${{ inputs.reason }}
        run: echo "Rolled back by $GITHUB_ACTOR. Reason - $REASON" >> "$GITHUB_STEP_SUMMARY"
      - name: Record what is running
        if: ${{ !cancelled() }}
        run: |
          container="$(docker compose ps --quiet api)"
          image="$(docker inspect --format '{{.Config.Image}}' "$container")"
          commit="$(docker inspect --format '{{index .Config.Labels "org.opencontainers.image.revision"}}' "$container")"
          version="$(curl -sS -f http://127.0.0.1:8090/version)"
          echo "### Running in production" >> "$GITHUB_STEP_SUMMARY"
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

## Verificación

```bash
python practice/check.py m09/controlled-deployment --answer
```

```text
Checking practice/m09/controlled-deployment/answer/deploy.yml, practice/m09/controlled-deployment/answer/rollback.yml
Result: no problem found.
```

Ejecutamos los archivos con act, Compose y un registro en nuestra propia máquina en lugar de `ghcr.io`. act no conoce aprobaciones, entornos ni concurrencia, así que esas partes vienen de la documentación y tu propia ejecución debe mostrarlas. Le dimos las variables a mano.

| Caso | Resultado |
|---|---|
| Versión buena | En verde, y después del ensayo el stock seguía con 10 tornillos |
| Digest escrito como `main` | En rojo en `request`, no empezó nada más |
| Versión mala | En rojo en `staging`, `production` no empezó |
| Versión mala, solo `production` | Volvió en 6,4 segundos, el resumen dice 0.2.0, el job queda en rojo |
| Lo mismo con el archivo inicial | En rojo, y la 0.2.1 mala se quedó |
| `rollback.yml` | En verde, con el motivo en el resumen |

Esto detuvo la versión mala. Estaba sana y tenía el número correcto:

```text
deployment refused: the movement of -1 unit was refused: 409 {'error': 'only 1 in stock'}
```

## Decisiones

- **Un ensayo que solo inicia no es un ensayo.** El archivo inicial cambiaba `VERSION` pero no la imagen, así que "volvía" a la versión nueva y mostraba un mensaje feliz. Y buscaba el nombre BOLT-M8, que está ahí incluso con stock cero.
- **`failure() && steps.new.outcome != 'skipped'`.** Ese viernes el paso de la versión nueva fue un éxito, y falló la comprobación posterior. Una condición que mira solo el primer paso nunca vuelve. Y sin `failure()`, GitHub agrega `success()` por su cuenta, así que el paso no corre después de una falla. La segunda mitad evita un "regreso" cuando producción nunca se tocó.
- **Rojo después de un buen regreso.** Los usuarios están a salvo, pero el despliegue que alguien pidió no ocurrió. Una ejecución en verde lo escondería.
- **Un botón sin digest.** Rechazamos un campo para la imagen: de noche, la gente copia la línea equivocada. El precio es que las variables deben ser ciertas.
- **Dos archivos, un grupo.** El grupo `stockline-production` pertenece al lugar, no al workflow. Un rollback espera un despliegue que está corriendo, y no lo corta a la mitad.

## Lo que quedó fuera

No hay servidor real, despliegue gradual ni alarma horas después. El regreso automático deja un rastro: cuando la comprobación se detiene a la mitad, una unidad de su producto inventado `DEPLOY-CHECK` puede quedar en el stock. Lo vimos, y lo aceptamos, porque ningún cliente compra ese producto. El rollback también espera la aprobación de `production`; más de una persona debe poder darla.

## Extensiones

1. El rollback pone una versión más antigua que la que esperas, y queda en verde. El próximo despliegue también parte del "hoy" equivocado. Compara `CURRENT_IMAGE` con el último resumen antes de aprobar. No le des al pipeline un token poderoso solo para ahorrar este minuto; un servidor real puede decir qué está corriendo.
2. "Rehearse the way back" o el paso siguiente, en staging: el código anterior encuentra los datos del nuevo. No despliegues. Divide el cambio en partes que las dos versiones puedan leer, como en [Cambios en la base de datos](../../../modules/m07/database-changes/README.es.md).
3. Después. Así la persona aprueba con evidencia: la versión funcionó y el regreso funcionó. Sigue siendo un clic. Una aprobación antes de staging solo dice que alguien estaba despierto.

---

[Guía](../../../docs/localized/README.es.md) · [Volver al proyecto](../README.es.md)
