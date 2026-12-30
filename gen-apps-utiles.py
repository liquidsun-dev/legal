# -*- coding: utf-8 -*-
# Políticas de privacidad de las siete apps de diciembre (C:\dev\apps-utiles, C:\dev\presupuesto y C:\dev\dato-del-dia), con la plantilla de gen.py.
# Cada página lleva el texto en español y, debajo, en inglés. Genera <slug>.html y las añade al índice.
from pathlib import Path
here = Path(__file__).parent
src = (here / "gen.py").read_text(encoding="utf-8")
g = {}
exec(src[:src.index("APPS = [")], g)
exec(src[src.index('PAG = """'):src.index('IDX = """')], g)
MARCA, TITULAR, EMAIL, CSS, DERECHOS, MENORES, CAMBIOS, PAG = (g[k] for k in "MARCA TITULAR EMAIL CSS DERECHOS MENORES CAMBIOS PAG".split())

VOZ = ("<p>La aplicación no tiene acceso al micrófono. Si pulsas dictar, se abre el servicio de voz de tu teléfono (casi siempre el de Google), que escucha y convierte la voz en texto según su propia política. La aplicación recibe solo el texto.</p>",
       "<p>The app has no access to the microphone. If you tap dictate, your phone's speech service opens (usually Google's), listens and turns your voice into text under its own policy. The app only receives the text.</p>")
