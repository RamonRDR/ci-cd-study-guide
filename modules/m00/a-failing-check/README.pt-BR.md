# De um check com falha à correção

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seguir um check com falha do pull request até a causa e provar a correção com uma nova execução

## Pré-requisitos

[Conferir workflows localmente](../checking-workflows-locally/README.pt-BR.md), com o workflow `tests.yml` na branch `main` do seu repositório de prática.

## Conceitos

Um check é o resultado de um job mostrado ao lado de um commit ou de um pull request. Vermelho não é um desastre. É uma pergunta que chegou antes da mudança: o que está diferente do que esperávamos?

Siga sempre o mesmo caminho:

1. No pull request, abra o check que falhou e, nele, a etapa que falhou.
2. Leia o primeiro erro, não só a última linha.
3. Execute o mesmo comando na sua máquina e veja a mesma falha.
4. Corrija a causa, veja passar e envie um commit novo para a mesma branch.
5. Confirme que a execução nova pertence ao commit novo.

O botão "Re-run jobs" repete [o mesmo commit](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs). Ele ajuda quando a rede falhou. Ele não testa uma correção que você não enviou.

## Exemplos

Crie uma branch e plante um erro. Em `app/stock.py`, mude `if quantity < 0:` para `if quantity <= 0:`. Parece inofensivo. Depois envie e abra um pull request no GitHub:

```bash
git switch -c change-limit
git commit -am "refactor: change the stock limit"
git push -u origin change-limit
```

## Resultados esperados

O check `test` fica vermelho. A etapa "Run the tests" mostra, de forma reduzida:

```text
FAIL: test_simultaneous_withdrawals_never_go_below_zero
AssertionError: Tuples differ: ({'BOLT-M8': 1}, 4) != ({'BOLT-M8': 0}, 3)
Ran 9 tests in 1.054s
FAILED (failures=1)
```

Leia: havia 5 unidades e 8 retiradas de uma unidade. O teste esperava 0 unidades e 3 recusas, e obteve 1 unidade e 4 recusas. A API agora se recusa a vender a última unidade. Esta saída vem do mesmo comando em uma máquina Linux; o pull request com falha não foi aberto no GitHub para esta aula.

Volte a linha para `if quantity < 0:`, execute os testes na sua máquina, faça o commit e o push. O pull request recebe uma execução nova, e ela fica verde.

## Erros comuns

Apertar "Re-run jobs" várias vezes: o mesmo commit dá a mesma resposta. Mudar o teste para aceitar o número novo: primeiro decida qual dos dois está errado. Procurar só na última linha do log: ela diz que a etapa falhou, não por quê.

## Segurança

Não deixe um check verde calando a falha. Duas linhas fazem isso: `continue-on-error: true` e `|| true` no fim de um comando. A execução continua existindo, e ninguém mais é avisado.

## Atividade guiada

Parte um. Em uma branch nova, plante outro erro: em `app/stock.py`, tire ` or change == 0` da condição. Antes de executar qualquer coisa, escreva qual regra da API desaparece. Depois execute os testes na sua máquina. Quantas falhas aparecem, e elas têm uma causa ou várias?

Parte dois. Uma pessoa com pressa mudou o workflow em `practice/m00/a-failing-check/start/tests.yml`, e desde então ele está sempre verde. Na pasta do guia:

```bash
python practice/check.py m00/a-failing-check
```

```text
Checking practice/m00/a-failing-check/start/tests.yml
problem: job test: continue-on-error hides a failure
problem: job test, step 3: the command ignores its own failure
problem: missing command: python -m unittest discover -s tests
Result: 3 problem(s).
```

Conserte e explique por que uma mudança só não basta. Compare com a [resposta](../answers/README.pt-BR.md#de-um-check-com-falha-à-correção).

## Resumo

Vá do check à etapa, da etapa ao primeiro erro, e daí à mesma falha na sua máquina. A correção é provada por uma execução nova no commit novo, nunca escondendo a vermelha.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Conferir workflows localmente](../checking-workflows-locally/README.pt-BR.md)
