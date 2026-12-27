# M02: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Variáveis e contextos

Parte um, como o act imprimiu:

```text
1: test.db 9000
2: main.db 8090
3: late.db 8090
```

- Linha 1: o comando mudou `STOCKLINE_DB` só dentro do próprio shell, e a porta da etapa vale mais que a do job.
- Linha 2: um shell novo começa, então a mudança da etapa One sumiu. O valor novo em `GITHUB_ENV` não vale para a etapa que o escreve.
- Linha 3: `late.db` chegou. `BRNCH` não existe, então nada é impresso depois da porta, e a etapa fica verde.

Parte dois:

1. `env` dessa etapa. Nenhuma outra etapa consegue usá-lo por engano.
2. Uma variável do repositório, lida com `vars`. A mudança é feita na página, sem um commit.
3. Também `vars`. O `if` de um job não lê `env`, e o actionlint avisa: "context "env" is not allowed here".

[Voltar para a aula](../variables-and-contexts/README.pt-BR.md)

## Expressões e condições

Com o act, um push na `main` e `SHOW_VERSION` igual a `false`, o arquivo inicial fez o contrário do que a equipe quer nos três casos:

- "Show the version" rodou. O texto `false` não é vazio, então vale como verdadeiro. Compare: `vars.SHOW_VERSION == 'true'`.
- "Greet the pull request" rodou em um push. Só o nome do evento estava dentro das marcas, então a condição virou o texto `push == 'pull_request'`. Este é o único erro que o actionlint encontra.
- "Announce main" não rodou. `github.ref` tem o nome completo, `refs/heads/main`.

A execução ficou verde, então nada avisaria a equipe. Com o [arquivo consertado](../../../practice/m02/expressions-and-conditions/answer/checks.yml), só "Announce main" rodou no push; em um pull request com `SHOW_VERSION` igual a `true`, só as outras duas rodaram.

[Voltar para a aula](../expressions-and-conditions/README.pt-BR.md)

## Outputs de steps e jobs

Com o act, o arquivo inicial imprimiu isto, e os dois jobs ficaram verdes:

```text
Stockline has  tests
```

- O movimento 1 está quebrado duas vezes: a etapa não tem `id`, e a linha só vai para o log. Adicione `id: tests` e `>> "$GITHUB_OUTPUT"`.
- Falta o movimento 3. Sem `needs: count`, os dois jobs começam juntos, e `report` não consegue ver o outro.
- O movimento 4 lê o lugar errado. `steps` contém só as etapas de `report`; o valor de outro job está em `needs.count.outputs.total`.

Só o movimento 2 estava certo. Com o [arquivo consertado](../../../practice/m02/step-and-job-outputs/answer/count.yml), o act imprimiu "Stockline has 9 tests". O actionlint também encontra as duas leituras que não levam a nada, mas não o `>>` que falta: para ele, um comando é só texto.

[Voltar para a aula](../step-and-job-outputs/README.pt-BR.md)

## Dependências entre jobs

Estes resultados vêm de três execuções com o act:

| Caso | package | smoke | notify | Execução inteira |
|---|---|---|---|---|
| 1 | success | success | skipped | success |
| 2 | skipped | skipped | success | failure |
| 3 | skipped | skipped | skipped | success |

- No caso 2, `notify` não precisa de `lint` diretamente e roda mesmo assim: `failure()` olha todos os jobs anteriores na cadeia.
- No caso 3, ninguém é avisado. Pulado não é o mesmo que falha, então `failure()` é falso e a execução fica verde.

Se a falta do pacote importa, `notify` pode perguntar por ela: `${{ !cancelled() && needs.package.result != 'success' }}`.

[Voltar para a aula](../job-dependencies/README.pt-BR.md)

## Matriz de execuções

1. Cinco jobs. O act criou cinco, e todos ficaram verdes.
2. Só uma: Ubuntu com Python 3.12, cinco vezes. `runs-on` e `python-version` tinham valores fixos, então a matriz não mudou nada além do número de jobs.

