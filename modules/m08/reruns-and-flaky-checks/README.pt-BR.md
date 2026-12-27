# Novas execuções e checks instáveis

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Decidir quando executar de novo e tratar um check instável sem escondê-lo

## Pré-requisitos

[Funciona localmente, falha no CI](../works-locally-fails-in-ci/README.pt-BR.md). As causas de um teste instável e como consertá-lo estão no [guia de Testes](https://github.com/RamonRDR/software-testing-study-guide/blob/v1.0.0/modules/m07/flaky-tests/README.md).

## Conceitos

O GitHub deixa você executar de novo todos os jobs, um job ou só os que falharam. As [regras](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs), em dezembro de 2026:

- **O que fica:** o commit, a branch ou tag, o número da execução e as permissões de quem iniciou a primeira.
- **O que muda:** a máquina é nova, e o número da tentativa aumenta. As tentativas antigas continuam na página.
- **Só os que falharam:** os jobs que dependem deles também rodam. Os outros mantêm os outputs.
- **Limites:** 30 dias depois da primeira execução, e 50 vezes.

Então executar de novo é um experimento: mesmo commit, outra máquina e outro momento. Antes de apertar o botão, escreva o que espera:

| O log diz | Executar de novo? |
|---|---|
| Um download falhou, um serviço externo estava fora do ar | Sim, uma vez. Se repetir, não é azar |
| Um teste comparou dois valores e eles são diferentes | Não. Primeiro leia quais valores |
| Verde na segunda tentativa, com o mesmo commit | Prova que o check é instável, não que o código está certo |

## Exemplos

O Python guarda um conjunto (`set`) de textos em uma ordem que pode mudar cada vez que o programa inicia. Em `stockline-practice`, em uma branch nova, salve este mau exemplo como `tests/test_order.py`:

```python
# Bad example: a set has no fixed order.
import unittest


class OrderTests(unittest.TestCase):
    def test_first_code(self):
        codes = {"BOLT-M8", "NUT-M8"}
        self.assertEqual(list(codes)[0], "BOLT-M8")
```

Um resultado não diz nada sobre um teste instável. Execute dez vezes e olhe os códigos de saída:

```bash
python -c "import subprocess, sys; print([subprocess.run([sys.executable, '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_order.py'], capture_output=True).returncode for _ in range(10)])"
```

## Resultados esperados

Duas medições em uma máquina Linux. As suas serão diferentes:

```text
[0, 1, 1, 0, 1, 0, 0, 0, 1, 0]
[1, 1, 0, 0, 0, 1, 1, 0, 1, 0]
```

Cerca de metade falha, sem nenhuma mudança no código. A variável `PYTHONHASHSEED` escolhe a ordem. Com o valor 7, as dez falharam. No Bash, coloque `PYTHONHASHSEED=7` antes do comando; no PowerShell, execute antes `$env:PYTHONHASHSEED = "7"`. Agora a falha se repete quando você quer, e dá para consertar: `sorted(codes)[0]` sempre dá o mesmo primeiro código.

## Erros comuns

Apertar o botão até ficar verde e juntar a mudança: a próxima pessoa recebe o mesmo problema. Executar de novo para testar uma correção: a tentativa usa o commit antigo. Executar de novo todos os jobs quando um falhou: repete trabalho que já tem resultado.

## Segurança

Um check instável que todos aprenderam a ignorar também esconde uma falha real, e até um ataque, entre as outras. Se não dá para consertar hoje, abra uma issue com o log, uma pessoa responsável e uma data. Se precisar tirá-lo dos checks obrigatórios, faça isso em um pull request que diga qual proteção se perdeu.

## Atividade guiada

Para "resolver" o teste instável, alguém escreveu `practice/m08/reruns-and-flaky-checks/start/tests.yml`, que tenta até três vezes. Na pasta do guia:

```bash
python practice/check.py m08/reruns-and-flaky-checks
```

```text
Checking practice/m08/reruns-and-flaky-checks/start/tests.yml
problem: missing command: python -W error -m unittest discover -s tests
problem: jobs.test.steps.2.if: expected github.run_attempt > 1, found (nothing)
problem: jobs.test.steps.3.env.PYTHONHASHSEED: expected ${{ github.run_number }}, found (nothing)
Result: 3 problem(s).
```

1. Um teste falha na metade das vezes. Com que frequência este arquivo termina vermelho? O que uma pessoa vê quando a primeira tentativa falha e a segunda passa?
2. `github.run_number` é novo em cada execução e continua igual quando você executa de novo. `github.run_attempt` aumenta a cada nova tentativa. Por que a ordem usa o primeiro e não o segundo?
3. Conserte o arquivo: uma tentativa, a ordem escolhida pelo número da execução e mostrada no log, e uma etapa antes dos testes, só a partir da segunda tentativa, que escreve um aviso.

Compare com a [resposta](../answers/README.pt-BR.md#novas-execuções-e-checks-instáveis) e apague a branch.

## Resumo

Execute de novo quando o log aponta para algo de fora, uma vez, e escreva o que espera. Dois resultados para um commit são uma descoberta: meça, fixe o que muda entre as tentativas e dê uma pessoa responsável ao conserto.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Funciona localmente, falha no CI](../works-locally-fails-in-ci/README.pt-BR.md) · [Próxima: Actions compostas](../composite-actions/README.pt-BR.md)
