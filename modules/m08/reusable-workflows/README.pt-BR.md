# Workflows reutilizáveis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reutilizar um job inteiro e limitar os segredos e as permissões que ele recebe

## Pré-requisitos

[Actions compostas](../composite-actions/README.pt-BR.md). O segredo inventado `WAREHOUSE_KEY` vem de [Segredos](../../m04/secrets/README.pt-BR.md).

## Conceitos

Uma action composta agrupa etapas dentro de um job. Às vezes o job inteiro se repete: a máquina, o limite de tempo, as permissões e as etapas. Um workflow reutilizável é um arquivo normal em `.github/workflows` com o evento `workflow_call`. Outro workflow o chama no lugar de um job.

| | Action composta | Workflow reutilizável |
|---|---|---|
| Fica no lugar de | Uma etapa | Um job |
| Escolhe a máquina | Não, usa a do job | Sim, e pode ter vários jobs |
| Log | Uma etapa | Cada job e etapa |
| Segredos | Só como entrada | Declarados e passados pelo nome |

O arquivo chamado recebe só o que atravessa a fronteira:

- **Os valores** vão por `with`. O `env` de quem chama não chega.
- **Os segredos** vão um a um, por `secrets`. `secrets: inherit` dá todos.
- **As permissões** só podem ficar iguais ou diminuir. O arquivo chamado nunca tem mais do que quem chama deu.
- **Os outputs** voltam por `needs`, como em um job normal.

Em dezembro de 2026, os [limites](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations) são dez níveis de chamadas e 50 arquivos diferentes em uma execução.

## Exemplos

Em uma branch nova, crie `.github/workflows/stockline-tests.yml`:

```yaml
name: Stockline tests
on:
  workflow_call:
    inputs:
      python-version:
        description: Python that runs the tests
        type: string
        default: "3.12"
    outputs:
      python-version:
        description: Exact version that was used
        value: ${{ jobs.unit.outputs.python-version }}

permissions:
  contents: read

jobs:
  unit:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      python-version: ${{ steps.python.outputs.python-version }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        id: python
        with:
          python-version: ${{ inputs.python-version }}
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
```

Em `tests.yml`, isto substitui o job `test` inteiro:

```yaml
  test:
    uses: ./.github/workflows/stockline-tests.yml
    with:
      python-version: "3.12"
```

E um segundo arquivo, `.github/workflows/next-python.yml`, usa o mesmo job para olhar o futuro toda segunda-feira:

```yaml
name: Next Python
on:
  workflow_dispatch:
  schedule:
    - cron: "23 6 * * 1"

permissions:
  contents: read

jobs:
  test:
    strategy:
      fail-fast: false
      matrix:
        python: ["3.13", "3.14"]
    uses: ./.github/workflows/stockline-tests.yml
    with:
      python-version: ${{ matrix.python }}
```

## Resultados esperados

Os dois workflows que chamam foram executados com act, o segundo com 3.12 na matriz, porque a nossa imagem só tem essa versão:

```text
[test/Stockline tests/unit]   | Ran 9 tests in 1.120s
[test/Stockline tests/unit] 🏁  Job succeeded
[Tests/result  ] 🏁  Job succeeded
```

No GitHub, o nome do check vira `test / unit`. O ruleset não é afetado, porque ele exige `result`, e `needs.test.result` continua funcionando. Se ele exigisse `test`, cada pull request agora esperaria para sempre.

## Erros comuns

Escrever `runs-on`, `steps` ou `timeout-minutes` no job que chama: eles são do arquivo chamado. Colocar o arquivo em uma subpasta de `workflows`: o GitHub não procura lá. Tornar tudo reutilizável: com um só chamador, dois arquivos são apenas mais difíceis de ler do que um.

## Segurança

Um workflow de outro repositório é código de outras pessoas com o seu token e os segredos que você passa. Chame-o pelo SHA completo, nunca por `@main`. Para um arquivo do mesmo repositório, `./` sempre pega o do mesmo commit, então um pull request testa a própria mudança.

## Atividade guiada

A equipe tem um workflow reutilizável, `warehouse-check.yml`, que pede dados a um armazém fictício. Ele começa assim:

```yaml
on:
  workflow_call:
    inputs:
      python-version:
        type: string
        required: true
    secrets:
      WAREHOUSE_KEY:
        required: true
    outputs:
      python-version:
        value: ${{ jobs.check.outputs.python-version }}
```

Ana escreveu o arquivo que chama, `practice/m08/reusable-workflows/start/warehouse.yml`. Na pasta do guia:

```bash
python practice/check.py m08/reusable-workflows
```

```text
Checking practice/m08/reusable-workflows/start/warehouse.yml
problem: permission not needed: contents: write
problem: job warehouse: this key does not work together with uses: timeout-minutes
problem: job warehouse: reusable workflow without a full commit SHA: ana/stockline-practice/.github/workflows/warehouse-check.yml@main
problem: job warehouse: secrets: inherit gives every secret
problem: jobs.warehouse.uses: expected ./.github/workflows/warehouse-check.yml, found ana/stockline-practice/.github/workflows/warehouse-check.yml@main
problem: jobs.warehouse.with: expected {"python-version": "3.12"}, found (nothing)
problem: jobs.warehouse.secrets: expected {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}, found inherit
problem: jobs.report.steps.0.env.VERSION: expected ${{ needs.warehouse.outputs.python-version }}, found (nothing)
Result: 8 problem(s).
```

1. O repositório também tem o segredo `OTHER_KEY`. O arquivo chamado consegue lê-lo, embora não o declare?
2. Pedem que você mude `warehouse-check.yml` em uma branch e inicie este arquivo a partir dela. Qual versão roda?
3. `PYTHON_VERSION: "3.12"` está no `env` de quem chama. O que o resumo diz se o arquivo chamado usou outra versão?

Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#workflows-reutilizáveis).

## Resumo

Use uma action composta para etapas repetidas e um workflow reutilizável para um job repetido. Passe valores por `with` e cada segredo pelo nome, dê poucas permissões e pegue o arquivo do mesmo commit ou de um SHA completo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Actions compostas](../composite-actions/README.pt-BR.md) · [Próxima: Uso e custo](../usage-and-cost/README.pt-BR.md)
