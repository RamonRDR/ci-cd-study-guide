# Simulacro de entrevista Junior: respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Etapa 1: Un pipeline que conoces

Voy a usar mi repositorio de práctica, que tiene una pequeña API de stock. El workflow empieza cuando alguien abre o actualiza un pull request, y otra vez cuando un cambio entra en `main`. Tiene jobs separados para el estilo, las pruebas unitarias y las pruebas con un PostgreSQL real. Un último job, `result`, une los tres, y la regla de la rama lo exige.

Elegí el pull request como primer evento porque quiero la respuesta antes del merge, no después. Cada job empieza en una máquina limpia, así que, si olvido hacer commit de un archivo, el pipeline lo descubre.

El verde me dice que los comandos terminaron con código 0. No me dice que el programa sea correcto. Si nadie escribió una prueba para una entrega grande, el pipeline no hará esa pregunta. También miro el número de pruebas que se ejecutaron, porque un filtro en el comando puede dejar algunas fuera. Practiqué esto sin un equipo, así que todavía no vi cómo funciona en un grupo grande, y me gustaría aprender cómo lo hacen ustedes.

**Rúbrica**

- Dice cuál es el evento y por qué viene antes del merge
- Describe los jobs por lo que protegen, no solo por sus nombres
- Explica que verde significa código de salida 0 y da un ejemplo de lo que no prueba
- Es honesto sobre el tamaño de la experiencia

## Etapa 2: Explica un workflow en revisión

Lo leo de afuera hacia adentro. Empieza solo con un push a `main`, el permiso general es de lectura, los dos jobs tienen límite de tiempo y las actions están fijadas por un commit completo. Esas tres últimas cosas son buenas.

Después sigo el paquete. `tools/package.py` escribe en `dist`, pero el envío toma `build`. Esa carpeta no existe. De forma predeterminada la action solo da una advertencia, así que `package` quedaría verde y no se guardaría nada. Este es mi primer comentario: cambiar la ruta a `dist` y añadir `if-no-files-found: error`, para que un paquete ausente quede rojo.

Mi segundo comentario es sobre el orden. `smoke` no tiene `needs`, así que los dos jobs empiezan juntos, y busca un artefacto que todavía no existe. Falta `needs: package`. Incluso con la ruta correcta, fallaría o dependería de la suerte.

Tercero, esto se ejecuta después del merge. Yo añadiría `pull_request`, para saberlo antes. Y `smoke` usa el Python de la imagen, mientras `package` usa 3.12. Preguntaría si es a propósito, porque la respuesta decide si es un problema.

Los dos primeros deben cambiar antes del merge. En los otros dejaría una pregunta o una sugerencia. Y haría la construcción una vez en mi máquina antes de escribir, para ver la carpeta con mis propios ojos.

**Rúbrica**

- Explica el objetivo del archivo antes de buscar errores
- Nota que el envío toma una carpeta que nadie escribe y que el job queda verde
- Nota que falta `needs` y dice qué pasa sin él
- Nota que nada se ejecuta antes del merge
- Separa lo que impide el merge de lo que es sugerencia

## Etapa 3: Un pull request en rojo

El primer error real es `No module named 'requests'`. El archivo de prueba ni siquiera se pudo cargar, así que esto no es un resultado incorrecto de una prueba. El número lo confirma: 7 y no 9. Las pruebas del servidor fueron reemplazadas por un error de carga, y las demás pasaron.

Funciona en mi portátil porque `requests` está instalado ahí, probablemente por otro proyecto. El runner empieza vacío y solo tiene lo que pide el repositorio. Entonces el pipeline tiene razón, y mi cambio está incompleto.

Para probarlo, crearía un entorno virtual nuevo, sin ese paquete, y ejecutaría el mismo comando. Espero el mismo mensaje.

Después hay dos caminos. Stockline no tiene bibliotecas en su uso normal, así que primero preguntaría si una llamada vale la primera dependencia, porque `urllib.request` de Python puede hacerlo. Si el equipo quiere la biblioteca, la añado a la lista corta de requisitos, genero la lista completa con versiones y hashes e instalo desde esa lista en el job. Lo que no haría es poner `pip install requests` directo en el workflow, sin versión: el pipeline quedaría verde y la próxima persona tendría el mismo problema. Después del commit, compruebo que la nueva ejecución es la suya y que las 9 pruebas se ejecutaron, más las nuevas.

**Rúbrica**

- Señala la línea exacta y dice que un archivo no se cargó
- Usa el número de pruebas como evidencia
- Explica la diferencia entre el portátil y la máquina limpia, y cómo probarlo
- Repara la lista de dependencias, con versiones, y no solo el workflow
- No propone ejecutar el job de nuevo ni omitir la prueba

## Etapa 4: Viernes por la tarde

Primero averiguaría qué está rojo, porque la respuesta depende de eso y toma dos minutos. Diría: "Dame un momento para leer el primer error, y vuelvo con opciones."

Si una prueba encontró un error en mi cambio, integrarlo ahora pone el error en `main` justo antes del fin de semana. Propondría dejar esa parte fuera o integrar el lunes. Si la comprobación falla por una razón que no es mía, por ejemplo un servidor que no responde, una nueva ejecución es justa, y anoto que ocurrió.

Explicaría por qué no quiero `|| true`. No omite solo este fallo. Hace que el comando siempre termine bien, para todo el mundo, y el lunes nada estará rojo para recordárnoslo. Si el negocio de verdad no puede esperar, hay caminos mejores: integrar un cambio menor, o quitar la comprobación de la regla por un tiempo definido, con una issue, una persona responsable y una fecha, por decisión de quien responde por el repositorio. Eso deja un rastro.

Si la persona insiste, no peleo y tampoco lo oculto. Digo que no me siento con comodidad para tomar esa decisión sin nadie más, pregunto a quien es responsable y escribo el riesgo en el pull request. Quizá me falta algún contexto, así que también pregunto qué pasa si esto espera hasta el lunes.

**Rúbrica**

- Lee el fallo antes de tomar una posición
- Explica que `|| true` oculta todo fallo futuro de ese comando
- Ofrece al menos una alternativa real de alcance pequeño
- Deja un rastro: una issue, una persona responsable y una fecha
- No está de acuerdo, pero con respeto, y sabe a quién preguntar

**Lecciones:** [Por qué automatizar](../../../../modules/m00/why-automate/README.es.md), [De un check fallido a la corrección](../../../../modules/m00/a-failing-check/README.es.md), [Revisar un workflow](../../../../modules/m01/reviewing-a-workflow/README.es.md), [Dependencias entre jobs](../../../../modules/m02/job-dependencies/README.es.md), [Instalar dependencias](../../../../modules/m03/installing-dependencies/README.es.md), [Compartir artefactos entre jobs](../../../../modules/m05/sharing-artifacts/README.es.md)

---

[Guía](../../../../docs/localized/README.es.md) · [Volver a los enunciados](../../../../interviews/mocks/junior/README.es.md)
