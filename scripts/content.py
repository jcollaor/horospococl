import re
# Contenido de las publicaciones de diciembre 2026 para @horospococl
SIGNS = ["Aries", "Tauro", "Géminis", "Cáncer", "Leo", "Virgo", "Libra",
         "Escorpio", "Sagitario", "Capricornio", "Acuario", "Piscis"]
SYM = dict(zip(SIGNS, "♈♉♊♋♌♍♎♏♐♑♒♓"))

TAGS = "#horoscopo #signoszodiacales #horoscopochile #astrologia #zodiaco #chile"

def weekly(words):
    return dict(zip(SIGNS, words))

POSTS = [
 dict(id="r01", date="2026-11-30", kind="top3",
      hook="Si tu pololo/a es de estos 3 signos… cuidado",
      items=[("Leo", "Si no eres su prioridad, se nota al tiro"),
             ("Tauro", "Lo suyo es suyo. Y tú también."),
             ("Escorpio", "Ya revisó a quién le diste like hoy")],
      cta="Etiqueta a tu celoso/a favorito",
      caption="Los 3 signos más celosos del zodiaco 👀🔥 ¿Te tocó uno? Etiqueta a tu celoso/a favorito 😂\n\n#escorpio #tauro #leo #celos "),
 dict(id="m02", date="2026-12-01", kind="meme",
      hook="Cada signo cuando lo dejan en visto",
      items=weekly(["Le escribe 4 mensajes más, en mayúscula",
                    "Se come algo y se le pasa",
                    "Ni cuenta se dio: estaba hablando con otros 6",
                    "Relee toda la conversa buscando qué hizo mal",
                    "Sube una historia regia para que la vea",
                    "Analiza su última conexión con precisión forense",
                    "Escribe 'jaja ok' y lo borra 3 veces",
                    "Lo deja en visto de vuelta. Por 3 días.",
                    "Ya se fue de carrete, ni se acuerda",
                    "No tiene tiempo para esto: está trabajando",
                    "En realidad, él/ella lo dejó en visto primero",
                    "Ya se imaginó una teleserie con final triste"]),
      caption="Cada signo cuando lo dejan en visto 📱😶 Desliza y busca el tuyo 👉 ¿Cuál eres tú? Comenta tu signo 👇\n\n#memes #visto "),
 dict(id="r03", date="2026-12-12", kind="sign",
      sign="Sagitario", hook="Temporada de Sagitario: lo que nadie te dice",
      items=["Dice 'voy al tiro' y aparece en 2 horas",
             "Su honestidad no tiene filtro (ni anestesia)",
             "Si se aburre, ya está planeando otro viaje"],
      cta="Mándaselo a tu Sagitario",
      caption="Estamos en temporada de Sagitario 🏹✨ Si tienes uno cerca, ya sabes cómo es 😂 Mándaselo a tu Sagitario 👇\n\n#sagitario #temporadadesagitario "),
 dict(id="r04", date="2026-12-04", kind="top3",
      hook="Quedas a las 8 y llegan 9 y media… ¿adivinas quiénes?",
      items=[("Libra", "No sabía qué ponerse. Se cambió 5 veces."),
             ("Piscis", "Se quedó pegado/a mirando por la ventana"),
             ("Sagitario", "'Estoy saliendo' = todavía no se ducha")],
      cta="Etiqueta al que siempre llega tarde",
      caption="Los signos que llegan tarde a TODO ⏰😅 Etiqueta al que siempre te hace esperar 👇\n\n#libra #piscis #sagitario "),
 dict(id="r05", date="2026-12-06", kind="grid12",
      hook="Tu semana en UNA palabra según tu signo",
      items=weekly(["Impulso", "Calma", "Noticias", "Hogar", "Brillo", "Orden",
                    "Decisión", "Verdad", "Aventura", "Logro", "Sorpresa", "Intuición"]),
      cta="Guárdalo y vuelve el próximo domingo",
      caption="Tu semana del 7 al 13 de diciembre en UNA palabra ✨ Busca tu signo y comenta si te hizo sentido 👇 Guárdalo 📌\n\n#horoscoposemanal "),
 dict(id="r06", date="2026-12-07", kind="top3",
      hook="Si le escribes a estos signos… espera sentado/a",
      items=[("Géminis", "Te respondió en su cabeza. Juraba que lo mandó."),
             ("Sagitario", "Vio tu mensaje en pleno trekking. Sin señal."),
             ("Acuario", "Responde en 4 días con un meme sin contexto")],
      cta="Etiqueta al que te deja en visto",
      caption="Los signos que NUNCA contestan el WhatsApp 📵😂 Etiqueta al que te deja en visto 👇\n\n#geminis #sagitario #acuario #whatsapp "),
 dict(id="m07", date="2026-12-08", kind="meme",
      hook="Cada signo en la fiesta de fin de año de la pega",
      items=weekly(["Primero en la pista, último en irse",
                    "Instalado/a al lado de la mesa del picoteo",
                    "A las 11 ya sabe todos los cahuines de la oficina",
                    "Llorando con el discurso del jefe",
                    "Se ganó el premio a mejor tenida (se lo dio solo/a)",
                    "Ordenando las sillas a la 1 de la mañana",
                    "Sacándose fotos con todas las áreas",
                    "Observando. Anotando. Recordará todo.",
                    "Organizó el after sin que nadie le pidiera",
                    "Hablando de metas 2027 con el gerente",
                    "Se fue sin despedirse a las 10",
                    "Mejor amigo/a de los garzones"]),
      caption="Cada signo en la fiesta de fin de año de la pega 🍾🕺 Desliza 👉 y etiqueta a tu colega 😂\n\n#memes #fiestadefindeaño "),
 dict(id="r08", date="2026-12-09", kind="compat",
      pair=("Aries", "Libra"), hook="Aries + Libra: ¿amor o desastre?",
      items=[("Lo bueno", "Aries pone la pasión, Libra pone la armonía"),
             ("Lo malo", "Aries decide en 1 segundo. Libra, en 3 semanas."),
             ("Veredicto", "Funciona… si Libra deja de decir 'me da igual'")],
      cta="Etiqueta a tu pareja y comenta qué signos son",
      caption="Aries + Libra: ¿amor o desastre? ❤️‍🔥⚖️ Etiqueta a tu pareja y comenten qué signos son 👇 ¿Qué combinación quieres que analicemos?\n\n#aries #libra #compatibilidad "),
 dict(id="r09", date="2026-12-11", kind="top3",
      hook="Con el aguinaldo en la mano, estos 3 ya se lo gastaron",
      items=[("Tauro", "Todo en comida rica y una parka 'de inversión'"),
             ("Libra", "Ropa, perfumes y 'era una oferta'"),
             ("Leo", "Invitó la ronda a todo el carrete")],
      cta="Comenta si eres uno de ellos",
      caption="Llegó el aguinaldo y estos 3 signos ya no tienen nada 💸😂 ¿Eres uno de ellos? Comenta 👇\n\n#tauro #libra #leo #aguinaldo "),
 dict(id="r10", date="2026-12-13", kind="grid12",
      hook="Tu semana en UNA palabra según tu signo",
      items=weekly(["Valentía", "Gustitos", "Conversación", "Nostalgia", "Aplausos", "Detalles",
                    "Romance", "Intensidad", "Celebración", "Cierre", "Libertad", "Magia"]),
      cta="Guárdalo y vuelve el próximo domingo",
      caption="Tu semana del 14 al 20 de diciembre en UNA palabra ✨ Busca tu signo y comenta si te hizo sentido 👇 Guárdalo 📌\n\n#horoscoposemanal "),
 dict(id="r11", date="2026-12-14", kind="grid12",
      hook="¿No sabes qué regalarle? Busca su signo",
      items=weekly(["Algo deportivo", "Una cena rica", "Un libro o un juego", "Algo hecho a mano",
                    "Algo que brille", "Un organizador (en serio)", "Un perfume", "Algo misterioso",
                    "Una experiencia o viaje", "Algo útil y de calidad", "Un gadget raro", "Velas, música o arte"]),
      cta="Guárdalo para el amigo secreto",
      caption="El regalo de Navidad ideal para cada signo 🎁🎄 Guárdalo para el amigo secreto 📌 y mándaselo a quien todavía no sabe qué regalar 👇\n\n#regalosdenavidad #amigosecreto "),
 dict(id="m12", date="2026-12-15", kind="meme",
      hook="Cada signo cuando le toca el amigo secreto",
      items=weekly(["Compra el regalo el mismo día",
                    "Se pasa del límite de precio porque 'era más rico'",
                    "Le cuenta a todos a quién le tocó",
                    "Regalo con tarjeta escrita a mano (y lágrimas)",
                    "Regala algo para que todos digan 'wow'",
                    "Tiene una planilla con los gustos de su amigo secreto",
                    "Envoltorio de revista, regalo de $3.000",
                    "Ya descubrió a quién le tocó cada uno",
                    "Se le olvidó. Regala una gift card.",
                    "Respeta el presupuesto al peso",
                    "Regalo tan original que nadie lo entiende",
                    "Quería regalarle a todos, no solo a uno"]),
      caption="Cada signo cuando le toca el amigo secreto 🎁😂 Desliza 👉 y etiqueta a tu amigo secreto\n\n#memes #amigosecreto "),
 dict(id="r13", date="2026-12-16", kind="top3",
      hook="Llega diciembre y estos 3 vuelven con su ex",
      items=[("Escorpio", "Dijo 'nunca más'. Era mentira."),
             ("Piscis", "Suena una canción triste y ya está escribiendo"),
             ("Cáncer", "Le manda 'Feliz Navidad' a las 00:01")],
      cta="Etiqueta a quien necesita ver esto",
      caption="Diciembre + nostalgia = volver con el ex 🙈💔 Etiqueta a quien necesita ver esto 👇\n\n#escorpio #piscis #cancer #ex "),
 dict(id="r14", date="2026-12-18", kind="elements",
      hook="Capricornio llega el 21: así cambia tu energía",
      items=[("Fuego", ["Aries", "Leo", "Sagitario"], "Menos impulso, más plan"),
             ("Tierra", ["Tauro", "Virgo", "Capricornio"], "Tu momento: todo te sale"),
             ("Aire", ["Géminis", "Libra", "Acuario"], "Ordena tus ideas antes de lanzarte"),
             ("Agua", ["Cáncer", "Escorpio", "Piscis"], "Busca estabilidad y gente segura")],
      cta="Comparte con tu Capricornio",
      caption="Se viene la temporada de Capricornio ♑ y cambia la energía para todos ✨ Busca tu elemento y comparte con tu Capricornio 👇\n\n#capricornio #temporadadecapricornio "),
 dict(id="r15", date="2026-12-20", kind="grid12",
      hook="Tu Navidad en UNA palabra según tu signo",
      items=weekly(["Energía", "Banquete", "Risas", "Familia", "Regalos", "Organización",
                    "Armonía", "Secretos", "Fiesta", "Tradición", "Sorpresa", "Ternura"]),
      cta="Guárdalo y vuelve el próximo domingo",
      caption="Tu Navidad en UNA palabra según tu signo 🎄✨ Comenta la tuya 👇 Guárdalo 📌\n\n#navidad #horoscoposemanal "),
 dict(id="r16", date="2026-12-21", kind="sign",
      sign="Capricornio", hook="Si eres Capricornio, esto es tuyo",
      items=["Parece serio/a, pero tiene el humor más negro del grupo",
             "Ya tiene sus metas 2027 en una planilla",
             "Si te quiere, te lo demuestra con hechos, no con palabras"],
      cta="Mándaselo a tu Capricornio",
      caption="¡Bienvenida, temporada de Capricornio! ♑🐐 Si eres Capricornio, esto es tuyo. Mándaselo a tu Capricornio 👇\n\n#capricornio #temporadadecapricornio "),
 dict(id="m17", date="2026-12-22", kind="meme",
      hook="Cada signo cuando la tía pregunta: “¿Y el pololo?”",
      items=weekly(["“¿Y a usted qué le importa, tía?”",
                    "Sigue comiendo. Ni levanta la vista.",
                    "Inventa un pololo con nombre y apellido",
                    "Se le aguan los ojos en plena mesa",
                    "“Estoy enfocado/a en mí, tía”",
                    "Explica con argumentos por qué está soltero/a",
                    "Cambia el tema hacia el primo",
                    "Contraataca: “¿Y el tío dónde está?”",
                    "“Tengo varios, tía”",
                    "Habla de su ascenso en la pega",
                    "“El amor es una construcción social, tía”",
                    "Le cuenta la teleserie completa de su último amor"]),
      caption="Cada signo cuando la tía pregunta “¿y el pololo?” en la cena de Navidad 🎄😂 Desliza 👉 ¿Cuál eres tú?\n\n#memes #navidad "),
 dict(id="r18", date="2026-12-23", kind="top3",
      hook="23 de diciembre y estos 3 recién van al mall",
      items=[("Géminis", "Tenía 5 ideas. No compró ninguna."),
             ("Acuario", "Va a regalar algo 'conceptual'"),
             ("Sagitario", "Compra en la bencinera camino a la cena")],
      cta="Etiqueta al que todavía no compra nada",
      caption="23 de diciembre y estos 3 signos recién van a comprar regalos 🏃🎁 Etiqueta al que todavía no compra nada 👇\n\n#geminis #acuario #sagitario #navidad "),
 dict(id="r19", date="2026-12-25", kind="grid12",
      hook="Lo que tienes que soltar antes del 2027",
      items=weekly(["La impaciencia", "El rencor guardado", "Los planes a medias", "La nostalgia que pesa",
                    "Necesitar aprobación", "La autoexigencia", "El miedo a decidir", "Las desconfianzas",
                    "Las promesas vacías", "El trabajo sin pausa", "La distancia emocional", "Las ilusiones ajenas"]),
      cta="Comenta qué dejas atrás tú",
      caption="Lo que tu signo tiene que soltar antes del 2027 🕊️✨ ¿Qué dejas atrás tú? Comenta 👇\n\n#2027 #añonuevo "),
 dict(id="r20", date="2026-12-27", kind="top3",
      hook="Estos 3 signos la van a romper en 2027",
      items=[("Aries", "Amor, creatividad y proyectos que por fin despegan"),
             ("Sagitario", "Viajes, estudios y oportunidades lejos de casa"),
             ("Leo", "Júpiter en tu signo: año para crecer y brillar")],
      cta="Comenta “yo” si eres uno",
      caption="Los 3 signos con más suerte en 2027 🍀✨ Comenta “yo” si eres uno 👇\n\n#leo #sagitario #aries #2027 "),
]

