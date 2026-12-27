# Simulacro de entrevista Senior: respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Etapa 1: Del pull request a producción

Antes de dibujar, pregunto tres cosas: ¿con qué frecuencia queremos entregar, cuánto tiempo puede estar mal el servicio y quién responde de noche? Voy a suponer varias entregas por semana, algunos minutos y un grupo pequeño de guardia. Otra respuesta cambiaría el diseño.

En el pull request, quiero una respuesta rápida: estilo, pruebas unitarias y las pruebas con un PostgreSQL real, en paralelo, y un job obligatorio que los une y rechaza un resultado que no sea éxito. Estos jobs solo leen y no reciben secretos, porque ejecutan código que nadie aprobó todavía.

Después del merge, el pipeline construye la imagen una vez, la inicia, la prueba y solo entonces la publica. Su digest es el nombre que viaja. Solo el job que publica puede escribir paquetes.

Staging recibe ese digest, con su propia configuración. La comprobación pregunta desde fuera: ¿está sano, es esta versión, un movimiento entra y sale? Entonces una persona aprueba producción. La aprobación pertenece al entorno, que acepta solo `main`, y los despliegues se esperan unos a otros en un grupo. En producción, las copias se reemplazan una a la vez, con la misma comprobación, y la página registra digest, versión y commit.

El camino de vuelta existe desde el primer día: la misma puerta del workflow, con el digest anterior, y lo ensayaría cada mes. Los cambios de base de datos van en pasos que la versión anterior acepta, o ese camino de vuelta es falso.

El primer mes dejo fuera canary, varias regiones y la vuelta automática. Necesitan mediciones que todavía no tenemos. Primero mediría el tiempo del merge a producción y cuántos despliegues necesitan una corrección. Si esos números son buenos durante un tiempo, quitar la aprobación humana es una conversación justa. Si pudiera conservar solo dos piezas, conservaría una imagen para todos los lugares y un camino de vuelta ensayado.

**Rúbrica**

- Pregunta por frecuencia, riesgo y personas antes de dibujar
- Construye una vez y lleva el mismo digest hasta producción
- Separa permisos: el código propuesto nunca se ejecuta con secretos ni acceso de escritura
- Dice qué prueba cada etapa e incluye una comprobación después del despliegue y un camino de vuelta ensayado
- Deja algo fuera a propósito y dice cuándo lo cambiaría

## Etapa 2: Un despliegue que salió mal

Primero, el efecto: el servicio lee y no escribe. La salud está verde porque solo lee, así que cualquier monitor que mira la salud dice que todo va bien, mientras cada entrega se rechaza. Avisaría ahora que los movimientos no se están registrando y preguntaría quién puede anotarlos en papel.

Segundo, el diagnóstico. La imagen anterior falla del mismo modo, y funcionaba por la mañana. Entonces la imagen no es la causa; la causa es lo que quedó. El programa dice `attempt to write a readonly database`. La línea nueva lo ejecuta como el usuario 10002, y el archivo de la base de datos pertenece al 10001. El otro usuario puede leer y no puede escribir. Toda la evidencia coincide.

Tercero, la acción. Un despliegue tiene una imagen y una configuración, y volvimos solo la mitad. Vuelvo las dos, 0.2.0 y el `compose.yaml` de la mañana, por el camino de siempre, y ejecuto la misma comprobación. No abro los permisos del archivo a todo el mundo y no copio una línea nueva a mano a esta hora: las dos cosas crean un estado que nadie registró. Cuando las tres líneas estén en `ok` y el movimiento funcione, aviso que terminó, y entonces entran los movimientos del papel.

Después, dos preguntas. ¿Por qué pasó staging? Probablemente su volumen era nuevo y pertenecía al nuevo usuario, así que nunca tuvo datos anteriores. Lo confirmaría, y probaría cada despliegue en un volumen creado por una versión anterior. ¿Y por qué falló el camino de vuelta? Porque nuestro rollback recibe solo un digest. Registraría el commit de la configuración junto con el digest y volvería los dos.

