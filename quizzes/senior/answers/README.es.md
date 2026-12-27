# Quiz Senior: respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pregunta 1

**Respuesta:** D. Verde, porque `skipped` no es la palabra que busca

La condición busca una palabra, `failure`, y los tres resultados son `success`, `success` y `skipped`. El paso no se ejecuta, y el job queda verde, aunque no se hizo ninguna prueba de base de datos. `always()` hizo que `result` empezara y no juzga nada. Un job cancelado pasaría del mismo modo. Pide lo que quieres: todo resultado debe ser `success`, y acepta `skipped` en `postgres` solo cuando `changes` diga con un valor claro que no hay nada que probar.

**Lecciones:** [Checks obligatorios](../../../modules/m03/required-checks/README.es.md), [Dependencias entre jobs](../../../modules/m02/job-dependencies/README.es.md)

## Pregunta 2

**Respuesta:** A. Cualquier workflow del repositorio que declare ese entorno, desde cualquier rama

La condición de la nube confía en un nombre, y el entorno decide quién puede usar ese nombre. Sin una regla de ramas o de revisores, una persona que puede enviar una rama escribe un workflow con `environment: production` y recibe un token válido. El token no prueba que el código vino de `main`: cuando el job tiene un entorno, `sub` muestra el entorno en lugar de la rama. El repositorio también está en `sub`, así que los demás quedan fuera. Cierra la puerta en el entorno, con ramas permitidas y una aprobación.

**Lecciones:** [Credenciales temporales](../../../modules/m04/short-lived-credentials/README.es.md), [Entornos y aprobación](../../../modules/m07/environments-and-approval/README.es.md)

## Pregunta 3

**Respuesta:** `refused`

La primera llamada crea la página, y la segunda encuentra los mismos bytes y no cambia nada. Después el código cambia, el paquete tiene otros bytes, y la tercera llamada se niega a reemplazar lo que la gente quizá ya tiene. Devuelve 1, así que el paso se detiene ahí, y `finished` nunca aparece. Es el comportamiento que quieres de una release repetida: libre cuando nada cambió y roja cuando el mismo nombre recibiría otro contenido.

**Lecciones:** [Releases que se pueden repetir](../../../modules/m06/repeatable-releases/README.es.md)

## Pregunta 4

**Respuesta:** C. Como texto de fuera: aceptar solo dígitos y pasar el valor por `env`

En `pull_request`, GitHub usa el archivo de workflow del cambio propuesto, así que una persona desconocida puede decidir todo lo que contiene el artefacto. Son datos de fuera que llegan a un job con un token que escribe. Si solo se aceptan dígitos y el valor va por `env`, el peor caso es un número falso. Traer el código para medir de nuevo es justo el error que esta división evita. Un checksum o una firma hechos en la primera ejecución hablan de dónde vino el archivo, no de su intención.

**Lecciones:** [Pull requests de forks](../../../modules/m04/pull-requests-from-forks/README.es.md)

## Pregunta 5

**Respuesta:** B. Es verdadera: firmar solo en `main` y verificar también con `--source-ref`

La atestación dijo la verdad: este repositorio hizo el archivo, a partir de esa rama. La pregunta del cliente fue demasiado amplia. Firma solo lo que viene de `main` y publica un comando de verificación que también pregunte por la rama, porque las firmas anteriores siguen siendo válidas. Una construcción más larga no cambia lo que se preguntó. Los checksums y las cuentas tampoco dicen de qué rama vino un archivo.

**Lecciones:** [Atestaciones de procedencia](../../../modules/m05/provenance-attestations/README.es.md)

## Pregunta 6

**Respuesta:** C. Construir una vez, pasar la dirección al iniciar y promover ese digest

La segunda imagen tiene otro digest, y ninguna prueba se hizo sobre ella. La base, un paquete o el propio argumento pueden ser distintos, y producción es el primer lugar donde alguien lo nota. Si la dirección entra cuando el contenedor empieza, un solo digest pasa por los dos lugares. Una etiqueta da el mismo nombre a dos imágenes y no las hace iguales. Probar la segunda imagen antes de la aprobación es mejor que nada, pero siguen siendo dos archivos, y la diferencia entre ellos queda dentro de la imagen.

