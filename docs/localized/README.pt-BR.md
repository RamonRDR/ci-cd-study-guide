# CI/CD Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<div align="center">

### Estude. Entenda. Pratique.

<img src="../assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, CI/CD Study Guide. Laço contínuo cobre com uma seta dentro de chaves de código e hexágono ciano, com um livro aberto. Estude. Entenda. Pratique." width="100%" />

<p align="center"><strong>Escolha seu idioma</strong><br/><sub>Disponível em 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estude. Entenda. Pratique.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/badge-pt-br.svg" alt="Explore o Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-python-pt-br.svg" alt="Estude Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-git-pt-br.svg" alt="Estude Git" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-sql-pt-br.svg" alt="Estude SQL" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-terminal-pt-br.svg" alt="Estude Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-http-api-pt-br.svg" alt="Estude HTTP &amp; API" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-fastapi-pt-br.svg" alt="Estude FastAPI" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-software-testing-pt-br.svg" alt="Estude Software Testing" width="207" height="34" /></a>
  <a href="README.pt-BR.md" title="Guia atual"><img src="../assets/learning-hub/study-ci-cd-pt-br.svg" alt="Estude CI/CD (Guia atual)" width="207" height="34" /></a>
  <br/><sub>Guia atual: CI/CD</sub>
</p>
<p align="center"><a href="../specs/project-foundation/overlap-map.pt-BR.md">O que os outros guias já ensinam</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Criado e mantido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnologia e integração contínua</strong></p>
<p align="center">
  <a href="../../.github/workflows/quality.yml"><img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB" /></a>
  <a href="../adr/0010-platform-compatibility.pt-BR.md"><img alt="CI runners Ubuntu · Windows" src="https://img.shields.io/badge/CI%20runners-Ubuntu%20%C2%B7%20Windows-334155" /></a>
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/ci-cd-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Ferramentas e dependências</strong></p>
<p align="center">
  <a href="../../scripts/external_checkers.py"><img alt="actionlint 1.7.12" src="https://img.shields.io/badge/actionlint-1.7.12-176B87" /></a>
  <a href="../../scripts/external_checkers.py"><img alt="zizmor 1.33.1" src="https://img.shields.io/badge/zizmor-1.33.1-176B87" /></a>
  <a href="../../scripts/postgres_smoke.py"><img alt="PostgreSQL 17" src="https://img.shields.io/badge/PostgreSQL-17-176B87" /></a>
  <a href="../adr/0003-dependency-policy.pt-BR.md"><img alt="Actions full commit SHA" src="https://img.shields.io/badge/Actions-full%20commit%20SHA-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Testes e execução</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Repository tests 98 PASS" src="https://img.shields.io/badge/Repository%20tests-98%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Exercises 60 PASS" src="https://img.shields.io/badge/Exercises-60%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Pipeline checks 17 PASS" src="https://img.shields.io/badge/Pipeline%20checks-17%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Proved quizzes 13 PASS" src="https://img.shields.io/badge/Proved%20quizzes-13%20PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentação e integridade do repositório</strong></p>
<p align="center">
  <a href="../curriculum.pt-BR.md"><img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" /></a>
  <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184"><img alt="Curriculum PASS" src="https://img.shields.io/badge/Curriculum-PASS-2E7D32" /></a>
  <a href="../learning-hub/handoff.pt-BR.md"><img alt="Integration contract schema 1" src="https://img.shields.io/badge/Integration%20contract-schema%201-176B87" /></a>
</p>

<hr />

<p align="center"><strong>Engenharia e desenvolvimento</strong></p>
<p align="center">
  <a href="../../projects/first-stockline-pipeline/README.pt-BR.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-9A4F1B" /></a>
  <a href="../../reference/README.pt-BR.md"><img alt="Reference entries 100" src="https://img.shields.io/badge/Reference%20entries-100-9A4F1B" /></a>
  <a href="../specs/project-foundation/specification.pt-BR.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-9A4F1B" /></a>
</p>

<sub>Registro verificado: <a href="https://github.com/RamonRDR/ci-cd-study-guide/actions/runs/52178405184">GitHub Actions run 52178405184</a>, main 0a7aa00, árvore d21aa812, 27/12/2026 UTC. Os números são dessa execução no Ubuntu, não ao vivo. No Windows, as verificações com containers não rodam. Os grupos são diferentes: não some os números.</sub>
<!-- technical-badges:end -->

</div>

Um guia gratuito e independente de CI/CD com GitHub Actions para quem desenvolve backend, em inglês, português e espanhol. Você aprende a executar testes em cada mudança, proteger segredos e permissões, construir e publicar um artefato versionado, fazer o deploy com aprovação e voltar atrás quando algo dá errado. A prática usa o Stockline, uma API de estoque fictícia e pequena que também roda na sua própria máquina.

**Estado:** em desenvolvimento. Os 12 módulos estão publicados, e a versão 1.0.0 ainda não foi lançada.

## Como estudar

Comece pelo M00 e siga a ordem da tabela abaixo. O [currículo completo](../curriculum.pt-BR.md) lista todas as entradas. Leia a aula, estude o workflow dela, faça a atividade na pasta `start` e só depois abra as respostas do módulo. Na maioria dos exercícios, você corrige um arquivo de workflow, e um [verificador](../../practice/check.py) diz o que ainda está errado. Ele só lê o arquivo: nada roda na sua máquina nem no GitHub.

