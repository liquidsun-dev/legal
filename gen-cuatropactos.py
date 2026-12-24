# -*- coding: utf-8 -*-
# Política de privacidad de Cuatro Pactos (C:\dev\nexo) con la plantilla de gen.py. Genera cuatropactos.html y la añade al índice.
# ⚠️ El juego está en 27 idiomas: debajo del texto en español va el mismo en inglés. Si cambias uno, cambia el otro.
from pathlib import Path
here = Path(__file__).parent
src = (here / "gen.py").read_text(encoding="utf-8")
g = {}
exec(src[:src.index("APPS = [")], g)
exec(src[src.index('PAG = """'):src.index('IDX = """')], g)
MARCA, TITULAR, EMAIL, CSS, DERECHOS, MENORES, CAMBIOS, PAG = (g[k] for k in "MARCA TITULAR EMAIL CSS DERECHOS MENORES CAMBIOS PAG".split())
NOMBRE, CLAIM = "Cuatro Pactos", "Duelos de cartas tácticos: gana y te quedas una carta del rival."
CUERPO = """
<p class="sub"><a href="#en">English version below</a></p>
<h2>Resumen</h2>
<div class="box">
<p><strong>Tu partida se guarda en tu teléfono.</strong> No hay cuenta de usuario ni servidor nuestro: no recibimos ni vemos ningún dato tuyo.</p>
<p>El juego es gratuito, <strong>sin compras</strong>, y <strong>se financia con anuncios</strong> de Google AdMob. Es lo único para lo que el juego usa internet.</p>
</div>

<h2>Qué datos trata el juego</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Cartas, equipo, misiones, duelo a medias, número de duelos, vídeos vistos hoy, idioma, dificultad y sonido</td><td>Guardar tu avance y espaciar los anuncios</td><td>En tu dispositivo y, si la tienes activada, en la copia de seguridad de Android de tu cuenta de Google</td></tr>
<tr><td>Dirección IP (permite estimar una zona aproximada), identificador de publicidad y otros identificadores del dispositivo, interacción con el juego y con los anuncios, y datos de diagnóstico</td><td>Mostrar y medir anuncios, analizarlos y evitar fraudes</td><td>Google AdMob, según tu elección de consentimiento</td></tr>
</table>

<h2>Publicidad</h2>
<p>El juego muestra anuncios de <strong>Google AdMob</strong>: un banner fijo en los menús; un anuncio a pantalla completa al salir de un duelo terminado, nunca en los tres primeros y como mucho cada tres minutos; y vídeos que tú decides ver para conseguir suministros o un sobre. No hay anuncios durante los duelos.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, antes de pedir ningún anuncio el juego te muestra el formulario oficial de Google (User Messaging Platform) para que elijas. Puedes cambiar esa decisión cuando quieras en <em>Privacidad de los anuncios</em>, al pie de los menús.</p>
<p>Puedes reiniciar o eliminar tu identificador de publicidad en los ajustes de Android, en <em>Google &rsaquo; Anuncios</em>. El tratamiento que hace Google se rige por su política:
<a href="https://policies.google.com/privacy">policies.google.com/privacy</a> y <a href="https://policies.google.com/technologies/ads">página de Google sobre publicidad</a>.</p>

<h2>Permisos de Android</h2>
<ul>
<li><strong>Internet, estado de la red e identificador de publicidad</strong>: solo para los anuncios.</li>
</ul>

<h2>Conservación y borrado</h2>
<p>Puedes borrar tu partida desinstalando el juego o en los ajustes de Android, en <em>Aplicaciones &rsaquo; Cuatro Pactos &rsaquo; Almacenamiento &rsaquo; Borrar datos</em>.</p>
"""
INGLES = """
<hr id="en">
<h1 lang="en">Four Pacts &mdash; Privacy policy</h1>
<div lang="en">
<div class="box">
<p><strong>Your game is saved on your phone.</strong> There is no user account and we run no server: we neither receive nor see any of your data.</p>
<p>The game is free, has <strong>no purchases</strong> and <strong>is funded by ads</strong> from Google AdMob. Ads are the only reason it uses the internet.</p>
</div>
<h2>What data the game handles</h2>
<table>
<tr><th>Data</th><th>Purpose</th><th>Where it goes</th></tr>
<tr><td>Cards, team, missions, unfinished duel, number of duels, videos watched today, language, difficulty and sound</td><td>Saving your progress and spacing out ads</td><td>Your device and, if you have it turned on, the Android backup of your Google account</td></tr>
<tr><td>IP address (allows an approximate area to be estimated), advertising ID and other device identifiers, interaction with the game and the ads, and diagnostic data</td><td>Showing and measuring ads, analytics and fraud prevention</td><td>Google AdMob, according to your consent choice</td></tr>
</table>
<h2>Advertising</h2>
<p>The game shows <strong>Google AdMob</strong> ads: a fixed banner in the menus; a full-screen ad when you leave a finished duel, never in the first three and at most every three minutes; and videos you choose to watch to get supplies or a pack. There are no ads during duels.</p>
<p>If you are in the European Economic Area, the United Kingdom or Switzerland, the game shows Google's official form (User Messaging Platform) before requesting any ad. You can change your choice at any time in <em>Ad privacy</em>, at the bottom of the menus.</p>
<p>You can reset or delete your advertising ID in Android settings, under <em>Google &rsaquo; Ads</em>. Google's processing is governed by <a href="https://policies.google.com/privacy">its privacy policy</a>.</p>
<h2>Android permissions</h2>
<p>Internet, network state and advertising ID: only for ads.</p>
<h2>Retention and deletion</h2>
<p>Delete your game by uninstalling it or in Android settings, under <em>Apps &rsaquo; Four Pacts &rsaquo; Storage &rsaquo; Clear data</em>.</p>
<h2>Your rights and contact</h2>
<p>You may exercise your rights of access, rectification, erasure, restriction, objection and portability, or ask any question, by writing to <a href="mailto:{email}">{email}</a>. You may also complain to your data protection authority. The game is not directed at children.</p>
</div>
"""
pagina = PAG.format(css=CSS, marca=MARCA, nombre=NOMBRE, pkgtxt=" — <code>com.liquidsun.cuatropactos</code>", claim=CLAIM, titular=TITULAR, email=EMAIL,
                    fecha="25 de diciembre de 2026", cuerpo=CUERPO, derechos=DERECHOS.format(email=EMAIL), menores=MENORES, cambios=CAMBIOS + INGLES.format(email=EMAIL))
(here / "cuatropactos.html").write_text(pagina, encoding="utf-8")
idx = (here / "index.html").read_text(encoding="utf-8")
if "./cuatropactos.html" not in idx:
    (here / "index.html").write_text(idx.replace("\n</ul>", '\n<li><a href="./cuatropactos.html">%s</a> — %s</li>\n</ul>' % (NOMBRE, CLAIM), 1), encoding="utf-8")
