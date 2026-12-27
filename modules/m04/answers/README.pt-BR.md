# M04: Respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## O que um pipeline alcança

1. Os pacotes mudaram. O código roda no `lint`, com um token que só lê um repositório que já é público. O que limita o estrago é `contents: read` e o `requirements/dev.txt`: com versões fixas e hashes, a versão nova não entra até você aceitar.
2. O código e os testes mudaram. O teste não acha nada de valor: não há segredos, e a senha do banco no arquivo é inventada. A aprovação para quem contribui pela primeira vez dá a chance de ler a mudança antes de ela rodar.
3. O arquivo de workflow é a parte que preocupa. Com acesso de escrita, a pessoa pode enviar uma branch com um workflow novo, que pede mais permissões e qualquer segredo do repositório. O ruleset protege a `main`, mas não as outras branches. O segundo fator no login e poucas pessoas com escrita limitam este caso.
4. As actions mudaram, mas não as suas: você usa o commit completo. Em um workflow com `@v7`, o código novo rodaria no próximo push.

Todas pioram com um job que publica, mas principalmente a terceira. Hoje o atacante alcança um repositório; nesse dia, todo mundo que instala o pacote. As situações 1 e 4 também crescem se o pacote for montado no mesmo job que executa as ferramentas. Esse é o motivo de separar os jobs.

[Voltar para a aula](../what-a-pipeline-can-reach/README.pt-BR.md)

## Permissões do token

Parte um.

1. Lê o código, pela lista geral.
2. Escreve pacotes e mais nada. Perdeu `contents: read`, porque a lista dele substitui a geral. Se precisa das duas, escreva as duas.
3. Nada. Ele ainda pode executar comandos, mas não usar o token para ler ou escrever.

Parte dois. A lista geral tem `issues: write`, mas o job `report` tem a própria lista, só com `contents: read`. Essa lista substitui a outra, e o `gh issue create` recebe o 403. Enquanto isso, o `test`, que executa o código do projeto, pode mudar o repositório, as issues e os pacotes. O poder está no job errado.

O [arquivo consertado](../../../practice/m04/token-permissions/answer/weekly.yml) tem `contents: read` no topo e `issues: write` só no `report`. Para ver no GitHub, leve o arquivo à `main` por um pull request. Depois plante um erro em uma branch e use "Run workflow" nela. Feche a issue no fim. Passar no verificador não prova que um workflow é seguro.

[Voltar para a aula](../token-permissions/README.pt-BR.md)

## Segredos

1. As quatro, porque o `env` está no nível do workflow: checkout, setup-python, os testes e a última. Só a última precisa. Os testes são o pior caso, porque qualquer linha do projeto pode ler a variável.
2. A segunda, que escreve de trás para frente. A primeira mostra `***`, mas tem outro problema: o valor é escrito dentro do script antes de o shell ler. Um `"` ou `$` dentro do segredo mudaria o comando. A próxima aula trata disso.
3. Vermelha, com a mensagem de que o segredo não existe. Sem o `if`, a execução ficaria verde com uma chave vazia.
4. Verde, com "The key arrived". Apague o segredo quando terminar, já que nada o usa.

O arquivo consertado está [aqui](../../../practice/m04/secrets/answer/warehouse.yml).

[Voltar para a aula](../secrets/README.pt-BR.md)

## Injeção de script

1. O shell recebe isto:

