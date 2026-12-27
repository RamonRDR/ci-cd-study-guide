# Pipeline Security Review: solución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Archivos

[`delivery.yml`](../../../practice/m09/pipeline-security-review/answer/delivery.yml)

```yaml
name: Delivery
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  tests:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/dev.txt
      - name: Install the exact tools
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Look for errors
        run: ruff check
      - name: Run the tests
        run: python -W error -m unittest discover -s tests

  package:
    needs: tests
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Build the package once
        run: python tools/package.py
      - name: Keep only the package
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: package
          path: dist
          if-no-files-found: error
          retention-days: 7

  send:
    needs: package
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions: {}
    environment: warehouse
    concurrency:
      group: warehouse
      cancel-in-progress: false
    steps:
      - name: Bring the package
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: package
          path: dist
      - name: Compare the checksum
        working-directory: dist
        run: sha256sum --check --strict SHA256SUMS
      - name: Send it to the warehouse
        env:
          WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
        run: |
          printf 'Authorization: Bearer %s' "$WAREHOUSE_KEY" | curl -sS -f --header @- --upload-file dist/stockline.pyz https://warehouse.example/packages/stockline.pyz
```

## Verificación

```bash
python practice/check.py m09/pipeline-security-review --answer
```

```text
Checking practice/m09/pipeline-security-review/answer/delivery.yml
Result: no problem found.
```

En el archivo inicial, actionlint dio un hallazgo, el texto del comentario dentro del comando. zizmor 1.33.1 mostró cinco: ese mismo texto, el evento, los permisos, la action sin un commit y las credenciales que guarda checkout. Ninguno habló de la clave en todos los pasos, la clave en la dirección, la entrega sin pruebas, el artefacto con todo o la herramienta sin versión.

Con act, el archivo nuevo corrió como pull request: `tests` quedó en verde y los otros dos no corrieron. No ejecutamos `send`, porque el depósito es inventado. Probamos solo su comando, con un pequeño servidor en nuestra máquina, y el servidor recibió el paquete y la clave inventada en el encabezado.

## Decisiones

Este es un modelo de la revisión. La tuya puede tener otro orden, si lo defiendes.

| Orden | Hallazgo | Alcance | Quién, y qué tan probable | Reparación |
|---|---|---|---|---|
| 1 | El texto de un comentario entra en un comando | La clave y un token que puede escribir todo | Cualquiera que pueda comentar; muy probable en un repositorio público | Quitar el job y el evento, hoy |
| 2 | La clave estaba en direcciones, y en todos los pasos | Los paquetes del taller en el depósito | Quien lee los logs de los servidores del camino; posible desde hace un año | Una clave nueva, hoy; después solo en un paso |
| 3 | Una action de `main` recibe la clave | La clave, y el token del job | Los dueños de ese repositorio, o quien entre en su cuenta; improbable, muy grave | Quitarla: la entrega no la necesita |
| 4 | `write-all` para todos los jobs | Empeora todos los demás | Nadie por sí solo; multiplica | Una línea |
| 5 | `send` no espera prueba ni persona | Un paquete roto llega a los clientes | El equipo, por accidente; seguro algún día | `needs` y un entorno |
| 6 | `ruff` sin versión, y checkout guarda el token | Código de otros corre junto a la clave | Quien publique una versión mala; improbable | El archivo con hashes, y una opción |
| 7 | El artefacto tiene todos los archivos, también los ocultos | Cualquier archivo que un paso deje ahí algún día | Quien puede leer el repositorio; pequeño hoy | Solo `dist` |
| 8 | `curl` sin `-f`, y `tests` sin límite | Una entrega rechazada queda en verde | Nadie ataca; esconde errores | Dos palabras |

- **Los hallazgos 1, 2 y 4 son una sola historia.** El comentario por sí solo ejecutaría un comando en una máquina vacía. Con la clave en `env` y `write-all`, la misma línea alcanza el depósito y el código. Por eso va primero.
- **Un comentario también inicia la entrega.** [La documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#issue_comment) dice que este evento corre con la rama por defecto. Entonces `github.ref` es `refs/heads/main`, y la condición de `send` es cierta para cualquier comentario. act no lo mostró; cuando difieren, vale la documentación de GitHub.
- **Quitar antes de reparar.** El comentario y la action se podrían reparar, con una variable de entorno y un commit. Pero la entrega no los necesita, y el código que no existe no necesita revisión.
- **Tres jobs.** `tests` ejecuta el código de una propuesta y no tiene secreto. `package` construye y no tiene secreto. `send` tiene la clave y no ejecuta código del proyecto: recibe un archivo y lo comprueba. El checksum encuentra un archivo dañado; no es una firma.

Di también qué estaba bien: las actions oficiales tenían un commit completo, el evento de pull request era el seguro, y `send` no guardaba el token de checkout.

## Lo que quedó fuera

El archivo por sí solo no protege la clave. El dueño debe crear una nueva, guardarla en el entorno `warehouse`, permitir ahí solo `main`, agregar un revisor, y borrar el secreto anterior del repositorio y la clave anterior del depósito. No pudimos ver si el repositorio es público, quién puede escribir en él, ni qué guarda el depósito en sus logs. Son preguntas para el dueño, en las primeras líneas de la revisión.

## Extensiones

1. Mira las ejecuciones que inició un comentario, los cambios hechos por el token, y las entregas en el log del depósito. Compáralos con tus propios commits. No puedes demostrar que nadie copió la clave, y los logs viejos pueden haber desaparecido. Así que reemplázala en cualquier caso, antes de investigar.
2. En otro archivo, sin la clave, con `permissions: {}` y el texto en una variable de `env`, leída como `"$BODY"`. Antes pregunta quién lee ese registro: el comentario ya está en la issue.
3. Que acepte OIDC, como en [Credenciales temporales](../../../modules/m04/short-lived-credentials/README.es.md): cada ejecución demuestra su repositorio y su entorno, y recibe una clave que vale minutos. Si no pueden, pide una clave que solo agregue paquetes de este taller y tenga fecha de vencimiento.

---

[Guía](../../../docs/localized/README.es.md) · [Volver al proyecto](../README.es.md)
