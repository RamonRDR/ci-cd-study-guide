# Dependencias entre jobs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ordenar jobs por lo que necesitan y explicar qué ocurre después de un job fallido u omitido

## Prerrequisitos

[Outputs de steps y jobs](../step-and-job-outputs/README.es.md).

## Conceptos

Los jobs empiezan juntos, salvo que digas lo contrario. Eso es bueno para la velocidad y malo para un paquete que se construye antes de que terminen las pruebas. `needs` dice qué jobs deben terminar primero y, por defecto, también deben tener éxito.

Un job terminado tiene uno de cuatro resultados: `success`, `failure`, `cancelled` o `skipped`. Un job se omite cuando su propio `if` es falso, o cuando un job que necesita falló o se omitió. El efecto continúa por la cadena, como dice la [referencia](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds).

A veces un job debe ejecutarse de todos modos, por ejemplo para contar lo que pasó. Entonces su `if` necesita una función de estado. `${{ !cancelled() }}` significa "ejecútate con éxito o con fallo, pero no si alguien canceló". `failure()` significa "ejecútate solo si algún job antes de mí falló". Dentro de ese job, `needs.JOB.result` dice el resultado de cada uno. La última lección de este módulo vuelve a estas funciones.

## Ejemplos

`package` necesita dos jobs, y `publish` necesita `package`. Los dos interruptores permiten romper u omitir las pruebas a propósito cuando inicias el workflow a mano:

```yaml
name: Dependencies
on:
  workflow_dispatch:
    inputs:
      break:
        type: boolean
        default: false
      skip:
        type: boolean
        default: false

permissions:
  contents: read

jobs:
  test:
    if: ${{ !inputs.skip }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Stand-in for the tests
        env:
          BREAK: ${{ inputs.break }}
        run: test "$BREAK" != "true"

  docs:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "docs runs"

  package:
    needs: [test, docs]
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "package runs"

  publish:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - run: echo "publish runs"

  report:
    needs: [test, docs, package]
    if: ${{ !cancelled() }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - env:
          TEST: ${{ needs.test.result }}
          DOCS: ${{ needs.docs.result }}
          PACKAGE: ${{ needs.package.result }}
        run: echo "test=$TEST docs=$DOCS package=$PACKAGE"
```

## Resultados esperados

Estas son las líneas de `report` en tres ejecuciones con act: normal, con `break` y con `skip`:

```text
test=success docs=success package=success
test=failure docs=success package=skipped
test=skipped docs=success package=skipped
```

En la segunda y la tercera ejecución, `publish` tampoco se ejecutó. La segunda ejecución terminó como fallida, aunque `report` estaba verde. La tercera terminó con éxito, aunque nada se probó ni se empaquetó.

## Errores comunes

Esperar que los archivos pasen por `needs`: da orden y outputs, y cada job sigue teniendo su propia máquina. Escribir `if: needs.test.result == 'failure'` sin una función de estado: la regla por defecto también exige éxito, así que el job nunca se ejecuta. Enlazar cada job con el anterior: una cadena que nadie necesita solo hace esperar a la gente.

## Seguridad

Nunca pongas `always()` o `!cancelled()` en un job que publica o despliega. Su función es ignorar el resultado de los jobs anteriores, así que saldría una versión cuyas pruebas fallaron. Esas funciones son para informes y limpieza.

## Actividad guiada

Este es el plan de otro workflow, con una línea por job:

```text
lint:    no needs
test:    no needs
package: needs lint and test, runs if inputs.case != 'package'
smoke:   needs package
notify:  needs package and smoke, runs if failure()
```

Copia la tabla y complétala con success, failure o skipped. Todavía no ejecutes nada:

| Caso | package | smoke | notify | Ejecución completa |
|---|---|---|---|---|
| 1. Todo pasa | ? | ? | ? | ? |
| 2. `lint` falla | ? | ? | ? | ? |
| 3. El `if` de `package` es falso | ? | ? | ? | ? |

Después responde: en el caso 3, ¿alguien recibe un aviso de que no existe el paquete? Compara con la [respuesta](../answers/README.es.md#dependencias-entre-jobs).

## Resumen

`needs` crea el orden y detiene lo que depende de un job fallido u omitido. Una función de estado en `if` cambia eso, solo para informes. Un job omitido no hace fallar la ejecución, así que una ejecución verde puede significar que no se hizo nada.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Outputs de steps y jobs](../step-and-job-outputs/README.es.md) · [Siguiente: Matriz de ejecuciones](../matrix-builds/README.es.md)
