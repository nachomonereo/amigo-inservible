# -*- coding: utf-8 -*-
"""
EL AMIGO INSERVIBLE — Generador Ultra-Minimalista (Estilo Flork / Monolínea a Mano)
Regla estricta de los 3 colores sobre fondo BLANCO PURO (#FFFFFF):
  1. Naranja Copic YR68 : #F37021
  2. Azul Copic FB2     : #0066CC
  3. Negro Clásico      : #141414
Incluye icono minimalista de Caca en la esquina para cartas de +8 jugadores,
elimina cartas de personas específicas e incluye Cartas en Blanco personalizables.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATOS_DIR = ROOT / "datos"
ILUS_DIR = ROOT / "ilustraciones"
ICON_DIR = ROOT / "iconos"

DATOS_DIR.mkdir(exist_ok=True)
ILUS_DIR.mkdir(exist_ok=True)
ICON_DIR.mkdir(exist_ok=True)

# PALETA ESTRICTA DE 3 COLORES + BLANCO PURO
BLACK = "#141414"
ORANGE_YR68 = "#F37021"  # Copic YR68
BLUE_FB2 = "#0066CC"     # Copic FB2
WHITE = "#FFFFFF"

CATEGORIES = {
    "naranja": {
        "id": "naranja",
        "name": "ROBO Y CAOS",
        "short": "ACCIÓN · YR68",
        "color": ORANGE_YR68,
        "bg": WHITE,
        "timing": "EN TU TURNO",
        "icon": "iconos/naranja.svg",
    },
    "azul": {
        "id": "azul",
        "name": "ESCUDO Y TÁCTICA",
        "short": "REACCIÓN / TÁCTICA · FB2",
        "color": BLUE_FB2,
        "bg": WHITE,
        "timing": "INSTANTÁNEA O TÁCTICA",
        "icon": "iconos/azul.svg",
    },
    "negro": {
        "id": "negro",
        "name": "RETO Y MALDICIÓN",
        "short": "MALDICIÓN · CLÁSICO",
        "color": BLACK,
        "bg": WHITE,
        "timing": "RETO O ESPECIAL",
        "icon": "iconos/negro.svg",
    },
}

# 54 diseños únicos (35 originales generales + 18 nuevas + 1 Carta en Blanco con 4 copias = 72 cartas en 8 pliegos A4)
# Ninguna carta nombra a personas específicas.
# `poop_plus`: True -> lleva una caca minimalista en la esquina (para añadir en partidas de +8 jugadores).
CARDS = [
    # --- 35 CARTAS ORIGINALES RECONSTRUIDAS (SIN NOMBRES PROPIOS) ---
    {
        "num": 1,
        "id": "01_regalo_minion",
        "title": "REGALO MÍNION",
        "subtitle": "CAMBIO POR TAMAÑO",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Cambia tu regalo por el regalo más pequeño que haya ahora mismo en la partida.",
        "quote": "Chiquitito pero sospechoso.",
        "artwork": "ilustraciones/01_regalo_minion.svg",
        "sim_effect": "swap_trait",
    },
    {
        "num": 2,
        "id": "02_regalo_equilibrista",
        "title": "REGALO EQUILIBRISTA",
        "subtitle": "RETO EN LA CABEZA",
        "category": "negro",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Mantén tu regalo sobre la cabeza hasta que te lo roben. Si se cae, pierdes tu próximo turno.",
        "quote": "Dignidad cero, equilibrio diez.",
        "artwork": "ilustraciones/02_regalo_equilibrista.svg",
        "sim_effect": "curse",
    },
    {
        "num": 3,
        "id": "03_va_a_ser_que_no",
        "title": "VA A SER QUE NO",
        "subtitle": "¡JUGAR EN CUALQUIER MOMENTO!",
        "category": "azul",
        "origin": "original",
        "copies": 5,
        "poop_plus": False,
        "poop_extra_copies": 1,
        "rule": "Úsala como escudo instantáneo para cancelar la acción de otra carta (incluso otro «Va a ser que no»).",
        "quote": "Hoy no.",
        "artwork": "ilustraciones/03_va_a_ser_que_no.svg",
        "sim_effect": "nope",
    },
    {
        "num": 4,
        "id": "04_regalo_gloton",
        "title": "REGALO GLOTÓN",
        "subtitle": "CAMBIO POR TAMAÑO",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Cambia tu regalo por el más grande y aparatoso de todos los regalos de la mesa.",
        "quote": "Seguro que es una caja vacía.",
        "artwork": "ilustraciones/04_regalo_gloton.svg",
        "sim_effect": "swap_trait",
    },
    {
        "num": 5,
        "id": "05_regalo_kilimanjaro",
        "title": "REGALO KILIMANJARO",
        "subtitle": "MONTAÑA CENTRAL",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": True,
        "rule": "Todos los regalos vuelven a una montaña en el centro y todos cogen uno en orden de edad.",
        "quote": "Vuelta a empezar.",
        "artwork": "ilustraciones/05_regalo_kilimanjaro.svg",
        "sim_effect": "global_shuffle",
    },
    {
        "num": 6,
        "id": "06_regalo_espia",
        "title": "REGALO ESPÍA",
        "subtitle": "VISTAZO SECRETO",
        "category": "azul",
        "origin": "original",
        "copies": 2,
        "poop_plus": False,
        "rule": "Mira en secreto el contenido de un regalo antes de decidir si te lo quedas. Nadie más puede verlo.",
        "quote": "Información privilegiada.",
        "artwork": "ilustraciones/06_regalo_espia.svg",
        "sim_effect": "peek_steal",
    },
    {
        "num": 7,
        "id": "07_regalo_infinito",
        "title": "REGALO INFINITO",
        "subtitle": "PATATA CALIENTE",
        "category": "negro",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Este regalo queda marcado: debe intercambiarse obligatoriamente en cada turno hasta el final.",
        "quote": "Nadie se encariñe con él.",
        "artwork": "ilustraciones/07_regalo_infinito.svg",
        "sim_effect": "hot_potato",
    },
    {
        "num": 8,
        "id": "08_regalo_360",
        "title": "REGALO 360°",
        "subtitle": "CAMBIO POR FORMA",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Cambia tu regalo por el regalo más redondo o cilíndrico que haya en la sala.",
        "quote": "Si rueda, vale.",
        "artwork": "ilustraciones/08_regalo_360.svg",
        "sim_effect": "swap_trait",
    },
    {
        "num": 9,
        "id": "09_regalo_marty_mcfly",
        "title": "MARTY MCFLY",
        "subtitle": "VIAJE EN EL TIEMPO",
        "category": "azul",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Rebobina dos turnos: los regalos afectados vuelven exactamente a donde estaban hace 2 jugadas.",
        "quote": "88 millas por hora.",
        "artwork": "ilustraciones/09_regalo_marty_mcfly.svg",
        "sim_effect": "rewind",
    },
    {
        "num": 10,
        "id": "10_regalo_caducado",
        "title": "REGALO CADUCADO",
        "subtitle": "RECICLAJE",
        "category": "azul",
        "origin": "original",
        "copies": 2,
        "poop_plus": False,
        "rule": "Resucita una carta cualquiera del montón de descartes y úsala de inmediato.",
        "quote": "Todavía sirve.",
        "artwork": "ilustraciones/10_regalo_caducado.svg",
        "sim_effect": "revive_card",
    },
    {
        "num": 11,
        "id": "11_regalo_bumeran",
        "title": "REGALO BUMERÁN",
        "subtitle": "¡REACCIÓN AL ROBO!",
        "category": "azul",
        "origin": "original",
        "copies": 2,
        "poop_plus": False,
        "rule": "Cuando te quiten tu regalo, juega esta carta: vuelve inmediatamente a tus manos.",
        "quote": "Ida y vuelta.",
        "artwork": "ilustraciones/11_regalo_bumeran.svg",
        "sim_effect": "boomerang",
    },
    {
        "num": 12,
        "id": "12_regalo_del_chavo",
        "title": "REGALO DEL CHAVO",
        "subtitle": "TODOS A LA IZQUIERDA",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Tu regalo y el de todas las personas de la mesa se mueven un puesto a la izquierda.",
        "quote": "Fue sin querer queriendo.",
        "artwork": "ilustraciones/12_regalo_del_chavo.svg",
        "sim_effect": "rotate_left",
    },
    {
        "num": 13,
        "id": "13_regalo_manos_atadas",
        "title": "MANOS ATADAS",
        "subtitle": "ROBO SIN MANOS",
        "category": "negro",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Coge o roba el regalo que quieras con las manos a la espalda (solo codos, barbilla o dientes).",
        "quote": "Sin babear el celo.",
        "artwork": "ilustraciones/13_regalo_manos_atadas.svg",
        "sim_effect": "steal_target",
    },
    {
        "num": 14,
        "id": "14_regalo_rapero",
        "title": "REGALO RAPERO",
        "subtitle": "MALDICIÓN DE RIMA",
        "category": "negro",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Quien te robe este regalo debe hablar rapeando y rimando el resto del juego (si falla, lo devuelve).",
        "quote": "Sin flow no hay botín.",
        "artwork": "ilustraciones/14_regalo_rapero.svg",
        "sim_effect": "curse",
    },
    {
        "num": 15,
        "id": "15_regalo_del_mesias",
        "title": "REGALO DEL MESÍAS",
        "subtitle": "30 SEGUNDOS DE PODER",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": True,
        "rule": "Durante 30 segundos puedes intercambiar todos los regalos que quieras entre quienes quieras.",
        "quote": "Caos omnipotente.",
        "artwork": "ilustraciones/15_regalo_del_mesias.svg",
        "sim_effect": "global_shuffle",
    },
    {
        "num": 16,
        "id": "16_regalo_cuantico",
        "title": "REGALO CUÁNTICO",
        "subtitle": "REGLA INVENTADA",
        "category": "negro",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "No sabemos para qué sirve esta carta. Invéntate una regla razonable ahora mismo y aplícala.",
        "quote": "Física avanzada de salón.",
        "artwork": "ilustraciones/16_regalo_cuantico.svg",
        "sim_effect": "steal_target",
    },
    {
        "num": 17,
        "id": "17_regalo_congelado",
        "title": "REGALO CONGELADO",
        "subtitle": "BLINDAJE 1 RONDA",
        "category": "azul",
        "origin": "original",
        "copies": 3,
        "poop_plus": False,
        "poop_extra_copies": 1,
        "rule": "Congela tu regalo: nadie puede robártelo ni obligarte a cambiarlo durante una ronda completa.",
        "quote": "Ni lo mires.",
        "artwork": "ilustraciones/17_regalo_congelado.svg",
        "sim_effect": "freeze",
    },
    {
        "num": 18,
        "id": "18_regalo_mudo",
        "title": "REGALO MUDO",
        "subtitle": "SILENCIO 2 TURNOS",
        "category": "negro",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Quien te robe este regalo debe permanecer en silencio 2 rondas. Si habla o se ríe alto, lo devuelve.",
        "quote": "Shhh.",
        "artwork": "ilustraciones/18_regalo_mudo.svg",
        "sim_effect": "curse",
    },
    {
        "num": 19,
        "id": "19_regalo_duplicado",
        "title": "REGALO DUPLICADO",
        "subtitle": "OBJETO DE LA CASA",
        "category": "negro",
        "origin": "original",
        "copies": 1,
        "poop_plus": True,
        "rule": "Debes buscar un objeto aleatorio de la casa donde estáis y añadirlo como regalo extra.",
        "quote": "¿Quién ha envuelto una patata?",
        "artwork": "ilustraciones/19_regalo_duplicado.svg",
        "sim_effect": "curse",
    },
    {
        "num": 20,
        "id": "20_regalo_bling",
        "title": "REGALO BLING",
        "subtitle": "MÁS BRILLI-BRILLI",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Cambia tu regalo por el paquete que tenga más brilli-brilli, lazos o papel brillante.",
        "quote": "Instinto de urraca.",
        "artwork": "ilustraciones/20_regalo_bling.svg",
        "sim_effect": "swap_trait",
    },
    {
        "num": 21,
        "id": "21_intercambio_almas",
        "title": "INTERCAMBIO DE ALMAS",
        "subtitle": "TITIRITERO",
        "category": "azul",
        "origin": "original",
        "copies": 2,
        "poop_plus": False,
        "rule": "Elige a otros dos jugadores cualesquiera para que intercambien sus regalos entre ellos.",
        "quote": "Ver el mundo arder.",
        "artwork": "ilustraciones/21_intercambio_almas.svg",
        "sim_effect": "third_party_swap",
    },
    {
        "num": 22,
        "id": "22_regalo_descarto",
        "title": "REGALO DESCARTO",
        "subtitle": "CAMBIO DE MANO",
        "category": "azul",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Cambia todas las cartas que te queden en la mano con el jugador sentado a tu izquierda.",
        "quote": "Suerte con eso.",
        "artwork": "ilustraciones/22_regalo_descarto.svg",
        "sim_effect": "hand_swap",
    },
    {
        "num": 23,
        "id": "23_regalo_alcoholico",
        "title": "REGALO BRINDIS",
        "subtitle": "ROBO CON TRAGO",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": True,
        "rule": "Robas un regalo y sirves un chupito o bebida a la víctima. Asegúrate de que se lo tome.",
        "quote": "A tu salud.",
        "artwork": "ilustraciones/23_regalo_alcoholico.svg",
        "sim_effect": "steal_target",
    },
    {
        "num": 24,
        "id": "24_regalo_generalisimo",
        "title": "PASO A LA DERECHA",
        "subtitle": "TODOS A LA DERECHA",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Tu regalo y el de todas las personas de la mesa se mueven un puesto hacia la derecha.",
        "quote": "Orden de rotación.",
        "artwork": "ilustraciones/24_regalo_generalisimo.svg",
        "sim_effect": "rotate_right",
    },
    {
        "num": 25,
        "id": "25_bomba_contrarreloj",
        "title": "BOMBA CONTRARRELOJ",
        "subtitle": "¡4 SEGUNDOS · TODOS!",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": True,
        "rule": "Cuenta 4 segundos: todos a la vez tenéis 4 segundos para robar un regalo de la mesa.",
        "quote": "4, 3, 2, 1...",
        "artwork": "ilustraciones/25_bomba_contrarreloj.svg",
        "sim_effect": "global_shuffle",
    },
    {
        "num": 26,
        "id": "26_regalo_festivo",
        "title": "REGALO FESTIVO",
        "subtitle": "ENVOLTORIO TEMÁTICO",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Coge directamente el regalo que tenga el envoltorio más exageradamente festivo o navideño.",
        "quote": "Mucho lazo, poco criterio.",
        "artwork": "ilustraciones/26_regalo_festivo.svg",
        "sim_effect": "swap_trait",
    },
    {
        "num": 27,
        "id": "27_sevilla_roma",
        "title": "SEVILLA Y ROMA",
        "subtitle": "CAMBIO DE SILLA",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": True,
        "rule": "Todos dejan su regalo en el sitio y cambian de silla: te quedas el regalo de tu nueva silla.",
        "quote": "Quien se fue a Sevilla...",
        "artwork": "ilustraciones/27_sevilla_roma.svg",
        "sim_effect": "global_shuffle",
    },
    {
        "num": 28,
        "id": "28_regalo_cegato",
        "title": "REGALO CEGATO",
        "subtitle": "ROBO A CIEGAS",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Cierra los ojos, da una vuelta y roba al tacto el primer regalo que consigas tocar.",
        "quote": "Eso no es un paquete, es una rodilla.",
        "artwork": "ilustraciones/28_regalo_cegato.svg",
        "sim_effect": "random_steal",
    },
    {
        "num": 29,
        "id": "29_regalo_pokemon",
        "title": "REGALO POKÉMON",
        "subtitle": "CULTURA GENERAL",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": True,
        "rule": "Ronda rápida: quien no sepa decir un Pokémon sin repetir en 3 segundos cambia regalo como tú digas.",
        "quote": "Pikachu ya lo han dicho.",
        "artwork": "ilustraciones/29_regalo_pokemon.svg",
        "sim_effect": "third_party_swap",
    },
    {
        "num": 30,
        "id": "30_regalo_wallapop",
        "title": "REGALO WALLAPOP",
        "subtitle": "AL MEJOR POSTOR",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Oferta tu regalo durante 20 segundos y cámbialo con quien te haga la mejor oferta o favor.",
        "quote": "¿Sigue disponible?",
        "artwork": "ilustraciones/30_regalo_wallapop.svg",
        "sim_effect": "steal_target",
    },
    {
        "num": 31,
        "id": "31_regalo_generacional",
        "title": "CHOQUE DE EDADES",
        "subtitle": "PEQUEÑO ↔ MAYOR",
        "category": "naranja",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "La persona más joven de toda la partida le cambia obligatoriamente el regalo a la de mayor edad.",
        "quote": "Respeto intergeneracional.",
        "artwork": "ilustraciones/31_regalo_generacional.svg",
        "sim_effect": "third_party_swap",
    },
    {
        "num": 32,
        "id": "32_regalo_envenenado",
        "title": "REGALO ENVENENADO",
        "subtitle": "PIERDE UN TURNO",
        "category": "negro",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Intercambia tu regalo con quien quieras: esa persona queda paralizada y pierde su próximo turno.",
        "quote": "Con cariño.",
        "artwork": "ilustraciones/32_regalo_envenenado.svg",
        "sim_effect": "poison_swap",
    },
    {
        "num": 33,
        "id": "33_regalo_espejismo",
        "title": "REGALO ESPEJISMO",
        "subtitle": "¡REBOTE INSTANTÁNEO!",
        "category": "azul",
        "origin": "original",
        "copies": 3,
        "poop_plus": False,
        "poop_extra_copies": 1,
        "rule": "Protégete del efecto de otra carta y haz que ese mismo efecto le rebote a quien la lanzó.",
        "quote": "Tú mismo.",
        "artwork": "ilustraciones/33_regalo_espejismo.svg",
        "sim_effect": "reflect",
    },
    {
        "num": 34,
        "id": "34_explosion_final",
        "title": "EXPLOSIÓN FINAL",
        "subtitle": "¡DESPUÉS DE ABRIR!",
        "category": "negro",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Guárdala hasta el final: DESPUÉS de abrir todos los regalos, puedes cambiar el tuyo una última vez.",
        "quote": "La traición definitiva.",
        "artwork": "ilustraciones/34_explosion_final.svg",
        "sim_effect": "endgame_steal",
    },
    {
        "num": 35,
        "id": "35_regalo_perdido",
        "title": "REGALO PERDIDO",
        "subtitle": "BAJO LA MESA",
        "category": "azul",
        "origin": "original",
        "copies": 1,
        "poop_plus": False,
        "rule": "Cambia tu regalo con alguien y esconde el nuevo bajo tu silla 1 ronda: nadie podrá tocarlo.",
        "quote": "Ausente en reparto.",
        "artwork": "ilustraciones/35_regalo_perdido.svg",
        "sim_effect": "steal_target",
    },

    # --- 18 CARTAS NUEVAS ULTRA-DIVERTIDAS ---
    {
        "num": 36,
        "id": "36_regalo_sherlock",
        "title": "REGALO SHERLOCK",
        "subtitle": "AGITAR Y OLER",
        "category": "azul",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Agita, huele y pesa hasta 2 regalos ajenos durante 10 segundos antes de decidir si robas uno.",
        "quote": "Suena a calcetines.",
        "artwork": "ilustraciones/36_regalo_sherlock.svg",
        "sim_effect": "peek_steal",
    },
    {
        "num": 37,
        "id": "37_amazon_prime",
        "title": "ENTREGA URGENTE",
        "subtitle": "A DOMICILIO",
        "category": "naranja",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Señala cualquier regalo: su dueño debe levantarse, traértelo haciendo una reverencia y llevarse el tuyo.",
        "quote": "Cinco estrellas al repartidor.",
        "artwork": "ilustraciones/37_amazon_prime.svg",
        "sim_effect": "steal_target",
    },
    {
        "num": 38,
        "id": "38_regalo_hacienda",
        "title": "INSPECCIÓN FISCAL",
        "subtitle": "IMPUESTO AL LUJO",
        "category": "naranja",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Quien tenga el regalo con pinta de ser más caro o mejor envuelto debe entregártelo a cambio del tuyo.",
        "quote": "Hacienda somos todos.",
        "artwork": "ilustraciones/38_regalo_hacienda.svg",
        "sim_effect": "steal_target",
    },
    {
        "num": 39,
        "id": "39_drama_queen",
        "title": "DRAMA QUEEN",
        "subtitle": "CHANTAJE TEATRAL",
        "category": "negro",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Pide un regalo llorando de rodillas. Si la mesa aprueba tu actuación, su dueño está obligado a dártelo.",
        "quote": "Puro teatro.",
        "artwork": "ilustraciones/39_drama_queen.svg",
        "sim_effect": "steal_target",
    },
    {
        "num": 40,
        "id": "40_regalo_bascula",
        "title": "REGALO BÁSCULA",
        "subtitle": "AL PESO",
        "category": "naranja",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Sostén tu regalo en una mano y el de otro jugador en la otra: quédate obligatoriamente el que pese más.",
        "quote": "Cuarto y mitad.",
        "artwork": "ilustraciones/40_regalo_bascula.svg",
        "sim_effect": "swap_trait",
    },
    {
        "num": 41,
        "id": "41_regalo_tinder",
        "title": "REGALO MATCH",
        "subtitle": "SWIPE A LA DERECHA",
        "category": "azul",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Señala 3 regalos: descarta dos diciendo «Paso» y grita «¡Match!» al tercero para cambiártelo.",
        "quote": "Amor a primera caja.",
        "artwork": "ilustraciones/41_regalo_tinder.svg",
        "sim_effect": "steal_target",
    },
    {
        "num": 42,
        "id": "42_regalo_karma",
        "title": "REGALO KARMA",
        "subtitle": "¡REACCIÓN AL ROBO!",
        "category": "azul",
        "origin": "nueva",
        "copies": 3,
        "poop_plus": False,
        "poop_extra_copies": 1,
        "rule": "Cuando te roben tu regalo, déjalo ir, pero roba inmediatamente el regalo de cualquier otra persona.",
        "quote": "Todo vuelve.",
        "artwork": "ilustraciones/42_regalo_karma.svg",
        "sim_effect": "karma",
    },
    {
        "num": 43,
        "id": "43_guardaespaldas",
        "title": "GUARDAESPALDAS",
        "subtitle": "¡ESCUDO HUMANO!",
        "category": "azul",
        "origin": "nueva",
        "copies": 2,
        "poop_plus": True,
        "rule": "Cuando intenten robarte, señala a otro jugador: el ladrón está obligado a robarle a él en tu lugar.",
        "quote": "¡Al suelo!",
        "artwork": "ilustraciones/43_guardaespaldas.svg",
        "sim_effect": "redirect",
    },
    {
        "num": 44,
        "id": "44_subasta_peloteo",
        "title": "SUBASTA DE PIROPOS",
        "subtitle": "15 SEGUNDOS DE PELOTEO",
        "category": "naranja",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": True,
        "rule": "Escucha cumplidos durante 15 segundos y cambia tu regalo con quien te haya hecho mejor la pelota.",
        "quote": "Cero vergüenza.",
        "artwork": "ilustraciones/44_subasta_peloteo.svg",
        "sim_effect": "steal_target",
    },
    {
        "num": 45,
        "id": "45_piedra_papel_robo",
        "title": "PIEDRA, PAPEL O ROBO",
        "subtitle": "DUELO A UNA SOLA",
        "category": "naranja",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Reta a alguien a Piedra, Papel o Tijera (a una). Si ganas, le robas; si pierdes, él decide si cambiáis.",
        "quote": "Siempre sacan tijera.",
        "artwork": "ilustraciones/45_piedra_papel_robo.svg",
        "sim_effect": "duel_steal",
    },
    {
        "num": 46,
        "id": "46_regalo_siesta",
        "title": "REGALO SIESTA",
        "subtitle": "MODO NO MOLESTAR",
        "category": "negro",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Tu regalo se echa la siesta: reclínate tranquilo, nadie puede robarte ni tú robar durante 1 ronda.",
        "quote": "Cinco minutitos más.",
        "artwork": "ilustraciones/46_regalo_siesta.svg",
        "sim_effect": "freeze",
    },
    {
        "num": 47,
        "id": "47_robin_hood",
        "title": "ROBIN HOOD",
        "subtitle": "JUSTICIA POÉTICA",
        "category": "naranja",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": True,
        "rule": "Quítale el regalo a quien tenga cara de más felicidad y dáselo a quien tenga cara de mayor desgracia.",
        "quote": "Reparto equitativo.",
        "artwork": "ilustraciones/47_robin_hood.svg",
        "sim_effect": "third_party_swap",
    },
    {
        "num": 48,
        "id": "48_regalo_mimo",
        "title": "REGALO MIMO",
        "subtitle": "SOLO MÍMICA",
        "category": "negro",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Cambia tu regalo con alguien: esa persona solo puede comunicarse con mímica hasta su próximo turno.",
        "quote": "Caja invisible.",
        "artwork": "ilustraciones/48_regalo_mimo.svg",
        "sim_effect": "poison_swap",
    },
    {
        "num": 49,
        "id": "49_ver_el_futuro",
        "title": "VER EL FUTURO",
        "subtitle": "TOP 3 DEL MAZO",
        "category": "azul",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Mira las 3 primeras cartas del mazo central: quédate 1 en secreto y devuelve las otras 2 arriba.",
        "quote": "Lo veo todo.",
        "artwork": "ilustraciones/49_ver_el_futuro.svg",
        "sim_effect": "draw_extra",
    },
    {
        "num": 50,
        "id": "50_regalo_kamikaze",
        "title": "REGALO KAMIKAZE",
        "subtitle": "A ESPALDAS",
        "category": "naranja",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": False,
        "rule": "Mezcla tu regalo y el de otro jugador detrás de tu espalda y que él elija mano izquierda o derecha.",
        "quote": "50% pánico.",
        "artwork": "ilustraciones/50_regalo_kamikaze.svg",
        "sim_effect": "duel_steal",
    },
    {
        "num": 51,
        "id": "51_panico_titanic",
        "title": "PÁNICO EN EL TITANIC",
        "subtitle": "TRIÁNGULO ENFRENTE",
        "category": "naranja",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": True,
        "rule": "Tú y las dos personas sentadas justo enfrente de ti rotáis vuestros 3 regalos en triángulo.",
        "quote": "Cabían dos en la puerta.",
        "artwork": "ilustraciones/51_panico_titanic.svg",
        "sim_effect": "triangle_swap",
    },
    {
        "num": 52,
        "id": "52_regalo_estatua",
        "title": "MODO ESTATUA",
        "subtitle": "EL PRIMERO QUE SE MUEVA",
        "category": "negro",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": True,
        "rule": "Grita «¡Estatuas!»: todos quedan congelados. Al primero que parpadee o se ría le cambias el regalo.",
        "quote": "Ni pestañees.",
        "artwork": "ilustraciones/52_regalo_estatua.svg",
        "sim_effect": "steal_target",
    },
    {
        "num": 53,
        "id": "53_regalo_impostor",
        "title": "EL ARBITRAJE",
        "subtitle": "JUEZ EXTERNO",
        "category": "negro",
        "origin": "nueva",
        "copies": 1,
        "poop_plus": True,
        "rule": "La persona que lleve la prenda de ropa más llamativa hoy decide a dedo quién cambia regalo con quién.",
        "quote": "Veredicto inapelable.",
        "artwork": "ilustraciones/53_regalo_impostor.svg",
        "sim_effect": "judge_swap",
    },

    # --- CARTA 54: CARTA EN BLANCO OFICIAL (4 COPIAS PARA PERSONALIZAR A MANO) ---
    {
        "num": 54,
        "id": "54_carta_en_blanco",
        "title": "REGALO ____________",
        "subtitle": "ESCRIBE TU PROPIA REGLA",
        "category": "negro",
        "origin": "nueva",
        "copies": 4,
        "poop_plus": False,
        "is_blank_template": True,
        "rule": "_____________________________ _____________________________ _____________________________",
        "quote": "Carta comodín para escribir y dibujar a mano.",
        "artwork": "ilustraciones/54_carta_en_blanco.svg",
        "sim_effect": "steal_target",
    },
]

assert len(CARDS) == 54, f"Expected 54 unique entries, got {len(CARDS)}"
total_copies = sum(c["copies"] for c in CARDS)
assert total_copies == 72, f"Expected 72 total cards (8 A4 sheets), got {total_copies}"


# ==============================================================================
# ICONOS MINIMALISTAS A MANO (3 COLORES + ICONO CACA `iconos/caca.svg`)
# ==============================================================================
ICONS_SVG = {
    "naranja": f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">
  <circle cx="20" cy="20" r="17" fill="{ORANGE_YR68}"/>
  <path d="M13 24 L20 11 L27 24 Z" fill="none" stroke="{WHITE}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>""",
    "azul": f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">
  <circle cx="20" cy="20" r="17" fill="{BLUE_FB2}"/>
  <path d="M20 10 L29 14 V21 C29 26.5 24.8 30 20 31.5 C15.2 30 11 26.5 11 21 V14 Z" fill="none" stroke="{WHITE}" stroke-width="2.6" stroke-linejoin="round"/>
