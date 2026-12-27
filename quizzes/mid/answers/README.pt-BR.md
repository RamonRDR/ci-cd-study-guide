# Quiz Mid-level: respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Questão 1

**Resposta:** `0`

O `grep` não acha nada e termina com código 1, enquanto o `wc` recebe um texto vazio e mostra 0. Com `shell: bash`, o `pipefail` está ligado, então a falha do `grep` vira a falha da cadeia inteira, e `-e` para a etapa antes de `checked`. Sem a chave `shell`, o Ubuntu usa só `bash -e`: valeria o código do `wc`, `checked` apareceria, e a etapa ficaria verde.

**Aulas:** [Steps e shells](../../../modules/m01/steps-and-shells/README.pt-BR.md)

## Questão 2

**Resposta:** B. O job roda, porque o nome da branch tem esse texto dentro

`github.ref` tem o nome completo, `refs/heads/fix-release-notes`, e `contains` procura o texto em qualquer posição. Assim o anúncio sai para uma branch, e não sairia para a tag `v0.3.0`, que não tem essa palavra. A condição que diz o que a equipe quer é `startsWith(github.ref, 'refs/tags/v')`.

**Aulas:** [Expressões e condições](../../../modules/m02/expressions-and-conditions/README.pt-BR.md)

## Questão 3

**Resposta:** D. O merge fica bloqueado, esperando uma verificação que nunca vai chegar

A regra só conhece um nome. O job agora se apresenta como `test (3.13)`, e ninguém informa o nome antigo, então o pull request espera sem nenhuma verificação vermelha. Nada leva a regra para o nome novo, e uma verificação que nunca se apresenta não conta como pulada. Por isso é melhor exigir um job de nome estável que dependa de todos os outros.

**Aulas:** [Checks obrigatórios](../../../modules/m03/required-checks/README.pt-BR.md), [Matriz de execuções](../../../modules/m02/matrix-builds/README.pt-BR.md)

## Questão 4

**Resposta:** A. `127.0.0.1:5544`

Em `ports`, o primeiro número é a porta do runner e o segundo é a do container. Os testes rodam no runner, então batem na primeira, em `127.0.0.1`. O nome `db` só existe na rede dos containers, e estaria certo, com a porta 5432, se o próprio job tivesse `container`.

**Aulas:** [Containers de serviço](../../../modules/m03/service-containers/README.pt-BR.md)

## Questão 5

**Resposta:** `Title: fix $(date) in reports`

O shell troca `$TITLE` pelo valor e não lê esse valor de novo como código, então `$(date)` continua sendo texto. Essa é a razão para usar `env`. Com `${{ }}` dentro de `run`, o título faria parte do script antes de o shell começar, e a data apareceria no lugar. Nesse caso, quem escreve o título escolhe um comando do seu job.

**Aulas:** [Injeção de script](../../../modules/m04/script-injection/README.pt-BR.md)

## Questão 6

**Resposta:** D. Nada: o mesmo código roda, e o comentário agora está errado

As duas linhas têm o mesmo commit, e só o commit decide o que roda. O comentário é um recado para pessoas, e agora é falso: quem ler depois vai acreditar que a atualização foi feita. As verificações verdes não dizem nada aqui, porque testaram a versão antiga de novo. O pull request certo muda o SHA e o comentário juntos, e você compara os dois com `git ls-remote`.

**Aulas:** [Atualizar dependências](../../../modules/m04/updating-dependencies/README.pt-BR.md), [Fixar actions](../../../modules/m04/pinning-actions/README.pt-BR.md)

## Questão 7

**Resposta:** A. Pôr o sistema no nome: `report-${{ matrix.os }}`

Dentro de uma execução, cada artefato tem um nome só seu, e o segundo job que pede `report` é recusado. O valor da matriz dá dois nomes, e você guarda os dois relatórios. Com `overwrite: true`, o último job apaga o relatório do outro. `continue-on-error` esconde este problema e qualquer outro do envio. Executar o job de novo encontra o mesmo nome ocupado.

**Aulas:** [O que guardar de uma execução](../../../modules/m05/what-to-keep/README.pt-BR.md), [Compartilhar artefatos entre jobs](../../../modules/m05/sharing-artifacts/README.pt-BR.md)

## Questão 8

**Resposta:** `same`

A única mudança foi em `tests`, e os testes não entram no pacote. A entrada da construção é igual, e uma construção reproduzível então dá bytes iguais, embora tenha sido feita duas vezes. Se ela gravasse a data atual no arquivo, a resposta normalmente seria a outra, e o checksum não diria mais se o programa mudou.

**Aulas:** [Builds reproduzíveis](../../../modules/m05/reproducible-builds/README.pt-BR.md)

## Questão 9

**Resposta:** C. Juntar a mudança que sobe a versão, apagar a tag e criá-la nesse commit

A verificação diz que a tag aponta para um commit anterior à troca da versão. O commit não pode mudar, então a tag precisa ser feita de novo no commit certo. Apagar a tag só é aceitável porque nada foi publicado com ela; depois de uma publicação, a resposta seria uma versão nova. Uma nova tentativa usa o mesmo commit e dá a mesma mensagem. Fazer o número sair da tag, ou pular a verificação, entrega um programa que responde 0.2.0.

**Aulas:** [Uma só fonte da versão](../../../modules/m06/one-source-of-version/README.pt-BR.md), [Uma release a partir de uma tag](../../../modules/m06/release-from-a-tag/README.pt-BR.md)

## Questão 10

**Resposta:** D. 2.0.0, porque um pedido que funciona hoje vai ser recusado

Uma release tem um número, e a mudança de efeito mais forte decide. A primeira é uma correção e a segunda é uma adição, mas a terceira quebra todo cliente que envia movimentos hoje. O tamanho do trabalho não importa, e acrescentar um campo não é inofensivo quando ele é obrigatório. Se `reason` fosse opcional, 1.5.0 estaria certo.

**Aulas:** [Escolher uma versão](../../../modules/m06/choosing-a-version/README.pt-BR.md)

## Questão 11

**Resposta:** Falso

A aprovação protege um job que declara o ambiente, não um servidor. `migrate` não tem `environment`, então muda o banco de produção assim que os testes passam, e a pergunta chega quando metade do deploy já foi feita. Coloque `environment: production` em `migrate` também. A senha dele deve ser um segredo desse ambiente, para nenhum job usá-la sem passar pela porta.

**Aulas:** [Ambientes e aprovação](../../../modules/m07/environments-and-approval/README.pt-BR.md), [Mudanças no banco](../../../modules/m07/database-changes/README.pt-BR.md)

## Questão 12

**Resposta:** B. O comando escreve o nome com letra maiúscula

Os dois fatos estão no log: a pasta tem `dev.txt`, e o comando pede `Dev.txt`. O Windows trata os dois nomes como o mesmo arquivo, e o Linux não. A lista também descarta as outras ideias. O código chegou e a pasta está certa, porque os arquivos aparecem, e o Git não ignorou o arquivo. Corrija o nome no comando, não o runner.

**Aulas:** [Funciona localmente, falha no CI](../../../modules/m08/works-locally-fails-in-ci/README.pt-BR.md)

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para os enunciados](../../../quizzes/mid/README.pt-BR.md)
