# Secretos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Pasar un secreto ficticio a un único step y explicar por qué enmascarar no es proteger

## Prerrequisitos

[Permisos del token](../token-permissions/README.es.md).

## Conceptos

El `GITHUB_TOKEN` solo abre tu repositorio. Para hablar con otro sistema, un job puede necesitar una contraseña o una clave. No puede estar en el archivo, que todos leen, así que GitHub la guarda como un secreto, y el workflow la pide por su nombre.

- **Secreto del repositorio:** cualquier workflow del repositorio puede pedirlo, desde cualquier rama.
- **Secreto de entorno:** solo lo recibe un job que declara ese `environment`, después de las reglas del entorno, como la aprobación de una persona. Un módulo posterior usa entornos.

En el log, GitHub reemplaza el valor por `***`. Eso se llama enmascarar, y es una red de seguridad, no una protección. Busca el texto exacto y algunas variaciones conocidas. Un valor cortado, invertido o unido a otra cosa es un texto distinto, y pasa.

La protección real es dar el secreto a pocos pasos. Pásalo por `env`, solo en el paso que lo usa.

## Ejemplos

Dos pasos de un job. Solo el primero recibe `WAREHOUSE_KEY`. Sus comandos son un mal ejemplo a propósito: nunca imprimas un secreto, ni siquiera una parte.

```yaml
      # Bad example: the value is invented and only shows the limits of masking.
      - name: Look at the masking
        env:
          WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
        run: |
          echo "As it is: $WAREHOUSE_KEY"
          echo "Backwards: $(echo "$WAREHOUSE_KEY" | rev)"
          echo "First half: ${WAREHOUSE_KEY:0:8}"
      - name: Another step
        run: |
          echo "Value here: [$WAREHOUSE_KEY]"
```

El paso correcto usa el valor sin mostrarlo. Este solo comprueba que existe:

```yaml
      - name: Look for the key
        env:
          WAREHOUSE_KEY: ${{ secrets.WAREHOUSE_KEY }}
        run: |
          if [ -z "$WAREHOUSE_KEY" ]; then
            echo "::error::The secret WAREHOUSE_KEY does not exist"
            exit 1
          fi
          echo "The key arrived"
```

## Resultados esperados

Ejecutado con act, con el valor inventado `invented-key-123`. Primero el mal ejemplo:

```text
As it is: ***
Backwards: 321-yek-detnevni
First half: invented
Value here: []
```

Después el paso correcto, primero con el secreto y luego sin él:

```text
The key arrived
```

```text
::error::The secret WAREHOUSE_KEY does not exist
```

Un nombre que no existe no es un error para GitHub. El valor llega vacío, así que el paso debe comprobarlo. act enmascara menos que GitHub, que también conoce variaciones como base64. Aun así, la [documentación](https://docs.github.com/en/actions/concepts/security/secrets) dice que el enmascaramiento no está garantizado.

## Errores comunes

Poner el secreto en el `env` del workflow o del job: toda action y todo paquete que se ejecuta ahí también lo recibe. Guardar un archivo JSON entero como un secreto: el enmascaramiento funciona mal con sus partes. Leer un secreto para ver si es correcto: GitHub no lo muestra otra vez, así que guarda un valor nuevo.

## Seguridad

Si un secreto aparece en un log o en un commit, cámbialo en el sistema que lo creó y luego actualízalo en GitHub. Eso se llama rotación. Borrar el log no basta, porque alguien pudo leerlo. Haz la rotación cada cierto tiempo aunque no haya un accidente, y usa una clave para cada fin, con el menor acceso.

## Actividad guiada

El workflow `practice/m04/secrets/start/warehouse.yml` muestra un secreto y lo entrega a demasiados pasos. El archivo es vulnerable a propósito: no lo copies a un repositorio antes de corregirlo. En la carpeta de la guía:

```bash
python practice/check.py m04/secrets
```

```text
Checking practice/m04/secrets/start/warehouse.yml
problem: job check, step 4: secret inside the command: secrets.WAREHOUSE_KEY
problem: missing command: echo "The key arrived"
problem: env: expected (nothing), found {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}
problem: jobs.check.steps.3.env: expected {"WAREHOUSE_KEY": "${{ secrets.WAREHOUSE_KEY }}"}, found (nothing)
Result: 4 problem(s).
```

1. ¿Qué pasos pueden leer el secreto en el archivo inicial? ¿Cuál lo necesita?
2. ¿Cuál de las dos líneas `echo` mostraría el valor en el log?
3. Repara el archivo, con el último paso del ejemplo. Después llévalo a `main` con un pull request, pulsa "Run workflow" y predice el color antes de crear ningún secreto.
4. En Settings, Secrets and variables, Actions, crea `WAREHOUSE_KEY` con un valor inventado y ejecuta otra vez.

Compara con la [respuesta](../answers/README.es.md#secretos).

## Resumen

Guarda la clave como secreto, dásela por `env` a un solo paso y comprueba que no esté vacía. Enmascarar ayuda en accidentes y no detiene a quien ejecuta código en ese paso. Una clave que se filtró debe cambiarse.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Permisos del token](../token-permissions/README.es.md) · [Siguiente: Inyección de script](../script-injection/README.es.md)
