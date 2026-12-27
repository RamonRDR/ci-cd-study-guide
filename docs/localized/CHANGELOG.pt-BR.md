# Changelog

[English](../../CHANGELOG.md) · [Português](CHANGELOG.pt-BR.md) · [Español](CHANGELOG.es.md)

## 1.0.0

[Notas da versão](../releases/v1.0.0.pt-BR.md)

A primeira versão tem o currículo completo em três idiomas, o Stockline e o pipeline dele, as pastas de prática, os projetos, a referência, as avaliações, o contrato de integração e a identidade visual V1.

### Histórico do desenvolvimento

- Documentos básicos, um pacote de exemplo reproduzível e CI no Ubuntu e no Windows.
- Sprint 1: documentos de fundação, dez ADRs, o currículo planejado (12 módulos, 96 entradas) com o schema e o validador, o mapa de sobreposição e o Stockline 0.1.0, que substitui o programa de exemplo.
- Sprint 2: M00 com sete aulas e respostas, três exercícios, o verificador de workflows com defeitos, e actionlint e zizmor no CI com versões fixas e hashes conferidos.
- Sprint 3: M01, M02 e M03 com 24 aulas e respostas, 15 exercícios, e o Stockline 0.2.0, que aceita PostgreSQL e é testado com um container descartável no CI.
- Sprint 4: M04, M05 e M06 com 22 aulas e respostas, e 14 exercícios. O Stockline ganha um comando de empacotamento, uma imagem de container testada no CI, um changelog e uma verificação de release. O verificador recusa texto de fora dentro de um comando, e código de pull request em um evento confiável.
- Sprint 5: M07 e M08 com 15 aulas e respostas, e oito exercícios, e M10, a referência com 100 registros em 12 categorias. O Stockline ganha um arquivo do Compose e uma verificação depois do deploy; o CI faz o deploy de uma versão boa e de uma ruim e volta atrás. O verificador também lê actions compostas e chamadas a workflows reutilizáveis, e recusa entradas (`inputs`) dentro de um comando.
- Sprint 6: oito projetos (M09) com soluções, e 36 quizzes, 12 desafios, 24 perguntas de entrevista e três entrevistas simuladas (M11), todos com respostas. O verificador também lê um segundo workflow e arquivos como o `dependabot.yml`. O CI prova os quizzes que um comando consegue responder, e recusa uma página diferente dos dados.
- Sprint 7: uma revisão final do guia inteiro, o contrato de integração, a página de handoff e um consumidor de referência que recusa conteúdo alterado ou inseguro. Um teste recusa um exercício vulnerável que não esteja marcado no arquivo e na página.
- Sprint 8: a identidade visual, com um laço contínuo em cobre, o README final nos três idiomas, a página do currículo completo e verificações que os comparam com os dados.
- Sprint 9: notas da versão nos três idiomas, com os números comparados com o currículo, e a versão no README. O conteúdo não mudou.
