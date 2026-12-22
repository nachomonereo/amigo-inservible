# -*- coding: utf-8 -*-
"""
Generador completo de:
1) Tipografías abiertas locales (.woff2) en /fonts (Rubik 500-900 + Shantell Sans 600-800)
   para evitar 'Impact' y garantizar legibilidad total en web, PDF e imprenta.
2) Las 54 ilustraciones minimalistas dibujadas a mano EXCLUSIVAMENTE en Azul Copic FB2 (#0066CC)
   sobre fondo blanco puro (#FFFFFF), combinando el estilo minimal de Ok Tarot + Dirty Barn
   con el humor visual de Muffin Time / doodle minimalista.
3) Actualización de datos/cartas.json y datos/cartas.js con la contracarta gigante en Naranja YR68
   ('RE-GA- / LO-IN- / SER-VI- / BLE') y textos en Negro Clásico (#141414).
"""
import json
import re
import shutil
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS_DIR = ROOT / "fonts"
ILUS_DIR = ROOT / "ilustraciones"
ICON_DIR = ROOT / "iconos"
DATOS_DIR = ROOT / "datos"

BLUE = "#0066CC"    # Azul Copic FB2 (Único color de dibujo y marco en las cartas)
ORANGE = "#F37021"  # Naranja Copic YR68 (Contraportada gigante RE-GA-LO-IN-SER-VI-BLE)
BLACK = "#141414"   # Negro Clásico (Todo el texto de las cartas)
WHITE = "#FFFFFF"   # Blanco Puro (Fondo universal)


def download_local_fonts():
    """Descarga Rubik y Shantell Sans en formato .woff2 local para render 100% fiable."""
    FONTS_DIR.mkdir(exist_ok=True)
    ua = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )
    url = (
        "https://fonts.googleapis.com/css2?"
        "family=Rubik:wght@500;600;700;800;900&"
        "family=Shantell+Sans:wght@600;700;800&display=swap"
    )
    req = urllib.request.Request(url, headers={"User-Agent": ua})
    css = urllib.request.urlopen(req, timeout=20).read().decode("utf-8")
    blocks = re.findall(r"/\*\s*([a-z0-9-]+)\s*\*/\s*@font-face\s*\{([^}]+)\}", css)
    out_css = []
    count = 0
    for subset, body in blocks:
        if subset not in ("latin", "latin-ext"):
            continue
        fam = re.search(r"font-family:\s*'([^']+)'", body).group(1)
        wt = re.search(r"font-weight:\s*(\d+)", body).group(1)
        furl = re.search(r"url\((https://[^)]+\.woff2)\)", body).group(1)
        slug = f"{fam.lower().replace(' ', '-')}-{wt}-{subset}.woff2"
        dest = FONTS_DIR / slug
        if not dest.exists():
            urllib.request.urlretrieve(furl, dest)
        count += 1
        new_body = re.sub(r"url\(https://[^)]+\.woff2\)", f'url("../fonts/{slug}")', body)
        out_css.append(f"/* {fam} {wt} ({subset}) */\n@font-face {{{new_body}}}")
    (FONTS_DIR / "fonts.css").write_text("\n".join(out_css), encoding="utf-8")
    print(f"Tipografías locales listas en /fonts: {count} archivos .woff2")


# ==============================================================================
# MOTOR DE ILUSTRACIÓN MINIMALISTA A LÍNEA EN AZUL FB2 (#0066CC)
# Inspirado en Ok Tarot + Dirty Barn + Muffin Time (humor limpio sobre blanco)
# ==============================================================================
def wrap_svg(inner: str, wobble: bool = True) -> str:
    filt = """
  <defs>
    <filter id="hand" x="-8%" y="-8%" width="116%" height="116%">
      <feTurbulence type="fractalNoise" baseFrequency="0.024" numOctaves="2" seed="11" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="1.35" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
  </defs>""" if wobble else ""
    g_attr = ' filter="url(#hand)"' if wobble else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200" fill="none">
  <rect width="260" height="200" fill="{WHITE}"/>{filt}
  <g{g_attr} stroke="{BLUE}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">
    {inner}
  </g>
