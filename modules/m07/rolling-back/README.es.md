# Volver atrás

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Volver al digest anterior y demostrar que el servicio funciona otra vez

## Prerrequisitos

[Comprobaciones después del despliegue](../checks-after-deployment/README.es.md), con los jobs `staging` y `production` en `image.yml`.

## Conceptos

La comprobación dice que producción está mal. Ahora tienes dos caminos: reparar el programa o ejecutar otra vez la imagen anterior. El segundo es un rollback. Suele ser más rápido, porque esa imagen ya existe, se probó y funcionaba hace una hora. La causa la buscas después, sin gente esperando.

Un rollback es un despliegue, solo que con un digest antiguo. Por eso necesita las mismas cosas:

- **La imagen exacta.** Encuentras su digest en el resumen del último despliegue bueno. Por eso se registra.
- **La misma puerta.** El entorno, su aprobación y su grupo de concurrencia.
- **La misma comprobación.** "Volvimos" es una intención. "La versión antigua responde y registra un movimiento" es una prueba.

Un rollback cambia el programa, no los datos. Lo que registró la versión mala sigue ahí, correcto o incorrecto.

## Ejemplos

Prepara el camino de vuelta antes de necesitarlo. En una rama nueva, crea `.github/workflows/rollback.yml`. Una persona escribe el digest, así que el primer job comprueba su forma antes de pedir la aprobación de alguien:

```yaml
name: Rollback
run-name: Roll back production to ${{ inputs.version }}
on:
  workflow_dispatch:
    inputs:
      digest:
        description: Digest of the image, sha256 and 64 characters
        type: string
        required: true
      version:
        description: Version that this image must answer, like 0.2.0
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
      - name: Accept only sha256 and 64 characters
        env:
          DIGEST: ${{ inputs.digest }}
        run: |
          [[ "$DIGEST" =~ ^sha256:[0-9a-f]{64}$ ]]
      - name: Name the image
        id: image
        env:
          DIGEST: ${{ inputs.digest }}
        run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}@$DIGEST" >> "$GITHUB_OUTPUT"
```

El nombre de la imagen está fijo en el archivo, así que solo puede ejecutarse una imagen de tu propio repositorio. Después copia debajo el job `production` de `image.yml`, con cuatro cambios:

1. `needs: request`.
2. `STOCKLINE_IMAGE` recibe `${{ needs.request.outputs.image }}`.
3. `VERSION`, en la comprobación, recibe `${{ inputs.version }}`.
4. El título del resumen es "Rolled back in production".

Conserva el grupo `stockline-production`. Un rollback no debe ejecutarse junto a un despliegue.

## Resultados esperados

El archivo se ejecutó tres veces con act, con el registry en nuestro propio equipo. Con un digest bueno y `0.2.0`:

```text
ok  healthy
ok  version 0.2.0
ok  one movement in and one out
The deployment works.
```

Con la palabra `main` en lugar del digest, "Accept only sha256 and 64 characters" falló, y `production` no empezó. Con un digest bueno y la versión `0.1.0`, la imagen arrancó y la comprobación lo detuvo:

```text
ok  healthy
deployment refused: expected version 0.1.0, found {'version': '0.2.0'}
```

Por eso el formulario pide los dos. Un digest largo no le dice nada a una persona, y la versión muestra que copiaste la línea equivocada. En la página Deployments, esta ejecución aparece con el commit más nuevo de `main`, aunque el programa sea más antiguo. El resumen tiene el commit verdadero.

## Errores comunes

Ejecutar otra vez la última ejecución buena de `image.yml`: construye una imagen nueva, que nadie probó antes. Borrar imágenes antiguas del registry para ahorrar espacio: el camino de vuelta desaparece con ellas. Volver atrás e integrar el siguiente cambio en `main` sin quitar el error: el próximo despliegue lo trae de vuelta. Probar el rollback por primera vez en el día malo.

## Seguridad

Una imagen antigua puede tener una vulnerabilidad antigua. Antes de volver, pregunta si la versión mala cerró alguna. Si lo hizo, volver la abre otra vez, y una corrección pequeña puede ser el mejor camino. La última lección de este módulo trata de eso.

## Actividad guiada

Primera parte, en tu equipo. Crea una versión 0.2.1 mala: en `app/__init__.py`, escribe `0.2.1`, y en `app/stock.py`, en la línea con `INSERT INTO`, cambia `(sku, change))` por `(sku, change * 2))`. Construye la imagen y deshaz los dos cambios:

```bash
docker build --tag stockline:bad .
git restore app
```

Despliega `stockline:local` como en la primera lección y registra 10 tornillos. Después despliega la versión mala, registra 5 más y comprueba. En PowerShell, da el valor a la variable con `$env:STOCKLINE_IMAGE = "stockline:bad"` y usa `Invoke-RestMethod`:

```bash
export STOCKLINE_IMAGE=stockline:bad
docker compose up --detach --wait
curl -X POST http://127.0.0.1:8090/movements -d '{"sku": "BOLT-M8", "change": 5}'
python tools/check_deployment.py http://127.0.0.1:8090 0.2.1
```

Ahora vuelve a `stockline:local` y comprueba que responde 0.2.0. Antes de abrir `/stock`, predice el número de tornillos. ¿Es correcto? ¿Qué haces al respecto?

Segunda parte. Alguien del equipo escribió un rollback "para emergencias". El archivo es vulnerable a propósito: no lo copies a un repositorio antes de corregirlo. En la carpeta de la guía:

```bash
python practice/check.py m07/rolling-back
```

```text
Checking practice/m07/rolling-back/start/rollback.yml
problem: job request, step 1: text from outside inside the command: inputs.digest
problem: missing command: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
problem: jobs.request.steps.0.run: expected [[ "$DIGEST" =~ ^sha256:[0-9a-f]{64}$ ]], found echo "image=ghcr.io/${GITHUB_REPOSITORY,,}@${{ inputs.digest }}" >> "$GITHUB_OUTPUT"
problem: jobs.production.environment: expected production, found (nothing)
problem: jobs.production.concurrency.group: expected stockline-production, found rollback
Result: 5 problem(s).
```

Di qué cuesta cada problema en un mal momento. Repara el archivo, ejecuta `docker compose down --volumes` y compara con la [respuesta](../answers/README.es.md#volver-atrás).

## Resumen

Un rollback es un despliegue del digest anterior, con la misma aprobación y la misma comprobación. Trae el programa de vuelta en minutos. Los datos se quedan, así que mira lo que escribió la versión mala.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Comprobaciones después del despliegue](../checks-after-deployment/README.es.md) · [Siguiente: Cambios en la base de datos](../database-changes/README.es.md)
