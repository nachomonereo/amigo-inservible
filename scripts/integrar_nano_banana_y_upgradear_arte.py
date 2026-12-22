# -*- coding: utf-8 -*-
"""
Integra las 12 ilustraciones generadas con Nano Banana (limpiando márgenes y blanco puro #FFFFFF)
y actualiza las 41 ilustraciones restantes con el mismo grosor de rotulador orgánico, cajas 3D
y personajes Flork expresivos de cuerpo entero para una cohesión visual 10/10 en todo el mazo.
"""
import json
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
ILUS_DIR = ROOT / "ilustraciones"
DATOS_DIR = ROOT / "datos"
BRAIN_DIR = Path(r"C:\Users\nacho\.gemini\antigravity\brain\097c48ff-9c74-4e52-b796-9e647ac21872")

BLACK = "#141414"
ORANGE = "#F37021"  # Copic YR68
BLUE = "#0066CC"    # Copic FB2
WHITE = "#FFFFFF"

NANO_BANANA_FILES = {
    "01_regalo_minion": "01_regalo_minion_1797955703958.jpg",
    "02_regalo_equilibrista": "02_regalo_equilibrista_1797955717145.jpg",
    "03_va_a_ser_que_no": "03_va_a_ser_que_no_1797955734366.jpg",
    "10_regalo_caducado": "10_regalo_caducado_1797955699995.jpg",
    "11_regalo_bumeran": "11_regalo_bumeran_1797955724616.jpg",
    "19_regalo_duplicado": "19_regalo_duplicado_1797955709687.jpg",
    "21_intercambio_almas": "21_intercambio_almas_1797955730685.jpg",
    "28_regalo_cegato": "28_regalo_cegato_1797955708275.jpg",
    "29_regalo_pokemon": "29_regalo_pokemon_1797955724299.jpg",
    "37_amazon_prime": "37_amazon_prime_1797955707788.jpg",
    "46_regalo_siesta": "46_regalo_siesta_1797955706100.jpg",
    "47_robin_hood": "47_robin_hood_1797955721731.jpg",
}


def process_nano_banana_image(src_path: Path, dest_path: Path):
    """Limpia el fondo a blanco puro #FFFFFF, recorta márgenes muertos excesivos y optimiza tamaño."""
    img = Image.open(src_path).convert("RGB")
    px = img.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if r > 242 and g > 242 and b > 242:
                px[x, y] = (255, 255, 255)

    bg = Image.new("RGB", img.size, (255, 255, 255))
    diff = ImageChops.difference(img, bg)
    bbox = diff.getbbox()
    if bbox:
        pad = 36
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(w, bbox[2] + pad)
        y1 = min(h, bbox[3] + pad)
        img = img.crop((x0, y0, x1, y1))

    img.thumbnail((680, 520), Image.Resampling.LANCZOS)
    img.save(dest_path, format="PNG", optimize=True)


# ==============================================================================
# BLOQUES EXPRESIVOS ESTILO NANO BANANA / FLORK DE CUERPO ENTERO (TRAZO GRUESO)
# ==============================================================================
def box3d(x, y, s=1.0, fill=ORANGE, ribbon=WHITE, tilt=0):
    """Caja de regalo 3D isométrica idéntica al estilo de las cartas Nano Banana."""
    return f"""<g transform="translate({x},{y}) rotate({tilt}) scale({s})">
      <!-- Caras 3D -->
      <polygon points="0,-24 32,-12 0,0 -32,-12" fill="{fill}" stroke="{BLACK}" stroke-width="4.2" stroke-linejoin="round"/>
      <polygon points="-32,-12 0,0 0,34 -32,20" fill="{fill}" stroke="{BLACK}" stroke-width="4.2" stroke-linejoin="round"/>
      <polygon points="32,-12 0,0 0,34 32,20" fill="{fill}" stroke="{BLACK}" stroke-width="4.2" stroke-linejoin="round"/>
      <!-- Cintas cruzadas -->
      <path d="M -16,-18 L 16,-6 V 27 M 16,-18 L -16,-6 V 27" fill="none" stroke="{BLACK}" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Lazo doble orgánico arriba -->
      <path d="M 0,-13 C -18,-34 -28,-16 -3,-12 C -22,-8 -14,2 0,-12 C 14,2 22,-8 3,-12 C 28,-16 18,-34 0,-13 Z"
            fill="{fill if ribbon != WHITE else ORANGE}" stroke="{BLACK}" stroke-width="3.8" stroke-linejoin="round"/>
    </g>"""


