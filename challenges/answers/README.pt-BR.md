# Desafios: respostas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## 1. A branch de release esquecida

[`release-branches.yml`](../../practice/m11/a-forgotten-release-branch/answer/release-branches.yml)

```yaml
name: Release branches
on:
  push:
    branches: [main, "release/**"]
    paths-ignore: ["**.md"]
  pull_request:
    branches: [main, "release/**"]

permissions:
  contents: read

jobs:
  package:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -W error -m unittest discover -s tests
      - name: Build the package
        run: python tools/package.py
      - name: Run the package from its own folder
        working-directory: dist
        run: python stockline.pyz --version
```

Em um filtro, `*` para na barra, então `release*` aceita `release-old` e nunca `release/0.2`. `**` atravessa a barra. Uma lista de `paths` só com exclusões não inclui nada, e nenhum push combina: use `paths-ignore`. O pull request tinha só `main`, e não deve ter filtro de caminhos, porque um check obrigatório que nunca inicia bloqueia o merge para sempre.

A última etapa é outro assunto. Cada `run` começa na raiz do repositório, então o `cd dist` da etapa anterior se perde, e `working-directory` resolve. Esse é o único defeito com um log vermelho. Os outros se percebem por uma ausência: abra a aba Actions e procure a execução que deveria existir.

O verificador compara os nomes e não conhece as suas branches. Prove um filtro com um push que deve iniciar o workflow e outro que não deve.

## 2. Os números que somem

[`size.yml`](../../practice/m11/numbers-that-disappear/answer/size.yml)

```yaml
name: Size
on:
  pull_request:

permissions:
  contents: read

jobs:
  size:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    env:
      LIMIT: "150"
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Count the lines
        id: count
        run: |
          total="$(cat app/*.py | wc -l)"
          if [ "$total" -gt "$LIMIT" ]; then big=true; else big=false; fi
          echo "total=$total" >> "$GITHUB_OUTPUT"
          echo "big=$big" >> "$GITHUB_OUTPUT"
      - name: Show the size
        env:
          TOTAL: ${{ steps.count.outputs.total }}
        run: echo "Stockline has $TOTAL lines, and the limit is $LIMIT" >> "$GITHUB_STEP_SUMMARY"
      - name: Warn the reviewer
        if: steps.count.outputs.big == 'true'
        run: echo "::warning title=Size::Stockline passed the limit of $LIMIT lines"
```

São quatro erros pequenos, e todos terminam com um texto vazio e uma etapa verde. `LIMIT` pertencia à etapa do resumo, então a comparação não recebeu nada. O Bash escreveu `integer expression expected` no log, e dentro de um `if` isso é só um "não". O segundo output usou um só `>` e apagou `total`. O resumo lia `$total`, variável de um shell que já tinha terminado. E um output é sempre texto: `'true'` não é igual ao booleano `true`, então o aviso nunca poderia rodar.

Você percebe lendo o resumo como uma pessoa leria: dois espaços no meio de uma frase são um valor vazio. Depois, siga o valor de volta até a etapa que o criou.

O verificador não sabe se 150 é um bom limite, nem se linhas são uma boa medida. Com o act, o arquivo consertado mostrou 165 e o aviso.

## 3. Jobs fora de ordem

[`candidate.yml`](../../practice/m11/jobs-out-of-order/answer/candidate.yml)

```yaml
name: Candidate
on:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      number: ${{ steps.read.outputs.number }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Read the version
        id: read
        run: echo "number=$(python3 -c 'import app; print(app.__version__)')" >> "$GITHUB_OUTPUT"

  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Run the tests
        run: python -W error -m unittest discover -s tests

  package:
    needs: [version, test]
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Build the package
        run: python tools/package.py
      - name: The package must say the version of the code
        env:
          NUMBER: ${{ needs.version.outputs.number }}
        run: python dist/stockline.pyz --version | grep -x -F "stockline $NUMBER"

  warn:
    needs: [version, test, package]
    if: ${{ failure() }}
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Say what happened to each job
        env:
          VERSION: ${{ needs.version.result }}
          TEST: ${{ needs.test.result }}
          PACKAGE: ${{ needs.package.result }}
        run: echo "No candidate today. version $VERSION, test $TEST, package $PACKAGE" >> "$GITHUB_STEP_SUMMARY"
```

