# M04: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Qué alcanza un pipeline

1. Cambiaron los paquetes. El código se ejecuta en `lint`, con un token que solo lee un repositorio que ya es público. El daño lo limitan `contents: read` y `requirements/dev.txt`: con versiones fijas y hashes, la versión nueva no entra hasta que la aceptes.
2. Cambiaron el código y las pruebas. La prueba no encuentra nada de valor: no hay secretos, y la contraseña de la base de datos en el archivo es inventada. La aprobación para quien contribuye por primera vez te da la oportunidad de leer el cambio antes de que se ejecute.
3. El archivo de workflow es la parte que preocupa. Con acceso de escritura, la persona puede enviar una rama con un workflow nuevo que pide más permisos y cualquier secreto del repositorio. El ruleset protege `main`, pero no las otras ramas. Un segundo factor de acceso y pocas personas con escritura limitan este caso.
4. Cambiaron las actions, pero no las tuyas: usas el commit completo. En un workflow con `@v7`, el código nuevo se ejecutaría en el siguiente push.

Todas empeoran con un job que publica, pero sobre todo la tercera. Hoy el atacante alcanza un repositorio; ese día, a todos los que instalan el paquete. Las situaciones 1 y 4 también crecen si el paquete se construye en el mismo job que ejecuta las herramientas. Por eso conviene separar los jobs.

[Volver a la lección](../what-a-pipeline-can-reach/README.es.md)

## Permisos del token

Primera parte.

1. Lee el código, por la lista general.
2. Escribe paquetes y nada más. Perdió `contents: read`, porque su lista reemplaza a la general. Si necesita los dos, escribe los dos.
3. Nada. Todavía puede ejecutar comandos, pero no usar el token para leer o escribir.

Segunda parte. La lista general tiene `issues: write`, pero el job `report` tiene su propia lista, solo con `contents: read`. Esa lista reemplaza a la otra, y `gh issue create` recibe el 403. Mientras tanto, `test`, que ejecuta el código del proyecto, puede cambiar el repositorio, las issues y los paquetes. El poder está en el job equivocado.

El [archivo reparado](../../../practice/m04/token-permissions/answer/weekly.yml) tiene `contents: read` al inicio e `issues: write` solo en `report`. Para verlo en GitHub, llévalo a `main` con un pull request. Después planta un error en una rama y usa "Run workflow" en ella. Cierra la issue al final. Superar el verificador no demuestra que un workflow sea seguro.

[Volver a la lección](../token-permissions/README.es.md)

## Secretos

1. Los cuatro, porque el `env` está en el nivel del workflow: checkout, setup-python, las pruebas y el último. Solo el último lo necesita. Las pruebas son el peor caso, porque cualquier línea del proyecto puede leer la variable.
2. La segunda, que lo escribe al revés. La primera muestra `***`, pero tiene otro problema: el valor se escribe dentro del script antes de que el shell lo lea. Un `"` o un `$` dentro del secreto cambiaría el comando. La próxima lección trata de eso.
3. Rojo, con el mensaje de que el secreto no existe. Sin el `if`, la ejecución quedaría en verde con una clave vacía.
4. Verde, con "The key arrived". Borra el secreto cuando termines, ya que nada lo usa.

El archivo reparado está [aquí](../../../practice/m04/secrets/answer/warehouse.yml).

[Volver a la lección](../secrets/README.es.md)

## Inyección de script

1. El shell recibe esto:

```bash
echo "anything"; echo "fix: ok" | grep -E "^(feat|fix|docs|refactor|test|ci):."
```

Son dos comandos. El primero imprime `anything`, y `grep` mira solo `fix: ok`. El código de salida es 0 y la comprobación queda en verde, así que quien abrió el pull request decidió el resultado de tu comprobación. Aquí el daño es un título incorrecto. Con otro texto podría ser cualquier comando.

2. La comprobación falla con código 1, porque el título completo empieza con `anything`. Los dos resultados se vieron al ejecutar las dos líneas en Bash. En el [archivo reparado](../../../practice/m04/script-injection/answer/title.yml), los permisos son `{}`: el job lee el título del evento y no necesita ni el código ni el token. Superar el verificador no demuestra que un workflow sea seguro.

3. `github.head_ref`, la entrada de texto y el mensaje del commit son textos que escribe una persona, así que lo necesitan. `github.sha` solo tiene dígitos y letras de la `a` a la `f`, y la opción viene de tu propia lista. Pasar también estos dos por `env` no cuesta nada, y así nadie tiene que recordar las excepciones.

[Volver a la lección](../script-injection/README.es.md)

## Pull requests de forks

