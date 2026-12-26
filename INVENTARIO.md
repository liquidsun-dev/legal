# INVENTARIO — legal

> Subinventario de este proyecto. Copia maestra en `silversun-dev/inventario` → `proyectos/legal.md`.
> **Estado: ✅ RELLENADO**

| Campo | Valor |
|---|---|
| Última actualización | 2026-12-19 |
| Actualizado por (sesión/rama) | sesión lanzada desde Etiquetas (tarea 14 de su PLAN-PLAY) — `main` |
| Tipo de app | **No es una app.** Web estática pública (GitHub Pages) con las políticas de privacidad de las apps de Liquid Sun, generadas por `gen.py` (una sola plantilla y una sola sección de derechos RGPD). Incluye `PUBLICIDAD.md`, un aviso permanente sobre cómo declarar anuncios. |
| **% listo para publicar** | 60 % (completitud para su propósito) |
| Justificación del % | Publicado y funcionando para 4 apps: Grabadora con Sello de Tiempo (`com.liquidsun.grabadora`, con AdMob y UMP), Cuentakilómetros (`app.nosceipsum.cuentakm`), Ping Silver, antes Sun Bell (`com.liquidsun.pingsilver`, con AdMob y alias `pingcoins.html`) y Sol (sin ID de paquete). `python3 gen.py` genera 5 páginas idénticas a las del repo. **Faltan políticas** de GymTonic (solo existe en una rama sin fusionar y no cuadra con la app real) e Ingles (destino Google Play). Probablemente también de Descorche (vinos), NumiScore (numiscode), ON Umbra (ON) y Reflejo Interno, que ya tienen logo en la rama `brand/`. No hay versión en inglés ni página de borrado de cuenta. |
| Destino previsto | Web pública: GitHub Pages, que en el plan gratuito exige repo público. Son las URL que se ponen en Play Console. |

## 1. Trabajo autónomo pendiente (lo que Claude puede hacer solo)
| # | Tarea | Tokens estimados |
|---|---|---|
| 1 | Traer la política de GymTonic de la rama `laughing-hawking` a `gen.py` y reescribirla según lo que hace de verdad el repo GymTonic: servidor Flask, datos de salud del art. 9 RGPD, cifrado, Open Food Facts y cobro | 100k |
| 2 | Política de Ingles: MyMemory, dictionaryapi.dev, compra Pro con Play Billing y, si se decide, AdMob | 80k |
| 3 | Políticas de las demás apps que se vayan a publicar (Descorche, NumiScore, ON Umbra, Reflejo Interno…): leer cada repo y redactarla, ~60k por app | 240k |
| 4 | Revisar la política de Sol: el repo usa OSRM para las rutas (la política dice OSM), y añadir el ID de paquete cuando exista | 30k |
| 5 | Fusionar a mano solo las carpetas `brand/` (rama `awesome-cori`) y/o `marca/` (rama `sweet-dijkstra`), sin arrastrar sus versiones antiguas de `gen.py` ni de las páginas | 50k |
| 6 | Página de eliminación de cuenta y datos, que Play exige cuando la app tiene cuentas (Sun Bell con Supabase), y actualizar la política de Sun Bell antes de conectar el backend | 80k |
| 7 | Versión en inglés de todas las políticas (`gen.py` con dos idiomas) | 120k |
| 8 | Script de coherencia: comparar cada política con el repo de su app (AdMob, permisos, `applicationId`) y avisar si no coinciden | 40k |
| | **TOTAL** | **~740k** |

## 2. Decisiones pendientes (las toma el usuario)
- [ ] Qué apps necesitan política ya (GymTonic, Ingles, Descorche, NumiScore, ON, Reflejo Interno…) y con qué nombre y paquete definitivos.
- [ ] Ramas sin fusionar: qué hacer con la política de GymTonic (`laughing-hawking`) y con los logos. ¿Se quedan en este repo público `brand/` (10 logos SVG, `awesome-cori`) o `marca/` (iconos de lanzador PNG de 512 px, `sweet-dijkstra`), o se van a otro sitio? Después, borrar las ramas obsoletas.
- [ ] Sol y Cuentakilómetros dicen «no muestra publicidad». Si alguna va a llevar anuncios, hay que cambiarlo antes, según la regla de `PUBLICIDAD.md`.
- [ ] ¿Publicar las políticas también en inglés, para fichas de Play fuera de España?
- [x] ~~Nombre definitivo de Sun Bell/PingCoins~~ → **CERRADO (10-10-2026): Ping Silver, `com.liquidsun.pingsilver`.** Política en `pingsilver.html`; `sunbell.html` y `pingcoins.html` siguen sirviendo el mismo texto.