`package` esperava só por `version`, então um teste com falha não o parava. `warn` conhecia só `package`, e a condição não tinha função de status. Sem uma, o GitHub também exige que todos os jobs necessários tenham passado, então "rode quando falhou" nunca seria verdade. `failure()` substitui essa regra, e os três nomes em `needs` deixam o job ler cada resultado.

A versão tinha dois erros que protegiam um ao outro. O output lia uma etapa chamada `version`, cujo `id` é `read`, então o número ficava vazio. E `grep -F "stockline "` aceita qualquer versão. Com `-x`, a linha inteira precisa ser igual, e um número vazio fica vermelho. O actionlint acha o primeiro erro, não o segundo.

Para ver, plante um teste com falha em uma branch. O verificador lê só o texto: ele não sabe se alguém abre o resumo, então um time real também precisa de um aviso que chegue.

## 4. Cobertura na ordem errada

[`coverage.yml`](../../practice/m11/coverage-in-the-wrong-order/answer/coverage.yml)

```yaml
name: Coverage
on:
  pull_request:

permissions:
  contents: read

jobs:
  coverage:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/dev.txt
      - name: Measure while the tests run
        run: python -W error -m coverage run --source app -m unittest discover -s tests
      - name: Show the table
        run: python -m coverage report --format=markdown >> "$GITHUB_STEP_SUMMARY"
      - name: Require the minimum
        run: python -m coverage report --fail-under=80
```

A ordem era o problema principal. `setup-python` vinha depois da instalação, então o pacote foi para o Python da imagem e as etapas seguintes usaram outro. Isso dá uma instalação verde e `No module named coverage`. E o mínimo vinha antes da tabela: quando ele falha, a etapa seguinte não roda, e a tabela some justamente quando alguém precisa dela.

`--source tests` media os próprios testes. Quase toda linha de um teste roda, então o número é alto e não diz nada sobre o programa. `dev.in` tem versões sem hashes; o pipeline instala a partir de `dev.txt`.

Você percebe a origem errada lendo os nomes na tabela, não o total. Com o act, o arquivo consertado deu 86%. O verificador não sabe dizer se 80 é um bom mínimo, nem se os testes que rodam essas linhas olham os resultados.

## 5. Um nome para três artefatos

[`versions.yml`](../../practice/m11/one-name-for-three-artifacts/answer/versions.yml)

```yaml
name: Versions
on:
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    strategy:
      fail-fast: false
      matrix:
        python: ["3.12", "3.13", "3.14"]
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: ${{ matrix.python }}
      - name: Run the tests and keep the text
        shell: bash
        env:
          PYTHON: ${{ matrix.python }}
        run: |
          mkdir results
          python -W error -m unittest discover -s tests 2>&1 | tee "results/python-$PYTHON.txt"
      - name: Send the text of this version
        if: ${{ !cancelled() }}
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: result-${{ matrix.python }}
          path: results
          if-no-files-found: error
          retention-days: 3

  table:
    needs: test
    if: ${{ !cancelled() }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Bring the texts of all versions
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          pattern: result-*
          path: results
          merge-multiple: true
      - name: Show the last line of each one
        run: |
          for file in results/*.txt; do
            echo "- $(basename "$file" .txt): $(tail -n 1 "$file")" >> "$GITHUB_STEP_SUMMARY"
          done
```

Uma matriz multiplica a etapa que envia, e o nome de um artefato precisa ser único em uma execução, então o segundo job que envia `result` falha. Pôr a versão no nome resolve isso e cria o problema seguinte: com `merge-multiple`, três arquivos chamados `python.txt` caem em uma pasta e só um sobrevive. O arquivo também precisa da versão.

A outra metade é sobre os dias ruins. `fail-fast` cancela as versões que você queria comparar, e o `success()` padrão pula o envio e a tabela. `${{ !cancelled() }}` guarda a evidência e não muda a cor: o `pipefail`, que vem de `shell: bash`, ainda deixa a etapa vermelha.

Na revisão, pergunte sobre toda matriz: o que cada job escreve, e com que nome? O verificador não vê os arquivos chegarem. As etapas foram executadas aqui uma a uma, mas não o envio, que o act não completa. O conflito está descrito no README da action.

