# M08: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Leer una ejecución fallida

1. El primero es el de `curl`. El de `cat` es consecuencia: el archivo no existe porque `curl` no recibió respuesta.
2. No. `curl` solo dice que nadie escucha en el puerto. Con `&`, el shell inicia el programa en segundo plano y termina enseguida con código 0, así que el paso queda verde aunque el programa se detenga un instante después.
3. Lo que escribió la API. Fue a `server.txt`, y el archivo desaparece con la máquina. Este paso, después de `curl`, lo muestra:

```yaml
      - name: Show what the API wrote
        if: failure()
        run: cat server.txt
```

Con él, la misma ejecución tuvo la línea que demuestra la causa:

```text
[Start/api]   | sqlite3.OperationalError: unable to open database file
```

4. En Bash, `STOCKLINE_DB=data/stock.db python -m app.server`. En PowerShell, `$env:STOCKLINE_DB = "data/stock.db"` y después `python -m app.server`; quita la variable al final con `Remove-Item Env:STOCKLINE_DB`. Se detiene con el mismo mensaje, porque SQLite crea el archivo, pero no la carpeta `data`. La corrección es `mkdir -p data` antes de la API, en el mismo paso. Con ella, act terminó en verde y el resumen tuvo `{"version": "0.2.0"}`. Conserva el paso nuevo: el próximo fallo lo necesitará.

[Volver a la lección](../reading-a-failed-run/README.es.md)

## Funciona localmente, falla en CI

1. La versión de Python y la zona horaria. El mensaje tiene el día siguiente, así que la zona lo explica: las 22:30 en Brasilia son la 01:30 del 27 en UTC. `fromtimestamp` sin zona usa la del equipo. La versión es una diferencia real, pero no explica un día más.

2. Cambia solo la zona. En el equipo con Python 3.13, el primer comando pasó y el segundo falló con el mensaje del pipeline:

```bash
TZ=America/Sao_Paulo python -m unittest discover -s tests -p test_day.py
TZ=UTC python -m unittest discover -s tests -p test_day.py
```

La versión no cambió y el resultado sí, así que la versión es inocente.

3. La prueba quedaría verde, y el programa todavía daría otro día en cualquier servidor en UTC. La zona es una regla del negocio, así que su lugar es el código:

```python
from datetime import datetime, timedelta, timezone

BRASILIA = timezone(timedelta(hours=-3))


def day_of(moment):
    """Return the day of a movement, from its number of seconds."""
    return datetime.fromtimestamp(moment, BRASILIA).strftime("%Y-%m-%d")
```

Con esta función, la prueba pasó con las zonas de Brasilia, UTC y Tokio. Las tres horas fijas bastan para este ejemplo. Un programa que necesita otras ciudades o fechas antiguas usa `zoneinfo`.

[Volver a la lección](../works-locally-fails-in-ci/README.es.md)

## Reejecuciones y checks inestables

1. En rojo solo cuando fallan los tres intentos: una de cada ocho veces. En los demás casos el job queda verde, y nadie abre el log de un job verde. Este es real, con act:

```text
[Retry/test]   | AssertionError: 'NUT-M8' != 'BOLT-M8'
[Retry/test]   | FAILED (failures=1)
[Retry/test]   | Ran 10 tests in 1.140s
[Retry/test]   | OK
[Retry/test] 🏁  Job succeeded
```

El mismo bucle también oculta un error del programa que aparece la mitad de las veces.

2. Con el número de la ejecución, un nuevo intento repite el mismo orden, así que el mismo fallo vuelve y el botón no puede ocultarlo. Otro commit recibe otro orden, así que el problema todavía puede aparecer. Con `run_attempt`, todo primer intento usaría el orden 1, y un nuevo intento cambiaría justo lo que causó el fallo.

3. Los dos pasos que reemplazan el bucle:

```yaml
      - name: Show that this is a repetition
        if: github.run_attempt > 1
        run: echo "::warning title=Attempt $GITHUB_RUN_ATTEMPT::The same commit failed before. Write the cause in the pull request."
      - name: Run the tests once
        env:
          PYTHONHASHSEED: ${{ github.run_number }}
        run: |
          echo "PYTHONHASHSEED=$PYTHONHASHSEED"
          python -W error -m unittest discover -s tests
```

Le dimos a act el intento 2 y el número de ejecución 7. La advertencia apareció, el log mostró `PYTHONHASHSEED=7`, y el job falló, como en nuestro equipo. act no tiene botón para volver a ejecutar, así que lo que queda igual entre intentos viene de la documentación. El archivo reparado está [aquí](../../../practice/m08/reruns-and-flaky-checks/answer/tests.yml). Hace visible el problema; la reparación de la prueba sigue siendo `sorted`.

[Volver a la lección](../reruns-and-flaky-checks/README.es.md)

## Actions compuestas

1. El de la imagen, porque la entrada llega vacía y `setup-python` no recibe versión. Nada queda en rojo: `required: true` es solo información. Con `default: "3.12"`, un job que no dice nada recibe una versión conocida.
2. Un texto vacío. El output de un paso queda dentro de la action hasta que `outputs.checksum.value` lo lleva fuera. El nombre declarado sin `value` promete algo que nunca llega.
3. En el job que la usa. `permissions` no es una clave de `action.yml`, y el verificador lo avisa. Los pasos de la action usan el token del job.

