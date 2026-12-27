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
