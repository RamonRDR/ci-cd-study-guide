# Promover o mesmo artefato

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Levar um único artefato pelos ambientes sem construí-lo de novo

## Pré-requisitos

[Uma release a partir de uma tag](../release-from-a-tag/README.pt-BR.md).

## Conceitos

Uma versão costuma passar por mais de um ambiente: um lugar para experimentar, a homologação (staging), e depois a produção. Promover é pegar o que foi aprovado em um e usar no próximo. Se cada ambiente constrói o próprio pacote, a homologação aprova um arquivo e a produção recebe outro.

Dois builds do mesmo commit podem ser diferentes: uma biblioteca publicou uma versão nova entre eles, a imagem base mudou, a ferramenta de build foi atualizada. E o erro só aparece na produção, o lugar onde ninguém testou aquele arquivo.

Então separe o que é igual do que muda:

| Igual em todos os ambientes | Diferente em cada ambiente |
|---|---|
| O arquivo, conhecido pelo checksum | A porta e o endereço do banco |
| A imagem, conhecida pelo digest | As senhas |

O que muda entra por fora, por variáveis. Se você precisa abrir o pacote para mudar um endereço, ele não é mais o mesmo pacote.

## Exemplos

Este workflow constrói uma vez e usa o mesmo arquivo em dois jobs. Eles só representam os ambientes: cada um inicia o Stockline no próprio runner. O próximo módulo faz um deploy de verdade. Em uma branch nova, crie `.github/workflows/promotion.yml`:

```yaml
name: Promotion
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      checksum: ${{ steps.build.outputs.checksum }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package once
        id: build
        run: |
          python tools/package.py
          echo "checksum=$(cut -d ' ' -f 1 dist/SHA256SUMS)" >> "$GITHUB_OUTPUT"
      - uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: release
          path: dist
          if-no-files-found: error

  staging:
    needs: package
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8091"
      STOCKLINE_DB: staging.db
    steps:
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: It must be the package that was built
        env:
          CHECKSUM: ${{ needs.package.outputs.checksum }}
        run: echo "$CHECKSUM  dist/stockline.pyz" | sha256sum --check
      - name: Start it and ask for the version
        run: |
          python dist/stockline.pyz > server.log 2>&1 &
          curl -sS -f --retry 10 --retry-delay 1 --retry-connrefused "http://127.0.0.1:$STOCKLINE_PORT/version"
          echo

  production:
    needs: [package, staging]
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      STOCKLINE_PORT: "8092"
      STOCKLINE_DB: production.db
    steps:
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: release
          path: dist
      - name: It must be the package that was built
        env:
          CHECKSUM: ${{ needs.package.outputs.checksum }}
        run: echo "$CHECKSUM  dist/stockline.pyz" | sha256sum --check
      - name: Start it and ask for the version
        run: |
          python dist/stockline.pyz > server.log 2>&1 &
          curl -sS -f --retry 10 --retry-delay 1 --retry-connrefused "http://127.0.0.1:$STOCKLINE_PORT/version"
          echo
```

O checksum viaja como um output, separado do arquivo. Se alguém alterasse o artefato, o `SHA256SUMS` de dentro dele poderia ser alterado junto. O valor que veio do job, não.

## Resultados esperados

O workflow foi executado com o act, com o envio e o download do artefato trocados por uma cópia para uma pasta. Reduzido:

```text
[Promotion/package   ]   ::set-output:: checksum=c4caab741ccfe5b319589ee22222fa821d540c83846e9d3880aab6cd028b0390
[Promotion/staging   ]   | dist/stockline.pyz: OK
[Promotion/staging   ]   | {"version": "0.2.0"}
[Promotion/production]   | dist/stockline.pyz: OK
[Promotion/production]   | {"version": "0.2.0"}
```

Entre a homologação e a produção, só duas variáveis mudaram. O `curl` também pode mostrar uma conexão recusada antes da resposta: ele perguntou antes de o servidor estar pronto e tentou de novo.

## Erros comuns

Uma branch por ambiente, com um merge para promover: o merge cria outro commit e outro build. Um arquivo `config.production` dentro do pacote: o pacote passa a saber onde está, e a homologação nunca testa essa parte. Aprovar uma candidata chamada 0.3.0-rc.1 e depois construir a 0.3.0: o número está dentro do arquivo, então o segundo é um arquivo novo. Teste a própria 0.3.0, enquanto a release dela é um rascunho.

## Segurança

A homologação não deve ter as senhas nem os dados da produção, embora o arquivo seja o mesmo. É mais um motivo para manter a configuração fora: um pacote com uma senha dentro a entrega a todos que baixam o pacote.

## Atividade guiada

Parte um. Em `stockline-practice`, construa o pacote, acrescente um byte a ele e pergunte a versão. Preveja antes: ele ainda roda, e que versão ele diz?

```bash
python tools/package.py
python -c "open('dist/stockline.pyz', 'ab').write(b'x')"
python dist/stockline.pyz --version
```

Depois compare o checksum. No Bash:

```bash
cd dist
sha256sum --check SHA256SUMS
cd ..
```

No PowerShell, compare os dois valores com os olhos:

```powershell
(Get-FileHash dist/stockline.pyz).Hash.ToLower()
Get-Content dist/SHA256SUMS
```

Parte dois. `practice/m06/promoting-the-same-artifact/start/promotion.yml` se parece com o exemplo. Na pasta do guia:

```bash
python practice/check.py m06/promoting-the-same-artifact
```

```text
Checking practice/m06/promoting-the-same-artifact/start/promotion.yml
problem: jobs.package.outputs.checksum: expected ${{ steps.build.outputs.checksum }}, found (nothing)
problem: jobs.production.needs: expected ["package", "staging"], found package
problem: jobs.staging.steps.2.env.CHECKSUM: expected ${{ needs.package.outputs.checksum }}, found (nothing)
problem: jobs.production.steps.1.uses: expected actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333, found actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1
problem: jobs.production.steps.2.env.CHECKSUM: expected ${{ needs.package.outputs.checksum }}, found (nothing)
problem: jobs.production.steps.2.run: expected echo "$CHECKSUM  dist/stockline.pyz" | sha256sum --check, found python tools/package.py
Result: 6 problem(s).
```

Suponha que a homologação falhe. O que acontece com a produção? E qual arquivo a produção executa? Conserte o arquivo e compare com a [resposta](../answers/README.pt-BR.md#promover-o-mesmo-artefato).

## Resumo

Construa uma vez, identifique o arquivo pelo checksum ou a imagem pelo digest e dê a cada ambiente só a configuração dele. Promover é escolher onde esse mesmo arquivo vai rodar em seguida.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Uma release a partir de uma tag](../release-from-a-tag/README.pt-BR.md) · [Próxima: Releases que podem ser repetidas](../repeatable-releases/README.pt-BR.md)