</svg>
"""


def rays(cx, cy, r1=48, r2=60, n=8, offset_deg=0):
    """Rayos cortos minimalistas estilo Ok Tarot alrededor del objeto central."""
    import math
    out = []
    for i in range(n):
        a = math.radians(offset_deg + i * (360.0 / n))
        x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        x2, y2 = cx + r2 * math.cos(a), cy + r2 * math.sin(a)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke-width="2.3"/>')
    return "".join(out)


def sparkle(x, y, s=8):
    """Estrella minimalista de 4 puntas estilo Ok Tarot / Dirty Barn."""
    return (
        f'<path d="M {x} {y-s} Q {x} {y} {x+s} {y} Q {x} {y} {x} {y+s} '
        f'Q {x} {y} {x-s} {y} Q {x} {y} {x} {y-s} Z" fill="{WHITE}" stroke-width="2.3"/>'
    )


def gift(x, y, w=44, h=38, tilt=0, hatched=False):
    """Caja de regalo minimalista dibujada a mano (fondo blanco, cinta y lazo en Azul FB2)."""
    hw, hh = w / 2, h / 2
    lid_h = max(8, h * 0.24)
    hatch = ""
    if hatched:
        hatch = (
            f'<line x1="{-hw+5:.1f}" y1="{hh-6:.1f}" x2="{-hw+13:.1f}" y2="{hh-14:.1f}" stroke-width="1.8"/>'
            f'<line x1="{hw-14:.1f}" y1="{hh-5:.1f}" x2="{hw-5:.1f}" y2="{hh-14:.1f}" stroke-width="1.8"/>'
        )
    bw = max(9, w * 0.28)
    bh = max(8, h * 0.26)
    return f"""<g transform="translate({x},{y}) rotate({tilt})">
      <path d="M {-hw+2:.1f} {-hh+lid_h:.1f} H {hw-2:.1f} V {hh:.1f} H {-hw+2:.1f} Z" fill="{WHITE}"/>
      {hatch}
      <rect x="{-hw:.1f}" y="{-hh:.1f}" width="{w:.1f}" height="{lid_h:.1f}" rx="2" fill="{WHITE}"/>
      <line x1="0" y1="{-hh:.1f}" x2="0" y2="{hh:.1f}" stroke-width="2.8"/>
      <line x1="{-hw+2:.1f}" y1="{2:.1f}" x2="{hw-2:.1f}" y2="{2:.1f}" stroke-width="2.5"/>
      <path d="M 0 {-hh:.1f} C {-bw:.1f} {-hh-bh:.1f}, {-bw*1.15:.1f} {-hh+2:.1f}, 0 {-hh:.1f} C {bw*1.15:.1f} {-hh+2:.1f}, {bw:.1f} {-hh-bh:.1f}, 0 {-hh:.1f} Z" fill="{WHITE}" stroke-width="2.8"/>
    </g>"""


def gift3d(x, y, s=1.0, tilt=0):
    """Regalo isométrico 3D limpio a línea azul sobre blanco."""
    return f"""<g transform="translate({x},{y}) rotate({tilt}) scale({s})">
      <polygon points="0,-24 30,-11 0,2 -30,-11" fill="{WHITE}"/>
      <polygon points="-30,-11 0,2 0,34 -30,20" fill="{WHITE}"/>
      <polygon points="30,-11 0,2 0,34 30,20" fill="{WHITE}"/>
      <path d="M -15,-17.5 L 15,-4.5 V 27 M 15,-17.5 L -15,-4.5 V 27" stroke-width="2.6"/>
      <path d="M 0,-11 C -18,-31 -26,-13 -2,-10 C 26,-13 18,-31 0,-11 Z" fill="{WHITE}" stroke-width="2.8"/>
      <line x1="19" y1="16" x2="25" y2="13" stroke-width="1.9"/>
      <line x1="19" y1="22" x2="25" y2="19" stroke-width="1.9"/>
    </g>"""


def cuff(x, y, rot=0, w=34):
    """Puño rayado estilo Ok Tarot (Ace of Wands / Ace of Pentacles)."""
    hw = w / 2
    ticks = "".join(
        f'<line x1="{-hw + 4 + i*6:.1f}" y1="6" x2="{-hw + 3 + i*6:.1f}" y2="19" stroke-width="2.2"/>'
        for i in range(int((w - 4) // 6) + 1)
    )
    return f"""<g transform="translate({x},{y}) rotate({rot})">
      <rect x="{-hw:.1f}" y="0" width="{w:.1f}" height="6" rx="2" fill="{WHITE}"/>
      {ticks}
    </g>"""


def dude_head(x, y, r=22, face="derp", tilt=0):
    """Cabeza redonda expresiva estilo Muffin Time / asdfmovie en línea Azul FB2."""
    faces = {
        "derp": (
            f'<circle cx="-7" cy="-3" r="2.3" fill="{BLUE}" stroke="none"/>'
            f'<circle cx="8" cy="-3" r="2.3" fill="{BLUE}" stroke="none"/>'
            f'<path d="M -4 3 Q 1 6 6 3" stroke-width="2.5"/>'
        ),
        "deadpan": (
            f'<circle cx="-8" cy="-3" r="2.3" fill="{BLUE}" stroke="none"/>'
            f'<circle cx="8" cy="-3" r="2.3" fill="{BLUE}" stroke="none"/>'
            f'<line x1="-6" y1="4" x2="7" y2="4" stroke-width="2.5"/>'
        ),
        "evil": (
            f'<path d="M -12 -8 L -4 -4 M 12 -8 L 4 -4" stroke-width="2.6"/>'
            f'<circle cx="-7" cy="-2" r="2.2" fill="{BLUE}" stroke="none"/>'
            f'<circle cx="7" cy="-2" r="2.2" fill="{BLUE}" stroke="none"/>'
            f'<path d="M -7 5 Q 0 12 8 4" stroke-width="2.5"/>'
        ),
        "scream": (
            f'<circle cx="-8" cy="-6" r="3.4" fill="{WHITE}" stroke-width="2.3"/>'
            f'<circle cx="-8" cy="-6" r="1.3" fill="{BLUE}" stroke="none"/>'
            f'<circle cx="8" cy="-6" r="3.4" fill="{WHITE}" stroke-width="2.3"/>'
            f'<circle cx="8" cy="-6" r="1.3" fill="{BLUE}" stroke="none"/>'
            f'<ellipse cx="0" cy="6" rx="7.5" ry="8.5" fill="{WHITE}" stroke-width="2.6"/>'
            f'<path d="M -4 11 Q 0 7 4 11" stroke-width="2.1"/>'
        ),
        "cry": (
            f'<path d="M -11 -5 Q -7 -9 -3 -5 M 3 -5 Q 7 -9 11 -5" stroke-width="2.6"/>'
            f'<ellipse cx="0" cy="7" rx="7" ry="6.5" fill="{WHITE}" stroke-width="2.5"/>'
            f'<path d="M -9 -3 C -22 4 -24 22 -22 36 M 9 -3 C 22 4 24 22 22 36" stroke-width="2.8" stroke-dasharray="5 4"/>'
        ),
        "shades": (
            f'<rect x="-15" y="-8" width="13" height="8" rx="2" fill="{BLUE}"/>'
            f'<rect x="2" y="-8" width="13" height="8" rx="2" fill="{BLUE}"/>'
            f'<line x1="-2" y1="-5" x2="2" y2="-5" stroke-width="2.4"/>'
            f'<path d="M -5 6 Q 1 10 7 5" stroke-width="2.4"/>'
        ),
        "sleep": (
            f'<path d="M -11 -2 Q -7 2 -3 -2 M 3 -2 Q 7 2 11 -2" stroke-width="2.4"/>'
            f'<path d="M -3 6 Q 1 9 5 6" stroke-width="2.2"/>'
        ),
        "dizzy": (
            f'<path d="M -11 -7 L -5 -1 M -5 -7 L -11 -1 M 5 -7 L 11 -1 M 11 -7 L 5 -1" stroke-width="2.3"/>'
            f'<path d="M -6 7 Q -2 3 2 7 Q 5 10 8 6" stroke-width="2.3"/>'
        ),
    }
    return f"""<g transform="translate({x},{y}) rotate({tilt})">
      <circle cx="0" cy="0" r="{r}" fill="{WHITE}"/>
      {faces.get(face, faces["derp"])}
    </g>"""


def build_all_54_svgs() -> dict:
    """Construye las 54 escenas únicas, minimalistas e ingeniosas en Azul FB2."""
    svgs = {}

    # 01 - REGALO MÍNION: Mano grande estilo Ok Tarot pellizcando un regalo microscópico con rayos
    svgs["01_regalo_minion"] = wrap_svg(f"""
      {rays(152, 84, 20, 31, 8, 15)}
      <!-- Mano estilo Ok Tarot haciendo pinza -->
      <path d="M 38 148 C 48 116, 68 84, 96 76 C 114 71, 134 74, 139 81 C 141 86, 128 92, 112 93
               C 118 99, 132 98, 137 104 C 138 110, 118 112, 102 111
               C 96 119, 98 134, 88 146 Z" fill="{WHITE}"/>
      <!-- Dedos plegados detrás -->
      <path d="M 96 112 C 110 115, 114 124, 98 126 C 109 129, 110 137, 94 138" fill="{WHITE}"/>
      {cuff(46, 144, 28, 38)}
      <!-- Regalo microscópico cómico + lupa/flecha -->
      {gift(152, 85, 13, 12, -8)}
      <path d="M 192 54 Q 178 58 168 68" stroke-width="2.1"/>
      <path d="M 174 69 L 167 69 L 168 62" stroke-width="2.1"/>
      <text x="195" y="53" fill="{BLUE}" stroke="none" font-family="Rubik, sans-serif" font-size="11" font-weight="800">MINI</text>
    """)

    # 02 - REGALO EQUILIBRISTA: Personaje a la pata coja con torre tambaleante de 3 regalos en la cabeza
    svgs["02_regalo_equilibrista"] = wrap_svg(f"""
      <path d="M 78 182 H 182" stroke-width="2.2" stroke-dasharray="6 5"/>
      <!-- Piernas a la pata coja y brazos haciendo ondas -->
      <path d="M 130 144 L 128 180 M 122 180 H 136 M 130 152 L 154 160 L 146 172" />
      <path d="M 114 146 L 118 116 H 142 L 146 146 Z" fill="{WHITE}"/>
      <path d="M 116 122 C 94 112, 84 128, 70 118 M 144 122 C 166 130, 176 112, 190 122" />
      {dude_head(130, 98, 18, "scream")}
      <!-- Torre de 3 regalos inclinándose -->
      {gift(131, 66, 36, 22, -7)}
      {gift(127, 42, 26, 18, 9)}
      {gift(133, 22, 18, 13, -12)}
      <!-- Gotas de sudor y líneas de temblor -->
      <path d="M 96 58 Q 90 66 96 74 M 166 46 Q 172 54 166 62" stroke-width="2.2"/>
      <path d="M 102 92 C 96 96 98 101 102 98" stroke-width="2.1"/>
    """)

    # 03 - VA A SER QUE NO: Palma abierta de STOP estilo Ok Tarot con destellos radiales
    svgs["03_va_a_ser_que_no"] = wrap_svg(f"""
      {rays(130, 92, 60, 74, 12, 8)}
      <!-- Mano vertical abierta estilo Ace of Pentacles -->
      <path d="M 104 152 V 82 C 104 74 114 74 114 82 V 104
               V 64 C 114 56 125 56 125 64 V 102
               V 58 C 125 50 136 50 136 58 V 102
               V 68 C 136 60 147 60 147 68 V 114
               C 155 102 166 106 161 118 C 154 134 148 144 144 152 Z" fill="{WHITE}"/>
      <path d="M 116 122 Q 130 117 141 126" stroke-width="2.1"/>
      {cuff(124, 152, 0, 44)}
      <!-- Símbolo prohibido pequeño en la palma -->
      <circle cx="126" cy="133" r="10" fill="{WHITE}" stroke-width="2.4"/>
      <line x1="119" y1="140" x2="133" y2="126" stroke-width="2.4"/>
    """)

    # 04 - REGALO GLOTÓN: Piernecitas doblándose bajo un regalo descomunal que ocupa casi toda la viñeta
    svgs["04_regalo_gloton"] = wrap_svg(f"""
      <path d="M 54 180 H 206" stroke-width="2.2"/>
      <!-- Piernas temblando aplastadas debajo -->
      <path d="M 112 146 L 102 162 L 114 179 H 100 M 148 146 L 158 162 L 146 179 H 160" />
      <!-- Regalo gigantesco -->
      {gift(130, 88, 122, 96, -2, hatched=True)}
      <!-- Bracitos y cara asomando aplastados por abajo -->
      <path d="M 68 118 C 52 122 54 138 69 134 M 192 114 C 208 118 206 134 191 130" />
      {dude_head(130, 144, 15, "dizzy")}
      <path d="M 46 66 Q 40 74 46 82 M 214 62 Q 220 70 214 78" stroke-width="2.2"/>
    """)

    # 05 - REGALO KILIMANJARO: Pirámide montaña de regalos estilo X de Copas de Ok Tarot + banderita en la cima
    svgs["05_regalo_kilimanjaro"] = wrap_svg(f"""
      <!-- Base de 4 regalos -->
      {gift(73, 156, 32, 26, -2)}
      {gift(111, 156, 32, 26, 1)}
      {gift(149, 156, 32, 26, -1)}
      {gift(187, 156, 32, 26, 3)}
      <!-- Nivel 3 -->
      {gift(92, 124, 31, 25, 2)}
      {gift(130, 124, 31, 25, -2)}
      {gift(168, 124, 31, 25, 1)}
      <!-- Nivel 2 -->
      {gift(111, 93, 29, 24, -3)}
      {gift(149, 93, 29, 24, 2)}
      <!-- Cima + Bandera -->
      {gift(130, 63, 28, 23, 0)}
      <line x1="130" y1="46" x2="130" y2="18" stroke-width="2.8"/>
      <polygon points="130,18 156,26 130,34" fill="{WHITE}" stroke-width="2.6"/>
      {sparkle(74, 52, 7)}
      {sparkle(188, 56, 6)}
    """)

    # 06 - REGALO ESPÍA: Caja entreabierta en la oscuridad con ojos y prismáticos asomando desde dentro
    svgs["06_regalo_espia"] = wrap_svg(f"""
      <!-- Base de la caja -->
      <rect x="74" y="102" width="112" height="66" rx="3" fill="{WHITE}"/>
      <line x1="130" y1="102" x2="130" y2="168" stroke-width="3"/>
      <!-- Interior sombreado con líneas y ojos espía -->
      <rect x="78" y="80" width="104" height="24" fill="{WHITE}" stroke="none"/>
      <circle cx="114" cy="92" r="11" fill="{WHITE}" stroke-width="3"/>
      <circle cx="116" cy="92" r="3.6" fill="{BLUE}" stroke="none"/>
      <circle cx="146" cy="92" r="11" fill="{WHITE}" stroke-width="3"/>
      <circle cx="148" cy="92" r="3.6" fill="{BLUE}" stroke="none"/>
      <path d="M 125 92 H 135" stroke-width="2.8"/>
      <!-- Tapa levantada en ángulo con lazo -->
      <g transform="translate(130,72) rotate(-11)">
        <rect x="-62" y="-12" width="124" height="20" rx="3" fill="{WHITE}"/>
        <path d="M 0 -12 C -24 -34 -32 -12 0 -12 C 32 -12 24 -34 0 -12 Z" fill="{WHITE}"/>
      </g>
      {rays(130, 96, 74, 84, 6, 0)}
    """)

    # 07 - REGALO INFINITO: Símbolo infinito gigante por el que corre un regalo en llamas (patata caliente)
    svgs["07_regalo_infinito"] = wrap_svg(f"""
      <path d="M 130 104 C 98 60, 40 62, 40 104 C 40 146, 98 148, 130 104
               C 162 60, 220 62, 220 104 C 220 146, 162 148, 130 104 Z" stroke-width="4"/>
      <!-- Flechas de circuito infinito -->
      <path d="M 74 68 L 86 73 L 77 83 M 186 138 L 174 133 L 183 123" stroke-width="2.6"/>
      <!-- Regalo patata caliente humeando -->
      {gift(130, 102, 38, 32, -10)}
      <path d="M 118 58 Q 112 46 122 36 M 132 54 Q 128 40 138 30 M 145 60 Q 152 48 144 38" stroke-width="2.3"/>
    """)

    # 08 - REGALO 360°: Regalo esférico tipo bola/sandía con gran lazo rodando cuesta abajo
    svgs["08_regalo_360"] = wrap_svg(f"""
      <line x1="40" y1="146" x2="222" y2="174" stroke-width="2.6"/>
      <g transform="translate(138,104) rotate(18)">
        <circle cx="0" cy="0" r="44" fill="{WHITE}"/>
        <path d="M -44 0 Q 0 14 44 0 M 0 -44 Q 14 0 0 44" stroke-width="2.6"/>
        <path d="M 0 -44 C -24 -68 -34 -44 0 -44 C 34 -44 24 -68 0 -44 Z" fill="{WHITE}"/>
      </g>
      <!-- Estelas curvas de giro 360 -->
      <path d="M 52 94 C 52 62 84 44 112 48" stroke-width="2.3" stroke-dasharray="6 5"/>
      <path d="M 58 118 H 82 M 46 104 H 74" stroke-width="2.4"/>
    """)

    # 09 - MARTY MCFLY: Monopatín volador hoverboard con rayos eléctricos y reloj rebobinando atrás
    svgs["09_regalo_marty_mcfly"] = wrap_svg(f"""
      <!-- Reloj rebobinando arriba -->
      <path d="M 130 22 A 24 24 0 1 1 107 38" stroke-width="2.5"/>
      <path d="M 103 28 L 106 40 L 118 37" stroke-width="2.5"/>
      <path d="M 130 32 V 46 L 140 50" stroke-width="2.4"/>
      <!-- Regalo subido a un Hoverboard flotante -->
      {gift3d(134, 106, 0.95, -6)}
      <g transform="translate(132,146) rotate(-6)">
        <rect x="-64" y="-8" width="128" height="16" rx="8" fill="{WHITE}"/>
        <ellipse cx="-40" cy="12" rx="14" ry="5" fill="{WHITE}" stroke-width="2.4"/>
        <ellipse cx="40" cy="12" rx="14" ry="5" fill="{WHITE}" stroke-width="2.4"/>
      </g>
      <!-- Rayos de 88 mph -->
      <path d="M 38 134 L 58 128 L 50 142 L 68 138 M 196 112 L 214 106 L 206 120 L 224 116" stroke-width="2.4"/>
    """)

    # 10 - REGALO CADUCADO: Mano saliendo heroicamente de un cubo de basura sujetando una carta brillante
    svgs["10_regalo_caducado"] = wrap_svg(f"""
      {rays(130, 48, 28, 40, 7, -10)}
      <!-- Carta rescatada arriba -->
      <g transform="translate(130,48) rotate(-8)">
        <rect x="-18" y="-24" width="36" height="48" rx="4" fill="{WHITE}"/>
        {sparkle(0, 0, 8)}
      </g>
      <!-- Brazo emergiendo del cubo -->
      <path d="M 118 114 V 74 C 118 66 140 66 140 74 V 114" fill="{WHITE}"/>
      <!-- Cubo de basura estriado + tapa volando -->
      <polygon points="88,112 172,112 162,176 98,176" fill="{WHITE}"/>
      <rect x="82" y="104" width="96" height="10" rx="3" fill="{WHITE}"/>
      <line x1="110" y1="122" x2="113" y2="166" stroke-width="2.3"/>
      <line x1="130" y1="122" x2="130" y2="166" stroke-width="2.3"/>
      <line x1="150" y1="122" x2="147" y2="166" stroke-width="2.3"/>
      <!-- Ondas de olor cómicas -->
      <path d="M 72 86 Q 66 76 74 66 M 188 88 Q 194 78 186 68" stroke-width="2.1"/>
    """)

    # 11 - REGALO BUMERÁN: Bumerán con lazo de regalo haciendo curva de ida y vuelta a la mano
    svgs["11_regalo_bumeran"] = wrap_svg(f"""
      <!-- Trayectoria de retorno punteada -->
      <path d="M 74 144 C 216 144, 224 44, 96 56" stroke-width="2.4" stroke-dasharray="6 6"/>
      <path d="M 106 47 L 93 56 L 105 65" stroke-width="2.6"/>
      <!-- Bumerán con cinta y lazo -->
      <g transform="translate(154,96) rotate(22)">
        <path d="M -42 -12 C -12 -34, 18 -34, 44 14 C 48 22, 36 28, 28 18 C 8 -10, -10 -10, -34 4 C -44 10, -50 -4, -42 -12 Z" fill="{WHITE}"/>
        <path d="M -4 -23 L 4 -9 M 8 -21 L 0 -8" stroke-width="2.3"/>
        <path d="M 2 -23 C -12 -40 -20 -22 2 -23 C 22 -22 14 -40 2 -23 Z" fill="{WHITE}" stroke-width="2.5"/>
      </g>
      <!-- Mano esperando atraparlo -->
      <path d="M 46 164 C 54 142 72 134 86 140 C 90 145 78 152 72 152 C 82 156 84 166 68 170 Z" fill="{WHITE}"/>
    """)

    # 12 - REGALO DEL CHAVO: Tres personajes en fila pasándose todos su regalo a la izquierda + gorra del Chavo
    svgs["12_regalo_del_chavo"] = wrap_svg(f"""
      <!-- Flecha gigante hacia la izquierda arriba -->
      <line x1="204" y1="42" x2="58" y2="42" stroke-width="3.6"/>
      <path d="M 74 30 L 56 42 L 74 54" stroke-width="3.6"/>
      <!-- 3 cabezas divertidas en la mesa pasando cajas -->
      <line x1="34" y1="162" x2="226" y2="162" stroke-width="2.8"/>
      {dude_head(66, 126, 17, "derp")}
      <!-- Gorrita con orejeras del Chavo en el central -->
      {dude_head(130, 126, 17, "scream")}
      <path d="M 113 118 C 113 100 147 100 147 118 Z" fill="{WHITE}"/>
      <path d="M 113 118 V 134 C 113 138 119 138 119 132 V 120" fill="{WHITE}"/>
      <path d="M 104 115 H 122" stroke-width="2.8"/>
      {dude_head(194, 126, 17, "evil")}
      {gift(98, 144, 24, 20, -10)}
      {gift(162, 144, 24, 20, -10)}
    """)

    # 13 - MANOS ATADAS: Personaje inclinado mordiendo el lazo de un regalo con las manos atadas a la espalda
    svgs["13_regalo_manos_atadas"] = wrap_svg(f"""
      <line x1="128" y1="156" x2="224" y2="156" stroke-width="2.8"/>
      {gift(184, 134, 42, 36, 4)}
      <!-- Personaje inclinado hacia delante con manos atadas atrás -->
      <path d="M 64 176 L 74 142 M 88 176 L 88 144" />
      <path d="M 62 142 C 66 112, 92 98, 118 102 L 106 144 Z" fill="{WHITE}"/>
      <!-- Brazos hacia atrás atados con cuerda -->
      <path d="M 92 114 L 54 118" />
      <ellipse cx="52" cy="118" rx="7" ry="9" fill="{WHITE}"/>
      <path d="M 48 110 L 56 126 M 56 110 L 48 126" stroke-width="2.2"/>
      <!-- Cabeza estirada mordiendo la cinta del regalo -->
      {dude_head(134, 102, 20, "evil", 14)}
      <path d="M 150 108 Q 168 112 182 114" stroke-width="2.8"/>
    """)

    # 14 - REGALO RAPERO: Personaje con gorra hacia atrás, gafas, cadena con regalo y micrófono con notas
    svgs["14_regalo_rapero"] = wrap_svg(f"""
      <path d="M 98 174 V 134 C 98 118 150 118 150 134 V 174" fill="{WHITE}"/>
      <!-- Cadena colgante con mini regalo -->
      <path d="M 108 124 Q 124 152 140 124" stroke-width="2.4" stroke-dasharray="3 3"/>
      {gift(124, 152, 16, 14, 0)}
      {dude_head(124, 92, 23, "shades")}
      <!-- Gorra con visera hacia atrás -->
      <path d="M 101 82 C 102 60, 146 60, 147 82 Z" fill="{WHITE}"/>
      <path d="M 98 82 H 166" stroke-width="3.6"/>
      <!-- Mano sosteniendo micrófono + notas musicales -->
      <path d="M 148 136 L 178 114" />
      <line x1="176" y1="122" x2="188" y2="98" stroke-width="3.4"/>
      <circle cx="191" cy="92" r="9" fill="{WHITE}"/>
      <path d="M 208 66 V 44 L 222 40 V 62" stroke-width="2.3"/>
      <circle cx="205" cy="66" r="3.5" fill="{BLUE}" stroke="none"/>
      <circle cx="219" cy="62" r="3.5" fill="{BLUE}" stroke="none"/>
    """)

    # 15 - REGALO DEL MESÍAS: Dos manos celestiales bajando entre nubes con rayos intercambiando dos cajas
    svgs["15_regalo_del_mesias"] = wrap_svg(f"""
      <!-- Nubes superiores y rayos Ok Tarot -->
      <path d="M 44 42 C 44 26 68 24 76 34 C 86 20 116 22 122 36 C 134 22 164 22 172 36 C 184 24 212 28 212 44 Z" fill="{WHITE}"/>
      {rays(130, 56, 26, 44, 7, 25)}
      <!-- Manos divinas señalando -->
      <path d="M 86 44 L 76 82 L 90 86 L 98 44 M 174 44 L 184 82 L 170 86 L 162 44" fill="{WHITE}"/>
      <!-- Dos regalos orbitando intercambiándose -->
      {gift(78, 136, 40, 34, -12)}
      {gift(182, 136, 40, 34, 12)}
      <path d="M 106 122 Q 130 102 154 122 M 154 150 Q 130 170 106 150" stroke-width="2.6"/>
      <path d="M 148 115 L 156 123 L 146 126 M 112 157 L 104 149 L 114 146" stroke-width="2.5"/>
    """)

    # 16 - REGALO CUÁNTICO: Caja de Schrödinger mitad sólida mitad punteada con orejas de gato y '?'
    svgs["16_regalo_cuantico"] = wrap_svg(f"""
      <!-- Orejas y cara de gato cuántico asomando -->
      <polygon points="100,82 106,54 122,74" fill="{WHITE}"/>
      <polygon points="160,82 154,54 138,74" fill="{WHITE}"/>
      <path d="M 102 84 C 102 64 158 64 158 84" fill="{WHITE}"/>
      <circle cx="118" cy="78" r="2.5" fill="{BLUE}" stroke="none"/>
      <path d="M 138 75 L 146 81 M 146 75 L 138 81" stroke-width="2.3"/>
      <!-- Mitad izquierda sólida, mitad derecha cuántica punteada -->
      <rect x="82" y="86" width="48" height="74" fill="{WHITE}"/>
      <rect x="130" y="86" width="48" height="74" fill="{WHITE}" stroke-dasharray="6 5"/>
      <line x1="130" y1="74" x2="130" y2="168" stroke-width="2.4" stroke-dasharray="4 4"/>
      <!-- Signos de interrogación flotando -->
      <text x="50" y="112" fill="{BLUE}" stroke="none" font-family="Shantell Sans, sans-serif" font-size="30" font-weight="800">?</text>
      <text x="194" y="136" fill="{BLUE}" stroke="none" font-family="Shantell Sans, sans-serif" font-size="30" font-weight="800">?</text>
    """)

    # 17 - REGALO CONGELADO: Regalo encerrado dentro de un gran cubito de hielo con carámbanos
    svgs["17_regalo_congelado"] = wrap_svg(f"""
      <!-- Bloque de hielo con carámbanos colgando -->
      <path d="M 72 36 H 188 V 146 L 176 168 L 166 146 L 150 160 L 140 146 H 96 L 86 164 L 78 146 H 72 Z" fill="{WHITE}"/>
      <!-- Brillos diagonales de cristal -->
      <line x1="84" y1="54" x2="102" y2="42" stroke-width="2.2"/>
      <line x1="84" y1="66" x2="112" y2="46" stroke-width="2.2"/>
      {gift(130, 102, 56, 48, -4)}
      {sparkle(52, 66, 7)}
      {sparkle(208, 92, 8)}
    """)

    # 18 - REGALO MUDO: Primer plano de cara redonda con dos tiras de esparadrapo en X tapando la boca
    svgs["18_regalo_mudo"] = wrap_svg(f"""
      <circle cx="130" cy="100" r="56" fill="{WHITE}"/>
      <!-- Ojos enormes en pánico -->
      <circle cx="108" cy="80" r="10" fill="{WHITE}"/>
      <circle cx="108" cy="80" r="3.8" fill="{BLUE}" stroke="none"/>
      <circle cx="152" cy="80" r="10" fill="{WHITE}"/>
      <circle cx="152" cy="80" r="3.8" fill="{BLUE}" stroke="none"/>
      <!-- Cejas levantadas y gota de sudor -->
      <path d="M 96 64 Q 108 58 118 64 M 142 64 Q 152 58 164 64" stroke-width="2.6"/>
      <path d="M 172 68 C 166 78 178 82 174 70 Z" fill="{WHITE}" stroke-width="2.1"/>
      <!-- Dos tiras de cinta adhesiva en X en la boca -->
      <g transform="translate(130,122) rotate(16)">
        <rect x="-32" y="-8" width="64" height="16" rx="2" fill="{WHITE}"/>
      </g>
      <g transform="translate(130,122) rotate(-16)">
        <rect x="-32" y="-8" width="64" height="16" rx="2" fill="{WHITE}"/>
      </g>
    """)

    # 19 - REGALO DUPLICADO: Mano sosteniendo orgullosa un desatascador de baño con lazo gigante de regalo
    svgs["19_regalo_duplicado"] = wrap_svg(f"""
      {rays(142, 82, 46, 58, 8, 20)}
      <!-- Palo y ventosa del desatascador -->
      <rect x="137" y="34" width="10" height="96" rx="3" fill="{WHITE}"/>
      <path d="M 106 156 C 106 128 178 128 178 156 Z" fill="{WHITE}"/>
      <rect x="100" y="156" width="84" height="9" rx="3" fill="{WHITE}"/>
      <!-- Lazo enorme de regalo atado al palo -->
      <path d="M 142 74 C 110 48 104 88 142 76 C 180 88 174 48 142 74 Z" fill="{WHITE}"/>
      <path d="M 142 76 L 126 98 M 142 76 L 158 98" stroke-width="2.6"/>
      <!-- Mano sujetando el mango estilo Ace of Wands -->
      <path d="M 74 108 H 134 C 146 108 146 124 134 124 H 74 Z" fill="{WHITE}"/>
      {cuff(74, 116, 90, 26)}
    """)

    # 20 - REGALO BLING: Diamante envuelto con lazo rodeado de destellos de lujo estilo Ok Tarot
    svgs["20_regalo_bling"] = wrap_svg(f"""
      <polygon points="92,66 168,66 194,96 130,172 66,96" fill="{WHITE}"/>
      <path d="M 66 96 H 194 M 92 66 L 106 96 L 130 172 L 154 96 L 168 66 M 106 96 L 130 66 L 154 96" stroke-width="2.4"/>
      <!-- Lazo encima del diamante -->
      <path d="M 130 66 C 102 38 94 66 130 66 C 166 66 158 38 130 66 Z" fill="{WHITE}"/>
      {sparkle(52, 54, 10)}
      {sparkle(208, 56, 11)}
      {sparkle(60, 146, 8)}
      {sparkle(200, 146, 9)}
      {sparkle(130, 28, 8)}
    """)

    # 21 - INTERCAMBIO DE ALMAS: Cruceta de marioneta arriba moviendo con hilos a dos muñecos que cambian cajas
    svgs["21_intercambio_almas"] = wrap_svg(f"""
      <!-- Cruceta de titiritero arriba -->
      <line x1="68" y1="28" x2="192" y2="28" stroke-width="4.2"/>
      <line x1="114" y1="16" x2="146" y2="40" stroke-width="3.6"/>
      <!-- Hilos bajando -->
      <path d="M 78 28 L 82 104 M 104 28 L 104 130 M 156 28 L 156 130 M 182 28 L 178 104" stroke-width="1.9" stroke-dasharray="4 3"/>
      <!-- Dos muñecos chocando sus regalos -->
      {dude_head(80, 120, 16, "dizzy")}
      <path d="M 80 136 V 166 M 70 178 L 80 166 L 90 178 M 80 144 L 108 138" />
      {dude_head(180, 120, 16, "scream")}
      <path d="M 180 136 V 166 M 170 178 L 180 166 L 190 178 M 180 144 L 152 138" />
      {gift(130, 138, 30, 26, 0)}
    """)

    # 22 - REGALO DESCARTO: Mano entregando 1 carta triste a cambio de un abanico entero de 4 cartas
    svgs["22_regalo_descarto"] = wrap_svg(f"""
      <!-- Abanico de 4 cartas a la izquierda -->
      <g transform="translate(80,104)">
        <rect x="-28" y="-36" width="34" height="50" rx="3" fill="{WHITE}" transform="rotate(-24)"/>
        <rect x="-18" y="-38" width="34" height="50" rx="3" fill="{WHITE}" transform="rotate(-8)"/>
        <rect x="-8" y="-38" width="34" height="50" rx="3" fill="{WHITE}" transform="rotate(8)"/>
        <rect x="2" y="-36" width="34" height="50" rx="3" fill="{WHITE}" transform="rotate(24)"/>
      </g>
      <!-- 1 sola carta solitaria a la derecha -->
      <g transform="translate(186,102) rotate(10)">
        <rect x="-17" y="-25" width="34" height="50" rx="3" fill="{WHITE}"/>
        <circle cx="0" cy="0" r="3" fill="{BLUE}" stroke="none"/>
      </g>
      <!-- Flechas de intercambio -->
      <path d="M 116 74 Q 142 56 166 74 M 166 132 Q 142 150 116 132" stroke-width="2.6"/>
      <path d="M 158 67 L 167 75 L 156 79 M 124 139 L 115 131 L 126 127" stroke-width="2.5"/>
    """)

    # 23 - REGALO BRINDIS: Dos copas/vasos chocando en brindis con gotas saltando encima de un regalo
    svgs["23_regalo_alcoholico"] = wrap_svg(f"""
      {rays(130, 44, 14, 26, 5, -90)}
      <!-- Dos vasos de chupito / copas chocando -->
      <g transform="translate(104,76) rotate(16)">
        <polygon points="-18,-26 18,-26 12,22 -12,22" fill="{WHITE}"/>
        <line x1="-14" y1="-8" x2="14" y2="-8" stroke-width="2.3"/>
      </g>
      <g transform="translate(156,76) rotate(-16)">
        <polygon points="-18,-26 18,-26 12,22 -12,22" fill="{WHITE}"/>
        <line x1="-14" y1="-6" x2="14" y2="-10" stroke-width="2.3"/>
      </g>
      {gift(130, 148, 52, 40, 0)}
    """)

    # 24 - PASO A LA DERECHA: Cinta transportadora moviendo 3 paquetes distintos hacia la derecha
    svgs["24_regalo_generalisimo"] = wrap_svg(f"""
      <line x1="56" y1="46" x2="202" y2="46" stroke-width="3.8"/>
      <path d="M 184 34 L 204 46 L 184 58" stroke-width="3.8"/>
      <!-- Cinta transportadora con rodillos -->
      <rect x="38" y="144" width="184" height="20" rx="10" fill="{WHITE}"/>
      <circle cx="58" cy="154" r="4" fill="{BLUE}" stroke="none"/>
      <circle cx="106" cy="154" r="4" fill="{BLUE}" stroke="none"/>
      <circle cx="154" cy="154" r="4" fill="{BLUE}" stroke="none"/>
      <circle cx="202" cy="154" r="4" fill="{BLUE}" stroke="none"/>
      <!-- 3 paquetes diferentes viajando a la derecha -->
      {gift(68, 122, 30, 38, 0)}
      {gift(130, 128, 38, 26, 0)}
      {gift(190, 118, 28, 46, 0)}
    """)

    # 25 - BOMBA CONTRARRELOJ: Bomba redonda con lazo, mecha chisporroteando y contador '0:04'
    svgs["25_bomba_contrarreloj"] = wrap_svg(f"""
      <circle cx="126" cy="116" r="52" fill="{WHITE}"/>
      <rect x="114" y="54" width="24" height="12" rx="2" fill="{WHITE}"/>
      <!-- Mecha encendida con chispa -->
      <path d="M 126 54 C 126 32, 158 28, 168 42" stroke-width="3.2"/>
      {rays(172, 44, 6, 16, 8, 12)}
      <!-- Pantalla 0:04 en la tripa de la bomba -->
      <rect x="92" y="98" width="68" height="34" rx="5" fill="{WHITE}" stroke-width="2.6"/>
      <text x="126" y="122" text-anchor="middle" fill="{BLUE}" stroke="none" font-family="Rubik, sans-serif" font-size="21" font-weight="900">0:04</text>
    """)

    # 26 - REGALO FESTIVO: Paquete ridículamente recargado de lazos, árbol, bastón de caramelo y estrella
    svgs["26_regalo_festivo"] = wrap_svg(f"""
      {gift(130, 134, 78, 56, 0, hatched=True)}
      <!-- Pila exagerada de 3 lazos + arbolito + estrella arriba -->
      <polygon points="130,36 102,88 158,88" fill="{WHITE}"/>
      <polygon points="130,54 94,104 166,104" fill="{WHITE}"/>
      {sparkle(130, 24, 11)}
      {sparkle(66, 86, 8)}
      {sparkle(194, 86, 8)}
    """)

    # 27 - SEVILLA Y ROMA: Juego de las sillas musicales con un regalo en el asiento y dos saltando por él
    svgs["27_sevilla_roma"] = wrap_svg(f"""
      <!-- Silla central con regalo encima -->
      <path d="M 108 76 V 172 M 152 76 V 134 V 172 M 108 134 H 154 M 108 92 H 152" stroke-width="3.4"/>
      {gift(132, 116, 30, 26, -4)}
      <!-- Dos personajes saltando hacia la silla -->
      {dude_head(60, 96, 16, "scream")}
      <path d="M 64 112 L 84 134 L 70 158 M 74 122 L 98 118" />
      {dude_head(200, 96, 16, "evil")}
      <path d="M 196 112 L 176 134 L 190 158 M 186 122 L 162 118" />
    """)

    # 28 - REGALO CEGATO: Personaje con venda en los ojos a punto de abrazar un cactus en vez del regalo
    svgs["28_regalo_cegato"] = wrap_svg(f"""
      <!-- Regalo ignorado a la izquierda -->
      {gift(56, 152, 34, 30, -6)}
      <!-- Personaje con venda en los ojos caminando hacia el cactus -->
      {dude_head(118, 92, 20, "derp")}
      <rect x="97" y="84" width="42" height="10" rx="3" fill="{WHITE}"/>
      <path d="M 97 89 L 82 82 M 97 91 L 84 98" stroke-width="2.6"/>
      <path d="M 118 112 V 154 L 106 176 M 118 154 L 132 176 M 118 122 L 154 114 M 118 130 L 154 126" />
      <!-- Cactus en maceta a la derecha -->
      <polygon points="178,142 214,142 208,176 184,176" fill="{WHITE}"/>
      <path d="M 188 142 V 82 C 188 70 204 70 204 82 V 142" fill="{WHITE}"/>
      <path d="M 188 112 H 174 V 94 M 204 104 H 218 V 86" />
      <path d="M 183 84 L 179 81 M 208 78 L 213 75 M 196 70 L 196 64" stroke-width="2"/>
    """)

    # 29 - REGALO POKÉMON: Cápsula Pokéball abriéndose con bicho adorable con lazo en la cabeza
    svgs["29_regalo_pokemon"] = wrap_svg(f"""
      {rays(130, 96, 62, 74, 8, 22)}
      <!-- Mitad inferior de la bola -->
      <path d="M 76 124 A 54 54 0 0 0 184 124 Z" fill="{WHITE}"/>
      <!-- Criatura derp saliendo del interior -->
      <path d="M 98 124 C 96 82, 164 82, 162 124 Z" fill="{WHITE}"/>
      <circle cx="116" cy="104" r="3" fill="{BLUE}" stroke="none"/>
      <circle cx="144" cy="104" r="3" fill="{BLUE}" stroke="none"/>
      <path d="M 125 110 Q 130 115 135 110" stroke-width="2.4"/>
      <!-- Tapa superior abierta en ángulo -->
      <g transform="translate(130,72) rotate(-18)">
        <path d="M -52 0 A 52 52 0 0 1 52 0 Z" fill="{WHITE}"/>
        <circle cx="0" cy="0" r="10" fill="{WHITE}"/>
      </g>
    """)

    # 30 - REGALO WALLAPOP: Regalo con cartel gigante de '1€' y mazo de subasta golpeando
    svgs["30_regalo_wallapop"] = wrap_svg(f"""
      {gift(98, 124, 58, 52, -4)}
      <!-- Etiqueta colgante de ganga -->
      <path d="M 126 104 L 154 92" stroke-width="2.2"/>
      <g transform="translate(182,106) rotate(12)">
        <polygon points="-28,-18 22,-18 32,0 22,18 -28,18" fill="{WHITE}"/>
        <circle cx="-18" cy="0" r="3" fill="{BLUE}" stroke="none"/>
        <text x="4" y="6" text-anchor="middle" fill="{BLUE}" stroke="none" font-family="Rubik, sans-serif" font-size="17" font-weight="900">1€</text>
      </g>
      <!-- Mazo de subasta arriba -->
      <g transform="translate(168,50) rotate(-25)">
        <rect x="-14" y="-20" width="28" height="18" rx="3" fill="{WHITE}"/>
        <line x1="0" y1="-2" x2="0" y2="34" stroke-width="4"/>
      </g>
    """)

    # 31 - CHOQUE DE EDADES: Bebé con chupete cambiando regalo con abuelo con gafas y bastón
    svgs["31_regalo_generacional"] = wrap_svg(f"""
      <!-- Bebé a la izquierda con rizo y chupete -->
      {dude_head(68, 122, 16, "derp")}
      <path d="M 68 106 C 64 96 76 96 72 104" stroke-width="2.2"/>
      <circle cx="72" cy="127" r="5" fill="{WHITE}" stroke-width="2.2"/>
      <path d="M 68 138 V 164 M 58 174 L 68 164 L 78 174 M 68 144 L 94 138" />
      <!-- Regalo en medio con doble flecha -->
      {gift(128, 134, 34, 28, 0)}
      <path d="M 96 86 H 160 M 106 78 L 94 86 L 106 94 M 150 78 L 162 86 L 150 94" stroke-width="2.5"/>
      <!-- Mayor con bastón a la derecha -->
      {dude_head(188, 96, 18, "deadpan")}
      <path d="M 188 114 L 182 152 L 174 176 M 182 152 L 194 176 M 185 126 L 160 134" />
      <path d="M 186 126 L 208 136 V 176 C 208 176 208 130 216 130" stroke-width="2.8"/>
    """)

    # 32 - REGALO ENVENENADO: Frasco de poción con lazo de regalo y burbuja de calavera arriba
    svgs["32_regalo_envenenado"] = wrap_svg(f"""
      <!-- Frasco redondo de botica con corcho y lazo -->
      <rect x="118" y="56" width="24" height="14" rx="2" fill="{WHITE}"/>
      <path d="M 114 70 H 146 L 142 86 C 166 96 174 124 166 148 C 158 168 102 168 94 148 C 86 124 94 96 118 86 Z" fill="{WHITE}"/>
      <path d="M 95 134 Q 112 126 130 134 Q 148 142 165 134" stroke-width="2.4"/>
      <!-- Lazo atado al cuello del frasco -->
      <path d="M 130 82 C 106 66 104 94 130 82 C 156 94 154 66 130 82 Z" fill="{WHITE}"/>
      <!-- Calavera minimalista en la etiqueta + burbujas -->
      <circle cx="130" cy="116" r="10" fill="{WHITE}" stroke-width="2.3"/>
      <circle cx="126" cy="115" r="1.8" fill="{BLUE}" stroke="none"/>
      <circle cx="134" cy="115" r="1.8" fill="{BLUE}" stroke="none"/>
      <circle cx="130" cy="40" r="5" fill="{WHITE}" stroke-width="2.2"/>
      <circle cx="144" cy="26" r="7" fill="{WHITE}" stroke-width="2.2"/>
    """)

    # 33 - REGALO ESPEJISMO: Espejo ovalado estilo Ok Tarot rebotando un rayo de vuelta al atacante
    svgs["33_regalo_espejismo"] = wrap_svg(f"""
      <!-- Espejo ovalado con marco doble -->
      <ellipse cx="154" cy="102" rx="34" ry="56" fill="{WHITE}"/>
      <ellipse cx="154" cy="102" rx="26" ry="47" fill="{WHITE}" stroke-width="2.2"/>
      <line x1="142" y1="76" x2="162" y2="60" stroke-width="2.1"/>
      <line x1="140" y1="92" x2="168" y2="70" stroke-width="2.1"/>
      <!-- Rayo/flecha que choca en el espejo y rebota -->
      <path d="M 48 64 L 128 98 L 52 138" stroke-width="3.6"/>
      <path d="M 68 142 L 50 139 L 60 124" stroke-width="3.6"/>
      {sparkle(128, 98, 9)}
    """)

    # 34 - EXPLOSIÓN FINAL: Caja abierta estallando en estrella gigante estilo The Star de Ok Tarot + corona
    svgs["34_explosion_final"] = wrap_svg(f"""
      <!-- Estrella explosiva de 10 puntas alrededor -->
      <polygon points="130,18 146,56 188,36 170,76 214,88 174,112 198,150 154,140 144,180 122,144 82,166 94,122 50,114 88,88 64,48 108,62" fill="{WHITE}" stroke-width="3"/>
      <!-- Corona sorpresa saliendo de caja abierta -->
      <polygon points="108,96 114,72 130,86 146,72 152,96" fill="{WHITE}" stroke-width="2.8"/>
      <rect x="104" y="106" width="52" height="36" rx="2" fill="{WHITE}"/>
      <path d="M 104 106 L 86 92 M 156 106 L 174 92" stroke-width="2.8"/>
    """)

    # 35 - REGALO PERDIDO: Regalo escondido a escondidas debajo de una silla con ojos asomando
    svgs["35_regalo_perdido"] = wrap_svg(f"""
      <line x1="56" y1="172" x2="204" y2="172" stroke-width="2.4"/>
      <!-- Silla vista de perfil -->
      <path d="M 90 42 V 172 M 170 106 V 172 M 88 106 H 174" stroke-width="4"/>
      <!-- Regalo oculto bajo el asiento con ojitos sigilosos -->
      {gift(130, 148, 46, 36, 0)}
      <path d="M 60 132 Q 74 132 82 142" stroke-width="2.2" stroke-dasharray="4 4"/>
      <text x="40" y="126" fill="{BLUE}" stroke="none" font-family="Shantell Sans, sans-serif" font-size="14" font-weight="800">shhh</text>
    """)

    # 36 - REGALO SHERLOCK: Lupa gigante inspeccionando un regalo que suena a calcetín por dentro
    svgs["36_regalo_sherlock"] = wrap_svg(f"""
      {gift(112, 114, 66, 58, -4)}
      <!-- Lupa gigante pasando por encima y mostrando un calcetín dentro -->
      <circle cx="144" cy="96" r="36" fill="{WHITE}" stroke-width="4"/>
      <line x1="170" y1="122" x2="204" y2="156" stroke-width="6"/>
      <!-- Calcetín ridículo visto por rayos X dentro de la lupa -->
      <path d="M 138 76 V 98 C 138 106 124 106 124 114 C 124 120 148 120 152 108 V 76 Z" fill="{WHITE}" stroke-width="2.5"/>
      <!-- Líneas de agitar -->
      <path d="M 64 96 Q 56 114 64 132 M 54 102 Q 48 114 54 126" stroke-width="2.2"/>
    """)

    # 37 - ENTREGA URGENTE: Camarero corriendo a toda velocidad con bandeja y regalo servido con campana
    svgs["37_amazon_prime"] = wrap_svg(f"""
      <!-- Líneas de velocidad supersónica -->
      <path d="M 32 76 H 78 M 24 98 H 68 M 36 120 H 76" stroke-width="2.6"/>
      <!-- Personaje corriendo inclinado con pajarita y bandeja -->
      {dude_head(118, 74, 18, "derp")}
      <polygon points="112,96 124,102 112,108" fill="{BLUE}"/>
      <polygon points="126,96 114,102 126,108" fill="{BLUE}"/>
      <path d="M 116 94 L 104 142 L 78 166 M 104 142 L 134 170 M 114 110 L 164 104" />
      <!-- Bandeja con mini regalo real -->
      <line x1="146" y1="104" x2="216" y2="104" stroke-width="3.6"/>
      {gift(182, 84, 34, 28, 3)}
      {sparkle(208, 62, 7)}
    """)

    # 38 - INSPECCIÓN FISCAL: Inspector con gafas y corbata estampando sello 'MÍO' sobre regalo lujoso
    svgs["38_regalo_hacienda"] = wrap_svg(f"""
      {dude_head(88, 78, 20, "deadpan")}
      <!-- Gafas cuadradas y corbata -->
      <rect x="73" y="71" width="13" height="9" rx="1" fill="{WHITE}" stroke-width="2.2"/>
      <rect x="90" y="71" width="13" height="9" rx="1" fill="{WHITE}" stroke-width="2.2"/>
      <path d="M 68 164 V 112 C 68 100 108 100 108 112 V 164" fill="{WHITE}"/>
      <polygon points="88,102 82,134 88,144 94,134" fill="{BLUE}" stroke="none"/>
      <path d="M 108 118 L 146 114" />
      <!-- Regalo lujoso requisado a la derecha -->
      {gift3d(178, 126, 1.05, 0)}
      {sparkle(212, 84, 8)}
    """)

    # 39 - DRAMA QUEEN: Personaje de rodillas con manos juntas suplicando y chorros gemelos de lágrimas
    svgs["39_drama_queen"] = wrap_svg(f"""
      <!-- Charco de lágrimas abajo -->
      <ellipse cx="106" cy="172" rx="56" ry="8" fill="{WHITE}" stroke-width="2.2"/>
      <!-- Personaje arrodillado suplicando -->
      {dude_head(96, 84, 21, "cry")}
      <path d="M 96 105 L 88 152 L 64 166 M 88 152 L 106 168" />
      <!-- Manos entrelazadas rogando hacia el regalo -->
      <path d="M 94 118 L 136 102 M 94 126 L 136 108" />
      {gift(184, 126, 48, 42, 4)}
      {rays(184, 126, 34, 44, 6, 0)}
    """)

    # 40 - REGALO BÁSCULA: Balanza clásica totalmente vencida por un mini regalo pesadísimo frente a caja enorme
    svgs["40_regalo_bascula"] = wrap_svg(f"""
      <!-- Pedestal central de la balanza -->
      <polygon points="116,174 144,174 134,162 126,162" fill="{WHITE}"/>
      <line x1="130" y1="64" x2="130" y2="162" stroke-width="3.8"/>
      <circle cx="130" cy="64" r="5" fill="{WHITE}"/>
      <!-- Brazo inclinado: caja enorme ligera arriba, mini regalo de plomo abajo -->
      <line x1="58" y1="48" x2="202" y2="96" stroke-width="3.6"/>
      <!-- Platillo izquierdo alto con caja gigante -->
      <line x1="58" y1="48" x2="58" y2="92" stroke-width="2"/>
      <path d="M 32 92 Q 58 104 84 92 Z" fill="{WHITE}"/>
      {gift(58, 66, 42, 38, -6)}
      <!-- Platillo derecho hundido con mini regalo de 100kg -->
      <line x1="202" y1="96" x2="202" y2="146" stroke-width="2"/>
      <path d="M 176 146 Q 202 158 228 146 Z" fill="{WHITE}"/>
      {gift(202, 134, 20, 18, 4)}
      <text x="202" y="172" text-anchor="middle" fill="{BLUE}" stroke="none" font-family="Rubik, sans-serif" font-size="11" font-weight="900">100 KG</text>
    """)

    # 41 - REGALO MATCH: Pantalla de móvil con foto de regalo, corazón y mano haciendo swipe a la derecha
    svgs["41_regalo_tinder"] = wrap_svg(f"""
      <rect x="86" y="24" width="88" height="150" rx="12" fill="{WHITE}"/>
      <line x1="118" y1="34" x2="142" y2="34" stroke-width="2.4"/>
      <!-- Tarjeta de perfil del regalo haciendo swipe -->
      <g transform="translate(136,92) rotate(8)">
        <rect x="-32" y="-38" width="64" height="76" rx="6" fill="{WHITE}" stroke-width="2.6"/>
        {gift(0, -2, 34, 30, 0)}
      </g>
      <!-- Corazón de Match abajo + flecha derecha -->
      <path d="M 130 158 C 116 146 120 134 130 143 C 140 134 144 146 130 158 Z" fill="{BLUE}" stroke="none"/>
      <path d="M 184 92 H 216 M 206 82 L 218 92 L 206 102" stroke-width="3"/>
    """)

    # 42 - REGALO KARMA: Cadena cómica de 3 personajes robándose el regalo en efecto dominó
    svgs["42_regalo_karma"] = wrap_svg(f"""
      <!-- Flecha de karma circular por arriba -->
      <path d="M 64 62 Q 130 22 196 62" stroke-width="2.8" stroke-dasharray="6 5"/>
      <path d="M 186 52 L 198 63 L 182 67" stroke-width="2.8"/>
      <!-- 3 personajes en cadena robándose -->
      {dude_head(56, 110, 16, "evil")}
      <path d="M 56 126 V 168 M 56 136 L 88 134" />
      {gift(94, 134, 24, 20, -8)}
      {dude_head(130, 110, 16, "derp")}
      <path d="M 130 126 V 168 M 130 136 L 162 134" />
      {gift(168, 134, 24, 20, -8)}
      {dude_head(204, 110, 16, "scream")}
      <path d="M 204 126 V 168" />
    """)

    # 43 - GUARDAESPALDAS: Guardaespaldas con gafas y pinganillo lanzándose en plancha y señalando a otro
    svgs["43_guardaespaldas"] = wrap_svg(f"""
      <!-- Guardaespaldas trajeado saltando horizontalmente -->
      <g transform="translate(116,96) rotate(-18)">
        {dude_head(42, 0, 19, "shades")}
        <!-- Cable de pinganillo en la oreja -->
        <path d="M 26 4 C 18 10 22 18 16 22" stroke-width="2"/>
        <rect x="-32" y="-14" width="56" height="30" rx="6" fill="{WHITE}"/>
        <polygon points="22,-2 0,-5 0,3" fill="{BLUE}" stroke="none"/>
        <path d="M -32 -6 L -58 -14 M -32 8 L -58 14 M 22 -12 L 66 -22" />
      </g>
      <!-- Regalo protegido abajo y flecha desviando hacia otra víctima -->
      {gift(74, 154, 34, 28, 0)}
      <path d="M 176 62 L 214 62 M 204 52 L 216 62 L 204 72" stroke-width="3.2"/>
    """)

    # 44 - SUBASTA DE PIROPOS: Personaje encantado abrazando su regalo rodeado de flores y corazones
    svgs["44_subasta_peloteo"] = wrap_svg(f"""
      {dude_head(130, 82, 22, "shades")}
      <path d="M 104 172 V 118 C 104 104 156 104 156 118 V 172" fill="{WHITE}"/>
      {gift(130, 144, 36, 30, 0)}
      <!-- Corazones y flores lanzados desde ambos lados -->
      <path d="M 58 76 C 46 64 52 50 58 60 C 64 50 70 64 58 76 Z" fill="{WHITE}" stroke-width="2.5"/>
      <path d="M 202 82 C 190 70 196 56 202 66 C 208 56 214 70 202 82 Z" fill="{WHITE}" stroke-width="2.5"/>
      <path d="M 64 134 C 52 122 58 108 64 118 C 70 108 76 122 64 134 Z" fill="{WHITE}" stroke-width="2.5"/>
      {sparkle(194, 128, 9)}
    """)

    # 45 - PIEDRA, PAPEL O ROBO: Dos manos enfrentadas (Tijera vs Piedra) con chispas y regalo debajo
    svgs["45_piedra_papel_robo"] = wrap_svg(f"""
      <!-- Mano izquierda sacando TIJERA -->
      <path d="M 38 78 H 84 L 114 64 C 120 62 122 70 116 74 L 92 84 L 118 92 C 124 94 122 102 114 100 L 84 92 V 108 H 38 Z" fill="{WHITE}"/>
      <!-- Mano derecha sacando PIEDRA -->
      <path d="M 222 76 H 178 C 160 76 158 108 178 108 H 222 Z" fill="{WHITE}"/>
      <path d="M 168 84 H 182 M 168 92 H 182 M 168 100 H 182" stroke-width="2.2"/>
      {sparkle(138, 86, 10)}
      {gift(130, 150, 44, 36, 0)}
    """)

    # 46 - REGALO SIESTA: Homenaje directo al doodle minimalista reclinado en silla de oficina durmiendo
    svgs["46_regalo_siesta"] = wrap_svg(f"""
      <!-- Respaldo y silla de oficina con ruedas (estilo referencia favorita del usuario) -->
      <path d="M 176 42 L 198 42 L 170 114 L 122 118" fill="{WHITE}"/>
      <line x1="154" y1="118" x2="154" y2="154" />
      <path d="M 130 166 L 154 154 L 178 166 M 154 154 V 168" />
      <circle cx="128" cy="170" r="3" fill="{WHITE}"/>
      <circle cx="154" cy="171" r="3" fill="{WHITE}"/>
      <circle cx="180" cy="170" r="3" fill="{WHITE}"/>
      <!-- Personaje estiradísimo súper relajado con regalo en la tripa -->
      {dude_head(160, 78, 15, "sleep", 18)}
      <path d="M 148 88 C 114 98, 76 128, 42 156 C 36 160 44 168 54 164 C 92 142 126 120 158 108 Z" fill="{WHITE}"/>
      {gift(116, 100, 26, 22, -20)}
      <text x="116" y="48" fill="{BLUE}" stroke="none" font-family="Shantell Sans, sans-serif" font-size="16" font-weight="800">z z z</text>
    """)

    # 47 - ROBIN HOOD: Arco disparando una flecha-ventosa que atraviesa un regalo al vuelo
    svgs["47_robin_hood"] = wrap_svg(f"""
      <!-- Arco tensado a la izquierda -->
      <path d="M 58 42 C 96 72, 96 128, 58 158" stroke-width="3.8"/>
      <line x1="58" y1="42" x2="58" y2="158" stroke-width="2"/>
      <!-- Regalo volando alcanzado por flecha -->
      {gift(166, 100, 50, 44, 8)}
      <line x1="88" y1="100" x2="144" y2="100" stroke-width="3.4"/>
      <path d="M 88 100 L 76 93 M 88 100 L 76 107 M 98 100 L 86 93 M 98 100 L 86 107" stroke-width="2.4"/>
      {rays(166, 100, 36, 48, 6, 15)}
    """)

    # 48 - REGALO MIMO: Mimo con boina y camiseta de rayas encerrado en una caja invisible punteada
    svgs["48_regalo_mimo"] = wrap_svg(f"""
      <!-- Caja invisible de mimo punteada -->
      <rect x="68" y="32" width="124" height="142" rx="4" stroke-width="2.6" stroke-dasharray="7 6"/>
      {dude_head(130, 84, 19, "deadpan")}
      <!-- Boina francesa de mimo -->
      <ellipse cx="132" cy="64" rx="22" ry="7" fill="{WHITE}"/>
      <line x1="132" y1="53" x2="135" y2="57" stroke-width="2.6"/>
      <!-- Cuerpo con camiseta de rayas y palmas pegadas al cristal invisible -->
      <rect x="110" y="104" width="40" height="44" rx="4" fill="{WHITE}"/>
      <line x1="110" y1="116" x2="150" y2="116" stroke-width="2.2"/>
      <line x1="110" y1="128" x2="150" y2="128" stroke-width="2.2"/>
      <line x1="110" y1="140" x2="150" y2="140" stroke-width="2.2"/>
      <path d="M 110 116 L 74 106 M 74 94 V 118 M 150 116 L 186 106 M 186 94 V 118" />
      <path d="M 120 148 V 172 M 140 148 V 172" />
    """)

    # 49 - VER EL FUTURO: Bola de cristal mística estilo Ok Tarot con 3 cartas flotando dentro y rayos
    svgs["49_ver_el_futuro"] = wrap_svg(f"""
      {rays(130, 88, 58, 70, 9, 10)}
      <polygon points="90,168 170,168 156,144 104,144" fill="{WHITE}"/>
      <circle cx="130" cy="94" r="52" fill="{WHITE}"/>
      <!-- 3 mini cartas vistas en el futuro dentro de la esfera -->
      <rect x="98" y="76" width="20" height="30" rx="2" fill="{WHITE}" stroke-width="2.3" transform="rotate(-12 108 91)"/>
      <rect x="120" y="72" width="20" height="30" rx="2" fill="{WHITE}" stroke-width="2.3"/>
      <rect x="142" y="76" width="20" height="30" rx="2" fill="{WHITE}" stroke-width="2.3" transform="rotate(12 152 91)"/>
      {sparkle(130, 56, 6)}
    """)

    # 50 - REGALO KAMIKAZE: Personaje con sonrisa traviesa escondiendo 2 regalos detrás de la espalda (? / ?)
    svgs["50_regalo_kamikaze"] = wrap_svg(f"""
      <!-- Dos regalos asomando a izquierda y derecha detrás de la espalda -->
      {gift(74, 130, 36, 30, -16)}
      {gift(186, 130, 36, 30, 16)}
      <path d="M 98 172 V 114 C 98 98 162 98 162 114 V 172" fill="{WHITE}"/>
      {dude_head(130, 76, 22, "evil")}
      <text x="58" y="96" fill="{BLUE}" stroke="none" font-family="Shantell Sans, sans-serif" font-size="24" font-weight="800">?</text>
      <text x="190" y="96" fill="{BLUE}" stroke="none" font-family="Shantell Sans, sans-serif" font-size="24" font-weight="800">?</text>
    """)

    # 51 - PÁNICO EN EL TITANIC: Tabla/barquito en olas con regalo haciendo la pose de proa del Titanic
    svgs["51_panico_titanic"] = wrap_svg(f"""
      <!-- Olas del mar estilo minimal -->
      <path d="M 28 156 Q 48 142 68 156 Q 88 170 108 156 Q 128 142 148 156 Q 168 170 188 156 Q 208 142 232 156" stroke-width="3.2"/>
      <!-- Puerta flotante / proa -->
      <polygon points="62,146 198,136 184,152 72,154" fill="{WHITE}"/>
      <!-- Personaje haciendo pose 'soy el rey del mundo' sosteniendo el regalo en proa -->
      {dude_head(144, 78, 17, "scream")}
      <path d="M 142 95 L 136 140 M 140 106 L 106 96 M 140 106 L 178 88" />
      {gift(92, 92, 28, 24, -12)}
    """)

    # 52 - MODO ESTATUA: Personaje congelado en pose absurda sobre pedestal clásico con mosca en la nariz
    svgs["52_regalo_estatua"] = wrap_svg(f"""
      <rect x="82" y="152" width="96" height="22" rx="2" fill="{WHITE}"/>
      <line x1="74" y1="174" x2="186" y2="174" stroke-width="3.2"/>
      {dude_head(130, 68, 18, "deadpan")}
      <path d="M 130 86 V 126 L 112 152 M 130 126 L 148 152 M 130 98 L 96 78 M 130 98 L 166 112" />
      <!-- Mosca zumbando delante de su cara sin que pueda pestañear -->
      <path d="M 164 52 C 178 44 186 64 168 64" stroke-width="1.8" stroke-dasharray="3 3"/>
      <circle cx="164" cy="64" r="3.2" fill="{BLUE}" stroke="none"/>
      <ellipse cx="162" cy="59" rx="3" ry="4" fill="{WHITE}" stroke-width="1.6"/>
    """)

    # 53 - EL ARBITRAJE: Árbitro con silbato y tarjeta levantada decidiendo a dedo quién cambia regalo
    svgs["53_regalo_impostor"] = wrap_svg(f"""
      {dude_head(114, 86, 20, "evil")}
      <!-- Camiseta rayada de árbitro -->
      <rect x="92" y="106" width="44" height="58" rx="4" fill="{WHITE}"/>
      <line x1="104" y1="106" x2="104" y2="164" stroke-width="2.4"/>
      <line x1="114" y1="106" x2="114" y2="164" stroke-width="2.4"/>
      <line x1="124" y1="106" x2="124" y2="164" stroke-width="2.4"/>
      <!-- Mano alzando tarjeta de arbitraje + silbato -->
      <path d="M 136 120 L 172 82" />
      <rect x="162" y="42" width="28" height="40" rx="3" fill="{WHITE}"/>
      {rays(176, 62, 22, 30, 6, 0)}
      <circle cx="138" cy="94" r="5" fill="{WHITE}" stroke-width="2.3"/>
    """)

    # 54 - CARTA EN BLANCO: Guía sutilísima con esquinas en Azul FB2 para dibujar a mano encima
    svgs["54_carta_en_blanco"] = wrap_svg("""
      <path d="M 32 42 V 26 H 48 M 212 26 H 228 V 42 M 32 158 V 174 H 48 M 212 174 H 228 V 158" stroke-width="1.8" opacity="0.38"/>
    """, wobble=False)

    return svgs


def write_clean_poop_icon():
    """Icono de caca minimalista en Negro Clásico (#141414) para el texto en negro de la esquina."""
    ICON_DIR.mkdir(exist_ok=True)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
  <path d="M33 9 C30 15 39 16 37 22 C45 22 48 29 43 34 C52 35 55 46 46 51 C38 54 24 54 17 51 C9 46 12 35 21 34 C16 29 19 22 28 22 C26 16 32 13 33 9 Z"
        fill="{WHITE}" stroke="{BLACK}" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="26" cy="39" r="2.6" fill="{BLACK}"/>
  <circle cx="38" cy="39" r="2.6" fill="{BLACK}"/>
  <path d="M28 45 Q32 48 36 45" stroke="{BLACK}" stroke-width="3.2" stroke-linecap="round"/>
</svg>
"""
    (ICON_DIR / "caca.svg").write_text(svg, encoding="utf-8")


def archive_old_pngs_and_update_dataset():
    """Archiva los antiguos .png mixtos y deja todas las 54 cartas apuntando a sus .svg en Azul FB2."""
    archive_dir = ILUS_DIR / "archivo_nano_banana"
    archive_dir.mkdir(parents=True, exist_ok=True)
    for png in ILUS_DIR.glob("*.png"):
        shutil.move(str(png), str(archive_dir / png.name))

    json_path = DATOS_DIR / "cartas.json"
    data = json.loads(json_path.read_text(encoding="utf-8"))

    data["game"]["version"] = "3.0"
    data["game"]["tagline"] = "Minimalismo puro: Cartas en Azul FB2 + Texto en Negro + Contracarta Naranja YR68"
    data["game"]["back"] = {
        "lines": ["RE-GA-", "LO-IN-", "SER-VI-", "BLE"],
        "color": ORANGE,
        "bg": WHITE,
        "style": "giant_orange_on_white",
    }

    instant_effects = {"nope", "boomerang", "reflect", "karma", "redirect"}
    for card in data["cards"]:
        cid = card["id"]
        card["artwork"] = f"ilustraciones/{cid}.svg"
        card["is_instant"] = card.get("sim_effect") in instant_effects

    json_str = json.dumps(data, ensure_ascii=False, indent=2)
    json_path.write_text(json_str, encoding="utf-8")
    (DATOS_DIR / "cartas.js").write_text(
        f"window.AMIGO_INSERVIBLE_DATA = {json_str};\n", encoding="utf-8"
    )
    print(f"Dataset v3.0 actualizado: {len(data['cards'])} diseños en Azul FB2 + Contracarta Naranja YR68.")


def main():
    download_local_fonts()
    ILUS_DIR.mkdir(exist_ok=True)
    svgs = build_all_54_svgs()
    for cid, content in svgs.items():
        (ILUS_DIR / f"{cid}.svg").write_text(content, encoding="utf-8")
    print(f"Ilustraciones minimalistas FB2 generadas: {len(svgs)} archivos .svg")
    write_clean_poop_icon()
    archive_old_pngs_and_update_dataset()


if __name__ == "__main__":
    main()