## 6. O cache que nunca está pronto

[`wheels.yml`](../../practice/m11/a-cache-that-is-never-ready/answer/wheels.yml)

```yaml
name: Wheels
on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  driver:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
      - name: Look for the packages of this list
        id: wheels
        uses: actions/cache@55cc8345863c7cc4c66a329aec7e433d2d1c52a9 # v6.1.0
        with:
          path: wheels
          key: wheels-${{ runner.os }}-3.12-${{ hashFiles('requirements/postgres.txt') }}
      - name: Download them if this exact list was not kept
        if: steps.wheels.outputs.cache-hit != 'true'
        run: python -m pip download --require-hashes -r requirements/postgres.txt --dest wheels
      - name: Install without the network
        run: python -m pip install --no-index --find-links wheels --require-hashes -r requirements/postgres.txt
      - name: Load the driver
        run: python -c "import psycopg; print(psycopg.__version__)"
```

`cache-hit` tem três valores, não dois: `true` para a chave exata, `false` quando `restore-keys` achou uma parecida, e um texto vazio quando nada foi encontrado. Com `== 'false'`, a primeira execução pula o download e não há nada para instalar. `!= 'true'` cobre os dois casos.

A chave com `github.sha` é nova a cada commit, então ela salva uma cópia que nenhum outro commit usa. A chave precisa mudar quando o conteúdo precisa mudar, e aqui isso é a lista. O `path` apontava para a pasta do pip, que este job não preenche. E sem `--require-hashes`, a instalação confiava em qualquer coisa que viesse do cache.

Leia no log a linha `Cache not found for input keys` e compare a chave de duas execuções. Com o act, a segunda execução do arquivo consertado achou o cache e pulou o download. O verificador não mede se esse cache economiza tempo com uma lista tão pequena.

## 7. Atualizações que ninguém lê

[`dependabot.yml`](../../practice/m11/updates-nobody-reads/answer/dependabot.yml)

```yaml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
      day: monday
    cooldown:
      default-days: 7
    groups:
      actions:
        patterns: ["*"]
  - package-ecosystem: pip
    directory: /requirements
    schedule:
      interval: weekly
      day: monday
    cooldown:
      default-days: 7
    open-pull-requests-limit: 2
    groups:
      tools:
        patterns: [ruff, coverage]
  - package-ecosystem: docker
    directory: /
    schedule:
      interval: weekly
      day: monday
    cooldown:
      default-days: 7
```

Dois desses erros fazem barulho, e os outros fazem silêncio. `daily` sem grupo enche a lista de pull requests, e uma lista que ninguém lê não protege ninguém. O silêncio é pior: `directory` tinha um caminho de outro repositório, `open-pull-requests-limit: 0` desliga as atualizações de versão, e a imagem não tinha entrada. Nenhum workflow fica vermelho por causa deles.

O grupo com `"*"` juntaria o driver com as ferramentas. Um linter novo e um driver novo trazem riscos diferentes, então merecem decisões separadas. Sem `cooldown`, os pacotes esperariam só o padrão, 3 dias em dezembro de 2026.

Para perceber o silêncio, pergunte quando chegou o último pull request de cada tipo. O log do Dependabot, no grafo de dependências do repositório, diz o que ele olhou. O verificador compara valores e não conhece as suas pastas. Este arquivo foi comparado com a documentação, porque o Dependabot roda apenas no GitHub.

## 8. Uma action e quem a usa

[`action.yml`](../../practice/m11/an-action-and-its-caller/answer/action.yml)

```yaml
name: Python and packages
description: Install Python and the exact packages of one list
inputs:
  list:
    description: File of the folder requirements, without .txt
    required: true
runs:
  using: composite
  steps:
    - name: Refuse a list that does not exist
      shell: bash
      env:
        LIST: ${{ inputs.list }}
      run: |
        if [ ! -f "requirements/$LIST.txt" ]; then
          echo "::error::There is no list '$LIST' in the folder requirements"
          exit 1
        fi
    - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
      with:
        python-version: "3.12"
        cache: pip
        cache-dependency-path: requirements/${{ inputs.list }}.txt
    - name: Install the exact packages
      shell: bash
      env:
        LIST: ${{ inputs.list }}
      run: python -m pip install --require-hashes -r "requirements/$LIST.txt"
```

