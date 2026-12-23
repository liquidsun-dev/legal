# -*- coding: utf-8 -*-
# Borrador de la política de privacidad de Petnario con la plantilla de C:\dev\legal (gen.py).
# Genera petnario.html en C:\dev\legal y la añade a index.html (como gen-cuida.py). Versión con anuncios (73); la anterior, sin anuncios, está en C:\dev\Petwise\play\gen-privacidad.py.
import os
from pathlib import Path
here = Path(r"C:\dev\legal")
src = open(r"C:\dev\legal\gen.py", encoding="utf-8").read()
g = {}
exec(src[:src.index("APPS = [")], g)
exec(src[src.index('PAG = """'):src.index('IDX = """')], g)
MARCA, TITULAR, EMAIL, CSS, DERECHOS, MENORES, CAMBIOS, PAG = (g[k] for k in "MARCA TITULAR EMAIL CSS DERECHOS MENORES CAMBIOS PAG".split())

APP = dict(slug="petnario", nombre="Petnario", pkg="com.liquidsun.petnario", fecha="23 de diciembre de 2026",
 claim="Aprende con tu mascota, organiza sus cuidados y registra vuestros paseos.",
 cuerpo="""
<h2>Resumen</h2>
<div class="box">
<p><strong>Todo lo que anotas en Petnario se guarda solo en tu teléfono.</strong> No hay cuenta de
usuario ni servidor nuestro: no recibimos, no vemos y no guardamos ningún dato tuyo ni de tus mascotas.</p>
<p>La aplicación es gratuita, <strong>sin compras</strong>, y <strong>se financia con anuncios</strong> de
Google AdMob. Es lo único para lo que usa internet, y Google no recibe tus registros.</p>
</div>

<h2>Qué datos trata la aplicación</h2>
<table>
<tr><th>Dato</th><th>Para qué</th><th>Dónde acaba</th></tr>
<tr><td>Perfil de cada mascota: nombre, especie, raza, fecha de nacimiento y foto que tú eliges</td><td>Personalizar los contenidos y los registros</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Registros: paseos, comidas, peso, vacunas, citas, gastos, notas, mediciones y progreso de las lecturas</td><td>Llevar el diario y la agenda</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Contactos que anotas (clínica, cuidador) y número de microchip</td><td>Tenerlos a mano en una urgencia</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Ubicación precisa o aproximada, solo si inicias un paseo con GPS</td><td>Calcular la distancia y, si lo decides, guardar el recorrido</td><td>Solo en tu dispositivo</td></tr>
<tr><td>Dirección IP (permite estimar una zona aproximada), identificador de publicidad y otros identificadores del dispositivo, interacción con la aplicación y con los anuncios, y datos de diagnóstico</td><td>Mostrar y medir anuncios, analizarlos y evitar fraudes</td><td>Google AdMob, según tu elección de consentimiento</td></tr>
</table>

<h2>Publicidad</h2>
<p>La aplicación muestra anuncios de <strong>Google AdMob</strong>: un banner en listas y galerías; un anuncio
a pantalla completa, como mucho tres veces al día, al terminar una lección o un paseo; y vídeos que tú decides
ver para abrir contenido, crear un informe en PDF o quitar los demás anuncios durante 24 horas. No hay anuncios
en salud, urgencias ni tóxicos.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, antes de pedir ningún anuncio la
aplicación te muestra el formulario oficial de Google (User Messaging Platform) para que elijas. Puedes
cambiar esa decisión cuando quieras en <em>Ayuda &rsaquo; Anuncios &rsaquo; Opciones de privacidad de los anuncios</em>.</p>
<p>Puedes reiniciar o eliminar tu identificador de publicidad en los ajustes de Android, en <em>Google &rsaquo;
Anuncios</em>. El tratamiento que hace Google se rige por su política:
<a href="https://policies.google.com/privacy">policies.google.com/privacy</a> y
<a href="https://policies.google.com/technologies/ads">página de Google sobre publicidad</a>.</p>
<p>La ubicación de los paseos, las fotos, los registros y los datos de tus mascotas <strong>no se usan para la
publicidad ni se envían a nadie</strong>.</p>

<h2>Ubicación</h2>
<p>La ubicación solo se usa mientras registras un paseo con GPS y con la aplicación abierta. Puedes
anotar los paseos a mano sin dar este permiso. Puedes borrar los recorridos guardados en
<em>Datos y privacidad</em> y retirar el permiso en los ajustes de Android.</p>

<h2>Avisos</h2>
<p>Si activas el aviso de la agenda, el propio teléfono muestra como máximo un aviso al día con las
citas pendientes, también después de reiniciar. El aviso no incluye nombres ni notas.</p>

<h2>Permisos de Android</h2>
<ul>
<li><strong>Ubicación</strong> (aproximada y precisa): para los paseos con GPS, solo si lo activas.</li>
<li><strong>Notificaciones e inicio del dispositivo</strong>: para el aviso opcional de la agenda.</li>
<li><strong>Internet, estado de la red e identificador de publicidad</strong>: solo para los anuncios.</li>
</ul>
<p>Las fotos se eligen con el selector de
Android: no pide permiso para leer tu galería ni para usar la cámara por su cuenta.</p>

<h2>Otras aplicaciones</h2>
<p>Al exportar una copia o un CSV, imprimir un informe, añadir una cita al calendario, abrir una
referencia o usar la lectura en voz alta, interviene la aplicación del teléfono que tú elijas. A partir
de ahí se aplica la política de esa aplicación.</p>

<h2>Copias de seguridad</h2>
<p>En <em>Mis mascotas</em> puedes exportar un archivo con tus datos, con contraseña si quieres
(cifrado AES-GCM de 256 bits). La aplicación no lo envía a ninguna parte por su cuenta. La copia
automática de Android está desactivada para Petnario: si cambias de móvil, exporta antes una copia.</p>

<h2>Conservación y borrado</h2>
<p>Los datos se conservan en tu dispositivo hasta que los borras. Puedes eliminar cada perfil en
<em>Mis mascotas</em>, quitar fotos y recorridos en <em>Datos y privacidad</em>, o desinstalar la
aplicación. Los archivos que hayas exportado se borran por separado.</p>

<h2>No es un servicio veterinario</h2>
<p>Petnario es una herramienta educativa y de organización. No da diagnósticos ni tratamientos y no
sustituye la consulta veterinaria.</p>
""")

pagina = PAG.format(css=CSS, marca=MARCA, nombre=APP["nombre"], pkgtxt=' — <code>%s</code>' % APP["pkg"],
                    claim=APP["claim"], titular=TITULAR, email=EMAIL, fecha=APP["fecha"], cuerpo=APP["cuerpo"],
                    derechos=DERECHOS.format(email=EMAIL), menores=MENORES, cambios=CAMBIOS)
(here / "petnario.html").write_text(pagina, encoding="utf-8")
idx = (here / "index.html").read_text(encoding="utf-8")
if './petnario.html' not in idx:
    idx = idx.replace("\n</ul>", '\n<li><a href="./petnario.html">%s</a> — %s</li>\n</ul>' % (APP["nombre"], APP["claim"]), 1)
    (here / "index.html").write_text(idx, encoding="utf-8")
print("ok", here / "petnario.html")
