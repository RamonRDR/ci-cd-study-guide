# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

## Sprint 1

Verificado localmente el 27/12/2026 en Linux:

- El validador de la fundación, el validador del currículo y las pruebas unitarias pasan, solo con la biblioteca estándar.
- Stockline 0.1.0 supera sus pruebas. Su paquete es idéntico en dos construcciones, inicia, informa su versión, registra un movimiento y se detiene limpiamente.
- Todo enlace del mapa de superposición lleva a un archivo que existe en la release publicada, en los tres idiomas.

Repositorio verificado por lectura el 27/12/2026: público, MIT, `main` en `8e09c19`. El ruleset `main protection` (30489913) está activo y exige los cuatro checks en modo estricto.

Este registro no verifica: Windows ni Codex Review. Su evidencia queda en el PR.

## Sprint 2

El Sprint 1 se cerró el 27/12/2026: el PR 2 entró por squash como `21e8c01`, con los cuatro checks obligatorios en verde en `main`.

Verificado localmente el 27/12/2026 en Linux, con Python 3.13:

- Los comandos locales de M00 se ejecutaron, y las salidas mostradas vienen de ellos. Las líneas de log del primer workflow vienen de la ejecución de este repositorio en `main` en `21e8c01`.
- El verificador acepta las tres respuestas y rechaza los tres inicios y los 23 defectos plantados. El lector de workflows da el mismo resultado que PyYAML en todos los workflows del repositorio.
- actionlint 1.7.12 y zizmor 1.33.1 no señalan nada en los workflows correctos. actionlint encuentra dos de los tres errores del ejercicio sobre comprobación local, como dice la lección.

No verificado: los workflows de ejemplo no se iniciaron en GitHub, los pasos en las páginas de GitHub se leyeron en la documentación y no se probaron con una cuenta nueva, y los comandos PowerShell de las lecciones se ejecutaron con PowerShell 7 en Linux, no en Windows.

## Sprint 3

El Sprint 2 se cerró el 27/12/2026: el PR 3 entró por squash como `6d8d395`, con los cuatro checks obligatorios en verde en `main`.

Verificado localmente el 27/12/2026 en Linux:

- El verificador acepta las 18 respuestas y rechaza los 18 inicios y los 115 defectos plantados, 92 de ellos nuevos.
- Los workflows de ejemplo de las lecciones se ejecutaron con act 0.2.99, que imita GitHub Actions en contenedores, salvo donde la lección dice lo contrario. Las salidas mostradas vienen de esas ejecuciones o de los comandos locales.
- Stockline 0.2.0 pasa sus 9 pruebas con SQLite y sus 5 pruebas con PostgreSQL 17. Sin el bloqueo, la prueba de retiradas simultáneas falla en la mayoría de las ejecuciones, pero no en todas.
- Cada paquete de `stockline/requirements` tiene versión exacta y hashes.

No verificado: nada de estos módulos se inició en GitHub. act no imita grupos de concurrencia, rulesets, las páginas de una ejecución ni runners Windows, y no pudo completar la subida de un artefacto; esas partes vienen de la documentación leída en diciembre de 2026. Los comandos PowerShell se ejecutaron con PowerShell 7 en Linux.

## Sprint 4

El Sprint 3 se cerró el 27/12/2026: el PR 4 entró por squash como `b48ebf3`, con los cuatro checks obligatorios en verde en `main`.

Verificado localmente el 27/12/2026 en Linux:

- El verificador acepta las 32 respuestas y rechaza los 32 inicios y los 190 defectos plantados, 75 de ellos nuevos.
- El paquete de Stockline tiene el mismo checksum con Python 3.12 y 3.13. La imagen se construyó, quedó sana, respondió desde fuera y se eliminó.
- Los workflows de las lecciones se ejecutaron con act 0.2.99, salvo donde la lección dice lo contrario. La subida y la descarga de artefactos se reemplazaron por copias, el registry de GitHub por uno local con inicio de sesión, `gh` por un pequeño script que imita sus releases, y el servicio de identidad por un servidor local.
- El changelog dice que un archivo SQLite de la 0.1.0 funciona con la 0.2.0. Eso se probó con las dos versiones.

