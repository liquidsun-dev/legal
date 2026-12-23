# -*- coding: utf-8 -*-
import os, html

MARCA   = "Liquid Sun"
TITULAR = "Juan Antonio Hernández López"
EMAIL   = "liquidsun.dev@gmail.com"
FECHA   = "8 de septiembre de 2026"   # por defecto; cada app puede llevar la suya

CSS = """
:root{--bg:#fbfbfc;--fg:#1a1c22;--fg2:#4a4d59;--line:#e0e0e7;--acc:#2f3a8f;--card:#fff}
@media(prefers-color-scheme:dark){:root{--bg:#14151a;--fg:#e9e9f0;--fg2:#b0b2be;--line:#2e3038;--acc:#96a0f0;--card:#1c1e25}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
.w{max-width:44rem;margin:0 auto;padding:2.5rem 1.25rem 5rem}
a{color:var(--acc)}
h1{font-size:1.85rem;line-height:1.2;margin:0 0 .4rem}
h2{font-size:1.15rem;margin:2.4rem 0 .6rem;padding-bottom:.35rem;border-bottom:1px solid var(--line)}
.sub{color:var(--fg2);font-size:.95rem;margin:0 0 .3rem}
.meta{color:var(--fg2);font-size:.85rem;margin:1.4rem 0 0;padding-top:1rem;border-top:1px solid var(--line)}
p{margin:.8rem 0}
ul{margin:.7rem 0;padding-left:1.3rem}
li{margin:.35rem 0}
table{border-collapse:collapse;width:100%;margin:1rem 0;font-size:.92rem;display:block;overflow-x:auto}
th,td{text-align:left;padding:.55rem .7rem;border-bottom:1px solid var(--line);vertical-align:top}
th{font-weight:600;font-size:.78rem;text-transform:uppercase;letter-spacing:.05em;color:var(--fg2)}
.box{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--acc);padding:.9rem 1.1rem;margin:1.2rem 0;font-size:.95rem}
.box p{margin:.35rem 0}
code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.87em;background:var(--card);border:1px solid var(--line);padding:.1em .35em;border-radius:3px}
footer{margin-top:3rem;padding-top:1rem;border-top:1px solid var(--line);font-size:.85rem;color:var(--fg2)}
"""

DERECHOS = """<h2>Tus derechos</h2>
<p>El Reglamento General de Protección de Datos te reconoce el derecho a acceder a tus datos,
rectificarlos, suprimirlos, limitar u oponerte a su tratamiento y solicitar su portabilidad.</p>
<p>En esta aplicación la mayoría de esos derechos los ejerces tú directamente y sin
intermediarios: los datos están en tu dispositivo, y desinstalar la aplicación o borrar sus
datos desde los ajustes de Android los elimina por completo. No conservamos ninguna copia
que podamos devolverte o borrar en tu nombre.</p>
<p>Para cualquier consulta sobre este tratamiento puedes escribir a <a href="mailto:{email}">{email}</a>.
Si consideras que tus datos no se han tratado correctamente, puedes presentar una reclamación
ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es">www.aepd.es</a>).</p>"""

MENORES = """<h2>Menores</h2>
<p>Esta aplicación no está dirigida a menores de 14 años y no recopila deliberadamente
datos de menores de esa edad.</p>"""

CAMBIOS = """<h2>Cambios en esta política</h2>
<p>Si una versión futura de la aplicación trata datos de otra forma, esta página se
actualizará antes de publicar esa versión, y la fecha del encabezado lo reflejará.</p>"""

