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
