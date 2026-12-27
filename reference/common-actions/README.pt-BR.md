# Actions comuns

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

As actions que este guia usa, cada uma com o commit, as principais entradas e o limite.

## actions/checkout

Traz o código do repositório para a máquina do job.

**Sintaxe**

```yaml
- uses: actions/checkout@SHA
  with:
    persist-credentials: false
    fetch-depth: NUMBER
```

**Exemplo**

```yaml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
  with:
    persist-credentials: false
```

**Cuidado:** Por padrão, ela deixa o token configurado para o Git; `persist-credentials: false` evita isso. Ela também traz só um commit, e `fetch-depth: 0` traz o histórico inteiro.

**Aprenda:** [Usar actions](../../modules/m01/using-actions/README.pt-BR.md) · [Documentação](https://github.com/actions/checkout/blob/v7.0.1/README.md#usage)

## actions/setup-python

Instala uma versão do Python e pode guardar os downloads do pip em um cache.

**Sintaxe**

```yaml
- uses: actions/setup-python@SHA
  with:
    python-version: "VERSION"
```

**Exemplo**

```yaml
- uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
  with:
    python-version: "3.12"
    cache: pip
    cache-dependency-path: requirements/dev.txt
```

**Cuidado:** Escreva `python-version` com hífen e a versão entre aspas. Com sublinhado, a action só avisa e usa o Python da imagem.

**Aprenda:** [Usar actions](../../modules/m01/using-actions/README.pt-BR.md) · [Documentação](https://github.com/actions/setup-python/blob/v7.1.0/README.md#basic-usage)

## actions/cache

Guarda arquivos entre execuções com uma chave, para ganhar tempo. Serve para ferramentas cuja action de instalação não tem cache próprio.

**Sintaxe**

```yaml
- uses: actions/cache@SHA
  with:
    path: FOLDER
    key: NAME-${{ hashFiles('FILE') }}
```

**Exemplo**

```yaml
- uses: actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0
  with:
    path: .ruff_cache
    key: ruff-${{ runner.os }}-${{ hashFiles('requirements/dev.txt', 'app/**') }}
```

**Cuidado:** Um cache salvo nunca muda, então uma chave fixa mantém arquivos antigos. Se você apagar todos os caches, o resultado deve ser o mesmo, só mais tarde.

**Aprenda:** [Cache de dependências](../../modules/m03/caching-dependencies/README.pt-BR.md) · [Documentação](https://github.com/actions/cache/blob/v6.1.0/README.md#usage)

## actions/upload-artifact

Envia arquivos do job para o GitHub, para os próximos jobs ou para pessoas.

**Sintaxe**

```yaml
- uses: actions/upload-artifact@SHA
  with:
    name: NAME
    path: PATH
```

**Exemplo**

```yaml
- name: Keep the package
  uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
  with:
    name: stockline
    path: dist
    if-no-files-found: error
    retention-days: 7
```

**Cuidado:** Qualquer pessoa conectada ao GitHub pode baixar os artefatos de um repositório público. Envie uma pasta, nunca o projeto inteiro.

**Aprenda:** [O que guardar de uma execução](../../modules/m05/what-to-keep/README.pt-BR.md) · [Documentação](https://github.com/actions/upload-artifact/blob/v7.0.2/README.md#usage)

## actions/download-artifact

Traz um artefato da mesma execução para este job, para que ele use o arquivo que já foi construído.

**Sintaxe**

```yaml
- uses: actions/download-artifact@SHA
  with:
    name: NAME
    path: FOLDER
```

**Exemplo**

```yaml
- name: Bring the package
  uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
  with:
    name: stockline
    path: dist
```

**Cuidado:** O job precisa de `needs`, senão o artefato pode ainda não existir. Sem `path`, os arquivos vão para a raiz do workspace.

**Aprenda:** [Compartilhar artefatos entre jobs](../../modules/m05/sharing-artifacts/README.pt-BR.md) · [Documentação](https://github.com/actions/download-artifact/blob/v8.0.2/README.md#usage)

## actions/attest

Assina uma declaração que diz qual workflow, repositório e commit produziu um arquivo.

**Sintaxe**

```yaml
- uses: actions/attest@SHA
  with:
    subject-path: FILE
```

**Exemplo**

```yaml
- name: Sign where it came from
  uses: actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6 # v4.2.2
  with:
    subject-path: dist/stockline.pyz
```

**Cuidado:** O job precisa de `id-token: write` e `attestations: write`. A assinatura prova a origem, não que o programa está correto.

**Aprenda:** [Atestados de origem](../../modules/m05/provenance-attestations/README.pt-BR.md) · [Documentação](https://github.com/actions/attest/blob/v4.2.2/README.md#usage)

## ./.github/actions/NAME

Executa uma action que fica no seu próprio repositório, para não repetir as mesmas etapas em vários jobs.

**Sintaxe**

```yaml
- uses: ./.github/actions/NAME
  with:
    INPUT: VALUE
```

**Exemplo**

```yaml
steps:
  - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
    with:
      persist-credentials: false
  - uses: ./.github/actions/python-packages
    with:
      requirements: requirements/dev.txt
```

**Cuidado:** O caminho é lido na máquina do job, então o checkout precisa vir antes. No `action.yml` dela, cada `run` precisa de um `shell`. Em dezembro de 2026, o GitHub também tem a forma `$/`, que não precisa de checkout; este guia usa `./`.

**Aprenda:** [Actions compostas](../../modules/m08/composite-actions/README.pt-BR.md) · [Documentação](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#example-using-an-action-in-the-same-repository-as-the-workflow)

---

[Guia](../../docs/localized/README.pt-BR.md) · [Referência](../README.pt-BR.md) · [Anterior: Permissões](../permissions/README.pt-BR.md) · [Próxima: Artefatos, cache e pacotes](../artifacts-cache-and-packages/README.pt-BR.md)