POSTS.append(dict(id="m21", date="2026-12-30", kind="meme",
      hook="Tu cábala del 31 según tu signo",
      items=weekly(["Recibe el año saltando con el pie derecho (y gritando)",
                    "Lentejas en el bolsillo: la plata no se toca",
                    "Doce uvas y doce deseos… y pide uno extra",
                    "Barre la casa hacia afuera para sacar lo malo",
                    "Calzones dorados: brillar también es cábala",
                    "Limpia la casa entera antes de las 12. Obvio.",
                    "Anillo de oro en la copa para el amor",
                    "Calzones rojos, ya sabes por qué",
                    "Maleta a la cuadra, sí o sí",
                    "Billete en el zapato toda la noche",
                    "Hace TODAS las cábalas, por si acaso",
                    "Escribe lo que suelta en un papel y lo quema"]),
      caption="Tu cábala de Año Nuevo según tu signo 🥂🧳 Desliza 👉 Guárdalo 📌 y mándaselo a quien pasa el 31 contigo 👇 ¿Cuál vas a hacer tú?\n\n#añonuevo #cabalas #2027 "))

for p in POSTS:
    p["caption"] = p["caption"] + TAGS + "\n\nSíguenos en @horospococl para tu horóscopo diario 🔮"

# Serie de compatibilidades (dic 2026 - ene 2027)
_C = [
 ("c01", "2026-12-03", "Escorpio", "Leo", "Química explosiva: se miran y arde todo", "Los dos quieren tener la última palabra", "Intenso, celoso y adictivo. Puro drama, pura pasión."),
 ("c02", "2026-12-10", "Géminis", "Sagitario", "Nunca se aburren: siempre hay un plan nuevo", "Ninguno de los dos contesta el WhatsApp", "Funciona… pero nunca van a llegar a la hora"),
 ("c03", "2026-12-17", "Cáncer", "Capricornio", "Cáncer pone el cariño, Capricornio la estabilidad", "Cáncer quiere hablar de sentimientos. Capricornio está en una reunión.", "Pareja de casa propia y perro a los 3 años"),
 ("c04", "2026-12-26", "Tauro", "Virgo", "Rutina perfecta: comida rica y todo ordenado", "Virgo critica, Tauro se pone porfiado/a", "De las parejas más estables del zodiaco"),
 ("c05", "2027-01-03", "Piscis", "Acuario", "Dos soñadores con ideas que nadie más entiende", "Piscis siente todo. Acuario analiza todo.", "Rara, pero bonita. Como película indie."),
 ("c06", "2027-01-07", "Aries", "Leo", "Pura energía: viven la vida a mil", "Dos egos en la misma pieza", "Funciona si se turnan para ser protagonistas"),
 ("c07", "2027-01-10", "Libra", "Géminis", "Conversaciones infinitas y carretes épicos", "Nadie decide dónde comer. Nunca.", "Funciona si uno de los dos aprende a decidir"),
 ("c08", "2027-01-14", "Escorpio", "Piscis", "Conexión casi telepática", "Mucha intensidad, muchas lágrimas", "Almas gemelas nivel teleserie turca"),
]
_TAGMAP = {"Géminis": "geminis", "Cáncer": "cancer"}
COMPAT = []
for cid, d, a, b, good, bad, ver in _C:
    ta, tb = _TAGMAP.get(a, a.lower()), _TAGMAP.get(b, b.lower())
    COMPAT.append(dict(
        id=cid, date=d, kind="compat", pair=(a, b),
        hook=f"{a} + {b}: ¿amor o desastre?",
        items=[("Lo bueno", good), ("Lo malo", bad), ("Veredicto", ver)],
        cta=f"Etiqueta a tu {a} o a tu {b}",
        caption=(f"{a} {SYM[a]} + {b} {SYM[b]}: ¿amor o desastre? 💘 Etiqueta a tu pareja y comenten qué signos son 👇 "
                 f"¿Qué combinación analizamos la próxima semana?\n\n#{ta} #{tb} #compatibilidad #compatibilidadzodiacal "
                 + TAGS + "\n\nSíguenos en @horospococl para tu horóscopo diario 🔮")))
