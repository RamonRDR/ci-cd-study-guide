# Preguntas de entrevista técnica: respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Pregunta 1

**¿Cuál es la diferencia entre un output, una caché y un artefacto? Da un uso para cada uno.**

Primero hago una pregunta: ¿qué pierdo si desaparece?

Un output es un texto corto que un paso o un job entrega a los siguientes, como un número de versión o un digest. Si desaparece, ejecuto el job de nuevo. Una caché guarda archivos que puedo obtener de nuevo, normalmente paquetes descargados, y las ejecuciones siguientes la usan. Si desaparece, la próxima ejecución es más lenta y el resultado es el mismo. Un artefacto es un archivo que esta ejecución produjo, como un paquete o el log de un fallo. Los jobs siguientes y las personas lo usan. Si desaparece, se pierde.

Por ejemplo, en una API pequeña pasé el digest de la imagen como output, guardé las descargas de pip en una caché y envié el paquete construido como artefacto, para que el job siguiente probara ese mismo archivo.

Una caché puede desaparecer en cualquier momento, así que nada correcto puede depender de ella. Y un artefacto tiene un límite de retención, así que una versión que los clientes necesitan va a una release o a un registry.

**Rúbrica**

- Dice qué lleva cada uno: un texto corto, archivos que se pueden obtener de nuevo, archivos que la ejecución produjo
- Explica qué ocurre cuando cada uno desaparece
- Da un uso concreto para cada uno
- Advierte que una caché no puede entregar un resultado, o que un artefacto no es un archivo permanente

**Lecciones:** [Qué guardar de una ejecución](../../../modules/m05/what-to-keep/README.es.md), [Caché de dependencias](../../../modules/m03/caching-dependencies/README.es.md), [Outputs de steps y jobs](../../../modules/m02/step-and-job-outputs/README.es.md)

## Pregunta 2

**Un pull request tiene un check en verde. ¿Qué demuestra eso y qué no demuestra?**

Demuestra que los comandos del workflow terminaron con código cero, en esa máquina, para el merge de ese commit con la rama base en ese momento.

Así que su valor depende de los comandos. Si las pruebas cubren el cambio, el verde es una buena evidencia. Si alguien ejecutó solo una prueba con un filtro, o si todas las pruebas se omitieron, el verde no dice casi nada. Por eso también abro el log una vez y miro la cantidad de pruebas, no solo el color.

También hay cosas que ningún check de este tipo demuestra: que la regla es la que el negocio quiere, que nadie usará la API de otra manera, o que el servicio funcionará con la configuración de producción.

Por ejemplo, una vez revisé el cambio de un descuento que estaba en verde, y la prueba repetía la misma fórmula equivocada del código.

Uso el verde como permiso para empezar una revisión, no como la revisión. En una pequeña corrección de texto puede bastar; en una regla de pago, nunca.

**Rúbrica**

- Relaciona el color con el código de salida de los comandos
- Menciona un verde que dice poco: pruebas omitidas, filtradas o ausentes
- Nombra algo fuera del check, como la regla del negocio o la producción
- Dice cómo se combina el verde con una revisión humana, según el riesgo

**Lecciones:** [Pruebas en el pipeline](../../../modules/m03/tests-in-the-pipeline/README.es.md), [Por qué automatizar](../../../modules/m00/why-automate/README.es.md), [Cobertura e informes](../../../modules/m03/coverage-and-reports/README.es.md)

## Pregunta 3

**Un job de tu pull request está en rojo. ¿Lo ejecutas de nuevo o cambias algo primero?**

Leo antes de pulsar nada. El log del primer error decide.

Si el mensaje habla de algo fuera del código, como una descarga que agotó el tiempo o un servicio que respondió 503, ejecutarlo de nuevo es razonable, una vez.

Si el mensaje compara dos valores, o dice que falta un archivo, una segunda ejecución no enseña nada. Lo reproduzco en mi equipo con el mismo comando, encuentro la causa y envío una corrección.

El caso difícil es la prueba que falla y después pasa con el mismo commit. Verde en el segundo intento no quiere decir que el problema desapareció. Quiere decir que el check es inestable. Por ejemplo, tuve una prueba que dependía del orden de una lista. Anoté el fallo en el pull request, con el enlace del primer intento, y ordené la lista en la prueba.

Puedo hacer el merge después de una reejecución en un momento urgente, pero abro una issue para la prueba inestable, porque un equipo que aprende a pulsar el botón deja de creer en el rojo.

**Rúbrica**

- Lee el primer error antes de decidir
- Separa un fallo externo de un fallo del código, con un ejemplo
- Dice que un segundo intento en verde demuestra inestabilidad, no que el código es correcto
- Deja un registro del fallo o repara el check inestable

**Lecciones:** [Reejecuciones y checks inestables](../../../modules/m08/reruns-and-flaky-checks/README.es.md), [Leer una ejecución fallida](../../../modules/m08/reading-a-failed-run/README.es.md)