La propia 0.3.0 puede estar bien. Va de nuevo mañana, sin el cambio de usuario. Ese cambio viene solo, con un paso que entrega los archivos al nuevo dueño y un camino de vuelta escrito.

**Rúbrica**

- Dice primero a quién afecta y que la salud está verde mientras la escritura falla
- Concluye por la segunda parte que la imagen no es la causa
- Relaciona el usuario, el dueño del archivo y el mensaje del programa
- Vuelve imagen y configuración por el camino de siempre y lo prueba con la misma comprobación
- Corrige el proceso: datos anteriores en staging y configuración registrada con el digest

## Etapa 3: Una columna obligatoria

La regla que me guía: en cada paso, la versión en ejecución y la anterior deben funcionar, porque durante el reemplazo conviven.

Paso uno, añado la columna y dejo que quede vacía. La versión actual no la conoce, así que antes confirmo que sus inserciones nombran las columnas. También le doy al comando un límite corto de espera por el bloqueo, para que desista y no detenga a todo el mundo.

Paso dos, una versión que siempre escribe el almacén y trata un valor vacío como el anterior. Desde aquí, las filas nuevas están completas. Todavía puedo volver a la versión anterior; dejaría algunas filas vacías, y la lectura ya las acepta.

Paso tres, cuando ninguna copia anterior está en ejecución, lleno las filas antiguas en lotes pequeños, por ejemplo por rangos del identificador, con una pausa entre ellos. Es un trabajo que puedo detener y repetir, y queda fuera del despliegue, porque puede tardar horas. Cuento las filas vacías hasta que el número sea cero y siga así.

Paso cuatro, la regla en la base de datos: la columna pasa a ser obligatoria. En PostgreSQL añadiría la regla sin comprobar las filas antiguas y la validaría después, para que la tabla no quede cerrada mucho tiempo. Lo ensayaría en una copia del mismo tamaño y mediría.

Ese es mi límite. Después del paso cuatro, la versión que no escribe la columna ya no puede insertar, así que espero algunas semanas de trabajo normal antes de él. Para volver después, primero quito la regla, lo que es rápido.

La alternativa es un valor predeterminado fijo en la columna. Es más simple y, con un solo almacén, hasta correcto. No lo conservaría, porque un cliente que olvida el campo registraría en silencio en el lugar equivocado. Y los clientes de la API también necesitan una fecha: el campo empieza como opcional, con un aviso.

**Rúbrica**

- Parte de la regla de que dos versiones conviven en cada paso
- Ordena bien: columna opcional, versión que la escribe, llenado, obligatoria
- Llena las filas antiguas en lotes que pueden parar y repetirse, fuera del despliegue
- Dice exactamente después de qué paso se cierra el camino de vuelta y espera antes de él
- Compara con una alternativa más simple o piensa en los clientes de la API

## Etapa 4: Abrir la puerta a contribuciones

Digo no a la propuesta y lo explico en una frase: la clave estaría en el mismo job que un código escrito por una persona desconocida. Ese evento se ejecuta con la confianza de nuestro repositorio. Para probar el cambio tendríamos que descargarlo, y entonces cualquier línea de una prueba puede leer la clave. El secreto vacío en un fork es la protección, no el problema.

Después resuelvo la necesidad real. La mayoría de las pruebas no necesita el almacén verdadero. Pondría uno falso, iniciado por el job, con las respuestas que nos importan, y eso funciona para todo el mundo sin clave. Las pocas pruebas que necesitan el sistema real se ejecutan después del merge, en `main`, cuando una persona ya leyó el código. El precio es que algunos problemas aparecen un poco más tarde, así que esa ejecución debe tener una persona responsable y debe impedir la entrega cuando quede roja.

Antes de la apertura, reviso en orden de daño. Primero el historial: si una contraseña estuvo alguna vez en un commit o en un log, cambia antes de que el repositorio sea público, porque limpiar el historial no recupera las copias. Después el acceso: lectura por defecto en todo workflow, escritura solo en los jobs que publican, y esos solo desde `main`. Las claves de despliegue van a un entorno que acepta solo `main` y pide una aprobación. Las ejecuciones de quien contribuye por primera vez esperan aprobación, y quien aprueba lee antes los cambios en los archivos de workflow y en las pruebas. Compruebo que ningún texto de un pull request, como el título o el nombre de la rama, entre en un script. Y, si algún job usa máquinas nuestras, no atiende este repositorio.

