# Injeção de script

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconhecer texto de fora que vira comando e passá-lo com segurança

## Pré-requisitos

[Segredos](../secrets/README.pt-BR.md).

## Conceitos

Antes de uma etapa rodar, o GitHub troca cada `${{ }}` pelo valor dele e escreve o resultado em um script. Só depois o shell lê. Então o shell não tem como saber qual parte você escreveu e qual parte veio de fora.

Se o valor é um texto que outra pessoa escolheu, essa pessoa pode escrever um pedaço do seu script. Isso é uma injeção de script. As fontes mais comuns são:

- o título e o texto de um pull request ou issue, comentários e mensagens de commit;
- o nome de uma branch: o Git aceita nomes com `$`, parênteses e aspas;
- uma entrada de `workflow_dispatch`, quando é um texto livre;
- um output de uma etapa que leu um destes itens.

A solução tem duas metades. Passe o texto por `env`, para ele nunca entrar no script. Depois use a variável do shell entre aspas duplas, `"$TITLE"`, para ela continuar sendo um único valor.

## Exemplos

Esta etapa só aceita títulos que começam com uma palavra como `fix:`. A primeira forma é um exemplo ruim, e a segunda é a correção dela:

```yaml
      # Bad example: the title becomes a part of the script.
      - name: Check the title
        run: echo "${{ github.event.pull_request.title }}" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

```yaml
      # Fixed: the script never changes, and the title is only a value.
      - name: Check the title
        env:
          TITLE: ${{ github.event.pull_request.title }}
        run: echo "$TITLE" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

Você pode ver a diferença na sua máquina com um título inofensivo. Salve isto como `title.sh`, fora do repositório, e execute `bash title.sh`. No Windows, use o Git Bash, que vem com o Git:

```bash
title='fix: typo"; echo "This line was a command'

# Bad: the text becomes a part of the script.
bash -c 'echo "Title: '"$title"'"'

# Good: the script is fixed, and the text is only a value.
TITLE="$title" bash -c 'echo "Title: $TITLE"'
```

## Resultados esperados

A saída real no Linux:

```text
Title: fix: typo
This line was a command
Title: fix: typo"; echo "This line was a command
```

Na forma ruim, as aspas dentro do título fecharam o texto, e o resto rodou como um segundo comando. Na forma boa, os mesmos caracteres são impressos. O mesmo aconteceu no act, com um evento de pull request que tinha esse título: a etapa ruim executou dois comandos, e a corrigida mostrou o título inteiro.

## Erros comuns

Colocar aspas em volta de `${{ }}` e se sentir seguro: o texto traz as próprias aspas. Escrever `${{ env.TITLE }}` dentro de `run`: também é trocado antes do shell, então nada mudou. Usar `$TITLE` sem aspas: não vira comando, mas é cortado nos espaços, e `*` vira uma lista de arquivos.

## Segurança

O texto injetado tem tudo o que a etapa tem: o token, os segredos do job e o disco dele. A correção fecha a porta, e poucas permissões reduzem o estrago se você esquecer uma. O actionlint e o verificador deste guia acham as fontes mais conhecidas, mas não todas. A página do GitHub sobre [injeção de script](https://docs.github.com/en/actions/concepts/security/script-injections) lista outras.

## Atividade guiada

A equipe exige a verificação do título em `practice/m04/script-injection/start/title.yml`. O arquivo é um exemplo ruim. Na pasta do guia:

```bash
python practice/check.py m04/script-injection
```

```text
Checking practice/m04/script-injection/start/title.yml
problem: permission not needed: contents: read
problem: job title, step 1: text from outside inside the command: github.head_ref
problem: job title, step 2: text from outside inside the command: github.event.pull_request.title
problem: jobs.title.steps.0.env.BRANCH: expected ${{ github.head_ref }}, found (nothing)
problem: jobs.title.steps.0.run: expected echo "Branch - $BRANCH", found echo "Branch - ${{ github.head_ref }}"
problem: jobs.title.steps.1.env.TITLE: expected ${{ github.event.pull_request.title }}, found (nothing)
problem: jobs.title.steps.1.run: expected echo "$TITLE" | grep -E "^(feat|fix|docs|refactor|test|ci):.", found echo "${{ github.event.pull_request.title }}" | grep -E "^(feat|fix|docs|refactor|test|ci):."
Result: 7 problem(s).
```

1. Um pull request tem este título: `anything"; echo "fix: ok`. Escreva o script que o shell recebe no arquivo ruim. A verificação passa?
2. Conserte o arquivo. O que a verificação diz agora sobre o mesmo título?
3. Quais destes precisam de `env` em um `run`: `github.sha`, `github.head_ref`, uma entrada com `type: choice`, uma entrada com `type: string`, a mensagem do último commit?

Compare com a [resposta](../answers/README.pt-BR.md#injeção-de-script).

## Resumo

`${{ }}` dentro de `run` escreve o script; não passa um valor. Para qualquer texto que outra pessoa pode escolher, use `env` e depois `"$NOME"`, com aspas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Segredos](../secrets/README.pt-BR.md) · [Próxima: Pull requests de forks](../pull-requests-from-forks/README.pt-BR.md)
