# -*- coding: utf-8 -*-
# Política de privacidad de Guarda Garantías (C:\dev\apps-utiles) con la plantilla de gen.py. Genera garantias.html y la añade al índice.
from pathlib import Path
here = Path(__file__).parent
src = (here / "gen.py").read_text(encoding="utf-8")
g = {}
exec(src[:src.index("APPS = [")], g)
exec(src[src.index('PAG = """'):src.index('IDX = """')], g)
MARCA, TITULAR, EMAIL, CSS, DERECHOS, MENORES, CAMBIOS, PAG = (g[k] for k in "MARCA TITULAR EMAIL CSS DERECHOS MENORES CAMBIOS PAG".split())
NOMBRE, CLAIM = "Guarda Garantías", "Guarda tus tickets y te avisa antes de que acabe la devolución o la garantía."
CUERPO = """
<h2>Resumen</h2>
<div class="box">
<p><strong>Tus compras, tus suscripciones y las fotos de tus tickets se guardan en tu teléfono.</strong> No hay cuenta de usuario ni servidor nuestro: no recibimos ni vemos ninguno de esos datos.</p>
<p>La aplicación es gratuita y <strong>se financia con anuncios</strong> de Google AdMob. Con un <strong>pago único opcional</strong> (Pro) desaparecen los anuncios y el límite de compras y suscripciones guardadas.</p>
</div>

<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Las compras que apuntas (nombre, tienda, fecha, precio, plazos y notas) y las fotos de los tickets</td><td>Guardarlas y avisarte antes de que acabe cada plazo</td><td>En tu dispositivo y, si la tienes activada, en la copia de seguridad de Android de tu cuenta de Google</td></tr>
<tr><td>Las suscripciones y pruebas gratis que apuntas (nombre, precio, fecha de cobro y notas)</td><td>Sumar lo que pagas y avisarte antes de cada cobro. La aplicación no se conecta a tu banco ni a esos servicios</td><td>En tu dispositivo y, si la tienes activada, en la copia de seguridad de Android de tu cuenta de Google</td></tr>
<tr><td>Dirección IP (permite estimar una zona aproximada), identificador de publicidad y otros identificadores del dispositivo, interacción con la aplicación y con los anuncios, y datos de diagnóstico</td><td>Mostrar y medir anuncios, analizarlos y evitar fraudes</td><td>Google AdMob, según tu elección de consentimiento</td></tr>
<tr><td>Datos técnicos del lector de texto (modelo de móvil, versión, rendimiento y errores)</td><td>Diagnóstico y mejora del lector</td><td>Google ML Kit</td></tr>
<tr><td>Compra de Pro</td><td>Saber si la has comprado y poder restaurarla</td><td>Google Play, que gestiona el pago. No recibimos los datos de tu tarjeta</td></tr>
</table>

<h2>Las fotos y la lectura del ticket</h2>
<p>La foto la haces con la cámara de Android o la eliges tú de la galería. Para rellenar la fecha, la tienda y el precio, el texto se lee <strong>en el propio teléfono</strong> con Google ML Kit: <strong>ni la foto ni el texto del ticket se envían a ningún sitio</strong>. ML Kit puede enviar a Google datos técnicos de uso y rendimiento, sin el contenido de la imagen.</p>
<p>Si pulsas <em>Compartir la foto</em> o haces una copia de seguridad, el archivo se entrega a la aplicación que tú elijas. Si pulsas <em>Ponerlo en mi calendario</em>, se abre Google Calendar con el nombre de la compra o suscripción y la fecha.</p>

<h2>Publicidad</h2>
<p>La versión gratuita muestra anuncios de <strong>Google AdMob</strong>: un banner fijo en la parte inferior y vídeos que tú decides ver para poder guardar una compra o suscripción más.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, antes de pedir ningún anuncio la aplicación te muestra el formulario oficial de Google (User Messaging Platform) para que elijas. Puedes cambiar esa decisión cuando quieras en <em>Ajustes &rsaquo; Privacidad y anuncios</em>.</p>
<p>Puedes reiniciar o eliminar tu identificador de publicidad en los ajustes de Android, en <em>Google &rsaquo; Anuncios</em>. El tratamiento que hace Google se rige por su política:
<a href="https://policies.google.com/privacy">policies.google.com/privacy</a> y <a href="https://policies.google.com/technologies/ads">página de Google sobre publicidad</a>.</p>

<h2>Permisos de Android</h2>
<ul>
<li><strong>Internet, estado de la red e identificador de publicidad</strong>: para los anuncios y la compra de Pro.</li>
<li><strong>Notificaciones</strong>: para los avisos de tus plazos. Se programan en el teléfono, sin servidor.</li>
<li><strong>Ejecutarse al encender el móvil</strong>: para volver a programar los avisos.</li>
</ul>

<h2>Conservación y borrado</h2>
<p>Puedes borrar cada compra, con sus fotos, y cada suscripción desde su ficha. Para borrarlo todo, desinstala la aplicación o ve en los ajustes de Android a <em>Aplicaciones &rsaquo; Guarda Garantías &rsaquo; Almacenamiento &rsaquo; Borrar datos</em>.</p>

<h2>Plazos orientativos</h2>
<p>Los plazos de devolución y garantía que propone la aplicación son orientativos y puedes cambiarlos. No sustituyen las condiciones de la tienda ni el consejo de un profesional.</p>
"""
pagina = PAG.format(css=CSS, marca=MARCA, nombre=NOMBRE, pkgtxt=" — <code>com.liquidsun.garantias</code>", claim=CLAIM, titular=TITULAR, email=EMAIL,
                    fecha="1 de enero de 2027", cuerpo=CUERPO, derechos=DERECHOS.format(email=EMAIL), menores=MENORES, cambios=CAMBIOS)
(here / "garantias.html").write_text(pagina, encoding="utf-8")
idx = (here / "index.html").read_text(encoding="utf-8")
if "./garantias.html" not in idx:
    (here / "index.html").write_text(idx.replace("\n</ul>", '\n<li><a href="./garantias.html">%s</a> — %s</li>\n</ul>' % (NOMBRE, CLAIM), 1), encoding="utf-8")
