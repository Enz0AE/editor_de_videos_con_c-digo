# Editor de piezas · reels-flyers-carruseles

Editor básico para reels verticales (1080 × 1920), flyers y carruseles (1080 × 1350). Con él podés:

- cambiar fotos arrastrándolas sobre el video;
- editar textos con doble clic sobre la vista previa;
- mover elementos;
- ordenar y mover textos, imágenes y logo desde el panel de *Capas*;
- tocar el código (HTML, CSS y animación GSAP);
- exportar el reel como **MP4** o como **HTML** para HyperFrames;
- exportar un flyer como **PNG** y un carrusel como **ZIP** con un PNG por diapositiva.

No hace falta instalar librerías: GSAP y mp4-muxer ya vienen dentro de la carpeta `lib/`.

## Qué necesitás instalar

| Programa | Para qué | Obligatorio |
| --- | --- | --- |
| [Node.js 18 o más nuevo](https://nodejs.org/es) (versión LTS) | Levantar el servidor local con `npx`. También sirve para HyperFrames. | Sí (o Python, ver abajo) |
| Google Chrome o Microsoft Edge (actualizados) | Usar el editor y exportar MP4. Firefox y Safari no exportan MP4. | Sí |
| [Python 3](https://www.python.org/downloads/) | Alternativa a Node.js para el servidor local. | No |

Para comprobar que Node.js quedó instalado, abrí una terminal (PowerShell) y escribí:

```
node -v
```

Tiene que mostrar `v18` o un número mayor.

## Cómo abrirlo en tu computadora

El editor carga las plantillas desde archivos. Por eso **no funciona con doble clic en `index.html`**: hay que abrirlo desde un servidor local.

### Opción 1: doble clic en `iniciar.bat` (Windows)

Abre un servidor en `http://localhost:8080` y el navegador. Para cerrarlo, cerrá la ventana negra.

### Opción 2: desde la terminal

En PowerShell, dentro de esta carpeta:

```
npx --yes http-server -c-1 -p 8080 -o
```

Si usás Python en lugar de Node.js:

```
python -m http.server 8080
```

Después abrí `http://localhost:8080` en Chrome o Edge.

## Cómo se usa

1. **Elegí la plantilla** en el menú de arriba.
2. **Cambiá una foto.** Arrastrala sobre la imagen del video, o sobre su tarjeta en la pestaña *Contenido*. También podés tocar *Cambiar*. Las fotos se achican a 1600 px.
3. **Cambiá un texto.** Hacé doble clic sobre el texto en el video, escribí y apretá Enter o Esc. También se puede escribir en la pestaña *Contenido*.
   - Lo que está en celeste es el resaltado de color. Si borrás todo el título, se pierde el resaltado.
4. **Mové algo.** Arrastrá el texto o la imagen en la vista previa.
5. **Editá el código.** Las pestañas *HTML*, *CSS* y *Animación* se aplican solas al dejar de escribir.
   - Cada bloque con `data-start` y `data-duration` aparece solo en ese tramo, en segundos.
   - En *Animación* usás `tl`, que es la línea de tiempo de GSAP, y `root`, que es el contenedor del reel.
   - Ejemplo: `tl.from("#h1", { y: 50, opacity: 0, duration: 0.5 }, 0.2);`
6. **Usá Deshacer y Rehacer** con los botones o con Ctrl+Z y Ctrl+Shift+Z.
   - *Volver al original* descarta los cambios de esa plantilla.
7. **Exportá.**
   - *Exportar MP4* arma el video cuadro por cuadro, a 30 fps. Un reel de 16 s tarda alrededor de 1 minuto. El archivo se descarga solo.
   - *Descargar HTML* baja el reel en un solo archivo, con fotos y fuentes incluidas, listo para HyperFrames.

## Capas

Debajo de la vista previa está el panel *Capas*, con los textos, imágenes, logo y formas que se ven en ese momento (en un reel, los de ese segundo; en un carrusel, los de esa diapositiva).

- La primera capa está adelante y la última, atrás.
- **Elegir:** tocá una capa en la lista o el elemento en la vista previa. Queda marcado en celeste.
- **Mover:** arrastrala en el video, aunque otra capa la tape. Con las flechas del teclado se mueve de a 1 px, con Shift + flechas de a 10 px. Esc la deselecciona.
- **Guías de centro:** mientras arrastrás, aparece una línea rosa vertical cuando el elemento queda centrado a lo ancho, y una horizontal cuando queda centrado a lo alto. Si lo acercás al centro, se acomoda solo.
- **Tamaño (zoom):** con una capa elegida aparecen cuatro esquinas blancas. Arrastrá una para agrandarla o achicarla desde el centro. También podés usar la rueda del mouse sobre la vista previa, o las teclas `+` y `-`. La tecla `0` la vuelve al 100 %. Sirve, por ejemplo, para hacer zoom a la foto de fondo. Se guarda como `scale` en el HTML.
- **Adelante o atrás:** arrastrá una capa sobre otra en la lista, o usá los botones *Adelante* y *Atrás*. Se guarda como `z-index` en el HTML y se puede deshacer.
- **Barra de la izquierda de la vista previa:** con una capa elegida podés:
  - *Duplicar* (Ctrl+D): crea una copia un poco corrida.
  - *Copiar* (Ctrl+C): la guarda para pegarla en esta pieza o en otra. Al pegarla en otra pieza conserva su tamaño y estilo.
  - *Pegar* (Ctrl+V): la pone al lado de la capa elegida. Si no hay ninguna elegida, la pone en la diapositiva o escena actual.
  - *Eliminar* (Supr): la borra.
  - Todo se puede deshacer con Ctrl+Z.
- Si un elemento está dentro de un bloque que ya tiene su propio orden o una animación de transformación, el cambio de orden puede quedar limitado a ese bloque.

## Flyers y carruseles

- Están en el menú de arriba, en los grupos *Flyers* y *Carruseles*. Se editan igual que un reel: fotos, textos, mover y código.
- En un carrusel, la barra de abajo muestra la diapositiva actual (por ejemplo `3 / 5`). Pasá con ‹ › o con las flechas del teclado.
- *Duplicar* copia la diapositiva actual justo después. *Eliminar* la borra. Las dos cosas se pueden deshacer.
- La pestaña *Contenido* muestra solo las fotos y textos de la diapositiva que estás viendo.
- *Exportar PNG* baja el flyer como imagen. En un carrusel, *Exportar PNG (ZIP)* baja un `.zip` con `nombre-01.png`, `nombre-02.png`, etc., en el orden para subir a Instagram.
- En el HTML, cada diapositiva es un bloque con el atributo `data-slide`.

Los cambios se guardan automáticamente en el navegador, en IndexedDB. Si cambiás de navegador o borrás los datos del sitio, se pierden. Para guardar una versión, usá *Descargar HTML*.

## Importar reels, flyers y carruseles nuevos

Cuando te pase una pieza nueva, va a venir en uno de estos dos formatos:

- un `.json` del editor;
- un `.html` (de HyperFrames para reels, o con los estilos incluidos para flyers y carruseles).

El editor reconoce solo qué es: si tiene bloques `data-slide` es un carrusel, si tiene tiempos (`data-start`) es un reel y si no, un flyer.

Para abrirlo:

1. Tocá **Importar** arriba y elegí el archivo.
2. La pieza aparece en el menú, en **Importados**, con fotos, textos y animación listos para editar.

Queda guardado en el navegador. Para llevarlo a otra computadora o respaldarlo, usá **Guardar .json** y después importá ese archivo donde lo necesites.

## Piezas del calendario para importar

En la carpeta `piezas-para-importar/` están las piezas ya hechas, en formato del editor (`.json`), con un nombre que empieza por el día y la hora: por ejemplo, `07dic-1230-reel-...`.

1. Tocá **Importar** y elegí uno de esos archivos. Podés repetirlo con cada uno.
2. La pieza aparece en el menú, en **Importados**, y queda guardada en el navegador.
3. Editala y exportala como siempre: MP4 para reels, PNG para flyers y ZIP para carruseles.

El flyer del 09/12 de las 20:00 ("Centro de servicio autorizado") ya viene incluido en el menú, en *Flyers*.

Para convertir fuentes nuevas, en `herramientas/` están `fuente2json.py` (flyers y carruseles hechos en HTML) e `inline.py` (reels de HyperFrames: deja las fotos dentro del HTML para importarlo).

## Renderizar con HyperFrames (opcional)

Sirve para sacar un MP4 desde la terminal, por ejemplo para sumar audio o renderizar varios reels.

```
npx --yes hyperframes@0.10.10 init mi-reel --resolution=portrait
```

1. Reemplazá `mi-reel/index.html` por el HTML que descargaste del editor.
2. Ejecutá:

```
cd mi-reel
npx --yes hyperframes@0.10.10 render -o reel.mp4 .
```

## Estructura de la carpeta

```
index.html             el editor (todo el código de la interfaz)
lib/gsap.min.js        GSAP 3.12.5 (animaciones)
lib/mp4-muxer.js       mp4-muxer 5.1.3 (arma el archivo MP4)
templates/*.json       plantillas: tipo (kind), medidas, html, css, js y duración
assets/img/            fotos y logos de las plantillas
assets/fonts/          Chivo, Work Sans y JetBrains Mono (manual de marca)
iniciar.bat            abre el servidor local en Windows
```

## Agregar una plantilla nueva

1. Copiá un archivo de `templates/`, por ejemplo `instalacion.json`, con otro nombre: `mi-reel.json`.
2. Cambiale `id`, `name`, `desc`, `duration`, `html`, `css` y `js`. Para un flyer o carrusel usá `"kind": "flyer"` o `"kind": "carrusel"`, `"duration": 0` y `"height": 1350`.
3. En `index.html`, buscá `const BUILTIN=[` y agregá `'mi-reel'` a la lista.
4. Las fotos nuevas van en `assets/img/`. En el HTML se usan como `src="assets/img/archivo.jpg"`.

## Problemas comunes

| Problema | Solución |
| --- | --- |
| La página dice "No se pudieron cargar las plantillas". | Abriste el `index.html` con doble clic. Usá `iniciar.bat` o el servidor local. |
| "Para exportar MP4 usá Chrome o Edge". | El navegador no tiene WebCodecs. Actualizá Chrome o Edge. |
| La animación no se mueve después de editar el código. | Mirá el mensaje en rojo de la pestaña *Animación*: muestra el error de JavaScript. |
| `npx` no se reconoce como comando. | Instalá Node.js y abrí una terminal nueva. |
