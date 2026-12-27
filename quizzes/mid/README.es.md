# Quiz Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escribe tus respuestas antes de abrir la página de respuestas. Compáralas de forma exacta: una letra, verdadero o falso, o el texto.

## Pregunta 1

Este paso tiene `shell: bash`. Escribe la última línea que muestra. La versión es 0.2.0, y `wc -l` cuenta líneas.

```bash
python -m app.server --version > version.txt
grep "0.3.0" version.txt | wc -l | tr -d ' '
echo "checked"
```

## Pregunta 2

Un job debe anunciar solo etiquetas de versión, como `v0.3.0`. Su workflow empieza con cada push, y el job tiene `if: contains(github.ref, 'release')`. Alguien envía la rama `fix-release-notes`. ¿Qué pasa?

- **A.** El job se omite, porque `github.ref` queda vacío para una rama
- **B.** El job se ejecuta, porque el nombre de la rama tiene ese texto dentro
- **C.** El job se omite, porque `contains` compara el nombre completo
- **D.** El job falla, porque `contains` solo funciona con una lista

## Pregunta 3

El ruleset de `main` exige la comprobación `test (3.12)`, que viene de la matriz del job `test`. Un pull request cambia la matriz de 3.12 a 3.13, y todos los jobs pasan. ¿Qué ve la persona que lo abrió?

- **A.** El merge está permitido, porque la regla sigue al job con su nombre nuevo
- **B.** El merge está permitido, porque una comprobación ausente cuenta como omitida
- **C.** El merge queda bloqueado, con una comprobación roja que dice que 3.12 falló
- **D.** El merge queda bloqueado, esperando una comprobación que nunca llegará

## Pregunta 4

El job se ejecuta directo en el runner, sin `container`. Su servicio está abajo, y PostgreSQL escucha en su puerto habitual dentro del contenedor. ¿Qué dirección deben usar las pruebas?

```yaml
services:
  db:
    image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
    ports: ["5544:5432"]
```

- **A.** `127.0.0.1:5544`
- **B.** `127.0.0.1:5432`
- **C.** `db:5432`
- **D.** `db:5544`

## Pregunta 5

El título de un pull request llegó al paso por `env`. Estas dos líneas muestran el mismo valor y el comando del paso. Escribe exactamente lo que se muestra.

```bash
TITLE='fix $(date) in reports'
echo "Title: $TITLE"
```

## Pregunta 6

Un pull request llamado "update setup-python" tiene solo este cambio, y sus comprobaciones están verdes. ¿Qué cambia en el pipeline después del merge?

```text
- uses: actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97 # v7.0.0
+ uses: actions/setup-python@5fda3b95a4ea91299a34e894583c3862153e4b97 # v7.1.0
```

- **A.** Usa v7.1.0, porque GitHub lee la versión del comentario
- **B.** Usa v7.1.0, porque esa etiqueta apunta al mismo commit
- **C.** La próxima ejecución se rechaza, porque comentario y commit no coinciden
- **D.** Nada: se ejecuta el mismo código, y el comentario ahora está mal

## Pregunta 7

Una matriz prueba en Ubuntu y en Windows. Al final, cada job envía su informe con `actions/upload-artifact` y `name: report`. Las pruebas pasan en los dos sistemas, pero uno de los jobs queda rojo. ¿Cuál es la mejor reparación?

- **A.** Poner el sistema en el nombre: `report-${{ matrix.os }}`
- **B.** Añadir `overwrite: true`, para que el último job no encuentre conflicto
- **C.** Añadir `continue-on-error` al envío, porque las pruebas pasaron
- **D.** Ejecutar de nuevo solo el job que falló, cuando el otro termine

## Pregunta 8

`tools/package.py` empaqueta solo los archivos de `app`, siempre con la misma fecha y en el mismo orden, y muestra el checksum del paquete. Escribe lo que muestra este paso.

```bash
python tools/package.py one > one.txt
echo "# one more comment" >> tests/test_stock.py
python tools/package.py two > two.txt
if cmp -s one.txt two.txt; then echo "same"; else echo "different"; fi
```

## Pregunta 9

Enviaste la etiqueta `v0.2.1`, y el primer job de la release se detuvo en el comando de abajo. Su mensaje fue `release stopped: the tag says 0.2.1, but app/__init__.py says 0.2.0 and the top of CHANGELOG.md says 0.2.0`. No se creó ninguna release ni ningún borrador. ¿Qué haces?

```bash
python tools/check_release.py v0.2.1
```

- **A.** Integrar el cambio que sube la versión y ejecutar de nuevo el mismo job que falló
- **B.** Dejar que el job escriba el número de la etiqueta en el código, justo antes del paquete
- **C.** Integrar el cambio que sube la versión, borrar la etiqueta y crearla en ese commit
- **D.** Mover la comprobación al final, porque los archivos del paquete ya están bien

## Pregunta 10

Stockline está en 1.4.2. La próxima release tiene tres cambios: una petición que respondía 500 por error ahora responde 422, como dice la documentación; hay una dirección nueva para exportar el stock; y `/movements` empieza a rechazar peticiones sin un campo nuevo, `reason`. ¿Qué versión sigue?

- **A.** 1.5.0, porque dos de los tres cambios solo añaden algo
- **B.** 1.4.3, porque la release existe para corregir una respuesta incorrecta
- **C.** 1.7.0, porque cada uno de los tres cambios sube el segundo número
- **D.** 2.0.0, porque una petición que funciona hoy será rechazada

## Pregunta 11

El entorno `production` pide la aprobación de una persona. Con los jobs de abajo, nada cambia en producción antes de esa aprobación.

```yaml
  migrate:
    needs: test
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - name: Change the tables of the production database
        run: ./migrate.sh
  deploy:
    needs: migrate
    environment: production
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - name: Start the new version
        run: ./deploy.sh
```

- Verdadero
- Falso

## Pregunta 12

En un portátil con Windows, esta instalación funciona. En el pipeline, en Ubuntu, alguien añadió `ls requirements` antes de ella, y el log está abajo. ¿Cuál es la causa?

```text
dev.in
dev.txt
postgres.in
postgres.txt
ERROR: Could not open requirements file: [Errno 2] No such file or directory: 'requirements/Dev.txt'
```

- **A.** El checkout no se ejecutó, así que el proyecto no está ahí
- **B.** El comando escribe el nombre con mayúscula
- **C.** Git ignora el archivo, así que solo existe en el portátil
- **D.** El paso se ejecuta en otra carpeta y necesita `working-directory`

---

[Guía](../../docs/localized/README.es.md) · [Respuestas](../../quizzes/mid/answers/README.es.md)