Al final escribo una página corta para quienes contribuyen, que dice qué se ejecuta y por qué algunas comprobaciones aparecen solo después del merge. La revisaría después de las diez primeras contribuciones.

**Rúbrica**

- Rechaza la propuesta y nombra la mezcla: evento de confianza, código de fuera y una clave
- Resuelve la necesidad con un servicio falso y pruebas reales después del merge
- Admite el costo: algunos problemas se encuentran más tarde
- Cambia toda contraseña que estuvo alguna vez en el historial o en un log
- Revisa permisos, entornos, aprobación de ejecuciones y texto de fuera

## Etapa 5: Nadie cree ya en el rojo

Esa persona tiene razón sobre el costo, así que empiezo por ahí, y no por un principio. Hoy la comprobación retrasa a la gente y no la protege, porque todo el mundo aprendió a presionar el botón hasta que quede verde. Quitarla elimina el retraso y deja al equipo sin ninguna señal. Pido dos semanas y doy números a cambio.

La primera semana clasifico. Tomo las últimas cincuenta ejecuciones rojas y escribo el primer error de cada una. Espero pocas causas para la mayoría: tres o cuatro pruebas, una descarga, un servicio. Esa lista vale más que cualquier opinión.

Después separo las pruebas inestables de las demás. Van a un job que se sigue ejecutando y no es obligatorio, cada una con una persona responsable y una fecha. Si la fecha pasa, la prueba se repara o se borra, y lo decidimos abiertamente. La comprobación obligatoria conserva solo aquello en lo que creemos, así que desde ese día el rojo vuelve a significar algo. No añado repeticiones automáticas alrededor de todas las pruebas. Ocultarían el mismo problema, y también un error real que solo aparece a veces.

También digo lo que perdemos: mientras una prueba está en esa lista, su regla no está protegida. Una regla sobre dinero o stock la repararía primero, sin moverla.

Para el trimestre, propongo dos números a la vista del equipo: cuántas ejecuciones rojas no fueron causadas por el cambio y cuánto espera la gente. Una persona por semana mira las ejecuciones rojas de `main`, por turnos, con tiempo reservado para eso. Si `main` está roja por una razón real, repararla viene antes del trabajo nuevo, o revertimos.

Mostraría los números a la gerencia después de dos semanas. Si los fallos falsos no bajaran claramente, me habría equivocado en las causas y volvería con otro plan, incluida la opción de quitar la comprobación. No pediría a la gente que confiara en ella. La confianza vuelve cuando el rojo acierta varias veces seguidas.

**Rúbrica**

- Acepta que la queja es justa y pide un plazo corto, con números a cambio
- Clasifica fallos reales antes de elegir una reparación
- Saca las pruebas inestables de la comprobación obligatoria, con responsable y fecha, y dice qué se pierde
- No oculta el problema con repetición automática
- Define cómo saber si el plan falló

**Lecciones:** [Promover el mismo artefacto](../../../../modules/m06/promoting-the-same-artifact/README.es.md), [Comprobaciones después del despliegue](../../../../modules/m07/checks-after-deployment/README.es.md), [Volver atrás](../../../../modules/m07/rolling-back/README.es.md), [Cambios en la base de datos](../../../../modules/m07/database-changes/README.es.md), [Pull requests de forks](../../../../modules/m04/pull-requests-from-forks/README.es.md), [Reejecuciones y checks inestables](../../../../modules/m08/reruns-and-flaky-checks/README.es.md), [Entornos y aprobación](../../../../modules/m07/environments-and-approval/README.es.md)

---

[Guía](../../../../docs/localized/README.es.md) · [Volver a los enunciados](../../../../interviews/mocks/senior/README.es.md)