## 3. Pruebas manuales que tiene que hacer el usuario
- [ ] Abrir en el navegador las 5 páginas y el índice (incluida `pingcoins.html`) y comprobar que cargan.
- [ ] Comprobar en Settings → Pages que GitHub Pages sigue activo sobre `main` (raíz).
- [ ] En Play Console, comprobar que cada app apunta a su URL plana (`…/legal/<app>.html`), no a una con carpeta, que da 404.
- [ ] Comprobar que el paquete de cada política (`com.liquidsun.grabadora` ✔ revisado 2026-10-11, `app.nosceipsum.cuentakm`, `com.liquidsun.pingsilver`) coincide con el `applicationId` real del AAB.
- [ ] Comprobar que el formulario de Seguridad de los datos y la casilla «Contiene anuncios» de cada ficha dicen lo mismo que su política.

## 4. Cómo probar la app
- Enlace / acceso directo: https://silversun-dev.github.io/legal/ (índice). Páginas: `grabadora.html`, `cuentakm.html`, `pingsilver.html` (y sus alias `sunbell.html` y `pingcoins.html`), `sol.html`, `planta.html`. No se ha podido comprobar desde aquí.
- Instrucciones: en local, `python3 gen.py` regenera las páginas; luego `python3 -m http.server` y abrir `http://localhost:8000/`.

## 5. Peligros, problemas y avisos
- ⚠️ **La política de GymTonic de la rama `laughing-hawking` describe otra app.** Habla de una app móvil sin servidor propio, con todo guardado en el teléfono. El repo GymTonic es un servidor Flask con datos de salud cifrados (lesiones, medicación, peso) y un plan de pago. Publicarla tal cual sería afirmar algo falso, que es justo lo que `PUBLICIDAD.md` prohíbe.
- ⚠️ **Ramas con trabajo sin fusionar**:
  - `awesome-cori` (10 sep): `brand/` con 10 logos y su generador.
  - `sweet-dijkstra` (10 sep): `marca/` con iconos de lanzador.
  - `laughing-hawking` (21 sep): política de GymTonic.
  
  Las tres son anteriores a Sun Bell: una fusión normal borraría `sunbell.html` y devolvería `pingcoins.html` a su versión antigua. Hay que traer solo las carpetas o bloques nuevos. `sunbell-politica-anuncios` ya está en `main`.
- ⚠️ **Faltan políticas**: Ingles y GymTonic tienen Google Play como destino posible. Descorche, NumiScore, ON Umbra y Reflejo Interno tienen logo preparado pero no política. Play rechaza una app sin URL de política.
- ⚠️ **Sol y Cuentakilómetros afirman «no muestra publicidad».** El inventario de Sol contempla AdMob si se publica con Capacitor. Si llegan anuncios sin cambiar la página, la política quedaría falsa.
- ⚠️ **Sol**: la política atribuye el cálculo de rutas a OpenStreetMap, pero el repo usa OSRM (servidor de demostración, solo uso no comercial). Hay que declarar bien los terceros. El `pkg` está vacío.
- ⚠️ **Sun Bell**: la política dice que solo la publicidad saca datos del dispositivo. El repo ping-coin prevé Supabase (cuentas, fotos, medidas): antes de conectarlo hay que actualizar la política y añadir una URL de eliminación de cuenta.
- ✅ El paquete de Ping Silver (antes Sun Bell) quedó fijado el 10-10-2026 en `com.liquidsun.pingsilver`; la política ya lo usa. No borrar los alias `sunbell` y `pingcoins`.
- ⚠️ Solo en español: las fichas de Play en otros países necesitan, como mínimo, la política en inglés.
- ⚠️ Repo público a propósito: contiene el nombre completo y el correo del responsable, como exige el RGPD. No se han encontrado secretos ni claves. `gen.py` regenera exactamente los HTML versionados.

