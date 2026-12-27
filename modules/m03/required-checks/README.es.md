# Checks obligatorios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Exigir los checks correctos antes de un merge y evitar los que nunca dan resultado

## Prerrequisitos

[Cobertura e informes](../coverage-and-reports/README.es.md), con los jobs `lint`, `test` y `postgres` en `tests.yml`.

## Conceptos

Hasta ahora, un check rojo es solo información: el botón de merge sigue funcionando. Un ruleset cambia eso. Es una lista de reglas para una rama, y una de ellas exige que algunos checks pasen antes de que entre un cambio. En diciembre de 2026, los rulesets están [disponibles en el plan gratuito para repositorios públicos](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets).

La regla conoce un check solo por su nombre: el `name` del job o, sin él, su clave, como `test`. En una matriz, el nombre incluye los valores. GitHub entonces compara nombres y resultados, [con estos efectos](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks):

| Situación | El check obligatorio | Merge |
|---|---|---|
| El job falló | Fallo | Bloqueado |
| Un filtro de `paths` o `branches` impidió el workflow | Nunca da resultado, queda pendiente | Bloqueado, sin fin |
| El job cambió de nombre | El nombre antiguo nunca da resultado | Bloqueado, sin fin |
| Un `if` omitió el job | Cuenta como éxito | Permitido |
| Un job en `needs` falló, y este se omitió | Omitido, puede no bloquear | Puede permitirse |

Las dos últimas filas son las peligrosas: nada se ejecutó, y la puerta está abierta.

## Ejemplos

En vez de exigir tres nombres, añade un job que espera a los otros y los juzga. Así el ruleset tiene un solo nombre, que nunca cambia:

```yaml
  result:
    needs: [lint, test, postgres]
    if: ${{ always() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Every job must have passed
        env:
          RESULTS: ${{ join(needs.*.result, ' ') }}
        run: test "$RESULTS" = "success success success"
```

`always()` hace que se ejecute incluso después de un fallo, y la comparación solo acepta tres éxitos. Haz el push en una rama y espera una ejecución, porque GitHub solo acepta checks que terminaron en los últimos siete días. Después [crea el ruleset](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository):

1. En Settings, abre Rulesets, elige "New ruleset" y después "New branch ruleset".
2. Ponle un nombre, déjalo en Active, deja vacía la lista de bypass y añade la rama por defecto como objetivo.
3. Selecciona la regla que exige un pull request, con cero aprobaciones, porque GitHub no te deja aprobar tu propio cambio.
4. Selecciona la regla que exige status checks, añade `result` y crea el ruleset.

## Resultados esperados

El workflow se ejecutó con act después de plantar un error en `app/stock.py`. El job `result` se ejecutó y falló. Sin `always()`, ni siquiera se ejecutó:

```text
[Tests/lint    ] Job succeeded
[Tests/test    ] Job failed
[Tests/postgres] Job failed
[Tests/result  ] Failure - Main Every job must have passed
[Tests/result  ] Job failed
```

act no imita un ruleset. Los pasos y la tabla vienen de la documentación, leída en diciembre de 2026. Después de crear el ruleset, un push directo a `main` se rechaza, y los cambios entran por pull request. Para volver atrás, cambia el ruleset a Disabled.

## Errores comunes

Cambiar el nombre de un job y descubrir que todo pull request espera para siempre: cambia el ruleset y el nombre juntos. Exigir un check que llama a un servicio externo inestable: un mal día de ese servicio detiene a todo el equipo. Añadir un job y olvidarlo en `needs` de `result`: nadie lo exige.

## Seguridad

Un pull request también puede cambiar el workflow, y la versión cambiada es la que se ejecuta. Un check obligatorio no reemplaza la lectura del diff de `.github/workflows`. Una persona en la lista de bypass puede ignorar todo esto, así que mantén corta esa lista.

## Actividad guiada

El ruleset exige `result`, y el workflow es `practice/m03/required-checks/start/tests.yml`. En la carpeta de la guía:

```bash
python practice/check.py m03/required-checks
```

```text
Checking practice/m03/required-checks/start/tests.yml
problem: on.pull_request.paths: expected (nothing), found ["app/**", "tests/**"]
problem: jobs.result.needs: expected ["lint", "test", "postgres"], found ["lint", "test"]
problem: jobs.result.if: expected ${{ always() }}, found (nothing)
problem: jobs.result.steps.0.run: expected test "$RESULTS" = "success success success", found test "$RESULTS" = "success success"
Result: 4 problem(s).
```

Con el archivo inicial, predice si cada pull request puede recibir el merge, y por qué:

1. Cambia solo `README.md`.
2. Rompe una prueba de la carpeta `tests`.
3. Rompe solo las pruebas de PostgreSQL.

Repara el archivo y predice de nuevo. Compara con la [respuesta](../answers/README.es.md#checks-obligatorios).

## Resumen

Exige un job que siempre se ejecuta, espera a los otros y solo acepta éxito. Nunca pongas un filtro en el workflow de un check obligatorio, y trata su nombre como parte del contrato.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Cobertura e informes](../coverage-and-reports/README.es.md) · [Siguiente: Un pipeline más rápido](../a-faster-pipeline/README.es.md)