No verificado: nada de estos módulos se inició en GitHub. Los forks, Dependabot, la extensión del lockfile, la firma y su verificación, la publicación en `ghcr.io`, una release real, las releases inmutables, los rulesets de etiquetas y los grupos de concurrencia vienen de la documentación y del código fuente leídos en diciembre de 2026. Los comandos PowerShell se ejecutaron con PowerShell 7 en Linux.

## Sprint 5

El Sprint 4 se cerró el 27/12/2026: el PR 5 entró por squash como `9190f8a`, con los cuatro checks obligatorios en verde en `main`.

Verificado localmente el 27/12/2026 en Linux:

- El verificador acepta las 40 respuestas y rechaza los 40 inicios y los 241 defectos plantados, 51 de ellos nuevos.
- `scripts/deployment_smoke.py` desplegó Stockline con Compose, desplegó una versión sana e inútil, la rechazó con la comprobación, volvió atrás y encontró los datos de antes.
- Los workflows de las lecciones se ejecutaron con act 0.2.99, salvo donde la lección dice lo contrario. El registry de GitHub se reemplazó por uno local, y la transferencia de artefactos, por copias.
- Los 100 registros de la referencia tienen el mismo código en los tres idiomas. actionlint aceptó sus ejemplos YAML, dentro de workflows completos.

No verificado: nada de estos módulos se inició en GitHub. Los entornos, las aprobaciones, la página Deployments, las nuevas ejecuciones, los grupos de concurrencia, los permisos, la facturación y las programaciones vienen de la documentación leída en diciembre de 2026. La forma nueva `$/` para actions y workflows locales se explica y no se usa, porque actionlint 1.7.12 y act 0.2.99 la rechazan. Los comandos de `gh` en la referencia se compararon con su manual.

## Sprint 6

El Sprint 5 se cerró el 27/12/2026: el PR 6 entró por squash como `ec677c2`, con los cuatro checks obligatorios en verde en `main`.

Verificado localmente el 27/12/2026 en Linux:

- El verificador acepta las 60 respuestas y rechaza los 60 inicios y los 386 defectos plantados. Los proyectos tienen 75 de ellos y los desafíos, 70.
- Las respuestas de 13 quizzes se demostraron con comandos, y el CI lo repite en los dos sistemas. Las demás se revisaron con lectura, con la documentación o con una ejecución en act.
- Las salidas mostradas en los proyectos vienen de ejecuciones de los inicios y de las soluciones con act 0.2.99. Cada solución dice qué se adaptó: copias en lugar de artefactos, un registry local y un programa en lugar de `gh`.
- Los casos de las entrevistas son ficticios. Sus logs vienen de ejecuciones reales y se acortaron; los tiempos de la entrevista Mid-level son inventados, y el texto lo dice.

No verificado: ninguno de estos workflows se inició en GitHub. Los entornos, las aprobaciones, el orden de una matriz, los permisos, el registry, `runner.temp` en Windows y Dependabot vienen de la documentación leída en diciembre de 2026. Dos versiones de Python y Windows del proyecto de la matriz no se vieron en verde. El verificador del proyecto de la imagen no nota dos defectos, y el enunciado lo dice. Ninguna otra persona hizo los proyectos de principio a fin, y ninguna persona externa revisó las respuestas modelo.

## Sprint 7

El Sprint 6 se cerró el 27/12/2026: el PR 7 entró por squash como `ef3e44f`, con los cuatro checks obligatorios en verde en `main`.

Verificado localmente el 27/12/2026 en Linux:

