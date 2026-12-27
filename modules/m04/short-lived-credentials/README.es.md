# Credenciales temporales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar cómo un job demuestra su identidad con OIDC y por qué eso reemplaza una clave guardada

## Prerrequisitos

[Actualizar dependencias](../updating-dependencies/README.es.md). No hace falta una cuenta en ninguna nube.

## Conceptos

Una clave guardada tiene un problema que enmascarar no resuelve: funciona durante meses, desde cualquier máquina, para quien tenga una copia. OpenID Connect, u OIDC, elimina la clave. El job demuestra quién es, y el otro sistema le da un acceso que dura poco.

1. El job pide a GitHub un token de identidad. Solo puede hacerlo con `id-token: write`.
2. GitHub firma un pequeño texto con datos sobre la ejecución, llamados claims.
3. El otro sistema, por ejemplo una nube, comprueba la firma y compara los claims con una condición que escribiste allí antes.
4. Si coinciden, da un acceso temporal. Si no, lo rechaza.

Dos claims son los más importantes. `aud` dice para quién se hizo el token, así que un token para un sistema no sirve en otro. `sub` dice quién es el job: el repositorio, y después la rama, el entorno o la palabra `pull_request`. La [referencia](https://docs.github.com/en/actions/reference/security/oidc) los enumera todos.

`id-token: write` suena más fuerte de lo que es. Permite que el job pida su identidad, y no le permite escribir nada en el repositorio.

## Ejemplos

Este workflow pide su identidad y muestra tres claims. Nunca imprime el token, porque hasta que caduque cualquiera podría presentarlo. Guárdalo como `.github/workflows/identity.yml`:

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

En un despliegue real no escribes este código: la action o el comando de la nube pide el token.

## Resultados esperados

act no tiene servicio de identidad. El workflow se ejecutó aquí con un pequeño servidor local que imita la respuesta de GitHub, con números inventados:

```text
aud = stock-warehouse
sub = repo:YOUR-USER@1001/stockline-practice@2002:ref:refs/heads/main
event_name = workflow_dispatch
```

Los números después de `@` identifican al dueño y al repositorio. Los repositorios creados [después del 15 de julio de 2026](https://github.blog/changelog/2026-04-23-immutable-subject-claims-for-github-actions-oidc-tokens) los tienen. En los más antiguos, `sub` tiene solo los nombres, salvo que el dueño cambie el ajuste o renombre el repositorio. Con los números, una persona que después tome tu nombre antiguo no recibe tu acceso.

## Errores comunes

"KeyError: 'ACTIONS_ID_TOKEN_REQUEST_URL'": el job no tiene `id-token: write`. La nube rechaza un job que antes funcionaba: alguien añadió un `environment`, y el final de `sub` cambió de la rama al entorno. Copiar una condición de un tutorial antiguo: puede no tener los números.

## Seguridad

La seguridad está en la condición, no en el token. GitHub da un token válido a cualquier repositorio que lo pida, también al de alguien desconocido. Una condición que no nombra tu repositorio abre la puerta a todos. Da `id-token: write` solo al job que lo necesita.

## Actividad guiada

Primera parte. Tú eres la nube. Cuatro jobs llegan con una firma válida y el `aud` correcto. Estos son sus `sub`, con nombres y números inventados:

```text
1. repo:ana@1001/stockline-practice@2002:ref:refs/heads/main
2. repo:ana@1001/stockline-practice@2002:pull_request
3. repo:ana@1001/stockline-practice@2002:environment:production
4. repo:eva@3003/stockline-practice@4004:ref:refs/heads/main
```

Cada condición acepta un `sub` que tenga esta forma, y `*` acepta cualquier texto:

```text
A. repo:ana@1001/stockline-practice@2002:environment:production
B. repo:ana@1001/stockline-practice@2002:*
C. *:ref:refs/heads/main
```

¿Qué jobs acepta cada condición? ¿Cuál eliges para un acceso de producción y cuál es el peligro de las otras dos?

Segunda parte. Lleva `identity.yml` a `main` con un pull request. Antes de pulsar "Run workflow", escribe el `sub` que esperas. Después crea una rama `try-identity`, ejecuta el workflow en ella y predice otra vez qué cambia. Compara con la [respuesta](../answers/README.es.md#credenciales-temporales).

## Resumen

Con OIDC no se guarda nada: el job muestra una identidad firmada y recibe un acceso que termina pronto. Escribe una condición con el repositorio exacto y la rama o el entorno exacto, y comprueba también `aud`.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Actualizar dependencias](../updating-dependencies/README.es.md)
