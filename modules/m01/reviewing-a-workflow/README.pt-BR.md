# Revisar um workflow

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar um workflow pelo evento, permissões, versões, limite de tempo e resultado

## Pré-requisitos

[Resumos e anotações](../summaries-and-annotations/README.pt-BR.md).

## Conceitos

Ferramentas acham uma chave com erro de digitação. Elas não sabem o que a sua equipe quer, então uma pessoa ainda precisa ler. Uma ordem fixa ajuda você a não parar no primeiro detalhe pequeno:

| Olhe | Pergunte |
|---|---|
| 1. Evento | Ele inicia quando deveria, e antes do merge? |
| 2. Permissões | Cada job tem só o que usa? |
| 3. Versões | As actions estão fixadas por SHA? Qual imagem e qual versão da linguagem? |
| 4. Limite de tempo | Todo job tem um? |
| 5. Resultado | Se o trabalho falha, fica vermelho? Uma pessoa consegue achar a causa? |

A última pergunta é a mais valiosa. Um workflow vermelho recebe atenção; um workflow verde pelo motivo errado pode ficar assim por anos.

Um comentário útil tem três partes: o lugar, o efeito e uma proposta. Separe o que precisa mudar antes do merge do que é só uma sugestão.

## Exemplos

Uma pessoa da equipe envia este fragmento, em um workflow cujo único job executa os testes:

```yaml
# Bad example: the job only runs the tests.
permissions:
  contents: write
```

Compare dois comentários sobre ele:

- Fraco: "As permissões estão erradas."
- Útil: "Em `permissions`, `contents: write` deixa este job mudar o código do repositório. O job só executa testes, então uma action com problema poderia enviar um commit sem nenhum benefício para nós. Use `contents: read`, por favor. Isso deveria mudar antes do merge."

## Resultados esperados

Quem escreve o comentário útil recebe uma mudança pequena e deixa um motivo que serve também para o próximo arquivo:

```yaml
permissions:
  contents: read
```

Este exemplo foi lido, não executado. Uma execução não mostraria a diferença: com `write`, os testes também ficam verdes. Por isso as permissões são lidas por uma pessoa.

## Erros comuns

Comentar dez detalhes sobre nomes e não ver um `write-all`: comece pelo evento e pelas permissões. Aprovar porque os checks estão verdes: aqui o check é justamente o que está em revisão. Confiar no comentário ao lado de um SHA: ele é só texto, então compare com o `git ls-remote`.

## Segurança

Um pull request que muda um workflow pede mais cuidado que um que muda uma página de texto, porque o arquivo novo pode rodar antes que alguém o aprove. Leia a mudança antes de permitir uma execução de uma pessoa que você não conhece.

## Atividade guiada

Revise `practice/m01/reviewing-a-workflow/start/checks.yml` como se ele viesse em um pull request. A equipe quer um job que teste cada pull request e cada mudança na `main`, com Python 3.12 e um resultado curto no resumo.

1. Sem o verificador, passe pelas cinco linhas da tabela e escreva o que encontrar.
2. Escreva um comentário útil para os três achados que você considera mais graves.
3. Agora pergunte ao verificador. Quais linhas dele você não tinha visto?

```bash
python practice/check.py m01/reviewing-a-workflow
```

```text
Checking practice/m01/reviewing-a-workflow/start/checks.yml
problem: missing trigger: pull_request
problem: permission not needed: write-all
problem: job test: no timeout-minutes
problem: job test, step 1: action without a full commit SHA: actions/checkout@main
problem: job report: no timeout-minutes
problem: on.push.branches: expected ["main"], found (nothing)
problem: jobs.test.runs-on: expected ubuntu-latest, found ubuntu-22.04
problem: jobs.test.steps.1.with.python-version: expected 3.12, found 3.x
problem: jobs.test.steps.2.shell: expected bash, found (nothing)
problem: jobs.test.steps.3.run: expected tail -n 3 result.txt >> "$GITHUB_STEP_SUMMARY", found (nothing)
Result: 10 problem(s).
```

4. O arquivo tem mais um erro, que o verificador não vê. Ache esse erro.
5. Conserte tudo.

Compare com a [resposta](../answers/README.pt-BR.md#revisar-um-workflow).

## Resumo

Leia em uma ordem fixa: evento, permissões, versões, limite de tempo e resultado. Diga onde, o que acontece e o que fazer no lugar. Ferramentas ajudam, mas um resultado verde e um comentário no arquivo não provam nada sozinhos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Resumos e anotações](../summaries-and-annotations/README.pt-BR.md)