APPS = [
 dict(slug="grabadora", nombre="Grabadora con Sello de Tiempo", pkg="com.liquidsun.grabadora",
  fecha="11 de octubre de 2026",
  claim="Graba audio y genera un acta de integridad con hora, ubicación, huella SHA-256 y sello de tiempo.",
  cuerpo="""
<h2>Resumen en tres frases</h2>
<div class="box">
<p>Las grabaciones, las transcripciones y las actas <strong>se quedan en tu teléfono</strong>. No hay
cuenta de usuario, no hay servidor propio y la app no sube ningún audio a ninguna parte.</p>
<p>Para sellar cada grabación se envía a una autoridad de sellado <strong>solo su huella
SHA-256</strong>, de la que no se puede obtener nada del contenido.</p>
<p>Lo demás que sale del dispositivo es la publicidad (con tu consentimiento) y, solo si tú
la activas, la transcripción en directo del reconocedor de voz de Android.</p>
</div>

<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Grabaciones de audio</td><td>Es la función principal de la app</td><td>En tu dispositivo</td></tr>
<tr><td>Fotos y vídeos (versión Pro)</td><td>Adjuntarlos como prueba sellada</td><td>En tu dispositivo</td></tr>
<tr><td>Ubicación (GPS)</td><td>Incluir la coordenada en el acta. <strong>Opcional</strong>: si la rechazas, la app funciona igual</td><td>En tu dispositivo</td></tr>
<tr><td>Fecha, hora y zona horaria</td><td>Sellar el acta</td><td>En tu dispositivo</td></tr>
<tr><td>Huella SHA-256 de cada acta</td><td>Obtener un sello de tiempo independiente</td><td>FreeTSA o DigiCert, y los servidores públicos de OpenTimestamps</td></tr>
<tr><td>Identificador de publicidad</td><td>Mostrar anuncios</td><td>Google AdMob, solo con tu consentimiento</td></tr>
</table>

<h2>Sello de tiempo</h2>
<p>Al terminar cada grabación, la app calcula la huella SHA-256 del acta (una cadena de 32
bytes) y la envía a una autoridad de sellado de tiempo (<strong>FreeTSA</strong>, o
<strong>DigiCert</strong> como reserva) y a los servidores públicos de
<strong>OpenTimestamps</strong>. Con esa huella no se puede reconstruir ni el audio ni ningún
otro dato: solo sirve para demostrar después que el acta ya existía en ese momento. Como en
cualquier conexión a internet, esos servicios reciben tu dirección IP.</p>
<p>La app también pide a Google Play un token de <strong>Play Integrity</strong>, que indica si
el teléfono y la app son auténticos. El token se guarda en el acta, dentro del teléfono.</p>

<h2>Transcripción de voz</h2>
<p>Hay dos formas de transcribir, y puedes no usar ninguna:</p>
<ul>
<li><strong>Después de grabar, con Whisper o Vosk</strong>: la transcripción se hace <strong>dentro
del teléfono, sin internet</strong>. La primera vez la app descarga el modelo de voz
(de huggingface.co para Whisper o de alphacephei.com para Vosk). Esa descarga no envía
ningún dato tuyo, aparte de la dirección IP que recibe cualquier servidor.</li>
<li><strong>En directo mientras grabas</strong>: <strong>desactivada salvo que la actives</strong>
en los ajustes. Usa el reconocedor de voz del propio sistema Android, que según la
configuración del teléfono y el fabricante puede procesar la voz en el dispositivo o
enviarla a los servidores de Google. Ese tratamiento lo realiza Google, no esta
aplicación, y se rige por la política de privacidad de Google enlazada más abajo.</li>
</ul>

<h2>Publicidad</h2>
<p>La aplicación es gratuita y se financia con anuncios de <strong>Google AdMob</strong>. Antes de mostrar
ningún anuncio, la app te pide consentimiento mediante el formulario oficial de Google
(User Messaging Platform), tal y como exige la normativa europea.</p>
<p>Puedes cambiar o retirar tu consentimiento en cualquier momento desde las opciones de
privacidad dentro de la propia aplicación. Si lo rechazas, seguirás viendo anuncios, pero
no personalizados.</p>
<p>El tratamiento que Google hace de esos datos se rige por su propia política:
<a href="https://policies.google.com/privacy">policies.google.com/privacy</a>.</p>

<h2>Versión Pro</h2>
<p>La suscripción Pro quita los anuncios y añade funciones. El pago lo gestiona por completo
<strong>Google Play</strong>: la app no ve ni guarda tus datos de pago, y no envía nada de
la compra a ningún servidor propio.</p>

<h2>Permisos que pide la aplicación</h2>
<ul>
<li><strong>Micrófono</strong> — imprescindible: sin él no hay grabación.</li>
<li><strong>Cámara</strong> — solo para hacer fotos o vídeos como prueba (versión Pro).</li>
<li><strong>Ubicación precisa y aproximada</strong> — opcional, solo para el acta.</li>
<li><strong>Notificaciones</strong> — para el aviso permanente mientras se graba, que Android exige.</li>
<li><strong>Servicio en primer plano (micrófono)</strong> — para que la grabación no se corte al apagar la pantalla.</li>
<li><strong>Alarmas exactas e inicio del teléfono</strong> — para las grabaciones programadas (versión Pro).</li>
<li><strong>Internet</strong> — para los sellos de tiempo, la publicidad y la descarga de los modelos de voz.</li>
</ul>
<p>Mientras se graba, Android muestra siempre su propio indicador de micrófono en la barra de
estado, además de la notificación de la aplicación. Esta app no puede ocultar ninguno de los dos.</p>

<h2>Conservación y copias de seguridad</h2>
<p>Los archivos permanecen en tu dispositivo hasta que tú los borras. Para que no pierdas tus
grabaciones si desinstalas la app, cada grabación, foto o vídeo se copia también en
<code>Descargas/GrabadoraConSello/Copias</code>, dentro de tu propio teléfono. Esas copias
siguen ahí después de desinstalar y la app puede recuperarlas al volver a instalarla; si no
las quieres, desactívalas en los ajustes de la app o bórralas desde esa carpeta.</p>
<p>La copia de seguridad automática de Android solo guarda tus preferencias de la app, nunca
grabaciones ni actas.</p>

<h2>Un aviso sobre grabar conversaciones</h2>
<p>Las reglas sobre grabar una conversación cambian según el país. En España es legal grabar
una conversación en la que tú participas, pero difundirla puede no serlo. Esta aplicación es
una herramienta: el uso que hagas de las grabaciones es responsabilidad tuya.</p>
"""),

 dict(slug="cuentakm", nombre="Cuentakilómetros", pkg="liquidsun.cuentakm",
  fecha="8 de octubre de 2026",
  claim="Gasolineras con los precios publicados por el Ministerio (app independiente, no oficial), reparto de gastos por tramos y consumo real por vehículo.",
  cuerpo="""
<h2>Resumen en tres frases</h2>
<div class="box">
<p>No hay cuenta de usuario, no hay registro y <strong>tus vehículos, repostajes y trayectos no
salen del teléfono</strong>.</p>
<p>La aplicación <strong>se financia con publicidad</strong> de Google AdMob, y dentro de la
Unión Europea se te pregunta antes.</p>
<p>Desde la versión 1.0.2 envía además <strong>informes técnicos de errores</strong> (qué falló
y dónde, sin tus datos) para poder corregirlos. Publicidad e informes de errores son lo único
que sale del teléfono.</p>
</div>

<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Ubicación (GPS)</td><td>Encontrar gasolineras cercanas y medir tramos. <strong>Opcional</strong>: puedes buscar por provincia sin dar ubicación</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Vehículos, repostajes y gastos</td><td>Calcular consumo real y coste de propiedad</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Identificador de publicidad</td><td>Mostrar anuncios</td><td>Google AdMob, solo con tu consentimiento</td></tr>
<tr><td>Interacción con la aplicación</td><td>Medir los anuncios servidos</td><td>Google AdMob, solo con tu consentimiento</td></tr>
<tr><td>Informes de errores: tipo de fallo y dónde ocurrió, modelo de dispositivo, versiones de Android y de la app, e identificador aleatorio de instalación</td><td>Detectar y corregir fallos</td><td>Firebase Crashlytics (Google), desde la versión 1.0.2</td></tr>
</table>
<p>Tu ubicación se usa en el momento para ordenar resultados y calcular distancias. No se
envía a ningún servidor propio ni se guarda un historial de por dónde has pasado.</p>

<h2>Servicios de terceros que la aplicación consulta</h2>
<p>Para funcionar necesita pedir datos por internet. Cuando lo hace, el servicio consultado
recibe inevitablemente tu dirección IP, como en cualquier página web:</p>
<ul>
<li><strong>Ministerio para la Transición Ecológica</strong> — precios de carburantes publicados en sus datos abiertos (<a href="https://geoportalgasolineras.es">geoportalgasolineras.es</a>). Cuenta KM es una app independiente: no es oficial ni representa a ningún organismo público.
La consulta pasa por un intermediario técnico propio alojado en Cloudflare, que no
almacena ningún dato personal.</li>
<li><strong>OpenStreetMap</strong> — las imágenes del mapa.
(<a href="https://osmfoundation.org/wiki/Privacy_Policy">política de OSM</a>)</li>
<li><strong>Google Fonts y cdnjs</strong> — tipografías y la librería del mapa, <strong>solo hasta la
versión 1.0.1</strong>. Desde la 1.0.2 van incluidas dentro de la aplicación y no se consultan.</li>
</ul>
<p>Ninguna de esas consultas incluye tus datos de vehículos, repostajes ni gastos.</p>

<h2>Publicidad</h2>
<p>La aplicación es gratuita y se paga con anuncios de <strong>Google AdMob</strong>. Para
servirlos y medirlos, el SDK de AdMob accede al <strong>identificador de publicidad</strong>
del dispositivo y a datos de uso de la aplicación.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, la primera vez que abres
la aplicación se te pregunta si aceptas los anuncios personalizados. Puedes cambiar esa
decisión más adelante.</p>
<p>Puedes reiniciar o eliminar tu identificador de publicidad desde los ajustes de Android, en
<em>Google &rsaquo; Anuncios</em>. Ver un vídeo publicitario dentro de la aplicación quita los
anuncios durante dos horas.</p>
<p>La publicidad y los informes de errores (siguiente apartado) son lo <strong>único</strong>
que envía datos fuera del dispositivo. Tus vehículos, repostajes, trayectos y tu ubicación no
salen del teléfono.</p>

<h2>Informes de errores</h2>
<p>Desde la versión 1.0.2, para detectar y corregir fallos, la aplicación envía a
<strong>Firebase Crashlytics</strong> (Google Ireland Ltd.) un informe técnico cuando ocurre un
error: el tipo de fallo y en qué parte del código ocurrió, el modelo de dispositivo, las
versiones de Android y de la aplicación, y un identificador de instalación aleatorio de
Crashlytics. <strong>No incluye</strong> tu nombre, tu ubicación, tus trayectos ni tus datos de
vehículos o gastos, y no se usa para publicidad.</p>
<p>Base legal: interés legítimo en mantener la aplicación funcionando (art. 6.1.f del RGPD).
Más información en la <a href="https://firebase.google.com/support/privacy">página de privacidad de Firebase</a>.</p>

<h2>Permisos que pide la aplicación</h2>
<ul>
<li><strong>Ubicación precisa y aproximada</strong> — para las gasolineras cercanas y los tramos. Puedes denegarla y usar la búsqueda por provincia.</li>
<li><strong>Internet</strong> — para descargar los precios publicados y el mapa, y para la publicidad.</li>
</ul>

<h2>Conservación</h2>
<p>Todo se guarda en el almacenamiento local de la aplicación y permanece hasta que tú lo
borras. Al desinstalarla, se elimina por completo. Los informes de errores se conservan
90 días en Firebase Crashlytics y después se borran.</p>
"""),

# pingsilver-en.html está escrita a mano: al cambiar esta, cámbiala también.
 dict(slug="pingsilver", nombre="Ping Silver", pkg="com.liquidsun.pingsilver",
  alias=["sunbell", "pingcoins"], fecha="23 de diciembre de 2026",
  claim="Identifica monedas por su sonido y sus medidas, y ayuda a comprobar su metal.",
  cuerpo="""
<h2>Resumen en tres frases</h2>
<div class="box">
<p>El micrófono <strong>solo se activa cuando pulsas «Escuchar»</strong>, y se libera al terminar o al
pasar la app a segundo plano.</p>
<p><strong>No se graba audio y no se sube audio a ninguna parte.</strong> Del sonido solo se extraen
números: las notas que da la moneda.</p>
<p>No hay cuentas ni servidor propio. Lo único que sale del dispositivo es lo que necesita la
publicidad.</p>
</div>

<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Sonido captado por el micrófono</td><td>Calcular en el momento las notas de la moneda</td><td>Se procesa y se descarta. No se almacena</td></tr>
<tr><td>Medidas y pesos que anotas</td><td>Identificar la moneda y comprobar su metal</td><td>Solo en la memoria de tu dispositivo. No se guardan al cerrar la app, salvo que las guardes en una moneda tuya</td></tr>
<tr><td>«Mis monedas»: nombre, país, composición, medidas y notas de las monedas que guardas</td><td>Tener tu propia biblioteca y reconocerlas después</td><td>Solo en tu dispositivo. Puedes borrarlas en Monedas → Editar. Salen de él únicamente si tú compartes el archivo</td></tr>
<tr><td>Notas de las monedas que confirmas</td><td>Reconocerlas mejor la próxima vez</td><td>Solo en tu dispositivo. Puedes borrarlas con «Olvidar sonido»</td></tr>
<tr><td>Ajustes: calibración de la pantalla, idioma, pruebas desbloqueadas y número de usos</td><td>No tener que repetirlos y no pedir una valoración antes de tiempo</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Identificador de publicidad, dirección IP (de la que se deduce una ubicación aproximada), interacción con los anuncios y diagnósticos</td><td>Mostrar anuncios, medirlos y evitar fraudes</td><td>Google AdMob</td></tr>
</table>

<h2>Publicidad</h2>
<p>La aplicación es gratuita y se financia con anuncios de <strong>Google AdMob</strong>: un banner y
vídeos que tú decides ver para desbloquear pruebas extra.</p>
<p>En el Espacio Económico Europeo, el Reino Unido y Suiza, la app te pide consentimiento antes de
mostrar ningún anuncio, con el formulario oficial de Google (User Messaging Platform). Puedes
cambiarlo o retirarlo cuando quieras en Ayuda → «Opciones de privacidad de los anuncios». Si lo
rechazas, verás como mucho anuncios no personalizados.</p>
<p>El <strong>identificador de publicidad</strong> del dispositivo puedes restablecerlo o eliminarlo
desde los ajustes de Android, en Privacidad → Anuncios.</p>
<p>El tratamiento que Google hace de esos datos se rige por su propia política:
<a href="https://policies.google.com/privacy">policies.google.com/privacy</a>.</p>
<p>La publicidad es lo <strong>único</strong> con lo que la aplicación envía datos fuera del dispositivo.
Ni el sonido, ni las medidas, ni las monedas que identificas se comparten con el anunciante.</p>

<h2>Permisos que pide la aplicación</h2>
<ul>
<li><strong>Micrófono</strong> — para escuchar la moneda. Android muestra su indicador mientras está activo. Sin él puedes seguir identificando por las medidas.</li>
<li><strong>Internet y estado de la conexión</strong> — para la publicidad.</li>
<li><strong>Identificador de publicidad</strong> — lo añade el SDK de AdMob.</li>
</ul>

<h2>Recomendar y valorar la app</h2>
<p>«Compartir mis monedas» crea un archivo con las monedas que has guardado y abre el menú de compartir de
Android: tú eliges a quién se lo mandas. No pasa por ningún servidor nuestro.</p>
<p>«Recomendar la app» abre el menú de compartir de Android con un enlace a Google Play: tú eliges a
quién se lo mandas y la app no lo sabe. La valoración la gestiona Google Play.</p>

<h2>Lo que esta aplicación no es</h2>
<p>El resultado es <strong>orientativo</strong>. No es un peritaje ni un certificado de
autenticidad, y no sustituye la opinión de un profesional. Ninguna decisión de compra o
venta debería basarse únicamente en él.</p>

<h2>Conservación</h2>
<p>Lo que la app guarda en tu dispositivo permanece hasta que lo borras. Al desinstalarla, se elimina.</p>
<p>Tu respuesta al formulario de consentimiento de anuncios la guarda el propio componente de
Google en el dispositivo, para no volver a preguntártelo en cada arranque.</p>
<p><a href="./pingsilver-en.html">English version</a></p>
"""),

 dict(slug="all-in-ingles", nombre="All in Inglés", pkg="liquidsun.all.ingles",
  fecha="3 de diciembre de 2026",
  claim="Tarjetas, gramática, libros con diccionario y simulacros del B1, todo en una app.",
  cuerpo="""
<h2>Resumen en tres frases</h2>
<div class="box">
<p>No hay cuenta de usuario ni servidor propio: <strong>tu progreso, tus libros, tus palabras
y tus notas se quedan en el teléfono</strong>.</p>
<p>Solo sale del teléfono lo imprescindible para funcionar: la palabra que buscas cuando la
app no la conoce, el libro que eliges descargar y, mientras usas el micrófono, tu voz al
servicio de reconocimiento del propio sistema.</p>
<p>La versión gratuita muestra anuncios de Google AdMob, que trata un identificador de publicidad
de tu dispositivo según lo que elijas en la ventana de consentimiento; con Premium no hay anuncios.
La app no lleva analítica propia ni informes de errores, y la corrección con IA solo funciona si tú
pones tu propia clave.</p>
</div>

<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Tarjetas, progreso, notas de ejercicios, rachas y ajustes</td><td>Que la app recuerde por dónde vas</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Libros que subes o descargas y palabras que guardas</td><td>Leer con diccionario</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Tu nombre (opcional) y lo que escribas como «tu porqué»</td><td>Saludarte y recordártelo</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Palabras o frases que consultas al leer</td><td>Traducirlas cuando el diccionario interno no las tiene</td><td>MyMemory y dictionaryapi.dev (ver abajo)</td></tr>
<tr><td>Identificador de publicidad, datos del dispositivo, dirección IP e interacción con los anuncios (solo en la versión gratuita)</td><td>Mostrar y medir anuncios y prevenir el fraude</td><td>Google AdMob (ver «Anuncios y consentimiento»)</td></tr>
<tr><td>Tu voz, mientras usas el micrófono</td><td>Corregir la pronunciación y transcribir el Speaking</td><td>El reconocimiento de voz de tu teléfono (normalmente Google)</td></tr>
</table>

<h2>Servicios de terceros que la aplicación consulta</h2>
<p>Cuando la aplicación pide algo por internet, el servicio consultado recibe tu dirección IP,
como en cualquier página web:</p>
<ul>
<li><strong>MyMemory</strong> (Translated srl) — traduce la palabra o frase que consultas, solo
si no está en el diccionario interno de la app ni en tus tarjetas. Si escribes un correo en
Ajustes para ampliar el cupo diario, se envía con cada consulta.
(<a href="https://mymemory.translated.net/doc/privacy.php">política de MyMemory</a>)</li>
<li><strong>Free Dictionary API</strong> (dictionaryapi.dev) — definición y pronunciación de la
palabra consultada.</li>
<li><strong>Project Gutenberg</strong> — los libros del catálogo que eliges descargar.
(<a href="https://www.gutenberg.org/policy/privacy_policy.html">política de Project Gutenberg</a>)</li>
<li><strong>Google AdMob</strong> (Google Ireland Ltd.) — los anuncios de la versión gratuita y la
ventana de consentimiento.
(<a href="https://policies.google.com/technologies/partner-sites">cómo usa Google los datos</a>)</li>
<li><strong>Google Play</strong> — la compra de Premium y la ventana de valoración.</li>
</ul>
<p>Puedes apagar las consultas por internet en <em>Ajustes</em>: la app sigue funcionando con
su diccionario interno. Ninguna de esas consultas lleva tu progreso, tus notas ni tu nombre.</p>

<h2>Anuncios y consentimiento</h2>
<p>La versión gratuita muestra anuncios de Google AdMob: un banner en la parte de abajo (nunca
mientras lees ni durante un simulacro) y, como mucho, un anuncio a pantalla completa al terminar
un simulacro. La primera vez que abres la app en el Espacio Económico Europeo, el Reino Unido o
Suiza aparece la ventana de consentimiento de Google, donde eliges si aceptas anuncios
personalizados. Puedes cambiarlo cuando quieras en <em>Más → Privacidad de los anuncios</em>, y
restablecer o eliminar el identificador de publicidad en los ajustes de Android. Con Premium no se
cargan anuncios.</p>
<p>Base legal: el funcionamiento de la app y las consultas que pides, por ejecución del servicio
que solicitas; los anuncios personalizados, por tu consentimiento, que puedes retirar en cualquier
momento; los anuncios no personalizados y la prevención del fraude, por el interés legítimo de
mantener la app gratuita.</p>

<h2>Voz y micrófono</h2>
<p>El narrador usa la voz del propio teléfono, sin enviar nada. El micrófono solo se activa
cuando lo pulsas; el audio lo procesa el servicio de reconocimiento de voz de tu sistema
(en la mayoría de móviles Android, Google), con su propia política de privacidad. La app
recibe solo el texto reconocido y no guarda grabaciones.</p>

<h2>Corrección con inteligencia artificial (opcional)</h2>
<p>Si pones en <em>Ajustes</em> tu propia clave de la API de Anthropic, al pulsar «Corregir con
IA» el texto que has escrito (o la transcripción de lo que has dicho) y el enunciado de la tarea
se envían a <strong>Anthropic</strong> para corregirlos, con tu clave y a tu cargo. La clave se
guarda solo en tu dispositivo. Sin clave, esta función está apagada y no se envía nada.
(<a href="https://www.anthropic.com/legal/privacy">política de Anthropic</a>)</p>

<h2>Valorar y recomendar la app</h2>
<p>De vez en cuando la app puede abrir la ventana de valoración de Google Play; la gestiona
Google y la app no ve tu valoración. «Recomendar la app» abre el menú de compartir de tu
teléfono con un enlace a Google Play: tú eliges a quién se envía.</p>

<h2>Recordatorios</h2>
<p>Los avisos se programan dentro del propio teléfono (notificaciones locales). No pasan por
ningún servidor.</p>

<h2>Copia de seguridad</h2>
<p>La copia la generas tú y la guardas donde quieras (por ejemplo, en tu Drive). La app no la
envía a ninguna parte por su cuenta.</p>

<h2>Conservación</h2>
<p>Los datos permanecen en tu dispositivo hasta que borras los datos de la aplicación o la
desinstalas, que los elimina por completo. Antes de cambiar de móvil, haz una copia de
seguridad desde Ajustes. Tu respuesta a la ventana de consentimiento la guarda el propio componente
de Google en el dispositivo; lo que reciben Google y los demás servicios se rige por sus propias
políticas.</p>
"""),

 dict(slug="musica", nombre="All in Música", pkg="com.liquidsun.musica",
  fecha="14 de octubre de 2026",
  claim="Reproductor para la música que ya tienes en el móvil: estadísticas, editor, carátulas y modo coche.",
  cuerpo="""
<h2>Resumen en tres frases</h2>
<div class="box">
<p>No hay cuenta de usuario ni servidor propio: <strong>tu música, tus estadísticas, tus listas
y tus ajustes se quedan en el teléfono</strong>.</p>
<p>Solo sale del teléfono el título y el artista de las canciones cuya carátula o ficha
pides buscar, y los datos que necesitan los anuncios de la versión gratuita (con tu consentimiento).</p>
<p>Con Premium no hay anuncios. La compra la gestiona Google Play; la app solo sabe si es válida.</p>
</div>

<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>La lista de tus canciones (con el permiso de música y audio)</td><td>Encontrarlas y reproducirlas</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Estadísticas de escucha, estrellas, listas, canciones fijadas o mandadas al fondo, recortes, carátulas elegidas y ajustes</td><td>Ordenar tu música y recordar tus preferencias</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Nombre y dirección Bluetooth del coche (opcional)</td><td>Activar el modo coche al conectarte a él</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Título y artista de las canciones que buscas o identificas (o el nombre del archivo si no tiene etiquetas) y tus artistas más escuchados en «Descubrir música»</td><td>Carátulas, fichas de artista y recomendaciones, solo cuando tú lo pides</td><td>MusicBrainz, ListenBrainz y Cover Art Archive (ver abajo)</td></tr>
<tr><td>Identificador de publicidad, dirección IP, datos del dispositivo e interacción con los anuncios</td><td>Mostrar anuncios en la versión gratuita</td><td>Google AdMob, con tu consentimiento en Europa</td></tr>
</table>

<h2>Sensores y detección del coche</h2>
<p>Los sensores de proximidad, luz y movimiento se usan en el momento para reconocer gestos y
sacudidas; no se guardan ni se envían. Si activas «Al detectar que voy en coche», el servicio
de reconocimiento de actividad de Google Play services avisa a la app cuando empiezas o
terminas un trayecto; la app no guarda ese historial. Los anuncios por voz del modo coche
usan la voz del propio teléfono, sin enviar nada.</p>

<h2>Servicios de terceros que la aplicación consulta</h2>
<p>Cuando la aplicación pide algo por internet, el servicio consultado recibe tu dirección IP,
como en cualquier página web. Ninguna de estas consultas lleva un identificador tuyo:</p>
<ul>
<li><strong>MusicBrainz, ListenBrainz y Cover Art Archive</strong> (MetaBrainz Foundation) —
fichas de canciones y artistas, carátulas y artistas parecidos.
(<a href="https://metabrainz.org/privacy">política de MetaBrainz</a>)</li>
<li><strong>Google AdMob</strong> (Google Ireland Ltd.) — anuncios de la versión gratuita.
(<a href="https://policies.google.com/technologies/partner-sites">cómo usa Google los datos</a>)</li>
<li><strong>Google Play</strong> — la compra de Premium y la ventana de valoración.</li>
</ul>

<h2>Anuncios y consentimiento</h2>
<p>La versión gratuita muestra anuncios de Google AdMob. La primera vez que abres la app en el
Espacio Económico Europeo, el Reino Unido o Suiza aparece la ventana de consentimiento de Google,
donde eliges si aceptas anuncios personalizados. Puedes cambiarlo cuando quieras en
<em>Ajustes → Privacidad de los anuncios</em>, y restablecer o eliminar el identificador de
publicidad en los ajustes de Android.</p>
<p>Base legal: el funcionamiento de la app y las búsquedas que pides, por ejecución del servicio
que solicitas; los anuncios personalizados, por tu consentimiento, que puedes retirar en cualquier
momento; los anuncios no personalizados y la prevención del fraude, por el interés legítimo de
mantener la app gratuita.</p>

<h2>Permisos de Android</h2>
<ul>
<li><strong>Música y audio</strong>: encontrar y reproducir tus canciones.</li>
<li><strong>Notificaciones</strong>: controles de la música y avisos del modo coche.</li>
<li><strong>Mostrar sobre otras apps</strong> (opcional): botones flotantes del modo coche.</li>
<li><strong>Dispositivos cercanos / Bluetooth</strong> (opcional): reconocer el Bluetooth del coche.</li>
<li><strong>Actividad física</strong> (opcional): detectar que vas en coche.</li>
<li><strong>Internet</strong>: las búsquedas que pides y los anuncios.</li>
</ul>

<h2>Copia de seguridad</h2>
<p>La copia es un archivo que creas tú y guardas donde elijas. La app no la envía a ninguna parte
por su cuenta.</p>

<h2>Conservación</h2>
<p>Los datos permanecen en tu dispositivo hasta que borras los datos de la aplicación o la
desinstalas, que los elimina por completo. Lo que reciben Google o MetaBrainz se rige por sus
propias políticas.</p>
"""),

 dict(slug="sol", nombre="Solea", pkg="com.liquidsun.solea",
  fecha="15 de octubre de 2026",
  claim="A qué hora salir a caminar, correr o en bici: horas solares, meteorología y rutas.",
  cuerpo="""
<h2>Resumen en tres frases</h2>
<div class="box">
<p>No hay cuenta de usuario ni servidor propio. <strong>Tus ubicaciones guardadas, tus rutas y
tu historial de paseos se quedan en tu dispositivo.</strong></p>
<p>La aplicación de Android <strong>se financia con publicidad</strong> de Google AdMob, y dentro
de la Unión Europea se te pregunta antes. No hay analítica de ningún otro tipo.</p>
</div>

<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Ubicación (GPS o escrita por ti)</td><td>Calcular las horas solares y el tiempo de tu zona</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Paseos grabados con GPS, rutas y ajustes</td><td>Tu historial y no tener que volver a escribirlos</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Identificador de publicidad</td><td>Mostrar anuncios</td><td>Google AdMob, solo con tu consentimiento</td></tr>
<tr><td>Interacción con la aplicación</td><td>Medir los anuncios servidos</td><td>Google AdMob, solo con tu consentimiento</td></tr>
</table>
<p>Puedes usar la aplicación sin dar acceso al GPS: basta con escribir el nombre de una
ciudad o pegar unas coordenadas.</p>

<h2>Publicidad</h2>
<p>La aplicación de Android es gratuita y se paga con anuncios de <strong>Google AdMob</strong>.
Para servirlos y medirlos, el SDK de AdMob accede al <strong>identificador de publicidad</strong>
del dispositivo y a datos de uso de la aplicación.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, la primera vez que abres
la aplicación se te pregunta si aceptas los anuncios personalizados. Puedes cambiar esa
decisión cuando quieras en <em>Configuración &rsaquo; Privacidad de los anuncios</em>.</p>
<p>Puedes reiniciar o eliminar tu identificador de publicidad desde los ajustes de Android, en
<em>Google &rsaquo; Anuncios</em>. Más información en la
<a href="https://policies.google.com/technologies/ads">página de Google sobre publicidad</a>.</p>
<p>La versión web no muestra anuncios.</p>

<h2>Servicios de terceros que la aplicación consulta</h2>
<p>Para dar el tiempo y los mapas hay que pedir datos por internet. El servicio consultado
recibe tu dirección IP y las coordenadas de la zona que estás mirando:</p>
<ul>
<li><strong>MET Norway</strong> (Instituto Meteorológico de Noruega) — predicción meteorológica.
(<a href="https://api.met.no/doc/TermsOfService">condiciones de MET Norway</a>)</li>
<li><strong>Photon</strong> (komoot), con datos de OpenStreetMap — búsqueda de lugares por nombre.
(<a href="https://www.komoot.com/privacy">política de komoot</a>)</li>
<li><strong>OpenStreetMap</strong> — las imágenes del mapa y el cálculo de rutas a pie y en bici.
(<a href="https://osmfoundation.org/wiki/Privacy_Policy">política de OSM</a>)</li>
</ul>
<p>Ninguno de esos servicios recibe un identificador tuyo: no hay cuenta que asociar.</p>

<h2>Permisos de Android</h2>
<ul>
<li><strong>Ubicación</strong> — opcional, para usar tu posición y grabar paseos.</li>
<li><strong>Internet</strong> — para el tiempo, el mapa, las rutas y la publicidad.</li>
</ul>

<h2>Conservación</h2>
<p>Todo lo guardado vive en el almacenamiento de la aplicación o de tu navegador. Borrar los
datos, o desinstalarla, lo elimina por completo. Lo que recibe Google AdMob se rige por su
propia política.</p>
"""),
 dict(slug="planta", nombre="PLANTA", pkg="liquidsun.planta",
  fecha="16 de octubre de 2026",
  claim="Entrenador de automatización industrial: simulador ladder, retos, repaso y guías de TIA Portal.",
  cuerpo="""
<h2>Resumen</h2>
<div class="box">
<p>No hay cuenta de usuario ni servidor propio. <strong>Tus programas, tus retos superados y
tu progreso de repaso se quedan en tu dispositivo.</strong></p>
<p>La aplicación de Android <strong>se financia con un anuncio</strong> de Google AdMob en la
parte de abajo, y dentro de la Unión Europea se te pregunta antes. No hay analítica de
ningún otro tipo.</p>
</div>

<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Programas ladder, retos, misiones, repaso y ajustes</td><td>Guardar tu progreso</td><td>Solo en tu dispositivo</td></tr>
<tr><td>El nombre con el que quieres que te llame la app</td><td>Saludarte</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Identificador de publicidad</td><td>Mostrar anuncios</td><td>Google AdMob, según tu elección de consentimiento</td></tr>
<tr><td>Interacción con la aplicación</td><td>Medir los anuncios servidos</td><td>Google AdMob, según tu elección de consentimiento</td></tr>
</table>
<p>La aplicación no pide ningún permiso de Android aparte de Internet: ni ubicación, ni
cámara, ni micrófono, ni contactos.</p>

<h2>Publicidad</h2>
<p>La aplicación de Android es gratuita y se paga con un banner de <strong>Google AdMob</strong>
en la parte inferior de la pantalla. No hay anuncios a pantalla completa. Para servirlos y
medirlos, el SDK de AdMob accede al <strong>identificador de publicidad</strong> del dispositivo
y a datos de uso de la aplicación.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, antes de pedir ningún
anuncio la aplicación te muestra el formulario oficial de Google (User Messaging Platform)
para que decidas si aceptas los anuncios personalizados. Puedes cambiar esa decisión cuando
quieras en <em>Ajustes &rsaquo; Opciones de privacidad de anuncios</em>.</p>
<p>Puedes reiniciar o eliminar tu identificador de publicidad desde los ajustes de Android, en
<em>Google &rsaquo; Anuncios</em>. El tratamiento que hace Google se rige por su propia política:
<a href="https://policies.google.com/privacy">policies.google.com/privacy</a> y
<a href="https://policies.google.com/technologies/ads">página de Google sobre publicidad</a>.</p>
<p>Tu progreso en la aplicación no se usa para la publicidad ni se envía a Google.</p>

<h2>Enlaces a otras webs</h2>
<p>Las guías incluyen enlaces a documentación externa (por ejemplo, manuales de Siemens). Solo
se abren si tú los pulsas, en tu navegador, y esas webs tienen sus propias políticas.</p>

<h2>Copia de seguridad</h2>
<p>Desde <em>Ajustes &rsaquo; Copia de seguridad</em> puedes generar un archivo con todo tu
progreso. La aplicación lo entrega al menú <em>Compartir</em> de Android y eres tú quien
decide dónde guardarlo (Drive, Descargas, correo…). La aplicación no lo envía a ninguna parte
por su cuenta.</p>
<p>Si tienes activada la copia de seguridad automática de Android, el sistema puede incluir
los datos de la aplicación en la copia de tu cuenta de Google. Esa copia la gestiona Google
y se puede desactivar en los ajustes de Android.</p>

<h2>Permisos de Android</h2>
<ul>
<li><strong>Internet</strong> — solo para la publicidad.</li>
</ul>

<h2>Conservación</h2>
<p>Todo lo guardado vive en el almacenamiento de la aplicación. Borrar sus datos desde los
ajustes de Android, o desinstalarla, lo elimina por completo. Lo que recibe Google AdMob se
rige por su propia política.</p>
"""),
]

