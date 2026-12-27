# Actions compostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Transformar steps repetidos em uma action local com entradas e outputs claros

## Pré-requisitos

[Novas execuções e checks instáveis](../reruns-and-flaky-checks/README.pt-BR.md) e [Usar actions](../../m01/using-actions/README.pt-BR.md) para as partes de um `action.yml`.

## Conceitos

Em `tests.yml`, os jobs `lint` e `postgres` preparam o Python e os pacotes com as mesmas linhas. Só muda o nome da lista. Quando você atualiza o Python em um e esquece o outro, os dois jobs testam coisas diferentes. Uma action composta dá um nome a um grupo de etapas, e os jobs a usam como uma só etapa.

Ela é uma pasta com um arquivo `action.yml`. As [regras](https://docs.github.com/en/actions/reference/workflows-and-actions/metadata-syntax) que surpreendem:

- **`shell`** é obrigatório em cada `run`. O `defaults` do workflow não chega aqui.
- **`required: true`** não para nada. Sem a entrada, o GitHub passa um texto vazio, então a action precisa conferir.
- **Os outputs** precisam de um `value` que aponta para o output de uma das etapas dela.
- **Permissões, segredos e limite de tempo** são do job. Uma action não consegue ler `secrets`; o job passa o valor como entrada.

Com `uses: ./` e um caminho, o runner lê a pasta do job, então o checkout vem primeiro. Em dezembro de 2026, o GitHub também tem a forma `$/`, que pega a action do commit da execução e [não precisa de checkout](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions). O GitHub recomenda essa forma. Este guia usa `./` porque o actionlint 1.7.12 e o act 0.2.99 recusam a nova.

## Exemplos

Em uma branch nova, crie `.github/actions/python-packages/action.yml`:

```yaml
name: Python packages
description: Install Python 3.12 and the exact packages of one list
inputs:
  requirements:
    description: Path of the list, for example requirements/dev.txt
    required: true
outputs:
  python-version:
    description: The version that was installed
    value: ${{ steps.python.outputs.python-version }}
runs:
  using: composite
  steps:
    - name: The list must exist
      shell: bash
      env:
        REQUIREMENTS: ${{ inputs.requirements }}
      run: |
        if [ ! -f "$REQUIREMENTS" ]; then
          echo "::error::The input requirements is not a file: '$REQUIREMENTS'"
          exit 1
        fi
    - name: Install Python
      id: python
      uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
      with:
        python-version: "3.12"
        cache: pip
        cache-dependency-path: ${{ inputs.requirements }}
    - name: Install the exact packages
      shell: bash
      env:
        REQUIREMENTS: ${{ inputs.requirements }}
      run: python -m pip install --require-hashes -r "$REQUIREMENTS"
```

No job `lint` de `tests.yml`, depois do checkout, estas etapas substituem o `setup-python` e a instalação:

```yaml
      - uses: ./.github/actions/python-packages
        id: packages
        with:
          requirements: requirements/dev.txt
      - name: Show the version
        env:
          VERSION: ${{ steps.packages.outputs.python-version }}
        run: echo "Python $VERSION"
```

No `postgres`, basta a primeira etapa, com `requirements/postgres.txt`.

## Resultados esperados

O workflow foi executado com act, resumido:

```text
[Tests/lint    ]   | Successfully installed coverage-7.18.0 ruff-0.17.7
[Tests/lint    ]   ✅  Success - Main ./.github/actions/python-packages
[Tests/lint    ]   | Python 3.12.3
[Tests/postgres]   | Successfully installed psycopg-3.3.10 psycopg-binary-3.3.10 typing-extensions-4.16.0
[Tests/postgres]   | Ran 5 tests in 0.869s
[Tests/result  ] 🏁  Job succeeded
```

Depois escrevemos `requirement`, sem o `s` final, no job. O actionlint encontra isso em uma action local, e o act mostrou a mensagem da nossa primeira etapa:

```text
::error::The input requirements is not a file: ''
```

## Erros comuns

"Did you forget to run actions/checkout before running your local action?": a etapa vem antes do checkout. Colocar o checkout dentro da action: com `./`, a action só existe depois dele. Fazer uma action de um só comando: mais um arquivo para abrir, e nada se economiza.

## Segurança

Uma entrada é texto de fora. Dentro da action, `${{ inputs.requirements }}` escrito em um `run` vira parte do script, como você viu com o título de um pull request. Passe por `env`. As actions dentro da sua action também precisam do SHA completo.

## Atividade guiada

`practice/m08/composite-actions/start/action.yml` monta o pacote do Stockline e deveria dar o checksum dele ao job. O arquivo é vulnerável de propósito: não copie para um repositório antes de consertar. Na pasta do guia:

```bash
python practice/check.py m08/composite-actions
```

```text
Checking practice/m08/composite-actions/start/action.yml
problem: action, step 1: action without a full commit SHA: actions/setup-python@v7
problem: action, step 2: a run of an action needs a shell
problem: action, step 3: text from outside inside the command: inputs.python-version
problem: inputs.python-version.default: expected 3.12, found (nothing)
problem: outputs.checksum.value: expected ${{ steps.build.outputs.checksum }}, found (nothing)
problem: runs.steps.2.env.ASKED: expected ${{ inputs.python-version }}, found (nothing)
Result: 6 problem(s).
```

1. Um job usa esta action sem `with`, e os dois primeiros problemas já foram consertados. Qual Python monta o pacote? A etapa fica vermelha?
2. A etapa `build` escreve o checksum. O que o job recebe, e por quê?
3. Onde você escreveria `permissions` para esta action?

Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#actions-compostas).

## Resumo

Uma action composta agrupa etapas de um job atrás de um nome. Confira as entradas, passe-as por `env`, escreva um `shell` em cada `run` e dê um `value` a cada output. O job continua dono da máquina, das permissões e do limite de tempo.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Novas execuções e checks instáveis](../reruns-and-flaky-checks/README.pt-BR.md) · [Próxima: Workflows reutilizáveis](../reusable-workflows/README.pt-BR.md)
