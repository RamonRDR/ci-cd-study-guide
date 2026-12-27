# Steps e shells

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escrever steps que param no primeiro erro no Ubuntu e no Windows

## Pré-requisitos

[Jobs e runners](../jobs-and-runners/README.pt-BR.md). No Windows, você também precisa do Git Bash, que vem com o Git.

## Conceitos

Cada `run` é um pequeno script entregue a um shell novo. A etapa só fica vermelha se esse shell termina com um código diferente de zero. Então a pergunta importante é: quando uma linha do meio falha, o shell para? [Depende do shell](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idstepsshell):

| Shell | Onde | Uma linha falha no meio | Uma falha antes de um pipe |
|---|---|---|---|
| Nada escrito (`bash -e`) | Padrão no Ubuntu | Para, vermelho | Perdida, continua |
| `shell: bash` | Ubuntu e Windows | Para, vermelho | Para, vermelho |
| `pwsh` | Padrão no Windows | Um programa como `python`: continua | Continua |

As duas primeiras linhas parecem iguais e não são. Quando você escreve `shell: bash`, o GitHub também liga o `pipefail`: uma cadeia de comandos unidos por `|` falha se qualquer um deles falha. Sem isso, só o último comando da cadeia conta.

No PowerShell, um erro do próprio PowerShell para a etapa. Um programa que termina com um código diferente de zero não para, e a etapa fica com o código do último programa. Duas formas de resolver: um programa em cada etapa, ou `shell: bash`.

## Exemplos

Você pode ver a diferença na sua máquina. A pasta `test` não existe, então o primeiro comando falha. Execute cada linha no Bash, na pasta `stockline`:

```bash
bash -e -c 'python -m unittest discover -s test | tee result.txt; echo "next line"'
echo $?
bash -e -o pipefail -c 'python -m unittest discover -s test | tee result.txt; echo "next line"'
echo $?
```

E esta é uma etapa para Windows, escrita sem um shell:

```yaml
# Bad example: on Windows, the failure of the first line is lost.
      - name: Tests and version
        run: |
          python -m unittest discover -s test
          python -m app.server --version
```

## Resultados esperados

As duas linhas do Bash, em uma máquina Linux, com a mensagem de erro longa reduzida:

```text
ImportError: Start directory is not importable: 'test'
next line
0
ImportError: Start directory is not importable: 'test'
1
```

A primeira ficaria verde. Para a etapa do Windows, os mesmos dois comandos rodaram no PowerShell 7 em Linux, com as linhas que o GitHub acrescenta ao script:

```text
ImportError: Start directory is not importable: 'test'
stockline 0.1.0
code 0
```

Nenhum teste rodou, a versão apareceu, e a etapa ficaria verde.

## Erros comuns

Definir uma variável em uma etapa e lê-la na seguinte: cada `run` é um shell novo. Mudar de pasta com `cd` e esperar que a próxima etapa esteja lá: use `working-directory`. Achar que `shell: bash` só repete o padrão do Ubuntu: ele também acrescenta o `pipefail`.

## Segurança

Nunca cole em `run` um texto que outra pessoa controla, como o título de um pull request: o shell leria esse texto como um comando. Um módulo mais adiante mostra a forma segura, por uma variável.

## Atividade guiada

O arquivo `practice/m01/steps-and-shells/start/shells.yml` tem um job no Ubuntu e outro no Windows. Suponha que um teste do Stockline falhe. Antes de executar qualquer coisa, escreva a cor de cada job. Depois pergunte ao verificador:

```bash
python practice/check.py m01/steps-and-shells
```

```text
Checking practice/m01/steps-and-shells/start/shells.yml
problem: defaults.run.shell: expected bash, found (nothing)
problem: jobs.windows.steps.2.shell: expected (nothing), found cmd
Result: 2 problem(s).
```

A primeira linha pede este bloco no nível do workflow, que escolhe o shell de todo `run`:

```yaml
defaults:
  run:
    shell: bash
```

As posições nas mensagens começam em 0, então `steps.2` é a terceira etapa. Conserte o arquivo e explique por que o bloco sozinho não resolve o job do Windows. Compare com a [resposta](../answers/README.pt-BR.md#steps-e-shells).

## Resumo

Uma etapa verde significa que o shell dela terminou com zero, não que toda linha funcionou. `shell: bash` para no primeiro erro e dentro de pipes, nos dois sistemas. No PowerShell, dê a cada programa a própria etapa.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Jobs e runners](../jobs-and-runners/README.pt-BR.md) · [Próxima: Usar actions](../using-actions/README.pt-BR.md)
