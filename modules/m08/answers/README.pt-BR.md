# M08: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Ler uma execução com falha

1. O primeiro é o do `curl`. O do `cat` é consequência: o arquivo não existe porque o `curl` não recebeu resposta.
2. Não. O `curl` só diz que ninguém escuta na porta. Com `&`, o shell inicia o programa em segundo plano e termina logo com código 0, então a etapa fica verde mesmo que o programa pare um instante depois.
3. O que a API escreveu. Isso foi para `server.txt`, e o arquivo desaparece com a máquina. Esta etapa, depois do `curl`, mostra o texto:

```yaml
      - name: Show what the API wrote
        if: failure()
        run: cat server.txt
```

Com ela, a mesma execução teve a linha que prova a causa:

```text
[Start/api]   | sqlite3.OperationalError: unable to open database file
```

4. No Bash, `STOCKLINE_DB=data/stock.db python -m app.server`. No PowerShell, `$env:STOCKLINE_DB = "data/stock.db"` e depois `python -m app.server`; remova a variável no fim com `Remove-Item Env:STOCKLINE_DB`. Ele para com a mesma mensagem, porque o SQLite cria o arquivo, mas não a pasta `data`. A correção é `mkdir -p data` antes da API, na mesma etapa. Com ela, o act terminou verde e o resumo teve `{"version": "0.2.0"}`. Mantenha a etapa nova: a próxima falha vai precisar dela.

[Voltar para a aula](../reading-a-failed-run/README.pt-BR.md)

## Funciona localmente, falha no CI

1. A versão do Python e o fuso horário. A mensagem tem o dia seguinte, então o fuso explica: 22:30 em Brasília é 01:30 do dia 27 em UTC. O `fromtimestamp` sem fuso usa o da máquina. A versão é uma diferença real, mas não explica um dia a mais.

2. Mude só o fuso. Na máquina com Python 3.13, o primeiro comando passou e o segundo falhou com a mensagem do pipeline:

```bash
TZ=America/Sao_Paulo python -m unittest discover -s tests -p test_day.py
TZ=UTC python -m unittest discover -s tests -p test_day.py
```

A versão não mudou e o resultado mudou, então a versão é inocente.

3. O teste ficaria verde, e o programa ainda daria outro dia em qualquer servidor em UTC. O fuso é uma regra do negócio, então o lugar dele é o código:

```python
from datetime import datetime, timedelta, timezone

BRASILIA = timezone(timedelta(hours=-3))


def day_of(moment):
    """Return the day of a movement, from its number of seconds."""
    return datetime.fromtimestamp(moment, BRASILIA).strftime("%Y-%m-%d")
```

Com esta função, o teste passou com os fusos de Brasília, UTC e Tóquio. As três horas fixas bastam para este exemplo. Um programa que precisa de outras cidades ou de datas antigas usa `zoneinfo`.

[Voltar para a aula](../works-locally-fails-in-ci/README.pt-BR.md)

## Novas execuções e checks instáveis

1. Vermelho só quando as três tentativas falham: uma em cada oito vezes. Nos outros casos o job fica verde, e ninguém abre o log de um job verde. Este é real, com act:

```text
[Retry/test]   | AssertionError: 'NUT-M8' != 'BOLT-M8'
[Retry/test]   | FAILED (failures=1)
[Retry/test]   | Ran 10 tests in 1.140s
[Retry/test]   | OK
[Retry/test] 🏁  Job succeeded
```

O mesmo laço também esconde um erro do programa que aparece na metade das vezes.

2. Com o número da execução, uma nova tentativa repete a mesma ordem, então a mesma falha volta e o botão não consegue escondê-la. Outro commit recebe outra ordem, então o problema ainda tem chance de aparecer. Com `run_attempt`, toda primeira tentativa usaria a ordem 1, e uma nova tentativa mudaria justamente o que causou a falha.

3. As duas etapas que substituem o laço:

```yaml
      - name: Show that this is a repetition
        if: github.run_attempt > 1
        run: echo "::warning title=Attempt $GITHUB_RUN_ATTEMPT::The same commit failed before. Write the cause in the pull request."
      - name: Run the tests once
        env:
          PYTHONHASHSEED: ${{ github.run_number }}
        run: |
          echo "PYTHONHASHSEED=$PYTHONHASHSEED"
          python -W error -m unittest discover -s tests
```

Demos ao act a tentativa 2 e o número de execução 7. O aviso apareceu, o log mostrou `PYTHONHASHSEED=7`, e o job falhou, como na nossa máquina. O act não tem botão para executar de novo, então o que continua igual entre tentativas vem da documentação. O arquivo consertado está [aqui](../../../practice/m08/reruns-and-flaky-checks/answer/tests.yml). Ele deixa o problema visível; o conserto do teste continua sendo o `sorted`.

[Voltar para a aula](../reruns-and-flaky-checks/README.pt-BR.md)

## Actions compostas

1. O da imagem, porque a entrada chega vazia e o `setup-python` não recebe versão. Nada fica vermelho: `required: true` é só informação. Com `default: "3.12"`, um job que não diz nada recebe uma versão conhecida.
2. Um texto vazio. O output de uma etapa fica dentro da action até que `outputs.checksum.value` o leve para fora. O nome declarado sem `value` promete algo que nunca chega.
3. No job que a usa. `permissions` não é uma chave de `action.yml`, e o verificador avisa. As etapas da action usam o token do job.