VIDEO = ("un banner fijo en la parte inferior y vídeos que tú decides ver a cambio de una función extra", "a fixed banner at the bottom and videos you choose to watch in exchange for an extra feature")
AVISOS = ("avisos", "reminders")
APPS = [
 dict(slug="presupuesto", pkg="com.liquidsun.presupuesto", es="Presupuesto Rápido", en="Presupuesto Rápido", claim="Haz presupuestos en PDF con tus tarifas y lleva las horas y los kilómetros de cada cliente.",
      dato=("Tus tarifas, presupuestos, horas y viajes, y los datos de clientes que escribes (nombre, contacto, firma)", "Your rates, quotes, hours and trips, and the client details you enter (name, contact, signature)"), pro="Premium",
      ads=("un banner fijo en la parte inferior y un anuncio a pantalla completa que tú aceptas ver para añadir un cliente o poner en marcha el cronómetro", "a fixed banner at the bottom and a full-screen ad you agree to watch in order to add a client or start the timer"),
      extra=("<h2>Los datos de tus clientes</h2><p>Los escribes tú y se quedan en tu teléfono. Si eres profesional, eres responsable de tratarlos conforme a la ley. Al compartir un presupuesto, el PDF se entrega a la aplicación que tú elijas.</p><h2>Dictado</h2>" + VOZ[0],
             "<h3>Your clients' details</h3><p>You enter them and they stay on your phone. If you are a professional, you are responsible for handling them lawfully. When you share a quote, the PDF is handed to the app you choose.</p><h3>Dictation</h3>" + VOZ[1]), aviso=True),
 dict(slug="datodeldia", pkg="com.liquidsun.datodeldia", es="Dato del Día", en="Fact of the Day", claim="Un dato curioso cada día, con su fuente.",
      dato=("Los datos que guardas, los temas que eliges y la hora del aviso", "The facts you save, the topics you choose and the notification time"), pro="Pro",
      ads=("un banner fijo en la parte inferior y, tras un rato de uso, un anuncio a pantalla completa", "a fixed banner at the bottom and, after a while of use, a full-screen ad"),
      extra=("<h2>Enlaces</h2><p>Si tocas la fuente de un dato, se abre Wikipedia o Wikcionario en tu navegador, con su propia política.</p>", "<h3>Links</h3><p>If you tap the source of a fact, Wikipedia or Wiktionary opens in your browser under its own policy.</p>"), aviso=True),
 dict(slug="cumple", pkg="com.liquidsun.cumpleanos", es="Cumpleaños", en="Birthdays", claim="Recuerda los cumpleaños cada año y te ayuda a felicitar.",
      dato=("Los nombres, las fechas de cumpleaños y las ideas de regalo que apuntas", "The names, birthdays and gift ideas you write down"), pro="Pro", ads=VIDEO,
      extra=("<h2>Tus contactos</h2><p>La aplicación <strong>no pide acceso a tus contactos</strong>. Si quieres traer cumpleaños, tú eliges un archivo .vcf, que se lee en el propio teléfono. Al enviar una felicitación, el texto o la tarjeta se entrega a la aplicación que tú elijas.</p>",
             "<h3>Your contacts</h3><p>The app <strong>does not ask for access to your contacts</strong>. If you want to import birthdays, you choose a .vcf file, which is read on the phone itself. When you send a wish, the text or card is handed to the app you choose.</p>"), aviso=True),
 dict(slug="escapada", pkg="com.liquidsun.escapada", es="Escapadas al azar, España", en="Random Getaways, Spain", claim="Tira el dado y descubre adónde ir, entre miles de sitios de España.",
      dato=("La localidad de la que sales, los sitios que guardas o marcas como vistos y los que añades", "The town you leave from, the places you save or tick off and the ones you add"), pro="Pro", ads=VIDEO,
      extra=("<h2>Fotos y enlaces</h2><p>La localidad de salida la escribes tú: <strong>la aplicación no pide tu ubicación</strong>. La mayoría de las fotos se cargan desde Wikimedia Commons, que recibe tu dirección IP y qué foto se pide, según la <a href=\"https://foundation.wikimedia.org/wiki/Policy:Privacy_policy\">política de Wikimedia</a>. Los botones de ruta, fotos y alojamientos abren Google con el nombre del sitio, solo si los tocas.</p>",
             "<h3>Photos and links</h3><p>You type the town you leave from: <strong>the app does not ask for your location</strong>. Most photos are loaded from Wikimedia Commons, which receives your IP address and which photo is requested, under the <a href=\"https://foundation.wikimedia.org/wiki/Policy:Privacy_policy\">Wikimedia policy</a>. The directions, photos and places-to-stay buttons open Google with the name of the place, only if you tap them.</p>"), aviso=False),
 dict(slug="nevera", pkg="com.liquidsun.nevera", es="Mi Nevera por Voz", en="Voice Shopping List", claim="Cuentas lo que queda en casa y te hace la lista de la compra.",
      dato=("Tus productos, cantidades, supermercados y listas", "Your products, amounts, supermarkets and lists"), pro="Pro", ads=VIDEO,
      extra=("<h2>Dictado</h2>" + VOZ[0], "<h3>Dictation</h3>" + VOZ[1]), aviso=True),
 dict(slug="banos", pkg="com.liquidsun.banos", es="Baño y Fuente", en="Toilets & Fountains Spain", claim="Baños públicos y fuentes de España, en el mapa y por localidad.",
      dato=("La localidad que buscas y los puntos que guardas", "The town you search for and the points you save"), pro="Pro", ads=("un banner fijo en la parte inferior", "a fixed banner at the bottom"),
      extra=("<h2>Tu ubicación y el mapa</h2><p>Si pulsas <em>Cerca de mí</em>, la aplicación pide tu <strong>ubicación</strong> para ordenar los puntos por cercanía. El cálculo se hace en el teléfono y <strong>no enviamos tu ubicación a ningún servidor nuestro</strong>. El dibujo del mapa se descarga de los servidores del Instituto Geográfico Nacional, que reciben tu dirección IP y qué zona del mapa se pide. <em>Cómo llegar</em> abre Google Maps con el punto elegido, solo si lo tocas.</p>",
             "<h3>Your location and the map</h3><p>If you tap <em>Near me</em>, the app asks for your <strong>location</strong> to sort the points by distance. This is worked out on the phone and <strong>we do not send your location to any server of ours</strong>. The map image is downloaded from the servers of Spain's National Geographic Institute, which receive your IP address and which area of the map is requested. <em>Directions</em> opens Google Maps with the chosen point, only if you tap it.</p>"), aviso=False),
 dict(slug="decide", pkg="com.liquidsun.decide", es="Decide Bien", en="Decide Well", claim="Pesa las razones a favor y en contra y te pregunta después si acertaste.",
      dato=("Las decisiones, opciones y razones que escribes", "The decisions, options and reasons you write"), pro="Pro", ads=VIDEO,
      extra=("<h2>No es un consejo profesional</h2><p>La aplicación ordena lo que tú escribes. No da consejos médicos, legales ni de dinero.</p>", "<h3>Not professional advice</h3><p>The app organises what you write. It gives no medical, legal or financial advice.</p>"), aviso=True),
 dict(slug="insiste", pkg="com.liquidsun.insiste", es="Avisa y Repite", en="Remind & Repeat", claim="Recordatorios que vuelven a sonar hasta que los marcas como hechos.", fecha="31 de diciembre de 2026",
      dato=("Los recordatorios que escribes, con su día, su hora y si están hechos", "The reminders you write, with their day, time and whether they are done"), pro="Pro", ads=VIDEO,
      extra=("<h2>Alarmas y recordatorios</h2><p>Si lo activas en los ajustes de Android, la aplicación usa el permiso de alarmas exactas solo para que tus recordatorios suenen a su hora. No es un producto sanitario.</p>", "<h3>Alarms and reminders</h3><p>If you turn it on in Android settings, the app uses the exact alarm permission only so that your reminders ring on time. It is not a medical device.</p>"), aviso=True),
]
idx = (here / "index.html").read_text(encoding="utf-8")
for a in APPS:
    pro, ads = a["pro"], a["ads"]
    cuerpo = f"""
<p class="sub"><a href="#english">English version below</a></p>
<h2>Resumen</h2>
<div class="box">
<p><strong>Lo que escribes en la aplicación se guarda en tu teléfono.</strong> No hay cuenta de usuario ni servidor nuestro: no recibimos ni vemos ninguno de esos datos.</p>
<p>La aplicación es gratuita y <strong>se financia con anuncios</strong> de Google AdMob. Con un <strong>pago único opcional</strong> ({pro}) desaparecen los anuncios.</p>
</div>
<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>{a['dato'][0]}</td><td>Que la aplicación funcione</td><td>En tu dispositivo y, si la tienes activada, en la copia de seguridad de Android de tu cuenta de Google</td></tr>
<tr><td>Dirección IP (permite estimar una zona aproximada), identificador de publicidad y otros identificadores del dispositivo, interacción con la aplicación y con los anuncios, y datos de diagnóstico</td><td>Mostrar y medir anuncios, analizarlos y evitar fraudes</td><td>Google AdMob, según tu elección de consentimiento</td></tr>
<tr><td>Compra de {pro}</td><td>Saber si la has comprado y poder restaurarla</td><td>Google Play, que gestiona el pago. No recibimos los datos de tu tarjeta</td></tr>
</table>
{a['extra'][0]}
<h2>Publicidad</h2>
<p>La versión gratuita muestra anuncios de <strong>Google AdMob</strong>: {ads[0]}.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, antes de pedir ningún anuncio la aplicación te muestra el formulario oficial de Google (User Messaging Platform) para que elijas. Puedes cambiar esa decisión cuando quieras en <em>Ajustes &rsaquo; Privacidad y anuncios</em>. También puedes reiniciar o eliminar tu identificador de publicidad en los ajustes de Android.</p>
<p>El tratamiento que hace Google se rige por su política: <a href="https://policies.google.com/privacy">policies.google.com/privacy</a> y <a href="https://policies.google.com/technologies/ads">página de Google sobre publicidad</a>.</p>
{'<h2>Notificaciones</h2><p>Los avisos se programan en el propio teléfono, sin servidor, y puedes quitarlos cuando quieras.</p>' if a['aviso'] else ''}
<h2>Conservación y borrado</h2>
<p>Puedes borrar lo que has apuntado desde la aplicación. Para borrarlo todo, desinstálala o ve en los ajustes de Android a <em>Aplicaciones &rsaquo; {a['es']} &rsaquo; Almacenamiento &rsaquo; Borrar datos</em>. Si haces una copia de seguridad en un archivo, tú decides dónde guardarla.</p>
"""
    ingles = f"""
<h2 id="english" lang="en">{a['en'].replace('&', '&amp;')} — Privacy policy</h2>
<div lang="en">
<div class="box">
<p><strong>What you write in the app is saved on your phone.</strong> There is no user account and no server of ours: we do not receive or see any of that data.</p>
<p>The app is free and <strong>funded by ads</strong> from Google AdMob. An <strong>optional one-time payment</strong> ({pro}) removes the ads.</p>
</div>
<table>
<tr><th>Data</th><th>What for</th><th>Where it goes</th></tr>
<tr><td>{a['dato'][1]}</td><td>Making the app work</td><td>Your device and, if you have it turned on, the Android backup in your Google account</td></tr>
<tr><td>IP address (which allows an approximate area to be estimated), advertising ID and other device identifiers, interaction with the app and the ads, and diagnostic data</td><td>Showing and measuring ads, analysing them and preventing fraud</td><td>Google AdMob, according to your consent choice</td></tr>
<tr><td>Purchase of {pro}</td><td>Knowing whether you bought it and being able to restore it</td><td>Google Play, which handles the payment. We do not receive your card details</td></tr>
</table>
{a['extra'][1]}
<h3>Advertising</h3>
<p>The free version shows <strong>Google AdMob</strong> ads: {ads[1]}. In the European Economic Area, the United Kingdom and Switzerland, the app shows Google's official consent form before requesting any ad. You can change your choice at any time in <em>Settings &rsaquo; Privacy and ads</em>, and reset or delete your advertising ID in Android settings. Google's processing is governed by <a href="https://policies.google.com/privacy">its own policy</a>.</p>
{'<h3>Notifications</h3><p>Reminders are scheduled on the phone itself, with no server, and you can turn them off at any time.</p>' if a['aviso'] else ''}
<h3>Keeping and deleting data</h3>
<p>You can delete what you have written from within the app. To delete everything, uninstall it or clear its data in Android settings. If you save a backup file, you decide where to keep it.</p>
<h3>Your rights and contact</h3>
<p>You have the right to access, rectify, erase, restrict, object to and port your data. As we hold none of it, you exercise most of these rights on your own phone. For anything else, write to <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also complain to your data protection authority. The app is not directed at children. If this policy changes, the new version will be published on this page.</p>
</div>
"""
    pagina = PAG.format(css=CSS, marca=MARCA, nombre=a["es"], pkgtxt=f" — <code>{a['pkg']}</code>", claim=a["claim"], titular=TITULAR, email=EMAIL, fecha=a.get("fecha", "26 de diciembre de 2026"),
                        cuerpo=cuerpo, derechos=DERECHOS.format(email=EMAIL), menores=MENORES, cambios=CAMBIOS + ingles)
    (here / f"{a['slug']}.html").write_text(pagina, encoding="utf-8")
    if f"./{a['slug']}.html" not in idx:
        idx = idx.replace("\n</ul>", f'\n<li><a href="./{a["slug"]}.html">{a["es"]}</a> — {a["claim"]}</li>\n</ul>', 1)
(here / "index.html").write_text(idx, encoding="utf-8")
print(len(APPS), "políticas")
