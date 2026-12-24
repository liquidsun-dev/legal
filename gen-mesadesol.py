# -*- coding: utf-8 -*-
# ⚠️ La versión en inglés (mesadesol-en.html) se mantiene a mano: si cambias este texto, cámbiala también.
# Política de privacidad de Mesa de Sol (C:\dev\liquid-sun-social) con la plantilla de gen.py. Genera mesadesol.html y la añade al índice.
from pathlib import Path
here = Path(__file__).parent
src = (here / "gen.py").read_text(encoding="utf-8")
g = {}
exec(src[:src.index("APPS = [")], g)
exec(src[src.index('PAG = """'):src.index('IDX = """')], g)
MARCA, TITULAR, EMAIL, CSS, DERECHOS, MENORES, CAMBIOS, PAG = (g[k] for k in "MARCA TITULAR EMAIL CSS DERECHOS MENORES CAMBIOS PAG".split())
NOMBRE, CLAIM = "Mesa de Sol", "Mus, Tute, Brisca, Chinchón y Guiñote con la baraja española."
CUERPO = """
<p class="sub"><a href="./mesadesol-en.html">English version</a></p>
<h2>Resumen</h2>
<div class="box">
<p><strong>Tus partidas y ajustes se guardan en tu teléfono.</strong> No hay cuenta de usuario ni servidor nuestro: no recibimos ni vemos ningún dato tuyo.</p>
<p>El juego es gratuito, <strong>sin compras, sin apuestas y sin dinero real</strong>, y <strong>se financia con anuncios</strong> de Google AdMob.</p>
</div>

<h2>Qué datos trata el juego</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Partida a medias, ajustes, partidas jugadas y ganadas</td><td>Seguir donde lo dejaste</td><td>En tu dispositivo y, si la tienes activada, en la copia de seguridad de Android de tu cuenta de Google</td></tr>
<tr><td>El nombre que escribas en «Mesa cercana» y tus jugadas</td><td>Jugar con otros móviles que estén al lado</td><td>En tu dispositivo y en los de quienes se sientan a tu mesa. Mientras la mesa está abierta, los móviles cercanos que buscan mesa ven ese nombre. No pasa por internet ni por nosotros</td></tr>
<tr><td>Dirección IP (permite estimar una zona aproximada), identificador de publicidad y otros identificadores del dispositivo, interacción con el juego y con los anuncios, y datos de diagnóstico</td><td>Mostrar y medir anuncios, analizarlos y evitar fraudes</td><td>Google AdMob, según tu elección de consentimiento</td></tr>
</table>

<h2>Mesa cercana</h2>
<p>Es opcional. Une varios móviles con <strong>Nearby Connections</strong>, de los servicios de Google Play, por Bluetooth y wifi directo. Puedes usar cualquier apodo o dejarlo en blanco. La conexión termina al salir de la mesa.</p>
<p>Google puede recoger datos técnicos de funcionamiento de ese servicio según su <a href="https://policies.google.com/privacy">política de privacidad</a>.</p>

<h2>Publicidad</h2>
<p>El juego muestra anuncios de <strong>Google AdMob</strong>: uno pequeño y fijo en la parte de abajo y uno a pantalla completa al terminar cada partida.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, antes de pedir ningún anuncio el juego te muestra el formulario oficial de Google (User Messaging Platform) para que elijas. Puedes cambiar esa decisión cuando quieras en el salón de juego, en <em>Privacidad de los anuncios</em>.</p>
<p>Puedes reiniciar o eliminar tu identificador de publicidad en los ajustes de Android, en <em>Google &rsaquo; Anuncios</em>. El tratamiento que hace Google se rige por su política:
<a href="https://policies.google.com/privacy">policies.google.com/privacy</a> y <a href="https://policies.google.com/technologies/ads">página de Google sobre publicidad</a>.</p>

<h2>Permisos de Android</h2>
<ul>
<li><strong>Internet, estado de la red e identificador de publicidad</strong>: solo para los anuncios.</li>
<li><strong>Dispositivos cercanos, Bluetooth y wifi</strong>: solo para la mesa cercana. Se piden al entrar en ella, no al abrir el juego.</li>
<li><strong>Ubicación, solo en Android 12 o anterior</strong>: Android la exige para buscar móviles por Bluetooth o wifi. El juego no consulta, guarda ni envía tu ubicación.</li>
</ul>
<p>Si no los das, todo lo demás funciona igual.</p>

<h2>Conservación y borrado</h2>
<p>Puedes borrar todos los datos del juego en los ajustes de Android (<em>Aplicaciones &rsaquo; Mesa de Sol &rsaquo; Almacenamiento &rsaquo; Borrar datos</em>) o desinstalándolo.</p>
"""
pagina = PAG.format(css=CSS, marca=MARCA, nombre=NOMBRE, pkgtxt=" — <code>com.liquidsun.mesadesol</code>", claim=CLAIM, titular=TITULAR, email=EMAIL,
                    fecha="24 de diciembre de 2026", cuerpo=CUERPO, derechos=DERECHOS.format(email=EMAIL), menores=MENORES, cambios=CAMBIOS)
(here / "mesadesol.html").write_text(pagina, encoding="utf-8")
idx = (here / "index.html").read_text(encoding="utf-8")
if "./mesadesol.html" not in idx:
    (here / "index.html").write_text(idx.replace("\n</ul>", '\n<li><a href="./mesadesol.html">%s</a> — %s</li>\n</ul>' % (NOMBRE, CLAIM), 1), encoding="utf-8")
