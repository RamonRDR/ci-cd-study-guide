# Permisos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Lo que puede hacer el token de un job. Empieza con `contents: read` y agrega un alcance en el único job que lo usa.

## GITHUB_TOKEN

Es la clave que GitHub crea para cada job. Funciona en este repositorio y deja de funcionar cuando el job termina.

**Sintaxis**

```yaml
env:
  GH_TOKEN: ${{ github.token }}
```

**Ejemplo**

```yaml
- name: Open an issue
  env:
    GH_TOKEN: ${{ github.token }}
  run: gh issue create --repo "$GITHUB_REPOSITORY" --title "The weekly tests failed" --body "See the last run"
```

**Cuidado:** Un comando como `gh` no lo recibe por sí solo, pero toda action del job puede leerlo. Lo que hace no inicia otro workflow, con pocas excepciones.

**Aprende:** [Permisos del token](../../modules/m04/token-permissions/README.es.md) · [Documentación](https://docs.github.com/en/actions/concepts/security/github_token)

## contents: read

Permite que el job lea el repositorio, que es lo que necesita el checkout.

**Sintaxis**

```yaml
permissions:
  contents: read
```

**Ejemplo**

```yaml
permissions:
  contents: read
  packages: write
```

**Cuidado:** Si un job tiene su propia lista y olvidas esta línea, el checkout de un repositorio privado deja de funcionar.

**Aprende:** [Permisos del token](../../modules/m04/token-permissions/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#defining-access-for-the-github_token-scopes)

## contents: write

Permite que el job cambie el repositorio, por ejemplo para crear una release o enviar un commit.

**Sintaxis**

```yaml
permissions:
  contents: write
```

**Ejemplo**

```yaml
release:
  needs: package
  runs-on: ubuntu-latest
  timeout-minutes: 5
  permissions:
    contents: write
```

**Cuidado:** Dalo solo al job que publica y no ejecutes código del proyecto en él. Un job que ejecuta pruebas necesita solo `read`.

**Aprende:** [Una release desde una etiqueta](../../modules/m06/release-from-a-tag/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idpermissions)

## packages: write

Permite que el job publique una imagen u otro paquete en el registry de GitHub.

**Sintaxis**

```yaml
permissions:
  packages: write
```

**Ejemplo**

```yaml
publish:
  needs: image
  if: github.ref == 'refs/heads/main'
  runs-on: ubuntu-latest
  timeout-minutes: 10
  permissions:
    packages: write
```

**Cuidado:** Al inicio del archivo, también llega al job que ejecuta código de pull requests. Consérvalo en el job que publica.

**Aprende:** [Publicar en un registry](../../modules/m05/publishing-to-a-registry/README.es.md) · [Documentación](https://docs.github.com/en/packages/managing-github-packages-using-github-actions-workflows/publishing-and-installing-a-package-with-github-actions)

## issues: write

Permite que el job cree, cambie y comente issues.

**Sintaxis**

```yaml
permissions:
  issues: write
```

**Ejemplo**

```yaml
report:
  needs: test
  if: ${{ failure() }}
  runs-on: ubuntu-latest
  timeout-minutes: 2
  permissions:
    issues: write
```

**Cuidado:** Esta lista reemplaza la general, así que este job ya no tiene `contents: read`. Si también hace un checkout, escribe los dos.

**Aprende:** [Permisos del token](../../modules/m04/token-permissions/README.es.md) · [Documentación](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token#modifying-the-permissions-for-the-github_token)

## id-token: write

Permite que el job pida a GitHub una identidad firmada, para recibir un acceso temporal en otro sistema.

**Sintaxis**

```yaml
permissions:
  id-token: write
```

**Ejemplo**

```yaml
attest:
  runs-on: ubuntu-latest
  timeout-minutes: 5
  permissions:
    contents: read
    id-token: write
    attestations: write
```

**Cuidado:** No permite que el job escriba en el repositorio. La protección es la condición en el otro sistema, que debe nombrar tu repositorio y la rama o el entorno.

**Aprende:** [Credenciales temporales](../../modules/m04/short-lived-credentials/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/security/oidc#workflow-permissions-for-the-requesting-the-oidc-token)

## attestations: write

Permite que el job guarde una declaración firmada sobre dónde se construyó un archivo o una imagen.

**Sintaxis**

```yaml
permissions:
  id-token: write
  attestations: write
```

**Ejemplo**

```yaml
permissions:
  contents: read
  id-token: write
  attestations: write
```

**Cuidado:** Necesita `id-token: write` al lado, para la firma. No des los dos a un job que ejecuta código de un pull request.

**Aprende:** [Atestaciones de procedencia](../../modules/m05/provenance-attestations/README.es.md) · [Documentación](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations#generating-build-provenance-for-binaries)

## permissions: {}

No da nada al token. Es lo correcto para un job que no lee el repositorio ni habla con GitHub.

**Sintaxis**

```yaml
permissions: {}
```

**Ejemplo**

```yaml
name: Title
on:
  pull_request:

permissions: {}
```

**Cuidado:** Lo opuesto, `write-all`, da todo y no debe aparecer en un workflow. Cuando falta un permiso, agrega ese, no todos.

**Aprende:** [Inyección de script](../../modules/m04/script-injection/README.es.md) · [Documentación](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions)

---

[Guía](../../docs/localized/README.es.md) · [Referencia](../README.es.md) · [Anterior: Archivos de entorno y comandos](../environment-files-and-commands/README.es.md) · [Siguiente: Actions comunes](../common-actions/README.es.md)