POSTS_ALL = POSTS + COMPAT

# Instagram limita a 5 hashtags por post (desde dic-2025): 3 del tema + 2 fijos de marca.
BASE_TAGS = ["#horoscopo", "#horoscopochile"]
def limit_tags(caption, n=5):
    tags = re.findall(r"#[\wáéíóúñü]+", caption)
    specific = [t for t in tags if t not in BASE_TAGS and t not in TAGS.split()]
    keep = []
    for t in specific[:n - len(BASE_TAGS)] + BASE_TAGS:
        if t not in keep: keep.append(t)
    body = re.sub(r"(\s*#[\wáéíóúñü]+)+", "", caption.split("\n\nSíguenos")[0]).rstrip()
    return body + "\n\n" + " ".join(keep[:n]) + "\n\nSíguenos en @horospococl para tu horóscopo diario 🔮"

for _p in POSTS_ALL:
    _p["caption"] = limit_tags(_p["caption"])

# Serie "El menú del zodiaco" (collab con locales chilenos). x01 = versión genérica / muestra para invitar locales.
def menu_post(pid, date, items, local=None, handle=None):
    lugar = local or "la picada"
    cap = (f"Horóscopo de {lugar}: tu pedido según tu signo 🍔🌭✨ Busca el tuyo y etiqueta con quién vas a ir 👇 "
           f"¿Le achuntamos? Comenta tu signo y lo que pides de verdad 😂")
    if handle: cap += f"\n\nCon {handle} 🤝"
    cap += "\n\n#comidachilena #picada #menudelzodiaco"
    return dict(id=pid, date=date, kind="grid12", hook=f"Lo que pides en {lugar} según tu signo",
                items=weekly(items), cta="Etiqueta con quién vas a ir",
                caption=limit_tags(cap + " " + TAGS))