1. El evento de confianza, el código del pull request y algo valioso en el job: la clave y un token que escribe. Sin el evento, un fork no recibe ninguno de los dos. Sin el código del pull request, las pruebas son las tuyas. Sin la clave y con `contents: read`, hay poco que llevarse, pero el evento todavía da un acceso que nadie necesita. Así que quita las tres.
2. Según la documentación, no: desde el 2 de diciembre de 2026, la política predeterminada bloquea este evento en repositorios públicos. No es una razón para conservarlo. Una política puede cambiar, un repositorio privado no tiene este bloqueo, y alguien puede copiar el archivo.
3. Después del merge, en un workflow con `push` en `main`: para entonces una persona ya leyó y aceptó el código. Para el pull request, usa una prueba con un servicio falso. El [archivo reparado](../../../practice/m04/pull-requests-from-forks/answer/tests.yml) no tiene clave. Superar el verificador no demuestra que un workflow sea seguro.

[Volver a la lección](../pull-requests-from-forks/README.es.md)

## Fijar actions

1. El comentario dice `v7.1.0`, pero el SHA `5fda3b95...` pertenece a `v7.0.0`. Las dos son versiones reales, así que nada falla, y quien lee cree que el proyecto está actualizado. El SHA decide; el comentario solo informa. El comando es `git ls-remote https://github.com/actions/setup-python "refs/tags/v7*"`.
2. El archivo reparado está [aquí](../../../practice/m04/pinning-actions/answer/tests.yml). Se ejecutó con act, y las 9 pruebas pasaron en los dos jobs. Mantén la etiqueta junto al digest: el digest decide, y la etiqueta dice a las personas qué es.
3. Por dentro, esa versión llama a `actions/upload-artifact@v4`, una etiqueta que puede moverse. Hay dos opciones: usar la versión 5.0.1, donde el SHA está escrito ahí, o adoptar el lockfile, que registra los dos commits.

Superar el verificador no demuestra que un workflow sea seguro.

[Volver a la lección](../pinning-actions/README.es.md)

## Actualizar dependencias

Los comandos dieron esto el 27 de diciembre de 2026:

```text
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7
5fda3b95a4ea91299a34e894583c3862153e4b97	refs/tags/v7.0.0
6d4fd22b20465ccc0f7354476588e8df7c9ca0e0	refs/tags/v7.1.0
```

```text
d23441a48e516b6c34aea4fa41551a30e30af803	refs/tags/v6.1.0
3d3c42e5aac5ba805825da76410c181273ba90b1	refs/tags/v7
9c091bb21b7c1c1d1991bb908d89e4e9dddfe3e0	refs/tags/v7.0.0
3d3c42e5aac5ba805825da76410c181273ba90b1	refs/tags/v7.0.1
```

- **A: aceptar.** El SHA pertenece a `v7.1.0`. En `action.yml` hay dos entradas nuevas, `mirror` y `mirror-token`, para descargar Python de otra dirección. La dirección por defecto es la habitual, y no usas ninguna de las dos.
- **B: rechazar.** La etiqueta `v7.0.2` no existe, y el SHA es el de `v6.1.0`. La "actualización" vuelve a una versión principal más antigua, y el comentario lo oculta. Puede ser un accidente; la respuesta es la misma. Las pruebas están en verde porque la versión antigua también trae el código.
- **C: pedir un cambio.** Solo cambió la lista corta. El pipeline instala desde `requirements/dev.txt`, que todavía tiene la 0.17.7, así que el check en verde probó la versión antigua. Pide que se genere de nuevo el archivo largo, con el comando del módulo anterior.

En ninguno de los tres ayudó el color. Si un pull request del propio Dependabot cambia solo una de las dos listas, haz lo mismo que en C.

[Volver a la lección](../updating-dependencies/README.es.md)

## Credenciales temporales

Primera parte. Un pequeño script de Python con la misma regla de `*` dio estos resultados:

```text
A [3]
B [1, 2, 3]
C [1, 4]
```

- **A** es la elección para producción. Acepta solo un job que declaró el entorno `production`, después de las reglas de ese entorno.
- **B** acepta cualquier job del repositorio, también el que se ejecuta en un pull request con código que nadie revisó.
- **C** es la peor. El job 4 es de otra persona, que solo necesita una rama llamada `main`. La condición comprueba la rama y olvida de quién es.

Segunda parte. Según la documentación, la primera ejecución da un `sub` con tu usuario, el repositorio, sus números y `ref:refs/heads/main`. En la otra rama solo cambia el final, a `ref:refs/heads/try-identity`. Una condición para `main` rechazaría esa segunda ejecución.

Lo que esta lección no puede mostrar es el intercambio por un acceso real, porque necesita una cuenta en una nube. Borra `identity.yml` cuando termines: un workflow que nadie usa es una cosa más que proteger.

[Volver a la lección](../short-lived-credentials/README.es.md)
