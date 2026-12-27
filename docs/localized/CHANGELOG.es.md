# Changelog

[English](../../CHANGELOG.md) · [Português](CHANGELOG.pt-BR.md) · [Español](CHANGELOG.es.md)

## 1.0.0

[Notas de la versión](../releases/v1.0.0.es.md)

La primera versión tiene el currículo completo en tres idiomas, Stockline y su pipeline, las carpetas de práctica, los proyectos, la referencia, las evaluaciones, el contrato de integración y la identidad visual V1.

### Historial del desarrollo

- Documentos básicos, un paquete de ejemplo reproducible y CI en Ubuntu y Windows.
- Sprint 1: documentos de fundación, diez ADR, el currículo planificado (12 módulos, 96 entradas) con su esquema y validador, el mapa de superposición y Stockline 0.1.0, que reemplaza el programa de ejemplo.
- Sprint 2: M00 con siete lecciones y respuestas, tres ejercicios, el verificador de workflows con defectos, y actionlint y zizmor en CI con versiones fijas y hashes verificados.
- Sprint 3: M01, M02 y M03 con 24 lecciones y respuestas, 15 ejercicios, y Stockline 0.2.0, que acepta PostgreSQL y se prueba con un contenedor desechable en CI.
- Sprint 4: M04, M05 y M06 con 22 lecciones y respuestas, y 14 ejercicios. Stockline gana un comando de empaquetado, una imagen de contenedor probada en CI, un changelog y una comprobación de release. El verificador rechaza texto externo dentro de un comando, y código de pull request en un evento de confianza.
- Sprint 5: M07 y M08 con 15 lecciones y respuestas, y ocho ejercicios, y M10, la referencia con 100 registros en 12 categorías. Stockline gana un archivo de Compose y una comprobación después del despliegue; el CI despliega una versión buena y una mala y vuelve atrás. El verificador también lee actions compuestas y llamadas a workflows reutilizables, y rechaza entradas (`inputs`) dentro de un comando.
- Sprint 6: ocho proyectos (M09) con soluciones, y 36 quizzes, 12 desafíos, 24 preguntas de entrevista y tres entrevistas simuladas (M11), todos con respuestas. El verificador también lee un segundo workflow y archivos como `dependabot.yml`. El CI demuestra los quizzes que un comando puede responder, y rechaza una página diferente de sus datos.
- Sprint 7: una revisión final de toda la guía, el contrato de integración, la página de handoff y un consumidor de referencia que rechaza contenido cambiado o inseguro. Una prueba rechaza un ejercicio vulnerable que no esté marcado en su archivo y en su página.
- Sprint 8: la identidad visual, con un lazo continuo en cobre, el README final en los tres idiomas, la página del currículo completo y comprobaciones que los comparan con sus datos.
- Sprint 9: notas de la versión en los tres idiomas, con sus números comparados con el currículo, y la versión en el README. El contenido no cambió.
