# Caché de dependencias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir una clave de caché que ahorra tiempo y nunca decide si el resultado es correcto

## Prerrequisitos

[Instalar dependencias](../installing-dependencies/README.es.md).

## Conceptos

Cada job descarga los mismos paquetes de nuevo. Una caché guarda los archivos descargados entre una ejecución y otra. Tiene una clave, que es su nombre: el job pide una clave, recibe los archivos si existen y, si no existen, los guarda al final.

La regla de esta lección es corta: una caché solo puede ahorrar tiempo. Si borras todas las cachés, el resultado debe ser el mismo, solo que más tarde.

Una buena clave cambia cuando el contenido debe cambiar. `actions/setup-python` la forma con el sistema, la versión de Python y un hash de los archivos en `cache-dependency-path`. Apunta al archivo que lista las versiones exactas.

Lo que guarda es la carpeta de descargas de pip, no los paquetes instalados. El paso que instala sigue siendo necesario, y sigue comprobando los hashes.

## Ejemplos

En el job `lint` de `tests.yml`, añade dos líneas al paso de Python:

```yaml
      - uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: requirements/dev.txt
```

Sin la segunda línea, la action busca un archivo llamado `requirements.txt` o `pyproject.toml`. Stockline no tiene ninguno de los dos, así que el paso fallaría.

## Resultados esperados

Un job con las mismas dos líneas, para `requirements/postgres.txt`, se ejecutó con act dos veces. Estas líneas vienen de la primera ejecución y después de la segunda, con la clave y el nombre del archivo abreviados:

```text
pip cache is not found
  Downloading psycopg_binary-3.3.10-cp312-...whl (3.9 MB)
Cache saved with the key: setup-python-Linux-x64-24.04-ubuntu-python-3.12.3-pip-b5057e02...
```

```text
Cache restored from key: setup-python-linux-x64-24.04-ubuntu-python-3.12.3-pip-b5057e02...
  Using cached psycopg_binary-3.3.10-cp312-...whl (3.9 MB)
```

La instalación tardó 1,3 segundos en las dos. Con 4 MB no hay casi nada que ahorrar, y restaurar una caché también lleva tiempo. Mide antes de decidir que una caché ayuda.

## Errores comunes

Usar una clave fija, como `packages`: una caché guardada [no se puede cambiar](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching), así que los archivos antiguos se quedan ahí. Esperar que un pull request use la caché de otro: una ejecución solo lee las cachés de su propia rama, de la rama base y de la rama por defecto. Contar con que una caché exista: GitHub elimina la que nadie usa durante 7 días.

## Seguridad

Quien puede abrir un pull request puede leer el contenido de una caché, así que nunca guardes una contraseña en una. Y no confíes en su contenido: `--require-hashes` también comprueba un archivo que viene de la caché.

## Actividad guiada

En `practice/m03/caching-dependencies/start/tests.yml`, alguien quiso ahorrar más tiempo. En la carpeta de la guía:

```bash
python practice/check.py m03/caching-dependencies
```

```text
Checking practice/m03/caching-dependencies/start/tests.yml
problem: missing command: python -m pip install --require-hashes -r requirements/postgres.txt
problem: jobs.driver.steps.1.with.cache-dependency-path: expected requirements/postgres.txt, found requirements/postgres.in
problem: jobs.driver.steps.2.if: expected (nothing), found steps.python.outputs.cache-hit != 'true'
Result: 3 problem(s).
```

En estas rutas, las posiciones empiezan en 0, así que `steps.2` es el tercer paso. Responde antes de reparar:

1. La primera ejecución queda verde, y la segunda, en el mismo commit, queda roja. ¿Qué problema causa eso, y qué dice el último paso?
2. ¿Qué problema solo desperdicia tiempo, y cuándo?
3. ¿Cuál puede cambiar lo que se prueba sin ningún aviso?

Compara con la [respuesta](../answers/README.es.md#caché-de-dependencias).

## Resumen

Guarda descargas en la caché, nunca decisiones. Toma la clave del archivo con las versiones exactas, instala siempre, comprueba siempre los hashes y mide si el tiempo ahorrado es real.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Instalar dependencias](../installing-dependencies/README.es.md) · [Siguiente: Contenedores de servicio](../service-containers/README.es.md)