## Pregunta 4

**¿Cómo eliges los eventos que inician un workflow de pruebas?**

Parto del momento en que alguien necesita la respuesta. Para las pruebas hay dos: antes de que un cambio entre, y después de que está en la rama principal.

Así que mi archivo habitual tiene `pull_request`, y `push` solo para `main`. El primero prueba el merge del cambio con la base, y también funciona para forks. El segundo prueba lo que realmente llegó, porque dos cambios buenos pueden romperse entre sí. Si escribo `push` sin una rama, cada commit de un pull request del mismo repositorio inicia dos ejecuciones que dicen casi lo mismo.

Un filtro de rutas ahorra tiempo, pero, si el check es obligatorio, un pull request que toca solo la documentación espera para siempre un check que nunca responde.

Una programación tiene sentido cuando algo de fuera puede romper el proyecto sin ningún commit, como una versión nueva de Python. Una vez por semana bastó en una API pequeña que yo mantenía.

Para una suite lenta decidiría de otra manera: las pruebas rápidas en cada pull request, y las lentas en `main` o por la noche.

**Rúbrica**

- Usa el pull request y la rama principal, con un motivo para cada uno
- Nota la ejecución doble de `push` y `pull_request`
- Conoce el conflicto entre un filtro y un check obligatorio
- Dice cuándo una programación o una suite más lenta cambia la decisión

**Lecciones:** [Eventos y filtros](../../../modules/m01/events-and-filters/README.es.md), [Checks obligatorios](../../../modules/m03/required-checks/README.es.md), [Uso y coste](../../../modules/m08/usage-and-cost/README.es.md)

## Pregunta 5

**Un workflow solo ejecuta pruebas. ¿Por qué escribirías `permissions` en él de todos modos?**

Porque el job recibe un token aunque nunca lo use, y cada paso se ejecuta a su lado. Un job de pruebas es justo el lugar donde se ejecuta mucho código de otras personas: los paquetes, las actions, el propio código del pull request.

Si no escribo nada, el token tiene lo que dan los ajustes del repositorio o de la organización. No lo veo en el archivo, y alguien puede cambiarlo mañana sin un commit. Con `contents: read` en el archivo, la decisión es visible, pasa por revisión, y cada permiso que no escribí queda en ninguno.

Por ejemplo, imagina que una herramienta de pruebas trae una versión mala de una biblioteca. Con un token que lee un repositorio público, no encuentra casi nada.

Cuando otro job necesita más, se lo doy solo ahí. Un job que abre una issue recibe `issues: write`, y el job de pruebas sigue como estaba.

No es una protección completa. El mismo job todavía puede tener secretos o acceso a la red, así que también reviso eso.

**Rúbrica**

- Sabe que el job recibe un token aunque no lo use
- Explica que el job de pruebas ejecuta código de otras personas
- Compara una lista visible con un valor predeterminado que puede cambiar
- Da un permiso extra solo al job que lo necesita, y reconoce los límites

**Lecciones:** [Permisos del token](../../../modules/m04/token-permissions/README.es.md), [Qué alcanza un pipeline](../../../modules/m04/what-a-pipeline-can-reach/README.es.md)

## Pregunta 6

**¿Cuándo pones el trabajo en un solo job y cuándo lo divides en varios?**

Un job es una máquina. Eso me da la regla: el trabajo que comparte archivos y debe ocurrir en orden queda junto, y el trabajo que puede ocurrir por separado se puede dividir.

Divido por tres motivos. El primero es el tiempo: el lint y las pruebas no se necesitan, así que se ejecutan lado a lado y veo las dos respuestas. El segundo es el permiso: el job que publica puede escribir, y el que ejecuta las pruebas no debería. El tercero es la máquina: una comprobación en Windows necesita la suya.

Dividir tiene un costo. Cada job empieza de cero, descarga el código e instala los paquetes de nuevo. Un archivo no viaja con `needs`; debo enviarlo como artefacto.

Por ejemplo, tenía un job que hacía el lint, las pruebas y el build. Cuando el estilo estaba mal, nadie veía las pruebas fallidas, porque el job se detenía antes. Separé el lint, y dejé la prueba y el build juntos, ya que el build tardaba tres segundos.

Si el mismo trabajo crece hasta diez minutos, mido de nuevo.

**Rúbrica**

- Sabe que cada job tiene su propia máquina y que los archivos no pasan por `needs`
- Da dos buenos motivos para dividir, como tiempo y permiso
- Nombra el costo de dividir
- Decide con una medida o un ejemplo, no con una regla fija

**Lecciones:** [Dependencias entre jobs](../../../modules/m02/job-dependencies/README.es.md), [Un pipeline más rápido](../../../modules/m03/a-faster-pipeline/README.es.md), [Jobs y runners](../../../modules/m01/jobs-and-runners/README.es.md)

## Pregunta 7

**¿Qué significa fijar una dependencia de un pipeline y qué no resuelve eso?**

