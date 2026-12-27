# CI/CD Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<div align="center">

### Estudia. Comprende. Practica.

<img src="../assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, CI/CD Study Guide. Lazo continuo cobre con una flecha dentro de llaves de código y hexágono cian, con un libro abierto. Estudia. Comprende. Practica." width="100%" />

<p align="center"><strong>Elige tu idioma</strong><br/><sub>Disponible en 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estudia. Comprende. Practica.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/badge-es.svg" alt="Explora Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-python-es.svg" alt="Estudia Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-git-es.svg" alt="Estudia Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-sql-es.svg" alt="Estudia SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-terminal-es.svg" alt="Estudia Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-http-api-es.svg" alt="Estudia HTTP &amp; API" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-fastapi-es.svg" alt="Estudia FastAPI" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/blob/main/docs/localized/README.es.md"><img src="../assets/learning-hub/study-software-testing-es.svg" alt="Estudia Software Testing" width="207" height="34" /></a>
  <a href="README.es.md" title="Guía actual"><img src="../assets/learning-hub/study-ci-cd-es.svg" alt="Estudia CI/CD (Guía actual)" width="207" height="34" /></a>
  <br/><sub>Guía actual: CI/CD</sub>
</p>
<p align="center"><a href="../specs/project-foundation/overlap-map.es.md">Lo que ya enseñan las otras guías</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Creado y mantenido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnología e integración continua</strong></p>
<p align="center">
  <a href="../../.github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="../adr/0010-platform-compatibility.es.md"><img alt="CI runners Ubuntu · Windows" src="https://img.shields.io/badge/CI%20runners-Ubuntu%20%C2%B7%20Windows-334155" /></a>
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/ci-cd-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Herramientas y dependencias</strong></p>
<p align="center">
  <a href="../../scripts/external_checkers.py"><img alt="actionlint 1.7.12" src="https://img.shields.io/badge/actionlint-1.7.12-176B87" /></a>
  <a href="../../scripts/external_checkers.py"><img alt="zizmor 1.33.1" src="https://img.shields.io/badge/zizmor-1.33.1-176B87" /></a>
  <a href="../../scripts/postgres_smoke.py"><img alt="PostgreSQL 17" src="https://img.shields.io/badge/PostgreSQL-17-176B87" /></a>
  <a href="../adr/0003-dependency-policy.es.md"><img alt="Actions full commit SHA" src="https://img.shields.io/badge/Actions-full%20commit%20SHA-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Pruebas y ejecución</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Repository tests 98 PASS" src="https://img.shields.io/badge/Repository%20tests-98%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Exercises 60 PASS" src="https://img.shields.io/badge/Exercises-60%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Pipeline checks 17 PASS" src="https://img.shields.io/badge/Pipeline%20checks-17%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Proved quizzes 13 PASS" src="https://img.shields.io/badge/Proved%20quizzes-13%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentación e integridad del repositorio</strong></p>
<p align="center">
  <a href="../curriculum.es.md"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Curriculum PASS" src="https://img.shields.io/badge/Curriculum-PASS-2E7D32" /></a>
  <a href="../learning-hub/handoff.es.md"><img alt="Integration contract schema 1" src="https://img.shields.io/badge/Integration%20contract-schema%201-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Ingeniería y desarrollo</strong></p>
<p align="center">
  <a href="../../projects/first-stockline-pipeline/README.es.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-9A4F1B" /></a>
  <a href="../../reference/README.es.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-9A4F1B" /></a>
  <a href="../specs/project-foundation/specification.es.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-9A4F1B" /></a>
</p>

<sub>Registro verificado: <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184">GitHub Actions run 52178405184</a>, main 0a7aa00, árbol d21aa812, 27/12/2026 UTC. Los números son de esa ejecución en Ubuntu, no en vivo. En Windows, las comprobaciones con contenedores no se ejecutan. Los grupos son diferentes: no sumes los números.</sub>
<!-- technical-badges:end -->

</div>

Una guía gratuita e independiente de CI/CD con GitHub Actions para quienes desarrollan backend, en inglés, portugués y español. Aprendes a ejecutar pruebas en cada cambio, proteger secretos y permisos, construir y publicar un artefacto versionado, desplegarlo con aprobación y volver atrás cuando algo sale mal. La práctica usa Stockline, una API de inventario ficticia y pequeña que también se ejecuta en tu propia máquina.

**Estado:** en desarrollo. Los 12 módulos están publicados, y la versión 1.0.0 todavía no se ha lanzado.

## Cómo estudiar

Empieza por M00 y sigue el orden de la tabla de abajo. El [currículo completo](../curriculum.es.md) lista todas las entradas. Lee la lección, estudia su workflow, haz la actividad en la carpeta `start` y solo después abre las respuestas del módulo. En la mayoría de los ejercicios, corriges un archivo de workflow, y un [verificador](../../practice/check.py) dice qué sigue mal. Solo lee el archivo: nada se ejecuta en tu máquina ni en GitHub.

