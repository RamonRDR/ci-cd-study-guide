# De un check fallido a la corrección

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seguir un check fallido desde el pull request hasta su causa y demostrar la corrección con una nueva ejecución

## Prerrequisitos

[Comprobar workflows localmente](../checking-workflows-locally/README.es.md), con el workflow `tests.yml` en la rama `main` de tu repositorio de práctica.

## Conceptos

Un check es el resultado de un job que se muestra junto a un commit o a un pull request. Rojo no es un desastre. Es una pregunta que llegó antes que el cambio: ¿qué es distinto de lo que esperábamos?

Sigue siempre el mismo camino:

1. En el pull request, abre el check que falló y, dentro de él, el paso que falló.
2. Lee el primer error, no solo la última línea.
3. Ejecuta el mismo comando en tu equipo y mira el mismo fallo.
4. Corrige la causa, mira cómo pasa y envía un commit nuevo a la misma rama.
5. Confirma que la nueva ejecución pertenece al commit nuevo.

El botón "Re-run jobs" repite [el mismo commit](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs). Ayuda cuando falló la red. No puede probar una corrección que no enviaste.

## Ejemplos

Crea una rama y planta un error. En `app/stock.py`, cambia `if quantity < 0:` por `if quantity <= 0:`. Parece inofensivo. Después envíalo y abre un pull request en GitHub:

```bash
git switch -c change-limit
git commit -am "refactor: change the stock limit"
git push -u origin change-limit
```

## Resultados esperados

El check `test` se pone rojo. El paso "Run the tests" muestra, en forma reducida:

```text
FAIL: test_simultaneous_withdrawals_never_go_below_zero
AssertionError: Tuples differ: ({'BOLT-M8': 1}, 4) != ({'BOLT-M8': 0}, 3)
Ran 9 tests in 1.054s
FAILED (failures=1)
```

Léelo: había 5 unidades y 8 retiradas de una unidad. La prueba esperaba 0 unidades y 3 rechazos, y obtuvo 1 unidad y 4 rechazos. Ahora la API se niega a vender la última unidad. Esta salida viene del mismo comando en un equipo Linux; el pull request con el fallo no se abrió en GitHub para esta lección.

Devuelve la línea a `if quantity < 0:`, ejecuta las pruebas en tu equipo, haz el commit y el push. El pull request recibe una nueva ejecución, y queda verde.

## Errores comunes

Pulsar "Re-run jobs" una y otra vez: el mismo commit da la misma respuesta. Cambiar la prueba para que acepte el número nuevo: primero decide cuál de los dos está mal. Buscar solo en la última línea del log: dice que el paso falló, no por qué.

## Seguridad

No pongas verde un check silenciando el fallo. Dos líneas hacen eso: `continue-on-error: true` y `|| true` al final de un comando. La ejecución sigue existiendo, y ya nadie recibe un aviso.

## Actividad guiada

Primera parte. En una rama nueva, planta otro error: en `app/stock.py`, quita ` or change == 0` de la condición. Antes de ejecutar nada, escribe qué regla de la API desaparece. Después ejecuta las pruebas en tu equipo. ¿Cuántos fallos aparecen, y tienen una causa o varias?

Segunda parte. Alguien con prisa cambió el workflow en `practice/m00/a-failing-check/start/tests.yml`, y desde entonces siempre está verde. En la carpeta de la guía:

```bash
python practice/check.py m00/a-failing-check
```

```text
Checking practice/m00/a-failing-check/start/tests.yml
problem: job test: continue-on-error hides a failure
problem: job test, step 3: the command ignores its own failure
problem: missing command: python -m unittest discover -s tests
Result: 3 problem(s).
```

Repáralo y explica por qué un solo cambio no basta. Compara con la [respuesta](../answers/README.es.md#de-un-check-fallido-a-la-corrección).

## Resumen

Ve del check al paso, del paso al primer error, y de ahí al mismo fallo en tu equipo. La corrección se demuestra con una nueva ejecución en el commit nuevo, nunca ocultando la roja.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Comprobar workflows localmente](../checking-workflows-locally/README.es.md)
