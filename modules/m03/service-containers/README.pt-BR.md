# Containers de serviço

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Testar o Stockline com um PostgreSQL descartável que está pronto antes de os testes começarem

## Pré-requisitos

[Cache de dependências](../caching-dependencies/README.pt-BR.md). O Docker é opcional: o job roda no GitHub, e só o teste na sua própria máquina precisa dele.

## Conceitos

O Stockline promete que duas retiradas simultâneas nunca usam as mesmas unidades. O SQLite e o PostgreSQL cumprem essa promessa com travas diferentes, então um teste com SQLite não prova nada sobre o PostgreSQL. O pipeline precisa de um servidor de verdade.

`services` inicia containers ao lado do job, antes da primeira etapa, e os remove no fim. Cada execução recebe um banco vazio. Quatro detalhes decidem se funciona:

- **Imagem:** com tag e digest, para que toda execução use o mesmo servidor.
- **Porta:** as etapas rodam no runner, fora do container. `ports` abre a passagem entre os dois.
- **Endereço:** pelo mesmo motivo, o host é `127.0.0.1`. O nome do serviço só funciona como endereço quando o próprio job [roda em um container](https://docs.github.com/en/actions/guides/creating-postgresql-service-containers).
- **Saúde:** um container que iniciou não é um banco que responde. Com `--health-cmd`, o job espera a resposta antes da primeira etapa.

## Exemplos

Adicione este job ao `tests.yml`, dentro de `jobs`:

```yaml
  postgres:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    services:
      db:
        image: postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325
        env:
          POSTGRES_PASSWORD: only-for-this-test
        ports:
          - "5432:5432"
        options: --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/postgres.txt
      - name: Install the exact packages
        run: python -m pip install --require-hashes -r requirements/postgres.txt
      - name: Run the PostgreSQL tests
        env:
          STOCKLINE_TEST_DB: postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres
        run: python -W error -m unittest discover -s tests_postgres
```

Por que `-h 127.0.0.1` na verificação de saúde? Enquanto cria o banco, esta imagem roda um servidor temporário que escuta só em um socket local. Sem a opção, `pg_isready` pode responder "pronto" por ele, antes do servidor de verdade.

Se você tem Docker, inicie o mesmo banco na sua máquina com `docker run --rm -d --name stockline-db -e POSTGRES_PASSWORD=only-for-this-test -p 127.0.0.1:5432:5432 postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325`. Coloque o endereço na variável, execute a mesma linha de teste e termine com `docker stop stockline-db`.

## Resultados esperados

O job foi executado com o act e um container real do PostgreSQL 17:

```text
Ran 5 tests in 0.846s

OK
```

Um dos cinco envia 8 retiradas ao mesmo tempo para um estoque de 5 unidades e espera 3 recusas e 0 unidades. Quando tiramos a trava do código, esse teste falhou em 2 de 3 execuções. Um erro de simultaneidade não aparece sempre, então uma execução verde prova menos do que parece.

## Erros comuns

Trocar a verificação de saúde por `sleep 10`: desperdiça tempo em um dia bom e não basta em um dia ruim. Pular os testes quando falta o endereço: o job ficaria verde sem testar nada. Usar `services` em `windows-latest`: containers de serviço exigem um runner Linux.

## Segurança

A senha está no arquivo porque o banco é vazio, vive por um minuto e não pode ser alcançado de fora. Nunca aponte este job para um banco que as pessoas usam, nem mesmo um de testes que seja compartilhado.

## Atividade guiada

O job em `practice/m03/service-containers/start/tests.yml` falha. Na pasta do guia:

```bash
python practice/check.py m03/service-containers
```

```text
Checking practice/m03/service-containers/start/tests.yml
problem: job postgres: image without a tag and a digest: db: postgres:latest
problem: jobs.postgres.services.db.ports: expected ["5432:5432"], found (nothing)
problem: jobs.postgres.services.db.options: expected --health-cmd "pg_isready -h 127.0.0.1 -U postgres" --health-interval 2s --health-timeout 5s --health-retries 15, found --name stockline-db
problem: jobs.postgres.steps.3.env.STOCKLINE_TEST_DB: expected postgresql://postgres:only-for-this-test@127.0.0.1:5432/postgres, found postgresql://postgres:only-for-this-test@db:5432/postgres
Result: 4 problem(s).
```

Estas duas mensagens vêm do log de um job com só um dos problemas. Ligue cada uma ao seu problema e diga qual problema pode ficar escondido atrás de uma execução verde. Depois conserte o arquivo:

```text
A: failed to resolve host 'db': [Errno -2] Name or service not known
B: connection to server at "127.0.0.1", port 5432 failed: Connection refused
```

Compare com a [resposta](../answers/README.pt-BR.md#containers-de-serviço).

## Resumo

Um container de serviço dá a cada execução um banco vazio e real. Fixe a imagem, abra a porta, use `127.0.0.1` a partir do runner e espere uma resposta em vez de uma quantidade de segundos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Cache de dependências](../caching-dependencies/README.pt-BR.md) · [Próxima: Cobertura e relatórios](../coverage-and-reports/README.pt-BR.md)