Com a action consertada, um job no act recebeu `c4caab74...` como checksum. Sem o `value`, recebeu um texto vazio e continuou verde. O arquivo consertado está [aqui](../../../practice/m08/composite-actions/answer/action.yml).

[Voltar para a aula](../composite-actions/README.pt-BR.md)

## Workflows reutilizáveis

1. Sim. Escrevemos uma versão de teste de `warehouse-check.yml` que mostra só o tamanho dos dois valores e a executamos com act e segredos inventados. Primeiro com `inherit`, depois só com aquele nome:

```text
[warehouse/Warehouse check/check]   | warehouse 16 other 14
[warehouse/Warehouse check/check]   | warehouse 16 other 0
```

A [documentação](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows) diz o mesmo: um segredo herdado pode ser usado sem ser declarado.

2. A da `main`, porque quem chama pede `@main`. Sua mudança não é testada, e o resultado é sobre outro arquivo. Com `./`, os dois vêm do mesmo commit.

3. Diz 3.12, aconteça o que acontecer. A variável nunca chega ao arquivo chamado, e o job `report` repete o que alguém digitou. O output traz a versão que foi mesmo instalada; com o arquivo consertado, o act escreveu `Checked with Python 3.12.3`.

Mais dois consertos: `contents: write` seria o teto do arquivo chamado, que só lê, e o limite de tempo vai para o job dentro de `warehouse-check.yml`. O arquivo consertado está [aqui](../../../practice/m08/reusable-workflows/answer/warehouse.yml). O comentário `zizmor: ignore` dele silencia só o conselho de usar `$/`, que o actionlint ainda não aceita.

[Voltar para a aula](../reusable-workflows/README.pt-BR.md)

## Uso e custo

1. Branches: 200, porque cada commit inicia uma execução por `push` e outra por `pull_request`. `main`: 20. Agendamento: 24 por dia, 720. Total: 940.

2. Três jobs em Linux de 1 minuto e três em Windows de 2 minutos: 3 x 0,006 + 6 x 0,010 = US$ 0,078.

| Origem | Arquivo inicial | Arquivo consertado |
|---|---|---|
| Branches | 200 execuções, US$ 15,60 | até 100 execuções, US$ 7,80 |
| `main` | 20 execuções, US$ 1,56 | 20 execuções, US$ 1,56 |
| Agendamento | 720 execuções, US$ 56,16 | 4 execuções, US$ 0,31 |
| Mês | US$ 73,32 | até US$ 9,67 |

O agendamento era três quartos do custo e testava o mesmo commit várias vezes. O mês agora cabe nos US$ 12 do plano gratuito, com as mesmas seis combinações. O `concurrency` economiza mais um pouco, o que depende da rapidez com que as pessoas fazem push.

3. Cada execução guarda 12 MB. O arquivo inicial faz cerca de 31 execuções por dia e guarda por 90 dias: cerca de 34 GB. O consertado faz cerca de 4 por dia e guarda por 7 dias: cerca de 350 MB, então cabem, se nada mais usa o espaço.

Os números são inventados, e os preços são os de dezembro de 2026. No seu repositório público, a conta é zero nos dois casos, mas 720 execuções inúteis ainda escondem as úteis. O arquivo consertado está [aqui](../../../practice/m08/usage-and-cost/answer/compatibility.yml). Ele não foi executado no GitHub; os comandos dele rodaram em uma cópia do Stockline.

[Voltar para a aula](../usage-and-cost/README.pt-BR.md)

## Manter um pipeline em dia

A ordem que sugerimos é 3, 2, 1, 4:

- **3, o agendamento.** Provavelmente está desligado desde outubro, porque passaram mais de 60 dias sem atividade. Nenhuma falha aparece porque nada roda, e todos acreditam que estão protegidos. Olhe a data da última execução, ligue na aba Actions ou com `gh workflow enable` e inicie à mão.
- **2, a action.** O Node 20 já saiu. O anúncio diz que o runner usa o Node 24 para actions em JavaScript, então esta roda, se rodar, em uma versão que o autor nunca testou. Sem commit há três anos, não virá atualização. Troque por um comando ou por uma action mantida.
- **1, a imagem.** Acaba em 17 de abril de 2027. O perigo é que este job roda muito pouco: a equipe pode descobrir no dia de uma release urgente. Troque o rótulo em um pull request agora e teste as mesmas etapas sem publicar.
- **4, o Python.** Há tempo até outubro de 2028. Escreva a data e deixe uma execução semanal testar as próximas versões.

Os itens 2 e 1 podem trocar de lugar se houver uma release planejada para esta semana. O que importa é o motivo que você escreveu.

O último caso é uma interrupção planejada. O anúncio lista 23 e 30 de março e 6 e 13 de abril, das 14:00 UTC às 00:00 UTC, como períodos em que os jobs desta imagem falham, para que as pessoas percebam. A execução da madrugada foi depois do período. O verde dela significa "hoje não", e em 17 de abril o job para de vez. Ninguém precisa investigar o código: troque a imagem.

Estas datas foram lidas em dezembro de 2026. Leia o anúncio de novo antes de planejar.

[Voltar para a aula](../keeping-a-pipeline-alive/README.pt-BR.md)
