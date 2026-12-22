# -*- coding: utf-8 -*-
"""
Revisión integral de calidad de las 54 cartas:
1) Conserva y optimiza el encuadre de las mejores ilustraciones de archivo_nano_banana
   (incluyendo compactar el hueco vacío central de 47_robin_hood.png para que Flork y el regalo
   se vean grandes y nítidos, y sustituyendo 10_regalo_caducado y 21_intercambio_almas —que no
   mostraban bien a Flork— por escenas grandes y divertidas de Flork del mismo grosor).
2) Rehace de cero las 43 ilustraciones .svg eliminando brazos rígidos o solapes: usa los brazos
   curvos largos de rotulador negro con manita negra redondeada idénticos a 19_regalo_duplicado.png
   y 03_va_a_ser_que_no.png, con todo el contorno en Negro (#141414) y rellenos planos en Azul FB2 (#0066CC).
"""
import colorsys
import json
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
ILUS_DIR = ROOT / "ilustraciones"
ARCHIVO_NB = ILUS_DIR / "archivo_nano_banana"
DATOS_DIR = ROOT / "datos"

BLACK = "#141414"
BLUE = "#0066CC"
WHITE = "#FFFFFF"

# Las 10 ilustraciones de Nano Banana donde Flork se ve genial (47 se compacta para eliminar hueco vacío;
# 10 y 21 se rehacen con Flork grande porque en 10 solo salía un brazo humano y en 21 era diminuto).
KEEP_NANO_BANANA = [
    "01_regalo_minion",
    "02_regalo_equilibrista",
    "03_va_a_ser_que_no",
    "11_regalo_bumeran",
    "19_regalo_duplicado",
    "28_regalo_cegato",
    "29_regalo_pokemon",
    "37_amazon_prime",
    "46_regalo_siesta",
    "47_robin_hood",
]


def recolor_orange_to_fb2_blue(img: Image.Image) -> Image.Image:
    img = img.convert("RGB")
    px = img.load()
    w, h = img.size
    target_h = 210.0 / 360.0
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if r > 244 and g > 244 and b > 244:
                px[x, y] = (255, 255, 255)
                continue
            hv, sv, vv = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
            if sv > 0.18 and (hv < 0.16 or hv > 0.92):
                new_s = min(1.0, sv * 1.08)
                new_v = min(1.0, vv * 0.84) if vv > 0.45 else vv
                nr, ng, nb = colorsys.hsv_to_rgb(target_h, new_s, new_v)
                px[x, y] = (int(round(nr * 255)), int(round(ng * 255)), int(round(nb * 255)))
    return img


def tighten_crop(img: Image.Image, pad: int = 16) -> Image.Image:
    bg = Image.new("RGB", img.size, (255, 255, 255))
    bbox = ImageChops.difference(img, bg).getbbox()
    if not bbox:
        return img
    w, h = img.size
    return img.crop((max(0, bbox[0] - pad), max(0, bbox[1] - pad), min(w, bbox[2] + pad), min(h, bbox[3] + pad)))


def compact_horizontal_gap(img: Image.Image) -> Image.Image:
    """En 47_robin_hood.png acerca las dos mitades eliminando la franja blanca vacía central."""
    w, h = img.size
    px = img.load()
    empty_cols = []
    for x in range(w):
        is_empty = True
        for y in range(h):
            r, g, b = px[x, y]
            if r < 245 or g < 245 or b < 245:
                is_empty = False
                break
        if is_empty:
            empty_cols.append(x)
    # Buscar el bloque continuo de columnas blancas más ancho en el centro
    best_start, best_len = 0, 0
    cur_start, cur_len = None, 0
    for x in range(int(w * 0.2), int(w * 0.8)):
        if x in empty_cols:
            if cur_start is None:
                cur_start, cur_len = x, 1
            else:
                cur_len += 1
            if cur_len > best_len:
                best_start, best_len = cur_start, cur_len
        else:
            cur_start, cur_len = None, 0
    if best_len > 45:
        keep_gap = 24
        cut = best_len - keep_gap
        new_img = Image.new("RGB", (w - cut, h), (255, 255, 255))
        new_img.paste(img.crop((0, 0, best_start + keep_gap, h)), (0, 0))
        new_img.paste(img.crop((best_start + best_len, 0, w, h)), (best_start + keep_gap, 0))
        return new_img
    return img


def process_kept_nano_banana():
    for cid in KEEP_NANO_BANANA:
        src = ARCHIVO_NB / f"{cid}.png"
        if not src.exists():
            continue
        img = recolor_orange_to_fb2_blue(Image.open(src))
        if cid == "47_robin_hood":
            img = compact_horizontal_gap(img)
        img = tighten_crop(img, pad=14)
        img.save(ILUS_DIR / f"{cid}.png", format="PNG", optimize=True)
    # Eliminar PNGs activos de 10 y 21 para que usen sus nuevos SVGs limpios con Flork grande
    for removed in ("10_regalo_caducado", "21_intercambio_almas"):
        p = ILUS_DIR / f"{removed}.png"
        if p.exists():
            p.unlink()


# ==============================================================================
# MOTOR LIMPIO DE FLORK ESTILO 19_regalo_duplicado.png / 03_va_a_ser_que_no.png
# Brazos curvos largos de rotulador negro con manita negra redondeada (CERO solapes)
# ==============================================================================
def svg_doc(inner: str, wobble: bool = True) -> str:
    filt = """
  <defs>
    <filter id="ink" x="-6%" y="-6%" width="112%" height="112%">
      <feTurbulence type="fractalNoise" baseFrequency="0.015" numOctaves="2" seed="9" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="1.05" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
  </defs>""" if wobble else ""
    g_attr = ' filter="url(#ink)"' if wobble else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 195" fill="none">
  <rect width="260" height="195" fill="{WHITE}"/>{filt}
  <g{g_attr} stroke="{BLACK}" stroke-width="5.0" stroke-linecap="round" stroke-linejoin="round">
    {inner}
  </g>