**Lecciones:** [Promover el mismo artefacto](../../../modules/m06/promoting-the-same-artifact/README.es.md)

## Pregunta 7

**Respuesta:** `refused accepted`

La columna nueva acepta quedar vacía, así que la expansión parece inofensiva. Pero la primera inserción no nombra sus columnas: da dos valores a una tabla que ahora tiene tres, y la base de datos la rechaza. La segunda nombra lo que escribe y no nota el cambio. Antes de añadir una columna, mira cómo escribe y lee la versión en producción. Un `SELECT *` que espera dos valores tiene la misma debilidad.

**Lecciones:** [Cambios en la base de datos](../../../modules/m07/database-changes/README.es.md)

## Pregunta 8

**Respuesta:** B. En dos entregas: una que solo lee el valor y otra, después, que lo escribe

Durante un despliegue gradual las dos versiones conviven, así que la primera copia nueva que escriba `reserved` rompe a las anteriores. Una tabla compatible no basta: los valores también son un acuerdo entre versiones. Primero toda copia aprende a leer el valor, y solo después alguien lo escribe. Este orden también mantiene abierto el camino de vuelta. Una copia a la vez alarga el período malo, blue-green todavía tiene las dos versiones sobre las mismas filas, y volver a la versión anterior deja las filas que ya se escribieron.

**Lecciones:** [Estrategias de despliegue](../../../modules/m07/deployment-strategies/README.es.md), [Cambios en la base de datos](../../../modules/m07/database-changes/README.es.md)

## Pregunta 9

**Respuesta:** Verdadero

Un código igual no da una imagen igual: una construcción nueva registra otras fechas y otro commit, y puede recibir otra versión de lo que descarga. Construimos la imagen de Stockline dos veces a partir de los mismos archivos, sin la caché, y los identificadores fueron distintos. La reversión repara el futuro de `main`. Para volver ahora, ejecuta el digest anterior, que ya se probó y es el único que de verdad funcionó.

**Lecciones:** [Volver atrás](../../../modules/m07/rolling-back/README.es.md), [Etiquetas, digests y labels](../../../modules/m05/tags-digests-and-labels/README.es.md)

## Pregunta 10

**Respuesta:** A. Declarar una entrada en `deploy.yml` y pasar el valor por `with`

Un job con `uses` acepta pocas claves, y `env` no es una de ellas. Mover `env` al principio del archivo que llama hace válido el archivo, y eso es peor: la variable no cruza al workflow llamado, que recibe un texto vacío sin ningún error. Una entrada declarada es el contrato entre los dos archivos, y con `required` un valor ausente impide la ejecución. `secrets: inherit` daría todos los secretos del repositorio para pasar una palabra que no es secreta.

**Lecciones:** [Workflows reutilizables](../../../modules/m08/reusable-workflows/README.es.md)

## Pregunta 11

**Respuesta:** `7`

Ocho jobs de 20 segundos se vuelven ocho minutos enteros. El job único tarda 15 segundos más ocho veces 5, que son 55 segundos, así que cuesta un minuto. El ahorro tiene un precio: la gente espera 55 segundos y no 20, y el primer fallo impide las comprobaciones siguientes, salvo que les des una condición. Para comprobaciones tan pequeñas suele ser un buen intercambio. Para las largas, no.

**Lecciones:** [Uso y coste](../../../modules/m08/usage-and-cost/README.es.md), [Un pipeline más rápido](../../../modules/m03/a-faster-pipeline/README.es.md)

## Pregunta 12

**Respuesta:** D. Una persona responsable, o un monitor externo, que mira la fecha de la última ejecución

Un workflow que no empieza no puede decir que no empezó. Un paso con `failure()`, un resumen y un intervalo menor viven dentro de lo que se detuvo. La señal debe venir de fuera: algo o alguien que espera un resultado para una fecha y reclama cuando no llega. Una persona con nombre y un día en el calendario bastan para un equipo pequeño, y un monitor externo hace el mismo trabajo sin depender de la memoria.

**Lecciones:** [Mantener un pipeline al día](../../../modules/m08/keeping-a-pipeline-alive/README.es.md)

---

[Guía](../../../docs/localized/README.es.md) · [Volver a los enunciados](../../../quizzes/senior/README.es.md)
