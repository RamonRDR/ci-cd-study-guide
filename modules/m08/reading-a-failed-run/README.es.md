# Leer una ejecución fallida

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Separar el primer error de sus consecuencias y señalar la evidencia de la causa

## Prerrequisitos

[Correcciones urgentes](../../m07/urgent-fixes/README.es.md) y el camino de un check rojo hasta la corrección, de [De un check fallido a la corrección](../../m00/a-failing-check/README.es.md).

## Conceptos

Con un job, el paso rojo suele ser el lugar del error. Con varios jobs, un error puede poner en rojo muchas cosas. La mayoría son consecuencias: fallaron porque algo anterior falló. Si reparas una consecuencia, la causa sigue ahí.

Lee de la vista más amplia a la más pequeña:

1. **La ejecución:** ¿qué jobs fallaron y cuáles de ellos esperan a otro con `needs`? Deja esos para el final.
2. **Las anotaciones:** son una lista corta, pero solo de lo que las herramientas anunciaron.
3. **El paso:** busca su primer error y lee hasta el mensaje exacto.
4. **"Set up job":** el primer paso de cada job, escrito por GitHub. Muestra la imagen y los permisos. Compáralo con la última ejecución verde cuando nadie cambió el código.

Al final, escribe una frase: "la causa es X, y la evidencia es la línea Y". Sin la línea, todavía es una suposición.

## Ejemplos

Alguien cambió una palabra en `app/server.py`:

```text
- from app.stock import InvalidMovement, NotEnoughStock, Stock, check_movement
+ from app.stock import InvalidMovement, NotEnoughStock, Stock, check_movment
```

Para leer los logs de una ejecución sin el navegador, `gh` encuentra el número de la ejecución y muestra solo los pasos que fallaron. Pon el número en lugar de `RUN-ID`:

```bash
gh run list --workflow tests.yml --limit 5
gh run view RUN-ID --log-failed
```

## Resultados esperados

El workflow `tests.yml` se ejecutó con act y este cambio. Los cuatro jobs quedaron en rojo. Estas son las líneas que importan en cada uno:

```text
[Tests/lint    ]   | F401 [*] `app.stock.check_movment` imported but unused
[Tests/lint    ]   | help: Remove unused import: `app.stock.check_movment`
[Tests/lint    ]   | F821 Undefined name `check_movement`
[Tests/lint    ]   |   --> app/server.py:45:27
[Tests/test    ]   | ImportError: Failed to import test module: test_server
[Tests/test    ]   | ImportError: cannot import name 'check_movment' from 'app.stock'
[Tests/test    ]   | Ran 7 tests in 0.051s
[Tests/postgres]   | ImportError: cannot import name 'check_movment' from 'app.stock'
[Tests/result  ]   ❌  Failure - Main Every job must have passed
```

Una causa, cuatro jobs en rojo. `result` solo cuenta los demás. `lint` señala la línea 45, que es correcta, y su ayuda sugiere quitar el import, lo que empeoraría todo. La línea que lo explica todo es "cannot import name 'check_movment'": tiene la palabra equivocada y el lugar donde no existe. Fíjate también en "Ran 7 tests": no son 9, porque un archivo entero no se cargó.

## Errores comunes

Reparar cada job rojo como un problema separado: busca primero una palabra que aparezca en varios logs. Abrir el último job rojo porque está al final de la lista: aquí es el que menos sabe. Buscar en la página antes de abrir los pasos: la búsqueda de GitHub [solo cubre los pasos abiertos](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs).

## Seguridad

Cuando el log no alcanza, repite la ejecución con el [log de depuración](https://docs.github.com/en/actions/how-tos/monitor-workflows/enable-debug-logging): la opción aparece al volver a ejecutar, o usa `gh run rerun RUN-ID --debug`. Escribe muchos más detalles, y en un repositorio público cualquier persona con sesión iniciada puede leerlos. Úsalo en una ejecución, no siempre.

## Actividad guiada

Un job inicia la API de Stockline y pregunta la versión. El job tiene `STOCKLINE_DB: data/stock.db` y `STOCKLINE_PORT: "8097"` en `env`, y estos son los pasos después del checkout y de Python:

```yaml
      - name: Start the API
        run: python -m app.server > server.txt 2>&1 &
      - name: Ask for the version
        run: curl -sS -f --retry 3 --retry-delay 1 --retry-connrefused --output version.json "http://127.0.0.1:$STOCKLINE_PORT/version"
      - name: Write the summary
        if: ${{ !cancelled() }}
        run: cat version.json >> "$GITHUB_STEP_SUMMARY"
```

Este es el log de una ejecución con act, resumido:

```text
[Start/api]   ✅  Success - Main Start the API
[Start/api]   | curl: (7) Failed to connect to 127.0.0.1 port 8097 after 0 ms: Couldn't connect to server
[Start/api]   ❌  Failure - Main Ask for the version
[Start/api]   | cat: version.json: No such file or directory
[Start/api]   ❌  Failure - Main Write the summary
[Start/api] 🏁  Job failed
```

1. Pon los dos errores en orden y di cuál es consecuencia del otro.
2. ¿La causa está en uno de los pasos rojos? ¿Por qué "Start the API" está verde?
3. ¿Qué evidencia falta en el log y qué paso la mostraría?
4. Descubre la causa en tu equipo, en la carpeta `stockline` de la guía, sin el workflow.

Compara con la [respuesta](../answers/README.es.md#leer-una-ejecución-fallida).

## Resumen

Deja para el final los jobs que esperan a otros, busca el primer error con un mensaje exacto y señala la línea que demuestra la causa. Si ninguna línea la demuestra, el próximo cambio es un paso que muestre más.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Funciona localmente, falla en CI](../works-locally-fails-in-ci/README.es.md)
