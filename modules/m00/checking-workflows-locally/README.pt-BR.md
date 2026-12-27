# Conferir workflows localmente

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conferir um workflow na sua máquina e dizer o que uma conferência local não prova

## Pré-requisitos

[Seu primeiro workflow](../first-workflow/README.pt-BR.md), com uma execução verde no seu repositório de prática.

## Conceitos

Enviar um commit para descobrir um erro de digitação leva minutos e enche o histórico de mensagens "fix ci". Muitos erros podem ser achados antes disso, na sua máquina. Existem três tipos de conferência local:

- **Ler as regras de uma equipe:** o verificador deste guia pede permissões, limite de tempo e actions fixadas. O GitHub não obriga você a ter isso.
- **Ler a linguagem do GitHub Actions:** o [actionlint](https://github.com/rhysd/actionlint/blob/main/docs/install.md) é um programa gratuito que conhece as chaves, os valores e as expressões válidas.
- **Executar os comandos:** rode você cada linha de `run`, na mesma pasta.

Nenhuma delas inicia o workflow, então nenhuma prova que o evento acontece, que o runner tem as ferramentas ou que as permissões bastam. Só uma execução no GitHub prova isso.

## Exemplos

Instale o actionlint pela página oficial, por exemplo com `winget install actionlint` no Windows ou `brew install actionlint` no macOS. Os exemplos usam a versão 1.7.12. No seu repositório de prática, ele encontra os workflows sozinho:

```bash
actionlint
```

Na pasta do guia, o verificador lê qualquer workflow pelo caminho:

```bash
python practice/check.py --file ../stockline-practice/.github/workflows/tests.yml
```

## Resultados esperados

O actionlint não mostra nada quando não encontra nada, e o código de saída dele é 0. O verificador diz:

```text
Checking ../stockline-practice/.github/workflows/tests.yml
Result: no problem found.
```

No CI, este guia executa os dois nos próprios workflows e em todas as respostas.

## Erros comuns

Confiar em uma ferramenta só: cada uma conhece uma parte diferente. Instalar uma ferramenta copiando um comando de um fórum: use a página oficial. Esperar que uma conferência local ache um nome de branch errado em `on`: `branches: [master]` é válido e simplesmente nunca inicia em um repositório cuja branch é `main`.

## Segurança

Ler um workflow é seguro. Executar os comandos dele nem sempre é: antes de rodar uma linha de um arquivo que você não escreveu, entenda o que ela faz. Etapas que publicam ou apagam algo não devem ser testadas na sua máquina.

## Atividade guiada

O arquivo `practice/m00/checking-workflows-locally/start/tests.yml` tem dois jobs e três erros. Isto é o que cada ferramenta diz sobre ele, com as linhas do actionlint encurtadas:

```bash
actionlint -oneline practice/m00/checking-workflows-locally/start/tests.yml
python practice/check.py m00/checking-workflows-locally
```

```text
tests.yml:14:5: unexpected key "timeout-minute" for "job" section. expected one of ...
tests.yml:25:3: job "version" needs job "tests" which does not exist in this workflow
```

```text
Checking practice/m00/checking-workflows-locally/start/tests.yml
problem: job test: unknown key: timeout-minute
problem: job test: no timeout-minutes
problem: job version: needs a job that does not exist: tests
problem: missing command: python -m unittest discover -s tests
Result: 4 problem(s).
```

1. Qual erro o actionlint não viu, e por quê?
2. Que tipo de conferência local acha esse erro sem o verificador do guia?
3. Conserte o arquivo até os dois não reclamarem mais. Escreva duas coisas que ainda não estão provadas.

Compare com a [resposta](../answers/README.pt-BR.md#conferir-workflows-localmente).

## Resumo

Confira as regras, a linguagem e os comandos na sua máquina, porque é rápido. Depois diga o que falta: uma conferência local prova que o arquivo está bem escrito, não que ele roda no GitHub.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Seu primeiro workflow](../first-workflow/README.pt-BR.md) · [Próxima: De um check com falha à correção](../a-failing-check/README.pt-BR.md)