## 6. Historial de sesiones
| Fecha | Qué se hizo | % tras la sesión |
|---|---|---|
| 2026-09-22 | Creada plantilla vacía de inventario | — |
| 2026-09-22 | Análisis inicial y relleno del inventario | 60% |
| 2026-10-08 | `cuentakm.html`: apartado «Informes de errores» (Firebase Crashlytics desde la 1.0.2) y Google Fonts/cdnjs solo hasta la 1.0.1. Cambio hecho en `gen.py` y regenerado | 60% |
| 2026-10-10 | Sun Bell pasa a llamarse **Ping Silver** (`com.liquidsun.pingsilver`): nueva `pingsilver.html`; `sunbell.html` y `pingcoins.html` sirven el mismo texto como alias. Cambio en `gen.py` y regenerado | 60% |
| 2026-10-11 | `grabadora.html` reescrita para la app actual: nombre y paquete nuevos (`com.liquidsun.grabadora`), sello de tiempo (solo SHA-256 a FreeTSA/DigiCert/OpenTimestamps), Play Integrity, transcripción Whisper/Vosk en el móvil y la de directo desactivada por defecto, Pro con Google Play, cámara, grabación programada y copias en Descargas. Cambio en `gen.py` y regenerado | 60% |
| 2026-10-16 | Política de **PLANTA** (`planta.html`, `liquidsun.planta`): datos solo en el móvil, un banner de AdMob con consentimiento UMP, copia de seguridad por Compartir, sin más permisos que Internet | 60% |
| 2026-11-17 | Políticas de **Ayudas para mí**, **Precio de la luz** y **Oposiciones BOE** (apps con el servidor `api.liquidsun.es`): sin cuenta, identificador al azar + perfil/palabras en el servidor (UE), IP sin guardar, borrado desde la app y caducidad a 12 meses, AdMob con UMP, aviso de app no oficial. Generadas con `gen-servidor.py`; enlazadas en `index.html` | 60% |
| 2026-11-17 | **Aviso legal (LSSI-CE)** en todas las políticas y en el índice: titular, NIF y domicilio (dirección verificada en Google Payments; NIF dado por el usuario). En `gen.py` (plantilla, también la usa `gen-servidor.py`) y a mano en `minutero.html` y `sol-en.html` | 60% |
| 2026-11-23 | Política de **Cuida** (`cuida.html`, `com.liquidsun.cuida`): sin servidor, datos de salud solo en el móvil, compartir solo con el menú Compartir, AdMob (banner, pantalla completa, apertura y recompensa) con UMP, Premium por Play Billing, avisos locales, no es producto sanitario. Generada con `gen-cuida.py`, enlazada en `index.html` y publicada | 60% |
| 2026-11-25 | Política de **Etiquetas de Envío y Vídeo** (`etiquetas.html` + `etiquetas-en.html`, `com.liquidsun.etiquetas`): todo en el móvil, vídeos/fotos solo a la galería o por Compartir, permisos de cámara, micrófono, almacenamiento (Android ≤ 9) y portapapeles, Premium por suscripción de Play con sello de autenticidad (clave en Android Keystore; solo el SHA-256 del acta va a FreeTSA, DigiCert y OpenTimestamps), AdMob con UMP. Generada con `gen-etiquetas.py`, inglés a mano, enlazadas en `index.html`. El modo «Móvil y PC» no se declara porque no está en la versión de Play: si llega a publicarse, hay que añadirlo antes | 60% |
| 2026-12-19 | Política de **Petwise** (`petwise.html`, `com.liquidsun.petwise`): todo en el móvil, sin internet, sin anuncios ni compras, ubicación solo en paseos con GPS, aviso diario local, copias cifradas opcionales, copia automática de Android desactivada, no es servicio veterinario. Generada con `gen-petwise.py`, enlazada en `index.html` y publicada | 60% |
| 2026-12-23 | Petwise pasa a llamarse **Petnario** (`petnario.html`, `com.liquidsun.petnario`). Publicada el 23-12. `petwise.html` se queda sin enlazar | — |
| 2026-12-23 | **Petnario** con anuncios (versión 73): AdMob, consentimiento y datos que trata Google. Lo del móvil sigue sin salir de él | — |
| 2026-12-23 | Ping Silver: política rehecha a lo que hace la app (sin fotos ni comunidad, con lo que recoge AdMob) y versión inglesa `pingsilver-en.html`. Aviso en `gen.py`: al ejecutarlo borra del índice las apps de los otros generadores | igual |
| 2026-12-25 | Política de **Guarda Garantías** (`garantias.html`, `com.liquidsun.garantias`): compras y fotos solo en el móvil, lectura del ticket en el teléfono (ML Kit), AdMob y pago único Pro | igual |
| 2026-12-26 | Políticas de las siete apps de diciembre (Presupuesto, Dato del Día, Cumpleaños, Escapadas, Nevera, Baño y Fuente, Decide Bien), en español e inglés, con `gen-apps-utiles.py`. |
