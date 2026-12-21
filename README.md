# CesarHeredero.github.io

Web pública de César Heredero: política de privacidad, ayuda y app-ads.txt de sus juegos.

No editar a mano: se genera desde el repo del juego (`web/generar.py`).


## Catálogo «Más juegos» (`juegos/`)

`juegos/catalogo.json` es la fuente única de la sección «Más juegos» de todas las apps. Esta carpeta **sí** se edita
aquí a mano. Las apps lo descargan como mucho cada 12 horas, guardan una copia y cada una oculta su propio juego.
No hace falta sacar versión nueva de las apps para añadir un juego.

Para añadir un juego, **cuando ya esté publicado** en al menos una tienda (este repositorio es público):

1. Icono de 256 × 256 en `juegos/iconos/<id>.png`.
2. Una entrada en `games`. El orden de la lista es el orden en pantalla.
   - `id`: el valor de la propiedad `app` de PostHog en ese juego.
   - `bundleId`: el identificador, igual en las dos tiendas.
   - `name` y `tagline`: `en` y `es` obligatorios; `de`, `fr` y `zh` si se puede (si falta uno, sale en inglés).
   - `stores.ios`: `{ "appId": "<Apple ID>" }`, o `null` si aún no está publicado en la App Store.
   - `stores.android`: `{ "packageName": "<identificador>" }`, o `null` si aún no está en producción en Google Play.
3. `python3 juegos/validar.py`

`format` no se cambia: las apps publicadas ignoran un formato que no conocen.
