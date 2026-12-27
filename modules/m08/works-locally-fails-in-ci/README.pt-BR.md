# Funciona localmente, falha no CI

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar dois ambientes até achar a diferença que explica uma falha

## Pré-requisitos

[Ler uma execução com falha](../reading-a-failed-run/README.pt-BR.md). O guia de Terminal tem [um método geral de diagnóstico](https://github.com/RamonRDR/terminal-cli-study-guide/blob/v1.1.0/modules/m04/troubleshooting/README.md), se você quiser mais prática.

## Conceitos

"Na minha máquina funciona" é verdade e é útil: o mesmo código dá dois resultados, então a causa está em algo que não é o código. O trabalho é achar qual diferença importa. Não adivinhe; compare em uma ordem que vai do barato ao caro:

| Compare | Surpresa típica |
|---|---|
| O commit e o comando | A execução testou outro commit, ou o comando tem outras opções |
| Os arquivos | Um arquivo existe só na sua máquina, porque o Git o ignora ou ninguém o adicionou |
| Os nomes | `Stock.py` e `stock.py` são o mesmo no Windows e dois arquivos no Linux |
| As versões | Outro Python, outro pacote, outra imagem |
| O ambiente | Fuso horário, uma variável que você definiu há meses, o shell |
| O que está fora | A rede, um serviço que só responde a você, a ordem dos arquivos ou dos testes |

Uma diferença é uma suspeita, não uma causa. Ela vira a causa quando você muda só ela na sua máquina e vê a mesma falha.

## Exemplos

O teste mais barato é uma cópia limpa. O `git clone` de uma pasta local traz só o que está em um commit, como o runner faz. Em `stockline-practice`, em uma branch nova, crie `tests/samples/monday.log` com esta linha:

```text
{"sku": "BOLT-M8", "change": 10}
```

Depois crie `tests/test_samples.py`:

```python
import json
import unittest
from pathlib import Path

from app.stock import check_movement

SAMPLES = Path(__file__).parent / "samples"


class SampleTests(unittest.TestCase):
    def test_monday(self):
        line = (SAMPLES / "monday.log").read_text(encoding="utf-8")
        self.assertEqual(check_movement(json.loads(line)), ("BOLT-M8", 10))
```

Faça o commit local, sem push, e execute os testes nos dois lugares:

```bash
git add tests
git commit -m "test: read a sample"
python -W error -m unittest discover -s tests
git clone . ../clean-copy
cd ../clean-copy
python -W error -m unittest discover -s tests
```

## Resultados esperados

Em uma máquina Linux, a primeira execução passa. A cópia limpa falha, e o act falhou do mesmo jeito com o job `test`:

```text
Ran 10 tests in 1.150s
OK
```

```text
FileNotFoundError: [Errno 2] No such file or directory: '.../clean-copy/tests/samples/monday.log'
Ran 10 tests in 1.058s
FAILED (errors=1)
```

O `git status` estava limpo, e essa é a armadilha. De volta ao repositório de prática, pergunte ao Git por que o arquivo não foi:

```bash
git check-ignore -v tests/samples/monday.log
```

```text
.gitignore:60:*.log	tests/samples/monday.log
```

A linha 60 do `.gitignore` deixa todo `.log` de fora. O conserto mais simples é outro nome, `monday.json`. Apague a cópia e a branch no fim.

## Erros comuns

Mudar três coisas e fazer o push para ver o que acontece: se ficar verde, você não sabe qual era a causa. Adicionar o arquivo que falta com `git add --force` sem perguntar por que era ignorado: talvez seja porque tem dados privados. Culpar o runner porque ele é "diferente": a diferença tem nome.

## Segurança

Para comparar ambientes, mostre só os valores que você escolheu. Um comando que mostra todas as variáveis, como `env`, coloca em um log público tudo o que o job recebeu.

## Atividade guiada

Uma pessoa da equipe, em Brasília, escreveu este teste. Ele passa na máquina dela e falha no pipeline:

```python
import unittest
from datetime import datetime


def day_of(moment):
    """Return the day of a movement, from its number of seconds."""
    return datetime.fromtimestamp(moment).strftime("%Y-%m-%d")


class DayTests(unittest.TestCase):
    def test_last_delivery_of_the_day(self):
        # December 26, 2026, 22:30 in Brasilia.
        self.assertEqual(day_of(1798335000), "2026-12-26")
```

Nos dois lugares, alguém executou este comando, que você também pode testar:

```bash
python -c "import platform, sys, time; print(platform.system(), platform.python_version(), sys.getfilesystemencoding(), time.tzname[0])"
```

Estas são as respostas reais, primeiro de uma máquina com o horário de Brasília e depois de um job no act, com a falha:

```text
Linux 3.13.18 utf-8 -03
Linux 3.12.3 utf-8 UTC
AssertionError: '2026-12-27' != '2026-12-26'
```

1. Quais diferenças existem, e qual delas explica a mensagem?
2. Como provar isso sem fazer um push? Salve o teste como `tests/test_day.py`. O comando que muda só uma diferença funciona no Bash em Linux ou macOS; no Windows, escreva o comando e leia a resposta.
3. Alguém propõe colocar o fuso horário de Brasília no workflow. O que continuaria errado?

Conserte a função, compare com a [resposta](../answers/README.pt-BR.md#funciona-localmente-falha-no-ci) e apague o teste.

## Resumo

Comece com uma cópia limpa do commit e depois compare versões e ambiente. Mude uma diferença por vez, na sua máquina, até ver a mesma falha. Depois conserte o código, não o lugar onde ele roda.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Ler uma execução com falha](../reading-a-failed-run/README.pt-BR.md) · [Próxima: Novas execuções e checks instáveis](../reruns-and-flaky-checks/README.pt-BR.md)