Fijar es escribir exactamente qué se va a ejecutar, para que el mismo commit dé la misma ejecución el mes que viene. Un pipeline tiene varios tipos de dependencia, y cada uno se fija a su manera: una action por el SHA completo del commit, un paquete de Python por versión y hash, una imagen de contenedor por su digest.

Resuelve las sorpresas. Por ejemplo, un formateador sin versión recibió una vez una regla predeterminada nueva, y todos los pull requests del equipo quedaron en rojo la misma mañana, sin ningún cambio nuestro. Con la versión en un archivo, esa actualización habría llegado en un pull request, con su propia discusión.

No resuelve la calidad. El hash dice que el archivo es el que registré, no que sea bueno. Tampoco cubre todo: la imagen del runner `ubuntu-latest` sigue cambiando.

Una versión fija se queda vieja, con sus problemas de seguridad conocidos, hasta que alguien la cambia. Así que solo fijo junto con una rutina de actualización, por ejemplo Dependabot una vez por semana y una persona que lee qué cambió.

**Rúbrica**

- Explica que fijar hace que el mismo commit ejecute lo mismo
- Da la forma correcta para dos tipos: SHA, versión con hash, o digest
- Dice que un archivo fijo todavía puede ser malo
- Une la fijación con una rutina de actualizaciones

**Lecciones:** [Instalar dependencias](../../../modules/m03/installing-dependencies/README.es.md), [Fijar actions](../../../modules/m04/pinning-actions/README.es.md), [Usar actions](../../../modules/m01/using-actions/README.es.md)

## Pregunta 8

**Las pruebas pasan en tu equipo y fallan en el pipeline. ¿Cómo investigas?**

Trato los dos resultados como verdaderos. El código es el mismo, así que la causa es una diferencia entre los dos lugares, y mi trabajo es encontrar cuál importa.

Voy de lo barato a lo caro. Primero, ¿es el mismo commit y el mismo comando? Después `git status`: un archivo que creé y nunca agregué existe solo para mí. Luego, los nombres: Linux separa `Report.py` de `report.py`, y mi portátil quizás no. Después, las versiones del lenguaje y de los paquetes, y las variables que definí hace meses. Al final, lo que está fuera: la zona horaria, la red, el orden de las pruebas.

Una diferencia es solo una sospecha. Cambio solo eso de mi lado y veo si recibo el mismo mensaje. Por ejemplo, una prueba mía leía un archivo con acentos. Fallaba en CI, y sospeché de la versión de Python. Era la codificación del sistema. La ejecuté con la otra codificación y vi el mismo error, así que escribí la codificación en el código.

**Rúbrica**

- Acepta que los dos resultados son reales y busca una diferencia
- Sigue un orden, de las comprobaciones baratas a las caras
- Demuestra la causa cambiando una cosa a la vez
- Repara la causa o deja evidencia para el próximo fallo

**Lecciones:** [Funciona localmente, falla en CI](../../../modules/m08/works-locally-fails-in-ci/README.es.md), [El proyecto Stockline](../../../modules/m00/the-stockline-project/README.es.md)

## Pregunta 9

**¿Desplegarías una imagen por su etiqueta o por su digest? ¿Por qué?**

Por el digest. Una etiqueta es un nombre que alguien puede mover, y un digest se calcula a partir del contenido, así que siempre significa la misma imagen.

Staging prueba `api:main` a las diez, alguien hace un merge a las diez y diez, y producción pide `api:main` a las diez y media. Producción ejecuta una imagen que staging nunca vio, y las dos páginas dicen `main`. Con un digest que pasa del job que publicó a los jobs que despliegan, eso no ocurre.

Si el resumen de cada despliegue tiene el digest, puedo volver exactamente a la imagen que funcionaba ayer.

No tiro las etiquetas. Una persona no puede leer un digest, así que uso `1.4.2` para encontrar una versión y hablar de ella, y un label dentro de la imagen para llegar al commit.

Hay casos en que una etiqueta es aceptable: una demostración, o un registry que se niega a mover una etiqueta que ya existe. Y un digest tiene un costo: el despliegue no recibe por sí solo una imagen base corregida, así que necesito una rutina que construya y despliegue de nuevo.

**Rúbrica**

- Explica que una etiqueta puede moverse y un digest no
- Da un caso concreto en que dos entornos ejecutan imágenes diferentes
- Mantiene un uso para etiquetas y labels
- Relaciona el digest con el rollback, o nombra el costo de imágenes fijas

**Lecciones:** [Etiquetas, digests y labels](../../../modules/m05/tags-digests-and-labels/README.es.md), [Despliegue en staging](../../../modules/m07/deploying-to-staging/README.es.md), [Promover el mismo artefacto](../../../modules/m06/promoting-the-same-artifact/README.es.md)

## Pregunta 10

**Un pull request entró aunque sus pruebas nunca se ejecutaron, y el repositorio tiene un check obligatorio. ¿Cómo es posible y cómo cierras esa puerta?**

