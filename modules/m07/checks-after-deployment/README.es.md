# Comprobaciones después del despliegue

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir con la salud, la versión y una operación real si un despliegue funcionó

## Prerrequisitos

[Despliegue en staging](../deploying-to-staging/README.es.md).

## Conceptos

Las pruebas se ejecutaron antes de que existiera la imagen. No pueden saber si el puerto está abierto, si el volumen acepta escritura o si el servidor recibió la imagen correcta. Después del despliegue, algo debe preguntar al servicio en ejecución, desde fuera, como lo hace un cliente.

`tools/check_deployment.py` hace tres preguntas, en este orden, y se detiene en la primera respuesta mala:

| Pregunta | Qué encuentra | Qué no encuentra |
|---|---|---|
| ¿Está sano? | Un programa que no arrancó o no lee sus datos | Un programa sano que no puede hacer su trabajo |
| ¿Es la versión esperada? | La imagen antigua todavía en ejecución | La versión correcta con una configuración incorrecta |
| ¿Funciona una operación real? | Un servicio que responde y es inútil | Lo que esta operación no toca |

La operación registra una unidad de un producto inventado, `DEPLOY-CHECK`, y la retira. El inventario termina como empezó. Elige la operación que tus usuarios echarían de menos primero.

## Ejemplos

Este es un despliegue con una imagen buena y una línea de configuración mala. Despliega `stockline:local` como en la primera lección. Después crea el archivo `broken.yaml` en `stockline-practice`. Es un mal ejemplo a propósito: `:ro` deja los datos solo para lectura.

```yaml
# Bad example: the service cannot write its data.
services:
  api:
    volumes:
      - data:/data:ro
```

```bash
docker compose --file compose.yaml --file broken.yaml up --detach --wait
python tools/check_deployment.py http://127.0.0.1:8090 0.2.0
```

En el pipeline, la comprobación va en `image.yml`. El job `image` entrega la versión que leyó del código, antes de sus `steps`:

```yaml
    outputs:
      version: ${{ steps.source.outputs.version }}
```

El job `staging` cambia a `needs: [image, publish]` y recibe este paso, entre "Put the image to run" y "Record what is running":

```yaml
      - name: Check it from outside
        env:
          VERSION: ${{ needs.image.outputs.version }}
        run: python3 tools/check_deployment.py http://127.0.0.1:8090 "$VERSION"
```

Ahora producción puede existir. Copia el job `staging` entero a un job nuevo, `production`. Cambia el nombre, el `environment`, el grupo y el título del resumen, y escribe `needs: [image, publish, staging]`. Usa el mismo digest y espera tu aprobación.

## Resultados esperados

En un equipo Linux, Compose dijo `Healthy` para el despliegue roto. La comprobación no estuvo de acuerdo y terminó con código 1:

```text
ok  healthy
ok  version 0.2.0
deployment refused: Remote end closed connection without response
```

`docker compose logs` da la causa: `attempt to write a readonly database`. Las 9 pruebas habían pasado, y tenían razón. El despliegue bueno dio esto, en el equipo y también en `staging` y `production` del workflow ejecutado con act, que no espera una aprobación:

```text
ok  healthy
ok  version 0.2.0
ok  one movement in and one out
The deployment works.
```

## Errores comunes

Comprobar desde dentro del contenedor: el puerto y la red quedan fuera de la prueba. Preguntar la versión sin comparar: una línea verde muestra el número antiguo, y nadie la lee. Comprobar solo en staging: producción tiene otra configuración, y esa es la parte que puede estar mal.

## Seguridad

En una producción real, la comprobación escribe en datos reales. Acuerda un producto o una cuenta que exista solo para ella, para que los informes puedan excluirla. Si se detiene entre los dos movimientos, queda una unidad, y alguien debe retirarla. Nunca uses un cliente real.

## Actividad guiada

Tres despliegues más salen mal. Para cada uno, predice qué pregunta encuentra el problema, o si ninguna lo hace:

1. El servidor se quedó con 0.2.0, y la comprobación espera 0.2.1.
2. La dirección de la base de datos apunta a una carpeta que no existe.
3. La imagen nueva tiene un error en una línea: `/stock` siempre responde `{}`.

Prueba los dos primeros. En el número 1, despliega otra vez sin `broken.yaml` y ejecuta la comprobación con `0.2.1`. En el número 2, pon esto en `broken.yaml`, despliega con él y añade `--wait 5` a la comprobación:

```yaml
# Bad example: this folder does not exist in the image.
services:
  api:
    environment:
      STOCKLINE_DB: /missing/stockline.db
```

En el número 3, escribe la pregunta que falta. Después borra `broken.yaml`, ejecuta `docker compose down --volumes` y compara con la [respuesta](../answers/README.es.md#comprobaciones-después-del-despliegue).

## Resumen

Sano significa que el programa puede responder. Compara la versión, haz una operación real desde fuera y solo entonces di que el despliegue funcionó. Conoce también lo que tu comprobación no pregunta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Despliegue en staging](../deploying-to-staging/README.es.md) · [Siguiente: Volver atrás](../rolling-back/README.es.md)
