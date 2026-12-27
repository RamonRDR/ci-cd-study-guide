# Timeouts y fallos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Limitar el tiempo de un job y decidir qué fallos detienen el pipeline

## Prerrequisitos

[Matriz de ejecuciones](../matrix-builds/README.es.md).

## Conceptos

Un comando que espera una respuesta que nunca llega no falla. Se queda ahí, retiene el pull request y gasta tiempo de máquina. Un límite convierte "atascado" en "falló", que alguien puede ver y corregir.

`timeout-minutes` existe para el job y para cada paso, en minutos enteros. Sin él, un job puede durar [360 minutos](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idtimeout-minutes). Elige el número mirando ejecuciones reales: toma la más lenta entre las normales y deja un margen, por ejemplo el doble de ese tiempo. Un límite en un paso muestra qué comando se atascó.

La otra decisión es qué fallos detienen el pipeline. El comportamiento por defecto es bueno: un paso que falla detiene el job, y un job que falla hace fallar la ejecución. `continue-on-error` cambia eso. En un paso, el job sigue como si el paso hubiera pasado. En un job, la ejecución puede pasar aunque ese job falle.

Por eso un paso tiene dos resultados:

- `steps.ID.outcome` es lo que ocurrió.
- `steps.ID.conclusion` es lo que cuenta, después de aplicar `continue-on-error`.

## Ejemplos

El equipo quiere un changelog, pero no todos lo escriben todavía. En un pull request, su ausencia solo da un aviso. En `main`, detiene el pipeline:

```yaml
name: Failures
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Look for the changelog
        id: changelog
        continue-on-error: ${{ github.event_name == 'pull_request' }}
        run: test -f CHANGELOG.md
      - name: Warn
        if: steps.changelog.outcome == 'failure'
        env:
          OUTCOME: ${{ steps.changelog.outcome }}
          CONCLUSION: ${{ steps.changelog.conclusion }}
        run: echo "::warning::No CHANGELOG.md (outcome $OUTCOME, conclusion $CONCLUSION)"
      - name: Run the tests
        timeout-minutes: 2
        run: python3 -m unittest discover -s tests
```

## Resultados esperados

Con act y sin el archivo, el pull request mostró esto y terminó verde:

```text
::warning::No CHANGELOG.md (outcome failure, conclusion success)
Ran 9 tests in 1.083s
OK
```

En un push, la misma falta del archivo detuvo el job en el segundo paso, y las pruebas no se ejecutaron. En una prueba separada, un paso con `timeout-minutes: 1` y un comando de 90 segundos se interrumpió después de un minuto, y el job falló.

## Errores comunes

Leer `conclusion` para descubrir un fallo que se permitió: dice `success`; lee `outcome`. Subir el límite cada vez que se alcanza: primero encuentra qué se volvió lento. Elegir un límite igual al tiempo normal: un día lento hace fallar un cambio bueno.

## Seguridad

`continue-on-error: true`, escrito como valor fijo, oculta el fallo para siempre, y el verificador de esta guía lo rechaza. Si una comprobación puede fallar por ahora, escribe la condición, muestra un aviso como en el ejemplo y fija una fecha para hacerla obligatoria. Nunca permitas fallos en las pruebas ni en las comprobaciones de seguridad.

## Actividad guiada

Primera parte. Estos son los pasos de un job que se ejecuta en un push. Escribe cuáles de los textos one, two, three y four se imprimen, y si el job termina verde o rojo:

```yaml
steps:
  - name: Optional
    id: optional
    continue-on-error: ${{ github.event_name == 'push' }}
    run: exit 3
  - name: One
    if: failure()
    run: echo "one"
  - name: Two
    if: steps.optional.outcome == 'failure'
    run: echo "two"
  - name: Three
    if: steps.optional.conclusion == 'failure'
    run: echo "three"
  - name: Required
    run: exit 4
  - name: Four
    run: echo "four"
```

Segunda parte. Las últimas 20 ejecuciones de un job tardaron entre 3 y 4 minutos, excepto una que tardó 6 porque la red estaba lenta. No tiene límite. ¿Qué `timeout-minutes` eliges: 4, 12 o 120? ¿Qué causa cada uno de los otros dos?

Tercera parte. Di qué fallos deben detener el pipeline y cuáles pueden ser solo un aviso por ahora: las pruebas unitarias, una nueva comprobación ortográfica de la documentación, la construcción del paquete.

Compara con la [respuesta](../answers/README.es.md#timeouts-y-fallos).

## Resumen

Da a cada job un límite basado en su tiempo real. Deja que los fallos detengan el pipeline, y permite uno solo con una condición escrita y un aviso visible. `outcome` dice lo que ocurrió, y `conclusion` dice lo que cuenta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Matriz de ejecuciones](../matrix-builds/README.es.md) · [Siguiente: Concurrencia](../concurrency/README.es.md)