Con la action reparada, un job en act recibió `c4caab74...` como checksum. Sin el `value`, recibió un texto vacío y siguió en verde. El archivo reparado está [aquí](../../../practice/m08/composite-actions/answer/action.yml).

[Volver a la lección](../composite-actions/README.es.md)

## Workflows reutilizables

1. Sí. Escribimos una versión de prueba de `warehouse-check.yml` que muestra solo la longitud de los dos valores y la ejecutamos con act y secretos inventados. Primero con `inherit`, después solo con ese nombre:

```text
[warehouse/Warehouse check/check]   | warehouse 16 other 14
[warehouse/Warehouse check/check]   | warehouse 16 other 0
```

La [documentación](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows) dice lo mismo: un secreto heredado se puede usar sin declararlo.

2. La de `main`, porque quien llama pide `@main`. Tu cambio no se prueba, y el resultado es sobre otro archivo. Con `./`, los dos vienen del mismo commit.

3. Dice 3.12, pase lo que pase. La variable nunca llega al archivo llamado, y el job `report` repite lo que alguien escribió. El output trae la versión que de verdad se instaló; con el archivo reparado, act escribió `Checked with Python 3.12.3`.

Dos reparaciones más: `contents: write` sería el techo del archivo llamado, que solo lee, y el límite de tiempo pasa al job dentro de `warehouse-check.yml`. El archivo reparado está [aquí](../../../practice/m08/reusable-workflows/answer/warehouse.yml). Su comentario `zizmor: ignore` silencia solo el consejo de usar `$/`, que actionlint todavía no acepta.

[Volver a la lección](../reusable-workflows/README.es.md)

## Uso y coste

1. Ramas: 200, porque cada commit inicia una ejecución por `push` y otra por `pull_request`. `main`: 20. Programación: 24 por día, 720. Total: 940.

2. Tres jobs en Linux de 1 minuto y tres en Windows de 2 minutos: 3 x 0.006 + 6 x 0.010 = US$ 0.078.

| Origen | Archivo inicial | Archivo reparado |
|---|---|---|
| Ramas | 200 ejecuciones, US$ 15.60 | hasta 100 ejecuciones, US$ 7.80 |
| `main` | 20 ejecuciones, US$ 1.56 | 20 ejecuciones, US$ 1.56 |
| Programación | 720 ejecuciones, US$ 56.16 | 4 ejecuciones, US$ 0.31 |
| Mes | US$ 73.32 | hasta US$ 9.67 |

La programación era tres cuartos del costo y probaba el mismo commit una y otra vez. El mes ahora cabe en los US$ 12 del plan gratuito, con las mismas seis combinaciones. `concurrency` ahorra un poco más, lo que depende de la rapidez con que la gente hace push.

3. Cada ejecución guarda 12 MB. El archivo inicial hace unas 31 ejecuciones por día y las guarda 90 días: unos 34 GB. El reparado hace unas 4 por día y las guarda 7 días: unos 350 MB, así que caben, si nada más usa el espacio.

Los números son inventados, y los precios son los de diciembre de 2026. En tu repositorio público, la cuenta es cero en los dos casos, pero 720 ejecuciones inútiles todavía ocultan las útiles. El archivo reparado está [aquí](../../../practice/m08/usage-and-cost/answer/compatibility.yml). No se ejecutó en GitHub; sus comandos se ejecutaron en una copia de Stockline.

[Volver a la lección](../usage-and-cost/README.es.md)

## Mantener un pipeline al día

El orden que sugerimos es 3, 2, 1, 4:

- **3, la programación.** Probablemente está apagada desde octubre, porque pasaron más de 60 días sin actividad. No aparece ningún fallo porque nada se ejecuta, y la gente cree que está protegida. Mira la fecha de la última ejecución, enciéndela en la pestaña Actions o con `gh workflow enable`, e iníciala a mano.
- **2, la action.** Node 20 ya no está. El anuncio dice que el runner usa Node 24 para las actions en JavaScript, así que esta se ejecuta, si se ejecuta, en una versión que su autor nunca probó. Sin commits desde hace tres años, no llegará una actualización. Reemplázala por un comando o por una action mantenida.
- **1, la imagen.** Termina el 17 de abril de 2027. El peligro es que este job se ejecuta muy poco: el equipo puede descubrirlo el día de una release urgente. Cambia la etiqueta en un pull request ahora y prueba los mismos pasos sin publicar.
- **4, Python.** Hay tiempo hasta octubre de 2028. Escribe la fecha y deja que una ejecución semanal pruebe las próximas versiones.

Los elementos 2 y 1 pueden cambiar de lugar si hay una release planificada para esta semana. Lo que importa es el motivo que escribiste.

El último caso es una interrupción planificada. El anuncio lista el 23 y el 30 de marzo y el 6 y el 13 de abril, de 14:00 UTC a 00:00 UTC, como períodos en que los jobs de esta imagen fallan, para que la gente lo note. La ejecución de la madrugada fue después del período. Su verde significa "hoy no", y el 17 de abril el job se detiene para siempre. Nadie tiene que investigar el código: cambia la imagen.

Estas fechas se leyeron en diciembre de 2026. Lee el anuncio otra vez antes de planificar.

[Volver a la lección](../keeping-a-pipeline-alive/README.es.md)
