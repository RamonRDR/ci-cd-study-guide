# Desafíos: respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## 1. La rama de release olvidada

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

En un filtro, `*` se detiene en la barra, así que `release*` acepta `release-old` y nunca `release/0.2`. `**` la atraviesa. Una lista de `paths` solo con exclusiones no incluye nada, y ningún push coincide: usa `paths-ignore`. El pull request tenía solo `main`, y no debe tener filtro de rutas, porque un check obligatorio que nunca se inicia bloquea el merge para siempre.

El último paso es otro asunto. Cada `run` empieza en la raíz del repositorio, así que el `cd dist` del paso anterior se pierde, y `working-directory` lo resuelve. Ese es el único defecto con un log en rojo. Los demás se notan por una ausencia: abre la pestaña Actions y busca la ejecución que debería existir.

El verificador compara los nombres y no conoce tus ramas. Demuestra un filtro con un push que debe iniciar el workflow y otro que no debe.

## 2. Los números que desaparecen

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

Son cuatro errores pequeños, y todos terminan con un texto vacío y un paso en verde. `LIMIT` pertenecía al paso del resumen, así que la comparación no recibió nada. Bash escribió `integer expression expected` en el log, y dentro de un `if` eso es solo un "no". El segundo output usó un solo `>` y borró `total`. El resumen leía `$total`, una variable de un shell que ya había terminado. Y un output siempre es texto: `'true'` no es igual al booleano `true`, así que el aviso nunca podía ejecutarse.

Lo notas leyendo el resumen como lo leería una persona: dos espacios en medio de una frase son un valor vacío. Después, sigue el valor hacia atrás hasta el paso que lo creó.

El verificador no sabe si 150 es un buen límite, ni si las líneas son una buena medida. Con act, el archivo reparado mostró 165 y el aviso.

## 3. Jobs fuera de orden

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

`package` esperaba solo a `version`, así que una prueba fallida no lo detenía. `warn` conocía solo a `package`, y su condición no tenía función de estado. Sin una, GitHub también exige que todos los jobs necesarios hayan pasado, así que "ejecútate cuando falló" nunca podía ser verdad. `failure()` reemplaza esa regla, y los tres nombres en `needs` dejan que el job lea cada resultado.

La versión tenía dos errores que se protegían entre sí. El output leía un paso llamado `version`, cuyo `id` es `read`, así que el número quedaba vacío. Y `grep -F "stockline "` acepta cualquier versión. Con `-x`, la línea entera debe ser igual, y un número vacío queda en rojo. actionlint encuentra el primer error, no el segundo.

Para verlo, planta una prueba fallida en una rama. El verificador lee solo el texto: no sabe si alguien abre el resumen, así que un equipo real también necesita un aviso que llegue.

## 4. Cobertura en el orden equivocado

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

El orden era el problema principal. `setup-python` venía después de la instalación, así que el paquete fue al Python de la imagen y los pasos siguientes usaron otro. Eso da una instalación en verde y `No module named coverage`. Y el mínimo venía antes de la tabla: cuando falla, el paso siguiente no se ejecuta, y la tabla desaparece justo cuando alguien la necesita.

`--source tests` medía las propias pruebas. Casi toda línea de una prueba se ejecuta, así que el número es alto y no dice nada del programa. `dev.in` tiene versiones sin hashes; el pipeline instala desde `dev.txt`.

Notas el origen equivocado leyendo los nombres en la tabla, no el total. Con act, el archivo reparado dio 86%. El verificador no puede decir si 80 es un buen mínimo, ni si las pruebas que ejecutan esas líneas miran los resultados.

## 5. Un nombre para tres artefactos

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

Una matriz multiplica el paso que envía, y el nombre de un artefacto debe ser único en una ejecución, así que el segundo job que envía `result` falla. Poner la versión en el nombre resuelve eso y crea el problema siguiente: con `merge-multiple`, tres archivos llamados `python.txt` caen en una carpeta y solo uno sobrevive. El archivo también necesita la versión.

La otra mitad trata de los días malos. `fail-fast` cancela las versiones que querías comparar, y el `success()` predeterminado omite el envío y la tabla. `${{ !cancelled() }}` guarda la evidencia y no cambia el color: el `pipefail`, que viene de `shell: bash`, todavía deja el paso en rojo.

En la revisión, pregunta por cada matriz: ¿qué escribe cada job, y con qué nombre? El verificador no ve llegar los archivos. Los pasos se ejecutaron aquí uno por uno, pero no el envío, que act no completa. El conflicto está descrito en el README de la action.

## 6. La caché que nunca está lista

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

`cache-hit` tiene tres valores, no dos: `true` para la clave exacta, `false` cuando `restore-keys` encontró una parecida, y un texto vacío cuando no se encontró nada. Con `== 'false'`, la primera ejecución omite la descarga y no hay nada para instalar. `!= 'true'` cubre los dos casos.

La clave con `github.sha` es nueva en cada commit, así que guarda una copia que ningún otro commit usa. La clave debe cambiar cuando el contenido debe cambiar, y aquí eso es la lista. El `path` apuntaba a la carpeta de pip, que este job no llena. Y sin `--require-hashes`, la instalación confiaba en cualquier cosa que viniera de la caché.

Lee en el log la línea `Cache not found for input keys` y compara la clave de dos ejecuciones. Con act, la segunda ejecución del archivo reparado encontró la caché y omitió la descarga. El verificador no mide si esta caché ahorra tiempo con una lista tan pequeña.

## 7. Actualizaciones que nadie lee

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

Dos de estos errores hacen ruido, y los demás hacen silencio. `daily` sin grupo llena la lista de pull requests, y una lista que nadie lee no protege a nadie. El silencio es peor: `directory` tenía una ruta de otro repositorio, `open-pull-requests-limit: 0` apaga las actualizaciones de versión, y la imagen no tenía entrada. Ningún workflow queda en rojo por culpa de ellos.