MENU = [menu_post("x01", "2026-12-05", [
    "Completo italiano. Al tiro y sin mirar la carta.",
    "Chorrillana “pa' compartir”. No comparte.",
    "Dos cosas distintas y prueba lo de todos",
    "Cazuela, como la de la abuela",
    "El sánguche más grande de la carta",
    "Ensalada… y te roba papas fritas",
    "Lo mismo que tú. No pudo decidir.",
    "Todo con harto ají. Pero HARTO.",
    "El plato raro que nadie conoce",
    "El menú del día: es lo más conveniente",
    "Algo que no está en la carta",
    "Sopaipillas, aunque haga 30 grados",
])]
POSTS_ALL += MENU

# Serie "Horóscopo picante 🌶️" (sábados): coqueteo con humor, nada explícito (para no perder recomendaciones).
PICANTE = [dict(id="m22", date="2026-12-02", kind="meme", serie="HORÓSCOPO PICANTE",
      hook="Cómo coquetea cada signo",
      items=weekly(["“Estoy afuera”. No avisó que venía.",
                    "Te invita a comer. La comida ES el coqueteo.",
                    "Te manda 40 memes seguidos. Eso es amor.",
                    "“¿Llegaste bien a tu casa?” Y lo dice en serio.",
                    "Sube una historia regia y espera tu reacción",
                    "Se acuerda de TODO lo que le contaste",
                    "Coquetea con todos. Pero contigo, distinto.",
                    "Una mirada. Una sola. Y quedaste.",
                    "“¿Y si nos arrancamos a la playa este finde?”",
                    "Te hace un espacio en su agenda. Literal.",
                    "Te habla de teorías conspirativas a las 3 AM",
                    "Ya le puso nombre a sus futuros hijos"]),
      caption=limit_tags("Cómo coquetea cada signo 🌶️😏 Desliza 👉 y etiqueta a quien te coquetea así 👀 "
                         "¿Le achuntamos con el tuyo? Comenta tu signo 👇\n\nNueva serie: Horóscopo picante 🌶️ ¿Quieres más? Comenta con un 🌶️"
                         "\n\n#horoscopopicante #coqueteo #signos " + TAGS))]
