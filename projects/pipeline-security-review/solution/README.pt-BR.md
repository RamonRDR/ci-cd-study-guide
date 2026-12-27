# Pipeline Security Review: solução

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Arquivos

[`delivery.yml`](../../../practice/m09/pipeline-security-review/answer/delivery.yml)

```yaml
name: Delivery
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  tests:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/dev.txt
      - name: Install the exact tools
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Look for errors
        run: ruff check
      - name: Run the tests
        run: python -W error -m unittest discover -s tests

  package:
    needs: tests
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Build the package once
        run: python tools/package.py
      - name: Keep only the package
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: package
          path: dist
          if-no-files-found: error
          retention-days: 7

  send:
    needs: package
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions: {}
    environment: warehouse
    concurrency:
      group: warehouse
      cancel-in-progress: false
    steps:
      - name: Bring the package
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: package
          path: dist
      - name: Compare the checksum
        working-directory: dist
        run: sha256sum --check --strict SHA256SUMS
      - name: Send it to the warehouse
        env:
          WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
        run: |
          printf 'Authorization: Bearer %s' "$WAREHOUSE_KEY" | curl -sS -f --header @- --upload-file dist/stockline.pyz https://warehouse.example/packages/stockline.pyz
```

## Verificação

```bash
python practice/check.py m09/pipeline-security-review --answer
```

```text
Checking practice/m09/pipeline-security-review/answer/delivery.yml
Result: no problem found.
```

No arquivo inicial, o actionlint deu um achado, o texto do comentário dentro do comando. O zizmor 1.33.1 mostrou cinco: esse mesmo texto, o evento, as permissões, a action sem um commit e as credenciais que o checkout guarda. Nenhum dos dois falou da chave em toda etapa, da chave no endereço, da entrega sem testes, do artefato com tudo ou da ferramenta sem versão.

Com act, o arquivo novo rodou como pull request: `tests` ficou verde e os outros dois não rodaram. Não rodamos `send`, porque o depósito é inventado. Testamos só o comando dele, com um pequeno servidor na nossa máquina, e o servidor recebeu o pacote e a chave inventada no cabeçalho.

## Decisões

Este é um modelo da revisão. A sua pode ter outra ordem, se você a defender.

| Ordem | Achado | Alcance | Quem, e quão provável | Correção |
|---|---|---|---|---|
| 1 | O texto de um comentário entra em um comando | A chave e um token que pode escrever tudo | Qualquer um que possa comentar; muito provável em um repositório público | Remover o job e o evento, hoje |
| 2 | A chave estava em endereços, e em toda etapa | Os pacotes da oficina no depósito | Quem lê os logs dos servidores no caminho; possível há um ano | Uma chave nova, hoje; depois só em uma etapa |
| 3 | Uma action do `main` recebe a chave | A chave, e o token do job | Os donos daquele repositório, ou quem entrar na conta deles; improvável, muito grave | Remover: a entrega não precisa dela |
| 4 | `write-all` para todos os jobs | Piora todos os outros | Ninguém sozinho; ele multiplica | Uma linha |
| 5 | `send` não espera teste nem pessoa | Um pacote quebrado chega aos clientes | A equipe, por acidente; certo um dia | `needs` e um ambiente |
| 6 | `ruff` sem versão, e o checkout guarda o token | Código de outros roda ao lado da chave | Quem publicar uma versão ruim; improvável | O arquivo com hashes, e uma opção |
| 7 | O artefato tem todos os arquivos, até os ocultos | Qualquer arquivo que uma etapa deixar ali um dia | Quem pode ler o repositório; pequeno hoje | Só `dist` |
| 8 | `curl` sem `-f`, e `tests` sem limite | Uma entrega recusada fica verde | Ninguém ataca; esconde erros | Duas palavras |

- **Os achados 1, 2 e 4 são uma só história.** O comentário sozinho rodaria um comando em uma máquina vazia. Com a chave em `env` e `write-all`, a mesma linha alcança o depósito e o código. Por isso ela vem primeiro.
- **Um comentário também inicia a entrega.** [A documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#issue_comment) diz que esse evento roda com a branch padrão. Então `github.ref` é `refs/heads/main`, e a condição de `send` é verdadeira para qualquer comentário. O act não mostrou isso; quando eles diferem, vale a documentação do GitHub.
- **Remover antes de corrigir.** O comentário e a action poderiam ser corrigidos, com uma variável de ambiente e um commit. Mas a entrega não precisa deles, e código que não existe não precisa de revisão.
- **Três jobs.** `tests` roda o código de uma proposta e não tem segredo. `package` constrói e não tem segredo. `send` tem a chave e não roda nenhum código do projeto: recebe um arquivo e o verifica. O checksum acha um arquivo danificado; ele não é uma assinatura.

Diga também o que estava bom: as actions oficiais tinham um commit completo, o evento de pull request era o seguro, e `send` não guardava o token do checkout.

## O que ficou de fora

O arquivo sozinho não protege a chave. O dono deve criar uma nova, guardá-la no ambiente `warehouse`, permitir ali só o `main`, adicionar um revisor, e apagar o segredo antigo do repositório e a chave antiga do depósito. Não pudemos ver se o repositório é público, quem pode escrever nele, nem o que o depósito guarda nos logs. São perguntas para o dono, nas primeiras linhas da revisão.

## Extensões

1. Olhe as execuções que um comentário iniciou, as mudanças feitas pelo token, e as entregas no log do depósito. Compare com os seus próprios commits. Você não pode provar que ninguém copiou a chave, e logs antigos podem ter sumido. Então troque a chave de qualquer forma, antes de investigar.
2. Em outro arquivo, sem a chave, com `permissions: {}` e o texto em uma variável de `env`, lida como `"$BODY"`. Antes pergunte quem lê esse registro: o comentário já está na issue.
3. Que aceite OIDC, como em [Credenciais temporárias](../../../modules/m04/short-lived-credentials/README.pt-BR.md): cada execução prova o seu repositório e o seu ambiente, e recebe uma chave que vale minutos. Se não for possível, peça uma chave que só adicione pacotes desta oficina e tenha data de validade.

---

[Guia](../../../docs/localized/README.pt-BR.md) · [Voltar para o projeto](../README.pt-BR.md)
