# M05: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Qué guardar de una ejecución

Primera parte:

1. Output. Es un texto corto, y lo recuperas ejecutando el job otra vez.
2. Caché. Sin ella, pip descarga los paquetes otra vez, y el resultado es el mismo.
3. Artefacto, por pocos días. Otra ejecución puede no fallar de la misma manera, así que el log se perdería.
4. Ninguno. Un artefacto de un repositorio público dura como máximo 90 días. El lugar de ese archivo es una release o un registry.
5. Ninguno. Los tres pueden ser leídos por otras personas o por el código de un pull request. Cada job recibe la contraseña de un secreto.

Segunda parte. La filtración viene de `path: .` con `include-hidden-files: true`: va todo el proyecto, con `.git` y cualquier archivo oculto que haya creado un paso. Los 90 días solo gastan espacio, aunque también dan más tiempo a una filtración. La falta de `if-no-files-found: error` es lo que oculta. Después de corregir `path` a `dist`, un build que escribe en otra carpeta dejaría la ejecución en verde, solo con un aviso. El archivo reparado está [aquí](../../../practice/m05/what-to-keep/answer/package.yml).

[Volver a la lección](../what-to-keep/README.es.md)

## Compartir artefactos entre jobs

Primera parte. El checksum falla, con código de salida 1, y el programa dañado todavía funciona:

```text
stockline.pyz: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
stockline 0.2.0
```

Ejecutar el programa no demuestra que el archivo es el correcto. Por eso el job compara primero y ejecuta después. En PowerShell los dos números son diferentes; cuando son iguales, solo cambian las mayúsculas y minúsculas.

Segunda parte. El job `smoke` trae el código, construye un segundo paquete y prueba ese. Nunca toca el artefacto y, sin `needs`, ni siquiera lo espera. Por ejemplo, si el primer job empaquetó una carpeta incompleta, o si un paso anterior cambió un archivo antes del build, el archivo guardado está mal, y `smoke` construye uno bueno y dice éxito.

La reparación quita el checkout y el segundo build, y añade `needs`, la descarga y la comparación. El archivo reparado está [aquí](../../../practice/m05/sharing-artifacts/answer/package.yml).

[Volver a la lección](../sharing-artifacts/README.es.md)

## Builds reproducibles

1. Diferente. El código es el mismo, y solo cambió la fecha. Tus números no serán estos:

```text
f3904a91ff0b1cd0e0679fd3198be8cde68c711e90abb5624d12aa08c4d6d010  stockline.pyz
03a4cb2703eeb5460fd11e7700dc2acb965a3eb982f86ca69c1f02aa457fca52  stockline.pyz
```

2. Igual, y aquí incluso igual al número correcto, `c4caab74...`. En nuestro equipo, el sistema ya listaba la carpeta en orden alfabético. El error existe y es invisible, porque Python no promete ningún orden. Aparecería un día en otro sistema.
3. Diferente. `one` todavía da `c4caab74...`, y `two` da otro número, aunque no cambió ninguna palabra del programa:

```text
61c5de455eb21a0700d9a17fcb40651cf517596689e19640ecfe8086b75b8f71  stockline.pyz
```

En Windows, `one` ya puede ser diferente, si Git te dio los archivos con esos finales de línea.

El job en una sola máquina encuentra solo el primer error, y solo si los dos builds no ocurren casi en el mismo instante: un zip guarda la hora de dos en dos segundos. Los otros dos dependen del sistema. Para encontrarlos, construye en Ubuntu y en Windows y compara los dos checksums.

[Volver a la lección](../reproducible-builds/README.es.md)

## Construir la imagen

Primera parte. "Ask for the version" falla. La salud pasa, porque su comando se ejecuta dentro del contenedor, donde `127.0.0.1` es el propio contenedor. Desde fuera, nadie puede entrar. Después, "Show the log of the container" y "Remove the container" se ejecutan igualmente. Este es el resultado con act, abreviado:

```text
healthy
curl: (56) Recv failure: Connection reset by peer
stockline 0.2.0 listening on 127.0.0.1:8090
127.0.0.1 "GET /health HTTP/1.1" 200 -
stockline
```

El log da la causa: el programa escucha solo en `127.0.0.1`. Lo que protege al runner es el `127.0.0.1` de `--publish`, no el de dentro del contenedor.

