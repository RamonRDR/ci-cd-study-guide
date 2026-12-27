# Un pipeline más rápido

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Medir dónde gasta tiempo un pipeline y acortarlo sin quitar una comprobación

## Prerrequisitos

[Checks obligatorios](../required-checks/README.es.md), con el job `result` en `tests.yml`.

## Conceptos

Un pipeline lento cambia la forma de trabajar: la gente junta cambios más grandes y deja de esperar la respuesta. Pero adivinar qué es lento desperdicia esfuerzo. Mide primero, en este orden:

1. **La ejecución:** ¿qué job termina el último? La página de la ejecución muestra [el tiempo de cada job](https://docs.github.com/en/actions/how-tos/monitor-workflows/view-job-execution-time).
2. **El job:** ¿qué paso tarda más? Muchas veces es la preparación, no las pruebas.
3. **El paso:** ¿qué prueba? En Python 3.12, `unittest` responde con `--durations`.

La gente espera el camino más largo, no la suma. Los jobs sin `needs` se ejecutan al mismo tiempo, así que tres jobs independientes tardan lo que tarda el más lento. Usa `needs` solo cuando un job usa el resultado de otro.

Dividir tiene un costo. Cada job prepara su propia máquina de nuevo, y GitHub [redondea hacia arriba los minutos de cada job](https://docs.github.com/en/billing/reference/actions-runner-pricing) cuando cobra un repositorio privado. Diez jobs de cinco segundos no son un buen negocio.

## Ejemplos

Los mismos tres jobs de Stockline se ejecutaron con act de dos formas. En la primera, `test` tenía `needs: lint` y `postgres` tenía `needs: test`. En la segunda, ninguno de los tres tenía `needs`. El job `result` quedó al final en las dos.

Para ver las pruebas más lentas en tu equipo:

```bash
python -m unittest discover -s tests --durations 3
```

## Resultados esperados

Tiempo desde el inicio hasta el final de la ejecución, dos veces para cada forma:

```text
one after the other: 16.8 s and 16.9 s
at the same time:     9.5 s and 9.2 s
```

Las comprobaciones son las mismas, y la espera es poco más de la mitad. Estos números vienen de una máquina Linux que ya tenía las imágenes. En GitHub cada job también espera su runner, así que mide tus propias ejecuciones.

El comando de las pruebas muestra, abreviado:

```text
Slowest test durations
0.512s     test_flow (test_server.ServerTests.test_flow)
0.508s     test_errors (test_server.ServerTests.test_errors)
0.026s     test_simultaneous_withdrawals_never_go_below_zero
Ran 9 tests in 1.058s
```

## Errores comunes

Medir una sola vez: una única ejecución puede ser lenta por azar. Acelerar un paso que ya es rápido: la mitad de 0,1 segundos no cambia nada. Juntar todo en un job para ahorrar máquinas: el primer fallo oculta los demás, porque los pasos siguientes no se ejecutan.

## Seguridad

Parte del tiempo existe por un motivo. No quites los hashes de los paquetes, la comprobación de salud de la base, el límite de tiempo ni una prueba lenta que protege una regla importante. Si una prueba es lenta, hazla rápida o ejecútala en otro job, pero mantenla obligatoria.

## Actividad guiada

Primera parte. Dos pruebas tardan medio segundo cada una, y las dos detienen un servidor al final. En `tests/test_server.py`, el servidor se inicia con esta línea:

```python
thread = threading.Thread(target=self.server.serve_forever)
```

Por defecto, `serve_forever` mira cada 0,5 segundos si recibió un pedido para detenerse. Su primer argumento cambia ese intervalo. Haz más rápidas las dos pruebas sin quitar ninguna comprobación, y mide antes y después.

Segunda parte. `practice/m03/a-faster-pipeline/start/tests.yml` recibió una "mejora de velocidad". En la carpeta de la guía:

```bash
python practice/check.py m03/a-faster-pipeline
```

```text
Checking practice/m03/a-faster-pipeline/start/tests.yml
problem: missing command: python -W error -m unittest discover -s tests
problem: jobs.test.needs: expected (nothing), found lint
problem: jobs.postgres.needs: expected (nothing), found test
problem: jobs.lint.steps.1.with.cache: expected pip, found (nothing)
Result: 4 problem(s).
```

Di qué problema quitó una comprobación y cuáles solo cuestan tiempo. Repara el archivo y compara con la [respuesta](../answers/README.es.md#un-pipeline-más-rápido).

## Resumen

Mide la ejecución, el job y el paso. Ejecuta los jobs independientes al mismo tiempo, arregla la parte lenta y cuenta las pruebas antes y después: un pipeline que comprueba menos no es un pipeline más rápido.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Checks obligatorios](../required-checks/README.es.md)