</svg>""",
    "negro": f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">
  <circle cx="20" cy="20" r="17" fill="{BLACK}"/>
  <circle cx="15.5" cy="18" r="2.2" fill="{WHITE}"/>
  <circle cx="24.5" cy="18" r="2.2" fill="{WHITE}"/>
  <line x1="14" y1="25" x2="26" y2="25" stroke="{WHITE}" stroke-width="2.6" stroke-linecap="round"/>
</svg>""",
    "caca": f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44">
  <!-- Icono minimalista hecho a mano para cartas de +8 jugadores -->
  <path d="M22 7 C20 11, 27 12, 25 16 H17 C13 16, 13 22, 16 22 H28 C32 22, 32 28, 28 28 H13 C8 28, 8 36, 15 36 H29 C36 36, 36 28, 31 28"
        fill="none" stroke="{BLACK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="18.5" cy="31.5" r="1.4" fill="{BLACK}"/>
  <circle cx="25.5" cy="31.5" r="1.4" fill="{BLACK}"/>
</svg>""",
}


# ==============================================================================
# MOTOR DE DIBUJO SUPER-MINIMALISTA ESTILO FLORK / DOODLE MONOLÍNEA A MANO
# Fondo 100% blanco, trazo orgánico limpio y un único toque de YR68 o FB2.
# ==============================================================================
def flork(x=135, y=135, scale=1.0, flip=False, arms="up", brow=None, mouth="flat", accent=None):
    """Dibuja el muñeco calcetín ultra-minimalista estilo Flork (Imagen ref 1)."""
    sx = -scale if flip else scale
    parts = [f'<g transform="translate({x},{y}) scale({sx},{scale})">']
    # Silueta orgánica del calcetín abierta abajo
    parts.append(
        f'<path d="M -46 42 C -45 -14, -26 -46, 16 -48 C 46 -49, 68 -36, 70 -26 C 71 -19, 52 -16, -2 -15" '
        f'fill="{WHITE}" stroke="{BLACK}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    parts.append(
        f'<path d="M 32 -16 C 42 4, 46 24, 48 42" fill="none" stroke="{BLACK}" stroke-width="3.6" stroke-linecap="round"/>'
    )
    # Dos puntitos minimalistas por ojos
    parts.append(f'<circle cx="18" cy="-29" r="2.3" fill="{BLACK}"/>')
    parts.append(f'<circle cx="44" cy="-31" r="2.3" fill="{BLACK}"/>')

    if brow == "angry":
        parts.append(f'<path d="M 12 -36 L 23 -32 M 49 -37 L 39 -33" stroke="{BLACK}" stroke-width="2.6" stroke-linecap="round"/>')
    elif brow == "sad":
        parts.append(f'<path d="M 12 -32 L 22 -36 M 49 -33 L 39 -37" stroke="{BLACK}" stroke-width="2.6" stroke-linecap="round"/>')
        if accent:
            parts.append(f'<path d="M 18 -24 V -10 M 44 -26 V -12" stroke="{BLUE_FB2}" stroke-width="3" stroke-linecap="round"/>')

    if mouth == "o":
        parts.append(f'<circle cx="34" cy="-21" r="3.5" fill="none" stroke="{BLACK}" stroke-width="2.8"/>')
    elif mouth == "smile":
        parts.append(f'<path d="M 24 -22 Q 32 -16 40 -22" fill="none" stroke="{BLACK}" stroke-width="2.8" stroke-linecap="round"/>')

    # Bracitos palo con manitas en V como en la imagen de referencia 1
    if arms == "up":
        parts.append(
            f'<path d="M -18 4 L -24 -64 M -24 -64 L -31 -74 M -24 -64 L -19 -76 '
            f'M 44 -38 L 44 -82 M 44 -82 L 38 -91 M 44 -82 L 49 -91" '
            f'fill="none" stroke="{BLACK}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        )
        parts.append(f'<circle cx="-24" cy="-64" r="4" fill="{BLACK}"/><circle cx="44" cy="-82" r="4" fill="{BLACK}"/>')
    elif arms == "forward":
        parts.append(
            f'<path d="M -10 2 L 62 -4 M 62 -4 L 71 -10 M 62 -4 L 71 2 '
            f'M 38 4 L 76 6 M 76 6 L 84 1 M 76 6 L 84 11" '
            f'fill="none" stroke="{BLACK}" stroke-width="3.4" stroke-linecap="round"/>'
        )
    elif arms == "hips":
        parts.append(
            f'<path d="M -26 -2 L -44 10 L -24 18 M 40 0 L 58 10 L 44 18" '
            f'fill="none" stroke="{BLACK}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    elif arms == "tied":
        parts.append(
            f'<path d="M -18 2 L -52 14 M -54 6 L -48 22 M -48 6 L -54 22" '
            f'fill="none" stroke="{ORANGE_YR68}" stroke-width="3.4" stroke-linecap="round"/>'
        )
    parts.append("</g>")
    return "\n".join(parts)


def gift_doodle(x, y, s=1.0, stroke=BLACK, fill=WHITE, ribbon=ORANGE_YR68, tilt=0):
    """Cajita de regalo dibujada con trazo orgánico minimalista."""
    return (
        f'<g transform="translate({x},{y}) rotate({tilt}) scale({s})">'
        f'<path d="M -22 -14 C -8 -15, 10 -15, 22 -13 C 23 0, 23 14, 21 24 C 6 25, -9 25, -21 23 C -23 10, -23 -2, -22 -14 Z" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M 0 -14 V 24 M -22 4 H 22" stroke="{ribbon}" stroke-width="3.4" stroke-linecap="round"/>'
        f'<path d="M 0 -14 C -14 -28, -20 -15, 0 -14 C 20 -15, 14 -28, 0 -14 Z" fill="none" stroke="{ribbon}" stroke-width="3.2" stroke-linejoin="round"/>'
        f'</g>'
    )


def minimal_hand_pinch(x=140, y=105, color=ORANGE_YR68, mini_gift=True):
    """Mano monolínea editorial sosteniendo algo (inspirada en Imagen ref 4)."""
    return (
        f'<g transform="translate({x},{y})">'
        f'<path d="M 10 72 L 18 22 C 6 32, -8 24, -10 8 C -12 -14, 8 -38, 26 -30 C 34 -26, 38 -14, 36 -4 '
        f'L 44 -42 C 46 -50, 56 -50, 55 -40 L 49 -6 '
        f'L 56 -40 C 58 -48, 68 -47, 66 -38 L 60 -5 '
        f'L 67 -34 C 69 -42, 78 -40, 76 -31 L 68 8 L 74 72" '
        f'fill="{WHITE}" stroke="{color}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        + (gift_doodle(-16, -6, s=0.62, stroke=color, fill=WHITE, ribbon=BLACK, tilt=-14) if mini_gift else "")
        + "</g>"
    )


def wrap_minimal_svg(inner, comment=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 190">
  <!-- {comment} | Dibujo minimalista independiente sobre blanco -->
  <g id="dibujo">
    {inner}
  </g>
</svg>
"""