POSTS_ALL += PICANTE

_PIC_TAGS = " #horoscopopicante #coqueteo #signos " + TAGS
PICANTE2 = [
 dict(id="p02", date="2026-12-19", kind="top3", serie="HORÓSCOPO PICANTE",
      hook="Los 3 signos más coquetos del zodiaco",
      items=[("Leo", "Sabe que es irresistible. Y lo usa."),
             ("Libra", "Coquetea hasta con el garzón. Sin darse cuenta."),
             ("Escorpio", "No dice nada. Solo te mira. Y funciona.")],
      cta="Etiqueta al más coqueto que conoces",
      caption=limit_tags("Los 3 signos más coquetos del zodiaco 🌶️😏 ¿Te tocó uno? Etiqueta al más coqueto que conoces 👇\n\nHoróscopo picante 🌶️ Comenta con un 🌶️ si quieres más" + _PIC_TAGS)),
 dict(id="p03", date="2027-01-02", kind="meme", serie="HORÓSCOPO PICANTE",
      hook="Cada signo cuando le escribe a su crush a las 2 AM",
      items=weekly(["“¿Estás despierto/a?” Sin saludar.",
                    "“¿Tienes hambre? Tengo completos.”",
                    "Le manda un audio de 7 minutos",
                    "“Me acordé de ti” y una foto de la luna",
                    "Una selfie “sin querer”",
                    "Escribe, borra, corrige, borra. No manda nada.",
                    "“Holi, ¿qué haces?” con 3 emojis",
                    "“Ven.” Punto. Nada más.",
                    "“Estoy en tu barrio” (no lo está)",
                    "Está durmiendo. Mañana trabaja.",
                    "Le manda un meme de astronomía. Es su forma.",
                    "Le escribe una carta de amor que nunca envía"]),
      caption=limit_tags("Cada signo cuando le escribe a su crush a las 2 AM 📱🌙 Desliza 👉 y mándaselo a tu crush (si te atreves) 😏 ¿Cuál eres tú? Comenta tu signo 👇\n\nHoróscopo picante 🌶️" + _PIC_TAGS)),
 dict(id="p04", date="2027-01-09", kind="grid12", serie="HORÓSCOPO PICANTE",
      hook="Cómo besa cada signo",
      items=weekly(["Con pasión y sin avisar", "Lento, sin ningún apuro", "Entre risas y conversa",
                    "Con los ojos cerrados y el corazón", "De película, con música de fondo", "Perfecto. Lo ensayó.",
                    "Romántico y con buena luz", "Intenso. Te deja pensando días.", "Espontáneo, en cualquier parte",
                    "Pocos, pero inolvidables", "Cuando menos lo esperas", "Como en un sueño"]),
      cta="Comenta tu signo: ¿le achuntamos?",
      caption=limit_tags("Cómo besa cada signo 💋🌶️ Busca el tuyo y comenta si le achuntamos 👇 Etiqueta a quien quieres que lo compruebe 😏\n\nHoróscopo picante 🌶️" + _PIC_TAGS)),
]
POSTS_ALL += PICANTE2