PAG = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Política de privacidad · {nombre}</title>
<style>{css}</style>
</head>
<body>
<div class="w">
<h1>Política de privacidad</h1>
<p class="sub"><strong>{nombre}</strong>{pkgtxt}</p>
<p class="sub">{claim}</p>
<p class="meta">Editor: {marca} · Responsable del tratamiento: {titular}<br>Contacto:
<a href="mailto:{email}">{email}</a> · Última actualización: {fecha}</p>
{cuerpo}
{derechos}
{menores}
{cambios}
<h2>Aviso legal</h2>
<p>En cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información y de
comercio electrónico (LSSI-CE), se informa de que el titular de esta aplicación es
<strong>Juan Antonio Hernández López</strong> (nombre comercial Liquid Sun), NIF
<strong>23292835E</strong>, con domicilio en Paraje del Nacimiento 54, Fontanares (buzón 7),
30811 Lorca (Murcia), España. Contacto: <a href="mailto:liquidsun.dev@gmail.com">liquidsun.dev@gmail.com</a>.</p>
<footer><a href="./">Volver al índice</a></footer>
</div>
</body>
</html>
"""

IDX = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Liquid Sun · Políticas de privacidad</title>
<style>{css}</style>
</head>
<body>
<div class="w">
<h1>Liquid Sun</h1>
<p class="sub">Políticas de privacidad de las aplicaciones publicadas por {marca} ({titular}).</p>
<p class="meta">Contacto: <a href="mailto:{email}">{email}</a> · Última actualización: {fecha}</p>
<h2>Aplicaciones</h2>
<ul>
{items}
</ul>
<p>Titular: Juan Antonio Hernández López (Liquid Sun) · NIF 23292835E · Paraje del Nacimiento 54, Fontanares (buzón 7), 30811 Lorca (Murcia), España.</p>
<footer>Este repositorio contiene únicamente textos legales. El código de las aplicaciones no es público.</footer>
</div>
</body>
</html>
"""

