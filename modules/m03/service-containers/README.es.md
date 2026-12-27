# Contenedores de servicio

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Probar Stockline con un PostgreSQL desechable que está listo antes de que empiecen las pruebas

## Prerrequisitos

[Caché de dependencias](../caching-dependencies/README.es.md). Docker es opcional: el job se ejecuta en GitHub, y solo la prueba en tu propio equipo lo necesita.

## Conceptos

Stockline promete que dos retiradas simultáneas nunca usan las mismas unidades. SQLite y PostgreSQL cumplen esa promesa con bloqueos distintos, así que una prueba con SQLite no demuestra nada sobre PostgreSQL. El pipeline necesita un servidor real.

`services` inicia contenedores al lado del job, antes del primer paso, y los elimina al final. Cada ejecución recibe una base vacía. Cuatro detalles deciden si funciona:

- **Imagen:** con tag y digest, para que cada ejecución use el mismo servidor.
- **Puerto:** los pasos se ejecutan en el runner, fuera del contenedor. `ports` abre el paso entre los dos.
- **Dirección:** por el mismo motivo, el host es `127.0.0.1`. El nombre del servicio solo funciona como dirección cuando el propio job [se ejecuta en un contenedor](https://docs.github.com/en/actions/guides/creating-postgresql-service-containers).
- **Salud:** un contenedor que arrancó no es una base que responde. Con `--health-cmd`, el job espera la respuesta antes del primer paso.

## Ejemplos

Añade este job a `tests.yml`, dentro de `jobs`:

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

¿Por qué `-h 127.0.0.1` en la comprobación de salud? Mientras crea la base, esta imagen ejecuta un servidor temporal que escucha solo en un socket local. Sin la opción, `pg_isready` puede responder "listo" por ese, antes del servidor real.

Si tienes Docker, inicia la misma base en tu equipo con `docker run --rm -d --name stockline-db -e POSTGRES_PASSWORD=only-for-this-test -p 127.0.0.1:5432:5432 postgres:17-alpine@sha256:84962f84a57fd2e6333de040999ad81cb6497e10bbf428579955fec06c5db325`. Pon la dirección en la variable, ejecuta la misma línea de prueba y termina con `docker stop stockline-db`.

## Resultados esperados

El job se ejecutó con act y un contenedor real de PostgreSQL 17:

```text
Ran 5 tests in 0.846s

OK
```

Una de las cinco envía 8 retiradas al mismo tiempo a un inventario de 5 unidades y espera 3 rechazos y 0 unidades. Cuando quitamos el bloqueo del código, esa prueba falló en 2 de 3 ejecuciones. Un error de simultaneidad no aparece siempre, así que una ejecución verde demuestra menos de lo que parece.

## Errores comunes

Cambiar la comprobación de salud por `sleep 10`: desperdicia tiempo en un buen día y no alcanza en uno malo. Omitir las pruebas cuando falta la dirección: el job quedaría verde sin probar nada. Usar `services` en `windows-latest`: los contenedores de servicio exigen un runner Linux.

## Seguridad

La contraseña está en el archivo porque la base está vacía, vive un minuto y no se puede alcanzar desde fuera. Nunca apuntes este job a una base que la gente usa, ni siquiera una de pruebas compartida.

## Actividad guiada

El job en `practice/m03/service-containers/start/tests.yml` falla. En la carpeta de la guía:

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

Estos dos mensajes vienen del log de un job con solo uno de los problemas. Une cada uno con su problema y di qué problema puede quedar oculto detrás de una ejecución verde. Después repara el archivo:

```text
A: failed to resolve host 'db': [Errno -2] Name or service not known
B: connection to server at "127.0.0.1", port 5432 failed: Connection refused
```

Compara con la [respuesta](../answers/README.es.md#contenedores-de-servicio).

## Resumen

Un contenedor de servicio da a cada ejecución una base vacía y real. Fija la imagen, abre el puerto, usa `127.0.0.1` desde el runner y espera una respuesta en vez de una cantidad de segundos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Caché de dependencias](../caching-dependencies/README.es.md) · [Siguiente: Cobertura e informes](../coverage-and-reports/README.es.md)