La regla conoce un nombre y un resultado, no mi intención. Un job omitido no cuenta como fallo, así que puede satisfacer un check obligatorio. El camino común es una cadena: `lint` falla, el job `test` necesita a `lint` y se omite, y el ruleset que exige solo `test` no ve nada en rojo. Un `if` con la condición equivocada da el mismo efecto.

Lo confirmaría en la página de ese commit antes de cambiar nada: qué checks respondieron, y con qué resultado. Otra explicación es una persona en la lista de bypass, y eso es una conversación, no un cambio en el archivo.

Para cerrar la puerta, creo un job final que necesita a todos los demás, se ejecuta con `always()` y falla a menos que cada resultado sea `success`. El ruleset exige solo ese nombre.

Si alguien agrega un job y lo olvida en `needs`, nadie lo exige, así que miro esa lista en la revisión. Y no pongo un filtro de rutas en este workflow, porque entonces el check nunca responde y los cambios correctos quedan bloqueados.

**Rúbrica**

- Sabe que un job omitido puede satisfacer un check obligatorio
- Mira la evidencia de ese commit y considera el bypass
- Propone un job final que comprueba todos los resultados
- Nombra un límite: un job que falta en `needs`, o un filtro que bloquea para siempre

**Lecciones:** [Checks obligatorios](../../../modules/m03/required-checks/README.es.md), [Dependencias entre jobs](../../../modules/m02/job-dependencies/README.es.md)

## Pregunta 11

**¿Cuándo escribes una action compuesta y cuándo un workflow reutilizable?**

Miro qué se repite. Si son algunos pasos dentro de jobs diferentes, una action compuesta. Si es el job entero, con su máquina, su límite de tiempo y sus permisos, un workflow reutilizable.

Por ejemplo, en un proyecto el job de lint y el de la base de datos preparaban Python e instalaban una lista de paquetes. Eso fue una action compuesta con una entrada. En otro caso, tres servicios hacían exactamente la misma comprobación de la imagen. Eso fue un workflow reutilizable, llamado una vez por servicio.

Una action compuesta se ejecuta en mi job, con mi token y mi disco, y la veo como un paso en el log. No elige un runner ni lee secretos por sí sola. Un workflow reutilizable tiene sus propios jobs, declara sus entradas y sus secretos, y nunca recibe más permiso del que dio quien llama.

Antes de los dos, pregunto si necesito alguno. Un archivo compartido ahorra edición, pero un error en él rompe a todos al mismo tiempo. Extraigo cuando las copias deben cambiar juntas y alguien ya olvidó una.

**Rúbrica**

- Separa pasos repetidos de un job repetido
- Sabe quién elige la máquina, los permisos y los secretos en cada uno
- Da un ejemplo real de cada uno
- Considera no extraer, y el riesgo de un archivo compartido

**Lecciones:** [Actions compuestas](../../../modules/m08/composite-actions/README.es.md), [Workflows reutilizables](../../../modules/m08/reusable-workflows/README.es.md)

## Pregunta 12

**Tu API usa PostgreSQL. En el pipeline, ¿pruebas con un sustituto, con SQLite o con un servidor real?**

Uso más de uno, porque responden preguntas diferentes.

La mayoría de las pruebas trata de reglas: una cantidad no puede ser cero, un nombre tiene un tamaño máximo. No necesitan una base de datos, así que pruebo la función directamente.

Para lo que depende del servidor, solo el real es evidencia: bloqueos, tipos, restricciones, el texto del SQL. Tuve una prueba de dos retiradas simultáneas que pasaba en SQLite y fallaba en PostgreSQL, porque cada uno bloquea a su manera.

En GitHub Actions el servidor real es barato: un contenedor de servicio, con la misma versión principal que producción, un digest fijo y una comprobación de salud, para que el primer paso espere hasta que responda.

Lo que evito es una base de datos de pruebas compartida. Dos ejecuciones cambian las mismas filas, los fallos parecen aleatorios, y una contraseña debe existir en el pipeline.

La proporción depende del programa. Si es casi solo consultas, más pruebas van al servidor real. Un sustituto lo guardo para sistemas que no puedo iniciar, como una empresa de pagos.

**Rúbrica**

- Separa pruebas de reglas de pruebas que dependen del servidor
- Da un comportamiento en que SQLite y PostgreSQL son diferentes
- Describe un servicio desechable con versión fija y comprobación de salud
- Explica el peligro de una base compartida, o dice para qué sirve un sustituto

**Lecciones:** [Contenedores de servicio](../../../modules/m03/service-containers/README.es.md), [Actualizar dependencias](../../../modules/m04/updating-dependencies/README.es.md), [Pruebas en el pipeline](../../../modules/m03/tests-in-the-pipeline/README.es.md)

## Pregunta 13

**Un job debe acceder a un sistema externo para desplegar. ¿Cómo le das ese acceso?**