Depois das aulas, use o M09 para os projetos, o M10 para consulta e o M11 para quizzes, desafios e simulados de entrevista.

## Pré-requisitos

Você precisa usar um terminal, fazer commit e push com o Git e ler Python simples. Para fazer os exercícios, você precisa de Git e Python 3.12. Para ver execuções reais, também precisa de uma conta gratuita no GitHub e de um [repositório de prática](../../modules/m00/practice-repository/README.pt-BR.md). As aulas com containers usam o Docker. Nenhum serviço pago é necessário, e os dados são fictícios. Dá para ler todas as aulas sem ter conta.

O CI confere os exemplos no Ubuntu e no Windows, e roda os containers só no Ubuntu. O macOS não foi testado. Cada aula diz como o exemplo dela foi conferido e o que não foi visto rodando no GitHub.

## Trilha de estudo

<table align="center">
<thead><tr><th scope="col">ID</th><th scope="col">Módulo</th><th scope="col">Primeira entrada</th><th scope="col">Entradas</th></tr></thead>
<tbody>
  <tr><td>M00</td><td>Primeiros passos</td><td><a href="../../modules/m00/why-automate/README.pt-BR.md">Por que automatizar</a></td><td align="right">7</td></tr>
  <tr><td>M01</td><td>Workflows</td><td><a href="../../modules/m01/anatomy-of-a-workflow/README.pt-BR.md">Anatomia de um workflow</a></td><td align="right">8</td></tr>
  <tr><td>M02</td><td>Dados e fluxo</td><td><a href="../../modules/m02/variables-and-contexts/README.pt-BR.md">Variáveis e contextos</a></td><td align="right">8</td></tr>
  <tr><td>M03</td><td>Testes e critérios de qualidade</td><td><a href="../../modules/m03/tests-in-the-pipeline/README.pt-BR.md">Testes no pipeline</a></td><td align="right">8</td></tr>
  <tr><td>M04</td><td>Segurança do pipeline</td><td><a href="../../modules/m04/what-a-pipeline-can-reach/README.pt-BR.md">O que um pipeline alcança</a></td><td align="right">8</td></tr>
  <tr><td>M05</td><td>Artefatos e imagens</td><td><a href="../../modules/m05/what-to-keep/README.pt-BR.md">O que guardar de uma execução</a></td><td align="right">7</td></tr>
  <tr><td>M06</td><td>Versões e releases</td><td><a href="../../modules/m06/choosing-a-version/README.pt-BR.md">Escolher uma versão</a></td><td align="right">7</td></tr>
  <tr><td>M07</td><td>Deploy e rollback</td><td><a href="../../modules/m07/what-a-deployment-changes/README.pt-BR.md">O que um deploy muda</a></td><td align="right">8</td></tr>
  <tr><td>M08</td><td>Diagnóstico e manutenção</td><td><a href="../../modules/m08/reading-a-failed-run/README.pt-BR.md">Ler uma execução com falha</a></td><td align="right">7</td></tr>
  <tr><td>M09</td><td>Projetos práticos</td><td><a href="../../projects/first-stockline-pipeline/README.pt-BR.md">First Stockline Pipeline</a></td><td align="right">8</td></tr>
  <tr><td>M10</td><td>Referência de CI/CD</td><td><a href="../../reference/workflow-triggers/README.pt-BR.md">Gatilhos de workflow</a></td><td align="right">12</td></tr>
  <tr><td>M11</td><td>Prática e entrevistas técnicas</td><td><a href="../../quizzes/junior/README.pt-BR.md">Quiz Junior</a></td><td align="right">8</td></tr>
</tbody>
</table>

Módulos: 12 · Entradas: 96 · Projetos: 8 · Quizzes: 36 · Desafios: 12 · Perguntas técnicas: 24 · Simulados: 3

## Prática e entrevistas

- **Projetos:** [First Stockline Pipeline](../../projects/first-stockline-pipeline/README.pt-BR.md) é o primeiro de oito, cada um com rubrica e solução separada.
- **Quizzes:** [Junior](../../quizzes/junior/README.pt-BR.md) · [Mid-level](../../quizzes/mid/README.pt-BR.md) · [Senior](../../quizzes/senior/README.pt-BR.md)
- **Desafios:** [doze workflows com defeito para corrigir](../../challenges/README.pt-BR.md), com um verificador.
- **Entrevistas:** [perguntas técnicas](../../interviews/questions/README.pt-BR.md) e simulados: [Junior](../../interviews/mocks/junior/README.pt-BR.md) · [Mid-level](../../interviews/mocks/mid/README.pt-BR.md) · [Senior](../../interviews/mocks/senior/README.pt-BR.md)

Os níveis são metas de estudo, sem promessa de emprego nem de certificação.

## Identidade visual

A [identidade visual V1](../assets/learning-hub/README.pt-BR.md) tem a marca, os créditos e os arquivos para baixar.

## Mais sobre o guia

- [Roadmap](../roadmap.pt-BR.md)
- [Entrega para o Learning Hub](../learning-hub/handoff.pt-BR.md)
- [Especificação](../specs/project-foundation/specification.pt-BR.md)
- [O que os outros guias já ensinam](../specs/project-foundation/overlap-map.pt-BR.md)
- [Como contribuir](CONTRIBUTING.pt-BR.md)
- [Licença MIT](../../LICENSE)

Ramon Rodriguez mantém este projeto independente. O GitHub Actions é um produto da GitHub, Inc., que não tem afiliação com este projeto nem o endossa.
