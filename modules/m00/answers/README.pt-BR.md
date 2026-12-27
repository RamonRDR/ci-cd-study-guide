# M00: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Por que automatizar

1. Resolve. A máquina executa os testes a cada mudança, e ninguém precisa lembrar.
2. Resolve. O pipeline parte do que está no repositório, então o arquivo que falta faz com que ele falhe.
3. Não resolve. O pipeline só faz as perguntas que alguém escreveu. Depois que você escreve o teste, ele faz essa pergunta todas as vezes.
4. Ajuda em parte. O registro diz o que foi publicado e por quem, desde que toda release passe pelo pipeline e o programa informe a própria versão.
5. Não resolve. Ele deixa o problema visível, mas alguém precisa achar a causa. Repetir até ficar verde só esconde o problema.

[Voltar para a aula](../why-automate/README.pt-BR.md)

## Integração, entrega e deploy

1. Só integração contínua: "cada pull request executa os testes, e juntamos vários por dia". Não há entrega contínua, porque a release depende de um notebook e de etapas feitas à mão.
2. Integração contínua e entrega contínua: cada mudança vira um pacote testado, pronto para publicar. O botão é a decisão de uma pessoa, então não é deploy contínuo.
3. Parece deploy contínuo, porque tudo o que está na main é publicado. Mas nada é conferido, e branches de um mês não são integração contínua. Ele publica erros mais rápido.

A primeira equipe deveria fazer o pipeline montar e guardar o pacote. Depois disso, a release não depende mais do notebook de uma pessoa, e o ritmo mensal pode continuar se o negócio quiser.

[Voltar para a aula](../integration-delivery-deployment/README.pt-BR.md)

## O projeto Stockline

O primeiro par mostra 0, e o segundo mostra 1.

1. O segundo comando pede a pasta `test`, que não existe. A mensagem termina com "Start directory is not importable: 'test'".
2. Verde no primeiro e vermelho no segundo. Nenhum teste falhou no segundo caso, porque nenhum rodou. Vermelho significa que a etapa não terminou bem, e o log diz por quê.
3. `python -m app.server`. Ele nunca termina sozinho, então o pipeline esperaria até o limite de tempo. Um pipeline inicia a API em segundo plano, confere e para. Um módulo mais adiante faz isso.

[Voltar para a aula](../the-stockline-project/README.pt-BR.md)

## Seu repositório de prática

1. Sim. O pipeline só consegue executar os testes que estão no repositório.
2. Não. São dados locais, criados de novo a cada uso. O `.gitignore` copiado já deixa esse arquivo de fora.
3. Não. Apagar o arquivo amanhã não o apaga do histórico, e cópias já podem existir. Uma senha que foi publicada precisa ser trocada.
4. Não. Ela não é sua para publicar, mesmo sem os preços. Invente os produtos.

A aba Actions não tem nenhuma execução. O GitHub só oferece a configuração de um primeiro workflow, porque o repositório ainda não tem um arquivo de pipeline. A próxima aula escreve esse arquivo.

[Voltar para a aula](../practice-repository/README.pt-BR.md)

## Seu primeiro workflow

- Sem `pull_request`, os testes rodam só depois que a mudança já está na `main`. A verificação chega tarde demais para barrar um erro.
- Sem `permissions`, o job recebe o que a configuração do repositório der. Hoje é leitura; se alguém mudar a configuração, o job muda em silêncio.
- Sem `actions/checkout`, a máquina não tem o código. A pasta `tests` não existe, e a última etapa falha com "Start directory is not importable: 'tests'".

Os dois primeiros problemas deixam a execução verde, então ninguém percebe. Só o terceiro deixa vermelho. O arquivo consertado está [aqui](../../../practice/m00/first-workflow/answer/tests.yml). Passar no verificador não prova que um workflow é seguro.

[Voltar para a aula](../first-workflow/README.pt-BR.md)

## Conferir workflows localmente

Os três erros são `timeout-minute` sem o `s` final, `needs: tests` quando o job se chama `test`, e `discover -s test` quando a pasta se chama `tests`.

1. A pasta errada em `discover -s test`. Para o actionlint, um comando é só texto; ele não conhece as pastas do seu projeto.
2. Executar o comando. Ele termina com código 1 e diz que `test` não pode ser importada. O verificador só achou porque o exercício diz qual comando esperar.
3. O arquivo consertado está [aqui](../../../practice/m00/checking-workflows-locally/answer/tests.yml). Ainda não está provado, por exemplo: que um push o inicia, que o runner consegue baixar as actions, que as permissões bastam, que os testes passam naquela máquina.

[Voltar para a aula](../checking-workflows-locally/README.pt-BR.md)

## De um check com falha à correção

Parte um. A API passa a aceitar uma movimentação de zero unidades, que não significa nada. Dois testes falham, com uma só causa:

```text
FAIL: test_errors (test_server.ServerTests.test_errors)
AssertionError: 201 != 422
FAIL: test_invalid (test_stock.CheckMovementTests.test_invalid) (data={'sku': 'A', 'change': 0})
AssertionError: InvalidMovement not raised
Ran 9 tests in 1.084s
FAILED (failures=2)
```

A primeira falha é vista de fora: a API respondeu 201 (criado) em vez de 422 (inválido). A segunda aponta para a própria regra e mostra o dado que passou: `'change': 0`. Devolva a condição, e as duas somem juntas.

Parte dois. Tire `continue-on-error: true` do job e `|| true` do comando. O [arquivo consertado](../../../practice/m00/a-failing-check/answer/tests.yml) é o mesmo das aulas anteriores.

Cada linha esconde a falha sozinha. Só com `|| true`, o comando sempre termina com código 0, então a etapa nunca falha. Só com `continue-on-error`, o job falha e o workflow passa mesmo assim. O terceiro problema do verificador some junto com o segundo: o comando esperado não estava lá sozinho.

[Voltar para a aula](../a-failing-check/README.pt-BR.md)
