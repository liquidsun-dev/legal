# -*- coding: utf-8 -*-
# Genera utilidades.html: una sola política para las mini-apps de Liquid Sun (repo C:\dev\mini-apps),
# todas sin servidor, sin cuentas y solo con anuncios de AdMob. La añade a index.html.
# Copiado de gen-etiquetas.py. Si se añade una mini-app, añádela a APPS y vuelve a ejecutarlo.
import os
os.chdir(r"C:\dev\legal")
src = open("gen.py", encoding="utf-8").read()
g = {}
exec(src[:src.index("APPS = [")], g)
exec(src[src.index('PAG = """'):src.index('IDX = """')], g)
MARCA, TITULAR, EMAIL, CSS, DERECHOS, MENORES, CAMBIOS, PAG = (g[k] for k in "MARCA TITULAR EMAIL CSS DERECHOS MENORES CAMBIOS PAG".split())

APPS = [("Más Barato", "com.liquidsun.masbarato", "precios, cantidades y ofertas de los productos que comparas"),
        ("Factura Autónomo", "com.liquidsun.factura", "importes y tipos de IVA y retención que calculas"),
        ("Días Hábiles", "com.liquidsun.diashabiles", "fechas, plazos y festivos que añades"),
        ("Consumo Eléctrico", "com.liquidsun.consumo", "tus aparatos, su potencia, horas de uso y el precio de tu kWh"),
        ("Dividir Cuenta", "com.liquidsun.dividir", "importes de la cuenta y los nombres que escribes para repartirla"),
        ("Tallas", "com.liquidsun.tallas", "la última talla que consultaste"),
        ("Intervalos", "com.liquidsun.intervalos", "tus ajustes de entrenamiento y el historial de sesiones"),
        ("Lupa con Luz", "com.liquidsun.lupa", "el aumento y el filtro de color que elegiste"),
        ("Luna", "com.liquidsun.luna", "la ciudad o la ubicación que elegiste y la última pestaña abierta"),
        ("Hora Dorada", "com.liquidsun.horadorada", "la ciudad o la ubicación que elegiste y los datos de tus calculadoras"),
        ("Decibelios", "com.liquidsun.decibelios", "el ajuste de calibración"),
        ("Nivel", "com.liquidsun.nivel", "la calibración y el modo elegido"),
        ("Cuenta Atrás", "com.liquidsun.cuentaatras", "tus eventos (nombre, fecha, emoji y color)"),
        ("Adjuntos de Trámite", "com.liquidsun.adjuntos", "el límite de tamaño elegido y la lista de PDF creados (nombre, páginas y peso)"),
        ("Marcador de Mesa", "com.liquidsun.marcador", "los jugadores, los puntos de la partida en curso, el historial de partidas y tus contadores"),
        ("Luxómetro", "com.liquidsun.luxometro", "la calibración y las mediciones que guardas"),
        ("Detector de Imanes y Metales", "com.liquidsun.imanes", "el umbral y si quieres sonido o vibración"),
        ("Temporizadores de Cocina", "com.liquidsun.cocina", "tus temporizadores (nombre y hora de fin) y tus tiempos rápidos"),
        ("Dónde Aparqué", "com.liquidsun.aparcado", "la posición del coche, la nota, la foto y la hora de la zona azul"),
        ("Escalar Recetas", "com.liquidsun.recetas", "las recetas que guardas (nombre, ingredientes y raciones)")]
filas = "\n".join(f"<tr><td>{n}</td><td><code>{p}</code></td><td>{d}</td></tr>" for n, p, d in APPS)

