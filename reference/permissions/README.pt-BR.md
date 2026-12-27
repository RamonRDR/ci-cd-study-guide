# Permissões

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

O que o token de um job pode fazer. Comece com `contents: read` e adicione um escopo no único job que o usa.

## GITHUB_TOKEN

É a chave que o GitHub cria para cada job. Funciona neste repositório e deixa de funcionar quando o job termina.

**Sintaxe**

```yaml
env:
  GH_TOKEN: ${{ github.token }}
```

**Exemplo**

```yaml
- name: Open an issue
  env:
    GH_TOKEN: ${{ github.token }}
  run: gh issue create --repo "$GITHUB_REPOSITORY" --title "The weekly tests failed" --body "See the last run"
```

**Cuidado:** Um comando como `gh` não o recebe sozinho, mas toda action do job pode ler. O que ele faz não inicia outro workflow, com poucas exceções.

**Aprenda:** [Permissões do token](../../modules/m04/token-permissions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/concepts/security/github_token)

## contents: read

Permite que o job leia o repositório, que é o que o checkout precisa.

**Sintaxe**

```yaml
permissions:
  contents: read
```

**Exemplo**

```yaml
permissions:
  contents: read
  packages: write
```

**Cuidado:** Se um job tem a própria lista e você esquece esta linha, o checkout de um repositório privado deixa de funcionar.

**Aprenda:** [Permissões do token](../../modules/m04/token-permissions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#defining-access-for-the-github_token-scopes)

## contents: write

Permite que o job altere o repositório, por exemplo para criar uma release ou enviar um commit.

**Sintaxe**

```yaml
permissions:
  contents: write
```

**Exemplo**

```yaml
release:
  needs: package
  runs-on: ubuntu-latest
  timeout-minutes: 5
  permissions:
    contents: write
```

**Cuidado:** Dê só ao job que publica e não execute código do projeto nele. Um job que executa testes precisa só de `read`.

**Aprenda:** [Uma release a partir de uma tag](../../modules/m06/release-from-a-tag/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idpermissions)

## packages: write

Permite que o job publique uma imagem ou outro pacote no registry do GitHub.

**Sintaxe**

```yaml
permissions:
  packages: write
```

**Exemplo**

```yaml
publish:
  needs: image
  if: github.ref == 'refs/heads/main'
  runs-on: ubuntu-latest
  timeout-minutes: 10
  permissions:
    packages: write
```

**Cuidado:** No topo do arquivo, ela também chega ao job que executa código de pull requests. Mantenha no job que publica.

**Aprenda:** [Publicar em um registry](../../modules/m05/publishing-to-a-registry/README.pt-BR.md) · [Documentação](https://docs.github.com/en/packages/managing-github-packages-using-github-actions-workflows/publishing-and-installing-a-package-with-github-actions)

## issues: write

Permite que o job crie, altere e comente issues.

**Sintaxe**

```yaml
permissions:
  issues: write
```

**Exemplo**

```yaml
report:
  needs: test
  if: ${{ failure() }}
  runs-on: ubuntu-latest
  timeout-minutes: 2
  permissions:
    issues: write
```

**Cuidado:** Esta lista substitui a geral, então este job não tem mais `contents: read`. Se ele também faz um checkout, escreva os dois.

**Aprenda:** [Permissões do token](../../modules/m04/token-permissions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token#modifying-the-permissions-for-the-github_token)

## id-token: write

Permite que o job peça ao GitHub uma identidade assinada, para receber um acesso temporário em outro sistema.

**Sintaxe**

```yaml
permissions:
  id-token: write
```

**Exemplo**

```yaml
attest:
  runs-on: ubuntu-latest
  timeout-minutes: 5
  permissions:
    contents: read
    id-token: write
    attestations: write
```

**Cuidado:** Ela não permite que o job escreva no repositório. A proteção é a condição no outro sistema, que precisa citar o seu repositório e a branch ou o ambiente.

**Aprenda:** [Credenciais temporárias](../../modules/m04/short-lived-credentials/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/security/oidc#workflow-permissions-for-the-requesting-the-oidc-token)

## attestations: write

Permite que o job guarde uma declaração assinada sobre onde um arquivo ou uma imagem foi construído.

**Sintaxe**

```yaml
permissions:
  id-token: write
  attestations: write
```

**Exemplo**

```yaml
permissions:
  contents: read
  id-token: write
  attestations: write
```

**Cuidado:** Ela precisa de `id-token: write` ao lado, para a assinatura. Não dê as duas a um job que executa código de um pull request.

**Aprenda:** [Atestados de origem](../../modules/m05/provenance-attestations/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations#generating-build-provenance-for-binaries)

## permissions: {}

Não dá nada ao token. É o certo para um job que não lê o repositório e não fala com o GitHub.

**Sintaxe**

```yaml
permissions: {}
```

**Exemplo**

```yaml
name: Title
on:
  pull_request:

permissions: {}
```

**Cuidado:** O oposto, `write-all`, dá tudo e não deve aparecer em um workflow. Quando falta uma permissão, adicione essa, não todas.

**Aprenda:** [Injeção de script](../../modules/m04/script-injection/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Arquivos de ambiente e comandos](../environment-files-and-commands/README.pt-BR.md) · [Próxima: Actions comuns](../common-actions/README.pt-BR.md)
