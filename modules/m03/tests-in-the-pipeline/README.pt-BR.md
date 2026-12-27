# Testes no pipeline

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar o mesmo comando de testes localmente e no pipeline e ler um resultado sem ambiguidade

## Pré-requisitos

[Funções de status e limpeza](../../m02/status-functions-and-cleanup/README.pt-BR.md), e o repositório de prática com o workflow `tests.yml`.

## Conceitos

O pipeline lê só o código de saída do comando de testes. Então a primeira pergunta não é "está verde?", e sim "o que verde significa para este comando?". Com `unittest` e Python 3.12, os casos são estes:

| O que aconteceu | Última linha | Código de saída |
|---|---|---|
| Todos os testes passaram | `OK` | 0 |
| Um teste falhou | `FAILED (failures=1)` | 1 |
| Nenhum teste foi encontrado | `NO TESTS RAN` | 5 |
| Os 9 testes foram pulados | `OK (skipped=9)` | 0 |

O terceiro caso depende da versão: o Python 3.11 diz `OK` e devolve 0 quando não encontra nada. O quarto fica verde em qualquer versão. Por isso você lê duas coisas: a cor e a quantidade de testes que rodaram.

Avisos são outro caso silencioso. Uma chamada que um Python futuro vai remover ainda funciona hoje e só mostra uma linha que ninguém lê. A opção `-W error` transforma o aviso em erro, e assim você corrige antes da atualização.

## Exemplos

Este módulo usa o projeto Stockline inteiro, na versão 0.2.0: agora também os testes com PostgreSQL, as listas de pacotes e a configuração do Ruff. Copie tudo por cima do seu, na pasta que contém os dois repositórios. No Bash:

```bash
cp -R ci-cd-study-guide/stockline/. stockline-practice
```

No PowerShell:

```powershell
Copy-Item -Recurse -Force ci-cd-study-guide/stockline/* stockline-practice
```

Em `stockline-practice`, mude a última etapa do job `test`, em `.github/workflows/tests.yml`:

```yaml
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
```

Execute a mesma linha primeiro na sua máquina. Depois faça o commit de tudo em uma branch nova, faça o push e abra um pull request.

## Resultados esperados

O comando dá as mesmas linhas em uma máquina Linux e no job, executado aqui com o act, um programa que imita o GitHub Actions. Só o tempo muda:

```text
Ran 9 tests in 1.071s

OK
```

Leia como "nove testes rodaram, e nenhum falhou". Se amanhã aparecer oito e ninguém tirou um teste, o verde está errado.

## Erros comuns

Usar um comando na sua máquina e outro no workflow: quando os resultados são diferentes, você não sabe em qual acreditar. Escrever só `python -m unittest`: na raiz do Stockline ele não encontra nada. Juntar vários comandos de teste em uma etapa: o log mistura tudo, e fica mais difícil ver qual falhou.

## Segurança

Os testes executam código da branch, com o acesso do job. Mantenha `contents: read` e nunca use dados reais em um teste: os valores aparecem em um log público quando ele falha.

## Atividade guiada

Em `stockline-practice`, antes de executar cada comando, escreva quantos testes vão rodar e o código de saída. Depois confira com `echo $?` no Bash ou `$LASTEXITCODE` no PowerShell:

```bash
python -m unittest discover -s tests -p "*_test.py"
python -m unittest discover -s tests -k simultaneous
python -m unittest discover -s tests_postgres
python -m unittest
```

Qual deles é o mais perigoso em um pipeline, e por quê? Compare com a [resposta](../answers/README.pt-BR.md#testes-no-pipeline).

## Resumo

Use o mesmo comando nos dois lugares, transforme avisos em erros e leia a quantidade de testes junto com a cor. Uma execução verde com menos testes não é um sucesso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Lint e formatação](../linting-and-formatting/README.pt-BR.md)
