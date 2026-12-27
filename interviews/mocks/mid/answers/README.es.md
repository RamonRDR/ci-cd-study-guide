# Simulacro de entrevista Mid-level: respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Etapa 1: Rojo, y nadie cambió el código

Si el código no cambió, algo a su alrededor cambió. Abro la última ejecución verde y la primera roja lado a lado y comparo de lo barato a lo caro: el commit, la imagen y las versiones en "Set up job", los paquetes instalados, después las variables, los servicios de fuera y, al final, el propio tiempo.

Ya me dijiste que el commit, Python y los paquetes son iguales, así que leo el fallo. La prueba esperaba `on time` y recibió `late` para una fecha fija, el 24 de diciembre. La máquina está bien. Lo único que se movió es el calendario: la prueba compara una fecha escrita en el archivo con el día de hoy. El día 24 todavía era cierto, y desde el 25 es falso.

Mi evidencia es la fecha de la prueba y las fechas de las dos ejecuciones. Para confirmar, le daría a la función un día elegido y vería los dos resultados en mi máquina, sin cambiar nada más.

La reparación es dejar de preguntarle al reloj dentro de la regla. La función recibe el día actual como un valor, y la prueba le da uno fijo. Después añado los casos del límite: el mismo día y el día siguiente. Llevar la fecha a 2027 lo dejaría verde y repetiría esta conversación dentro de un año. Ejecutar de nuevo no cambiaría nada, porque mañana es aún más tarde.

Si las imágenes fueran distintas, probaría primero ese sospechoso, fijando la etiqueta en una rama.

**Rúbrica**

- Compara la última ejecución verde con la primera roja, en un orden claro
- Nombra a los sospechosos de siempre: imagen, versiones, paquetes, servicios de fuera y tiempo
- Encuentra la fecha fija comparada con hoy y señala la evidencia
- Confirma la causa cambiando una sola cosa
- Repara el diseño, y no solo mueve la fecha

## Etapa 2: Revisión de un diff

Empiezo por lo que el cambio quiere: una segunda ejecución no debe fallar. Es un buen objetivo. Pero las comprobaciones están verdes porque un pull request no ejecuta la release, así que el verde no dice nada aquí.

La línea más grave es `|| true`. Es cierto que acepta una segunda ejecución, y también acepta todo lo demás: falta de permiso, falta de red, un archivo ausente. Veríamos una release verde sin página. Por eso yo impediría el merge.

Segundo, `needs: package` en lugar de `smoke`. La release ya no espera al job que inicia el paquete, así que un archivo que no funciona puede llegar a los usuarios. Esto no tiene relación con el problema original.

Tercero, `contents: write` pasó al principio. Ahora el job que ejecuta nuestro código y nuestras dependencias puede escribir en el repositorio. Debe volver solo al job `release`.

Cuarto, `${{ github.ref_name }}` dentro de `run`. El nombre de una etiqueta es texto que elige una persona, y ahí se vuelve parte del script. `"$TAG"` estaba bien. Y sin `--draft` y `--verify-tag`, la página es pública al instante, y nadie lee las notas antes.

Lo que yo propondría es resolver el caso real. Antes de actuar, mirar qué existe para la etiqueta. Si no hay nada, crear el borrador. Si hay un borrador, enviar los archivos de nuevo con `--clobber`. Si ya está publicada, comparar los archivos: iguales, está bien; distintos, es un error, y nada cambia. Probaría los tres casos con una etiqueta de prueba en un repositorio de práctica y ofrecería escribirlo en conjunto, porque quien propuso el cambio encontró un problema real.

**Rúbrica**

- Dice que las comprobaciones verdes no prueban un workflow de release
- Impide `|| true` y explica qué fallos oculta
- Encuentra la dependencia perdida de `smoke` y el permiso más amplio
- Encuentra el texto de la etiqueta dentro del script y la falta del borrador
- Propone una release repetible que mira primero el estado

## Etapa 3: Veinticinco minutos

La gente espera por el camino más largo. Aquí todo es un solo camino: 1 más 11 más 5 más 8 son 25 minutos. Entonces, antes de acelerar algo, pregunto qué esperas son reales.

Las pruebas no usan nada de `lint`, y las pruebas con PostgreSQL no usan nada de `test`. La imagen tampoco las necesita para construirse; es la publicación la que debe esperar. Si los cuatro empiezan juntos, el total pasa a ser el del más lento, 11 minutos, y no se quitó ninguna comprobación. También muestra todos los errores de una vez. El precio es que un error de estilo ya no impide los otros jobs, así que un commit malo usa más tiempo de máquina.

Ahora el camino más largo es `test`, y más de un tercio es instalación, 4 de 11 minutos. Miraría la caché: quizá la clave cambia en cada ejecución. Si la instalación baja a cerca de 1 minuto, `test` tarda 8, lo mismo que la imagen. Ese número es una esperanza hasta que lo mida.