def comic_flork(
    x=135,
    y=118,
    s=1.0,
    flip=False,
    eyes="deadpan",
    mouth="flat",
    legs="stand",
    arms="forward",
):
    """Personaje Flork de cuerpo entero con grosor y expresividad Nano Banana."""
    sx = -s if flip else s
    p = [f'<g transform="translate({x},{y}) scale({sx},{s})">']

    # Piernas cómicas
    if legs == "stand":
        p.append(
            f'<path d="M -18 42 L -20 66 M -26 66 H -13 M 16 42 L 18 66 M 12 66 H 25" '
            f'fill="none" stroke="{BLACK}" stroke-width="4.4" stroke-linecap="round"/>'
        )
    elif legs == "run":
        p.append(
            f'<path d="M -18 40 L -38 56 L -28 66 M 16 40 L 36 58 L 44 50" '
            f'fill="none" stroke="{BLACK}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    elif legs == "shake":
        p.append(
            f'<path d="M -18 42 L -26 54 L -16 66 H -28 M 16 42 L 24 54 L 14 66 H 26" '
            f'fill="none" stroke="{BLACK}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>'
        )
        p.append(f'<path d="M -36 50 Q -40 56 -35 62 M 34 50 Q 38 56 33 62" fill="none" stroke="{BLACK}" stroke-width="2.6" stroke-linecap="round"/>')

    # Cuerpo cerrado tipo patata/calcetín Flork
    p.append(
        f'<path d="M -36 36 C -38 -12, -26 -48, 12 -50 C 40 -51, 56 -38, 56 -26 C 56 -16, 40 -14, 34 -13 C 38 6, 40 24, 36 38 C 18 44, -18 44, -36 36 Z" '
        f'fill="{WHITE}" stroke="{BLACK}" stroke-width="4.5" stroke-linejoin="round"/>'
    )

    # Ojos expresivos
    if eyes == "deadpan":
        p.append(
            f'<line x1="6" y1="-33" x2="20" y2="-33" stroke="{BLACK}" stroke-width="3.6" stroke-linecap="round"/>'
            f'<line x1="30" y1="-33" x2="44" y2="-33" stroke="{BLACK}" stroke-width="3.6" stroke-linecap="round"/>'
            f'<circle cx="13" cy="-30" r="3.2" fill="{BLACK}"/>'
            f'<circle cx="37" cy="-30" r="3.2" fill="{BLACK}"/>'
        )
    elif eyes == "dots":
        p.append(f'<circle cx="13" cy="-31" r="3.4" fill="{BLACK}"/><circle cx="38" cy="-32" r="3.4" fill="{BLACK}"/>')
    elif eyes == "evil":
        p.append(
            f'<path d="M 6 -36 L 20 -31 M 44 -36 L 30 -31" stroke="{BLACK}" stroke-width="3.6" stroke-linecap="round"/>'
            f'<circle cx="14" cy="-29" r="3.2" fill="{BLACK}"/><circle cx="36" cy="-29" r="3.2" fill="{BLACK}"/>'
        )
    elif eyes == "dizzy":
        p.append(
            f'<path d="M 8 -36 L 18 -26 M 18 -36 L 8 -26 M 32 -36 L 42 -26 M 42 -36 L 32 -26" stroke="{BLACK}" stroke-width="3.4" stroke-linecap="round"/>'
        )
    elif eyes == "hearts":
        p.append(
            f'<path d="M 13 -25 C 4 -32 7 -41 13 -35 C 19 -41 22 -32 13 -25 Z" fill="{ORANGE}"/>'
            f'<path d="M 37 -25 C 28 -32 31 -41 37 -35 C 43 -41 46 -32 37 -25 Z" fill="{ORANGE}"/>'
        )
    elif eyes == "shades":
        p.append(
            f'<rect x="4" y="-38" width="20" height="12" rx="3" fill="{BLACK}"/>'
            f'<rect x="28" y="-38" width="20" height="12" rx="3" fill="{BLACK}"/>'
            f'<line x1="-8" y1="-33" x2="48" y2="-33" stroke="{BLACK}" stroke-width="3.4"/>'
        )

    # Bocas cómicas
    if mouth == "flat":
        p.append(f'<path d="M -2 -18 Q 22 -19 46 -17" fill="none" stroke="{BLACK}" stroke-width="3.8" stroke-linecap="round"/>')
    elif mouth == "wavy":
        p.append(f'<path d="M 4 -17 Q 11 -23 18 -17 T 32 -17 T 44 -17" fill="none" stroke="{BLACK}" stroke-width="3.8" stroke-linecap="round"/>')
    elif mouth == "grin":
        p.append(f'<path d="M 6 -20 C 12 -6, 36 -6, 42 -20 Z" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.6" stroke-linejoin="round"/>')
    elif mouth == "open":
        p.append(f'<ellipse cx="28" cy="-17" rx="8" ry="6" fill="{BLACK}"/>')

    # Brazos con manitas expresivas
    if arms == "forward":
        p.append(
            f'<path d="M 10 2 Q 38 10 58 -2 M 58 -2 L 65 -7 M 58 -2 L 67 -1 M 58 -2 L 64 5 '
            f'M 28 12 Q 48 18 62 10" fill="none" stroke="{BLACK}" stroke-width="4.2" stroke-linecap="round"/>'
        )
    elif arms == "up":
        p.append(
            f'<path d="M -22 -2 L -44 -34 M -44 -34 L -51 -40 M -44 -34 L -45 -43 M -44 -34 L -37 -41 '
            f'M 32 -4 L 54 -36 M 54 -36 L 49 -44 M 54 -36 L 57 -44 M 54 -36 L 62 -39" '
            f'fill="none" stroke="{BLACK}" stroke-width="4.2" stroke-linecap="round"/>'
        )
    elif arms == "hips":
        p.append(
            f'<path d="M -32 2 L -50 14 L -34 24 M 36 2 L 52 14 L 36 24" '
            f'fill="none" stroke="{BLACK}" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    elif arms == "tied":
        p.append(
            f'<path d="M -24 4 L -46 16" stroke="{BLACK}" stroke-width="4.2" stroke-linecap="round"/>'
            f'<path d="M -52 8 L -40 24 M -40 8 L -52 24" stroke="{ORANGE}" stroke-width="4.4" stroke-linecap="round"/>'
        )

    p.append("</g>")
    return "\n".join(p)


def wrap_comic_svg(inner: str, title: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 200">
  <!-- {title} | Ilustración cómica minimalista estilo Flork / Nano Banana -->
  <defs>
    <filter id="handdrawn" x="-5%" y="-5%" width="110%" height="110%">
      <feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" result="noise"/>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="1.6" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
  </defs>
  <g filter="url(#handdrawn)">
    {inner}
  </g>
</svg>
"""


UPGRADED_SCENES = {
    "04_regalo_gloton": (
        comic_flork(76, 126, s=0.72, eyes="hearts", mouth="grin", legs="stand", arms="forward")
        + box3d(188, 102, s=1.85, fill=ORANGE, tilt=-5)
    ),
    "05_regalo_kilimanjaro": (
        box3d(96, 146, s=0.82, fill=WHITE, tilt=-6)
        + box3d(178, 146, s=0.85, fill=ORANGE, tilt=5)
        + box3d(138, 104, s=0.8, fill=WHITE, tilt=3)
        + comic_flork(136, 48, s=0.46, eyes="dots", mouth="grin", legs="stand", arms="up")
        + f'<path d="M 164 68 V 22 L 194 32 L 164 42" fill="{ORANGE}" stroke="{BLACK}" stroke-width="3.8" stroke-linejoin="round"/>'
    ),
    "06_regalo_espia": (
        f'<polygon points="74,108 140,86 206,108 206,172 74,172" fill="{WHITE}" stroke="{BLACK}" stroke-width="4.4" stroke-linejoin="round"/>'
        + f'<polygon points="68,96 140,70 212,92 140,112" fill="{WHITE}" stroke="{BLACK}" stroke-width="4.4" stroke-linejoin="round"/>'
        + f'<rect x="106" y="96" width="30" height="14" rx="4" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>'
        + f'<rect x="144" y="96" width="30" height="14" rx="4" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>'
        + f'<line x1="136" y1="102" x2="144" y2="102" stroke="{BLACK}" stroke-width="3.6"/>'
    ),
    "07_regalo_infinito": (
        f'<path d="M 78 106 C 32 56, 32 156, 78 106 C 124 56, 156 156, 202 106 C 248 56, 248 156, 202 106 C 156 56, 124 156, 78 106 Z" fill="none" stroke="{BLACK}" stroke-width="5" stroke-linecap="round"/>'
        + comic_flork(86, 102, s=0.52, eyes="dizzy", mouth="wavy", legs="run", arms="up")
        + box3d(198, 102, s=0.68, fill=ORANGE, tilt=14)
    ),
    "08_regalo_360": (
        f'<circle cx="172" cy="102" r="48" fill="{ORANGE}" stroke="{BLACK}" stroke-width="4.5"/>'
        + f'<path d="M 124 102 H 220 M 172 54 V 150" stroke="{BLACK}" stroke-width="4.5"/>'
        + comic_flork(78, 118, s=0.68, flip=True, eyes="dots", mouth="open", legs="run", arms="up")
        + f'<path d="M 226 78 Q 242 102 228 128" fill="none" stroke="{BLACK}" stroke-width="3.5" stroke-linecap="round"/>'
    ),
    "09_regalo_marty_mcfly": (
        comic_flork(148, 98, s=0.72, flip=True, eyes="shades", mouth="grin", legs="stand", arms="forward")
        + f'<rect x="92" y="148" width="112" height="12" rx="6" fill="{BLUE}" stroke="{BLACK}" stroke-width="4"/>'
        + f'<path d="M 196 66 L 222 52 L 210 76 L 236 66" fill="none" stroke="{BLUE}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        + box3d(84, 96, s=0.62, fill=WHITE, tilt=-12)
    ),
    "12_regalo_del_chavo": (
        comic_flork(92, 126, s=0.62, flip=True, eyes="dots", mouth="open", legs="run", arms="forward")
        + comic_flork(204, 126, s=0.62, flip=True, eyes="deadpan", mouth="flat", legs="run", arms="forward")
        + box3d(144, 112, s=0.65, fill=ORANGE, tilt=-15)
        + f'<path d="M 214 48 H 72 M 72 48 L 94 32 M 72 48 L 94 64" fill="none" stroke="{ORANGE}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "13_regalo_manos_atadas": (
        comic_flork(104, 118, s=0.82, eyes="evil", mouth="grin", legs="stand", arms="tied")
        + box3d(194, 106, s=0.88, fill=ORANGE, tilt=-14)
    ),
    "14_regalo_rapero": (
        comic_flork(124, 120, s=0.84, eyes="shades", mouth="open", legs="stand", arms="forward")
        + f'<path d="M 96 76 C 102 54, 152 54, 158 74 Z" fill="{ORANGE}" stroke="{BLACK}" stroke-width="4"/>'
        + f'<path d="M 102 74 L 72 78" stroke="{BLACK}" stroke-width="5" stroke-linecap="round"/>'
        + f'<g transform="translate(204,108) rotate(22)"><rect x="-5" y="0" width="10" height="28" rx="3" fill="{BLACK}"/><circle cx="0" cy="-7" r="10" fill="{ORANGE}" stroke="{BLACK}" stroke-width="3.8"/></g>'
    ),
    "15_regalo_del_mesias": (
        f'<ellipse cx="140" cy="34" rx="28" ry="8" fill="none" stroke="{ORANGE}" stroke-width="4.5"/>'
        + comic_flork(136, 122, s=0.78, eyes="deadpan", mouth="flat", legs="stand", arms="up")
        + box3d(58, 76, s=0.55, fill=ORANGE, tilt=-14)
        + box3d(222, 76, s=0.55, fill=ORANGE, tilt=14)
    ),
    "16_regalo_cuantico": (
        box3d(140, 126, s=1.25, fill=ORANGE)
        + f'<path d="M 114 96 C 114 54, 166 54, 166 96" fill="{WHITE}" stroke="{BLACK}" stroke-width="4.4"/>'
        + f'<polygon points="116,68 108,46 128,58" fill="{WHITE}" stroke="{BLACK}" stroke-width="4" stroke-linejoin="round"/>'
        + f'<polygon points="164,68 172,46 152,58" fill="{WHITE}" stroke="{BLACK}" stroke-width="4" stroke-linejoin="round"/>'
        + f'<circle cx="127" cy="78" r="3.2" fill="{BLACK}"/><circle cx="140" cy="74" r="3.2" fill="{BLACK}"/><circle cx="153" cy="78" r="3.2" fill="{BLACK}"/>'
    ),
    "17_regalo_congelado": (
        f'<rect x="78" y="34" width="124" height="134" rx="14" fill="{WHITE}" stroke="{BLUE}" stroke-width="5"/>'
        + comic_flork(134, 112, s=0.68, eyes="dots", mouth="wavy", legs="shake", arms="hips")
        + f'<path d="M 94 50 L 116 50 M 94 60 L 106 60 M 166 152 L 188 152" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>'
    ),
    "18_regalo_mudo": (
        comic_flork(136, 118, s=0.88, eyes="dots", mouth="flat", legs="shake", arms="hips")
        + f'<rect x="136" y="92" width="44" height="13" rx="2" transform="rotate(22 158 98)" fill="{ORANGE}" stroke="{BLACK}" stroke-width="3.2"/>'
        + f'<rect x="136" y="92" width="44" height="13" rx="2" transform="rotate(-22 158 98)" fill="{ORANGE}" stroke="{BLACK}" stroke-width="3.2"/>'
    ),
    "20_regalo_bling": (
        comic_flork(108, 120, s=0.82, eyes="shades", mouth="grin", legs="stand", arms="forward")
        + box3d(196, 108, s=0.88, fill=ORANGE, tilt=8)
        + f'<path d="M 196 40 L 201 52 L 214 57 L 201 62 L 196 74 L 191 62 L 178 57 L 191 52 Z" fill="{ORANGE}" stroke="{BLACK}" stroke-width="2.5"/>'
        + f'<path d="M 238 82 L 241 90 L 249 93 L 241 96 L 238 104 L 235 96 L 227 93 L 235 90 Z" fill="{ORANGE}"/>'
    ),
    "22_regalo_descarto": (
        comic_flork(182, 120, s=0.78, flip=True, eyes="evil", mouth="grin", legs="stand", arms="forward")
        + f'<g transform="translate(96,104) rotate(-16)"><rect x="-18" y="-28" width="36" height="54" rx="5" fill="{BLUE}" stroke="{BLACK}" stroke-width="4"/></g>'
        + f'<g transform="translate(114,102) rotate(6)"><rect x="-18" y="-28" width="36" height="54" rx="5" fill="{WHITE}" stroke="{BLACK}" stroke-width="4"/></g>'
    ),
    "23_regalo_alcoholico": (
        comic_flork(108, 120, s=0.82, eyes="evil", mouth="grin", legs="stand", arms="forward")
        + f'<g transform="translate(198,104) rotate(10)"><polygon points="-20,-28 20,-28 13,26 -13,26" fill="{WHITE}" stroke="{BLACK}" stroke-width="4.2" stroke-linejoin="round"/><polygon points="-15,-8 15,-8 11,22 -11,22" fill="{ORANGE}"/></g>'
    ),
    "24_regalo_generalisimo": (
        comic_flork(88, 124, s=0.76, eyes="evil", mouth="open", legs="stand", arms="forward")
        + box3d(194, 122, s=0.82, fill=ORANGE, tilt=8)
        + f'<path d="M 68 48 H 212 M 212 48 L 190 32 M 212 48 L 190 64" fill="none" stroke="{ORANGE}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "25_bomba_contrarreloj": (
        f'<path d="M 122 146 L 106 172 H 94 M 154 146 L 172 172 H 184" fill="none" stroke="{BLACK}" stroke-width="4.5" stroke-linecap="round"/>'
        + f'<circle cx="138" cy="108" r="46" fill="{BLACK}"/>'
        + f'<circle cx="124" cy="98" r="6" fill="{WHITE}"/><circle cx="152" cy="98" r="6" fill="{WHITE}"/>'
        + f'<path d="M 122 122 Q 130 114 138 122 T 154 122" fill="none" stroke="{WHITE}" stroke-width="3.8" stroke-linecap="round"/>'
        + f'<path d="M 168 70 Q 188 42 206 52" fill="none" stroke="{BLACK}" stroke-width="4.5" stroke-linecap="round"/>'
        + f'<polygon points="212,34 217,47 230,50 219,58 222,71 211,63 199,70 203,57 193,48 206,46" fill="{ORANGE}" stroke="{BLACK}" stroke-width="2.6"/>'
    ),
    "26_regalo_festivo": (
        comic_flork(134, 126, s=0.8, eyes="deadpan", mouth="flat", legs="stand", arms="hips")
        + f'<polygon points="108,80 144,28 176,82" fill="{ORANGE}" stroke="{BLACK}" stroke-width="4.2" stroke-linejoin="round"/>'
        + f'<circle cx="144" cy="24" r="8" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.8"/>'
        + f'<path d="M 96 116 Q 140 134 180 112 M 98 136 Q 140 152 178 134" fill="none" stroke="{BLACK}" stroke-width="3.8"/>'
        + f'<circle cx="116" cy="124" r="5" fill="{ORANGE}" stroke="{BLACK}" stroke-width="2.5"/><circle cx="156" cy="122" r="5" fill="{ORANGE}" stroke="{BLACK}" stroke-width="2.5"/>'
    ),
    "27_sevilla_roma": (
        f'<path d="M 122 62 V 122 H 158 V 164 M 122 122 V 164" fill="none" stroke="{BLACK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        + box3d(142, 98, s=0.58, fill=ORANGE)
        + comic_flork(58, 118, s=0.58, eyes="evil", mouth="open", legs="run", arms="forward")
        + comic_flork(222, 118, s=0.58, flip=True, eyes="evil", mouth="open", legs="run", arms="forward")
    ),
    "30_regalo_wallapop": (
        comic_flork(118, 118, s=0.84, eyes="shades", mouth="grin", legs="stand", arms="forward")
        + box3d(198, 112, s=0.8, fill=ORANGE, tilt=6)
        + f'<polygon points="214,68 248,68 248,94 214,94 202,81" fill="{ORANGE}" stroke="{BLACK}" stroke-width="3.6" stroke-linejoin="round"/>'
    ),
    "31_regalo_generacional": (
        comic_flork(78, 138, s=0.5, eyes="dots", mouth="grin", legs="stand", arms="forward")
        + comic_flork(202, 116, s=0.86, flip=True, eyes="deadpan", mouth="flat", legs="stand", arms="forward")
        + f'<path d="M 234 124 V 174 M 234 124 C 234 112, 248 112, 248 124" fill="none" stroke="{BLACK}" stroke-width="4.2" stroke-linecap="round"/>'
        + box3d(136, 126, s=0.68, fill=ORANGE)
    ),
    "32_regalo_envenenado": (
        comic_flork(124, 118, s=0.82, eyes="evil", mouth="grin", legs="stand", arms="forward")
        + box3d(206, 114, s=0.72, fill=WHITE, tilt=8)
        + f'<path d="M 56 96 H 72 V 110 L 86 144 C 88 156, 40 156, 42 144 L 56 110 Z" fill="{ORANGE}" stroke="{BLACK}" stroke-width="4" stroke-linejoin="round"/>'
    ),
    "33_regalo_espejismo": (
        comic_flork(194, 120, s=0.78, flip=True, eyes="deadpan", mouth="flat", legs="stand", arms="hips")
        + f'<rect x="128" y="48" width="18" height="114" rx="9" fill="{BLUE}" stroke="{BLACK}" stroke-width="4.2"/>'
        + f'<path d="M 48 76 L 120 100 L 50 130 M 50 130 L 68 134 M 50 130 L 60 114" fill="none" stroke="{BLACK}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "34_explosion_final": (
        f'<polygon points="140,22 158,54 196,38 182,74 222,86 188,110 212,144 170,138 156,172 140,142 124,172 110,138 68,144 92,110 58,86 98,74 84,38 122,54" fill="{ORANGE}" stroke="{BLACK}" stroke-width="4.2" stroke-linejoin="round"/>'
        + box3d(140, 108, s=0.82, fill=WHITE)
    ),
    "35_regalo_perdido": (
        f'<path d="M 48 78 H 232 M 68 78 V 168 M 212 78 V 168" fill="none" stroke="{BLACK}" stroke-width="5.2" stroke-linecap="round"/>'
        + comic_flork(118, 134, s=0.56, eyes="evil", mouth="grin", legs="stand", arms="forward")
        + box3d(172, 138, s=0.66, fill=BLUE)
    ),
    "36_regalo_sherlock": (
        comic_flork(96, 122, s=0.78, eyes="dots", mouth="flat", legs="stand", arms="forward")
        + box3d(202, 122, s=0.78, fill=WHITE, tilt=6)
        + f'<circle cx="152" cy="92" r="28" fill="{BLUE}" fill-opacity="0.25" stroke="{BLUE}" stroke-width="5"/>'
        + f'<line x1="132" y1="112" x2="114" y2="130" stroke="{BLACK}" stroke-width="5.5" stroke-linecap="round"/>'
    ),
    "38_regalo_hacienda": (
        comic_flork(106, 118, s=0.84, eyes="deadpan", mouth="flat", legs="stand", arms="forward")
        + f'<polygon points="122,106 132,140 122,150 112,140" fill="{ORANGE}" stroke="{BLACK}" stroke-width="3"/>'
        + box3d(200, 114, s=0.82, fill=ORANGE, tilt=-8)
    ),
    "39_drama_queen": (
        comic_flork(118, 124, s=0.82, eyes="dots", mouth="wavy", legs="shake", arms="up")
        + f'<path d="M 128 96 Q 92 112 76 154 M 150 96 Q 186 112 204 154" fill="none" stroke="{BLUE}" stroke-width="6" stroke-linecap="round"/>'
    ),
    "40_regalo_bascula": (
        f'<path d="M 140 72 V 166 M 106 166 H 174 M 62 84 L 218 124" fill="none" stroke="{BLACK}" stroke-width="5" stroke-linecap="round"/>'
        + comic_flork(66, 48, s=0.46, eyes="dots", mouth="open", legs="run", arms="up")
        + box3d(212, 140, s=0.92, fill=ORANGE)
    ),
    "41_regalo_tinder": (
        comic_flork(96, 122, s=0.78, eyes="hearts", mouth="grin", legs="stand", arms="forward")
        + f'<rect x="158" y="42" width="76" height="122" rx="12" fill="{WHITE}" stroke="{BLACK}" stroke-width="4.5"/>'
        + box3d(196, 104, s=0.62, fill=ORANGE)
    ),
    "42_regalo_karma": (
        comic_flork(84, 124, s=0.66, eyes="evil", mouth="grin", legs="stand", arms="forward")
        + comic_flork(196, 124, s=0.66, eyes="evil", mouth="grin", legs="stand", arms="forward")
        + f'<path d="M 96 58 Q 140 26 186 58 M 172 58 L 188 58 L 182 44" fill="none" stroke="{BLUE}" stroke-width="4.8" stroke-linecap="round" stroke-linejoin="round"/>'
        + box3d(140, 122, s=0.64, fill=BLUE)
    ),
    "43_guardaespaldas": (
        comic_flork(166, 116, s=0.88, flip=True, eyes="shades", mouth="flat", legs="stand", arms="hips")
        + f'<polygon points="152,106 160,136 152,146 144,136" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.8"/>'
        + box3d(82, 134, s=0.72, fill=WHITE)
    ),
    "44_subasta_peloteo": (
        comic_flork(178, 118, s=0.82, flip=True, eyes="deadpan", mouth="grin", legs="stand", arms="hips")
        + f'<path d="M 74 96 C 58 80 66 64 78 76 C 90 64 98 80 74 96 Z" fill="{ORANGE}" stroke="{BLACK}" stroke-width="3"/>'
        + f'<path d="M 106 128 C 92 114 98 100 110 110 C 122 100 128 114 106 128 Z" fill="{ORANGE}" stroke="{BLACK}" stroke-width="3"/>'
    ),
    "45_piedra_papel_robo": (
        f'<circle cx="78" cy="80" r="15" fill="none" stroke="{BLACK}" stroke-width="4.5"/>'
        + f'<circle cx="78" cy="122" r="15" fill="none" stroke="{BLACK}" stroke-width="4.5"/>'
        + f'<path d="M 92 88 L 154 118 M 92 114 L 154 84" stroke="{BLACK}" stroke-width="5" stroke-linecap="round"/>'
        + box3d(206, 104, s=0.85, fill=ORANGE)
    ),
    "48_regalo_mimo": (
        f'<rect x="74" y="26" width="132" height="152" rx="8" fill="none" stroke="{BLUE}" stroke-width="4.5" stroke-dasharray="10 8"/>'
        + comic_flork(136, 118, s=0.76, eyes="dots", mouth="wavy", legs="stand", arms="up")
    ),
    "49_ver_el_futuro": (
        comic_flork(108, 122, s=0.82, eyes="deadpan", mouth="flat", legs="stand", arms="forward")
        + f'<ellipse cx="128" cy="76" rx="10" ry="6" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>'
        + f'<rect x="182" y="64" width="28" height="42" rx="4" fill="{BLUE}" stroke="{BLACK}" stroke-width="3.6"/>'
        + f'<rect x="202" y="88" width="28" height="42" rx="4" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.6"/>'
    ),
    "50_regalo_kamikaze": (
        box3d(70, 124, s=0.68, fill=ORANGE, tilt=-12)
        + box3d(210, 124, s=0.68, fill=WHITE, tilt=12)
        + comic_flork(136, 118, s=0.82, eyes="evil", mouth="grin", legs="stand", arms="hips")
    ),
    "51_panico_titanic": (
        f'<path d="M 32 152 Q 68 134 104 152 T 176 152 T 248 152" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>'
        + f'<rect x="68" y="126" width="144" height="16" rx="4" fill="{WHITE}" stroke="{BLACK}" stroke-width="4.4"/>'
        + comic_flork(114, 88, s=0.58, eyes="deadpan", mouth="flat", legs="stand", arms="hips")
        + box3d(178, 102, s=0.62, fill=BLUE, tilt=8)
    ),
    "52_regalo_estatua": (
        comic_flork(136, 104, s=0.74, eyes="dots", mouth="flat", legs="stand", arms="up")
        + f'<rect x="84" y="152" width="112" height="22" rx="4" fill="{WHITE}" stroke="{BLACK}" stroke-width="4.4"/>'
        + f'<circle cx="192" cy="76" r="6" fill="{ORANGE}" stroke="{BLACK}" stroke-width="2.5"/>'
    ),
    "53_regalo_impostor": (
        comic_flork(124, 122, s=0.82, eyes="shades", mouth="grin", legs="stand", arms="forward")
        + f'<polygon points="104,72 114,44 130,60 144,38 158,60 174,44 180,72" fill="{ORANGE}" stroke="{BLACK}" stroke-width="3.8" stroke-linejoin="round"/>'
    ),
}


def main():
    data_path = DATOS_DIR / "cartas.json"
    payload = json.loads(data_path.read_text(encoding="utf-8"))

    # 1. Asegurar contracarta exclusivamente tipográfica «REGALO INSERVIBLE»
    payload["game"]["back"] = {
        "title_top": "REGALO",
        "title_bottom": "INSERVIBLE",
        "border_color": BLACK,
    }

    # 2. Integrar las 12 imágenes Nano Banana y las 41 escenas cómicas de rotulador grueso
    nb_count = 0
    svg_count = 0
    for card in payload["cards"]:
        cid = card["id"]
        if cid in NANO_BANANA_FILES:
            src = BRAIN_DIR / NANO_BANANA_FILES[cid]
            dest = ILUS_DIR / f"{cid}.png"
            process_nano_banana_image(src, dest)
            card["artwork"] = f"ilustraciones/{cid}.png"
            nb_count += 1
        elif cid in UPGRADED_SCENES:
            dest = ILUS_DIR / f"{cid}.svg"
            dest.write_text(wrap_comic_svg(UPGRADED_SCENES[cid], card["title"]), encoding="utf-8")
            card["artwork"] = f"ilustraciones/{cid}.svg"
            svg_count += 1

    json_str = json.dumps(payload, ensure_ascii=False, indent=2)
    (DATOS_DIR / "cartas.json").write_text(json_str + "\n", encoding="utf-8")
    (DATOS_DIR / "cartas.js").write_text(
        "// Base de datos editable — El Amigo Inservible (Edición Minimalista Letra Grande)\n"
        "window.AMIGO_INSERVIBLE_DATA = " + json_str + ";\n",
        encoding="utf-8",
    )

    print(f"OK: {nb_count} ilustraciones Nano Banana (.png) integradas en ilustraciones/")
    print(f"OK: {svg_count} ilustraciones cómicas Flork de trazo grueso (.svg) actualizadas")


if __name__ == "__main__":
    main()