Mi primera pregunta es si el otro sistema acepta OpenID Connect. Si lo acepta, no guardo ninguna clave. El job pide a GitHub una identidad firmada, el otro sistema la compara con una condición que escribí, y da un acceso que dura algunos minutos.

El cuidado pasa a la condición. Debe nombrar mi repositorio y el entorno `production`. Una condición que comprueba solo la rama aceptaría un job de cualquier repositorio que tenga una `main`.

Si el sistema acepta solo una clave, la guardo como secreto del entorno, no del repositorio. Creo una clave solo para ese uso, con el menor acceso, la paso por `env` a un paso, y anoto quién la cambia y cuándo.

Por ejemplo, en un proyecto la misma clave desplegaba y leía los informes de facturación. Cuando una persona dejó el equipo, tuvimos que cambiarla en cuatro lugares el mismo día.

El enmascaramiento en el log es solo una red de seguridad. Para un proyecto personal con un servicio inofensivo, un secreto simple puede bastar.

**Rúbrica**

- Prefiere un acceso temporal con OpenID Connect y explica por qué
- Escribe una condición que nombra el repositorio y el entorno
- Limita una clave guardada: entorno, un paso, menor acceso, un uso
- Tiene un plan para cambiar la clave y no confía solo en el enmascaramiento

**Lecciones:** [Secretos](../../../modules/m04/secrets/README.es.md), [Credenciales temporales](../../../modules/m04/short-lived-credentials/README.es.md), [Entornos y aprobación](../../../modules/m07/environments-and-approval/README.es.md)

## Pregunta 14

**Dos personas hacen merge en el mismo minuto. ¿Qué puede salir mal en el pipeline y cómo lo controlas?**

Separo lo que se puede repetir de lo que cambia el mundo.

Dos ejecuciones de pruebas juntas no hacen daño. En un pull request incluso cancelo la ejecución antigua cuando llega un commit nuevo, porque nadie la va a leer.

Dos despliegues juntos son peligrosos. Pueden cambiar el mismo servidor en un orden que nadie eligió, y la versión más antigua puede terminar última. Así que el job que despliega tiene un grupo de concurrencia con el nombre del entorno, y nunca cancela el que se está ejecutando.

Con la regla predeterminada, uno se ejecuta y solo el más nuevo espera. La versión del medio se omite, y eso suele estar bien, porque la última la contiene.

Un caso que vi: el grupo tenía el mismo nombre para todo el repositorio, con cancelación, y abrir un pull request detuvo un despliegue. El nombre del grupo decide quién compite con quién, así que lo leo con esa pregunta.

También está el código: dos cambios buenos pueden romperse entre sí, así que las pruebas se ejecutan de nuevo en `main`.

**Rúbrica**

- Separa pruebas, que se pueden cancelar, de despliegues, que no
- Usa un grupo para cada entorno, sin cancelación
- Sabe que una versión que espera puede ser reemplazada por una más nueva
- Recuerda el conflicto en el código, o da un caso de nombre de grupo equivocado

**Lecciones:** [Concurrencia](../../../modules/m02/concurrency/README.es.md), [Entornos y aprobación](../../../modules/m07/environments-and-approval/README.es.md)

## Pregunta 15

**Un job de release falló a la mitad. ¿Puedes simplemente ejecutarlo de nuevo?**

Solo si el job se escribió para eso. Una segunda ejecución empieza con el mismo commit y la misma etiqueta, pero no borra lo que dejó el primer intento.

Así que, antes de pulsar nada, miro el estado. ¿Existe la release? ¿Es un borrador? ¿Qué archivos tiene? Si no existe nada, o solo un borrador, repetir es seguro, porque nadie lo descargó. Si ya se publicó, no debo cambiar un archivo.

Lo que quiero es un job que haga las mismas preguntas por sí solo. Crea el borrador solo si no hay ninguno, envía todos los archivos de nuevo mientras es borrador, y compara cuando está publicada.

Por ejemplo, un job nuestro falló entre dos envíos por culpa de la red. La segunda ejecución intentó crear la release de nuevo y se detuvo con un error, así que una persona terminó a mano y olvidó los checksums.

Esto depende del destino. Algunos registries de paquetes nunca aceptan la misma versión dos veces, y entonces el camino honesto es un número nuevo.

**Rúbrica**

- Mira qué dejó el primer intento antes de repetir
- Separa un borrador de una release publicada
- Describe pasos que aseguran un estado, no pasos que solo crean
- Sabe cuándo una versión nueva es la respuesta correcta

**Lecciones:** [Releases que se pueden repetir](../../../modules/m06/repeatable-releases/README.es.md), [Corregir una release](../../../modules/m06/correcting-a-release/README.es.md), [Una release desde una etiqueta](../../../modules/m06/release-from-a-tag/README.es.md)

## Pregunta 16

**Quieres agregar un linter a un proyecto antiguo, y encuentra cuatro mil problemas. ¿Qué haces?**