APP = dict(slug="utilidades", nombre="Utilidades de Liquid Sun", pkg="", fecha="1 de enero de 2027",
 claim="Más Barato, Factura Autónomo, Días Hábiles, Consumo Eléctrico, Dividir Cuenta, Tallas, Intervalos, Lupa con Luz, Luna, Hora Dorada, Decibelios, Nivel, Cuenta Atrás, Adjuntos de Trámite, Marcador de Mesa, Luxómetro, Detector de Imanes y Metales, Temporizadores de Cocina, Dónde Aparqué y Escalar Recetas.",
 cuerpo=f"""
<h2>Resumen</h2>
<div class="box">
<p><strong>Lo que escribes en estas aplicaciones se queda solo en tu teléfono.</strong> No hay cuenta
de usuario, ni registro, ni servidor propio: nosotros no recibimos ni guardamos tus datos.</p>
<p>Las aplicaciones son gratuitas y <strong>se financian con anuncios</strong> de Google AdMob.
No tienen compras ni suscripciones.</p>
</div>

<h2>A qué aplicaciones se aplica</h2>
<table>
<tr><th>Aplicación</th><th>Paquete de Google Play</th><th>Lo que guarda en tu móvil</th></tr>
{filas}
</table>
<p>Esos datos se guardan en el almacenamiento interno de la aplicación, en tu dispositivo. No tienen
analítica propia y no envían informes de uso.</p>

<h2>Luna y Hora Dorada: la ubicación</h2>
<p>Si pulsas <em>Usar mi ubicación</em>, Luna y Hora Dorada piden tu <strong>ubicación aproximada</strong>
una vez para calcular en el teléfono la salida y la puesta del sol y de la luna. La guardan redondeada en
tu móvil y no la envían a ningún sitio. También puedes elegir una ciudad de la lista sin dar ningún permiso.</p>

<h2>Dónde Aparqué: la ubicación precisa y la foto</h2>
<p>Cuando pulsas <em>Guardar dónde he aparcado</em>, Dónde Aparqué pide tu <strong>ubicación precisa</strong>
una vez para apuntar dónde está el coche, y la usa mientras la tienes abierta para indicarte la distancia
y la dirección. Se guarda solo en tu móvil y no se envía a ningún sitio. Si pulsas <em>Ruta</em>,
la posición del coche se abre en la aplicación de mapas que elijas. Si haces una foto del sitio, se hace con
la cámara de Android, se reduce y se guarda solo en el almacenamiento de la aplicación.</p>

<h2>Adjuntos de Trámite: tus fotos</h2>
<p>El botón <em>Escanear documento</em> abre el escáner de los servicios de Google Play (Google ML Kit), que
recorta y endereza las páginas <strong>en el propio teléfono</strong>: el documento no se envía a ningún sitio. ML Kit
puede enviar a Google datos técnicos de uso y rendimiento (modelo de móvil, versión, errores), sin el contenido de la imagen.</p>
<p>Adjuntos de Trámite usa solo las páginas que escaneas, las fotos que eliges o haces y los PDF que abres para crear el PDF en el teléfono. Las
fotos y el PDF no se envían a ningún sitio: el PDF se guarda en tu carpeta de Descargas o se entrega al
menú <em>Compartir</em> de Android cuando tú lo pides.</p>

<h2>Temporizadores de Cocina y Dónde Aparqué: las notificaciones</h2>
<p>Para avisarte con la aplicación cerrada (un temporizador que termina o la zona azul que se acaba),
estas aplicaciones programan una alarma en el propio teléfono y muestran una <strong>notificación</strong>.
No usan ningún servidor ni notificaciones enviadas desde internet.</p>

<h2>Decibelios: el micrófono</h2>
<p>Decibelios usa el <strong>micrófono</strong> solo mientras mides, para calcular el volumen. No graba,
no guarda y no envía ningún sonido. Android muestra su propio indicador mientras el micrófono está en uso.</p>

<h2>Nivel, Hora Dorada, Luxómetro y Detector de Imanes: los sensores</h2>
<p>Nivel usa el acelerómetro, Hora Dorada la brújula, Luxómetro el sensor de luz y el Detector de Imanes
y Metales el magnetómetro del teléfono, solo en pantalla. No envían ninguna lectura a ninguna parte.</p>

<h2>Cuenta Atrás: el widget</h2>
<p>El widget de la pantalla de inicio lee tus eventos del almacenamiento de la propia aplicación, en tu móvil.</p>

<h2>Lupa con Luz: la cámara</h2>
<p>Lupa con Luz usa la <strong>cámara</strong> (y su linterna) solo para mostrar en pantalla la imagen
ampliada mientras la tienes abierta. No guarda fotos ni vídeos y no envía ninguna imagen a ninguna
parte. Android muestra su propio indicador mientras la cámara está en uso.</p>

<h2>Compartir y copiar</h2>
<p>Cuando pulsas <em>Compartir</em> o <em>Copiar</em> (por ejemplo, el resultado de una factura o del
reparto de una cuenta), la aplicación entrega ese texto al menú <em>Compartir</em> de Android o al
portapapeles. Eres tú quien elige la aplicación y el destinatario.</p>

<h2>Publicidad (Google AdMob)</h2>
<p>Las aplicaciones muestran anuncios de <strong>Google AdMob</strong> (Google Ireland Ltd.): un banner
en la parte inferior y, de vez en cuando y como mucho uno cada pocos minutos, un anuncio a pantalla
completa después de guardar un resultado o terminar un entrenamiento.</p>
<p>Si estás en el Espacio Económico Europeo, el Reino Unido o Suiza, antes de pedir ningún anuncio la
aplicación te muestra el formulario oficial de Google (User Messaging Platform) para que decidas si
aceptas los anuncios personalizados. En los estados de EE. UU. con leyes de privacidad, el mismo
formulario te permite oponerte a la venta o cesión de datos personales para publicidad. Puedes cambiar
esa decisión cuando quieras en <em>Menú &rsaquo; Privacidad y anuncios</em>. Si no das tu consentimiento,
los anuncios no serán personalizados.</p>
<p>Para servir y medir los anuncios y evitar fraudes, el SDK de AdMob puede tratar el
<strong>identificador de publicidad</strong>, la dirección IP y datos técnicos del dispositivo y de uso
de los anuncios. Puedes reiniciar o eliminar el identificador de publicidad en los ajustes de Android
(<em>Google &rsaquo; Anuncios</em>). Ese tratamiento lo hace Google según su propia política:
<a href="https://policies.google.com/privacy">policies.google.com/privacy</a> y
<a href="https://policies.google.com/technologies/ads">página de Google sobre publicidad</a>.</p>
<p><strong>Nada de lo que escribes en las aplicaciones se envía a Google ni se usa para elegir los
anuncios.</strong></p>

<h2>Permisos de Android</h2>
<ul>
<li><strong>Internet</strong>: solo para los anuncios.</li>
<li><strong>Cámara</strong> (solo Lupa con Luz): para la lupa y la linterna, mientras la tienes abierta.</li>
<li><strong>Ubicación aproximada</strong> (Luna y Hora Dorada, opcional): para los cálculos astronómicos, en el móvil.</li>
<li><strong>Micrófono</strong> (solo Decibelios): para medir el volumen mientras mides.</li>
<li><strong>Ubicación precisa</strong> (solo Dónde Aparqué, opcional): para guardar dónde está el coche y guiarte hasta él, en el móvil.</li>
<li><strong>Notificaciones y alarmas</strong> (Temporizadores de Cocina y Dónde Aparqué): para avisarte a la hora aunque la aplicación esté cerrada.</li>
<li><strong>Vibración</strong> (Intervalos, Marcador de Mesa, Detector de Imanes, Temporizadores de Cocina y Dónde Aparqué): para los avisos.</li>
</ul>

<h2>Conservación y borrado</h2>
<p>Los datos se conservan en tu dispositivo hasta que los borras desde la propia aplicación (por
ejemplo, <em>Historial &rsaquo; Borrar el historial</em>), borras los datos de la aplicación en los
ajustes de Android o la desinstalas. Lo que recibe Google AdMob se rige por su propia política.</p>

<h2>Cálculos orientativos</h2>
<p>Los resultados (impuestos, plazos, festivos, consumos, tallas, ruido, ángulos, horarios de luz, lux, campo magnético, cantidades de receta) son orientativos y no sustituyen el consejo de
un profesional ni el calendario oficial. Estas aplicaciones son independientes y no están vinculadas a
ninguna administración pública ni a ninguna marca o comercio.</p>
""")

pagina = PAG.format(css=CSS, marca=MARCA, nombre=APP["nombre"], pkgtxt="",
                    claim=APP["claim"], titular=TITULAR, email=EMAIL, fecha=APP["fecha"], cuerpo=APP["cuerpo"],
                    derechos=DERECHOS.format(email=EMAIL), menores=MENORES, cambios=CAMBIOS)
open(APP["slug"] + ".html", "w", encoding="utf-8").write(pagina)
idx = open("index.html", encoding="utf-8").read()
if './utilidades.html' not in idx:
    idx = idx.replace("\n</ul>", '\n<li><a href="./utilidades.html">%s</a> — %s</li>\n</ul>' % (APP["nombre"], APP["claim"]), 1)
    open("index.html", "w", encoding="utf-8").write(idx)
print("ok")