[`quality.yml`](../../practice/m11/an-action-and-its-caller/answer/quality.yml)

```yaml
name: Quality
on:
  pull_request:

permissions:
  contents: read

jobs:
  lint:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: ./.github/actions/packages # zizmor: ignore[self-repository]
        with:
          list: dev
      - name: Look for errors
        run: ruff check

  driver:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: ./.github/actions/packages # zizmor: ignore[self-repository]
        with:
          list: postgres
      - name: Load the driver
        run: python -c "import psycopg; print(psycopg.__version__)"
```

Os dois arquivos tinham erros que pareciam um só. Em quem chama, `lint` usava a action antes do checkout, então a pasta `.github` ainda não existia, e `driver` enviava `packages`, uma entrada que ninguém declarou. O GitHub dá só um aviso para uma entrada desconhecida. Na action, `INPUT_LIST` existe para actions escritas em JavaScript ou Docker; uma composta não recebe nada sozinha, então o valor vai por `env`. `required: true` também não para nada, e `::error` só escreve, então `exit 1` é necessário.

O último `run` não tinha `shell`, e o cache usava `dev.txt` para todas as listas, então uma mudança em `postgres.txt` nunca daria uma chave nova.

Teste uma action como uma função: com um valor bom, um errado e nenhum. O verificador lê cada arquivo contra o que espera dele e não chama um a partir do outro. Com o act, os dois jobs dos arquivos consertados passaram.

## 9. Os dois lados de uma chamada

[`database-check.yml`](../../practice/m11/both-sides-of-a-call/answer/database-check.yml)

```yaml
name: Database check
on:
  workflow_call:
    inputs:
      python-version:
        description: Python that runs the tests
        type: string
        required: true
    outputs:
      server:
        description: Version of the server that answered
        value: ${{ jobs.database.outputs.server }}

permissions:
  contents: read

jobs:
  database:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      server: ${{ steps.server.outputs.server }}
    services:
      db:
        image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
        env:
          POSTGRES_PASSWORD: only-for-this-test
        ports:
          - "5432:5432"
        options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
    env:
      STOCKLINE_TEST_DB: postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: ${{ inputs.python-version }}
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/postgres.txt
      - name: Run the PostgreSQL tests
        run: python -W error -m unittest discover -s tests_postgres
      - name: Ask the server for its version
        id: server
        run: echo "server=$(python -c 'import os, psycopg; print(psycopg.connect(os.environ["STOCKLINE_TEST_DB"]).info.server_version)')" >> "$GITHUB_OUTPUT"
```

[`candidate.yml`](../../practice/m11/both-sides-of-a-call/answer/candidate.yml)

```yaml
name: Candidate database
on:
  push:
    branches: ["release/**"]

permissions:
  contents: read

jobs:
  database:
    strategy:
      fail-fast: false
      matrix:
        python: ["3.12", "3.14"]
    uses: ./.github/workflows/database-check.yml # zizmor: ignore[self-repository]
    with:
      python-version: ${{ matrix.python }}

  report:
    needs: database
    runs-on: ubuntu-latest
    timeout-minutes: 2
    steps:
      - name: Record the server
        env:
          SERVER: ${{ needs.database.outputs.server }}
        run: echo "The tests passed on PostgreSQL $SERVER" >> "$GITHUB_STEP_SUMMARY"
```

O arquivo chamado tinha uma entrada sem `type`, pedia `contents: write` embora quem chama dê só `read`, e tentava publicar um valor de `steps`. Um output sobe um nível de cada vez: etapa, job, chamada, e depois `needs.database.outputs`. Se falta um nível, o relatório escreve um texto vazio.

Do outro lado, `env` não é aceito junto de `uses`, e também não chegaria. A resposta para uma permissão recusada é baixar o arquivo chamado, não aumentar quem chama: ele só lê.

A verificação de saúde que faltava é a que uma execução verde esconde, porque a instalação costuma dar tempo ao servidor. Com uma matriz, todas as chamadas escrevem no mesmo output e a última vence; aqui as duas usam o mesmo servidor. Com o act, uma versão de cada vez, os testes passaram e o resumo mostrou o servidor. O verificador não prova que o GitHub aceita os dois arquivos.