No lo hago obligatorio el primer día, y tampoco lo dejo como aviso permanente.

Empiezo con las pocas reglas que encuentran errores de verdad, como un nombre que no existe, y dejo fuera las reglas de estilo. Normalmente eso reduce miles a decenas. Corrijo esas decenas en un pull request, y solo entonces hago obligatorio el check. Desde ese día el proyecto no empeora.

Un formateador puede reescribir todo de una vez, así que lo hago en un único commit sin ningún otro cambio, en un día acordado con quienes tienen ramas abiertas.

Después agrego reglas una por una. En un proyecto así, agregamos un grupo cada dos semanas, y cada pull request era lo bastante pequeño para revisarlo.

Si algo debe tolerarse por un tiempo, escribo la lista de los problemas antiguos o una fecha, para que la excepción tenga un fin.

En un programa que se va a apagar en seis meses, haría solo la primera parte.

**Rúbrica**

- Empieza con pocas reglas que encuentran errores de verdad
- Hace obligatorio el check solo después de que está limpio
- Separa el gran cambio de formato de los demás cambios
- Da un fin a cada excepción, o adapta el esfuerzo al proyecto

**Lecciones:** [Lint y formato](../../../modules/m03/linting-and-formatting/README.es.md), [Timeouts y fallos](../../../modules/m02/timeouts-and-failures/README.es.md), [Checks obligatorios](../../../modules/m03/required-checks/README.es.md)

## Pregunta 17

**Producción está mal después de un despliegue. ¿Vuelves atrás o corriges hacia adelante?**

Mi opción predeterminada es volver atrás. La imagen anterior existe, se probó y funcionaba esta mañana, así que devuelve el servicio a la gente en minutos, mientras todavía no sé la causa.

Pero antes hago dos preguntas. ¿El problema llegó con este despliegue? Si tiene dos meses, volver una versión no sirve de nada. ¿La versión anterior todavía puede leer los datos? Si la nueva eliminó una columna, o escribió un formato que la antigua no conoce, volver rompe de otra manera.

Si alguna respuesta es mala, corrijo hacia adelante: una rama pequeña desde lo que se está ejecutando, una corrección, las mismas pruebas y la misma aprobación.

En un incidente, la versión nueva registró algunos importes dos veces. Volvimos en cinco minutos, y esa fue la mitad fácil. Las filas equivocadas seguían ahí, así que listamos lo que se había escrito entre los dos despliegues y lo corregimos con nuevos asientos.

En los dos casos ejecuto la misma comprobación después del despliegue, porque la intención de haber vuelto no es una prueba.

**Rúbrica**

- Tiene una opción predeterminada con un motivo: la gente primero, la causa después
- Nombra condiciones en que volver no ayuda o rompe los datos
- Sabe que un rollback no corrige lo que se escribió
- Mantiene las pruebas, la aprobación y la comprobación en los dos caminos

**Lecciones:** [Volver atrás](../../../modules/m07/rolling-back/README.es.md), [Correcciones urgentes](../../../modules/m07/urgent-fixes/README.es.md), [Cambios en la base de datos](../../../modules/m07/database-changes/README.es.md)

## Pregunta 18

**Una persona del equipo quiere usar una action de terceros que ahorra veinte líneas. ¿Cómo decides si confías en ella?**

Pregunto qué alcanzaría en el job donde se va a ejecutar. En un job que solo lee un repositorio público, una action mala puede hacerme perder el tiempo. En el que publica, puede entregar algo a nuestros clientes.

Después miro la action. ¿Quién la mantiene, cuándo salió la última versión, el código hace lo que dice la descripción, descarga otros programas o llama a otras actions por etiqueta?

Si las veinte líneas son un comando que entendemos, prefiero las líneas.

Si la acepto, la limito: SHA completo del commit, solo los permisos de ese job, ningún secreto en el job si es posible, y una rutina que muestra qué cambia en cada versión nueva.

Por ejemplo, rechazamos una action que comentaba la cobertura. Quería acceso de escritura en el job de las pruebas.

Para una organización, una decisión por persona no escala. Mantendría una lista de actions aprobadas con una persona responsable, y una forma rápida de pedir una nueva, o la gente copiará el código sin avisar a nadie.

**Rúbrica**

- Parte de lo que la action alcanzaría en ese job
- Mira la autoría, el código y lo que trae consigo
- Compara con escribir las líneas, con el costo de cada lado
- La limita después de aceptarla: SHA, permisos, actualizaciones y una persona responsable

**Lecciones:** [Fijar actions](../../../modules/m04/pinning-actions/README.es.md), [Qué alcanza un pipeline](../../../modules/m04/what-a-pipeline-can-reach/README.es.md), [Actualizar dependencias](../../../modules/m04/updating-dependencies/README.es.md), [Usar actions](../../../modules/m01/using-actions/README.es.md)

## Pregunta 19

**El pipeline tarda cuarenta minutos y la factura crece. ¿Qué recortas y qué te niegas a recortar?**

