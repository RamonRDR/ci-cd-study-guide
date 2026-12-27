# Erros comuns

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Mensagens que você vai encontrar, o que as causa e o que escrever no lugar.

## Invalid workflow file

O GitHub não conseguiu ler o arquivo, então nenhum job começou. A causa comum é a indentação, um tab ou uma chave no nível errado.

**Sintaxe**

```text
Invalid workflow file: .github/workflows/FILE.yml
```

**Exemplo**

```bash
actionlint .github/workflows/tests.yml
```

**Cuidado:** Enquanto o arquivo for inválido, cada novo commit gera uma execução com falha. Verifique o arquivo na sua máquina antes de fazer o push.

**Aprenda:** [Conferir workflows localmente](../../modules/m00/checking-workflows-locally/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs)

## Resource not accessible by integration

O token do job não tem uma permissão de que o comando precisa. "Integration" é o token.

**Sintaxe**

```text
Resource not accessible by integration (HTTP 403)
```

**Exemplo**

```yaml
permissions:
  issues: write
```

**Cuidado:** A mensagem não diz qual permissão falta; a página da operação da API diz. Adicione essa, nesse job, e nunca `write-all`.

**Aprenda:** [Permissões do token](../../modules/m04/token-permissions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api#resource-not-accessible)

## Start directory is not importable

O Python não encontrou a pasta dos testes. Em um job, a etapa que traz o código normalmente falta ou vem depois.

**Sintaxe**

```text
ImportError: Start directory is not importable: 'FOLDER'
```

**Exemplo**

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    with:
      persist-credentials: false
  - run: python3 -m unittest discover -s tests
```

**Cuidado:** Se o código está lá, olhe o nome no comando: `test` e `tests` são pastas diferentes.

**Aprenda:** [Seu primeiro workflow](../../modules/m00/first-workflow/README.pt-BR.md) · [Documentação](https://github.com/actions/checkout/blob/v7.0.1/README.md#usage)

## Connection refused

Nada escuta nesse endereço e porta. Com um container de serviço, a porta não foi aberta ou o programa ainda não está pronto.

**Sintaxe**

```text
connection to server at "127.0.0.1", port 5432 failed: Connection refused
```

**Exemplo**

```yaml
ports:
  - "5432:5432"
options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
```

**Cuidado:** Um `sleep` esconde o problema em um dia bom e falha em um dia lento. Abra a porta e espere a verificação de saúde.

**Aprenda:** [Containers de serviço](../../modules/m03/service-containers/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/tutorials/use-containerized-services/create-postgresql-service-containers#running-jobs-directly-on-the-runner-machine)

## repository name must be lowercase

O nome de uma imagem tem uma letra maiúscula, normalmente vinda do nome da conta ou do repositório.

**Sintaxe**

```text
invalid reference format: repository name (NAME) must be lowercase
```

**Exemplo**

```yaml
- name: Choose the name
  id: name
  run: echo "image=ghcr.io/${GITHUB_REPOSITORY,,}:$GITHUB_SHA" >> "$GITHUB_OUTPUT"
```

**Cuidado:** `${GITHUB_REPOSITORY,,}` dá letras minúsculas, mas só no Bash. No PowerShell, use `$env:GITHUB_REPOSITORY.ToLower()`.

**Aprenda:** [Publicar em um registry](../../modules/m05/publishing-to-a-registry/README.pt-BR.md) · [Documentação](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry#pushing-container-images)

## KeyError: 'ACTIONS_ID_TOKEN_REQUEST_URL'

O job pediu a identidade assinada sem a permissão `id-token: write`, então o GitHub não criou esta variável.

**Sintaxe**

```text
KeyError: 'ACTIONS_ID_TOKEN_REQUEST_URL'
```

**Exemplo**

```yaml
permissions:
  id-token: write
```

**Cuidado:** Outras linguagens e actions mostram outras palavras com a mesma causa: procure o nome da variável. Um pull request de um fork não recebe esta permissão.

**Aprenda:** [Credenciais temporárias](../../modules/m04/short-lived-credentials/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/security/oidc#workflow-permissions-for-the-requesting-the-oidc-token)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Actions na linha de comando](../actions-command-line/README.pt-BR.md)
