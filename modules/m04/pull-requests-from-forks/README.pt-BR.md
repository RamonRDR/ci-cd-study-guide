# Pull requests de forks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Testar uma contribuição de um fork sem dar a ela segredos nem um token de escrita

## Pré-requisitos

[Injeção de script](../script-injection/README.pt-BR.md).

## Conceitos

Um fork é uma cópia do seu repositório na conta de outra pessoa. Ela muda a cópia e propõe a mudança por um pull request. Você quer testar antes de ler cada linha, e os testes executam o código de uma pessoa desconhecida.

`pull_request` foi feito para isso. Quando a mudança vem de um fork, o GitHub dá um token que só lê e [não entrega os segredos](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request). Outros dois eventos são diferentes, porque trabalham para o repositório, e não para a mudança:

| Evento | Arquivo de workflow usado | Segredos e token de escrita, vindo de um fork |
|---|---|---|
| `pull_request` | O da mudança proposta | Não |
| `pull_request_target` | O da branch padrão | Possível |
| `workflow_run`, depois de outro workflow | O da branch padrão | Possível |

Os dois últimos existem para colocar uma etiqueta ou comentar em uma contribuição. Eles só são seguros enquanto não executam o código dela. Se um workflow assim baixa o pull request e roda os testes dele, o código de uma pessoa desconhecida roda com os seus segredos.

## Exemplos

Este é um exemplo ruim, em dois fragmentos de um arquivo. O evento é confiável, e o checkout pede o código do pull request:

```yaml
# Bad example: a trusted event with the code of a stranger.
on:
  pull_request_target:
```

```yaml
      # Bad example, same file: this downloads the proposed change.
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
          ref: ${{ github.event.pull_request.head.sha }}
```

A correção é mais curta. O seu `tests.yml` já tem isto:

```yaml
on:
  pull_request:

permissions:
  contents: read
```

```yaml
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
```

## Resultados esperados

O GitHub fechou várias dessas portas por padrão, conforme as páginas dele lidas em dezembro de 2026:

- [8 de dezembro de 2025](https://github.blog/changelog/2025-11-07-actions-pull_request_target-and-environment-branch-protections-changes/): `pull_request_target` sempre usa o workflow da branch padrão. Um arquivo antigo e vulnerável, esquecido em outra branch, não roda mais.
- [18 de junho de 2026](https://github.blog/changelog/2026-06-18-safer-pull_request_target-defaults-for-github-actions-checkout): o `actions/checkout` versão 7 recusa o código de um fork nesses dois eventos. Um comando `git` dentro de `run` ainda consegue baixar.
- [2 de dezembro de 2026](https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2): em repositórios públicos, `pull_request_target` é bloqueado, a menos que uma política do repositório ou da organização permita.

Esta aula foi lida na documentação, não executada: o act não imita forks, o token deles nem esses bloqueios.

## Erros comuns

Trocar para `pull_request_target` porque o segredo chega vazio em um fork: ele está vazio para proteger você. Ligar `allow-unsafe-pr-checkout` para deixar verde um checkout vermelho: o nome da opção é o aviso. Confiar em um arquivo que a execução não confiável salvou como artefato: um `workflow_run` que executa esse arquivo tem o mesmo problema.

## Segurança

Por padrão, um repositório público pede a sua aprovação antes de executar os workflows de quem [contribui pela primeira vez](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks). Antes de apertar o botão, leia o diff, começando por `.github/workflows` e pelos testes. Essa aprovação [não vale](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository) para `pull_request_target`, que roda sem perguntar quando está permitido.

## Atividade guiada

Alguém escreveu `practice/m04/pull-requests-from-forks/start/tests.yml` para que os testes de um fork pudessem usar uma chave. O arquivo é um exemplo ruim: leia, e não copie para um repositório. Na pasta do guia:

```bash
python practice/check.py m04/pull-requests-from-forks
```

```text
Checking practice/m04/pull-requests-from-forks/start/tests.yml
problem: missing trigger: pull_request
problem: permission not needed: contents: write
problem: pull_request_target downloads the code of a pull request: job test, step 1
problem: on.pull_request_target: expected (nothing), found {"types": ["opened", "synchronize"]}
problem: jobs.test.steps.0.with: expected {"persist-credentials": "false"}, found {"persist-credentials": "false", "ref": "${{ github.event.pull_request.head.sha }}", "allow-unsafe-pr-checkout": "true"}
problem: jobs.test.steps.2.env: expected (nothing), found {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}
Result: 6 problem(s).
```

1. Quais três coisas juntas tornam este arquivo perigoso? O que muda se você tirar só uma delas?
2. No seu repositório público, este workflow rodaria hoje? Isso é motivo para deixá-lo lá?
3. Conserte. Se um teste precisa mesmo da chave, quando ele pode rodar?

Compare com a [resposta](../answers/README.pt-BR.md#pull-requests-de-forks).

## Resumo

Teste contribuições com `pull_request`, um token que só lê e nenhum segredo. Nunca junte um evento confiável com o código do pull request. Os novos bloqueios do GitHub ajudam, mas cumprir a regra é com você.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Injeção de script](../script-injection/README.pt-BR.md) · [Próxima: Fixar actions](../pinning-actions/README.pt-BR.md)