def build_minimal_scene(card):
    cid = card["id"]
    c = CATEGORIES[card["category"]]["color"]

    scenes = {
        # 1. Mano monolínea pellizcando un regalito diminuto (homenaje directo a ref 4)
        "01_regalo_minion": minimal_hand_pinch(118, 108, color=ORANGE_YR68, mini_gift=True),

        # 2. Flork con regalo haciendo equilibrio en la cabeza
        "02_regalo_equilibrista": (
            flork(132, 146, scale=0.82, arms="hips")
            + gift_doodle(144, 66, s=0.92, stroke=BLACK, ribbon=ORANGE_YR68, tilt=-9)
            + f'<path d="M 104 56 Q 98 66 104 74 M 184 52 Q 190 62 184 70" fill="none" stroke="{ORANGE_YR68}" stroke-width="2.8" stroke-linecap="round"/>'
        ),

        # 3. Flork serio levantando cartel minimalista «NO» en azul FB2
        "03_va_a_ser_que_no": (
            flork(108, 142, scale=0.86, arms="hips", brow="angry")
            + f'<g transform="translate(200,82) rotate(6)"><circle cx="0" cy="0" r="32" fill="{BLUE_FB2}"/><line x1="-16" y1="0" x2="16" y2="0" stroke="{WHITE}" stroke-width="6" stroke-linecap="round"/></g>'
            + f'<line x1="176" y1="108" x2="154" y2="144" stroke="{BLACK}" stroke-width="3.4" stroke-linecap="round"/>'
        ),

        # 4. Flork diminuto intentando abrazar un regalo descomunal YR68
        "04_regalo_gloton": (
            flork(78, 144, scale=0.68, arms="forward")
            + gift_doodle(184, 106, s=1.85, stroke=BLACK, fill=ORANGE_YR68, ribbon=WHITE, tilt=4)
        ),

        # 5. Tres regalitos apilados formando montaña minimalista con banderita
        "05_regalo_kilimanjaro": (
            f'<path d="M 46 160 L 140 44 L 234 160" fill="none" stroke="{BLACK}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
            + gift_doodle(114, 134, s=0.75, stroke=BLACK, ribbon=ORANGE_YR68, tilt=-6)
            + gift_doodle(166, 134, s=0.75, stroke=BLACK, ribbon=BLUE_FB2, tilt=7)
            + gift_doodle(140, 92, s=0.72, stroke=ORANGE_YR68, ribbon=BLACK)
            + f'<path d="M 140 44 V 20 L 164 27 L 140 34" fill="{ORANGE_YR68}" stroke="{BLACK}" stroke-width="2.8" stroke-linejoin="round"/>'
        ),

        # 6. Flork con antifaz/gafas espía azules mirando una caja entreabierta
        "06_regalo_espia": (
            flork(108, 142, scale=0.85, arms="forward")
            + f'<rect x="114" y="110" width="38" height="11" rx="4" fill="{BLUE_FB2}"/>'
            + gift_doodle(204, 126, s=0.9, stroke=BLACK, ribbon=BLUE_FB2, tilt=8)
        ),

        # 7. Símbolo infinito trazado a mano con regalito atrapado
        "07_regalo_infinito": (
            f'<path d="M 86 98 C 46 58, 46 138, 86 98 C 126 58, 154 138, 194 98 C 234 58, 234 138, 194 98 C 154 58, 126 138, 86 98 Z" fill="none" stroke="{BLACK}" stroke-width="3.8" stroke-linecap="round"/>'
            + gift_doodle(140, 98, s=0.72, stroke=ORANGE_YR68, fill=WHITE, ribbon=ORANGE_YR68, tilt=12)
        ),

        # 8. Regalo completamente esférico con lazo YR68 rodando
        "08_regalo_360": (
            f'<circle cx="148" cy="102" r="42" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.6"/>'
            + f'<path d="M 106 102 H 190 M 148 60 V 144" stroke="{ORANGE_YR68}" stroke-width="3.8"/>'
            + f'<path d="M 148 60 C 132 42, 126 58, 148 60 C 170 58, 164 42, 148 60 Z" fill="none" stroke="{ORANGE_YR68}" stroke-width="3.2"/>'
            + f'<path d="M 64 136 Q 86 144 102 138 M 74 118 H 94" stroke="{BLACK}" stroke-width="3" stroke-linecap="round"/>'
        ),

        # 9. Reloj minimalista rebobinando hacia atrás en azul FB2
        "09_regalo_marty_mcfly": (
            f'<circle cx="140" cy="100" r="44" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.6"/>'
            + f'<path d="M 140 72 V 100 L 120 112" fill="none" stroke="{BLUE_FB2}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            + f'<path d="M 82 96 A 58 58 0 0 1 140 42 M 82 96 L 72 82 M 82 96 L 95 85" fill="none" stroke="{ORANGE_YR68}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
        ),

        # 10. Manita saliendo de papelera/descarte sujetando una carta azul
        "10_regalo_caducado": (
            f'<path d="M 96 158 L 184 158 M 108 158 L 114 108 H 166 L 172 158" fill="none" stroke="{BLACK}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
            + f'<path d="M 140 108 V 68" stroke="{BLACK}" stroke-width="3.6" stroke-linecap="round"/>'
            + f'<rect x="124" y="34" width="32" height="44" rx="4" transform="rotate(-10 140 56)" fill="{BLUE_FB2}"/>'
        ),

        # 11. Bumerán limpio en azul FB2 haciendo arco de vuelta
        "11_regalo_bumeran": (
            f'<path d="M 106 58 C 166 36, 214 70, 178 128 C 170 140, 156 132, 164 118 C 182 82, 152 62, 110 74 C 98 78, 96 62, 106 58 Z" fill="{BLUE_FB2}" stroke="{BLACK}" stroke-width="3.4"/>'
            + f'<path d="M 74 128 C 52 92, 62 56, 92 52" fill="none" stroke="{ORANGE_YR68}" stroke-width="3" stroke-dasharray="6 6" stroke-linecap="round"/>'
        ),

        # 12. Tres cajitas minimalistas con gran flecha YR68 a la izquierda
        "12_regalo_del_chavo": (
            gift_doodle(92, 118, s=0.72, stroke=BLACK, ribbon=ORANGE_YR68)
            + gift_doodle(188, 118, s=0.72, stroke=BLACK, ribbon=ORANGE_YR68)
            + f'<path d="M 206 62 H 74 M 74 62 L 94 46 M 74 62 L 94 78" fill="none" stroke="{ORANGE_YR68}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
        ),

        # 13. Flork con manos atadas detrás mordiendo el lazo de un regalo
        "13_regalo_manos_atadas": (
            flork(108, 142, scale=0.84, arms="tied")
            + gift_doodle(192, 122, s=0.85, stroke=BLACK, ribbon=ORANGE_YR68, tilt=-12)
        ),

        # 14. Flork sosteniendo un micrófono minimalista y nota musical
        "14_regalo_rapero": (
            flork(122, 144, scale=0.86, arms="forward")
            + f'<g transform="translate(202,116) rotate(18)"><line x1="0" y1="4" x2="0" y2="28" stroke="{BLACK}" stroke-width="4" stroke-linecap="round"/><circle cx="0" cy="-2" r="8" fill="{ORANGE_YR68}" stroke="{BLACK}" stroke-width="3"/></g>'
            + f'<path d="M 218 68 V 46 L 236 42 V 64" fill="none" stroke="{BLACK}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>'
        ),

        # 15. Flork con brazos en alto tipo Flork original + aureola YR68 y regalos flotando
        "15_regalo_del_mesias": (
            f'<ellipse cx="136" cy="36" rx="24" ry="6" fill="none" stroke="{ORANGE_YR68}" stroke-width="3.4"/>'
            + flork(132, 146, scale=0.82, arms="up")
            + gift_doodle(62, 82, s=0.58, stroke=BLACK, ribbon=ORANGE_YR68, tilt=-14)
            + gift_doodle(218, 82, s=0.58, stroke=BLACK, ribbon=BLUE_FB2, tilt=14)
        ),

        # 16. Flork mirando una caja con signo de interrogación flotando
        "16_regalo_cuantico": (
            flork(102, 144, scale=0.82, arms="hips")
            + gift_doodle(194, 126, s=0.85, stroke=BLACK, ribbon=BLUE_FB2)
            + f'<text x="194" y="76" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="34" fill="{ORANGE_YR68}">?</text>'
        ),

        # 17. Regalo dentro de un cubo de hielo minimalista azul FB2
        "17_regalo_congelado": (
            f'<rect x="92" y="48" width="96" height="96" rx="12" fill="none" stroke="{BLUE_FB2}" stroke-width="3.8"/>'
            + gift_doodle(140, 98, s=0.88, stroke=BLACK, ribbon=BLUE_FB2)
            + f'<path d="M 106 62 L 122 62 M 106 70 L 114 70" stroke="{BLUE_FB2}" stroke-width="3" stroke-linecap="round"/>'
        ),

        # 18. Flork con una tira cruzada X tapándole la boca
        "18_regalo_mudo": (
            flork(136, 144, scale=0.9, arms="hips")
            + f'<path d="M 152 114 L 176 130 M 176 114 L 152 130" stroke="{ORANGE_YR68}" stroke-width="4.2" stroke-linecap="round"/>'
        ),

        # 19. Un desatascador casero con un lacito naranja YR68
        "19_regalo_duplicado": (
            f'<line x1="140" y1="44" x2="140" y2="128" stroke="{BLACK}" stroke-width="5" stroke-linecap="round"/>'
            + f'<path d="M 106 154 C 106 126, 174 126, 174 154 Z" fill="{ORANGE_YR68}" stroke="{BLACK}" stroke-width="3.4" stroke-linejoin="round"/>'
            + f'<path d="M 140 78 C 122 62, 118 82, 140 78 C 162 82, 158 62, 140 78 Z" fill="none" stroke="{BLUE_FB2}" stroke-width="3.2"/>'
        ),

        # 20. Regalo minimalista rodeado de 4 destellos limpios YR68
        "20_regalo_bling": (
            gift_doodle(140, 106, s=1.1, stroke=BLACK, ribbon=ORANGE_YR68)
            + f'<path d="M 74 58 L 78 68 L 88 72 L 78 76 L 74 86 L 70 76 L 60 72 L 70 68 Z" fill="{ORANGE_YR68}"/>'
            + f'<path d="M 208 52 L 212 64 L 224 68 L 212 72 L 208 84 L 204 72 L 192 68 L 204 64 Z" fill="{ORANGE_YR68}"/>'
            + f'<path d="M 204 132 L 207 139 L 214 142 L 207 145 L 204 152 L 201 145 L 194 142 L 201 139 Z" fill="{BLUE_FB2}"/>'
        ),

        # 21. Dos Florks mirándose mientras dos flechas azules cambian sus regalos
        "21_intercambio_almas": (
            flork(74, 146, scale=0.62, arms="none")
            + flork(206, 146, scale=0.62, flip=True, arms="none")
            + f'<path d="M 104 86 Q 140 56 176 86 M 166 86 L 176 86 L 173 76" fill="none" stroke="{BLUE_FB2}" stroke-width="3.4" stroke-linecap="round"/>'
            + f'<path d="M 176 108 Q 140 138 104 108 M 114 108 L 104 108 L 107 118" fill="none" stroke="{ORANGE_YR68}" stroke-width="3.4" stroke-linecap="round"/>'
        ),

        # 22. Mano pasando abanico de 3 cartas minimalistas a la izquierda
        "22_regalo_descarto": (
            f'<rect x="108" y="56" width="44" height="66" rx="5" transform="rotate(-12 130 89)" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.4"/>'
            + f'<rect x="132" y="58" width="44" height="66" rx="5" transform="rotate(8 154 91)" fill="{BLUE_FB2}" stroke="{BLACK}" stroke-width="3.4"/>'
            + f'<path d="M 188 148 H 86 M 86 148 L 102 136 M 86 148 L 102 160" fill="none" stroke="{ORANGE_YR68}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        ),

        # 23. Personaje lamiendo/brindando copa (guiño directo al trazo limpio de ref 3)
        "23_regalo_alcoholico": (
            flork(106, 144, scale=0.84, arms="forward", mouth="smile")
            + f'<g transform="translate(198,112) rotate(8)"><polygon points="-18,-26 18,-26 11,22 -11,22" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.4" stroke-linejoin="round"/><polygon points="-13,-6 13,-6 9,19 -9,19" fill="{ORANGE_YR68}"/></g>'
        ),

        # 24. Dos regalos + gran flecha YR68 a la derecha
        "24_regalo_generalisimo": (
            gift_doodle(92, 118, s=0.72, stroke=BLACK, ribbon=ORANGE_YR68)
            + gift_doodle(188, 118, s=0.72, stroke=BLACK, ribbon=ORANGE_YR68)
            + f'<path d="M 74 62 H 206 M 206 62 L 186 46 M 206 62 L 186 78" fill="none" stroke="{ORANGE_YR68}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
        ),

        # 25. Bomba redonda minimalista con mecha encendida YR68 y «4s»
        "25_bomba_contrarreloj": (
            f'<circle cx="136" cy="110" r="40" fill="{BLACK}"/>'
            + f'<path d="M 162 76 Q 182 52 198 62" fill="none" stroke="{BLACK}" stroke-width="3.6" stroke-linecap="round"/>'
            + f'<path d="M 202 48 L 206 58 L 216 62 L 206 66 L 202 76 L 198 66 L 188 62 L 198 58 Z" fill="{ORANGE_YR68}"/>'
            + f'<text x="136" y="120" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="26" fill="{WHITE}">4s</text>'
        ),

        # 26. Flork con gorrito festivo naranja YR68
        "26_regalo_festivo": (
            flork(134, 146, scale=0.84, arms="up", mouth="smile")
            + f'<path d="M 122 98 L 152 48 L 176 98 Z" fill="{ORANGE_YR68}" stroke="{BLACK}" stroke-width="3.4" stroke-linejoin="round"/>'
            + f'<circle cx="152" cy="44" r="6" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>'
        ),

        # 27. Silla giratoria de oficina minimalista (homenaje directo a Imagen ref 2)
        "27_sevilla_roma": (
            f'<path d="M 172 114 L 198 48 H 216 L 190 116 Z" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.4" stroke-linejoin="round"/>'
            + f'<path d="M 122 118 H 192" stroke="{BLACK}" stroke-width="4" stroke-linecap="round"/>'
            + f'<path d="M 158 118 V 148 M 132 158 Q 158 144 184 158 M 158 148 V 160" fill="none" stroke="{BLACK}" stroke-width="3.2" stroke-linecap="round"/>'
            + gift_doodle(154, 92, s=0.72, stroke=ORANGE_YR68, ribbon=BLACK, tilt=-6)
            + f'<path d="M 66 96 H 106 M 94 84 L 108 96 L 94 108" fill="none" stroke="{ORANGE_YR68}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
        ),

        # 28. Flork con venda naranja en los ojos tanteando el aire
        "28_regalo_cegato": (
            flork(106, 144, scale=0.85, arms="forward")
            + f'<path d="M 96 113 L 166 111" stroke="{ORANGE_YR68}" stroke-width="10" stroke-linecap="round"/>'
            + gift_doodle(208, 130, s=0.75, stroke=BLACK, ribbon=BLUE_FB2)
        ),

        # 29. Pokéball super minimalista trazada a mano
        "29_regalo_pokemon": (
            f'<circle cx="140" cy="100" r="44" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.6"/>'
            + f'<path d="M 96 100 A 44 44 0 0 1 184 100 Z" fill="{ORANGE_YR68}" stroke="{BLACK}" stroke-width="3.6"/>'
            + f'<circle cx="140" cy="100" r="11" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.6"/>'
        ),

        # 30. Etiqueta minimalista de precio colgada de un regalo
        "30_regalo_wallapop": (
            gift_doodle(114, 110, s=0.95, stroke=BLACK, ribbon=ORANGE_YR68)
            + f'<path d="M 138 92 L 168 74 L 210 102 L 188 134 L 146 106 Z" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.4" stroke-linejoin="round"/>'
            + f'<circle cx="164" cy="92" r="3.5" fill="{ORANGE_YR68}"/>'
        ),

        # 31. Flork pequeñito y Flork alto cambiando caja
        "31_regalo_generacional": (
            flork(82, 152, scale=0.52, arms="forward")
            + flork(202, 142, scale=0.92, flip=True, arms="hips")
            + gift_doodle(138, 122, s=0.62, stroke=ORANGE_YR68, ribbon=BLACK)
        ),

        # 32. Frasco minimalista con etiqueta X junto a regalo
        "32_regalo_envenenado": (
            f'<path d="M 128 54 H 152 V 74 L 172 128 C 174 144, 106 144, 108 128 L 128 74 Z" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.6" stroke-linejoin="round"/>'
            + f'<path d="M 130 106 L 150 126 M 150 106 L 130 126" stroke="{ORANGE_YR68}" stroke-width="4" stroke-linecap="round"/>'
        ),

        # 33. Espejo vertical azul FB2 rebotando una flecha naranja YR68
        "33_regalo_espejismo": (
            f'<rect x="144" y="44" width="14" height="108" rx="7" fill="{BLUE_FB2}" stroke="{BLACK}" stroke-width="3.2"/>'
            + f'<path d="M 68 74 L 136 96 L 68 122 M 68 122 L 84 126 M 68 122 L 78 108" fill="none" stroke="{ORANGE_YR68}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        ),

        # 34. Caja abierta con explosión minimalista de líneas
        "34_explosion_final": (
            f'<path d="M 108 112 L 112 154 H 168 L 172 112 M 108 112 L 86 92 M 172 112 L 194 92" fill="none" stroke="{BLACK}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
            + f'<path d="M 140 94 V 38 M 114 96 L 88 52 M 166 96 L 192 52" stroke="{ORANGE_YR68}" stroke-width="4" stroke-linecap="round"/>'
        ),

        # 35. Mesa minimalista con un regalo escondido debajo
        "35_regalo_perdido": (
            f'<path d="M 56 86 H 224 M 76 86 V 156 M 204 86 V 156" fill="none" stroke="{BLACK}" stroke-width="3.8" stroke-linecap="round"/>'
            + gift_doodle(140, 132, s=0.8, stroke=BLUE_FB2, ribbon=BLACK)
        ),

        # 36. Lupa minimalista azul inspeccionando un regalo
        "36_regalo_sherlock": (
            gift_doodle(122, 110, s=0.9, stroke=BLACK, ribbon=ORANGE_YR68)
            + f'<circle cx="164" cy="88" r="28" fill="{WHITE}" fill-opacity="0.7" stroke="{BLUE_FB2}" stroke-width="4"/>'
            + f'<line x1="184" y1="108" x2="210" y2="134" stroke="{BLACK}" stroke-width="5" stroke-linecap="round"/>'
        ),

        # 37. Flork corriendo a toda prisa entregando un paquete con líneas de velocidad
        "37_amazon_prime": (
            flork(124, 144, scale=0.82, arms="forward")
            + gift_doodle(204, 126, s=0.78, stroke=ORANGE_YR68, ribbon=BLACK, tilt=8)
            + f'<path d="M 42 106 H 72 M 34 124 H 66" stroke="{ORANGE_YR68}" stroke-width="3.4" stroke-linecap="round"/>'
        ),

        # 38. Flork con corbata naranja reclamando un regalo
        "38_regalo_hacienda": (
            flork(136, 144, scale=0.88, arms="hips", brow="angry")
            + f'<polygon points="154,126 162,154 154,164 146,154" fill="{ORANGE_YR68}"/>'
        ),

        # 39. Flork llorando dos chorros azules FB2 con brazos arriba
        "39_drama_queen": flork(136, 146, scale=0.88, arms="up", brow="sad", mouth="o", accent=BLUE_FB2),

        # 40. Balanza minimalista inclinada por un regalo pesado
        "40_regalo_bascula": (
            f'<path d="M 140 58 V 156 M 112 156 H 168 M 74 78 L 206 110" fill="none" stroke="{BLACK}" stroke-width="3.6" stroke-linecap="round"/>'
            + gift_doodle(74, 58, s=0.55, stroke=BLACK, ribbon=BLUE_FB2)
            + gift_doodle(206, 132, s=0.85, stroke=BLACK, fill=ORANGE_YR68, ribbon=WHITE)
        ),

        # 41. Corazón minimalista YR68 sobre tarjeta inclinada
        "41_regalo_tinder": (
            f'<rect x="102" y="38" width="76" height="114" rx="10" transform="rotate(8 140 95)" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.4"/>'
            + f'<path d="M 140 112 C 114 92, 120 68, 140 82 C 160 68, 166 92, 140 112 Z" fill="{ORANGE_YR68}"/>'
        ),

        # 42. Dos flechas circulares de Karma en azul FB2
        "42_regalo_karma": (
            f'<path d="M 96 86 A 46 46 0 0 1 182 80 M 182 80 L 184 64 M 182 80 L 166 78" fill="none" stroke="{BLUE_FB2}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            + f'<path d="M 184 110 A 46 46 0 0 1 98 116 M 98 116 L 96 132 M 98 116 L 114 118" fill="none" stroke="{ORANGE_YR68}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        ),

        # 43. Flork con gafas negras cuadradas de guardaespaldas
        "43_guardaespaldas": (
            flork(136, 144, scale=0.9, arms="hips")
            + f'<rect x="136" y="106" width="20" height="11" rx="2" fill="{BLACK}"/><rect x="160" y="105" width="20" height="11" rx="2" fill="{BLACK}"/><line x1="130" y1="110" x2="184" y2="109" stroke="{BLACK}" stroke-width="3"/>'
        ),

        # 44. Flork recibiendo una flor naranja minimalista
        "44_subasta_peloteo": (
            flork(114, 144, scale=0.85, arms="hips", mouth="smile")
            + f'<line x1="196" y1="96" x2="186" y2="148" stroke="{BLACK}" stroke-width="3.2" stroke-linecap="round"/>'
            + f'<circle cx="196" cy="88" r="14" fill="{ORANGE_YR68}"/>'
            + f'<circle cx="196" cy="88" r="5" fill="{WHITE}"/>'
        ),

        # 45. Tijeras minimalistas enfrentadas a un regalo
        "45_piedra_papel_robo": (
            f'<circle cx="88" cy="82" r="13" fill="none" stroke="{BLACK}" stroke-width="3.6"/>'
            + f'<circle cx="88" cy="118" r="13" fill="none" stroke="{BLACK}" stroke-width="3.6"/>'
            + f'<path d="M 100 88 L 156 114 M 100 112 L 156 86" stroke="{BLACK}" stroke-width="3.8" stroke-linecap="round"/>'
            + gift_doodle(202, 100, s=0.85, stroke=ORANGE_YR68, ribbon=BLACK)
        ),

        # 46. Homenaje directo a Imagen ref 2: muñeco estirado tumbado plácidamente en la silla
        "46_regalo_siesta": (
            f'<path d="M 184 106 L 214 44 H 232 L 204 108 Z" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.2" stroke-linejoin="round"/>'
            + f'<path d="M 142 112 H 206 M 176 112 V 146 M 148 156 Q 176 142 204 156" fill="none" stroke="{BLACK}" stroke-width="3.2" stroke-linecap="round"/>'
            + f'<circle cx="182" cy="80" r="13" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.2"/>'
            + f'<circle cx="179" cy="78" r="1.6" fill="{BLACK}"/><circle cx="186" cy="79" r="1.6" fill="{BLACK}"/>'
            + f'<path d="M 178 83 Q 182 87 186 83" fill="none" stroke="{BLACK}" stroke-width="2.2" stroke-linecap="round"/>'
            + f'<path d="M 168 88 C 126 100, 84 128, 48 148 C 44 152, 54 156, 66 152 C 106 134, 144 112, 184 104" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.4" stroke-linecap="round"/>'
        ),

        # 47. Arco y flecha con ventosa naranja YR68
        "47_robin_hood": (
            f'<path d="M 102 44 C 142 74, 142 126, 102 156" fill="none" stroke="{BLACK}" stroke-width="3.6" stroke-linecap="round"/>'
            + f'<line x1="102" y1="44" x2="102" y2="156" stroke="{BLACK}" stroke-width="2"/>'
            + f'<line x1="86" y1="100" x2="196" y2="100" stroke="{ORANGE_YR68}" stroke-width="4" stroke-linecap="round"/>'
            + f'<path d="M 204 88 V 112" stroke="{BLUE_FB2}" stroke-width="5" stroke-linecap="round"/>'
        ),

        # 48. Flork encerrado en una caja de líneas discontinuas
        "48_regalo_mimo": (
            f'<rect x="78" y="34" width="124" height="128" rx="6" fill="none" stroke="{BLUE_FB2}" stroke-width="3" stroke-dasharray="8 7"/>'
            + flork(134, 146, scale=0.78, arms="up")
        ),

        # 49. Tres cartas flotando con un ojo minimalista arriba
        "49_ver_el_futuro": (
            f'<path d="M 108 54 Q 140 32 172 54 Q 140 76 108 54 Z" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.2"/>'
            + f'<circle cx="140" cy="54" r="7" fill="{BLUE_FB2}"/>'
            + f'<rect x="78" y="96" width="32" height="48" rx="4" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>'
            + f'<rect x="124" y="96" width="32" height="48" rx="4" fill="{BLUE_FB2}" stroke="{BLACK}" stroke-width="3"/>'
            + f'<rect x="170" y="96" width="32" height="48" rx="4" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>'
        ),

        # 50. Flork de espaldas ocultando un regalo naranja y otro azul a cada lado
        "50_regalo_kamikaze": (
            gift_doodle(72, 122, s=0.68, stroke=ORANGE_YR68, ribbon=BLACK, tilt=-10)
            + gift_doodle(208, 122, s=0.68, stroke=BLUE_FB2, ribbon=BLACK, tilt=10)
            + flork(134, 146, scale=0.82, arms="hips")
        ),

        # 51. Dos olas azules FB2 y una tabla flotando con un regalo encima
        "51_panico_titanic": (
            f'<path d="M 42 142 Q 74 126 106 142 T 170 142 T 238 142" fill="none" stroke="{BLUE_FB2}" stroke-width="4" stroke-linecap="round"/>'
            + f'<line x1="82" y1="126" x2="198" y2="120" stroke="{BLACK}" stroke-width="6" stroke-linecap="round"/>'
            + gift_doodle(140, 94, s=0.82, stroke=BLACK, ribbon=ORANGE_YR68, tilt=-4)
        ),

        # 52. Flork completamente rígido sobre pedestal de estatua
        "52_regalo_estatua": (
            flork(136, 134, scale=0.76, arms="none")
            + f'<rect x="86" y="136" width="108" height="20" rx="3" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.4"/>'
        ),

        # 53. Flork con corona naranja señalando con el brazo
        "53_regalo_impostor": (
            flork(118, 146, scale=0.84, arms="forward")
            + f'<path d="M 118 96 L 122 76 L 134 86 L 144 72 L 154 86 L 166 76 L 168 96 Z" fill="{ORANGE_YR68}" stroke="{BLACK}" stroke-width="3" stroke-linejoin="round"/>'
        ),

        # 54. Carta en blanco: espacio limpio con sutiles marcas de esquina para dibujar a mano
        "54_carta_en_blanco": (
            f'<path d="M 28 42 V 24 H 46 M 234 24 H 252 V 42 M 28 148 V 166 H 46 M 234 166 H 252 V 148" fill="none" stroke="#CBD5E1" stroke-width="2.2" stroke-linecap="round"/>'
        ),
    }

    return wrap_minimal_svg(scenes[cid], comment=card["title"])


# ==============================================================================
# DORSO MINIMALISTA ÚNICO PARA TODAS LAS CARTAS (`ilustraciones/dorso_carta.svg`)
# Fondo blanco limpio + Flork con regalo naranja YR68 y lazo azul FB2
# ==============================================================================
DORSO_SVG = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 220">
  <!-- Ilustración minimalista de la contracarta (3 colores sobre blanco) -->
  <circle cx="110" cy="110" r="88" fill="none" stroke="{BLACK}" stroke-width="2.5" stroke-dasharray="6 6"/>
  {flork(96, 154, scale=0.88, arms="up")}
  {gift_doodle(154, 128, s=0.88, stroke=BLACK, fill=ORANGE_YR68, ribbon=BLUE_FB2, tilt=10)}
</svg>
"""


def main():
    for old_svg in list(ILUS_DIR.glob("*.svg")) + list(ICON_DIR.glob("*.svg")):
        old_svg.unlink(missing_ok=True)

    for name, svg in ICONS_SVG.items():
        (ICON_DIR / f"{name}.svg").write_text(svg.strip() + "\n", encoding="utf-8")

    for card in CARDS:
        svg_code = build_minimal_scene(card)
        (ROOT / card["artwork"]).write_text(svg_code, encoding="utf-8")

    (ILUS_DIR / "dorso_carta.svg").write_text(DORSO_SVG.strip() + "\n", encoding="utf-8")

    payload = {
        "game": {
            "title": "EL AMIGO INSERVIBLE",
            "tagline": "Edición minimalista a 3 tintas (YR68 · FB2 · Negro)",
            "version": "2.0",
            "palette": {
                "orange_yr68": ORANGE_YR68,
                "blue_fb2": BLUE_FB2,
                "classic_black": BLACK,
                "background": WHITE,
            },
            "poop_threshold_players": 8,
            "format": {
                "page": "A4 (210 x 297 mm)",
                "card_size_mm": [63, 88],
                "cards_per_page": 9,
                "grid": [3, 3],
            },
            "back": {
                "title_top": "REGALO",
                "title_bottom": "INSERVIBLE",
                "border_color": BLACK,
            },
        },
        "categories": CATEGORIES,
        "cards": CARDS,
    }

    json_str = json.dumps(payload, ensure_ascii=False, indent=2)
    (DATOS_DIR / "cartas.json").write_text(json_str + "\n", encoding="utf-8")
    (DATOS_DIR / "cartas.js").write_text(
        "// Base de datos editable de cartas — El Amigo Inservible (3 colores minimalista)\n"
        "window.AMIGO_INSERVIBLE_DATA = " + json_str + ";\n",
        encoding="utf-8",
    )

    poop_cards = sum(c["copies"] for c in CARDS if c.get("poop_plus"))
    print(f"OK: {len(CARDS)} diseños únicos ({total_copies} cartas totales en 8 pliegos A4)")
    print(f"OK: {poop_cards} cartas con icono Caca en esquina para +8 jugadores")
    print(f"OK: 4 Cartas en Blanco incluidas para personalizar a mano")


if __name__ == "__main__":
    main()
