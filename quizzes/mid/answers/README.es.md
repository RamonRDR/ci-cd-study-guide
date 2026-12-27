# Quiz Mid-level: respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pregunta 1

**Respuesta:** `0`

`grep` no encuentra nada y termina con código 1, mientras `wc` recibe un texto vacío y muestra 0. Con `shell: bash`, `pipefail` está activo, así que el fallo de `grep` se vuelve el fallo de toda la cadena, y `-e` detiene el paso antes de `checked`. Sin la clave `shell`, Ubuntu usa solo `bash -e`: valdría el código de `wc`, `checked` aparecería, y el paso quedaría verde.

**Lecciones:** [Steps y shells](../../../modules/m01/steps-and-shells/README.es.md)

## Pregunta 2

**Respuesta:** B. El job se ejecuta, porque el nombre de la rama tiene ese texto dentro

`github.ref` tiene el nombre completo, `refs/heads/fix-release-notes`, y `contains` busca el texto en cualquier posición. Así el anuncio sale para una rama, y no saldría para la etiqueta `v0.3.0`, que no tiene esa palabra. La condición que dice lo que el equipo quiere es `startsWith(github.ref, 'refs/tags/v')`.

**Lecciones:** [Expresiones y condiciones](../../../modules/m02/expressions-and-conditions/README.es.md)

## Pregunta 3

**Respuesta:** D. El merge queda bloqueado, esperando una comprobación que nunca llegará

La regla solo conoce un nombre. El job ahora se presenta como `test (3.13)`, y nadie informa el nombre anterior, así que el pull request espera sin ninguna comprobación roja. Nada mueve la regla al nombre nuevo, y una comprobación que nunca se presenta no cuenta como omitida. Por eso es mejor exigir un job de nombre estable que dependa de todos los demás.

**Lecciones:** [Checks obligatorios](../../../modules/m03/required-checks/README.es.md), [Matriz de ejecuciones](../../../modules/m02/matrix-builds/README.es.md)

## Pregunta 4

**Respuesta:** A. `127.0.0.1:5544`

En `ports`, el primer número es el puerto del runner y el segundo es el del contenedor. Las pruebas se ejecutan en el runner, así que llaman al primero, en `127.0.0.1`. El nombre `db` solo existe en la red de los contenedores, y sería correcto, con el puerto 5432, si el propio job tuviera `container`.

**Lecciones:** [Contenedores de servicio](../../../modules/m03/service-containers/README.es.md)

## Pregunta 5

**Respuesta:** `Title: fix $(date) in reports`

El shell reemplaza `$TITLE` por su valor y no vuelve a leer ese valor como código, así que `$(date)` sigue siendo texto. Esa es la razón para usar `env`. Con `${{ }}` dentro de `run`, el título sería parte del script antes de que el shell empiece, y la fecha aparecería en su lugar. En ese caso, quien escribe el título elige un comando de tu job.

**Lecciones:** [Inyección de script](../../../modules/m04/script-injection/README.es.md)

## Pregunta 6

**Respuesta:** D. Nada: se ejecuta el mismo código, y el comentario ahora está mal

Las dos líneas tienen el mismo commit, y solo el commit decide qué se ejecuta. El comentario es una nota para las personas, y ahora es falso: quien lo lea después creerá que la actualización se hizo. Las comprobaciones verdes no dicen nada aquí, porque probaron otra vez la versión anterior. El pull request correcto cambia el SHA y el comentario juntos, y comparas los dos con `git ls-remote`.

**Lecciones:** [Actualizar dependencias](../../../modules/m04/updating-dependencies/README.es.md), [Fijar actions](../../../modules/m04/pinning-actions/README.es.md)

## Pregunta 7

**Respuesta:** A. Poner el sistema en el nombre: `report-${{ matrix.os }}`

Dentro de una ejecución, cada artefacto tiene su propio nombre, y el segundo job que pide `report` es rechazado. El valor de la matriz da dos nombres, y conservas los dos informes. Con `overwrite: true`, el último job borra el informe del otro. `continue-on-error` oculta este problema y cualquier otro del envío. Ejecutar el job de nuevo encuentra el mismo nombre ocupado.

**Lecciones:** [Qué guardar de una ejecución](../../../modules/m05/what-to-keep/README.es.md), [Compartir artefactos entre jobs](../../../modules/m05/sharing-artifacts/README.es.md)

## Pregunta 8

**Respuesta:** `same`

El único cambio fue en `tests`, y las pruebas no entran en el paquete. La entrada de la construcción es igual, y una construcción reproducible da entonces bytes iguales, aunque se hizo dos veces. Si grabara la fecha actual en el archivo, la respuesta normalmente sería la otra, y el checksum ya no diría si el programa cambió.

**Lecciones:** [Builds reproducibles](../../../modules/m05/reproducible-builds/README.es.md)

## Pregunta 9

**Respuesta:** C. Integrar el cambio que sube la versión, borrar la etiqueta y crearla en ese commit

La comprobación dice que la etiqueta apunta a un commit anterior al cambio de versión. El commit no puede cambiar, así que hay que crear la etiqueta de nuevo en el correcto. Borrarla es aceptable solo porque nada se publicó con ella; después de una publicación, la respuesta sería una versión nueva. Repetir la ejecución usa el mismo commit y da el mismo mensaje. Hacer que el número salga de la etiqueta, u omitir la comprobación, entrega un programa que responde 0.2.0.

**Lecciones:** [Una sola fuente de la versión](../../../modules/m06/one-source-of-version/README.es.md), [Una release desde una etiqueta](../../../modules/m06/release-from-a-tag/README.es.md)

## Pregunta 10

**Respuesta:** D. 2.0.0, porque una petición que funciona hoy será rechazada

Una release tiene un número, y el cambio de efecto más fuerte lo decide. El primero es una corrección y el segundo es una adición, pero el tercero rompe a todo cliente que envía movimientos hoy. El tamaño del trabajo no importa, y añadir un campo no es inofensivo cuando es obligatorio. Si `reason` fuera opcional, 1.5.0 sería correcto.

**Lecciones:** [Elegir una versión](../../../modules/m06/choosing-a-version/README.es.md)

## Pregunta 11

**Respuesta:** Falso

La aprobación protege a un job que declara el entorno, no a un servidor. `migrate` no tiene `environment`, así que cambia la base de datos de producción apenas pasan las pruebas, y la pregunta llega cuando la mitad del despliegue ya está hecha. Pon `environment: production` también en `migrate`. Su contraseña debe ser un secreto de ese entorno, para que ningún job la use sin pasar por la puerta.

**Lecciones:** [Entornos y aprobación](../../../modules/m07/environments-and-approval/README.es.md), [Cambios en la base de datos](../../../modules/m07/database-changes/README.es.md)

## Pregunta 12

**Respuesta:** B. El comando escribe el nombre con mayúscula

Los dos hechos están en el log: la carpeta tiene `dev.txt`, y el comando pide `Dev.txt`. Windows trata los dos nombres como el mismo archivo, y Linux no. La lista también descarta las otras ideas. El código llegó y la carpeta es correcta, porque los archivos aparecen, y Git no ignoró el archivo. Corrige el nombre en el comando, no el runner.

**Lecciones:** [Funciona localmente, falla en CI](../../../modules/m08/works-locally-fails-in-ci/README.es.md)

---

[Guía](../../../docs/localized/README.es.md) · [Volver a los enunciados](../../../quizzes/mid/README.es.md)