Segunda parte. El archivo inicial quedó en verde con act, y estos son los días en los que no basta:

- Sin los argumentos del build, los labels dicen `unknown`. El día en que preguntas qué commit está en producción, la imagen no responde.
- Con `sleep 2`, un runner lento hace fallar una imagen buena. Y un contenedor que arranca, pero nunca está sano, sigue al paso siguiente.
- Sin `-f` y `grep`, una página de error o una versión antigua solo se muestra, y el job queda en verde.
- Sin `always()`, el contenedor queda después de un fallo. En tu propio equipo, ocupa el nombre y el puerto.

El archivo reparado está [aquí](../../../practice/m05/building-the-image/answer/image.yml).

[Volver a la lección](../building-the-image/README.es.md)

## Publicar en un registry

1. El job `image`. `packages: write` está al principio del archivo, así que lo recibe cada job. Este job ejecuta el `Dockerfile` y el programa de la rama, así que cualquier cambio en ellos podría publicar.
2. Publica código que nadie aprobó, porque `publish` no tiene `if`. Desde un fork, el token solo lee de forma predeterminada, y el push fallaría.
3. "Publish the tested image", en la línea de `docker tag`, con el mensaje de abajo. Con `ana` funciona, pero cada publicación le quita la etiqueta `latest` a la imagen anterior, y por el nombre ya no sabes de qué commit vino cada una.

```text
invalid reference format: repository name (Ana/stockline-practice) must be lowercase
```

El token escrito dentro de `run` es el último problema. El valor pasa a formar parte del script y de la lista de procesos; `env` y `--password-stdin` evitan las dos cosas. El archivo reparado está [aquí](../../../practice/m05/publishing-to-a-registry/answer/image.yml).

[Volver a la lección](../publishing-to-a-registry/README.es.md)

## Etiquetas, digests y labels

1. `second`. El push movió la etiqueta, sin ningún aviso.
2. Sí, con `first`. La imagen perdió su etiqueta, no su contenido. Un registry puede borrar más tarde las imágenes sin etiqueta, si alguien lo configura.
3. `unknown`. No pasaste `VERSION`, y este es el valor predeterminado del `Dockerfile`. Un "unknown" honesto es mejor que una versión falsa.
4. Por el digest de cada equipo o por el label `revision`. El nombre `:main` es igual en los dos, así que no responde. Si el despliegue usara el digest, la diferencia estaría visible en su propia configuración.

Estos son los labels que muestran las dos preguntas, en el mismo orden, aquí con un registry local real:

```text
{"org.opencontainers.image.revision":"second","org.opencontainers.image.title":"stockline","org.opencontainers.image.version":"unknown"}
{"org.opencontainers.image.revision":"first","org.opencontainers.image.title":"stockline","org.opencontainers.image.version":"unknown"}
```

[Volver a la lección](../tags-digests-and-labels/README.es.md)

## Atestaciones de procedencia

Primera parte:

1. Se rechaza. Su checksum es otro, y ninguna atestación habla de él.
2. Se acepta, y es correcto. La verificación usa el contenido, no el nombre ni el sitio.
3. Se rechaza. Tiene una firma válida, pero de otro repositorio. Por eso el comando necesita `--repo`: una firma sin la pregunta "¿de quién?" vale poco.
4. Se acepta, y no basta. El origen es verdadero y el programa está mal. La revisión y las pruebas responden a esa parte.

Segunda parte. Sin `attestations: write`, el job no puede guardar el resultado y falla. Con `@v4`, tu repositorio rechaza la ejecución, porque exige el SHA completo desde el primer módulo; donde nadie lo exige, la etiqueta puede apuntar a otro código mañana, dentro del job que firma. Los otros pueden dejar una ejecución en verde:

- `needs: package` firma antes de que `smoke` ejecute el paquete, así que se puede firmar un archivo que ni arranca.
- Sin `if`, el código de un pull request que nadie aprobó también recibe una firma de tu repositorio.
- `contents: write` permite que este job cambie el repositorio, algo que nunca necesita.

El archivo reparado está [aquí](../../../practice/m05/provenance-attestations/answer/package.yml).

[Volver a la lección](../provenance-attestations/README.es.md)
