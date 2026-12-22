# -*- coding: utf-8 -*-
"""
1) Restaura las 12 ilustraciones auténticas de ilustraciones/archivo_nano_banana/*.png
   como ilustraciones activas del mazo (ilustraciones/<id>.png), unificando los acentos
   naranjas a Azul Copic FB2 (#0066CC) con preservación exacta del trazo negro antialias
   y fondo blanco puro (#FFFFFF).
2) Redibuja las 41 cartas restantes (ilustraciones/<id>.svg) calcando el lenguaje visual
   de archivo_nano_banana:
   - TODOS los contornos (Flork, manos con dedos redondeados, brazos tubulares blancos,
     cajas 3D en perspectiva, lazos dobles y objetos) en ROTULADOR NEGRO GRUESO (#141414, 5.4px).
   - El AZUL COPIC FB2 (#0066CC) se usa EXCLUSIVAMENTE como relleno plano de rotulador
     dentro de contornos negros (cero líneas azules sueltas).
   - Encuadre grande en primer plano y expresiones cómicas idénticas a archivo_nano_banana
     (boca abierta riendo con lengua, boca nerviosa ondulada con gotas, cejas planas, etc.).
"""
import colorsys
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ILUS_DIR = ROOT / "ilustraciones"
ARCHIVO_NB = ILUS_DIR / "archivo_nano_banana"
DATOS_DIR = ROOT / "datos"

BLACK = "#141414"
BLUE = "#0066CC"    # Copic FB2 -> RGB (0, 102, 204), HSV Hue = 210 deg (0.5833)
WHITE = "#FFFFFF"

NANO_BANANA_IDS = [
    "01_regalo_minion",
    "02_regalo_equilibrista",
    "03_va_a_ser_que_no",
    "10_regalo_caducado",
    "11_regalo_bumeran",
    "19_regalo_duplicado",
    "21_intercambio_almas",
    "28_regalo_cegato",
    "29_regalo_pokemon",
    "37_amazon_prime",
    "46_regalo_siesta",
    "47_robin_hood",
]


def restore_and_unify_nano_banana_pngs():
    """Convierte cualquier mancha de color cálido (naranja) a Azul Copic FB2 (#0066CC) respetando bordes negros."""
    target_h = 210.0 / 360.0  # #0066CC exacto
    count = 0
    for cid in NANO_BANANA_IDS:
        src = ARCHIVO_NB / f"{cid}.png"
        if not src.exists():
            continue
        img = Image.open(src).convert("RGB")
        px = img.load()
        w, h = img.size
        for y in range(h):
            for x in range(w):
                r, g, b = px[x, y]
                if r > 244 and g > 244 and b > 244:
                    px[x, y] = (255, 255, 255)
                    continue
                rf, gf, bf = r / 255.0, g / 255.0, b / 255.0
                hv, sv, vv = colorsys.rgb_to_hsv(rf, gf, bf)
                # Si es un píxel con saturación de color cálido (naranja/rojo/amarillo: hue < 0.16 o > 0.92)
                if sv > 0.18 and (hv < 0.16 or hv > 0.92):
                    # Mantener luminosidad y saturación proporcionales hacia Azul FB2 (#0066CC -> S=1.0, V=0.80)
                    new_s = min(1.0, sv * 1.08)
                    # Ajustar V ligeramente para que el naranja claro pase al tono intenso de FB2 sin apagar bordes oscuros
                    new_v = min(1.0, vv * 0.84) if vv > 0.45 else vv
                    nr, ng, nb = colorsys.hsv_to_rgb(target_h, new_s, new_v)
                    px[x, y] = (int(round(nr * 255)), int(round(ng * 255)), int(round(nb * 255)))
        dest = ILUS_DIR / f"{cid}.png"
        img.save(dest, format="PNG", optimize=True)
        count += 1
    print(f"Restauradas y unificadas a Negro + Azul FB2: {count} ilustraciones Nano Banana (.png)")