Después de las lecciones, usa M09 para los proyectos, M10 para consulta y M11 para quizzes, desafíos y simulacros de entrevista.

## Prerrequisitos

Necesitas usar una terminal, hacer commit y push con Git y leer Python sencillo. Para hacer los ejercicios, necesitas Git y Python 3.12. Para ver ejecuciones reales, también necesitas una cuenta gratuita de GitHub y un [repositorio de práctica](../../modules/m00/practice-repository/README.es.md). Las lecciones con contenedores usan Docker. No hace falta ningún servicio de pago, y los datos son ficticios. Puedes leer todas las lecciones sin tener una cuenta.

El CI comprueba los ejemplos en Ubuntu y Windows, y ejecuta los contenedores solo en Ubuntu. macOS no se probó. Cada lección dice cómo se comprobó su ejemplo y qué no se vio ejecutándose en GitHub.

## Ruta de estudio

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Módulo</th><th scope="col">Primera entrada</th><th scope="col">Entradas</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Primeros pasos</td><td><a href="../../modules/m00/why-automate/README.es.md">Por qué automatizar</a></td><td align="right">7</td></tr>
  <tr><td>M01</td><td>Workflows</td><td><a href="../../modules/m01/anatomy-of-a-workflow/README.es.md">Anatomía de un workflow</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Datos y flujo</td><td><a href="../../modules/m02/variables-and-contexts/README.es.md">Variables y contextos</a></td><td align="right">8</td></tr>
  <tr><td>M03</td><td>Pruebas y criterios de calidad</td><td><a href="../../modules/m03/tests-in-the-pipeline/README.es.md">Pruebas en el pipeline</a></td><td align="right">8</td></tr>
  <tr><td>M04</td><td>Seguridad del pipeline</td><td><a href="../../modules/m04/what-a-pipeline-can-reach/README.es.md">Qué alcanza un pipeline</a></td><td align="right">8</td></tr>
  <tr><td>M05</td><td>Artefactos e imágenes</td><td><a href="../../modules/m05/what-to-keep/README.es.md">Qué guardar de una ejecución</a></td><td align="right">7</td></tr>
  <tr><td>M06</td><td>Versiones y releases</td><td><a href="../../modules/m06/choosing-a-version/README.es.md">Elegir una versión</a></td><td align="right">7</td></tr>
  <tr><td>M07</td><td>Despliegue y rollback</td><td><a href="../../modules/m07/what-a-deployment-changes/README.es.md">Qué cambia un despliegue</a></td><td align="right">8</td></tr>
  <tr><td>M08</td><td>Diagnóstico y mantenimiento</td><td><a href="../../modules/m08/reading-a-failed-run/README.es.md">Leer una ejecución fallida</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>Proyectos prácticos</td><td><a href="../../projects/first-stockline-pipeline/README.es.md">First Stockline Pipeline</a></td><td align="right">8</td></tr>
  <tr><td>M10</td><td>Referencia de CI/CD</td><td><a href="../../reference/workflow-triggers/README.es.md">Disparadores de workflow</a></td><td align="right">12</td></tr>
  <tr><td>M11</td><td>Práctica y entrevistas técnicas</td><td><a href="../../quizzes/junior/README.es.md">Quiz Junior</a></td><td align="right">8</td></tr>
</tbody>
</table>

Módulos: 12 · Entradas: 96 · Proyectos: 8 · Quizzes: 36 · Desafíos: 12 · Preguntas técnicas: 24 · Simulacros: 3

## Práctica y entrevistas

- **Proyectos:** [First Stockline Pipeline](../../projects/first-stockline-pipeline/README.es.md) es el primero de ocho, cada uno con rúbrica y solución separada.
- **Quizzes:** [Junior](../../quizzes/junior/README.es.md) · [Mid-level](../../quizzes/mid/README.es.md) · [Senior](../../quizzes/senior/README.es.md)
- **Desafíos:** [doce workflows con defectos para corregir](../../challenges/README.es.md), con un verificador.
- **Entrevistas:** [preguntas técnicas](../../interviews/questions/README.es.md) y simulacros: [Junior](../../interviews/mocks/junior/README.es.md) · [Mid-level](../../interviews/mocks/mid/README.es.md) · [Senior](../../interviews/mocks/senior/README.es.md)

Los niveles son metas de estudio, sin promesa de empleo ni de certificación.

## Identidad visual

La [identidad visual V1](../assets/learning-hub/README.es.md) tiene la marca, los créditos y los archivos para descargar.

## Más sobre la guía

- [Roadmap](../roadmap.es.md)
- [Entrega para Learning Hub](../learning-hub/handoff.es.md)
- [Especificación](../specs/project-foundation/specification.es.md)
- [Qué enseñan ya las otras guías](../specs/project-foundation/overlap-map.es.md)
- [Cómo contribuir](CONTRIBUTING.es.md)
- [Licencia MIT](../../LICENSE)

Ramon Rodriguez mantiene este proyecto independiente. GitHub Actions es un producto de GitHub, Inc., que no está afiliada a este proyecto ni lo respalda.
