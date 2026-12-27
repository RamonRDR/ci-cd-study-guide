# Eventos e filtros

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escolher os eventos, branches e caminhos que iniciam um workflow e explicar uma execução que não começou

## Pré-requisitos

[Anatomia de um workflow](../anatomy-of-a-workflow/README.pt-BR.md).

## Conceitos

"Fiz o push e nada aconteceu" é um dos problemas mais comuns, e ele não mostra mensagem de erro. Para resolver, siga o caminho que o GitHub segue. Algo acontece no repositório, o GitHub [procura arquivos de workflow](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows) no commit daquele evento, e cada arquivo decide pela chave `on`.

- **O arquivo precisa estar naquele commit.** Um workflow que só existe na `main` não roda para um push em uma branch antiga que não o tem.
- **`branches`** filtra pelo nome. Em `push`, é a branch que recebeu o commit. Em `pull_request`, é a branch que vai receber a mudança.
- **`paths`** pede pelo menos um arquivo alterado que combine. O padrão começa na raiz do repositório: `*` para em uma `/`, e `**` atravessa pastas.
- **`types`** escolhe a atividade de um pull request. Sem ela, o workflow roda quando o pull request é [aberto, reaberto ou recebe commits](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) (`synchronize`).

Se um evento tem `branches` e `paths`, os dois precisam combinar. Mais duas coisas impedem uma execução: uma mensagem de commit com [`[skip ci]`](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/skip-workflow-runs) e um pull request com conflito de merge.

## Exemplos

Esta é só a parte `on` de um workflow:

```yaml
on:
  push:
    branches: [main, "release/**"]
  pull_request:
    paths: ["app/**", "*.md"]
```

## Resultados esperados

Os resultados vêm da leitura das [regras do GitHub](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) em dezembro de 2026, não de uma execução:

| O que aconteceu | Roda? | Por quê |
|---|---|---|
| Push em `release/1.0` | Sim | O nome combina com `release/**` |
| Push em `fix-limit`, sem pull request | Não | Nenhum padrão tem esse nome |
| Pull request que muda `app/stock.py` | Sim | Um arquivo alterado basta |
| Pull request que muda só `docs/notes.md` | Não | `*.md` vale só para a pasta raiz |
| Pull request que muda só `tests/test_stock.py` | Não | Os testes foram esquecidos em `paths` |

## Erros comuns

Deixar o padrão `*.md` sem aspas: em YAML, um valor não pode começar com `*`. Esquecer o próprio arquivo de workflow em `paths`: você muda o pipeline e nada testa a mudança. Usar `paths` em um check obrigatório antes do merge: uma execução que nunca começa deixa o check pendente, e um módulo mais adiante resolve isso.

## Segurança

Um filtro economiza tempo, mas não é uma proteção. Quem pode escrever uma mensagem de commit pode escrever `[skip ci]`. Não leia "nenhum check vermelho" como "a mudança foi testada": procure a execução.

## Atividade guiada

Uma equipe usa o workflow em `practice/m01/events-and-filters/start/tests.yml`, em um repositório cuja branch principal é `main`. Três pessoas reclamam:

1. "Juntei uma mudança à main, e nenhuma execução apareceu."
2. "Mesmo depois de corrigir isso, uma mudança nos testes ou neste workflow não o iniciaria."
3. "Meu pull request estava verde. Enviei mais um commit, e ele nunca foi testado."

Para cada reclamação, ache a linha que a explica. Depois pergunte ao verificador, na pasta do guia:

```bash
python practice/check.py m01/events-and-filters
```

```text
Checking practice/m01/events-and-filters/start/tests.yml
problem: on.push.branches: expected ["main"], found ["master"]
problem: on.push.paths: expected ["app/**", "tests/**", ".github/workflows/tests.yml"], found ["app/**"]
problem: on.pull_request.types: expected (nothing), found ["opened"]
Result: 3 problem(s).
```

Conserte o arquivo. Depois diga por que o actionlint, do módulo anterior, não acha nada de errado no arquivo inicial. Compare com a [resposta](../answers/README.pt-BR.md#eventos-e-filtros).

## Resumo

Uma execução começa quando o arquivo está no commit, o evento está na lista e todos os filtros desse evento combinam. Quando nada começa, confira esses três pontos nessa ordem, depois a mensagem do commit e um conflito de merge.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Anatomia de um workflow](../anatomy-of-a-workflow/README.pt-BR.md) · [Próxima: Jobs e runners](../jobs-and-runners/README.pt-BR.md)