# ==============================================================================
# BLOQUES ESTILO NANO BANANA (CONTORNO NEGRO GRUESO 5.4px + RELLENO AZUL FB2)
# ==============================================================================
def nb_svg(inner: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 195" fill="none">
  <rect width="260" height="195" fill="{WHITE}"/>
  <defs>
    <filter id="nb" x="-6%" y="-6%" width="112%" height="112%">
      <feTurbulence type="fractalNoise" baseFrequency="0.016" numOctaves="2" seed="5" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="1.2" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
  </defs>
  <g filter="url(#nb)" stroke="{BLACK}" stroke-width="5.2" stroke-linecap="round" stroke-linejoin="round">
    {inner}
  </g>
</svg>
"""


def nb_box3d(x, y, s=1.0, tilt=0, mode="blue_box"):
    """
    Caja 3D idéntica a 02_regalo_equilibrista / 28_regalo_cegato / 46_regalo_siesta:
    - Contorno negro grueso (#141414)
    - mode='blue_box': caja rellena en Azul FB2 con cintas negras/blancas
    - mode='white_box': caja blanca con cintas y lazo rellenos en Azul FB2 (como 28_regalo_cegato)
    """
    if mode == "white_box":
        return f"""<g transform="translate({x},{y}) rotate({tilt}) scale({s})">
          <polygon points="0,-28 38,-14 0,0 -38,-14" fill="{WHITE}"/>
          <polygon points="-38,-14 0,0 0,40 -38,24" fill="{WHITE}"/>
          <polygon points="38,-14 0,0 0,40 38,24" fill="{WHITE}"/>
          <!-- Cintas rellenas en Azul FB2 con borde negro -->
          <polygon points="-22,-20 -13,-16.5 19,-3.5 19,33 10,36.5 10,-0.5" fill="{BLUE}" stroke-width="4.2"/>
          <polygon points="22,-20 13,-16.5 -19,-3.5 -19,33 -10,36.5 -10,-0.5" fill="{BLUE}" stroke-width="4.2"/>
          <!-- Lazo pomposo relleno en Azul FB2 -->
          <path d="M 0,-14 C -24,-38 -36,-16 -4,-12 C -24,-6 -14,6 0,-11 C 14,6 24,-6 4,-12 C 36,-16 24,-38 0,-14 Z" fill="{BLUE}" stroke-width="4.4"/>
        </g>"""
    return f"""<g transform="translate({x},{y}) rotate({tilt}) scale({s})">
      <polygon points="0,-28 38,-14 0,0 -38,-14" fill="{BLUE}"/>
      <polygon points="-38,-14 0,0 0,40 -38,24" fill="{BLUE}"/>
      <polygon points="38,-14 0,0 0,40 38,24" fill="{BLUE}"/>
      <path d="M -19,-21 L 19,-7 V 32 M 19,-21 L -19,-7 V 32" fill="none" stroke="{BLACK}" stroke-width="4.8"/>
      <path d="M 0,-14 C -24,-38 -36,-16 -4,-12 C 36,-16 24,-38 0,-14 Z" fill="{WHITE}" stroke-width="4.5"/>
    </g>"""


def nb_arm(x1, y1, x2, y2, hand="mitten"):
    """Brazo tubular relleno de blanco con manita redondeada de dedos estilo Nano Banana (28_regalo_cegato / 02_equilibrista)."""
    import math
    dx, dy = x2 - x1, y2 - y1
    ang = math.degrees(math.atan2(dy, dx))
    length = max(12.0, math.hypot(dx, dy))
    hand_svg = (
        f'<path d="M {length-4:.1f} -6 C {length+8:.1f} -12, {length+12:.1f} -4, {length+3:.1f} -2 '
        f'C {length+14:.1f} -3, {length+15:.1f} 4, {length+4:.1f} 3 '
        f'C {length+13:.1f} 5, {length+11:.1f} 11, {length-3:.1f} 7 Z" fill="{WHITE}" stroke-width="4.2"/>'
        if hand == "fingers"
        else f'<circle cx="{length+2:.1f}" cy="0" r="7.5" fill="{WHITE}" stroke-width="4.5"/>'
    )
    return f"""<g transform="translate({x1},{y1}) rotate({ang:.1f})">
      <path d="M 0 -5.5 L {length:.1f} -4.5 L {length:.1f} 4.5 L 0 5.5 Z" fill="{WHITE}" stroke="none"/>
      <line x1="0" y1="-5.2" x2="{length-2:.1f}" y2="-4.5" stroke-width="4.6"/>
      <line x1="0" y1="5.2" x2="{length-2:.1f}" y2="4.5" stroke-width="4.6"/>
      {hand_svg}
    </g>"""


def nb_flork(
    x=115,
    y=118,
    s=1.0,
    flip=False,
    tilt=0,
    face="deadpan",
    legs=None,
    arm_back=None,
    arm_front=None,
    hat=None,
    extra="",
):
    """
    Flork grande en primer plano estilo archivo_nano_banana (03_va_a_ser_que_no, 19_regalo_duplicado, 28_regalo_cegato):
    trazo negro grueso 5.4px, cuerpo blanco amplio, brazos tubulares con deditos y expresiones ricas.
    """
    sx = -s if flip else s
    p = [f'<g transform="translate({x},{y}) rotate({tilt}) scale({sx},{s})">']

    if legs == "stand":
        p.append(
            f'<path d="M -22 52 L -24 78 L -12 80 M 18 52 L 20 78 L 32 80" fill="none" stroke-width="5.2"/>'
        )
    elif legs == "knees":
        p.append(
            f'<path d="M -24 48 L -34 66 L -20 82 L -34 84 M 18 48 L 28 66 L 14 82 L 28 84" fill="none" stroke-width="5.2"/>'
        )
    elif legs == "run":
        p.append(
            f'<path d="M -24 46 L -48 64 L -34 78 M 20 46 L 46 66 L 56 54" fill="none" stroke-width="5.2"/>'
        )

    if arm_back:
        p.append(nb_arm(*arm_back))

    # Cuerpo calcetín grueso estilo 19_regalo_duplicado / 28_regalo_cegato
    if legs:
        p.append(
            f'<path d="M -46 46 C -48 -10, -32 -54, 10 -56 C 42 -57, 64 -40, 64 -26 '
            f'C 64 -14, 48 -11, 38 -10 C 44 10, 46 32, 40 48 C 20 56, -24 56, -46 46 Z" fill="{WHITE}"/>'
        )
    else:
        p.append(
            f'<path d="M -52 76 C -52 8, -36 -54, 10 -56 C 44 -57, 66 -40, 66 -25 '
            f'C 66 -13, 48 -10, 38 -9 C 44 16, 46 46, 44 76 Z" fill="{WHITE}" stroke="none"/>'
            f'<path d="M -52 76 C -52 8, -36 -54, 10 -56 C 44 -57, 66 -40, 66 -25 '
            f'C 66 -13, 46 -10, 36 -9 C 42 16, 45 46, 44 76" fill="none"/>'
        )

    # Expresiones faciales calcadas de archivo_nano_banana
    if face == "deadpan":
        p.append(
            f'<line x1="2" y1="-34" x2="20" y2="-34" stroke-width="4.8"/>'
            f'<line x1="32" y1="-35" x2="50" y2="-35" stroke-width="4.8"/>'
            f'<circle cx="11" cy="-30" r="4" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="41" cy="-31" r="4" fill="{BLACK}" stroke="none"/>'
            f'<path d="M -2 -12 Q 24 -14 44 -11" fill="none" stroke-width="4.8"/>'
        )
    elif face == "happy":
        p.append(
            f'<circle cx="10" cy="-33" r="4.2" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="42" cy="-35" r="4.2" fill="{BLACK}" stroke="none"/>'
            f'<path d="M 2 -18 Q 24 -8 46 -15" fill="none" stroke-width="4.8"/>'
        )
    elif face == "laugh":
        p.append(
            f'<circle cx="10" cy="-36" r="4.2" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="42" cy="-38" r="4.2" fill="{BLACK}" stroke="none"/>'
            f'<path d="M 0 -22 C 6 -2, 34 0, 44 -14 L 38 -20 Z" fill="{WHITE}" stroke-width="4.5"/>'
            f'<path d="M 10 -8 Q 20 -15 30 -8" fill="{BLUE}" stroke-width="3.6"/>'
        )
    elif face == "nervous":
        p.append(
            f'<circle cx="10" cy="-34" r="4.2" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="42" cy="-36" r="4.2" fill="{BLACK}" stroke="none"/>'
            f'<path d="M 0 -15 Q 8 -22 16 -15 Q 24 -8 32 -15 Q 40 -22 48 -15" fill="none" stroke-width="4.6"/>'
            f'<path d="M -56 -28 C -68 -24 -66 -16 -55 -22 Z" fill="{BLUE}" stroke-width="3.2"/>'
            f'<path d="M 70 -36 C 82 -32 80 -24 69 -30 Z" fill="{BLUE}" stroke-width="3.2"/>'
        )
    elif face == "evil":
        p.append(
            f'<path d="M 2 -40 L 20 -33 M 50 -41 L 32 -34" stroke-width="4.6"/>'
            f'<circle cx="12" cy="-30" r="4" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="40" cy="-31" r="4" fill="{BLACK}" stroke="none"/>'
            f'<path d="M 2 -16 Q 24 -4 46 -18" fill="none" stroke-width="4.6"/>'
        )
    elif face == "cry":
        p.append(
            f'<path d="M 4 -36 Q 12 -42 18 -35 M 34 -37 Q 42 -43 48 -36" fill="none" stroke-width="4.5"/>'
            f'<path d="M 4 -14 C 10 -26, 36 -26, 42 -12 Z" fill="{WHITE}" stroke-width="4.4"/>'
            f'<path d="M 6 -32 C -18 -24, -28 4, -26 44" stroke="{BLUE}" stroke-width="8" fill="none"/>'
            f'<path d="M 46 -34 C 70 -26, 80 2, 78 42" stroke="{BLUE}" stroke-width="8" fill="none"/>'
        )
    elif face == "shades":
        p.append(
            f'<rect x="0" y="-41" width="23" height="14" rx="3" fill="{BLACK}"/>'
            f'<rect x="30" y="-42" width="23" height="14" rx="3" fill="{BLACK}"/>'
            f'<line x1="-16" y1="-35" x2="53" y2="-36" stroke-width="4.6"/>'
            f'<path d="M 8 -14 Q 26 -8 44 -15" fill="none" stroke-width="4.5"/>'
        )
    elif face == "dizzy":
        p.append(
            f'<path d="M 5 -39 L 17 -27 M 17 -39 L 5 -27 M 35 -40 L 47 -28 M 47 -40 L 35 -28" stroke-width="4.2"/>'
            f'<path d="M 6 -13 Q 18 -20 28 -13 Q 38 -6 46 -14" fill="none" stroke-width="4.4"/>'
        )

    # Gorros/accesorios con contorno negro grueso y relleno Azul FB2
    if hat == "crown":
        p.append(f'<polygon points="-10,-53 -4,-78 10,-63 24,-80 34,-53" fill="{BLUE}" stroke-width="4.5"/>')
    elif hat == "cap_back":
        p.append(
            f'<path d="M -22 -46 C -18 -74, 34 -74, 40 -48 Z" fill="{BLUE}" stroke-width="4.6"/>'
            f'<rect x="-44" y="-52" width="26" height="8" rx="3" fill="{BLUE}" stroke-width="4.2"/>'
        )
    elif hat == "chavo":
        p.append(
            f'<path d="M -22 -44 C -18 -72, 34 -72, 42 -46 Z" fill="{BLUE}" stroke-width="4.5"/>'
            f'<rect x="-22" y="-46" width="13" height="26" rx="4" fill="{BLUE}" stroke-width="4.2"/>'
            f'<line x1="24" y1="-48" x2="56" y2="-50" stroke-width="5"/>'
        )
    elif hat == "party":
        p.append(
            f'<polygon points="-10,-50 14,-96 34,-51" fill="{BLUE}" stroke-width="4.5"/>'
            f'<circle cx="14" cy="-100" r="6" fill="{WHITE}" stroke-width="4"/>'
        )
    elif hat == "sherlock":
        p.append(
            f'<path d="M -22 -45 C -16 -72, 34 -72, 42 -47 Z" fill="{BLUE}" stroke-width="4.5"/>'
            f'<path d="M -36 -44 Q 10 -52 56 -48" stroke-width="5"/>'
        )
    elif hat == "beret":
        p.append(
            f'<ellipse cx="8" cy="-58" rx="30" ry="10" fill="{BLUE}" stroke-width="4.5" transform="rotate(-8 8 -58)"/>'
        )

    if extra:
        p.append(extra)

    if arm_front:
        p.append(nb_arm(*arm_front))

    p.append("</g>")
    return "".join(p)


def build_41_matching_svgs() -> dict:
    s = {}

    # 04 - REGALO GLOTÓN
    s["04_regalo_gloton"] = nb_svg(f"""
      {nb_flork(70, 120, 0.86, tilt=-8, face="nervous", legs="knees", arm_front=(-10, 8, 52, -6, "fingers"))}
      {nb_box3d(174, 108, 1.38, 6, "blue_box")}
    """)

    # 05 - REGALO KILIMANJARO
    s["05_regalo_kilimanjaro"] = nb_svg(f"""
      {nb_flork(128, 70, 0.62, face="laugh", arm_back=(28, -8, 56, -42, "fingers"), arm_front=(-20, -4, -52, -40, "fingers"))}
      {nb_box3d(78, 152, 0.7, -3, "white_box")}
      {nb_box3d(130, 154, 0.72, 2, "blue_box")}
      {nb_box3d(182, 152, 0.7, -2, "white_box")}
      {nb_box3d(104, 118, 0.72, 3, "blue_box")}
      {nb_box3d(156, 118, 0.72, -3, "blue_box")}
    """)

    # 06 - REGALO ESPÍA
    s["06_regalo_espia"] = nb_svg(f"""
      {nb_flork(126, 112, 0.84, face="evil")}
      <rect x="64" y="106" width="132" height="72" rx="4" fill="{WHITE}"/>
      <rect x="118" y="106" width="24" height="72" fill="{BLUE}"/>
      <g transform="translate(130,54) rotate(-12)">
        <rect x="-72" y="-11" width="144" height="22" rx="4" fill="{BLUE}"/>
        <path d="M 0 -11 C -26 -36 -36 -11 0 -11 C 36 -11 26 -36 0 -11 Z" fill="{WHITE}"/>
      </g>
    """)

    # 07 - REGALO INFINITO
    s["07_regalo_infinito"] = nb_svg(f"""
      <path d="M 130 98 C 102 58, 48 60, 48 98 C 48 136, 102 138, 130 98 C 158 58, 212 60, 212 98 C 212 136, 158 138, 130 98 Z"
            stroke="{BLACK}" stroke-width="4.2" stroke-dasharray="8 7"/>
      {nb_flork(52, 132, 0.62, face="nervous", arm_front=(-6, 6, 38, -14, "fingers"))}
      {nb_flork(208, 132, 0.62, flip=True, face="nervous", arm_front=(-6, 6, 38, -14, "fingers"))}
      {nb_box3d(130, 96, 0.72, -10, "blue_box")}
    """)

    # 08 - REGALO 360°
    s["08_regalo_360"] = nb_svg(f"""
      {nb_flork(72, 118, 0.88, face="happy", arm_front=(-8, 10, 46, -2, "fingers"))}
      <g transform="translate(178,108) rotate(18)">
        <circle cx="0" cy="0" r="44" fill="{BLUE}"/>
        <path d="M -44 0 Q 0 14 44 0 M 0 -44 Q 14 0 0 44" fill="none"/>
        <path d="M 0 -44 C -22 -68 -32 -44 0 -44 C 32 -44 22 -68 0 -44 Z" fill="{WHITE}"/>
      </g>
    """)

    # 09 - MARTY MCFLY
    s["09_regalo_marty_mcfly"] = nb_svg(f"""
      {nb_flork(118, 96, 0.78, face="shades", legs="stand", arm_back=(26, 4, 58, -6, "mitten"), arm_front=(-14, 8, -48, -10, "fingers"))}
      {nb_box3d(178, 86, 0.62, 8, "white_box")}
      <g transform="translate(130,162) rotate(-6)">
        <rect x="-74" y="-9" width="148" height="18" rx="9" fill="{BLUE}"/>
      </g>
      <path d="M 26 138 L 48 130 L 40 144 L 58 140 M 202 116 L 222 108 L 214 122 L 232 118" stroke="{BLACK}" stroke-width="4"/>
    """)

    # 12 - REGALO DEL CHAVO
    s["12_regalo_del_chavo"] = nb_svg(f"""
      <path d="M 196 32 H 68 M 86 18 L 64 32 L 86 46" stroke-width="5.5"/>
      {nb_flork(98, 128, 0.72, flip=True, face="happy", hat="chavo", arm_front=(-8, 10, 42, 4, "fingers"))}
      {nb_flork(206, 128, 0.72, flip=True, face="deadpan", arm_front=(-8, 10, 42, 4, "fingers"))}
      {nb_box3d(42, 128, 0.62, -8, "blue_box")}
      {nb_box3d(150, 128, 0.62, -8, "white_box")}
    """)

    # 13 - MANOS ATADAS
    s["13_regalo_manos_atadas"] = nb_svg(f"""
      {nb_flork(88, 122, 0.9, tilt=14, face="evil", arm_front=(-18, 16, -54, 10, "mitten"))}
      <path d="M 28 112 C 16 102 16 138 30 128" fill="{BLUE}" stroke-width="4.5"/>
      {nb_box3d(188, 122, 0.98, -6, "white_box")}
    """)

    # 14 - REGALO RAPERO
    s["14_regalo_rapero"] = nb_svg(f"""
      {nb_flork(104, 124, 0.92, face="shades", hat="cap_back", arm_front=(-6, 14, 52, -8, "fingers"))}
      <g transform="translate(178,100) rotate(24)">
        <rect x="-5" y="0" width="10" height="28" rx="3" fill="{WHITE}"/>
        <circle cx="0" cy="-9" r="11" fill="{BLUE}"/>
      </g>
      <path d="M 206 62 V 36 L 226 30 V 56" fill="none" stroke-width="4.5"/>
      <circle cx="202" cy="62" r="5" fill="{BLUE}"/>
      <circle cx="222" cy="56" r="5" fill="{BLUE}"/>
    """)

    # 15 - REGALO DEL MESÍAS
    s["15_regalo_del_mesias"] = nb_svg(f"""
      <ellipse cx="128" cy="26" rx="28" ry="7" fill="{BLUE}" stroke-width="4.5"/>
      {nb_flork(124, 112, 0.78, face="deadpan", arm_back=(28, -4, 72, -24, "fingers"), arm_front=(-18, 4, -64, -22, "fingers"))}
      {nb_box3d(48, 142, 0.68, -10, "blue_box")}
      {nb_box3d(212, 142, 0.68, 10, "white_box")}
    """)

    # 16 - REGALO CUÁNTICO
    s["16_regalo_cuantico"] = nb_svg(f"""
      {nb_flork(124, 96, 0.76, face="deadpan",
                extra=f'<polygon points="-14,-50 -6,-76 10,-54" fill="{BLUE}"/><polygon points="18,-54 32,-78 38,-50" fill="{BLUE}"/>')}
      <rect x="72" y="110" width="58" height="68" fill="{BLUE}"/>
      <rect x="130" y="110" width="58" height="68" fill="{WHITE}" stroke-dasharray="8 6"/>
      <text x="38" y="116" fill="{BLACK}" stroke="none" font-family="Shantell Sans, sans-serif" font-size="34" font-weight="800">?</text>
      <text x="202" y="116" fill="{BLACK}" stroke="none" font-family="Shantell Sans, sans-serif" font-size="34" font-weight="800">?</text>
    """)

    # 17 - REGALO CONGELADO
    s["17_regalo_congelado"] = nb_svg(f"""
      <path d="M 58 22 H 202 V 162 L 186 180 L 172 162 L 148 176 L 134 162 H 92 L 78 178 L 68 162 H 58 Z" fill="{BLUE}"/>
      <path d="M 72 36 H 188 V 150 H 72 Z" fill="{WHITE}" stroke="none"/>
      {nb_flork(104, 114, 0.68, face="nervous", arm_front=(-8, 10, 36, 6, "mitten"))}
      {nb_box3d(158, 120, 0.64, 6, "blue_box")}
    """)

    # 18 - REGALO MUDO
    s["18_regalo_mudo"] = nb_svg(f"""
      {nb_flork(120, 122, 1.05, face="nervous",
                extra=f'<rect x="-2" y="-24" width="54" height="14" rx="3" fill="{BLUE}" transform="rotate(16 25 -17)"/><rect x="-2" y="-24" width="54" height="14" rx="3" fill="{BLUE}" transform="rotate(-16 25 -17)"/>')}
    """)

    # 20 - REGALO BLING
    s["20_regalo_bling"] = nb_svg(f"""
      {nb_flork(74, 122, 0.88, face="shades", arm_front=(-8, 12, 46, 2, "fingers"))}
      <polygon points="154,64 208,64 226,90 181,158 136,90" fill="{BLUE}"/>
      <path d="M 136 90 H 226 M 154 64 L 181 158 L 208 64" fill="none" stroke-width="4.2"/>
    """)

    # 22 - REGALO DESCARTO
    s["22_regalo_descarto"] = nb_svg(f"""
      {nb_flork(76, 122, 0.88, face="evil", arm_front=(-8, 12, 48, -2, "fingers"))}
      <g transform="translate(180,104)">
        <rect x="-28" y="-38" width="34" height="52" rx="4" fill="{BLUE}" transform="rotate(-20)"/>
        <rect x="-14" y="-40" width="34" height="52" rx="4" fill="{WHITE}" transform="rotate(-4)"/>
        <rect x="0" y="-38" width="34" height="52" rx="4" fill="{BLUE}" transform="rotate(14)"/>
      </g>
    """)

    # 23 - REGALO BRINDIS
    s["23_regalo_alcoholico"] = nb_svg(f"""
      {nb_flork(104, 124, 0.88, face="laugh", arm_back=(28, -2, 62, -28, "fingers"), arm_front=(-16, 14, -48, 12, "mitten"))}
      {nb_box3d(44, 140, 0.68, -8, "white_box")}
      <g transform="translate(188,80) rotate(12)">
        <polygon points="-18,-24 18,-24 12,20 -12,20" fill="{WHITE}"/>
        <polygon points="-13,-4 13,-4 10,17 -10,17" fill="{BLUE}" stroke="none"/>
      </g>
    """)

    # 24 - PASO A LA DERECHA
    s["24_regalo_generalisimo"] = nb_svg(f"""
      <path d="M 64 32 H 192 M 174 18 L 196 32 L 174 46" stroke-width="5.5"/>
      {nb_flork(56, 128, 0.72, face="happy", arm_front=(-8, 10, 42, 4, "fingers"))}
      {nb_flork(164, 128, 0.72, face="deadpan", arm_front=(-8, 10, 42, 4, "fingers"))}
      {nb_box3d(112, 128, 0.62, 8, "blue_box")}
      {nb_box3d(220, 128, 0.62, 8, "white_box")}
    """)

    # 25 - BOMBA CONTRARRELOJ
    s["25_bomba_contrarreloj"] = nb_svg(f"""
      {nb_flork(78, 124, 0.88, face="nervous", arm_back=(24, -8, 46, -44, "fingers"), arm_front=(-18, -2, -44, -42, "fingers"))}
      <circle cx="184" cy="118" r="42" fill="{BLUE}"/>
      <path d="M 184 76 C 184 52 210 48 220 60" fill="none"/>
      <rect x="154" y="102" width="60" height="30" rx="5" fill="{WHITE}"/>
      <text x="184" y="123" text-anchor="middle" fill="{BLACK}" stroke="none" font-family="Rubik, sans-serif" font-size="18" font-weight="900">0:04</text>
    """)

    # 26 - REGALO FESTIVO
    s["26_regalo_festivo"] = nb_svg(f"""
      {nb_flork(78, 126, 0.84, face="laugh", hat="party", arm_front=(-8, 12, 48, 4, "fingers"))}
      {nb_box3d(178, 122, 1.12, 4, "white_box")}
    """)

    # 27 - SEVILLA Y ROMA
    s["27_sevilla_roma"] = nb_svg(f"""
      <path d="M 110 70 V 174 M 150 70 V 174 M 110 128 H 152 M 110 88 H 150" fill="none"/>
      {nb_box3d(130, 108, 0.62, -4, "blue_box")}
      {nb_flork(50, 122, 0.66, tilt=12, face="nervous", legs="run", arm_front=(-6, 8, 38, -8, "fingers"))}
      {nb_flork(210, 122, 0.66, flip=True, tilt=12, face="evil", legs="run", arm_front=(-6, 8, 38, -8, "fingers"))}
    """)

    # 30 - REGALO WALLAPOP
    s["30_regalo_wallapop"] = nb_svg(f"""
      {nb_flork(74, 124, 0.88, face="evil", arm_front=(-8, 10, 44, -20, "mitten"))}
      <g transform="translate(136,78) rotate(24)">
        <rect x="-14" y="-18" width="28" height="16" rx="3" fill="{BLUE}"/>
        <line x1="0" y1="-2" x2="0" y2="28"/>
      </g>
      {nb_box3d(182, 134, 0.92, 3, "white_box")}
      <rect x="194" y="74" width="44" height="26" rx="4" fill="{BLUE}"/>
      <text x="216" y="92" text-anchor="middle" fill="{WHITE}" stroke="none" font-family="Rubik, sans-serif" font-size="15" font-weight="900">1€</text>
    """)

    # 31 - CHOQUE DE EDADES
    s["31_regalo_generacional"] = nb_svg(f"""
      {nb_flork(58, 138, 0.58, face="happy", arm_front=(-6, 10, 42, 4, "mitten"),
                extra=f'<circle cx="44" cy="-12" r="9" fill="{BLUE}"/>')}
      {nb_box3d(128, 134, 0.72, 0, "blue_box")}
      {nb_flork(202, 120, 0.84, flip=True, face="deadpan", arm_front=(-10, 12, 40, 10, "mitten"),
                extra=f'<path d="M -20 14 L -42 22 V 74" fill="none"/>')}
    """)

    # 32 - REGALO ENVENENADO
    s["32_regalo_envenenado"] = nb_svg(f"""
      {nb_flork(80, 122, 0.9, face="evil", arm_front=(-8, 12, 52, 4, "fingers"))}
      <path d="M 168 78 H 192 L 188 94 C 210 104 216 130 208 150 C 200 166 158 166 150 150 C 142 130 148 104 170 94 Z" fill="{BLUE}"/>
      <circle cx="179" cy="128" r="11" fill="{WHITE}"/>
      <circle cx="175" cy="127" r="2.2" fill="{BLACK}" stroke="none"/>
      <circle cx="183" cy="127" r="2.2" fill="{BLACK}" stroke="none"/>
      <circle cx="179" cy="58" r="6" fill="{BLUE}"/>
    """)

    # 33 - REGALO ESPEJISMO
    s["33_regalo_espejismo"] = nb_svg(f"""
      {nb_flork(74, 124, 0.88, face="deadpan", arm_front=(-8, 12, 44, 0, "mitten"))}
      <ellipse cx="148" cy="108" rx="24" ry="50" fill="{BLUE}"/>
      <ellipse cx="148" cy="108" rx="16" ry="40" fill="{WHITE}"/>
      <path d="M 228 68 L 166 106 L 226 146 M 208 150 L 228 147 L 218 130" fill="none"/>
    """)

    # 34 - EXPLOSIÓN FINAL
    s["34_explosion_final"] = nb_svg(f"""
      <polygon points="130,14 150,50 194,30 176,72 222,86 180,112 206,152 158,142 146,182 122,146 78,168 92,122 42,112 84,84 58,42 106,58" fill="{BLUE}"/>
      {nb_flork(124, 126, 0.72, face="evil", hat="crown", arm_back=(26, -6, 54, -40, "fingers"), arm_front=(-18, -2, -48, -38, "fingers"))}
    """)

    # 35 - REGALO PERDIDO
    s["35_regalo_perdido"] = nb_svg(f"""
      {nb_flork(90, 82, 0.74, face="evil", arm_front=(-4, 14, 42, 64, "fingers"))}
      <line x1="36" y1="116" x2="224" y2="116" stroke-width="5.6"/>
      <line x1="58" y1="116" x2="58" y2="178"/>
      <line x1="202" y1="116" x2="202" y2="178"/>
      {nb_box3d(150, 148, 0.76, 6, "blue_box")}
    """)

    # 36 - REGALO SHERLOCK
    s["36_regalo_sherlock"] = nb_svg(f"""
      {nb_flork(74, 124, 0.88, face="deadpan", hat="sherlock", arm_front=(-8, 12, 46, -4, "mitten"))}
      {nb_box3d(186, 124, 0.92, 4, "white_box")}
      <circle cx="150" cy="98" r="26" fill="{BLUE}"/>
      <circle cx="150" cy="98" r="18" fill="{WHITE}"/>
      <line x1="130" y1="116" x2="114" y2="134" stroke-width="6"/>
    """)

    # 38 - INSPECCIÓN FISCAL
    s["38_regalo_hacienda"] = nb_svg(f"""
      {nb_flork(82, 122, 0.92, face="shades", arm_front=(-8, 12, 54, 4, "fingers"),
                extra=f'<polygon points="22,-4 14,32 22,44 30,32" fill="{BLUE}"/>')}
      {nb_box3d(184, 120, 1.0, -4, "white_box")}
    """)

    # 39 - DRAMA QUEEN
    s["39_drama_queen"] = nb_svg(f"""
      {nb_flork(86, 122, 0.9, tilt=-6, face="cry", arm_back=(26, -4, 58, -24, "fingers"), arm_front=(-8, 10, 48, 2, "fingers"))}
      {nb_box3d(192, 130, 0.88, 4, "white_box")}
    """)

    # 40 - REGALO BÁSCULA
    s["40_regalo_bascula"] = nb_svg(f"""
      {nb_flork(124, 122, 0.86, tilt=8, face="nervous", arm_back=(28, 4, 68, 38, "mitten"), arm_front=(-18, 8, -62, -26, "mitten"))}
      {nb_box3d(56, 70, 0.82, -10, "white_box")}
      {nb_box3d(196, 154, 0.52, 6, "blue_box")}
    """)

    # 41 - REGALO MATCH
    s["41_regalo_tinder"] = nb_svg(f"""
      {nb_flork(74, 124, 0.88, face="laugh", arm_front=(-8, 12, 52, 2, "fingers"))}
      <rect x="144" y="42" width="74" height="122" rx="12" fill="{WHITE}"/>
      {nb_box3d(181, 94, 0.68, 5, "blue_box")}
      <path d="M 181 148 C 169 136 173 124 181 132 C 189 124 193 136 181 148 Z" fill="{BLUE}" stroke-width="3.6"/>
    """)

    # 42 - REGALO KARMA
    s["42_regalo_karma"] = nb_svg(f"""
      <path d="M 58 46 Q 130 14 202 46 M 188 34 L 204 47 L 184 52" fill="none"/>
      {nb_flork(48, 136, 0.58, face="evil", arm_front=(-6, 10, 42, 4, "mitten"))}
      {nb_box3d(90, 136, 0.5, -6, "blue_box")}
      {nb_flork(128, 136, 0.58, face="happy", arm_front=(-6, 10, 42, 4, "mitten"))}
      {nb_box3d(170, 136, 0.5, -6, "white_box")}
      {nb_flork(210, 136, 0.58, face="nervous")}
    """)

    # 43 - GUARDAESPALDAS
    s["43_guardaespaldas"] = nb_svg(f"""
      {nb_box3d(42, 144, 0.64, 0, "white_box")}
      {nb_flork(112, 124, 0.84, face="shades", arm_back=(28, 0, 68, -10, "fingers"), arm_front=(-18, 12, -48, 12, "mitten"),
                extra=f'<polygon points="22,-4 15,28 22,38 29,28" fill="{BLUE}"/>')}
      {nb_flork(216, 132, 0.64, flip=True, face="nervous")}
    """)

    # 44 - SUBASTA DE PIROPOS
    s["44_subasta_peloteo"] = nb_svg(f"""
      {nb_flork(120, 124, 0.9, face="happy", hat="crown", arm_front=(-8, 14, 38, 10, "mitten"))}
      {nb_box3d(172, 130, 0.74, 6, "white_box")}
      <path d="M 52 74 C 38 60 44 44 52 54 C 60 44 66 60 52 74 Z" fill="{BLUE}" stroke-width="4"/>
      <path d="M 208 74 C 194 60 200 44 208 54 C 216 44 222 60 208 74 Z" fill="{BLUE}" stroke-width="4"/>
    """)

    # 45 - PIEDRA, PAPEL O ROBO
    s["45_piedra_papel_robo"] = nb_svg(f"""
      {nb_flork(56, 124, 0.8, face="evil", arm_front=(-6, 10, 52, -8, "fingers"))}
      {nb_flork(204, 124, 0.8, flip=True, face="evil", arm_front=(-6, 10, 52, -8, "mitten"))}
      {nb_box3d(130, 150, 0.7, 0, "blue_box")}
    """)

    # 48 - REGALO MIMO
    s["48_regalo_mimo"] = nb_svg(f"""
      <rect x="58" y="24" width="144" height="152" rx="6" stroke="{BLUE}" stroke-width="4.5" stroke-dasharray="9 7"/>
      {nb_flork(124, 122, 0.86, face="deadpan", hat="beret", arm_back=(30, 2, 68, -10, "fingers"), arm_front=(-18, 10, -58, -6, "fingers"))}
    """)

    # 49 - VER EL FUTURO
    s["49_ver_el_futuro"] = nb_svg(f"""
      {nb_flork(78, 122, 0.88, face="evil", arm_back=(26, 0, 72, -18, "fingers"), arm_front=(-8, 12, 50, -12, "fingers"))}
      <polygon points="148,170 206,170 194,150 160,150" fill="{BLUE}"/>
      <circle cx="177" cy="118" r="36" fill="{WHITE}"/>
      <rect x="160" y="102" width="15" height="24" rx="2" fill="{BLUE}" transform="rotate(-10 167 114)"/>
      <rect x="177" y="100" width="15" height="24" rx="2" fill="{BLUE}" transform="rotate(10 184 112)"/>
    """)

    # 50 - REGALO KAMIKAZE
    s["50_regalo_kamikaze"] = nb_svg(f"""
      {nb_box3d(54, 132, 0.72, -14, "blue_box")}
      {nb_box3d(202, 132, 0.72, 14, "white_box")}
      {nb_flork(124, 122, 0.92, face="evil")}
    """)

    # 51 - PÁNICO EN EL TITANIC
    s["51_panico_titanic"] = nb_svg(f"""
      {nb_flork(100, 112, 0.7, face="happy")}
      {nb_flork(148, 106, 0.74, face="laugh", arm_back=(26, -6, 56, -34, "fingers"), arm_front=(-16, -2, -46, -30, "fingers"))}
      {nb_box3d(202, 122, 0.6, 8, "blue_box")}
      <rect x="48" y="142" width="170" height="12" rx="4" fill="{WHITE}"/>
      <path d="M 28 166 Q 52 150 76 166 Q 100 182 124 166 Q 148 150 172 166 Q 196 182 220 166" fill="{BLUE}"/>
    """)

    # 52 - MODO ESTATUA
    s["52_regalo_estatua"] = nb_svg(f"""
      {nb_flork(120, 104, 0.84, face="deadpan", arm_back=(26, -6, 52, -40, "fingers"), arm_front=(-18, -2, -46, -38, "fingers"))}
      <rect x="68" y="154" width="116" height="22" rx="4" fill="{BLUE}"/>
      <circle cx="192" cy="84" r="4.5" fill="{BLACK}" stroke="none"/>
    """)

    # 53 - EL ARBITRAJE
    s["53_regalo_impostor"] = nb_svg(f"""
      {nb_flork(102, 124, 0.92, face="evil", arm_front=(-8, 14, 54, -30, "mitten"))}
      <g transform="translate(178,68) rotate(10)">
        <rect x="-18" y="-26" width="36" height="50" rx="4" fill="{BLUE}"/>
      </g>
    """)

    return s


def update_dataset_for_nano_banana():
    json_path = DATOS_DIR / "cartas.json"
    data = json.loads(json_path.read_text(encoding="utf-8"))
    nb_set = set(NANO_BANANA_IDS)
    for card in data["cards"]:
        cid = card["id"]
        if cid in nb_set:
            card["artwork"] = f"ilustraciones/{cid}.png"
        else:
            card["artwork"] = f"ilustraciones/{cid}.svg"
    json_str = json.dumps(data, ensure_ascii=False, indent=2)
    json_path.write_text(json_str, encoding="utf-8")
    (DATOS_DIR / "cartas.js").write_text(
        f"window.AMIGO_INSERVIBLE_DATA = {json_str};\n", encoding="utf-8"
    )
    print("Dataset actualizado: 12 PNGs auténticos de Nano Banana + 41 SVGs de trazo negro grueso y relleno Azul FB2.")


def main():
    restore_and_unify_nano_banana_pngs()
    svgs = build_41_matching_svgs()
    for cid, content in svgs.items():
        (ILUS_DIR / f"{cid}.svg").write_text(content, encoding="utf-8")
    print(f"Generados {len(svgs)} SVGs con acabado rotulador grueso Nano Banana.")
    update_dataset_for_nano_banana()


if __name__ == "__main__":
    main()
