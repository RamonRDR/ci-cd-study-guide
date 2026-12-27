# M07: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Qué cambia un despliegue

Primera parte:

1. Solo una release. Nada cambia para quien usa producción.
2. Solo un despliegue. Cambia la imagen. Quizás también deba cambiar la configuración, y los datos escritos por 0.2.1 se quedan.
3. Ninguna de las dos. Una imagen quedó más fácil de encontrar. Sería un despliegue sorpresa si un servidor usara `:main` y se reiniciara hoy.
4. Un despliegue, y la release pudo ocurrir antes. Cambian la imagen y los datos. Una lección posterior muestra por qué la columna dificulta la vuelta.

Segunda parte. En 8095, la misma versión y los mismos 10 tornillos: el contenedor es nuevo, y el volumen es el mismo. En 8090, nadie responde:

```text
{"version": "0.2.0"}
{"BOLT-M8": 10}
curl: (7) Failed to connect to 127.0.0.1 port 8090 after 0 ms: Couldn't connect to server
```

No cambió ningún código, no hubo ninguna release, y aun así todos los clientes con la dirección antigua dejaron de funcionar. Un despliegue de configuración merece el mismo cuidado que uno de código.

[Volver a la lección](../what-a-deployment-changes/README.es.md)

## Entornos y aprobación

1. Nadie la pide. `prod` no es `production`, así que GitHub crea un tercer entorno, vacío y sin reglas. En Settings aparece junto a los otros dos. El archivo parece protegido, y eso es peor que un archivo sin `environment`.
2. `This job works with the  warehouse`. Sin `environment`, el job no recibe las variables del entorno, y un nombre que no existe es un texto vacío. El job `production` tiene el mismo problema, porque `prod` no tiene variables.
3. Según la documentación, los dos entornos aceptan solo `main`, así que `staging` es rechazado y `production` no empieza. Quien tiene acceso de escritura puede cambiar el workflow en una rama, pero no las reglas en Settings.

Sin `needs`, producción pide la aprobación antes de que staging termine. `cancel-in-progress: true` corta un despliegue a la mitad. Después de una aprobación, un job todavía puede esperar a su grupo de concurrencia, y uno más nuevo puede ocupar su lugar, como viste en [Concurrencia](../../m02/concurrency/README.es.md). La documentación no dice si un job que espera una aprobación ya ocupa el grupo, así que no hagas un plan basado en eso. El archivo reparado está [aquí](../../../practice/m07/environments-and-approval/answer/approval.yml). Borra `approval.yml` de tu repositorio por pull request y conserva los dos entornos.

[Volver a la lección](../environments-and-approval/README.es.md)

## Despliegue en staging

1. La primera ejecución publica y mueve `main`. Antes de que empiece su staging, la segunda también publica y mueve `main`. Ahora `:main` es la segunda imagen, y la primera ejecución prueba esa. Su página muestra el primer commit en verde. El label `revision` del resumen dice la verdad, pero solo a quien compara.
2. "Record what is running", en la línea de `curl`: el paso pregunta antes de que el programa escuche. En un día rápido, el mismo archivo está verde. Una imagen que nunca llega a estar sana da el mismo mensaje que una que solo es lenta.
3. En la página Deployments, porque el job no tiene `environment`. Por el mismo motivo, no se consulta la regla que acepta solo `main`.

El archivo también da al job permiso para escribir paquetes, que nunca necesita, y olvida el contenedor después de un fallo. El archivo reparado está [aquí](../../../practice/m07/deploying-to-staging/answer/image.yml).

[Volver a la lección](../deploying-to-staging/README.es.md)

## Comprobaciones después del despliegue

1. La segunda pregunta. El servicio está bien, y no es el que querías:

```text
ok  healthy
deployment refused: expected version 0.2.1, found {'version': '0.2.0'}
```

2. La primera. En realidad, Compose ya se detiene antes, con código 1, porque el programa terminó. En el pipeline, el paso de la comprobación ni siquiera se ejecutaría:

```text
container stockline-api-1 exited (1)
deployment refused: not healthy after 5 seconds: <urlopen error [Errno 111] Connection refused>
```

El texto después de "5 seconds" depende de tu sistema.

3. Ninguna. Construimos esa imagen, y la comprobación dijo "The deployment works." Mira las cantidades que devuelve `/movements` y nunca pregunta a `/stock`. La pregunta que falta es: después del movimiento de una unidad, ¿`/stock` muestra `DEPLOY-CHECK` con esa unidad?

No añadas todas las preguntas que imagines. Una comprobación después del despliegue debe terminar en segundos, porque las personas la esperan para decidir si vuelven atrás. Un error en una respuesta es trabajo de las pruebas; esta comprobación es para lo que solo el servicio en ejecución puede mostrar.

[Volver a la lección](../checks-after-deployment/README.es.md)

## Volver atrás

Primera parte. La versión mala está sana e incluso responde la cantidad correcta, 15, porque calcula antes de escribir. La comprobación encuentra la mentira:

```text
{"sku": "BOLT-M8", "quantity": 15}
ok  healthy
ok  version 0.2.1
deployment refused: the two movements gave the quantities [1, 1]
```

Después del rollback el servicio funciona, y el inventario sigue mal:

```text
The deployment works.
{"BOLT-M8": 20, "DEPLOY-CHECK": 0}
```

Hay 15 tornillos en el estante. La versión mala escribió 10 para una entrega de 5, y el volumen lo guardó. Corrígelo con un movimiento nuevo de -5, que deja rastro, y no editando la tabla. En un caso real, primero encuentras todos los movimientos registrados entre los dos despliegues. Es una razón más para anotar la hora de cada uno.