Tiempo y dinero son dos problemas, así que mido los dos antes de recortar.

Primero quito el trabajo que no da información: el mismo commit probado por dos eventos, ejecuciones antiguas de un pull request, una programación que prueba una rama sin cambios cada hora, dependencias descargadas de nuevo.

La matriz grande se ejecuta con cada merge o por la noche, y el pull request se queda con las combinaciones que nuestros usuarios realmente tienen.

Solo después de eso discuto quitar un check. Pregunto qué encontró en el último año y cuánto costaría un error ahí. En un equipo, una suite lenta de navegador había encontrado dos problemas en doce meses, los dos en la página de pago. Mantuvimos las pruebas de pago en el pull request y pasamos el resto a la noche.

Me niego a recortar las pruebas de dinero y de datos, la comprobación después del despliegue y los límites de tiempo.

Es un intercambio, así que lo digo en voz alta: una suite nocturna quiere decir que podemos enterarnos de un error un día después. El equipo debe aceptar eso, no solo yo.

**Rúbrica**

- Mide tiempo y costo por separado antes de decidir
- Quita trabajo repetido antes de quitar checks
- Juzga un check por lo que encuentra y por el costo del error
- Dice qué confianza se pierde y quién lo acepta

**Lecciones:** [Uso y coste](../../../modules/m08/usage-and-cost/README.es.md), [Un pipeline más rápido](../../../modules/m03/a-faster-pipeline/README.es.md), [Matriz de ejecuciones](../../../modules/m02/matrix-builds/README.es.md)

## Pregunta 20

**Una versión nueva necesita renombrar una columna que usa la versión en ejecución. ¿Cómo la entregas?**

No la renombro. En el segundo del cambio de nombre, la versión en ejecución se detiene, y el camino de vuelta también desaparece.

Primero agrego la columna nueva, vacía. Después una versión que escribe en las dos y todavía lee la antigua. Cuando ninguna copia más vieja está en ejecución, lleno las filas del pasado en grupos pequeños y comparo los conteos. La versión siguiente lee la columna nueva y todavía escribe en las dos. Solo cuando estoy seguro de que no voy a volver dejo de escribir en la columna antigua y, más tarde, la elimino.

Si la columna antigua es obligatoria, la versión que deja de escribirla falla, así que relajo esa regla antes.

En un caso real, con una tabla de pedidos, el llenado tardó tres horas, y lo hicimos en una mañana normal, porque nadie lo notó.

Son cinco despliegues en lugar de uno, así que primero pregunto si el cambio de nombre vale la pena. Y, en una herramienta interna con ventana de mantenimiento, una parada de diez minutos, con una copia de seguridad probada, es más simple y honesta.

**Rúbrica**

- Explica por qué renombrar directamente rompe la versión en ejecución y el camino de vuelta
- Ordena los pasos: agregar, escribir en las dos, llenar, leer la nueva, eliminar
- Nombra un peligro práctico, como una columna obligatoria o un bloqueo
- Compara el costo con una parada anunciada o con no renombrar

**Lecciones:** [Cambios en la base de datos](../../../modules/m07/database-changes/README.es.md), [Volver atrás](../../../modules/m07/rolling-back/README.es.md)

## Pregunta 21

**¿Cómo eliges entre recreación, rolling, blue-green y canary?**

Parto de tres hechos, no de los nombres. ¿El servicio puede detenerse? ¿Qué duda tengo sobre esta versión? ¿Y dos versiones pueden trabajar juntas con los mismos datos?

Si una parada por la noche no molesta a nadie, recreo. Si ya existen varias copias, rolling no cuesta casi nada, pero el camino de vuelta es tan lento como el de ida. Blue-green cuesta una segunda copia por algún tiempo y me da una vuelta en segundos, así que lo uso cuando el camino de vuelta es lo que me preocupa. Canary responde otra pregunta: no "¿funciona?", sino "¿cómo reacciona la gente real?". Necesita tráfico suficiente, un número decidido antes y alguien que pueda detenerlo.

Para el pago de una tienda usamos un canary con el cinco por ciento de los pedidos, porque un error ahí cuesta dinero cada minuto, y las pruebas no podían decir si la gente terminaría una compra.

Las tres últimas ponen dos versiones en la misma base. Si la nueva elimina una columna, ninguna ayuda, y el cambio debe dividirse antes.

**Rúbrica**

- Decide por la parada, la duda y los datos, no por la moda
- Da el costo y el camino de vuelta de cada estrategia
- Dice qué necesita un canary: tráfico, un número y alguien que decide
- Recuerda que dos versiones comparten los mismos datos

**Lecciones:** [Estrategias de despliegue](../../../modules/m07/deployment-strategies/README.es.md), [Comprobaciones después del despliegue](../../../modules/m07/checks-after-deployment/README.es.md)

## Pregunta 22

**¿Una persona debe aprobar cada despliegue a producción?**

