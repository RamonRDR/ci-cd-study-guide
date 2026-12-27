# Seu repositório de prática

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar um repositório público de prática com dados fictícios e conferir as configurações do Actions

## Pré-requisitos

[O projeto Stockline](../the-stockline-project/README.pt-BR.md), e uma [conta no GitHub](https://github.com/signup). Você também precisa saber clonar, commitar e enviar com push.

## Conceitos

O GitHub Actions é o serviço do GitHub que executa pipelines. Ele lê os pipelines do repositório, então para praticar você precisa de um repositório seu, onde possa quebrar coisas sem atrapalhar ninguém.

Este guia usa um repositório público. Em dezembro de 2026, as máquinas padrão do GitHub são [gratuitas para repositórios públicos](https://docs.github.com/en/billing/concepts/product-billing/github-actions), e um repositório privado tem uma franquia mensal. Alguns recursos dos próximos módulos, como a aprovação antes de um deploy, exigem um repositório público no plano gratuito.

Público significa que qualquer pessoa pode ler o código, o histórico e os arquivos do pipeline, e que qualquer pessoa com login pode ler os logs. Isso serve para dados fictícios, e só para eles.

## Exemplos

No GitHub, [crie um repositório](https://github.com/new) chamado `stockline-practice`. Escolha Public e adicione um README. Depois, na pasta que contém `ci-cd-study-guide`, clone esse repositório com seu nome de usuário no lugar de `YOUR-USER` e copie o projeto. No Bash:

```bash
git clone https://github.com/YOUR-USER/stockline-practice.git
cp -R ci-cd-study-guide/stockline/app ci-cd-study-guide/stockline/tests ci-cd-study-guide/.gitignore stockline-practice
cd stockline-practice
git status --short
```

No PowerShell, só a cópia é diferente:

```powershell
Copy-Item -Recurse ci-cd-study-guide/stockline/app, ci-cd-study-guide/stockline/tests, ci-cd-study-guide/.gitignore stockline-practice
```

Agora abra a página do repositório, depois Settings, Actions, General, e compare:

| Seção | O que procurar |
|---|---|
| Actions permissions | O Actions está permitido. Ligue "Require actions to be pinned to a full-length commit SHA" |
| Aprovação para pull requests de forks | Pelo menos quem contribui pela primeira vez precisa da sua aprovação |
| Workflow permissions | Só leitura, e o Actions não pode criar nem aprovar pull requests |

## Resultados esperados

Antes do commit, `git status --short` mostra exatamente três itens novos:

```text
?? .gitignore
?? app/
?? tests/
```

Em um repositório pessoal novo, as duas últimas seções da tabela já vêm com esses valores. Os nomes e os padrões vêm da [página oficial](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository), lida em dezembro de 2026. Esta aula não foi testada com uma conta nova.

## Erros comuns

Copiar o guia inteiro: os pipelines dele viriam junto. Copie só os três itens. Trabalhar em um fork do guia: um fork tem regras especiais, e seus pull requests poderiam ir para o lugar errado. Mudar a configuração para acesso de escrita porque um exemplo falha: o certo é dar uma permissão a um job, como você vai ver mais adiante.

## Segurança

Cada commit leva seu nome e um endereço de e-mail, e em um repositório público todo mundo pode ler os dois. Se você não quer mostrar o seu, ligue o [endereço privado do GitHub](https://github.com/settings/emails) e configure o Git para usá-lo antes do primeiro commit.

## Atividade guiada

Antes de commitar, decida o que pode entrar neste repositório. Para cada item, escreva sim ou não e por quê:

1. A pasta `tests`.
2. O arquivo `stockline.db`, que apareceu quando você executou a API.
3. Um arquivo com uma senha de verdade, "só até amanhã".
4. Uma lista de produtos copiada da empresa onde você trabalha, sem os preços.

Depois faça o commit, envie e abra a aba Actions do repositório. Antes, faça uma previsão: o que vai aparecer lá?

```bash
git add .gitignore app tests
git commit -m "feat: add Stockline 0.1.0"
git push
```

Compare com a [resposta](../answers/README.pt-BR.md#seu-repositório-de-prática).

## Resumo

Um repositório público seu, com dados fictícios, é o lugar para praticar. Confira uma vez as configurações do Actions: actions fixadas por SHA, aprovação para forks e só leitura.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O projeto Stockline](../the-stockline-project/README.pt-BR.md) · [Próxima: Seu primeiro workflow](../first-workflow/README.pt-BR.md)
