# Especificación

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta: v1.0.0, ID de la guía `ci-cd-study-guide`, pública bajo la licencia MIT. Al terminar la guía, el estudiante construye un pipeline en GitHub Actions que prueba, empaqueta y publica una API, la despliega con aprobación y vuelve atrás cuando algo sale mal.

## Alcance

- **Incluido:** GitHub Actions, checks, pruebas en el pipeline, secretos y permisos, artefactos, imágenes de contenedor, versiones, releases, despliegue controlado, rollback y diagnóstico.
- **No incluido:** GitLab CI, Jenkins, Kubernetes, Terraform, proveedores de nube, runners propios, macOS y servicios de pago.

## Prerrequisitos

- **Necesario:** nociones de Git, ejecutar comandos en una terminal y leer Python sencillo.
- **Recomendado desde M03:** nociones de pruebas automatizadas y SQL. Desde M05: nociones de contenedores.
- **Herramientas:** Python 3.12 y Git. Una cuenta gratuita de GitHub para ver ejecuciones reales y Docker para las lecciones con contenedores. Cada lección también se puede leer sin instalar nada.
- **Coste:** ninguno con un repositorio público de práctica. Los repositorios privados tienen límites, y la guía indica cuáles.

## Metas por seniority

Son metas de estudio, sin promesa de empleo ni certificación.

- **Junior:** crea un workflow que ejecuta las pruebas en cada pull request, lee los logs y corrige un fallo.
- **Mid-level:** construye un pipeline con base de datos, caché, artefacto versionado y release, con permisos mínimos.
- **Senior:** diseña el despliegue con aprobación y rollback, revisa los riesgos de un pipeline y explica qué no garantiza.

## Currículo planificado

| ID | Módulo | Entradas |
|---|---|---:|
| M00 | Primeros pasos | 7 |
| M01 | Workflows | 8 |
| M02 | Datos y flujo | 8 |
| M03 | Pruebas y criterios de calidad | 8 |
| M04 | Seguridad del pipeline | 8 |
| M05 | Artefactos e imágenes | 7 |
| M06 | Versiones y releases | 7 |
| M07 | Despliegue y rollback | 8 |
| M08 | Diagnóstico y mantenimiento | 7 |
| M09 | Proyectos prácticos | 8 |
| M10 | Referencia de CI/CD | 12 |
| M11 | Práctica y entrevistas técnicas | 8 |

Total: 96 entradas planificadas (68 lecciones, 8 proyectos, 12 categorías de referencia, 8 capítulos de evaluación). El [manifiesto](../../../curriculum/manifest.json) indica cuáles están publicadas.

## Proyectos

- Junior: First Stockline Pipeline. Ejecutar las pruebas de Stockline en cada pull request, con permisos mínimos y límite de tiempo.
- Junior: Two-System Matrix. Demostrar que Stockline funciona en Ubuntu y Windows sin repetir el job.
- Junior: Broken Workflow Repair. Encontrar y corregir todos los defectos plantados en un workflow.
- Mid-level: Pipeline with PostgreSQL. Probar la API con una base de datos desechable, con caché y checks obligatorios.
- Mid-level: Versioned Image. Construir, probar y publicar una imagen que se puede rastrear hasta su commit.
- Mid-level: Tagged Release. Publicar una release desde una etiqueta y detenerla cuando versión, notas o archivos no coinciden.
- Senior: Controlled Deployment. Entregar un único artefacto en staging y producción con aprobación, comprobaciones y rollback probado.
- Senior: Pipeline Security Review. Revisar un pipeline vulnerable por riesgo y defender el orden de las correcciones.

Perfil Standard: 36 quizzes (12/12/12), 12 desafíos (4/4/4), 24 preguntas técnicas (8/8/8), 8 proyectos (3/3/2) y 3 simulacros de entrevista (1/1/1; 30/45/60 minutos), en el orden Junior/Mid-level/Senior. Son 75 registros de evaluación más 8 proyectos. Los idiomas no multiplican los recuentos, y la dificultad se registra por separado de la seniority recomendada.