- Leídos en portugués: las lecciones y respuestas de M00 a M08 y la referencia. Los ejemplos de código más largos se cortaron en esta lectura, porque los verificadores y las ejecuciones de los sprints anteriores los cubren. Leídos en inglés durante el Sprint 6 y terminados ahora: los proyectos, quizzes, desafíos, preguntas y entrevistas simuladas. Leídos por muestra: cinco lecciones, un proyecto, un quiz y la mayor parte de los desafíos en español, y cinco lecciones en inglés.
- Una comparación de las 142 páginas que existen en tres idiomas encontró el mismo código, los mismos títulos, listas y tablas. Las 16 diferencias que quedan son nombres de ejemplo traducidos, páginas oficiales en otro idioma y una palabra marcada como código. Todas se revisaron.
- Corregido: cuatro ejercicios que ponen texto de fuera o un token en un comando no se llamaban vulnerables en el archivo, y cinco páginas no lo decían junto al ejercicio. Ahora una prueba exige las dos marcas. Las páginas en portugués y español usan una sola palabra, "output", para los valores de pasos y jobs.
- Los 69 enlaces a otras guías de estudio apuntan a archivos que existen en la etiqueta publicada de cada guía.
- El consumidor de referencia acepta los archivos congelados de esta versión y rechaza cada caso inválido de las pruebas. Lee el contenido y nunca lo ejecuta.

No verificado: los enlaces externos de documentación se leyeron en los sprints anteriores y no se abrieron de nuevo. Ningún sitio usa el contenido todavía, así que nadie lo vio allí. Ninguna persona siguió la guía de principio a fin, y pueden quedar errores en las páginas en español e inglés que no se releyeron. El ensayo en GitHub, con entornos, aprobación y rollback, está planificado para el Sprint 9.

## Sprint 8

El Sprint 7 se cerró el 27/12/2026: el PR 8 entró por squash como `0a7aa00`, con los cuatro checks obligatorios en verde en `main`.

Verificado localmente el 27/12/2026 en Linux:

- El mantenedor eligió el símbolo A, un lazo continuo con una flecha, y el cobre `#C26A2D` en una lámina con cuatro símbolos y tres colores.
- El cobre tiene un contraste de 4,87:1 con el fondo azul marino y de 3,55:1 con el claro, así que sirve para formas, no para texto pequeño. A 24 píxeles, la flecha, el libro y el símbolo de código pierden detalle.
- Los 27 badges compartidos son iguales, byte a byte, a los de Learning Hub en el commit registrado en la procedencia.
- El README se vio en una simulación de GitHub, en anchos de computadora y móvil, claro y oscuro. Los badges técnicos eran aproximaciones, porque su sitio no estaba accesible desde allí.
- Los números de los badges técnicos vienen de los logs de la ejecución en `main` que indica el README: 98 pruebas del repositorio, 60 ejercicios, 13 quizzes comprobados y 17 comprobaciones del pipeline, de las cuales seis son del paquete, seis de la imagen y cinco del despliegue.
- El README no enlaza la guía de Docker, porque su versión 1.0.0 todavía no se ha publicado.

Este registro no verifica: el README en el propio GitHub, cómo muestra cada sitio la imagen de vista previa, que el mantenedor sube en la configuración de GitHub, ni Windows y Codex Review, que pertenecen al PR.

## Sprint 9

El Sprint 8 se cerró el 27/12/2026: el mantenedor aprobó el arte y el README, y el PR 9 entró por squash como `7f51d62`, con los cuatro checks obligatorios en verde en `main`.

Verificado el 27/12/2026:

- El README ahora usa los números de esa ejecución en `main`: 109 pruebas del repositorio, 60 ejercicios, 13 quizzes comprobados y 17 comprobaciones del pipeline.
- Los números de las notas de la versión se comparan con el currículo y las evaluaciones, y una prueba demuestra que un número incorrecto se detecta.
- La descripción, el sitio, la licencia MIT y los 20 temas del repositorio corresponden al contenido y no necesitan cambios.
- Este sprint cambia solo la presentación, las notas, los registros y sus comprobaciones. Las rutas congeladas son iguales a las de `7f51d62`.

Este registro forma parte de la versión, así que se escribió antes de la etiqueta. La etiqueta, la release y la imagen de vista previa se verifican después de la publicación, fuera de este archivo.