O item de `include` tinha só `python: "3.14"`. Ele não pode se juntar às combinações existentes, porque trocaria a versão do Python delas, então vira uma combinação própria, sem `os`. Enquanto `runs-on` era fixo, ninguém percebeu. Com `runs-on: ${{ matrix.os }}`, esse job pediria um runner com nome vazio. Ele precisa de `os: ubuntu-latest`.

O arquivo consertado está [aqui](../../../practice/m02/matrix-builds/answer/matrix.yml). Com o act, só as combinações dele com Python 3.12 foram executadas. Um jeito rápido de achar esse problema no seu projeto: abra um job e procure a versão no log, em vez de confiar no nome dele.

[Voltar para a aula](../matrix-builds/README.pt-BR.md)

## Timeouts e falhas

Parte um. O act imprimiu só "two", e o job terminou vermelho.

- "one" não aparece: a falha de `Optional` foi permitida, então nesse momento nada falhou para `failure()`.
- "two" aparece: `outcome` guarda o resultado real.
- "three" não aparece: `conclusion` é `success`.
- "four" não aparece: `Required` falhou sem permissão, e o padrão é parar.

Parte dois. 12 é o dobro da execução normal mais lenta. Com 4, uma rede lenta faz uma mudança boa falhar. Com 120, um job travado segura a equipe por duas horas antes de alguém ver um check vermelho.

Parte três. Os testes e a montagem devem parar o pipeline: sem eles não há nada seguro para entregar. A verificação de ortografia pode começar como aviso, com uma condição e uma data para se tornar obrigatória.

[Voltar para a aula](../timeouts-and-failures/README.pt-BR.md)

## Concorrência

1. A execução do pull request 7 é cancelada, embora não tenha nada a ver com o número 8. Quem o abriu vê um check que não terminou.
2. O deploy é interrompido no meio por um pull request que só queria executar testes. Este é o problema mais grave do arquivo.

O [arquivo consertado](../../../practice/m02/concurrency/answer/delivery.yml) tem um grupo para cada pull request, um grupo para cada execução na `main` e um grupo para os deploys. Com ele, as três execuções da `main` testam em paralelo. O primeiro deploy começa, o segundo espera, e o terceiro toma o lugar do segundo. Então dois deploys rodam, o primeiro e o último, se os testes levam mais ou menos o mesmo tempo.

Normalmente é isso que você quer, porque a última versão contém as mudanças da segunda. Se cada versão precisa passar pelo deploy, por exemplo para aplicar uma etapa própria, use `queue: max` no lugar de `cancel-in-progress: false`. Esta resposta vem das regras documentadas, não de uma execução.

[Voltar para a aula](../concurrency/README.pt-BR.md)

## Funções de status e limpeza

Nenhuma das três. Para ver isso, uma cópia de cada arquivo consultou `/healthz`, um endereço que não existe. No act, a última linha do arquivo inicial foi o erro do `curl`:

```text
curl: (22) The requested URL returned error: 404
```

A API também continuou viva em segundo plano e deixou a porta ocupada para o próximo programa. Em um runner do GitHub, a máquina é descartada e o problema vai junto. Na sua máquina, ou com algo criado fora do runner, ele fica.

Com o [arquivo consertado](../../../practice/m02/status-functions-and-cleanup/answer/smoke.yml), as três etapas começaram e o job continuou vermelho. A API parou. O envio em si não pôde ser concluído no act. Em uma máquina Linux, a mesma consulta deixa esta linha em `server.log`, que explica a falha:

```text
127.0.0.1 "GET /healthz HTTP/1.1" 404 -
```

- "Explain the failure" tinha uma pergunta correta e nenhum `failure()`, então o `success()` escondido a barrou.
- "Keep the log" não tinha condição, então guardava o log só quando ninguém precisava dele.
- "Stop the API" rodava só depois de um sucesso, e `|| true` esconderia uma limpeza que não funciona.
- `steps.start.outcome == 'success'` evita um segundo erro: se o código nunca chegou, a API nunca começou e `server.pid` não existe.

[Voltar para a aula](../status-functions-and-cleanup/README.pt-BR.md)
