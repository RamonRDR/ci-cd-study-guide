# Credenciais temporárias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar como um job prova a identidade dele com OIDC e por que isso substitui uma chave guardada

## Pré-requisitos

[Atualizar dependências](../updating-dependencies/README.pt-BR.md). Não é preciso ter conta em nenhuma nuvem.

## Conceitos

Uma chave guardada tem um problema que mascarar não resolve: ela funciona por meses, de qualquer máquina, para quem tiver uma cópia. O OpenID Connect, ou OIDC, elimina a chave. O job prova quem é, e o outro sistema dá a ele um acesso que dura pouco.

1. O job pede ao GitHub um token de identidade. Ele só consegue com `id-token: write`.
2. O GitHub assina um pequeno texto com fatos sobre a execução, chamados de claims.
3. O outro sistema, por exemplo uma nuvem, confere a assinatura e compara os claims com uma condição que você escreveu lá antes.
4. Se combinam, ele dá um acesso temporário. Se não, recusa.

Dois claims são os mais importantes. `aud` diz para quem o token foi feito, então um token para um sistema não serve em outro. `sub` diz quem é o job: o repositório e depois a branch, o ambiente ou a palavra `pull_request`. A [referência](https://docs.github.com/en/actions/reference/security/oidc) lista todos.

`id-token: write` parece mais forte do que é. Ele permite que o job peça a própria identidade e não permite escrever nada no repositório.

## Exemplos

Este workflow pede a própria identidade e mostra três claims. Ele nunca imprime o token, porque até expirar qualquer pessoa poderia apresentá-lo. Salve como `.github/workflows/identity.yml`:

```yaml
name: Identity
on:
  workflow_dispatch:

permissions: {}

jobs:
  show:
    runs-on: ubuntu-latest
    timeout-minutes: 2
    permissions:
      id-token: write
    steps:
      - name: Show three claims
        shell: python
        run: |
          import base64, json, os, urllib.request

          url = os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=stock-warehouse"
          key = os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]
          request = urllib.request.Request(url, headers={"Authorization": "Bearer " + key})
          with urllib.request.urlopen(request, timeout=10) as answer:
              token = json.load(answer)["value"]
          body = token.split(".")[1]
          claims = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
          for name in ("aud", "sub", "event_name"):
              print(name, "=", claims[name])
```

Em um deploy real você não escreve este código: a action ou o comando da nuvem pede o token.

## Resultados esperados

O act não tem serviço de identidade. O workflow rodou aqui com um pequeno servidor local que imita a resposta do GitHub, com números inventados:

```text
aud = stock-warehouse
sub = repo:YOUR-USER@1001/stockline-practice@2002:ref:refs/heads/main
event_name = workflow_dispatch
```

Os números depois de `@` identificam o dono e o repositório. Repositórios criados [depois de 15 de julho de 2026](https://github.blog/changelog/2026-04-23-immutable-subject-claims-for-github-actions-oidc-tokens) têm esses números. Nos mais antigos, `sub` tem só os nomes, a menos que o dono mude a configuração ou renomeie o repositório. Com os números, uma pessoa que depois pegar o seu nome antigo não recebe o seu acesso.

## Erros comuns

"KeyError: 'ACTIONS_ID_TOKEN_REQUEST_URL'": o job não tem `id-token: write`. A nuvem recusa um job que antes funcionava: alguém acrescentou um `environment`, e o fim do `sub` mudou da branch para o ambiente. Copiar uma condição de um tutorial antigo: ela pode não ter os números.

## Segurança

A segurança está na condição, não no token. O GitHub dá um token válido a qualquer repositório que pede, inclusive ao de uma pessoa desconhecida. Uma condição que não cita o seu repositório abre a porta para todos. Dê `id-token: write` só ao job que precisa.

## Atividade guiada

Parte um. Você é a nuvem. Quatro jobs chegam com uma assinatura válida e o `aud` certo. Estes são os `sub` deles, com nomes e números inventados:

```text
1. repo:ana@1001/stockline-practice@2002:ref:refs/heads/main
2. repo:ana@1001/stockline-practice@2002:pull_request
3. repo:ana@1001/stockline-practice@2002:environment:production
4. repo:eva@3003/stockline-practice@4004:ref:refs/heads/main
```

Cada condição abaixo aceita um `sub` que tenha esta forma, e `*` aceita qualquer texto:

```text
A. repo:ana@1001/stockline-practice@2002:environment:production
B. repo:ana@1001/stockline-practice@2002:*
C. *:ref:refs/heads/main
```

Quais jobs cada condição aceita? Qual você escolhe para um acesso de produção, e qual é o perigo das outras duas?

Parte dois. Leve o `identity.yml` à `main` por um pull request. Antes de apertar "Run workflow", escreva o `sub` que você espera. Depois crie uma branch `try-identity`, execute o workflow nela e preveja de novo o que muda. Compare com a [resposta](../answers/README.pt-BR.md#credenciais-temporárias).

## Resumo

Com OIDC nada fica guardado: o job mostra uma identidade assinada e recebe um acesso que logo termina. Escreva uma condição com o repositório exato e a branch ou o ambiente exato, e confira também o `aud`.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Atualizar dependências](../updating-dependencies/README.pt-BR.md)
