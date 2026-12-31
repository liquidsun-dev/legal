# -*- coding: utf-8 -*-
# Política de privacidad de Destello (C:\dev\utilidades-plus\destello), con la plantilla de gen.py. Español y, debajo, inglés.
from pathlib import Path
here = Path(__file__).parent; src = (here / "gen.py").read_text(encoding="utf-8"); g = {}
exec(src[:src.index("APPS = [")], g); exec(src[src.index('PAG = """'):src.index('IDX = """')], g)
MARCA, TITULAR, EMAIL, CSS, DERECHOS, MENORES, CAMBIOS, PAG = (g[k] for k in "MARCA TITULAR EMAIL CSS DERECHOS MENORES CAMBIOS PAG".split())
G = '<a href="https://policies.google.com/privacy">policies.google.com/privacy</a>'
cuerpo = f"""
<p class="sub"><a href="#english">English version below</a></p>
<h2>Resumen</h2>
<div class="box">
<p><strong>Destello lee tus notificaciones solo dentro de tu teléfono</strong>, para elegir qué luz enciende. No guarda su contenido, no lo envía a ningún servidor y no lo comparte con nadie, tampoco con los anunciantes.</p>
<p>No hay cuenta de usuario ni servidor nuestro. La aplicación es gratuita y <strong>se financia con anuncios</strong> de Google AdMob. Con una <strong>suscripción anual opcional</strong> (Premium) desaparecen.</p>
</div>
<h2>Acceso a las notificaciones</h2>
<p>La función principal de la aplicación es avisarte con una luz distinta según quién escribe. Para eso te pide, después de explicártelo, el permiso de Android de <strong>acceso a las notificaciones</strong>. Con él lee qué aplicación avisa, el nombre de quien escribe y el texto, también cuando la aplicación está cerrada.</p>
<p>Lo compara en ese momento, en la memoria del teléfono, con los avisos que tú has elegido y lo olvida. <strong>No se graba ni sale del teléfono.</strong> Puedes negar el permiso o quitarlo cuando quieras en los ajustes de Android; la aplicación sigue abriéndose, pero no sabrá quién avisa.</p>
<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Contenido de las notificaciones</td><td>Decidir qué luz encender</td><td>Se mira en tu teléfono y no se guarda</td></tr>
<tr><td>Tus avisos: aplicaciones elegidas, nombres o palabras que escribes, patrones y ajustes</td><td>Que la aplicación funcione</td><td>En tu dispositivo</td></tr>
<tr><td>Lista de aplicaciones que se pueden abrir</td><td>Que elijas cuáles avisan</td><td>Se mira en tu teléfono y no se envía</td></tr>
<tr><td>Dirección IP (permite estimar una zona aproximada), identificador de publicidad y otros identificadores del dispositivo, interacción con la aplicación y con los anuncios, y datos de diagnóstico</td><td>Mostrar y medir anuncios, analizarlos y evitar fraudes</td><td>Google AdMob, según tu elección de consentimiento</td></tr>
<tr><td>Suscripción Premium</td><td>Saber si está activa y poder recuperarla</td><td>Google Play, que gestiona el pago. No recibimos los datos de tu tarjeta</td></tr>
</table>
<h2>Flash y pantalla</h2>
<p>El flash se usa como linterna: <strong>la aplicación no hace fotos ni vídeos y no pide el permiso de cámara</strong>. Si eliges que parpadee la pantalla bloqueada, Android te pide permiso para mostrarse sobre otras aplicaciones; solo se usa para ese parpadeo.</p>
<h2>Publicidad</h2>
<p>La versión gratuita muestra anuncios de <strong>Google AdMob</strong>: un banner fijo en la parte inferior, algún anuncio a pantalla completa después de guardar y vídeos que tú decides ver a cambio de una función extra. Solo aparecen con la aplicación abierta.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, antes de pedir ningún anuncio la aplicación te muestra el formulario oficial de Google (User Messaging Platform) para que elijas. Puedes cambiar esa decisión en <em>Ajustes &rsaquo; Privacidad de los anuncios</em>. También puedes reiniciar o eliminar tu identificador de publicidad en los ajustes de Android. El tratamiento que hace Google se rige por su política: {G}.</p>
<h2>Conservación y borrado</h2>
<p>Puedes quitar tus avisos y patrones desde la aplicación. Para borrarlo todo, desinstálala o ve en los ajustes de Android a <em>Aplicaciones &rsaquo; Destello &rsaquo; Almacenamiento &rsaquo; Borrar datos</em>. La suscripción se cancela en Google Play.</p>
"""
ingles = f"""
<h2 id="english" lang="en">Destello — Privacy policy</h2>
<div lang="en">
<div class="box">
<p><strong>Destello reads your notifications only inside your phone</strong>, to choose which light to turn on. It does not store their content, does not send it to any server and does not share it with anyone, including advertisers.</p>
<p>There is no user account and no server of ours. The app is free and <strong>funded by ads</strong> from Google AdMob. An <strong>optional yearly subscription</strong> (Premium) removes them.</p>
</div>
<h3>Notification access</h3>
<p>The main feature of the app is alerting you with a different light depending on who is writing. For this it asks, after explaining it, for Android's <strong>notification access</strong>. With it, the app reads which app is alerting, the sender's name and the text, even when the app is closed.</p>
<p>It compares this at that moment, in the phone's memory, with the alerts you have chosen, and forgets it. <strong>It is not recorded and does not leave the phone.</strong> You can refuse or remove the permission at any time in Android settings; the app still opens, but it will not know who is alerting you.</p>
<table>
<tr><th>Data</th><th>What for</th><th>Where it goes</th></tr>
<tr><td>Content of notifications</td><td>Deciding which light to turn on</td><td>Looked at on your phone and not stored</td></tr>
<tr><td>Your alerts: chosen apps, names or words you type, patterns and settings</td><td>Making the app work</td><td>Your device</td></tr>
<tr><td>List of apps that can be opened</td><td>Letting you choose which ones alert you</td><td>Looked at on your phone and not sent</td></tr>
<tr><td>IP address (which allows an approximate area to be estimated), advertising ID and other device identifiers, interaction with the app and the ads, and diagnostic data</td><td>Showing and measuring ads, analysing them and preventing fraud</td><td>Google AdMob, according to your consent choice</td></tr>
<tr><td>Premium subscription</td><td>Knowing whether it is active and being able to restore it</td><td>Google Play, which handles the payment. We do not receive your card details</td></tr>
</table>
<h3>Flash and screen</h3>
<p>The flash is used as a torch: <strong>the app takes no photos or videos and does not ask for the camera permission</strong>. If you choose to blink the locked screen, Android asks you to let the app display over other apps; this is used only for that blinking.</p>
<h3>Advertising</h3>
<p>The free version shows <strong>Google AdMob</strong> ads: a fixed banner at the bottom, an occasional full-screen ad after saving, and videos you choose to watch in exchange for an extra feature. They only appear while the app is open. In the European Economic Area, the United Kingdom and Switzerland, the app shows Google's official consent form before requesting any ad. You can change your choice in <em>Settings &rsaquo; Ad privacy</em>, and reset or delete your advertising ID in Android settings. Google's processing is governed by its own policy: {G}.</p>
<h3>Keeping and deleting data</h3>
<p>You can remove your alerts and patterns from within the app. To delete everything, uninstall it or clear its data in Android settings. The subscription is cancelled in Google Play.</p>
<h3>Your rights and contact</h3>
<p>You have the right to access, rectify, erase, restrict, object to and port your data. As we hold none of it, you exercise most of these rights on your own phone. For anything else, write to <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also complain to your data protection authority. The app is not directed at children. If this policy changes, the new version will be published on this page.</p>
</div>
"""
claim = "Avisos con luz: la bombilla, el flash o la pantalla, según quién escribe."
(here / "destello.html").write_text(PAG.format(css=CSS, marca=MARCA, nombre="Destello", pkgtxt=" — <code>com.liquidsun.destello</code>", claim=claim, titular=TITULAR, email=EMAIL, fecha="31 de diciembre de 2026", cuerpo=cuerpo, derechos=DERECHOS.format(email=EMAIL), menores=MENORES, cambios=CAMBIOS + ingles), encoding="utf-8")
idx = (here / "index.html").read_text(encoding="utf-8")
if "./destello.html" not in idx: (here / "index.html").write_text(idx.replace("\n</ul>", f'\n<li><a href="./destello.html">Destello</a> — {claim}</li>\n</ul>', 1), encoding="utf-8")
