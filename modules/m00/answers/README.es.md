# M00: Respuestas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Por qué automatizar

1. La resuelve. La máquina ejecuta las pruebas con cada cambio, y nadie tiene que acordarse.
2. La resuelve. El pipeline parte de lo que está en el repositorio, así que el archivo que falta lo hace fallar.
3. No la resuelve. El pipeline solo hace las preguntas que alguien escribió. Después de que escribes la prueba, hace esa pregunta cada vez.
4. Ayuda en parte. El registro dice qué se publicó y quién lo hizo, siempre que toda release pase por el pipeline y el programa informe su versión.
5. No la resuelve. Hace visible el problema, pero alguien debe encontrar la causa. Repetir hasta que quede verde solo lo oculta.

[Volver a la lección](../why-automate/README.es.md)

## Integración, entrega y despliegue

1. Solo integración continua: "cada pull request ejecuta las pruebas, e integramos varios al día". No hay entrega continua, porque la release depende de un portátil y de pasos hechos a mano.
2. Integración continua y entrega continua: cada cambio se convierte en un paquete probado, listo para publicar. El botón es la decisión de una persona, así que no es despliegue continuo.
3. Parece despliegue continuo, porque se publica todo lo que está en main. Pero nada se comprueba, y las ramas de un mes no son integración continua. Publica errores más rápido.

El primer equipo debería hacer que el pipeline construya y guarde el paquete. Después de eso, la release ya no depende del portátil de una persona, y el ritmo mensual puede continuar si el negocio lo quiere.

[Volver a la lección](../integration-delivery-deployment/README.es.md)

## El proyecto Stockline

El primer par muestra 0 y el segundo muestra 1.

1. El segundo comando pide la carpeta `test`, que no existe. El mensaje termina con "Start directory is not importable: 'test'".
2. Verde en el primero y rojo en el segundo. Ninguna prueba falló en el segundo caso, porque ninguna se ejecutó. Rojo significa que el paso no terminó bien, y el log dice por qué.
3. `python -m app.server`. Nunca termina por sí solo, así que el pipeline esperaría hasta su límite de tiempo. Un pipeline inicia la API en segundo plano, la comprueba y la detiene. Un módulo posterior hace esto.

[Volver a la lección](../the-stockline-project/README.es.md)

## Tu repositorio de práctica

1. Sí. El pipeline solo puede ejecutar las pruebas que están en el repositorio.
2. No. Son datos locales, que se crean de nuevo en cada uso. El `.gitignore` copiado ya lo deja fuera.
3. No. Borrar el archivo mañana no lo borra del historial, y ya puede haber copias. Una contraseña publicada debe cambiarse.
4. No. No es tuya para publicarla, aunque no tenga precios. Inventa los productos.

La pestaña Actions no tiene ninguna ejecución. GitHub solo ofrece configurar un primer workflow, porque el repositorio todavía no tiene un archivo de pipeline. La próxima lección lo escribe.

[Volver a la lección](../practice-repository/README.es.md)

## Tu primer workflow

- Sin `pull_request`, las pruebas se ejecutan solo cuando el cambio ya está en `main`. La comprobación llega demasiado tarde para detener un error.
- Sin `permissions`, el job recibe lo que dé la configuración del repositorio. Hoy es lectura; si alguien cambia la configuración, el job cambia en silencio.
- Sin `actions/checkout`, la máquina no tiene el código. La carpeta `tests` no existe, y el último paso falla con "Start directory is not importable: 'tests'".

Los dos primeros problemas dejan la ejecución verde, así que nadie los nota. Solo el tercero la pone roja. El archivo reparado está [aquí](../../../practice/m00/first-workflow/answer/tests.yml). Superar el verificador no demuestra que un workflow sea seguro.

[Volver a la lección](../first-workflow/README.es.md)

## Comprobar workflows localmente

Los tres errores son `timeout-minute` sin la `s` final, `needs: tests` cuando el job se llama `test`, y `discover -s test` cuando la carpeta se llama `tests`.

1. La carpeta incorrecta en `discover -s test`. Para actionlint, un comando es solo texto; no conoce las carpetas de tu proyecto.
2. Ejecutar el comando. Termina con código 1 y dice que `test` no puede importarse. El verificador lo encontró solo porque el ejercicio le dice qué comando esperar.
3. El archivo reparado está [aquí](../../../practice/m00/checking-workflows-locally/answer/tests.yml). Todavía no está demostrado, por ejemplo: que un push lo inicia, que el runner puede descargar las actions, que los permisos bastan, que las pruebas pasan en esa máquina.

[Volver a la lección](../checking-workflows-locally/README.es.md)

## De un check fallido a la corrección

Primera parte. La API empieza a aceptar un movimiento de cero unidades, que no significa nada. Dos pruebas fallan, con una sola causa:

```text
FAIL: test_errors (test_server.ServerTests.test_errors)
AssertionError: 201 != 422
FAIL: test_invalid (test_stock.CheckMovementTests.test_invalid) (data={'sku': 'A', 'change': 0})
AssertionError: InvalidMovement not raised
Ran 9 tests in 1.084s
FAILED (failures=2)
```

El primer fallo se ve desde fuera: la API respondió 201 (creado) en lugar de 422 (inválido). El segundo señala la propia regla y muestra el dato que pasó: `'change': 0`. Devuelve la condición, y los dos desaparecen juntos.

Segunda parte. Quita `continue-on-error: true` del job y `|| true` del comando. El [archivo reparado](../../../practice/m00/a-failing-check/answer/tests.yml) es el mismo de las lecciones anteriores.

Cada línea oculta el fallo por sí sola. Solo con `|| true`, el comando siempre termina con código 0, así que el paso nunca falla. Solo con `continue-on-error`, el job falla y el workflow pasa de todos modos. El tercer problema del verificador desaparece con el segundo: el comando esperado no estaba ahí solo.

[Volver a la lección](../a-failing-check/README.es.md)
