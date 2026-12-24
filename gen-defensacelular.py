# -*- coding: utf-8 -*-
# Política de privacidad de Defensa Celular (C:\dev\game) con la plantilla de gen.py. Genera defensacelular.html y la añade al índice.
from pathlib import Path
here = Path(__file__).parent
src = (here / "gen.py").read_text(encoding="utf-8")
g = {}
exec(src[:src.index("APPS = [")], g)
exec(src[src.index('PAG = """'):src.index('IDX = """')], g)
MARCA, TITULAR, EMAIL, CSS, DERECHOS, MENORES, CAMBIOS, PAG = (g[k] for k in "MARCA TITULAR EMAIL CSS DERECHOS MENORES CAMBIOS PAG".split())
NOMBRE, CLAIM = "Defensa Celular", "Juego de estrategia rápida: tus células contra la infección."
CUERPO = """
<h2>Resumen</h2>
<div class="box">
<p><strong>Tu progreso se guarda en tu teléfono.</strong> No hay cuenta de usuario ni servidor nuestro: no recibimos ni vemos ningún dato tuyo.</p>
<p>El juego es gratuito, <strong>sin compras</strong>, y <strong>se financia con anuncios</strong> de Google AdMob. Es lo único para lo que el juego usa internet.</p>
</div>

<h2>Qué datos trata el juego</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Niveles superados, gestos ya aprendidos, número de partidas y derrotas seguidas</td><td>Guardar tu avance, ayudarte si te atascas y espaciar los anuncios</td><td>En tu dispositivo y, si la tienes activada, en la copia de seguridad de Android de tu cuenta de Google</td></tr>
<tr><td>Dirección IP (permite estimar una zona aproximada), identificador de publicidad y otros identificadores del dispositivo, interacción con el juego y con los anuncios, y datos de diagnóstico</td><td>Mostrar y medir anuncios, analizarlos y evitar fraudes</td><td>Google AdMob, según tu elección de consentimiento</td></tr>
</table>

<h2>Publicidad</h2>
<p>El juego muestra anuncios de <strong>Google AdMob</strong>: un banner en el mapa; un anuncio a pantalla completa entre partidas, como mucho cada tres minutos; y un vídeo que tú decides ver, después de perder, para empezar con ventaja. No hay anuncios durante las batallas.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, antes de pedir ningún anuncio el juego te muestra el formulario oficial de Google (User Messaging Platform) para que elijas. Puedes cambiar esa decisión cuando quieras en <em>Ajustes &rsaquo; Cambiar mi consentimiento de anuncios</em>.</p>
<p>Puedes reiniciar o eliminar tu identificador de publicidad en los ajustes de Android, en <em>Google &rsaquo; Anuncios</em>. El tratamiento que hace Google se rige por su política:
<a href="https://policies.google.com/privacy">policies.google.com/privacy</a> y <a href="https://policies.google.com/technologies/ads">página de Google sobre publicidad</a>.</p>

<h2>Permisos de Android</h2>
<ul>
<li><strong>Internet, estado de la red e identificador de publicidad</strong>: solo para los anuncios.</li>
<li><strong>Vibración</strong>: un toque corto al enviar células.</li>
</ul>

<h2>Compartir y reseñas</h2>
<p>«Recomendar el juego» abre el menú de compartir de tu teléfono con un enlace a Google Play; tú eliges con quién. La petición de reseña la muestra Google Play.</p>

<h2>Conservación y borrado</h2>
<p>Puedes borrar tu avance en <em>Ajustes &rsaquo; Borrar el progreso</em> o desinstalando el juego.</p>

<h2>No es información médica</h2>
<p>El juego se inspira en las células y los microbios, pero no informa, diagnostica ni aconseja sobre salud.</p>
"""
pagina = PAG.format(css=CSS, marca=MARCA, nombre=NOMBRE, pkgtxt=" — <code>com.liquidsun.defensacelular</code>", claim=CLAIM, titular=TITULAR, email=EMAIL,
                    fecha="24 de diciembre de 2026", cuerpo=CUERPO, derechos=DERECHOS.format(email=EMAIL), menores=MENORES, cambios=CAMBIOS)
(here / "defensacelular.html").write_text(pagina, encoding="utf-8")
idx = (here / "index.html").read_text(encoding="utf-8")
if "./defensacelular.html" not in idx:
    (here / "index.html").write_text(idx.replace("\n</ul>", '\n<li><a href="./defensacelular.html">%s</a> — %s</li>\n</ul>' % (NOMBRE, CLAIM), 1), encoding="utf-8")