# Formato "¡Pausa el video!" ⏸️: 12 cartas pasan rápido, cada uno pausa y comenta qué le salió.
PAUSA = [dict(id="z01", date="2026-12-29", kind="pausa",
      hook="Pausa el video y descubre lo que te trae 2027",
      label="2027 TE TRAE…",
      cards=["Un viaje que no tenías en los planes",
             "Plata extra cuando menos lo esperas",
             "Un amor de verano que se queda",
             "Por fin cumples esa meta que venías postergando",
             "Una amistad nueva que te cambia el año",
             "Una pega nueva (y mejor pagada)",
             "Te reconcilias con alguien importante",
             "Cambio de casa. O de pieza. Algo es algo.",
             "Tu ex vuelve… y tú ya estás en otra",
             "Paz mental. La que tanto pediste.",
             "Un carrete legendario del que se hablará años",
             "Te ganas algo: rifa, sorteo o premio"],
      cta="Comenta qué te salió",
      caption=limit_tags("¡Pausa el video! ⏸️ ¿Qué te trae 2027? 🔮 Comenta qué te salió 👇 "
                         "Mándaselo a tu amigo/a para ver qué le toca a él/ella y guárdalo 📌 para ver si se cumple ✨"
                         "\n\n#2027 #añonuevo #pausaelvideo " + TAGS))]
POSTS_ALL += PAUSA