```bash
echo "anything"; echo "fix: ok" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

São dois comandos. O primeiro imprime `anything`, e o `grep` olha só para `fix: ok`. O código de saída é 0 e a verificação fica verde, então quem abriu o pull request decidiu o resultado da sua verificação. Aqui o estrago é um título errado. Com outro texto, poderia ser qualquer comando.

2. A verificação falha com código 1, porque o título inteiro começa com `anything`. Os dois resultados foram vistos executando as duas linhas no Bash. No [arquivo consertado](../../../practice/m04/script-injection/answer/title.yml), as permissões são `{}`: o job lê o título do evento e não precisa do código nem do token. Passar no verificador não prova que um workflow é seguro.

3. `github.head_ref`, a entrada de texto e a mensagem do commit são textos que uma pessoa escreve, então precisam. `github.sha` só tem dígitos e letras de `a` a `f`, e a escolha vem da sua própria lista. Passar esses dois também por `env` não custa nada, e assim ninguém precisa lembrar das exceções.

[Voltar para a aula](../script-injection/README.pt-BR.md)

## Pull requests de forks

1. O evento confiável, o código do pull request e algo de valor no job: a chave e um token que escreve. Sem o evento, um fork não recebe nenhum dos dois. Sem o código do pull request, os testes são os seus. Sem a chave e com `contents: read`, há pouco para levar, mas o evento ainda dá um acesso de que ninguém precisa. Então tire as três.
2. Pela documentação, não: desde 2 de dezembro de 2026, a política padrão bloqueia esse evento em repositórios públicos. Não é motivo para manter. Uma política pode mudar, um repositório privado não tem esse bloqueio, e alguém pode copiar o arquivo.
3. Depois do merge, em um workflow com `push` na `main`: nesse momento uma pessoa já leu e aceitou o código. Para o pull request, use um teste com um serviço falso. O [arquivo consertado](../../../practice/m04/pull-requests-from-forks/answer/tests.yml) não tem chave. Passar no verificador não prova que um workflow é seguro.

[Voltar para a aula](../pull-requests-from-forks/README.pt-BR.md)

## Fixar actions

1. O comentário diz `v7.1.0`, mas o SHA `5fda3b95...` é da `v7.0.0`. As duas são versões reais, então nada falha, e quem lê acredita que o projeto está atualizado. O SHA decide; o comentário só informa. O comando é `git ls-remote https://github.com/actions/setup-python "refs/tags/v7*"`.
2. O arquivo consertado está [aqui](../../../practice/m04/pinning-actions/answer/tests.yml). Ele foi executado com o act, e os 9 testes passaram nos dois jobs. Mantenha a tag ao lado do digest: o digest decide, e a tag diz às pessoas o que é aquilo.
3. Por dentro, essa versão chama `actions/upload-artifact@v4`, uma tag que pode mudar. Há duas opções: usar a versão 5.0.1, em que o SHA está escrito ali, ou adotar o lockfile, que registra os dois commits.

Passar no verificador não prova que um workflow é seguro.

[Voltar para a aula](../pinning-actions/README.pt-BR.md)

## Atualizar dependências

Os comandos deram isto em 27 de dezembro de 2026:

```text
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7
5fda3b95a4ea91299a34e894583c3862153e4b97	refs/tags/v7.0.0
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7.1.0
```

```text
d23441a48e516b6c34aea4fa41551a30e30af803	refs/tags/v6.1.0
3d3c42e5aac5ba805825da76410c181273ba90b1	refs/tags/v7
9c091bb21b7c1c1d1991bb908d89e4e9dddfe3e0	refs/tags/v7.0.0
3d3c42e5aac5ba805825da76410c181273ba90b1	refs/tags/v7.0.1
```

- **A: aceitar.** O SHA é da `v7.1.0`. No `action.yml` há duas entradas novas, `mirror` e `mirror-token`, para baixar o Python de outro endereço. O endereço padrão é o de sempre, e você não usa nenhuma das duas.
- **B: recusar.** A tag `v7.0.2` não existe, e o SHA é o da `v6.1.0`. A "atualização" volta para uma versão principal mais antiga, e o comentário esconde isso. Pode ser um acidente; a resposta é a mesma. Os testes estão verdes porque a versão antiga também traz o código.
- **C: pedir uma mudança.** Só a lista curta mudou. O pipeline instala a partir do `requirements/dev.txt`, que ainda tem a 0.17.7, então o check verde testou a versão antiga. Peça para gerar o arquivo longo de novo, com o comando do módulo anterior.

Em nenhum dos três a cor ajudou. Se um pull request do próprio Dependabot mudar só uma das duas listas, faça o mesmo que em C.

[Voltar para a aula](../updating-dependencies/README.pt-BR.md)

## Credenciais temporárias

Parte um. Um pequeno script em Python com a mesma regra do `*` deu estes resultados:

```text
A [3]
B [1, 2, 3]
C [1, 4]
```

- **A** é a escolha para produção. Ela aceita só um job que declarou o ambiente `production`, depois das regras desse ambiente.
- **B** aceita qualquer job do repositório, inclusive o que roda em um pull request com código que ninguém revisou.
- **C** é a pior. O job 4 é de outra pessoa, que só precisa ter uma branch chamada `main`. A condição confere a branch e esquece de quem ela é.

Parte dois. Pela documentação, a primeira execução dá um `sub` com o seu usuário, o repositório, os números deles e `ref:refs/heads/main`. Na outra branch só o fim muda, para `ref:refs/heads/try-identity`. Uma condição para a `main` recusaria essa segunda execução.

O que esta aula não consegue mostrar é a troca por um acesso real, porque isso exige uma conta em uma nuvem. Apague o `identity.yml` quando terminar: um workflow que ninguém usa é mais uma coisa para proteger.

[Voltar para a aula](../short-lived-credentials/README.pt-BR.md)
