# Outputs de steps e jobs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Passar um valor pequeno de um step para outro e de um job para outro

## Pré-requisitos

[Expressões e condições](../expressions-and-conditions/README.pt-BR.md).

## Conceitos

Cada etapa começa um shell novo, e cada job começa em uma máquina nova. Um valor calculado em um deles se perde no fim, a não ser que você o entregue. Um output é um texto pequeno com nome que uma etapa ou um job entrega a quem vem depois.

Um valor vai de um job a outro em quatro movimentos. Se um falta, quem lê recebe um texto vazio:

1. A etapa tem um `id` e escreve uma linha `name=value` no fim do arquivo cujo caminho está em `GITHUB_OUTPUT`.
2. O job publica o valor na chave `outputs` dele, lendo `steps.ID.outputs.NAME`.
3. O outro job declara `needs`, então espera e consegue ver o primeiro.
4. Ele lê `needs.JOB.outputs.NAME`.

Entre duas etapas do mesmo job, bastam o movimento 1 e `steps.ID.outputs.NAME`. Em dezembro de 2026, os outputs de um job podem ter [até 1 MB](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idoutputs). Na prática, use-os para um nome, um número ou um sim e não. Arquivos viajam como artefatos, que você verá no fim deste módulo.

## Exemplos

O primeiro job monta um nome a partir do commit, e o segundo usa esse nome:

```yaml
name: Label
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  label:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      name: ${{ steps.make.outputs.name }}
    steps:
      - name: Make the name
        id: make
        run: echo "name=stockline-${GITHUB_SHA::7}" >> "$GITHUB_OUTPUT"
      - name: Read it in the same job
        env:
          NAME: ${{ steps.make.outputs.name }}
        run: echo "same job, $NAME"

  use:
    needs: label
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Read it in another job
        env:
          NAME: ${{ needs.label.outputs.name }}
        run: echo "other job, $NAME"
```

`${GITHUB_SHA::7}` é a forma do Bash para os sete primeiros caracteres do commit. Em uma etapa com PowerShell, a linha que escreve um output fica assim:

```powershell
"name=stockline-$($env:GITHUB_SHA.Substring(0, 7))" >> $env:GITHUB_OUTPUT
```

## Resultados esperados

Com o act, os dois jobs mostram o mesmo nome. Os caracteres do fim dependem do seu commit:

```text
same job, stockline-92c5a33
other job, stockline-92c5a33
```

A linha do PowerShell foi executada à parte, com o PowerShell 7 no Linux, e escreveu o mesmo texto.

## Erros comuns

Imprimir o valor e esperar que ele viaje: `echo` sem `>> "$GITHUB_OUTPUT"` só escreve no log. Escrever com um só `>`: isso apaga o que a etapa já tinha escrito. Ler `steps` de outro job: um job só vê as próprias etapas. Copiar `::set-output` de um tutorial antigo: o GitHub marcou esse comando como obsoleto em 2022.

## Segurança

Nunca use um output para levar uma senha. O GitHub descarta um output de job que parece conter um segredo, com o aviso "Skip output", mas só reconhece os segredos que conhece. O outro job deve receber o segredo por conta própria.

## Atividade guiada

`practice/m02/step-and-job-outputs/start/count.yml` deveria contar os testes do Stockline em um job e mostrar o número em outro. Três dos quatro movimentos estão quebrados. Leia o arquivo e preveja o texto que o job `report` imprime e a cor da execução. Depois:

```bash
python practice/check.py m02/step-and-job-outputs
```

```text
Checking practice/m02/step-and-job-outputs/start/count.yml
problem: missing command: echo "total=$total" >> "$GITHUB_OUTPUT"
problem: jobs.count.steps.1.id: expected tests, found (nothing)
problem: jobs.report.needs: expected count, found (nothing)
problem: jobs.report.steps.0.env.TOTAL: expected ${{ needs.count.outputs.total }}, found ${{ steps.tests.outputs.total }}
Result: 4 problem(s).
```

Diga a qual movimento cada problema pertence, conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#outputs-de-steps-e-jobs).

## Resumo

Uma etapa escreve em `GITHUB_OUTPUT` e tem um `id`, o job publica o valor, o outro job declara `needs` e lê. Mantenha os outputs pequenos e nunca secretos. Um valor vazio costuma significar que falta um dos quatro movimentos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Expressões e condições](../expressions-and-conditions/README.pt-BR.md) · [Próxima: Dependências entre jobs](../job-dependencies/README.pt-BR.md)
