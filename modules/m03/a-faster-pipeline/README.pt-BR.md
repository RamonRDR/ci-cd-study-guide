# Um pipeline mais rápido

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Medir onde um pipeline gasta tempo e encurtá-lo sem retirar uma verificação

## Pré-requisitos

[Checks obrigatórios](../required-checks/README.pt-BR.md), com o job `result` no `tests.yml`.

## Conceitos

Um pipeline lento muda o jeito de trabalhar: as pessoas juntam mudanças maiores e param de esperar a resposta. Mas adivinhar o que é lento desperdiça esforço. Meça primeiro, nesta ordem:

1. **A execução:** qual job termina por último? A página da execução mostra [o tempo de cada job](https://docs.github.com/en/actions/how-tos/monitor-workflows/view-job-execution-time).
2. **O job:** qual etapa leva mais tempo? Muitas vezes é a preparação, não os testes.
3. **A etapa:** qual teste? No Python 3.12, o `unittest` responde com `--durations`.

As pessoas esperam o caminho mais longo, não a soma. Jobs sem `needs` rodam ao mesmo tempo, então três jobs independentes levam o tempo do mais lento. Use `needs` só quando um job usa o resultado de outro.

Dividir tem um custo. Cada job prepara a própria máquina de novo, e o GitHub [arredonda para cima os minutos de cada job](https://docs.github.com/en/billing/reference/actions-runner-pricing) quando cobra um repositório privado. Dez jobs de cinco segundos não são um bom negócio.

## Exemplos

Os mesmos três jobs do Stockline foram executados com o act de duas formas. Na primeira, `test` tinha `needs: lint` e `postgres` tinha `needs: test`. Na segunda, nenhum dos três tinha `needs`. O job `result` ficou por último nas duas.

Para ver os testes mais lentos na sua máquina:

```bash
python -m unittest discover -s tests --durations 3
```

## Resultados esperados

Tempo do início ao fim da execução, duas vezes para cada forma:

```text
one after the other: 16.8 s and 16.9 s
at the same time:     9.5 s and 9.2 s
```

As verificações são as mesmas, e a espera é pouco mais da metade. Esses números vêm de uma máquina Linux que já tinha as imagens. No GitHub cada job também espera o seu runner, então meça as suas próprias execuções.

O comando dos testes mostra, encurtado:

```text
Slowest test durations
0.512s     test_flow (test_server.ServerTests.test_flow)
0.508s     test_errors (test_server.ServerTests.test_errors)
0.026s     test_simultaneous_withdrawals_never_go_below_zero
Ran 9 tests in 1.058s
```

## Erros comuns

Medir só uma vez: uma única execução pode ser lenta por acaso. Acelerar uma etapa que já é rápida: metade de 0,1 segundo não muda nada. Juntar tudo em um job para economizar máquinas: a primeira falha esconde as outras, porque as próximas etapas não rodam.

## Segurança

Parte do tempo existe por um motivo. Não corte os hashes dos pacotes, a verificação de saúde do banco, o limite de tempo nem um teste lento que protege uma regra importante. Se um teste é lento, deixe-o rápido ou execute em outro job, mas mantenha-o obrigatório.

## Atividade guiada

Parte um. Dois testes levam meio segundo cada, e os dois param um servidor no fim. Em `tests/test_server.py`, o servidor é iniciado por esta linha:

```python
thread = threading.Thread(target=self.server.serve_forever)
```

Por padrão, `serve_forever` olha a cada 0,5 segundo se recebeu um pedido para parar. O primeiro argumento dele muda esse intervalo. Deixe os dois testes mais rápidos sem tirar nenhuma verificação e meça antes e depois.

Parte dois. `practice/m03/a-faster-pipeline/start/tests.yml` recebeu uma "melhoria de velocidade". Na pasta do guia:

```bash
python practice/check.py m03/a-faster-pipeline
```

```text
Checking practice/m03/a-faster-pipeline/start/tests.yml
problem: missing command: python -W error -m unittest discover -s tests
problem: jobs.test.needs: expected (nothing), found lint
problem: jobs.postgres.needs: expected (nothing), found test
problem: jobs.lint.steps.1.with.cache: expected pip, found (nothing)
Result: 4 problem(s).
```

Diga qual problema tirou uma verificação e quais só custam tempo. Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#um-pipeline-mais-rápido).

## Resumo

Meça a execução, o job e a etapa. Execute jobs independentes ao mesmo tempo, conserte a parte lenta e conte os testes antes e depois: um pipeline que confere menos não é um pipeline mais rápido.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Checks obrigatórios](../required-checks/README.pt-BR.md)
