# Quiz Junior: respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pregunta 1

**Respuesta:** C. Un paso rojo, porque el código de salida no es cero

El pipeline lee el código de salida, y cualquier número distinto de cero es un fallo. El código 2 suele indicar un uso incorrecto del comando, pero para el paso es tan rojo como 1. El texto que muestra el programa es para las personas: puede ser amable y venir con un fallo, o parecer alarmante y venir con cero.

**Lecciones:** [El proyecto Stockline](../../../modules/m00/the-stockline-project/README.es.md)

## Pregunta 2

**Respuesta:** A. Quitar el botón, para que cada cambio aprobado vaya a producción

Lo que separa la entrega del despliegue continuo es quién decide. Hoy decide una persona, así que esto es entrega continua, y de las buenas. Sin el botón, cada cambio que pasa las comprobaciones llega a los usuarios. Construir de nuevo haría que producción recibiera un archivo que nadie probó, y las pruebas en más ramas mejoran la integración, no el último paso. Un horario diario cambia la hora de la entrega, pero agrupa cambios en lugar de enviar cada uno.

**Lecciones:** [Integración, entrega y despliegue](../../../modules/m00/integration-delivery-deployment/README.es.md)

## Pregunta 3

**Respuesta:** D. El token del job no tiene permiso para uno de los pasos

Las herramientas locales leen el archivo o ejecutan los comandos con tu propio acceso. Ninguna usa el token del job, así que solo una ejecución real muestra un permiso que falta. Una clave mal escrita la encuentra actionlint, un límite de tiempo ausente lo encuentra el verificador de la guía, y una carpeta equivocada aparece al ejecutar el comando.

**Lecciones:** [Comprobar workflows localmente](../../../modules/m00/checking-workflows-locally/README.es.md)

## Pregunta 4

**Respuesta:** B. Dos: una por el pull request y una por el commit posterior

En `push`, el filtro mira la rama que recibió el commit. Esa rama es `add-report`, así que ninguno de los dos envíos coincide. En `pull_request`, mira la rama que recibirá el cambio, que es `main`. Abrir el pull request inicia una ejecución, y el commit nuevo inicia otra, porque los tipos predeterminados incluyen `synchronize`. Una ejecución nueva no borra la anterior.

**Lecciones:** [Eventos y filtros](../../../modules/m01/events-and-filters/README.es.md)

## Pregunta 5

**Respuesta:** Verdadero

Aquí es fácil mezclar dos cosas. El shell es nuevo en cada paso, así que las variables y `cd` se pierden. La máquina es la misma hasta el final del job, así que los archivos y los programas instalados permanecen. Otro job es el caso en el que el programa faltaría.

**Lecciones:** [Jobs y runners](../../../modules/m01/jobs-and-runners/README.es.md), [Steps y shells](../../../modules/m01/steps-and-shells/README.es.md)

## Pregunta 6

**Respuesta:** D. El commit después de `@` está acortado, y debe estar completo

Después de `@` hay solo siete caracteres del commit. GitHub no acepta un commit acortado, y el verificador pide los 40 caracteres. El comentario informa a las personas y no decide nada. El workflow ya declara `permissions`, y el único job del archivo no necesita `needs`. `persist-credentials: false` es correcto para un job que solo lee el código una vez.

**Lecciones:** [Usar actions](../../../modules/m01/using-actions/README.es.md)

## Pregunta 7

**Respuesta:** `5`

Dos sistemas y tres versiones dan seis combinaciones. El elemento de `exclude` tiene los dos valores, así que quita exactamente una: Windows con 3.14. Si tuviera solo `python: "3.14"`, quitaría esa versión en los dos sistemas, y quedarían cuatro jobs.

**Lecciones:** [Matriz de ejecuciones](../../../modules/m02/matrix-builds/README.es.md)

## Pregunta 8

**Respuesta:** C. Después de 2 minutos el paso falla, `Show the log` se ejecuta, y el job queda rojo

El límite del paso llega primero y convierte un paso atascado en un paso con fallo. Desde ahí valen las reglas de siempre: los pasos sin condición se omiten, el que tiene `failure()` se ejecuta, y el job queda rojo. El límite del job solo importaría si la suma de los pasos llegara a 10 minutos. Un límite no es un `continue-on-error`, así que no se perdona nada.

**Lecciones:** [Timeouts y fallos](../../../modules/m02/timeouts-and-failures/README.es.md), [Funciones de estado y limpieza](../../../modules/m02/status-functions-and-cleanup/README.es.md)

## Pregunta 9

**Respuesta:** Falso

La primera prueba calcula una comparación y no hace nada con la respuesta. Sin una aserción, una prueba pasa cuando no aparece ningún error, así que las dos pasan y el código de salida es 0. El pipeline no puede notarlo: ejecuta las preguntas que alguien escribió, y aquí una de ellas nunca se hizo. La reparación es `self.assertLessEqual(5, 4)`, que falla como debe.

**Lecciones:** [Pruebas en el pipeline](../../../modules/m03/tests-in-the-pipeline/README.es.md)

## Pregunta 10

**Respuesta:** A. Nada: el resultado es bueno, y la próxima ejecución debería volver a ser rápida

Una caché puede desaparecer en cualquier momento, y un job sano solo es más lento sin ella. Este hizo todo su trabajo y probablemente guardó una caché nueva al final. Una segunda ejecución mostraría un verde que ya tienes. Un job que falla sin la caché convierte algo opcional en una dependencia. Omitir la instalación sería probar con paquetes que quizá no existan.

**Lecciones:** [Caché de dependencias](../../../modules/m03/caching-dependencies/README.es.md)

## Pregunta 11

**Respuesta:** B. `pull-requests: write`, solo en el job `comment`

El job necesita una cosa, así que su lista tiene una línea. La lista de un job reemplaza a la general, y aquí eso es bueno: el job no necesita el código. Al principio del archivo, la misma línea también llegaría al job que ejecuta las pruebas. `contents: write` trata de archivos, ramas y releases, no de comentarios, y `write-all` da todo para evitar leer un mensaje de error.

**Lecciones:** [Permisos del token](../../../modules/m04/token-permissions/README.es.md)

## Pregunta 12

**Respuesta:** `True False`

Un checksum se calcula a partir del contenido y no conoce el nombre del archivo. La copia tiene los mismos bytes con otro nombre, así que la primera comparación es verdadera. Después se añade un salto de línea al final. Nadie lo ve en la pantalla, pero el contenido es distinto, y el checksum también.

**Lecciones:** [Compartir artefactos entre jobs](../../../modules/m05/sharing-artifacts/README.es.md)

---

[Guía](../../../docs/localized/README.es.md) · [Volver a los enunciados](../../../quizzes/junior/README.es.md)
