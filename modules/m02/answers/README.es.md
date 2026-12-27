# M02: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Variables y contextos

Primera parte, como la imprimió act:

```text
1: test.db 9000
2: main.db 8090
3: late.db 8090
```

- Línea 1: el comando cambió `STOCKLINE_DB` solo dentro de su propio shell, y el puerto del paso gana al del job.
- Línea 2: empieza un shell nuevo, así que el cambio del paso One desapareció. El valor nuevo en `GITHUB_ENV` no sirve al paso que lo escribe.
- Línea 3: llegó `late.db`. `BRNCH` no existe, así que no se imprime nada después del puerto, y el paso queda verde.

Segunda parte:

1. `env` de ese paso. Ningún otro paso puede usarlo por error.
2. Una variable del repositorio, leída con `vars`. El cambio se hace en la página, sin un commit.
3. También `vars`. El `if` de un job no puede leer `env`, y actionlint lo avisa: "context "env" is not allowed here".

[Volver a la lección](../variables-and-contexts/README.es.md)

## Expresiones y condiciones

Con act, un push en `main` y `SHOW_VERSION` igual a `false`, el archivo inicial hizo lo contrario de lo que el equipo quiere en los tres casos:

- "Show the version" se ejecutó. El texto `false` no está vacío, así que cuenta como verdadero. Compáralo: `vars.SHOW_VERSION == 'true'`.
- "Greet the pull request" se ejecutó en un push. Solo el nombre del evento estaba dentro de las marcas, así que la condición se convirtió en el texto `push == 'pull_request'`. Este es el único error que encuentra actionlint.
- "Announce main" no se ejecutó. `github.ref` tiene el nombre completo, `refs/heads/main`.

La ejecución quedó verde, así que nada avisaría al equipo. Con el [archivo reparado](../../../practice/m02/expressions-and-conditions/answer/checks.yml), solo "Announce main" se ejecutó en el push; en un pull request con `SHOW_VERSION` igual a `true`, solo se ejecutaron los otros dos.

[Volver a la lección](../expressions-and-conditions/README.es.md)

## Outputs de steps y jobs

Con act, el archivo inicial imprimió esto, y los dos jobs quedaron verdes:

```text
Stockline has  tests
```

- El movimiento 1 está roto dos veces: el paso no tiene `id`, y la línea solo va al log. Añade `id: tests` y `>> "$GITHUB_OUTPUT"`.
- Falta el movimiento 3. Sin `needs: count`, los dos jobs empiezan juntos, y `report` no puede ver al otro.
- El movimiento 4 lee el lugar equivocado. `steps` contiene solo los pasos de `report`; el valor de otro job está en `needs.count.outputs.total`.

Solo el movimiento 2 estaba bien. Con el [archivo reparado](../../../practice/m02/step-and-job-outputs/answer/count.yml), act imprimió "Stockline has 9 tests". actionlint también encuentra las dos lecturas que no llevan a ninguna parte, pero no el `>>` que falta: para él, un comando es solo texto.

[Volver a la lección](../step-and-job-outputs/README.es.md)

## Dependencias entre jobs

Estos resultados vienen de tres ejecuciones con act:

| Caso | package | smoke | notify | Ejecución completa |
|---|---|---|---|---|
| 1 | success | success | skipped | success |
| 2 | skipped | skipped | success | failure |
| 3 | skipped | skipped | skipped | success |

- En el caso 2, `notify` no necesita `lint` directamente y se ejecuta igual: `failure()` mira todos los jobs anteriores de la cadena.
- En el caso 3, nadie recibe un aviso. Omitido no es fallido, así que `failure()` es falso y la ejecución queda verde.

Si la ausencia del paquete importa, `notify` puede preguntar por ella: `${{ !cancelled() && needs.package.result != 'success' }}`.

[Volver a la lección](../job-dependencies/README.es.md)

## Matriz de ejecuciones

1. Cinco jobs. act creó cinco, y todos quedaron verdes.
2. Solo una: Ubuntu con Python 3.12, cinco veces. `runs-on` y `python-version` tenían valores fijos, así que la matriz no cambió nada más que el número de jobs.