</svg>
"""


def paw_arm(x1, y1, cx, cy, x2, y2, paw=True):
    """Brazo curvo limpio estilo 19_regalo_duplicado.png: trazo negro fluido + manita negra redondeada."""
    p = f'<path d="M {x1} {y1} Q {cx} {cy} {x2} {y2}" fill="none" stroke="{BLACK}" stroke-width="5.0"/>'
    if paw:
        p += f'<circle cx="{x2}" cy="{y2}" r="5.6" fill="{BLACK}" stroke="none"/>'
    return p


def box3d(x, y, s=1.0, tilt=0, style="blue"):
    """Caja de regalo 3D nítida con contorno negro grueso y relleno Azul FB2."""
    if style == "white":
        return f"""<g transform="translate({x},{y}) rotate({tilt}) scale({s})">
          <polygon points="0,-26 36,-13 0,0 -36,-13" fill="{WHITE}"/>
          <polygon points="-36,-13 0,0 0,38 -36,23" fill="{WHITE}"/>
          <polygon points="36,-13 0,0 0,38 36,23" fill="{WHITE}"/>
          <polygon points="-20,-19 -11,-15.5 18,-3 18,31 9,34.5 9,0" fill="{BLUE}" stroke-width="4.0"/>
          <polygon points="20,-19 11,-15.5 -18,-3 -18,31 -9,34.5 -9,0" fill="{BLUE}" stroke-width="4.0"/>
          <path d="M 0,-13 C -22,-35 -32,-14 -3,-11 C 32,-14 22,-35 0,-13 Z" fill="{BLUE}" stroke-width="4.2"/>
        </g>"""
    return f"""<g transform="translate({x},{y}) rotate({tilt}) scale({s})">
      <polygon points="0,-26 36,-13 0,0 -36,-13" fill="{BLUE}"/>
      <polygon points="-36,-13 0,0 0,38 -36,23" fill="{BLUE}"/>
      <polygon points="36,-13 0,0 0,38 36,23" fill="{BLUE}"/>
      <path d="M -18,-19.5 L 18,-6.5 V 30.5 M 18,-19.5 L -18,-6.5 V 30.5" fill="none" stroke-width="4.5"/>
      <path d="M 0,-13 C -22,-35 -32,-14 -3,-11 C 32,-14 22,-35 0,-13 Z" fill="{WHITE}" stroke-width="4.2"/>
    </g>"""


def flork_body(x=90, y=124, s=1.0, flip=False, tilt=0, face="deadpan", hat=None, closed_legs=False):
    """
    Cuerpo limpio de Flork estilo 03_va_a_ser_que_no / 19_regalo_duplicado.
    Coordenadas locales: cabeza arriba (-56..0), morro hacia +X (x=+62), pecho en x=+38, base en y=+70.
    """
    sx = -s if flip else s
    p = [f'<g transform="translate({x},{y}) rotate({tilt}) scale({sx},{s})">']

    if closed_legs:
        p.append(
            f'<path d="M -20 48 L -26 74 L -14 76 M 16 48 L 22 74 L 34 76" fill="none"/>'
            f'<path d="M -44 44 C -46 -12, -32 -54, 10 -56 C 42 -57, 62 -40, 62 -25 '
            f'C 62 -13, 46 -10, 36 -9 C 42 12, 43 32, 38 46 C 18 54, -22 54, -44 44 Z" fill="{WHITE}"/>'
        )
    else:
        p.append(
            f'<path d="M -48 72 C -48 8, -34 -54, 10 -56 C 42 -57, 64 -40, 64 -25 '
            f'C 64 -13, 46 -10, 36 -9 C 42 16, 44 44, 43 72 Z" fill="{WHITE}" stroke="none"/>'
            f'<path d="M -48 72 C -48 8, -34 -54, 10 -56 C 42 -57, 64 -40, 64 -25 '
            f'C 64 -13, 46 -10, 36 -9 C 42 16, 44 44, 43 72" fill="none"/>'
        )

    # Caras limpias y muy expresivas
    if face == "deadpan":
        p.append(
            f'<line x1="2" y1="-35" x2="19" y2="-35" stroke-width="4.6"/>'
            f'<line x1="32" y1="-36" x2="49" y2="-36" stroke-width="4.6"/>'
            f'<circle cx="11" cy="-31" r="3.8" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="40" cy="-32" r="3.8" fill="{BLACK}" stroke="none"/>'
            f'<path d="M -2 -13 Q 22 -15 44 -12" fill="none" stroke-width="4.6"/>'
        )
    elif face == "smile":
        p.append(
            f'<circle cx="10" cy="-34" r="4.0" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="41" cy="-36" r="4.0" fill="{BLACK}" stroke="none"/>'
            f'<path d="M 0 -18 Q 22 -8 45 -15" fill="none" stroke-width="4.6"/>'
        )
    elif face == "laugh":
        p.append(
            f'<circle cx="10" cy="-37" r="4.0" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="41" cy="-39" r="4.0" fill="{BLACK}" stroke="none"/>'
            f'<path d="M 2 -23 C 8 -3, 34 -2, 44 -16 Z" fill="{WHITE}" stroke-width="4.2"/>'
            f'<path d="M 12 -9 Q 22 -15 31 -9" fill="{BLUE}" stroke-width="3.4"/>'
        )
    elif face == "evil":
        p.append(
            f'<path d="M 2 -41 L 19 -34 M 49 -42 L 32 -35" stroke-width="4.4"/>'
            f'<circle cx="12" cy="-31" r="3.8" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="40" cy="-32" r="3.8" fill="{BLACK}" stroke="none"/>'
            f'<path d="M 2 -17 Q 24 -5 45 -18" fill="none" stroke-width="4.5"/>'
        )
    elif face == "nervous":
        p.append(
            f'<circle cx="10" cy="-35" r="4.0" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="41" cy="-37" r="4.0" fill="{BLACK}" stroke="none"/>'
            f'<path d="M 0 -16 Q 8 -22 16 -16 Q 24 -10 32 -16 Q 40 -22 47 -16" fill="none" stroke-width="4.4"/>'
        )
    elif face == "panic_eyes":
        p.append(
            f'<circle cx="10" cy="-38" r="6.5" fill="{WHITE}" stroke-width="3.8"/>'
            f'<circle cx="10" cy="-38" r="2.5" fill="{BLACK}" stroke="none"/>'
            f'<circle cx="40" cy="-40" r="6.5" fill="{WHITE}" stroke-width="3.8"/>'
            f'<circle cx="40" cy="-40" r="2.5" fill="{BLACK}" stroke="none"/>'
        )
    elif face == "shades":
        p.append(
            f'<rect x="0" y="-42" width="22" height="13" rx="3" fill="{BLACK}"/>'
            f'<rect x="29" y="-43" width="22" height="13" rx="3" fill="{BLACK}"/>'
            f'<line x1="-16" y1="-36" x2="51" y2="-37" stroke-width="4.4"/>'
            f'<path d="M 6 -15 Q 24 -9 43 -16" fill="none" stroke-width="4.4"/>'
        )
    elif face == "dizzy":
        p.append(
            f'<path d="M 5 -40 L 16 -29 M 16 -40 L 5 -29 M 34 -41 L 45 -30 M 45 -41 L 34 -30" stroke-width="4.0"/>'
            f'<path d="M 6 -14 Q 18 -20 28 -14 Q 38 -8 45 -15" fill="none" stroke-width="4.2"/>'
        )

    if hat == "crown":
        p.append(f'<polygon points="-10,-53 -4,-78 10,-63 24,-80 34,-53" fill="{BLUE}" stroke-width="4.4"/>')
    elif hat == "cap_back":
        p.append(
            f'<path d="M -22 -46 C -18 -74, 34 -74, 40 -48 Z" fill="{BLUE}" stroke-width="4.4"/>'
            f'<rect x="-44" y="-52" width="25" height="8" rx="3" fill="{BLUE}" stroke-width="4.0"/>'
        )
    elif hat == "chavo":
        p.append(
            f'<path d="M -22 -44 C -18 -72, 34 -72, 42 -46 Z" fill="{BLUE}" stroke-width="4.4"/>'
            f'<rect x="-22" y="-46" width="12" height="25" rx="4" fill="{BLUE}" stroke-width="4.0"/>'
            f'<line x1="24" y1="-48" x2="55" y2="-50" stroke-width="4.8"/>'
        )
    elif hat == "party":
        p.append(
            f'<polygon points="-8,-51 14,-94 33,-52" fill="{BLUE}" stroke-width="4.4"/>'
            f'<circle cx="14" cy="-98" r="5.5" fill="{WHITE}" stroke-width="3.8"/>'
        )
    elif hat == "sherlock":
        p.append(
            f'<path d="M -22 -45 C -16 -72, 34 -72, 42 -47 Z" fill="{BLUE}" stroke-width="4.4"/>'
            f'<path d="M -35 -44 Q 10 -52 55 -48" stroke-width="4.8"/>'
        )
    elif hat == "beret":
        p.append(
            f'<ellipse cx="8" cy="-58" rx="29" ry="9.5" fill="{BLUE}" stroke-width="4.4" transform="rotate(-8 8 -58)"/>'
        )

    p.append("</g>")
    return "".join(p)


def build_clean_44_svgs() -> dict:
    s = {}

    # 04 - REGALO GLOTÓN: Flork sudando intentando levantar una caja gigante azul 3D
    s["04_regalo_gloton"] = svg_doc(f"""
      {flork_body(68, 126, 0.86, tilt=-8, face="nervous", closed_legs=True)}
      <path d="M 30 88 C 22 92 24 100 32 95 Z" fill="{BLUE}" stroke-width="3.2"/>
      {box3d(172, 110, 1.35, 5, "blue")}
      {paw_arm(58, 134, 96, 146, 132, 128)}
      {paw_arm(94, 122, 114, 106, 134, 96)}
    """)

    # 05 - REGALO KILIMANJARO: Flork feliz con brazos arriba \o/ en la cima de una montaña de regalos
    s["05_regalo_kilimanjaro"] = svg_doc(f"""
      {paw_arm(106, 76, 86, 50, 82, 26)}
      {paw_arm(148, 72, 166, 48, 172, 24)}
      {flork_body(126, 80, 0.66, face="laugh")}
      {box3d(78, 152, 0.72, -3, "white")}
      {box3d(130, 154, 0.74, 2, "blue")}
      {box3d(182, 152, 0.72, -2, "white")}
      {box3d(104, 118, 0.74, 3, "blue")}
      {box3d(156, 118, 0.74, -3, "blue")}
    """)

    # 06 - REGALO ESPÍA: Flork asomando los ojos traviesos desde dentro de una caja entreabierta
    s["06_regalo_espia"] = svg_doc(f"""
      {flork_body(124, 114, 0.84, face="evil")}
      <rect x="64" y="108" width="132" height="70" rx="4" fill="{WHITE}"/>
      <rect x="118" y="108" width="24" height="70" fill="{BLUE}"/>
      <g transform="translate(130,54) rotate(-12)">
        <rect x="-72" y="-11" width="144" height="22" rx="4" fill="{BLUE}"/>
        <path d="M 0 -11 C -26 -35 -35 -11 0 -11 C 35 -11 26 -35 0 -11 Z" fill="{WHITE}"/>
      </g>
    """)

    # 07 - REGALO INFINITO: Dos Florks pasándose una patata-caliente regalo en circuito infinito ∞
    s["07_regalo_infinito"] = svg_doc(f"""
      <path d="M 130 96 C 102 58, 52 60, 52 96 C 52 132, 102 134, 130 96 C 158 58, 208 60, 208 96 C 208 132, 158 134, 130 96 Z"
            stroke-width="3.8" stroke-dasharray="8 7"/>
      {flork_body(50, 136, 0.64, face="nervous")}
      {flork_body(210, 136, 0.64, flip=True, face="nervous")}
      {paw_arm(54, 144, 78, 128, 100, 108)}
      {paw_arm(206, 144, 182, 128, 160, 108)}
      {box3d(130, 94, 0.72, -10, "blue")}
    """)

    # 08 - REGALO 360°: Flork haciendo rodar un regalo redondo gigante con lazo
    s["08_regalo_360"] = svg_doc(f"""
      {flork_body(68, 122, 0.88, face="smile")}
      <g transform="translate(178,108) rotate(18)">
        <circle cx="0" cy="0" r="43" fill="{BLUE}"/>
        <path d="M -43 0 Q 0 14 43 0 M 0 -43 Q 14 0 0 43" fill="none"/>
        <path d="M 0 -43 C -22 -66 -32 -43 0 -43 C 32 -43 22 -66 0 -43 Z" fill="{WHITE}"/>
      </g>
      {paw_arm(64, 134, 102, 136, 136, 114)}
      {paw_arm(96, 122, 118, 108, 138, 94)}
    """)

    # 09 - MARTY MCFLY: Flork con gafas de sol sobre monopatín volador azul con regalo
    s["09_regalo_marty_mcfly"] = svg_doc(f"""
      {paw_arm(142, 98, 162, 94, 174, 88)}
      {flork_body(114, 98, 0.78, face="shades", closed_legs=True)}
      {paw_arm(98, 106, 72, 96, 56, 86)}
      {box3d(186, 86, 0.62, 8, "white")}
      <g transform="translate(130,162) rotate(-6)">
        <rect x="-74" y="-9" width="148" height="18" rx="9" fill="{BLUE}"/>
      </g>
      <path d="M 24 138 L 46 130 L 38 144 L 56 140 M 204 116 L 224 108 L 216 122 L 234 118" stroke-width="4"/>
    """)

    # 10 - REGALO CADUCADO (NUEVA CON FLORK GRANDE!): Flork saliendo del cubo de basura alzando una carta azul rescatada
    s["10_regalo_caducado"] = svg_doc(f"""
      {paw_arm(104, 104, 86, 76, 88, 52)}
      {paw_arm(148, 100, 166, 76, 168, 50)}
      {flork_body(124, 104, 0.76, face="laugh")}
      <g transform="translate(88,36) rotate(-14)">
        <rect x="-15" y="-22" width="30" height="42" rx="4" fill="{BLUE}"/>
      </g>
      <polygon points="78,118 182,118 170,182 90,182" fill="{WHITE}"/>
      <rect x="70" y="108" width="120" height="12" rx="4" fill="{BLUE}"/>
      <line x1="106" y1="130" x2="110" y2="170" stroke-width="4"/>
      <line x1="130" y1="130" x2="130" y2="170" stroke-width="4"/>
      <line x1="154" y1="130" x2="150" y2="170" stroke-width="4"/>
      <path d="M 52 84 Q 46 72 54 60 M 206 84 Q 212 72 204 60" stroke-width="3.6"/>
    """)

    # 12 - REGALO DEL CHAVO
    s["12_regalo_del_chavo"] = svg_doc(f"""
      <path d="M 196 32 H 68 M 86 18 L 64 32 L 86 46" stroke-width="5.4"/>
      {flork_body(104, 128, 0.72, flip=True, face="smile", hat="chavo")}
      {flork_body(212, 128, 0.72, flip=True, face="deadpan")}
      {paw_arm(96, 138, 76, 142, 58, 132)}
      {paw_arm(204, 138, 184, 142, 166, 132)}
      {box3d(42, 128, 0.62, -8, "blue")}
      {box3d(150, 128, 0.62, -8, "white")}
    """)

    # 13 - MANOS ATADAS: Flork con brazos atados a la espalda estirando el cuello para morder el lazo
    s["13_regalo_manos_atadas"] = svg_doc(f"""
      {flork_body(92, 124, 0.88, tilt=14, face="evil")}
      {paw_arm(74, 132, 52, 130, 38, 124)}
      <path d="M 32 110 C 18 102 18 140 34 130" fill="{BLUE}" stroke-width="4.4"/>
      {box3d(190, 124, 0.96, -6, "white")}
      <path d="M 142 108 Q 164 110 182 108" stroke="{BLUE}" stroke-width="5"/>
    """)

    # 14 - REGALO RAPERO: Flork con gorra azul hacia atrás, gafas y brazo largo sosteniendo micrófono delante
    s["14_regalo_rapero"] = svg_doc(f"""
      {flork_body(88, 124, 0.9, face="shades", hat="cap_back")}
      {paw_arm(82, 138, 132, 146, 174, 118)}
      <g transform="translate(180,106) rotate(20)">
        <rect x="-5" y="0" width="10" height="28" rx="3" fill="{WHITE}"/>
        <circle cx="0" cy="-10" r="11" fill="{BLUE}"/>
      </g>
      <path d="M 210 64 V 38 L 228 32 V 58" fill="none" stroke-width="4.4"/>
      <circle cx="206" cy="64" r="5" fill="{BLUE}"/>
      <circle cx="224" cy="58" r="5" fill="{BLUE}"/>
    """)

    # 15 - REGALO DEL MESÍAS: Flork con aureola azul dirigiendo con ambos brazos el cambio de dos regalos
    s["15_regalo_del_mesias"] = svg_doc(f"""
      <ellipse cx="128" cy="26" rx="28" ry="7" fill="{BLUE}"/>
      {paw_arm(104, 114, 78, 102, 56, 114)}
      {paw_arm(148, 112, 178, 100, 202, 114)}
      {flork_body(124, 114, 0.78, face="deadpan")}
      {box3d(48, 146, 0.68, -10, "blue")}
      {box3d(212, 146, 0.68, 10, "white")}
    """)

    # 16 - REGALO CUÁNTICO: Flork con orejas de gato asomando de caja mitad azul mitad punteada
    s["16_regalo_cuantico"] = svg_doc(f"""
      <polygon points="108,58 114,32 126,54" fill="{BLUE}"/>
      <polygon points="134,54 148,30 154,58" fill="{BLUE}"/>
      {flork_body(124, 98, 0.76, face="deadpan")}
      <rect x="72" y="112" width="58" height="66" fill="{BLUE}"/>
      <rect x="130" y="112" width="58" height="66" fill="{WHITE}" stroke-dasharray="8 6"/>
      <text x="38" y="116" fill="{BLACK}" stroke="none" font-family="Shantell Sans, sans-serif" font-size="34" font-weight="800">?</text>
      <text x="202" y="116" fill="{BLACK}" stroke="none" font-family="Shantell Sans, sans-serif" font-size="34" font-weight="800">?</text>
    """)

    # 17 - REGALO CONGELADO: Flork y su regalo dentro de un gran bloque de hielo azul
    s["17_regalo_congelado"] = svg_doc(f"""
      <path d="M 56 22 H 204 V 162 L 188 180 L 174 162 L 148 176 L 134 162 H 92 L 78 178 L 68 162 H 56 Z" fill="{BLUE}"/>
      <rect x="70" y="36" width="120" height="114" rx="4" fill="{WHITE}"/>
      {flork_body(104, 114, 0.68, face="nervous")}
      {paw_arm(96, 124, 120, 132, 140, 122)}
      {box3d(158, 120, 0.62, 6, "blue")}
    """)

    # 18 - REGALO MUDO (100% LIMPIO!): Gran primer plano de Flork con ojos en pánico y cinta azul en X SOLO sobre la boca
    s["18_regalo_mudo"] = svg_doc(f"""
      {paw_arm(76, 132, 48, 108, 44, 80)}
      {paw_arm(164, 128, 194, 106, 200, 78)}
      {flork_body(118, 122, 1.05, face="panic_eyes")}
      <!-- Dos tiras de cinta azul en X colocadas exactamente sobre la boca, debajo de los ojos -->
      <g transform="translate(144,104)">
        <rect x="-26" y="-6" width="52" height="12" rx="3" fill="{BLUE}" transform="rotate(15)"/>
        <rect x="-26" y="-6" width="52" height="12" rx="3" fill="{BLUE}" transform="rotate(-15)"/>
      </g>
      <path d="M 58 60 C 50 66 54 74 60 67 Z" fill="{BLUE}" stroke-width="3.2"/>
    """)

    # 20 - REGALO BLING: Flork con gafas sosteniendo un regalo-diamante azul gigante con destellos
    s["20_regalo_bling"] = svg_doc(f"""
      {flork_body(68, 124, 0.88, face="shades")}
      {paw_arm(64, 138, 110, 146, 150, 122)}
      <polygon points="156,62 210,62 228,88 183,156 138,88" fill="{BLUE}"/>
      <path d="M 138 88 H 228 M 156 62 L 183 156 L 210 62" fill="none" stroke-width="4"/>
      <path d="M 138 42 L 142 50 L 150 54 L 142 58 L 138 66 L 134 58 L 126 54 L 134 50 Z" fill="{BLUE}" stroke-width="2.5"/>
    """)

    # 21 - INTERCAMBIO DE ALMAS (NUEVA CON FLORK GRANDE!): Gran Flork titiritero arriba moviendo con cruceta azul a dos Florks abajo
    s["21_intercambio_almas"] = svg_doc(f"""
      {flork_body(122, 54, 0.64, face="evil")}
      {paw_arm(104, 62, 82, 68, 68, 76)}
      {paw_arm(148, 58, 172, 66, 190, 76)}
      <rect x="58" y="72" width="144" height="10" rx="4" fill="{BLUE}"/>
      <path d="M 74 82 V 126 M 186 82 V 126" stroke="{BLUE}" stroke-width="3.6" stroke-dasharray="5 5"/>
      {flork_body(68, 154, 0.54, face="dizzy")}
      {flork_body(192, 154, 0.54, flip=True, face="dizzy")}
      {paw_arm(70, 162, 92, 164, 110, 154)}
      {paw_arm(190, 162, 168, 164, 150, 154)}
      {box3d(130, 152, 0.62, 0, "blue")}
    """)

    # 22 - REGALO DESCARTO: Flork travieso alargando el brazo para cambiar sus cartas azules
    s["22_regalo_descarto"] = svg_doc(f"""
      {flork_body(68, 124, 0.88, face="evil")}
      {paw_arm(64, 138, 112, 146, 154, 118)}
      <g transform="translate(184,100)">
        <rect x="-28" y="-38" width="34" height="52" rx="4" fill="{BLUE}" transform="rotate(-18)"/>
        <rect x="-12" y="-40" width="34" height="52" rx="4" fill="{WHITE}" transform="rotate(-2)"/>
        <rect x="4" y="-38" width="34" height="52" rx="4" fill="{BLUE}" transform="rotate(15)"/>
      </g>
    """)

    # 23 - REGALO BRINDIS: Flork alzando un vaso azul de bebida delante y llevándose un regalo detrás
    s["23_regalo_alcoholico"] = svg_doc(f"""
      {box3d(44, 142, 0.66, -8, "white")}
      {paw_arm(88, 136, 68, 144, 54, 138)}
      {flork_body(104, 126, 0.86, face="laugh")}
      {paw_arm(104, 138, 150, 132, 182, 96)}
      <g transform="translate(194,76) rotate(12)">
        <polygon points="-18,-24 18,-24 12,20 -12,20" fill="{WHITE}"/>
        <polygon points="-13,-4 13,-4 10,17 -10,17" fill="{BLUE}" stroke="none"/>
      </g>
    """)

    # 24 - PASO A LA DERECHA
    s["24_regalo_generalisimo"] = svg_doc(f"""
      <path d="M 64 32 H 192 M 174 18 L 196 32 L 174 46" stroke-width="5.4"/>
      {flork_body(52, 128, 0.72, face="smile")}
      {flork_body(160, 128, 0.72, face="deadpan")}
      {paw_arm(48, 138, 72, 144, 94, 132)}
      {paw_arm(156, 138, 180, 144, 202, 132)}
      {box3d(110, 128, 0.62, 8, "blue")}
      {box3d(218, 128, 0.62, 8, "white")}
    """)

    # 25 - BOMBA CONTRARRELOJ: Flork en pánico con manos arriba junto a regalo-bomba azul '0:04'
    s["25_bomba_contrarreloj"] = svg_doc(f"""
      {paw_arm(52, 114, 34, 86, 36, 60)}
      {paw_arm(102, 112, 118, 84, 122, 58)}
      {flork_body(74, 126, 0.86, face="nervous")}
      <circle cx="186" cy="120" r="42" fill="{BLUE}"/>
      <path d="M 186 78 C 186 52 212 48 222 60" fill="none"/>
      <rect x="156" y="104" width="60" height="30" rx="5" fill="{WHITE}"/>
      <text x="186" y="125" text-anchor="middle" fill="{BLACK}" stroke="none" font-family="Rubik, sans-serif" font-size="18" font-weight="900">0:04</text>
    """)

    # 26 - REGALO FESTIVO: Flork con gorro de fiesta azul presentando un gran regalo lleno de lazos
    s["26_regalo_festivo"] = svg_doc(f"""
      {flork_body(70, 128, 0.84, face="laugh", hat="party")}
      {paw_arm(66, 140, 108, 148, 144, 130)}
      {box3d(182, 122, 1.1, 4, "white")}
    """)

    # 27 - SEVILLA Y ROMA: Dos Florks corriendo a por la silla que tiene el regalo azul encima
    s["27_sevilla_roma"] = svg_doc(f"""
      <path d="M 110 70 V 174 M 150 70 V 174 M 110 128 H 152 M 110 88 H 150" fill="none"/>
      {box3d(130, 108, 0.62, -4, "blue")}
      {flork_body(48, 124, 0.66, tilt=10, face="nervous", closed_legs=True)}
      {flork_body(212, 124, 0.66, flip=True, tilt=10, face="evil", closed_legs=True)}
      {paw_arm(48, 130, 74, 126, 96, 114)}
      {paw_arm(212, 130, 186, 126, 164, 114)}
    """)

    # 30 - REGALO WALLAPOP: Flork subastando su regalo con mazo azul y cartel de '1€'
    s["30_regalo_wallapop"] = svg_doc(f"""
      {flork_body(68, 126, 0.88, face="evil")}
      {paw_arm(66, 136, 106, 118, 134, 92)}
      <g transform="translate(138,76) rotate(22)">
        <rect x="-15" y="-18" width="30" height="16" rx="3" fill="{BLUE}"/>
        <line x1="0" y1="-2" x2="0" y2="26"/>
      </g>
      {box3d(184, 134, 0.9, 3, "white")}
      <rect x="194" y="72" width="44" height="26" rx="4" fill="{BLUE}"/>
      <text x="216" y="90" text-anchor="middle" fill="{WHITE}" stroke="none" font-family="Rubik, sans-serif" font-size="15" font-weight="900">1€</text>
    """)

    # 31 - CHOQUE DE EDADES: Mini bebé Flork con chupete azul cambiando regalo con abuelo Flork con bastón
    s["31_regalo_generacional"] = svg_doc(f"""
      {flork_body(56, 140, 0.58, face="smile")}
      <circle cx="82" cy="132" r="7" fill="{BLUE}" stroke-width="3.8"/>
      {paw_arm(56, 148, 82, 152, 104, 140)}
      {box3d(128, 136, 0.7, 0, "blue")}
      {flork_body(204, 122, 0.84, flip=True, face="deadpan")}
      <path d="M 178 134 L 164 142 V 182" fill="none"/>
      {paw_arm(198, 134, 174, 142, 152, 136)}
    """)

    # 32 - REGALO ENVENENADO: Flork malvado entregando un frasco de poción azul burbujeante
    s["32_regalo_envenenado"] = svg_doc(f"""
      {flork_body(72, 124, 0.9, face="evil")}
      {paw_arm(68, 138, 114, 146, 152, 126)}
      <path d="M 170 78 H 194 L 190 94 C 212 104 218 130 210 150 C 202 166 160 166 152 150 C 144 130 150 104 172 94 Z" fill="{BLUE}"/>
      <circle cx="181" cy="128" r="11" fill="{WHITE}"/>
      <circle cx="177" cy="127" r="2.2" fill="{BLACK}" stroke="none"/>
      <circle cx="185" cy="127" r="2.2" fill="{BLACK}" stroke="none"/>
      <circle cx="181" cy="58" r="6" fill="{BLUE}"/>
    """)

    # 33 - REGALO ESPEJISMO: Flork sosteniendo delante un gran espejo ovalado azul que rebota un ataque
    s["33_regalo_espejismo"] = svg_doc(f"""
      {flork_body(68, 126, 0.88, face="deadpan")}
      {paw_arm(64, 138, 102, 142, 128, 118)}
      <ellipse cx="148" cy="108" rx="23" ry="50" fill="{BLUE}"/>
      <ellipse cx="148" cy="108" rx="15" ry="40" fill="{WHITE}"/>
      <path d="M 228 68 L 166 106 L 226 146 M 208 150 L 228 147 L 218 130" fill="none"/>
    """)

    # 34 - EXPLOSIÓN FINAL: Flork con corona azul saliendo triunfal con brazos arriba de una explosión
    s["34_explosion_final"] = svg_doc(f"""
      <polygon points="130,14 150,50 194,30 176,72 222,86 180,112 206,152 158,142 146,182 122,146 78,168 92,122 42,112 84,84 58,42 106,58" fill="{BLUE}"/>
      {paw_arm(102, 124, 82, 96, 78, 72)}
      {paw_arm(148, 120, 168, 94, 174, 70)}
      {flork_body(124, 128, 0.72, face="evil", hat="crown")}
    """)

    # 35 - REGALO PERDIDO: Flork asomando sobre la mesa mientras esconde un regalo azul debajo
    s["35_regalo_perdido"] = svg_doc(f"""
      {flork_body(90, 82, 0.74, face="evil")}
      <line x1="36" y1="116" x2="224" y2="116" stroke-width="5.4"/>
      <line x1="58" y1="116" x2="58" y2="178"/>
      <line x1="202" y1="116" x2="202" y2="178"/>
      {paw_arm(88, 96, 108, 126, 130, 144)}
      {box3d(154, 148, 0.76, 6, "blue")}
    """)

    # 36 - REGALO SHERLOCK: Flork con gorra de detective acercando una gran lupa azul a un regalo
    s["36_regalo_sherlock"] = svg_doc(f"""
      {flork_body(68, 126, 0.88, face="deadpan", hat="sherlock")}
      {box3d(190, 126, 0.9, 4, "white")}
      {paw_arm(64, 138, 102, 144, 128, 124)}
      <line x1="128" y1="124" x2="142" y2="108" stroke-width="6"/>
      <circle cx="156" cy="92" r="24" fill="{BLUE}"/>
      <circle cx="156" cy="92" r="16" fill="{WHITE}"/>
    """)

    # 38 - INSPECCIÓN FISCAL: Flork con gafas de sol y corbata azul confiscando un regalo de lujo
    s["38_regalo_hacienda"] = svg_doc(f"""
      {flork_body(74, 124, 0.9, face="shades")}
      <polygon points="94,118 86,152 94,164 102,152" fill="{BLUE}" stroke-width="3.8"/>
      {paw_arm(70, 138, 114, 146, 152, 126)}
      {box3d(188, 120, 0.98, -4, "white")}
    """)

    # 39 - DRAMA QUEEN (100% LIMPIO!): Flork suplicando hacia el regalo con dos cascadas azules cayendo HACIA ABAJO al suelo
    s["39_drama_queen"] = svg_doc(f"""
      <ellipse cx="90" cy="176" rx="58" ry="8" fill="{BLUE}"/>
      {flork_body(78, 124, 0.88, tilt=-6, face="laugh")}
      <!-- Cascadas de lágrimas azules cayendo claramente desde los ojos hacia el charco del suelo -->
      <path d="M 84 94 C 66 106, 58 138, 60 172" stroke="{BLUE}" stroke-width="7.5" fill="none"/>
      <path d="M 114 90 C 128 106, 132 138, 126 172" stroke="{BLUE}" stroke-width="7.5" fill="none"/>
      {paw_arm(76, 134, 118, 132, 154, 116)}
      {paw_arm(86, 146, 124, 148, 156, 134)}
      {box3d(196, 128, 0.88, 4, "white")}
    """)

    # 40 - REGALO BÁSCULA: Flork sosteniendo caja enorme ligera arriba y cajita de 100KG hundiéndole el otro brazo
    s["40_regalo_bascula"] = svg_doc(f"""
      {paw_arm(104, 118, 78, 102, 58, 84)}
      {paw_arm(148, 122, 174, 136, 194, 152)}
      {flork_body(122, 124, 0.84, tilt=8, face="nervous")}
      {box3d(54, 64, 0.82, -10, "white")}
      {box3d(198, 156, 0.52, 6, "blue")}
    """)

    # 41 - REGALO MATCH: Flork sonriendo haciendo swipe con su brazo largo en un móvil con regalo y corazón azul
    s["41_regalo_tinder"] = svg_doc(f"""
      {flork_body(68, 126, 0.88, face="laugh")}
      <rect x="148" y="40" width="74" height="124" rx="12" fill="{WHITE}"/>
      {box3d(185, 92, 0.66, 5, "blue")}
      <path d="M 185 148 C 173 136 177 124 185 132 C 193 124 197 136 185 148 Z" fill="{BLUE}" stroke-width="3.6"/>
      {paw_arm(64, 138, 110, 146, 156, 122)}
    """)

    # 42 - REGALO KARMA: Tres Florks robándose regalos en cadena
    s["42_regalo_karma"] = svg_doc(f"""
      <path d="M 58 46 Q 130 14 202 46 M 188 34 L 204 47 L 184 52" fill="none"/>
      {flork_body(46, 136, 0.58, face="evil")}
      {paw_arm(46, 144, 66, 148, 82, 138)}
      {box3d(92, 136, 0.5, -6, "blue")}
      {flork_body(128, 136, 0.58, face="smile")}
      {paw_arm(128, 144, 148, 148, 164, 138)}
      {box3d(174, 136, 0.5, -6, "white")}
      {flork_body(212, 136, 0.58, face="nervous")}
    """)

    # 43 - GUARDAESPALDAS: Flork con gafas y corbata azul protegiendo un regalo y señalando a otro Flork
    s["43_guardaespaldas"] = svg_doc(f"""
      {box3d(42, 144, 0.62, 0, "white")}
      {paw_arm(134, 124, 160, 118, 182, 114)}
      {flork_body(110, 124, 0.84, face="shades")}
      <polygon points="128,118 121,148 128,158 135,148" fill="{BLUE}" stroke-width="3.6"/>
      {paw_arm(94, 136, 72, 144, 56, 140)}
      {flork_body(218, 132, 0.64, flip=True, face="nervous")}
    """)

    # 44 - SUBASTA DE PIROPOS: Flork con corona abrazando su regalo entre corazones azules
    s["44_subasta_peloteo"] = svg_doc(f"""
      {flork_body(112, 126, 0.9, face="smile", hat="crown")}
      {box3d(176, 130, 0.76, 6, "white")}
      {paw_arm(106, 138, 136, 146, 162, 134)}
      <path d="M 48 76 C 34 62 40 46 48 56 C 56 46 62 62 48 76 Z" fill="{BLUE}" stroke-width="3.8"/>
      <path d="M 210 76 C 196 62 202 46 210 56 C 218 46 224 62 210 76 Z" fill="{BLUE}" stroke-width="3.8"/>
    """)

    # 45 - PIEDRA, PAPEL O ROBO: Dos Florks enfrentados en duelo con el regalo azul en juego
    s["45_piedra_papel_robo"] = svg_doc(f"""
      {flork_body(52, 126, 0.8, face="evil")}
      {flork_body(208, 126, 0.8, flip=True, face="evil")}
      {paw_arm(52, 136, 82, 124, 108, 108)}
      {paw_arm(208, 136, 178, 124, 152, 108)}
      {box3d(130, 152, 0.68, 0, "blue")}
    """)

    # 48 - REGALO MIMO: Flork con boina francesa azul tocando con ambas manos las paredes de su caja invisible
    s["48_regalo_mimo"] = svg_doc(f"""
      <rect x="56" y="24" width="148" height="152" rx="6" stroke="{BLUE}" stroke-width="4.5" stroke-dasharray="9 7"/>
      {paw_arm(148, 122, 174, 114, 196, 102)}
      {flork_body(122, 124, 0.84, face="deadpan", hat="beret")}
      {paw_arm(102, 132, 78, 122, 64, 106)}
    """)

    # 49 - VER EL FUTURO: Flork místico pasando sus manos sobre una bola de cristal con cartas azules
    s["49_ver_el_futuro"] = svg_doc(f"""
      {paw_arm(96, 118, 136, 92, 168, 76)}
      {flork_body(72, 124, 0.88, face="evil")}
      {paw_arm(68, 138, 112, 132, 142, 114)}
      <polygon points="150,170 208,170 196,150 162,150" fill="{BLUE}"/>
      <circle cx="179" cy="118" r="35" fill="{WHITE}"/>
      <rect x="162" y="102" width="15" height="24" rx="2" fill="{BLUE}" transform="rotate(-10 169 114)"/>
      <rect x="179" y="100" width="15" height="24" rx="2" fill="{BLUE}" transform="rotate(10 186 112)"/>
    """)

    # 50 - REGALO KAMIKAZE: Flork travieso escondiendo dos regalos detrás de su espalda
    s["50_regalo_kamikaze"] = svg_doc(f"""
      {box3d(52, 134, 0.72, -14, "blue")}
      {box3d(204, 134, 0.72, 14, "white")}
      {flork_body(124, 124, 0.92, face="evil")}
    """)

    # 51 - PÁNICO EN EL TITANIC (100% LIMPIO SIN SOLAPES!): Dos Florks bien separados sobre tabla en olas azules con regalo en proa
    s["51_panico_titanic"] = svg_doc(f"""
      {flork_body(82, 108, 0.68, face="nervous")}
      {paw_arm(82, 116, 108, 116, 126, 112)}
      {flork_body(146, 104, 0.72, face="laugh")}
      {paw_arm(146, 114, 174, 104, 196, 94)}
      {box3d(208, 92, 0.58, 8, "blue")}
      <rect x="44" y="142" width="174" height="12" rx="4" fill="{WHITE}"/>
      <path d="M 26 166 Q 50 150 74 166 Q 98 182 122 166 Q 146 150 170 166 Q 194 182 222 166" fill="{BLUE}"/>
    """)

    # 52 - MODO ESTATUA (100% LIMPIO!): Flork inmóvil en pose solemne sobre pedestal azul con mosca delante del morro
    s["52_regalo_estatua"] = svg_doc(f"""
      {flork_body(118, 104, 0.84, face="deadpan")}
      {paw_arm(104, 116, 124, 122, 142, 110)}
      <rect x="66" y="154" width="118" height="22" rx="4" fill="{BLUE}"/>
      <!-- Mosca con alitas zumbando frente al morro -->
      <path d="M 192 66 C 206 58 210 82 194 78" stroke-width="2.6" stroke-dasharray="4 4"/>
      <ellipse cx="186" cy="73" rx="4" ry="6" fill="{WHITE}" stroke-width="2.6"/>
      <circle cx="188" cy="79" r="4.2" fill="{BLACK}" stroke="none"/>
    """)

    # 53 - EL ARBITRAJE: Flork árbitro con silbato y brazo largo alzando tarjeta azul
    s["53_regalo_impostor"] = svg_doc(f"""
      {flork_body(92, 126, 0.9, face="evil")}
      {paw_arm(90, 138, 138, 126, 174, 88)}
      <g transform="translate(182,62) rotate(12)">
        <rect x="-18" y="-26" width="36" height="50" rx="4" fill="{BLUE}"/>
      </g>
    """)

    # 54 - CARTA EN BLANCO
    s["54_carta_en_blanco"] = svg_doc(f"""
      <path d="M 32 42 V 26 H 48 M 212 26 H 228 V 42 M 32 153 V 169 H 48 M 212 169 H 228 V 153"
            stroke="{BLUE}" stroke-width="2.0" opacity="0.35"/>
    """, wobble=False)

    return s


def update_dataset():
    json_path = DATOS_DIR / "cartas.json"
    data = json.loads(json_path.read_text(encoding="utf-8"))
    keep_set = set(KEEP_NANO_BANANA)
    for card in data["cards"]:
        cid = card["id"]
        card["artwork"] = f"ilustraciones/{cid}.png" if cid in keep_set else f"ilustraciones/{cid}.svg"
    json_str = json.dumps(data, ensure_ascii=False, indent=2)
    json_path.write_text(json_str, encoding="utf-8")
    (DATOS_DIR / "cartas.js").write_text(
        f"window.AMIGO_INSERVIBLE_DATA = {json_str};\n", encoding="utf-8"
    )
    print("Dataset actualizado: 10 mejores PNGs de Nano Banana + 44 SVGs limpios con brazos curvos estilo Nano Banana.")


def main():
    process_kept_nano_banana()
    svgs = build_clean_44_svgs()
    for cid, content in svgs.items():
        (ILUS_DIR / f"{cid}.svg").write_text(content, encoding="utf-8")
    print(f"Generadas {len(svgs)} ilustraciones SVG limpias sin solapes.")
    update_dataset()


if __name__ == "__main__":
    main()