El grupo con `"*"` juntaría el driver con las herramientas. Un linter nuevo y un driver nuevo traen riesgos diferentes, así que merecen decisiones separadas. Sin `cooldown`, los paquetes esperarían solo el valor predeterminado, 3 días en diciembre de 2026.

Para notar el silencio, pregunta cuándo llegó el último pull request de cada tipo. El log de Dependabot, en el grafo de dependencias del repositorio, dice qué miró. El verificador compara valores y no conoce tus carpetas. Este archivo se comparó con la documentación, porque Dependabot se ejecuta únicamente en GitHub.

## 8. Una action y quien la usa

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

Los dos archivos tenían errores que parecían uno solo. En quien llama, `lint` usaba la action antes del checkout, así que la carpeta `.github` todavía no existía, y `driver` enviaba `packages`, una entrada que nadie declaró. GitHub da solo un aviso para una entrada desconocida. En la action, `INPUT_LIST` existe para actions escritas en JavaScript o Docker; una compuesta no recibe nada por sí sola, así que el valor va por `env`. `required: true` tampoco detiene nada, y `::error` solo escribe, así que `exit 1` es necesario.

El último `run` no tenía `shell`, y la caché usaba `dev.txt` para todas las listas, así que un cambio en `postgres.txt` nunca daría una clave nueva.

Prueba una action como una función: con un valor bueno, uno equivocado y ninguno. El verificador lee cada archivo contra lo que espera de él y no llama a uno desde el otro. Con act, los dos jobs de los archivos reparados pasaron.

## 9. Los dos lados de una llamada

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

El archivo llamado tenía una entrada sin `type`, pedía `contents: write` aunque quien llama da solo `read`, e intentaba publicar un valor de `steps`. Un output sube un nivel a la vez: paso, job, llamada, y después `needs.database.outputs`. Si falta un nivel, el informe escribe un texto vacío.

Del otro lado, `env` no se acepta junto a `uses`, y tampoco llegaría. La respuesta a un permiso rechazado es bajar el archivo llamado, no subir a quien llama: solo lee.

La comprobación de salud que faltaba es la que una ejecución en verde esconde, porque la instalación suele dar tiempo al servidor. Con una matriz, todas las llamadas escriben en el mismo output y gana la última; aquí las dos usan el mismo servidor. Con act, una versión a la vez, las pruebas pasaron y el resumen mostró el servidor. El verificador no demuestra que GitHub acepta los dos archivos.

## 10. Una etiqueta para la corrección más nueva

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

GitHub no envía `created` para un borrador, y el pipeline de este proyecto crea borradores, así que el evento debe ser `published`. La condición tenía el error opuesto al de los outputs: aquí `prerelease` es un booleano de verdad, y comparado con el texto `'false'` nunca es igual. El nombre de una etiqueta es texto de fuera, así que va por `env`.

El error serio es el build. Un segundo build del mismo commit puede ser otra imagen. `docker buildx imagetools create` da un nombre nuevo a lo que ya existe. Para una imagen de una sola plataforma, crea una lista alrededor de ella, con otro digest, a menos que agregues `--prefer-index=false`. El último paso compara los dos digests. En un registry local, fueron iguales solo con esta opción.

El verificador no ve el orden de las releases: si v0.2.1 se publica después de v0.2.2, la etiqueta vuelve atrás. Tampoco ve quién publicó. Si un workflow publica con `GITHUB_TOKEN`, este evento no inicia nada.

## 11. Un sitio a la vez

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

Cada accidente tiene su línea. Una matriz ejecuta sus jobs juntos, así que los dos sitios recibieron la imagen mala; `max-parallel: 1` con `fail-fast` hace del norte la prueba del sur. Un grupo compartido con `cancel-in-progress: true` dejaba que el segundo job de la misma matriz cancelara el primero. Y cada sitio pedía `:main` por su cuenta, en un momento diferente; ahora el digest se lee una vez y viaja como output.

`environment: production` para los dos daría una regla de aprobación, un conjunto de secretos y un historial para dos lugares. La comprobación que faltaba explica por qué nadie se detuvo después del norte: un contenedor que se inicia todavía puede ser inútil.

El archivo inicial queda en verde en un día tranquilo, así que búscalo en la revisión, con la pregunta "¿qué ocurre si esto se detiene a la mitad?". Los pasos del despliegue se ejecutaron aquí con un registry local y Compose. El orden de los sitios y las aprobaciones vienen de la documentación, y el verificador no demuestra ninguna de las dos.

## 12. Un comentario para un fork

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

`workflow_run` tiene un token que escribe, y el archivo descargaba el código del pull request al lado de ese token, con `contents: write`. Este job necesita datos, no código.

Nunca se iniciaba porque `workflows` pide el `name`, no el archivo. Sin `run-id` y el token, la descarga busca solo en su propia ejecución. El primer archivo enviaba la carpeta entera, y su permiso de escritura nunca llega a un fork, así que solo agregaba riesgo para las ramas del repositorio.

El artefacto lo escribió un job que ejecutó el código de una persona desconocida, así que trátalo como la carta de una persona desconocida. Las dos anclas, `^` y `$`, importan: sin ellas, pasa cualquier texto que contenga los números. Quien escribió todavía puede mentir y elegir otro número de pull request. Entonces tu comentario aparece en el lugar equivocado. Para notar este tipo de archivo, busca un checkout junto a `workflow_run`. El verificador no ve una mentira, y los dos archivos no se ejecutaron en GitHub.

---

[Guía](../../docs/localized/README.es.md) · [Volver a los enunciados](../../challenges/README.es.md)