El elemento de `include` tenía solo `python: "3.14"`. No puede unirse a las combinaciones existentes, porque reemplazaría su versión de Python, así que se convierte en una combinación propia, sin `os`. Mientras `runs-on` era fijo, nadie lo notó. Con `runs-on: ${{ matrix.os }}`, ese job pediría un runner con nombre vacío. Necesita `os: ubuntu-latest`.

El archivo reparado está [aquí](../../../practice/m02/matrix-builds/answer/matrix.yml). Con act solo se ejecutaron sus combinaciones con Python 3.12. Una forma rápida de encontrar este problema en tu proyecto: abre un job y busca la versión en el log, en lugar de confiar en su nombre.

[Volver a la lección](../matrix-builds/README.es.md)

## Timeouts y fallos

Primera parte. act imprimió solo "two", y el job terminó rojo.

- "one" no aparece: el fallo de `Optional` se permitió, así que en ese momento nada ha fallado para `failure()`.
- "two" aparece: `outcome` conserva el resultado real.
- "three" no aparece: `conclusion` es `success`.
- "four" no aparece: `Required` falló sin permiso, y el comportamiento por defecto es detenerse.

Segunda parte. 12 es el doble de la ejecución normal más lenta. Con 4, una red lenta hace fallar un cambio bueno. Con 120, un job atascado retiene al equipo dos horas antes de que alguien vea un check rojo.

Tercera parte. Las pruebas y la construcción deben detenerlo: sin ellas no hay nada seguro que entregar. La comprobación ortográfica puede empezar como aviso, con una condición y una fecha para volverse obligatoria.

[Volver a la lección](../timeouts-and-failures/README.es.md)

## Concurrencia

1. La ejecución del pull request 7 se cancela, aunque no tiene nada que ver con el número 8. Quien lo abrió ve un check que no terminó.
2. El despliegue se interrumpe a la mitad por un pull request que solo quería ejecutar pruebas. Este es el problema más grave del archivo.

El [archivo reparado](../../../practice/m02/concurrency/answer/delivery.yml) tiene un grupo para cada pull request, un grupo para cada ejecución en `main` y un grupo para los despliegues. Con él, las tres ejecuciones de `main` prueban en paralelo. El primer despliegue empieza, el segundo espera, y el tercero ocupa el lugar del segundo. Así que se ejecutan dos despliegues, el primero y el último, si las pruebas tardan más o menos lo mismo.

Normalmente eso es lo que quieres, porque la última versión contiene los cambios de la segunda. Si cada versión debe desplegarse, por ejemplo para aplicar un paso propio, usa `queue: max` en lugar de `cancel-in-progress: false`. Esta respuesta viene de las reglas documentadas, no de una ejecución.

[Volver a la lección](../concurrency/README.es.md)

## Funciones de estado y limpieza

Ninguno de los tres. Para verlo, una copia de cada archivo consultó `/healthz`, una dirección que no existe. En act, la última línea del archivo inicial fue el error de `curl`:

```text
curl: (22) The requested URL returned error: 404
```

La API también siguió viva en segundo plano y dejó el puerto ocupado para el siguiente programa. En un runner de GitHub, la máquina se descarta y el problema se va con ella. En tu propio equipo, o con algo creado fuera del runner, se queda.

Con el [archivo reparado](../../../practice/m02/status-functions-and-cleanup/answer/smoke.yml), los tres pasos empezaron y el job siguió rojo. La API se detuvo. El envío en sí no pudo completarse en act. En un equipo Linux, la misma consulta deja esta línea en `server.log`, que explica el fallo:

```text
127.0.0.1 "GET /healthz HTTP/1.1" 404 -
```

- "Explain the failure" tenía una pregunta correcta y ningún `failure()`, así que el `success()` oculto lo detuvo.
- "Keep the log" no tenía condición, así que guardaba el log solo cuando nadie lo necesitaba.
- "Stop the API" se ejecutaba solo tras un éxito, y `|| true` ocultaría una limpieza que no funciona.
- `steps.start.outcome == 'success'` evita un segundo error: si el código nunca llegó, la API nunca empezó y `server.pid` no existe.

[Volver a la lección](../status-functions-and-cleanup/README.es.md)