Las pruebas de Stockline también encuentran este error, con 4 fallos. Construiste la imagen a mano, sin ellas, y así es como llega una versión como esa.

Segunda parte:

- El input entra directo en el comando, y nadie comprueba su forma. Un digest al que le falta un carácter se descubre solo más tarde, cuando falla la descarga. Un texto con comillas pasa a ser parte del script.
- Sin `environment`, cualquiera con acceso de escritura cambia producción sin aprobación. Una puerta de emergencia sin cerradura se usa todos los días.
- Con el grupo `rollback`, un despliegue que sigue en marcha puede terminar después del rollback y poner otra vez la versión mala.
- Sin la comprobación, la ejecución está verde cuando arranca el contenedor, aunque hayas copiado el digest de la versión mala.

El archivo reparado está [aquí](../../../practice/m07/rolling-back/answer/rollback.yml).

[Volver a la lección](../rolling-back/README.es.md)

## Cambios en la base de datos

1. Todo lo que nombra la columna antigua deja de funcionar, incluso 0.4.0, que solo la escribe:

```text
contract  error  error  error  ok
```

2. Después de `migrate`, a 0.3.0 sin ningún cuidado: escribe las dos columnas. También a 0.2.0, pero sus filas nuevas dejan `units` vacía, así que rellena otra vez antes de que vuelva 0.4.0. Después de `contract`, a ninguna. El único camino es hacia delante, con una 0.5.1 corregida, o una copia de seguridad y la pérdida de lo que vino después.
3. `change INTEGER NOT NULL`. La versión 0.5.0 ya no escribe `change`, y la tabla rechaza una fila sin ella: `NOT NULL constraint failed: movements.change`.
4. Permitir que la columna antigua quede vacía. En PostgreSQL es un comando, que ejecutamos en una base de datos desechable; la inserción que fallaba antes funcionó después:

```sql
ALTER TABLE movements ALTER COLUMN change DROP NOT NULL;
```

Así 0.4.0 y 0.5.0 funcionan juntas, y eliminas la columna cuando 0.5.0 ya haya demostrado que está bien. Hasta entonces puedes volver a 0.4.0, pero las filas de 0.5.0 no tienen `change`, así que no a 0.3.0. SQLite acepta el mismo comando solo [desde la versión 3.53](https://www.sqlite.org/releaselog/3_53_0.html), de 2026: funcionó en la 3.55 y dio un error de sintaxis en la imagen de Python 3.12 de Stockline. En una más antigua, hay que copiar la tabla a una nueva, o detener el servicio un momento mientras se elimina la columna. Con un servidor pequeño, una parada corta y anunciada puede ser el plan honesto más sencillo.

[Volver a la lección](../database-changes/README.es.md)

## Estrategias de despliegue

Primera parte. Green no conoce los tornillos:

```text
{"BOLT-M8": 10}
{"DEPLOY-CHECK": 0}
```

La primera línea es blue y la segunda es green, que solo tiene el rastro de la comprobación. Cada proyecto tiene su propio volumen, así que después del cambio el inventario parece haber desaparecido. Los datos deben estar fuera de las dos copias, por ejemplo en un PostgreSQL que ambas usen. Entonces las dos versiones deben entender las mismas tablas.

Segunda parte. Otras respuestas pueden ser buenas si los motivos lo son:

1. Recreación, después de las 18. No hay nadie durante la parada, y no cuesta nada. El camino de vuelta es recrear con el digest anterior.
2. Rolling. Las copias ya existen, y no hay parada. El camino de vuelta es lento, pero cada cambio es pequeño. Blue-green también sirve, si la tienda acepta pagar doce copias durante el cambio.
3. Canary, porque la duda es sobre personas, y ninguna prueba responde a eso. Necesita un número acordado antes, por ejemplo los pedidos por hora, y quién decide detenerse.
4. Ninguna de las cuatro lo resuelve. Con cualquier estrategia que tenga dos versiones juntas, la antigua se rompe, y con la recreación no puedes volver. Primero divide el cambio en pasos, como en la lección anterior. Después sirve cualquiera.

[Volver a la lección](../deployment-strategies/README.es.md)

## Correcciones urgentes

Primera parte:

1. Solo `stock.txt`. La pantalla no está en esta rama, porque empezó desde producción. El diff tiene un archivo:

```text
 stock.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

2. `main` todavía tiene `limit = 100`, así que el próximo despliegue normal traería el error de vuelta. Después del merge, `main` tiene los dos archivos, la pantalla sin terminar y `limit = 1000`.

Segunda parte. La opción omite las pruebas y la comprobación de staging. Aquí, con act, las 9 pruebas tardaron cerca de un segundo, y la comprobación, menos de uno. El equipo entregó las dos pruebas a cambio de casi nada. En un proyecto donde las pruebas tardan una hora, hazlas más rápidas en un día tranquilo.

Producción ya no espera a staging, y eso es lo que más ahorra, más o menos el tiempo de un despliegue. También es el único ensayo de la imagen. Sin `environment`, no hay ninguna aprobación.

El `if` que falta en `publish` es la puerta abierta. Una ejecución manual en cualquier rama, o un pull request desde una rama del mismo repositorio, publica y sigue hasta producción. El otro `if` que falta mueve la etiqueta `main` a una imagen que no vino de `main`. El archivo reparado está [aquí](../../../practice/m07/urgent-fixes/answer/image.yml), y también es el `image.yml` completo de este módulo.

[Volver a la lección](../urgent-fixes/README.es.md)