Depende de lo que esa persona puede ver en ese momento. Una aprobación es útil cuando alguien sabe algo que el pipeline no sabe: que un cliente tiene un evento hoy, que hay que avisar a soporte, que la migración necesita una ventana.

Si la persona solo mira checks en verde y pulsa el botón, la aprobación agrega espera y ninguna información. Vi un equipo con dos aprobaciones obligatorias que tardaban en promedio treinta segundos.

Así que pregunto a qué le tenemos miedo, y busco una comprobación que lo responda. Miedo a un servicio inútil: una operación real después del despliegue. Miedo a no poder volver: un rollback que practicamos. Cuando eso existe y los cambios son pequeños, acepto despliegues automáticos.

Dejo a la persona para lo que es difícil de deshacer, como datos, precios o contratos, y donde una regla del sector exige dos personas. Entonces hago que valga algo: quien lo inició no lo aprueba, y la solicitud muestra la versión, los cambios y el camino de vuelta.

**Rúbrica**

- Pregunta qué sabe la persona que el pipeline no sabe
- Describe una aprobación vacía y su costo
- Reemplaza algunas aprobaciones con comprobaciones y un rollback practicado
- Mantiene a una persona donde el cambio es difícil de deshacer o una regla lo exige

**Lecciones:** [Entornos y aprobación](../../../modules/m07/environments-and-approval/README.es.md), [Comprobaciones después del despliegue](../../../modules/m07/checks-after-deployment/README.es.md), [Correcciones urgentes](../../../modules/m07/urgent-fixes/README.es.md)

## Pregunta 23

**Veinte repositorios tienen copias del mismo pipeline, y cada una es un poco diferente. ¿Cómo las unificas?**

Primero averiguo por qué son diferentes. Comparo los veinte archivos y pongo cada diferencia en uno de dos grupos: un accidente, como una versión antigua de una action, o una necesidad real, como una base de datos.

Después extraigo la parte más pequeña que debe ser igual, normalmente la comprobación de la imagen y la publicación, como un workflow reutilizable en su propio repositorio. Las pruebas se quedan en cada proyecto, porque ahí es donde realmente difieren. Mantengo pocas entradas.

Lo pruebo en dos repositorios, uno simple y uno extraño, durante algunas semanas. Solo entonces lo ofrezco a los demás, con un pull request listo.

Un error en el archivo compartido detiene a veinte equipos la misma mañana. Así que cada repositorio lo llama por un SHA completo de commit, y recibe la versión nueva por un pull request que sus propios checks prueban.

También necesita una persona responsable, un changelog y un lugar para pedir ayuda.

Si los repositorios son de equipos que no comparten nada, una buena plantilla puede bastar.

**Rúbrica**

- Clasifica las diferencias antes de escribir un archivo compartido
- Comparte una parte pequeña con pocas entradas, y la prueba antes
- Controla el riesgo de un error para todos, con versiones fijas
- Nombra una persona responsable y soporte, o dice cuándo basta una plantilla

**Lecciones:** [Workflows reutilizables](../../../modules/m08/reusable-workflows/README.es.md), [Mantener un pipeline al día](../../../modules/m08/keeping-a-pipeline-alive/README.es.md), [Fijar actions](../../../modules/m04/pinning-actions/README.es.md)

## Pregunta 24

**¿Cómo puede alguien que descarga tu paquete saber que salió de tu pipeline, y qué no garantiza eso?**

Lo armaría en capas, porque cada una responde una pregunta diferente.

Un checksum al lado del archivo encuentra una descarga dañada. No dice quién hizo el archivo: quien puede reemplazar el paquete puede reemplazar el checksum en la misma página.

Una atestación va más lejos. El job firma, con su identidad temporal, una frase que dice qué repositorio, workflow y commit produjo un archivo con este contenido. La persona la verifica con un comando, y debe decir qué repositorio espera.

Ninguno dice que el programa es bueno. La atestación de un commit con un error es verdadera, y el paquete sigue mal. Por ejemplo, si alguien con acceso de escritura pone código malo en `main` sin revisión, el pipeline lo firma con gusto.

Hasta dónde llego depende de quién lo recibe. Para una herramienta interna, un checksum y un registry con control de acceso pueden bastar. Para una biblioteca pública, firmaría y explicaría en el README cómo verificar, porque una prueba que nadie comprueba no protege a nadie.

**Rúbrica**

- Dice qué demuestra un checksum y por qué no demuestra el origen
- Explica una atestación y la necesidad de nombrar el repositorio esperado
- Separa origen de calidad, con un ejemplo
- Adapta el esfuerzo a quien recibe el paquete, y piensa en quién verifica

**Lecciones:** [Atestaciones de procedencia](../../../modules/m05/provenance-attestations/README.es.md), [Compartir artefactos entre jobs](../../../modules/m05/sharing-artifacts/README.es.md)

---

[Guía](../../../docs/localized/README.es.md) · [Volver a los enunciados](../../../interviews/questions/README.es.md)