## 10. Uma tag para a correção mais nova

[`short-tag.yml`](../../practice/m11/a-tag-for-the-newest-correction/answer/short-tag.yml)

```yaml
name: Short tag
on:
  release:
    types: [published]

permissions:
  contents: read

concurrency:
  group: stockline-short-tag
  cancel-in-progress: false

jobs:
  version:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      image: ${{ steps.names.outputs.image }}
      short: ${{ steps.names.outputs.short }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: The tag, the code and the changelog must agree
        env:
          TAG: ${{ github.event.release.tag_name }}
        run: python3 tools/check_release.py "$TAG"
      - name: Prepare the two names
        id: names
        env:
          TAG: ${{ github.event.release.tag_name }}
        run: |
          number="${TAG#v}"
          echo "image=ghcr.io/${GITHUB_REPOSITORY,,}" >> "$GITHUB_OUTPUT"
          echo "short=${number%.*}" >> "$GITHUB_OUTPUT"

  tag:
    needs: version
    if: ${{ !github.event.release.prerelease }}
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      packages: write
    env:
      IMAGE: ${{ needs.version.outputs.image }}
      SHORT: ${{ needs.version.outputs.short }}
    steps:
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Give the short tag to the image of this commit
        run: docker buildx imagetools create --prefer-index=false --tag "$IMAGE:$SHORT" "$IMAGE:$GITHUB_SHA"
      - name: Both names must have one digest
        run: |
          commit="$(docker buildx imagetools inspect "$IMAGE:$GITHUB_SHA" --format '{{.Manifest.Digest}}')"
          short="$(docker buildx imagetools inspect "$IMAGE:$SHORT" --format '{{.Manifest.Digest}}')"
          echo "$SHORT is $short" >> "$GITHUB_STEP_SUMMARY"
          test "$commit" = "$short"
```

O GitHub não envia `created` para um rascunho, e o pipeline deste projeto cria rascunhos, então o evento precisa ser `published`. A condição tinha o erro oposto ao dos outputs: aqui `prerelease` é um booleano de verdade, e comparado com o texto `'false'` nunca é igual. O nome de uma tag é texto de fora, então vai por `env`.

O erro sério é o build. Um segundo build do mesmo commit pode ser outra imagem. `docker buildx imagetools create` dá um nome novo ao que já existe. Para uma imagem de uma só plataforma, ele cria uma lista em volta dela, com outro digest, a não ser que você acrescente `--prefer-index=false`. A última etapa compara os dois digests. Em um registry local, eles só foram iguais com essa opção.

O verificador não vê a ordem das releases: se a v0.2.1 for publicada depois da v0.2.2, a tag volta para trás. Ele também não vê quem publicou. Se um workflow publica com `GITHUB_TOKEN`, este evento não inicia nada.

## 11. Um local de cada vez

[`sites.yml`](../../practice/m11/one-site-at-a-time/answer/sites.yml)

```yaml
name: Sites
on:
  workflow_dispatch:

permissions:
  contents: read

jobs:
  image:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      packages: read
    outputs:
      image: ${{ steps.digest.outputs.image }}
    steps:
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Read the digest once for every site
        id: digest
        run: |
          name="ghcr.io/${GITHUB_REPOSITORY,,}"
          digest="$(docker buildx imagetools inspect "$name:$GITHUB_SHA" --format '{{.Manifest.Digest}}')"
          echo "image=$name@$digest" >> "$GITHUB_OUTPUT"

  deploy:
    needs: image
    runs-on: ubuntu-latest
    timeout-minutes: 10
    strategy:
      fail-fast: true
      max-parallel: 1
      matrix:
        site: [north, south]
    permissions:
      contents: read
      packages: read
    environment: ${{ matrix.site }}
    concurrency:
      group: stockline-${{ matrix.site }}
      cancel-in-progress: false
    env:
      STOCKLINE_IMAGE: ${{ needs.image.outputs.image }}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Log in to the registry
        env:
          TOKEN: ${{ github.token }}
        run: echo "$TOKEN" | docker login ghcr.io --username "$GITHUB_ACTOR" --password-stdin
      - name: Put the image to run
        run: docker compose up --detach --wait --wait-timeout 60
      - name: Check it from outside
        run: |
          version="$(python3 -c 'import app; print(app.__version__)')"
          python3 tools/check_deployment.py http://127.0.0.1:8090 "$version"
      - name: Show the log of the container
        if: failure()
        run: docker compose logs
      - name: Remove the container and its data
        if: always()
        run: docker compose down --volumes
```

