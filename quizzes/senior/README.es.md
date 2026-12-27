# Quiz Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escribe tus respuestas antes de abrir la página de respuestas. Compáralas de forma exacta: una letra, verdadero o falso, o el texto.

## Pregunta 1

`postgres` se ejecuta solo cuando el job `changes` dice que cambió el código de la base de datos. En un pull request que lo cambia, el nombre de la salida tiene un error de escritura, así que `postgres` se omite. Los otros dos jobs tienen éxito. La comprobación obligatoria es `result`, abajo. ¿Qué muestra?

```yaml
  result:
    needs: [changes, test, postgres]
    if: always()
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Refuse a failure
        if: contains(needs.*.result, 'failure')
        run: exit 1
```

- **A.** Omitida, porque uno de los jobs que necesita fue omitido
- **B.** Roja, porque `always()` pide el éxito de todos los jobs
- **C.** Pendiente, porque `postgres` nunca le informa un resultado
- **D.** Verde, porque `skipped` no es la palabra que busca

## Pregunta 2

Una nube da acceso a jobs cuyo `sub` termina en `environment:production` para tu repositorio. El entorno `production` existe, pero nadie configuró reglas en él. ¿Quién puede obtener este acceso?

- **A.** Cualquier workflow del repositorio que declare ese entorno, desde cualquier rama
- **B.** Solo workflows de `main`, porque un entorno nace atado a la rama predeterminada
- **C.** Nadie, porque un entorno sin revisores no entra en el claim
- **D.** Cualquier repositorio del mismo dueño que tenga un entorno con ese nombre

## Pregunta 3

Aquí un archivo hace el papel de la página de una release: `publish` la crea o compara con lo que hay. El paso tiene `shell: bash`. Escribe la última línea que muestra.

```bash
publish() {
  if [ ! -e page ]; then
    cp "$1" page
    echo "created"
  elif cmp -s "$1" page; then
    echo "unchanged"
  else
    echo "refused"
    return 1
  fi
}
python tools/package.py one > log.txt
publish one/stockline.pyz
publish one/stockline.pyz
echo "# a small comment" >> app/stock.py
python tools/package.py two > log.txt
publish two/stockline.pyz
echo "finished"
```

## Pregunta 4

Un workflow con `pull_request` mide el paquete y guarda el número en el artefacto `size.txt`. Un segundo, con `workflow_run` y `pull-requests: write`, escribe ese número en el pull request, también para forks. ¿Cómo debe tratar el segundo el archivo?

- **A.** Como archivo propio, porque un artefacto lo escribe un workflow del repositorio
- **B.** Como una pista: traer el código del pull request y medir el paquete de nuevo
- **C.** Como texto de fuera: aceptar solo dígitos y pasar el valor por `env`
- **D.** Como seguro, si el primer workflow guarda un checksum y el segundo lo compara

## Pregunta 5

Tu workflow firma el paquete en todas las ramas. Un cliente verificó un paquete solo con `--repo`, y el comando lo aceptó. Después descubres que vino de la rama `experiment`, que nadie revisó. ¿La atestación está mal, y qué cambias?

- **A.** Es falsa: ejecutar las pruebas antes de la firma, para que cubra la revisión
- **B.** Es verdadera: firmar solo en `main` y verificar también con `--source-ref`
- **C.** Es verdadera: verificar con `--owner`, que mira la cuenta que firmó
- **D.** Es falsa: publicar `SHA256SUMS`, que solo coincide con el paquete revisado

## Pregunta 6

De un commit, el pipeline construye dos imágenes: una con `--build-arg TARGET=staging` y, después de la aprobación, otra con `--build-arg TARGET=production`. El argumento solo escribe la dirección de la base de datos en la imagen. El equipo dice que staging aprueba lo que va a producción. ¿Cuál es tu revisión?

- **A.** Aceptarlo: el mismo commit y la misma receta dan el mismo programa
- **B.** Dar a las dos imágenes una sola etiqueta, para que la aprobación valga para ambas
- **C.** Construir una vez, pasar la dirección al iniciar y promover ese digest
- **D.** Construir la segunda imagen antes y repetir en ella las pruebas unitarias

## Pregunta 7

Una versión nueva añade una columna opcional, y la versión anterior todavía está en ejecución. Los dos últimos comandos son la inserción de la versión anterior, escrita de dos formas. Escribe la línea que muestra el programa.

```python
import sqlite3

table = sqlite3.connect(":memory:")
table.execute("CREATE TABLE movements (sku TEXT NOT NULL, change INTEGER NOT NULL)")
table.execute("ALTER TABLE movements ADD COLUMN reason TEXT")


def attempt(command):
    try:
        table.execute(command)
        return "accepted"
    except sqlite3.OperationalError:
        return "refused"


print(attempt("INSERT INTO movements VALUES ('NUT-M8', 5)"),
      attempt("INSERT INTO movements (sku, change) VALUES ('NUT-M8', 5)"))
```

## Pregunta 8

Cuatro copias de un servicio leen la misma tabla. La versión nueva escribe un valor que no existía, `reserved`, en la columna `status`, y la versión actual se detiene con un error cuando lee un valor desconocido. Las tablas no cambian. ¿Cómo entregas esto con un despliegue gradual?

- **A.** En una entrega, una copia a la vez, con una espera larga entre las copias
- **B.** En dos entregas: una que solo lee el valor y otra, después, que lo escribe
- **C.** En una entrega con blue-green, que nunca tiene dos versiones al mismo tiempo
- **D.** En una entrega, con vuelta automática en el primer error de una copia anterior

## Pregunta 9

Un cambio malo se revirtió en `main`, y el código ahora es idéntico al de la última versión buena. La imagen que el pipeline publica a partir de ese commit todavía debe pasar por staging, porque no es la imagen que funcionaba antes.

- Verdadero
- Falso

## Pregunta 10

El workflow llamado, `deploy.yml`, necesita saber la región. Alguien escribió el archivo de abajo, que hace la llamada, y GitHub lo rechaza. ¿Cómo llega la región?

```yaml
name: Release
on:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  deploy:
    uses: ./.github/workflows/deploy.yml
    env:
      REGION: south
```

- **A.** Declarar una entrada en `deploy.yml` y pasar el valor por `with`
- **B.** Mover `env` al principio del archivo, donde todo job puede leerlo
- **C.** Guardar la región como secreto y añadir `secrets: inherit` al job
- **D.** Escribirla en `GITHUB_ENV` en un primer job y añadir `needs` a este

## Pregunta 11

Ocho comprobaciones pequeñas se hacen en ocho jobs de un repositorio privado. Cada job tarda 15 segundos en preparar y 5 segundos en comprobar. Juntas todo en un job, que prepara una vez y hace las ocho comprobaciones en secuencia. Si cada job se redondea hacia arriba a un minuto entero, ¿cuántos minutos menos cuesta cada ejecución? Escribe solo el número.

## Pregunta 12

Una comprobación semanal de seguridad, iniciada por `schedule`, se detuvo hace meses y nadie lo notó. Ya se activó de nuevo. ¿Qué hace visible el próximo silencio?

- **A.** Un último paso con `if: failure()` que envía un mensaje a todo el equipo
- **B.** Un intervalo menor, cada día, para que una ejecución perdida se reemplace pronto
- **C.** Un resumen en cada ejecución con el número y la fecha de las comprobaciones
- **D.** Una persona responsable, o un monitor externo, que mira la fecha de la última ejecución

---

[Guía](../../docs/localized/README.es.md) · [Respuestas](../../quizzes/senior/answers/README.es.md)