Después de eso, los dos deben mejorar para ganar algo. Pediría las pruebas más lentas con `--durations`, porque muchas veces algunas solo esperan. Y mediría varias ejecuciones antes y después, no una. Dejaría un job `result` que necesita los cuatro, para que la comprobación obligatoria siga igual, y no quitaría pruebas para ganar minutos sin decir qué riesgo aceptamos.

**Rúbrica**

- Suma el camino más largo antes de elegir una reparación
- Quita las esperas que ningún job necesita y da el nuevo total de 11 minutos
- Mira después la instalación y la caché y recalcula el camino más largo
- Nombra un costo de ejecutar en paralelo
- Mide varias ejecuciones y no quita ninguna comprobación en silencio

## Etapa 4: Un secreto en un log

Trato la contraseña como conocida por extraños desde ayer. Base64 es una forma de escribir, no una protección.

Primero, la vuelvo inútil: creo una contraseña nueva en el sistema del almacén y desactivo la anterior. Si no tengo ese acceso, llamo ahora a quien lo tiene. Borrar el log viene después, porque ya pueden existir copias. Si el cambio detiene algo en producción, lo digo en voz alta, y preferimos una parada corta a una puerta abierta. Después guardo el valor nuevo como secreto y veo funcionar una ejecución normal.

Segundo, reduzco lo que todavía se ve. Anoto la dirección y la hora de la ejecución, para la investigación, y borro su log. Busco otras ejecuciones del mismo paso, porque pudo mostrar el valor más de una vez.

Tercero, pregunto si se usó: los registros de acceso del almacén desde esa hora hasta el cambio, y qué podía hacer esa cuenta. Lo escribo con horas y aviso a la persona responsable, incluso si no encuentro nada.

Después reparo la causa. La línea de depuración se va, solo el paso que necesita el secreto lo recibe, y pasa a ser un secreto de entorno si solo producción lo usa. Para comprobar que un secreto llegó, un paso puede decir "presente" y nunca mostrarlo. Una cuenta más restringida limita el próximo accidente y, donde el sistema lo acepta, un acceso corto por OIDC no deja contraseña que filtrar. Contaría la historia al equipo sin culpar a nadie: la lección es que GitHub oculta el texto exacto, no sus copias.

**Rúbrica**

- Cambia la contraseña primero y borra el log después
- Sabe que base64 y el enmascaramiento no la protegen
- Busca uso entre la filtración y el cambio, y otros logs
- Avisa a la persona responsable, con horas y hechos
- Previene el próximo: menos pasos con el secreto, una cuenta más restringida u OIDC

## Etapa 5: Una comprobación que nadie quiere

Primero acordaría cuál es la pregunta. No es "¿nos gusta este job?", sino "¿qué perdemos sin él, y cuánto cuesta?".

Para el valor, miraría los últimos meses: ¿este job encontró alguna vez un error que Ubuntu no encontró? Las diferencias de rutas y de fin de línea son típicas. Para el costo, cuento los dos fallos falsos, los minutos que la gente esperó y el tiempo para entender cada uno. Lo llevo en una lista corta, para no votar por una sensación.

Dos clientes usan Windows, así que borrarlo significa que ellos pasan a ser nuestra prueba. Se lo diría claramente a quien habla con ellos, porque también es una decisión de producto.

Entre "obligatorio" y "borrado" hay otros lugares. Podemos ejecutar el job de Windows en cada cambio de `main` y cada semana, fuera de la comprobación obligatoria, con una persona que mira el resultado. O lo mantenemos obligatorio y reparamos la causa, si los dos fallos tienen la misma. Yo propondría lo primero por un mes, con una fecha para revisar los números.

Si el equipo decide borrarlo de todos modos, lo acepto y pido que la decisión quede escrita y que los clientes sepan que Windows ya no se prueba. Lo que quiero evitar es el punto medio: un job rojo que todo el mundo aprende a ignorar.

**Rúbrica**

- Convierte la opinión en valor contra costo, con datos
- Recuerda a los dos clientes y a quien habla por ellos
- Ofrece una opción intermedia con una persona responsable y una fecha de revisión
- Acepta una decisión contraria a la propia opinión y la registra

**Lecciones:** [Leer una ejecución fallida](../../../../modules/m08/reading-a-failed-run/README.es.md), [Funciona localmente, falla en CI](../../../../modules/m08/works-locally-fails-in-ci/README.es.md), [Un pipeline más rápido](../../../../modules/m03/a-faster-pipeline/README.es.md), [Secretos](../../../../modules/m04/secrets/README.es.md), [Inyección de script](../../../../modules/m04/script-injection/README.es.md), [Releases que se pueden repetir](../../../../modules/m06/repeatable-releases/README.es.md), [Una release desde una etiqueta](../../../../modules/m06/release-from-a-tag/README.es.md)

---

[Guía](../../../../docs/localized/README.es.md) · [Volver a los enunciados](../../../../interviews/mocks/mid/README.es.md)