Cada acidente tem a sua linha. Uma matriz roda os jobs juntos, então os dois locais receberam a imagem ruim; `max-parallel: 1` com `fail-fast` faz do norte o teste do sul. Um grupo compartilhado com `cancel-in-progress: true` deixava o segundo job da mesma matriz cancelar o primeiro. E cada local pedia `:main` sozinho, em um momento diferente; agora o digest é lido uma vez e viaja como output.

`environment: production` para os dois daria uma regra de aprovação, um conjunto de segredos e um histórico para dois lugares. A verificação que faltava explica por que ninguém parou depois do norte: um container que inicia ainda pode ser inútil.

O arquivo inicial fica verde em um dia calmo, então procure isso na revisão, com a pergunta "o que acontece se isto parar no meio?". As etapas do deploy foram executadas aqui com um registry local e o Compose. A ordem dos locais e as aprovações vêm da documentação, e o verificador não prova nenhuma das duas.

## 12. Um comentário para um fork

[`measure.yml`](../../practice/m11/a-comment-for-a-fork/answer/measure.yml)

```yaml
name: Measure
on:
  pull_request:

permissions:
  contents: read

jobs:
  measure:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - name: Write the number of the pull request and the size
        env:
          NUMBER: ${{ github.event.pull_request.number }}
        run: |
          mkdir facts
          echo "$NUMBER:$(cat app/*.py | wc -l)" > facts/size
      - name: Send the file to the other workflow
        uses: actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2
        with:
          name: facts
          path: facts
          if-no-files-found: error
          retention-days: 1
```

[`comment.yml`](../../practice/m11/a-comment-for-a-fork/answer/comment.yml)

```yaml
name: Comment
on:
  workflow_run: # zizmor: ignore[dangerous-triggers] runs no code of the pull request, only reads two numbers
    workflows: [Measure]
    types: [completed]

permissions: {}

jobs:
  comment:
    if: github.event.workflow_run.conclusion == 'success'
    runs-on: ubuntu-latest
    timeout-minutes: 5
    permissions:
      actions: read
      pull-requests: write
    steps:
      - name: Bring the file
        uses: actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2
        with:
          name: facts
          path: facts
          run-id: ${{ github.event.workflow_run.id }}
          github-token: ${{ github.token }}
      - name: Accept only numbers
        run: |
          [[ "$(cat facts/size)" =~ ^[0-9]{1,9}:[0-9]{1,9}$ ]]
      - name: Comment in the pull request
        env:
          GH_TOKEN: ${{ github.token }}
        run: |
          IFS=: read -r number total < facts/size
          gh pr comment "$number" --repo "$GITHUB_REPOSITORY" --body "With this change, Stockline has $total lines."
```

`workflow_run` tem um token que escreve, e o arquivo baixava o código do pull request ao lado desse token, com `contents: write`. Este job precisa de dados, não de código.

Ele nunca iniciava porque `workflows` pede o `name`, não o arquivo. Sem `run-id` e o token, o download procura só na própria execução. O primeiro arquivo enviava a pasta inteira, e a permissão de escrita dele nunca chega a um fork, então só acrescentava risco para as branches do repositório.

O artefato foi escrito por um job que rodou o código de uma pessoa desconhecida, então trate-o como a carta de uma pessoa desconhecida. As duas âncoras, `^` e `$`, importam: sem elas, passa qualquer texto que contenha os números. Quem escreveu ainda pode mentir e escolher outro número de pull request. Então o seu comentário aparece no lugar errado. Para perceber esse tipo de arquivo, procure um checkout junto de `workflow_run`. O verificador não vê uma mentira, e os dois arquivos não rodaram no GitHub.

---

[Guia](../../docs/localized/README.pt-BR.md) · [Voltar para os enunciados](../../challenges/README.pt-BR.md)