# Páginas PLANAS (pingcoins.html, no pingcoins/index.html) a propósito: estas
# se suben desde el navegador, y subir una carpeta la aplasta. Ojo con cambiar
# esto: las URL ya están dadas de alta en Play Console y un 404 en la política
# es motivo de rechazo.
items = []
for a in APPS:
    pkgtxt = ' — <code>%s</code>' % a["pkg"] if a["pkg"] else ""
    pagina = PAG.format(css=CSS, marca=MARCA, nombre=a["nombre"], pkgtxt=pkgtxt, claim=a["claim"],
                        titular=TITULAR, email=EMAIL, fecha=a.get("fecha", FECHA), cuerpo=a["cuerpo"],
                        derechos=DERECHOS.format(email=EMAIL), menores=MENORES, cambios=CAMBIOS)
    # El mismo texto se escribe también en los nombres antiguos de la app. No es
    # un redirect: es la página entera. Una política enlazada desde Play que
    # deja de responder es motivo de rechazo, y mantenerla no cuesta nada.
    for slug in [a["slug"]] + list(a.get("alias", [])):
        with open(slug + ".html", "w", encoding="utf-8") as f:
            f.write(pagina)
    items.append('<li><a href="./%s.html">%s</a> — %s</li>' % (a["slug"], a["nombre"], a["claim"]))

# OJO: index.html tiene a mano las apps de los otros gen-*.py. Tras ejecutar esto, restáuralo (git checkout -- index.html)
# y cambia solo la línea que toque, o desaparecerán del índice.
with open("index.html", "w", encoding="utf-8") as f:
    f.write(IDX.format(css=CSS, marca=MARCA, titular=TITULAR, email=EMAIL, fecha=FECHA, items="\n".join(items)))
print("generadas:", len(APPS) + 1, "paginas")
