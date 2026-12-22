# -*- coding: utf-8 -*-
"""
Genera las 53 ilustraciones de cartas protagonizadas al 100% por el personaje
auténtico FLORK (calcetín abierto por abajo, morro alargado con línea de boca plana,
ojitos de punto diminutos y bracitos de palo con palma redonda rellena + 2 deditos en V,
idéntico a la imagen de referencia subida por el usuario), en trazo Negro Clásico (#141414)
interactuando con regalos y detalles exclusivamente en Azul Copic FB2 (#0066CC) sobre
fondo Blanco Puro (#FFFFFF).
"""
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ILUS_DIR = ROOT / "ilustraciones"

BLACK = "#141414"   # Trazo auténtico del personaje Flork
BLUE = "#0066CC"    # Único color de acento en las cartas (regalos, accesorios, marcos)
WHITE = "#FFFFFF"   # Fondo blanco puro


def wrap_svg(inner: str, wobble: bool = True) -> str:
    filt = """
  <defs>
    <filter id="marker" x="-8%" y="-8%" width="116%" height="116%">
      <feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="7" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="1.15" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
  </defs>""" if wobble else ""
    g_attr = ' filter="url(#marker)"' if wobble else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200" fill="none">
  <rect width="260" height="200" fill="{WHITE}"/>{filt}
  <g{g_attr} stroke-linecap="round" stroke-linejoin="round">
    {inner}
  </g>
</svg>
"""


def flork_hand(x1, y1, x2, y2, prongs=True, stroke_w=4.0, r=4.6, spread_deg=26, finger_len=9.5):
    """
    Brazo de palo auténtico de Flork que cruza desde (x1,y1) hasta (x2,y2),
    terminando en un círculo negro sólido y 2 deditos cortos en V (\bullet + V).
    """
    dx, dy = x2 - x1, y2 - y1
    ang = math.atan2(dy, dx)
    parts = [f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BLACK}" stroke-width="{stroke_w}"/>']
    parts.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="{r}" fill="{BLACK}"/>')
    if prongs:
        for sign in (-1, 1):
            fa = ang + math.radians(sign * spread_deg)
            fx = x2 + (r + finger_len * 0.7) * math.cos(fa)
            fy = y2 + (r + finger_len * 0.7) * math.sin(fa)
            parts.append(
                f'<line x1="{x2:.1f}" y1="{y2:.1f}" x2="{fx:.1f}" y2="{fy:.1f}" '
                f'stroke="{BLACK}" stroke-width="{stroke_w * 0.88:.1f}"/>'
            )
    return "".join(parts)


def flork(
    x=120,
    y=118,
    s=1.0,
    flip=False,
    tilt=0,
    eyes="classic",
    mouth="flat",
    arm_l=None,
    arm_r=None,
    hat=None,
    extra_head="",
):
    """
    Anatomía 1:1 del personaje Flork subido por el usuario:
    - Calcetín abierto por abajo (sin pies ni línea inferior).
    - Arco continuo espalda -> cabeza -> morro saliente -> boca horizontal profunda.
    - Pecho delantero metido debajo del morro (creando la barbilla/morro característica).
    - Ojitos de punto diminutos asimétricos.
    - Bracitos finos con mano redonda negra y 2 deditos en V.
    Coordenadas locales: cabeza/morro en torno a (0..-32), base abierta en y=+62.
    """
    sx = -s if flip else s
    p = [f'<g transform="translate({x},{y}) rotate({tilt}) scale({sx},{s})">']

    # Brazo trasero (sale de la parte superior/frontal o hombro lejano, detrás o sobre la cabeza)
    if arm_r == "up":
        p.append(flork_hand(38, -22, 36, -64))
    elif isinstance(arm_r, tuple):
        p.append(flork_hand(*arm_r))

    # Máscara blanca opaca del cuerpo (sin trazo en la base abierta!)
    if mouth == "scream":
        p.append(
            f'<path d="M -46 64 C -45 10, -28 -24, 12 -29 C 38 -32, 62 -20, 64 -10 '
            f'L 24 -2 L 56 12 C 42 16, 26 14, 18 12 C 28 28, 34 46, 36 64 Z" fill="{WHITE}"/>'
        )
        # Trazo cuerpo con boca abierta gritando tipo marioneta
        p.append(
            f'<path d="M -46 64 C -45 10, -28 -24, 12 -29 C 38 -32, 62 -20, 64 -10 '
            f'C 64 -4, 42 -2, 16 -1 L 56 12 C 44 16, 24 14, 12 11" '
            f'stroke="{BLACK}" stroke-width="4.4" fill="none"/>'
        )
        p.append(
            f'<path d="M 22 13 C 30 30, 34 46, 36 64" stroke="{BLACK}" stroke-width="4.4" fill="none"/>'
        )
    else:
        p.append(
            f'<path d="M -46 64 C -45 10, -28 -24, 12 -29 C 38 -32, 62 -19, 64 -7 '
            f'C 65 0, 48 2, 22 2 C 31 21, 36 43, 38 64 Z" fill="{WHITE}"/>'
        )
        # Trazo 1: Espalda -> Cabeza -> Morro -> Boca plana larga hacia adentro
        p.append(
            f'<path d="M -46 64 C -45 10, -28 -24, 12 -29 C 38 -32, 62 -19, 64 -7 '
            f'C 65 0, 46 2, -4 3" stroke="{BLACK}" stroke-width="4.4" fill="none"/>'
        )
        # Trazo 2: Pecho delantero que nace debajo del morro hasta abajo (abierto)
        p.append(
            f'<path d="M 22 2 C 31 21, 36 43, 38 64" stroke="{BLACK}" stroke-width="4.4" fill="none"/>'
        )
        if mouth == "blep":
            p.append(f'<path d="M 32 2 C 32 11, 42 11, 42 2" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.6"/>')
        elif mouth == "tape":
            p.append(
                f'<rect x="12" y="-7" width="36" height="10" rx="2" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.4" transform="rotate(14 30 -2)"/>'
                f'<rect x="12" y="-7" width="36" height="10" rx="2" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.4" transform="rotate(-14 30 -2)"/>'
            )

    # Ojos de Flork
    if eyes == "classic":
        p.append(
            f'<circle cx="11" cy="-10" r="2.4" fill="{BLACK}"/>'
            f'<circle cx="40" cy="-13" r="2.4" fill="{BLACK}"/>'
        )
    elif eyes == "evil":
        p.append(
            f'<path d="M 4 -17 L 17 -12 M 47 -20 L 34 -14" stroke="{BLACK}" stroke-width="3.2"/>'
            f'<circle cx="12" cy="-10" r="2.4" fill="{BLACK}"/>'
            f'<circle cx="40" cy="-13" r="2.4" fill="{BLACK}"/>'
        )
    elif eyes == "squint":
        p.append(
            f'<line x1="5" y1="-11" x2="17" y2="-11" stroke="{BLACK}" stroke-width="3.2"/>'
            f'<line x1="34" y1="-14" x2="46" y2="-14" stroke="{BLACK}" stroke-width="3.2"/>'
        )
    elif eyes == "panic":
        p.append(
            f'<circle cx="11" cy="-11" r="4.6" fill="{WHITE}" stroke="{BLACK}" stroke-width="2.6"/>'
            f'<circle cx="11" cy="-11" r="1.6" fill="{BLACK}"/>'
            f'<circle cx="40" cy="-14" r="4.6" fill="{WHITE}" stroke="{BLACK}" stroke-width="2.6"/>'
            f'<circle cx="40" cy="-14" r="1.6" fill="{BLACK}"/>'
            f'<path d="M -18 -14 C -24 -6 -14 -4 -18 -14 Z" fill="{BLUE}" stroke="{BLUE}" stroke-width="1.5"/>'
        )
    elif eyes == "cry":
        p.append(
            f'<path d="M 6 -14 L 14 -10 L 6 -6 M 44 -17 L 36 -13 L 44 -9" stroke="{BLACK}" stroke-width="2.8" fill="none"/>'
            f'<path d="M 9 -9 C -6 -4, -18 16, -20 42" stroke="{BLUE}" stroke-width="4.5" fill="none"/>'
            f'<path d="M 41 -12 C 58 -8, 70 12, 72 40" stroke="{BLUE}" stroke-width="4.5" fill="none"/>'
        )
    elif eyes == "shades":
        p.append(
            f'<rect x="3" y="-18" width="19" height="11" rx="2" fill="{BLACK}"/>'
            f'<rect x="29" y="-20" width="20" height="11" rx="2" fill="{BLACK}"/>'
            f'<line x1="-10" y1="-13" x2="49" y2="-16" stroke="{BLACK}" stroke-width="3"/>'
        )
    elif eyes == "sleep":
        p.append(
            f'<path d="M 6 -10 Q 11 -5 16 -10 M 35 -13 Q 40 -8 45 -13" stroke="{BLACK}" stroke-width="2.8" fill="none"/>'
        )
    elif eyes == "dizzy":
        p.append(
            f'<path d="M 7 -14 L 15 -6 M 15 -14 L 7 -6 M 36 -17 L 44 -9 M 44 -17 L 36 -9" stroke="{BLACK}" stroke-width="2.6"/>'
        )
    elif eyes == "love":
        p.append(
            f'<path d="M 11 -6 C 3 -13 7 -21 11 -15 C 15 -21 19 -13 11 -6 Z" fill="{BLUE}"/>'
            f'<path d="M 40 -9 C 32 -16 36 -24 40 -18 C 44 -24 48 -16 40 -9 Z" fill="{BLUE}"/>'
        )

    # Sombreros / accesorios opcionales en Azul FB2
    if hat == "crown":
        p.append(f'<polygon points="-6,-27 -2,-46 10,-34 22,-48 30,-28" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>')
    elif hat == "cap_back":
        p.append(
            f'<path d="M -14 -23 C -10 -44, 28 -44, 32 -25 Z" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>'
            f'<line x1="-30" y1="-22" x2="32" y2="-25" stroke="{BLACK}" stroke-width="3.8"/>'
        )
    elif hat == "chavo":
        p.append(
            f'<path d="M -14 -22 C -12 -43, 28 -44, 34 -25 Z" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.8"/>'
            f'<path d="M -12 -22 V -4 C -12 1 -3 1 -3 -5 V -23" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.6"/>'
            f'<line x1="20" y1="-26" x2="46" y2="-28" stroke="{BLACK}" stroke-width="3.2"/>'
        )
    elif hat == "party":
        p.append(
            f'<polygon points="-4,-26 14,-64 28,-27" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>'
            f'<circle cx="14" cy="-67" r="4.5" fill="{WHITE}" stroke="{BLUE}" stroke-width="2.6"/>'
        )
    elif hat == "sherlock":
        p.append(
            f'<path d="M -14 -23 C -10 -44, 28 -44, 34 -25 Z" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.8"/>'
            f'<line x1="-26" y1="-22" x2="48" y2="-26" stroke="{BLACK}" stroke-width="3.2"/>'
        )
    elif hat == "robin":
        p.append(
            f'<polygon points="-18,-21 16,-44 40,-24" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.8"/>'
            f'<path d="M -6 -34 C -24 -52 -32 -48 -14 -28" fill="{WHITE}" stroke="{BLUE}" stroke-width="2.6"/>'
        )
    elif hat == "beret":
        p.append(
            f'<ellipse cx="8" cy="-32" rx="22" ry="7" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.8" transform="rotate(-8 8 -32)"/>'
            f'<line x1="8" y1="-42" x2="10" y2="-38" stroke="{BLACK}" stroke-width="2.8"/>'
        )

    if extra_head:
        p.append(extra_head)

    # Brazo delantero (nace dentro del pecho como en la imagen original de Flork!)
    if arm_l == "up":
        p.append(flork_hand(-18, 22, -26, -54))
    elif isinstance(arm_l, tuple):
        p.append(flork_hand(*arm_l))

    p.append("</g>")
    return "".join(p)


def blue_gift(x, y, w=40, h=34, tilt=0, solid=False):
    """Regalo dibujado a mano en Azul Copic FB2 (#0066CC) para destacar junto a Flork."""
    hw, hh = w / 2, h / 2
    lid_h = max(7, h * 0.25)
    fill_c = BLUE if solid else WHITE
    rib_c = WHITE if solid else BLUE
    bw, bh = max(8, w * 0.28), max(7, h * 0.26)
    return f"""<g transform="translate({x},{y}) rotate({tilt})">
      <rect x="{-hw+2:.1f}" y="{-hh+lid_h:.1f}" width="{w-4:.1f}" height="{h-lid_h:.1f}" rx="2" fill="{fill_c}" stroke="{BLUE}" stroke-width="3.2"/>
      <rect x="{-hw:.1f}" y="{-hh:.1f}" width="{w:.1f}" height="{lid_h:.1f}" rx="2" fill="{fill_c}" stroke="{BLUE}" stroke-width="3.2"/>
      <line x1="0" y1="{-hh+2:.1f}" x2="0" y2="{hh-2:.1f}" stroke="{rib_c}" stroke-width="3"/>
      <line x1="{-hw+4:.1f}" y1="{2:.1f}" x2="{hw-4:.1f}" y2="{2:.1f}" stroke="{rib_c}" stroke-width="2.6"/>
      <path d="M 0 {-hh:.1f} C {-bw:.1f} {-hh-bh:.1f}, {-bw*1.15:.1f} {-hh+2:.1f}, 0 {-hh:.1f} C {bw*1.15:.1f} {-hh+2:.1f}, {bw:.1f} {-hh-bh:.1f}, 0 {-hh:.1f} Z"
            fill="{WHITE}" stroke="{BLUE}" stroke-width="2.8"/>
    </g>"""


def rays_blue(cx, cy, r1=32, r2=42, n=7, offset=0):
    out = []
    for i in range(n):
        a = math.radians(offset + i * (360.0 / n))
        out.append(
            f'<line x1="{cx + r1*math.cos(a):.1f}" y1="{cy + r1*math.sin(a):.1f}" '
            f'x2="{cx + r2*math.cos(a):.1f}" y2="{cy + r2*math.sin(a):.1f}" stroke="{BLUE}" stroke-width="2.3"/>'
        )
    return "".join(out)


def sparkle_blue(x, y, s=8):
    return (
        f'<path d="M {x} {y-s} Q {x} {y} {x+s} {y} Q {x} {y} {x} {y+s} '
        f'Q {x} {y} {x-s} {y} Q {x} {y} {x} {y-s} Z" fill="{BLUE}" stroke="{BLUE}" stroke-width="1.5"/>'
    )


def build_all_flork_svgs() -> dict:
    svgs = {}

    # 01 - REGALO MÍNION: Flork entrecerrando los ojos mirando un regalo microscópico en su manita en V
    svgs["01_regalo_minion"] = wrap_svg(f"""
      {flork(96, 122, 0.95, eyes="squint", arm_l=(-10, 26, 62, 2), arm_r=None)}
      {rays_blue(176, 114, 14, 23, 8, 10)}
      {blue_gift(176, 114, 12, 11, -8, solid=True)}
      <text x="196" y="96" fill="{BLUE}" font-family="Rubik, sans-serif" font-size="11" font-weight="900">MINI</text>
    """)

    # 02 - REGALO EQUILIBRISTA: Flork con los dos brazos arriba (pose original \o/) haciendo equilibrio con torre de 3 cajas
    svgs["02_regalo_equilibrista"] = wrap_svg(f"""
      {flork(124, 132, 0.86, eyes="panic", arm_l="up", arm_r="up")}
      {blue_gift(132, 82, 36, 22, -7, solid=True)}
      {blue_gift(128, 57, 27, 18, 9)}
      {blue_gift(134, 37, 19, 14, -11, solid=True)}
      <path d="M 88 58 Q 82 68 88 78 M 174 48 Q 180 58 174 68" stroke="{BLUE}" stroke-width="2.4"/>
    """)

    # 03 - VA A SER QUE NO: Flork impasible levantando una mano gigante azul de STOP frente a su morro
    svgs["03_va_a_ser_que_no"] = wrap_svg(f"""
      {flork(88, 122, 0.95, eyes="classic", arm_l=(-8, 28, 68, 4))}
      {rays_blue(184, 96, 42, 52, 9, 12)}
      <path d="M 164 134 V 84 C 164 78 172 78 172 84 V 100
               V 70 C 172 64 181 64 181 70 V 98
               V 66 C 181 60 190 60 190 66 V 98
               V 74 C 190 68 198 68 198 74 V 108
               C 205 98 214 102 209 112 C 203 124 198 130 195 134 Z"
            fill="{BLUE}" stroke="{BLACK}" stroke-width="3.2"/>
    """)

    # 04 - REGALO GLOTÓN: Flork echado hacia atrás intentando abarcar una caja azul gigantesca
    svgs["04_regalo_gloton"] = wrap_svg(f"""
      {flork(68, 126, 0.88, tilt=-10, eyes="panic", arm_l=(-10, 22, 62, -6), arm_r=(26, 12, 74, 24))}
      {blue_gift(172, 106, 92, 82, 5, solid=True)}
      <path d="M 42 84 Q 36 92 42 100" stroke="{BLUE}" stroke-width="2.4"/>
    """)

    # 05 - REGALO KILIMANJARO: Flork haciendo la pose \o/ de victoria en la cima de una montaña de regalos
    svgs["05_regalo_kilimanjaro"] = wrap_svg(f"""
      {flork(128, 72, 0.62, eyes="classic", arm_l="up", arm_r="up")}
      {blue_gift(80, 162, 34, 26, -2)}
      {blue_gift(116, 162, 34, 26, 1, solid=True)}
      {blue_gift(152, 162, 34, 26, -1)}
      {blue_gift(188, 162, 34, 26, 2, solid=True)}
      {blue_gift(100, 132, 33, 25, 2, solid=True)}
      {blue_gift(136, 132, 33, 25, -2)}
      {blue_gift(172, 132, 33, 25, 1, solid=True)}
      {blue_gift(128, 103, 36, 25, 0)}
    """)

    # 06 - REGALO ESPÍA: Flork asomando el morro y los ojitos desde dentro de una caja azul entreabierta
    svgs["06_regalo_espia"] = wrap_svg(f"""
      {flork(124, 114, 0.82, eyes="evil", arm_l=(-22, 18, -48, -2), arm_r=(32, 12, 58, -4))}
      <rect x="68" y="114" width="124" height="64" rx="3" fill="{WHITE}" stroke="{BLUE}" stroke-width="3.6"/>
      <line x1="130" y1="114" x2="130" y2="178" stroke="{BLUE}" stroke-width="3.6"/>
      <g transform="translate(130,66) rotate(-12)">
        <rect x="-66" y="-10" width="132" height="18" rx="3" fill="{BLUE}" stroke="{BLUE}" stroke-width="3"/>
        <path d="M 0 -10 C -22 -30 -30 -10 0 -10 C 30 -10 22 -30 0 -10 Z" fill="{WHITE}" stroke="{BLUE}" stroke-width="3"/>
      </g>
    """)

    # 07 - REGALO INFINITO: Dos Florks pasándose una caja-patata-caliente en bucle infinito ∞
    svgs["07_regalo_infinito"] = wrap_svg(f"""
      <path d="M 130 98 C 104 64, 58 66, 58 98 C 58 130, 104 132, 130 98
               C 156 64, 202 66, 202 98 C 202 130, 156 132, 130 98 Z" stroke="{BLUE}" stroke-width="3" stroke-dasharray="6 5"/>
      {flork(52, 138, 0.62, eyes="panic", arm_l=(-8, 18, 48, -14))}
      {flork(208, 138, 0.62, flip=True, eyes="panic", arm_l=(-8, 18, 48, -14))}
      {blue_gift(130, 96, 32, 27, -10, solid=True)}
      <path d="M 122 58 Q 118 46 126 38 M 138 56 Q 134 44 142 36" stroke="{BLUE}" stroke-width="2.3"/>
    """)

    # 08 - REGALO 360°: Flork empujando alegremente un regalo esférico gigante con lazo
    svgs["08_regalo_360"] = wrap_svg(f"""
      {flork(72, 122, 0.88, eyes="classic", arm_l=(-10, 22, 52, -4), arm_r=(24, 6, 58, 16))}
      <g transform="translate(174,114) rotate(18)">
        <circle cx="0" cy="0" r="40" fill="{BLUE}" stroke="{BLACK}" stroke-width="3.4"/>
        <path d="M -40 0 Q 0 12 40 0 M 0 -40 Q 12 0 0 40" stroke="{WHITE}" stroke-width="3"/>
        <path d="M 0 -40 C -20 -62 -28 -40 0 -40 C 28 -40 20 -62 0 -40 Z" fill="{WHITE}" stroke="{BLUE}" stroke-width="3"/>
      </g>
    """)

    # 09 - MARTY MCFLY: Flork con gafas subido a un monopatín volador azul con rayos y regalo
    svgs["09_regalo_marty_mcfly"] = wrap_svg(f"""
      {flork(118, 98, 0.78, eyes="shades", arm_l=(-12, 18, -48, -10), arm_r=(26, 8, 58, -4))}
      {blue_gift(172, 92, 28, 24, 8, solid=True)}
      <g transform="translate(130,152) rotate(-6)">
        <rect x="-68" y="-8" width="136" height="15" rx="7" fill="{BLUE}" stroke="{BLACK}" stroke-width="3.2"/>
        <ellipse cx="-42" cy="11" rx="13" ry="4.5" fill="{WHITE}" stroke="{BLUE}" stroke-width="2.4"/>
        <ellipse cx="42" cy="11" rx="13" ry="4.5" fill="{WHITE}" stroke="{BLUE}" stroke-width="2.4"/>
      </g>
      <path d="M 30 132 L 50 126 L 42 140 L 60 136 M 200 112 L 220 106 L 212 120 L 230 116" stroke="{BLUE}" stroke-width="2.5"/>
    """)

    # 10 - REGALO CADUCADO: Flork saliendo de un cubo de basura con los brazos en alto \o/ y una carta azul rescatada
    svgs["10_regalo_caducado"] = wrap_svg(f"""
      {flork(126, 98, 0.76, eyes="classic", arm_l="up", arm_r="up")}
      <g transform="translate(104,40) rotate(-14)">
        <rect x="-13" y="-18" width="26" height="36" rx="3" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.8"/>
      </g>
      <polygon points="84,120 176,120 166,180 94,180" fill="{WHITE}" stroke="{BLUE}" stroke-width="3.6"/>
      <rect x="78" y="112" width="104" height="10" rx="3" fill="{BLUE}" stroke="{BLUE}" stroke-width="2.6"/>
      <line x1="108" y1="130" x2="111" y2="170" stroke="{BLUE}" stroke-width="2.4"/>
      <line x1="130" y1="130" x2="130" y2="170" stroke="{BLUE}" stroke-width="2.4"/>
      <line x1="152" y1="130" x2="149" y2="170" stroke="{BLUE}" stroke-width="2.4"/>
    """)

    # 11 - REGALO BUMERÁN: Flork recibiendo un golpetazo en la nuca de un regalo-bumerán azul que vuelve
    svgs["11_regalo_bumeran"] = wrap_svg(f"""
      {flork(142, 126, 0.9, eyes="dizzy", arm_l=(-14, 24, -44, -6), arm_r=(26, 16, 56, -8))}
      <path d="M 196 66 C 170 28, 86 28, 88 78" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="6 5"/>
      <g transform="translate(82,86) rotate(-25)">
        <path d="M -30 -8 C -8 -24, 14 -24, 32 10 C 35 16, 26 20, 20 12 C 6 -8, -8 -8, -24 3 C -32 8, -36 -2, -30 -8 Z"
              fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>
      </g>
      {rays_blue(108, 92, 10, 20, 5, 160)}
    """)

    # 12 - REGALO DEL CHAVO: Dos Florks (uno con gorra del Chavo) pasando todos los regalos a la izquierda
    svgs["12_regalo_del_chavo"] = wrap_svg(f"""
      <line x1="196" y1="36" x2="64" y2="36" stroke="{BLUE}" stroke-width="3.8"/>
      <path d="M 80 24 L 62 36 L 80 48" stroke="{BLUE}" stroke-width="3.8"/>
      {flork(88, 130, 0.72, flip=True, eyes="classic", hat="chavo", arm_l=(-10, 20, 46, 4))}
      {flork(192, 130, 0.72, flip=True, eyes="classic", arm_l=(-10, 20, 46, 4))}
      {blue_gift(42, 132, 26, 22, -10, solid=True)}
      {blue_gift(142, 132, 26, 22, -10, solid=True)}
    """)

    # 13 - MANOS ATADAS: Flork con los bracitos atados a la espalda mordiendo el lazo del regalo con el morro
    svgs["13_regalo_manos_atadas"] = wrap_svg(f"""
      {flork(88, 124, 0.9, tilt=12, eyes="evil", arm_l=(-14, 24, -56, 18), arm_r=(-8, 14, -54, 6))}
      <path d="M 34 122 C 24 114 24 142 36 134" stroke="{BLUE}" stroke-width="3.4"/>
      {blue_gift(186, 128, 46, 40, -6, solid=True)}
      <path d="M 146 122 Q 160 116 172 110" stroke="{BLUE}" stroke-width="3.2"/>
    """)

    # 14 - REGALO RAPERO: Flork con gorra hacia atrás, gafas de sol y micrófono soltando rimas
    svgs["14_regalo_rapero"] = wrap_svg(f"""
      {flork(106, 124, 0.92, eyes="shades", hat="cap_back", arm_l=(-8, 26, 58, -8), arm_r="up")}
      <g transform="translate(174,104) rotate(24)">
        <rect x="-4" y="0" width="8" height="26" rx="2" fill="{BLACK}"/>
        <circle cx="0" cy="-7" r="9" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.8"/>
      </g>
      <path d="M 200 66 V 42 L 218 36 V 60" stroke="{BLUE}" stroke-width="2.6"/>
      <circle cx="197" cy="66" r="4" fill="{BLUE}"/>
      <circle cx="215" cy="60" r="4" fill="{BLUE}"/>
    """)

    # 15 - REGALO DEL MESÍAS: Flork con aureola azul y brazos \o/ intercambiando a dedo dos regalos flotantes
    svgs["15_regalo_del_mesias"] = wrap_svg(f"""
      <ellipse cx="128" cy="34" rx="24" ry="6" stroke="{BLUE}" stroke-width="3.4"/>
      {flork(124, 108, 0.78, eyes="classic", arm_l=(-18, 18, -68, -22), arm_r=(32, -10, 82, -26))}
      {blue_gift(54, 142, 32, 27, -12, solid=True)}
      {blue_gift(206, 142, 32, 27, 12, solid=True)}
      <path d="M 84 150 Q 130 172 176 150" stroke="{BLUE}" stroke-width="2.6" stroke-dasharray="5 4"/>
    """)

    # 16 - REGALO CUÁNTICO: Flork con orejitas de gato saliendo de una caja mitad sólida mitad punteada con '?'
    svgs["16_regalo_cuantico"] = wrap_svg(f"""
      {flork(124, 96, 0.76, eyes="classic", arm_l="up", arm_r="up",
             extra_head=f'<polygon points="-8,-26 -2,-46 10,-29" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/><polygon points="16,-29 26,-47 32,-26" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>')}
      <rect x="78" y="114" width="52" height="62" fill="{BLUE}" stroke="{BLACK}" stroke-width="3.2"/>
      <rect x="130" y="114" width="52" height="62" fill="{WHITE}" stroke="{BLUE}" stroke-width="3.2" stroke-dasharray="6 5"/>
      <text x="46" y="116" fill="{BLUE}" font-family="Shantell Sans, sans-serif" font-size="28" font-weight="800">?</text>
      <text x="198" y="116" fill="{BLUE}" font-family="Shantell Sans, sans-serif" font-size="28" font-weight="800">?</text>
    """)

    # 17 - REGALO CONGELADO: Flork y su regalo congelados dentro de un bloque gigante de hielo azul
    svgs["17_regalo_congelado"] = wrap_svg(f"""
      <path d="M 64 28 H 196 V 162 L 182 178 L 170 162 L 146 174 L 134 162 H 94 L 82 176 L 72 162 H 64 Z"
            fill="{WHITE}" stroke="{BLUE}" stroke-width="3.6"/>
      <line x1="78" y1="48" x2="98" y2="36" stroke="{BLUE}" stroke-width="2.4"/>
      <line x1="78" y1="60" x2="110" y2="40" stroke="{BLUE}" stroke-width="2.4"/>
      {flork(106, 114, 0.72, eyes="panic", arm_l=(-10, 20, 44, 12))}
      {blue_gift(158, 126, 30, 26, 6, solid=True)}
      {sparkle_blue(46, 70, 7)}
      {sparkle_blue(214, 96, 8)}
    """)

    # 18 - REGALO MUDO: Flork con dos tiras de esparadrapo azul en X tapándole el morro
    svgs["18_regalo_mudo"] = wrap_svg(f"""
      {flork(118, 120, 1.05, eyes="panic", mouth="tape", arm_l=(-18, 26, -44, -8), arm_r=(32, 16, 62, -10))}
    """)

    # 19 - REGALO DUPLICADO: Flork sosteniendo orgulloso un desatascador con un lazo azul gigante
    svgs["19_regalo_duplicado"] = wrap_svg(f"""
      {flork(88, 124, 0.92, eyes="classic", arm_l=(-8, 24, 66, 2))}
      {rays_blue(176, 72, 26, 36, 7, 15)}
      <rect x="172" y="42" width="8" height="98" rx="2" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>
      <path d="M 150 162 C 150 138 202 138 202 162 Z" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>
      <path d="M 176 74 C 150 52 146 86 176 76 C 206 86 202 52 176 74 Z" fill="{BLUE}" stroke="{BLUE}" stroke-width="2.6"/>
    """)

    # 20 - REGALO BLING: Flork con gafas y pose \o/ deslumbrado ante un regalo-diamante azul brillante
    svgs["20_regalo_bling"] = wrap_svg(f"""
      {flork(78, 126, 0.86, eyes="shades", arm_l="up", arm_r=(-4, 22, 54, 4))}
      <polygon points="154,74 202,74 218,96 178,154 138,96" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>
      <path d="M 138 96 H 218 M 154 74 L 178 154 L 202 74" stroke="{WHITE}" stroke-width="2.2"/>
      {sparkle_blue(144, 48, 8)}
      {sparkle_blue(214, 54, 9)}
      {sparkle_blue(216, 140, 7)}
    """)

    # 21 - INTERCAMBIO DE ALMAS: Flork titiritero arriba moviendo con hilos azules a dos mini Florks abajo
    svgs["21_intercambio_almas"] = wrap_svg(f"""
      {flork(124, 56, 0.62, eyes="evil", arm_l=(-16, 20, -68, 28), arm_r=(30, 10, 82, 24))}
      <line x1="68" y1="74" x2="188" y2="74" stroke="{BLUE}" stroke-width="3.6"/>
      <path d="M 78 74 V 126 M 178 74 V 126" stroke="{BLUE}" stroke-width="2" stroke-dasharray="4 3"/>
      {flork(74, 152, 0.52, eyes="dizzy", arm_l=(-6, 18, 48, 4))}
      {flork(186, 152, 0.52, flip=True, eyes="dizzy", arm_l=(-6, 18, 48, 4))}
      {blue_gift(130, 152, 28, 24, 0, solid=True)}
    """)

    # 22 - REGALO DESCARTO: Flork travieso cambiando 1 sola carta por un abanico de 4 cartas azules
    svgs["22_regalo_descarto"] = wrap_svg(f"""
      {flork(78, 126, 0.86, eyes="evil", arm_l=(-8, 22, 54, -2))}
      <g transform="translate(178,108)">
        <rect x="-26" y="-34" width="30" height="46" rx="3" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.6" transform="rotate(-20)"/>
        <rect x="-14" y="-36" width="30" height="46" rx="3" fill="{WHITE}" stroke="{BLUE}" stroke-width="2.6" transform="rotate(-5)"/>
        <rect x="-2" y="-36" width="30" height="46" rx="3" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.6" transform="rotate(10)"/>
        <rect x="10" y="-34" width="30" height="46" rx="3" fill="{WHITE}" stroke="{BLUE}" stroke-width="2.6" transform="rotate(24)"/>
      </g>
    """)

    # 23 - REGALO BRINDIS: Flork alzando una copa azul para brindar mientras se lleva un regalo
    svgs["23_regalo_alcoholico"] = wrap_svg(f"""
      {flork(102, 126, 0.9, eyes="classic", mouth="blep", arm_l=(-14, 24, -52, 16), arm_r=(32, 4, 68, -28))}
      {blue_gift(48, 142, 32, 28, -10, solid=True)}
      <g transform="translate(182,84) rotate(12)">
        <polygon points="-16,-22 16,-22 10,18 -10,18" fill="{WHITE}" stroke="{BLUE}" stroke-width="3"/>
        <polygon points="-12,-6 12,-6 9,15 -9,15" fill="{BLUE}"/>
      </g>
      {rays_blue(184, 50, 8, 17, 5, -90)}
    """)

    # 24 - PASO A LA DERECHA: Dos Florks empujando sincronizados sus regalos hacia la derecha
    svgs["24_regalo_generalisimo"] = wrap_svg(f"""
      <line x1="64" y1="36" x2="196" y2="36" stroke="{BLUE}" stroke-width="3.8"/>
      <path d="M 180 24 L 198 36 L 180 48" stroke="{BLUE}" stroke-width="3.8"/>
      {flork(68, 130, 0.72, eyes="classic", arm_l=(-10, 20, 46, 4))}
      {flork(168, 130, 0.72, eyes="classic", arm_l=(-10, 20, 46, 4))}
      {blue_gift(118, 132, 26, 22, 10, solid=True)}
      {blue_gift(218, 132, 26, 22, 10, solid=True)}
    """)

    # 25 - BOMBA CONTRARRELOJ: Flork gritando con brazos \o/ y un regalo-bomba '0:04' chisporroteando
    svgs["25_bomba_contrarreloj"] = wrap_svg(f"""
      {flork(84, 126, 0.88, eyes="panic", mouth="scream", arm_l="up", arm_r="up")}
      <circle cx="182" cy="122" r="38" fill="{BLUE}" stroke="{BLACK}" stroke-width="3.4"/>
      <path d="M 182 84 C 182 62 206 58 214 68" stroke="{BLACK}" stroke-width="3.2"/>
      {rays_blue(216, 70, 5, 14, 7, 10)}
      <rect x="156" y="108" width="52" height="26" rx="4" fill="{WHITE}" stroke="{BLACK}" stroke-width="2.4"/>
      <text x="182" y="126" text-anchor="middle" fill="{BLACK}" font-family="Rubik, sans-serif" font-size="16" font-weight="900">0:04</text>
    """)

    # 26 - REGALO FESTIVO: Flork con gorro festivo abrazando un regalo recargado de lazos y estrellas
    svgs["26_regalo_festivo"] = wrap_svg(f"""
      {flork(84, 128, 0.85, eyes="love", hat="party", arm_l=(-8, 22, 54, 6))}
      {blue_gift(174, 128, 56, 48, 4, solid=True)}
      {sparkle_blue(174, 68, 10)}
      {sparkle_blue(216, 88, 7)}
      {sparkle_blue(138, 78, 7)}
    """)

    # 27 - SEVILLA Y ROMA: Dos Florks saltando desde ambos lados hacia una silla con un regalo encima
    svgs["27_sevilla_roma"] = wrap_svg(f"""
      <path d="M 112 78 V 172 M 148 78 V 172 M 112 132 H 150 M 112 94 H 148" stroke="{BLACK}" stroke-width="3.6"/>
      {blue_gift(130, 114, 28, 24, -4, solid=True)}
      {flork(54, 126, 0.68, tilt=14, eyes="panic", arm_l="up", arm_r=(24, 6, 56, -8))}
      {flork(206, 126, 0.68, flip=True, tilt=14, eyes="evil", arm_l="up", arm_r=(24, 6, 56, -8))}
    """)

    # 28 - REGALO CEGATO: Flork con venda azul en los ojos a punto de abrazar un cactus en vez del regalo
    svgs["28_regalo_cegato"] = wrap_svg(f"""
      {blue_gift(44, 148, 30, 26, -8, solid=True)}
      {flork(114, 124, 0.88, eyes="classic", arm_l=(-6, 20, 56, -4), arm_r=(26, 8, 60, 10),
             extra_head=f'<rect x="-14" y="-19" width="66" height="11" rx="3" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.6"/><path d="M -14 -14 L -28 -20 M -14 -12 L -26 -4" stroke="{BLUE}" stroke-width="2.8"/>')}
      <polygon points="184,144 216,144 210,176 190,176" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>
      <path d="M 194 144 V 84 C 194 74 206 74 206 84 V 144" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>
      <path d="M 194 114 H 180 V 96 M 206 106 H 220 V 88" stroke="{BLUE}" stroke-width="4"/>
    """)

    # 29 - REGALO POKÉMON: Flork con orejitas saliendo feliz (\o/) de dentro de una Pokéball abierta
    svgs["29_regalo_pokemon"] = wrap_svg(f"""
      {flork(126, 108, 0.72, eyes="classic", arm_l="up", arm_r="up")}
      <path d="M 78 130 A 52 52 0 0 0 182 130 Z" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.4"/>
      <g transform="translate(130,66) rotate(-20)">
        <path d="M -48 0 A 48 48 0 0 1 48 0 Z" fill="{BLUE}" stroke="{BLACK}" stroke-width="3.4"/>
        <circle cx="0" cy="0" r="9" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>
      </g>
    """)

    # 30 - REGALO WALLAPOP: Flork subastador golpeando con mazo junto a un regalo con cartel de '1€'
    svgs["30_regalo_wallapop"] = wrap_svg(f"""
      {flork(78, 126, 0.86, eyes="evil", arm_l=(-8, 22, 48, -22))}
      <g transform="translate(134,82) rotate(25)">
        <rect x="-12" y="-16" width="24" height="14" rx="2" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.8"/>
        <line x1="0" y1="-2" x2="0" y2="26" stroke="{BLACK}" stroke-width="3.4"/>
      </g>
      {blue_gift(178, 138, 46, 40, 3, solid=True)}
      <rect x="192" y="88" width="38" height="22" rx="3" fill="{WHITE}" stroke="{BLUE}" stroke-width="2.6"/>
      <text x="211" y="104" text-anchor="middle" fill="{BLUE}" font-family="Rubik, sans-serif" font-size="13" font-weight="900">1€</text>
    """)

    # 31 - CHOQUE DE EDADES: Mini bebé Flork con chupete cambiando regalo con abuelo Flork con bastón
    svgs["31_regalo_generacional"] = wrap_svg(f"""
      {flork(62, 140, 0.58, eyes="classic", arm_l=(-8, 20, 50, 4),
             extra_head=f'<circle cx="48" cy="2" r="7" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.4"/>')}
      {blue_gift(128, 138, 32, 27, 0, solid=True)}
      {flork(198, 122, 0.84, flip=True, eyes="squint", arm_l=(-10, 20, 46, 12),
             extra_head=f'<path d="M -16 16 L -38 24 V 64" stroke="{BLACK}" stroke-width="3.4"/>')}
      <path d="M 96 86 H 160 M 106 78 L 94 86 L 106 94 M 150 78 L 162 86 L 150 94" stroke="{BLUE}" stroke-width="2.6"/>
    """)

    # 32 - REGALO ENVENENADO: Flork malvado ofreciendo un frasco de poción azul con lazo y calavera
    svgs["32_regalo_envenenado"] = wrap_svg(f"""
      {flork(84, 124, 0.9, eyes="evil", arm_l=(-8, 22, 58, 4))}
      <path d="M 168 86 H 188 L 185 98 C 204 106 208 128 202 146 C 196 160 160 160 154 146 C 148 128 152 106 171 98 Z"
            fill="{BLUE}" stroke="{BLACK}" stroke-width="3.2"/>
      <circle cx="178" cy="128" r="9" fill="{WHITE}"/>
      <circle cx="175" cy="127" r="1.8" fill="{BLACK}"/><circle cx="181" cy="127" r="1.8" fill="{BLACK}"/>
      <circle cx="178" cy="68" r="5" stroke="{BLUE}" stroke-width="2.4"/>
      <circle cx="190" cy="54" r="7" stroke="{BLUE}" stroke-width="2.4"/>
    """)

    # 33 - REGALO ESPEJISMO: Flork sosteniendo un espejo ovalado azul que rebota un rayo
    svgs["33_regalo_espejismo"] = wrap_svg(f"""
      {flork(78, 126, 0.88, eyes="classic", arm_l=(-8, 22, 48, 0))}
      <ellipse cx="148" cy="110" rx="22" ry="46" fill="{WHITE}" stroke="{BLUE}" stroke-width="4"/>
      <path d="M 224 72 L 164 108 L 222 146" stroke="{BLUE}" stroke-width="3.6"/>
      <path d="M 206 149 L 224 147 L 214 132" stroke="{BLUE}" stroke-width="3.6"/>
    """)

    # 34 - EXPLOSIÓN FINAL: Flork con corona azul emergiendo en pose \o/ de una explosión final
    svgs["34_explosion_final"] = wrap_svg(f"""
      <polygon points="130,18 148,54 190,34 172,74 218,88 176,112 202,150 156,140 144,180 122,146 80,166 94,122 46,112 86,86 62,46 108,60"
               fill="{WHITE}" stroke="{BLUE}" stroke-width="3.2"/>
      {flork(124, 122, 0.72, eyes="evil", hat="crown", arm_l="up", arm_r="up")}
    """)

    # 35 - REGALO PERDIDO: Flork asomando por encima de la mesa mientras esconde un regalo debajo
    svgs["35_regalo_perdido"] = wrap_svg(f"""
      {flork(92, 82, 0.74, eyes="evil", arm_l=(-6, 26, 44, 72))}
      <line x1="42" y1="118" x2="218" y2="118" stroke="{BLACK}" stroke-width="4"/>
      <line x1="62" y1="118" x2="62" y2="176" stroke="{BLACK}" stroke-width="3.8"/>
      <line x1="198" y1="118" x2="198" y2="176" stroke="{BLACK}" stroke-width="3.8"/>
      {blue_gift(148, 152, 38, 32, 6, solid=True)}
    """)

    # 36 - REGALO SHERLOCK: Flork con gorra de detective inspeccionando un regalo con lupa gigante
    svgs["36_regalo_sherlock"] = wrap_svg(f"""
      {flork(78, 126, 0.88, eyes="squint", hat="sherlock", arm_l=(-8, 22, 52, -4))}
      {blue_gift(182, 128, 46, 40, 4, solid=True)}
      <circle cx="152" cy="102" r="24" fill="{WHITE}" stroke="{BLUE}" stroke-width="3.8"/>
      <line x1="134" y1="118" x2="118" y2="134" stroke="{BLACK}" stroke-width="4.5"/>
      <circle cx="152" cy="102" r="4" fill="{BLACK}"/>
    """)

    # 37 - ENTREGA URGENTE: Flork mayordomo sirviendo en bandeja un regalo azul a un Flork con corona
    svgs["37_amazon_prime"] = wrap_svg(f"""
      {flork(68, 134, 0.74, tilt=10, eyes="classic", arm_l=(-6, 20, 56, 0))}
      <line x1="100" y1="126" x2="152" y2="126" stroke="{BLACK}" stroke-width="3.4"/>
      {blue_gift(126, 110, 24, 20, 0, solid=True)}
      {flork(204, 120, 0.84, flip=True, eyes="squint", hat="crown")}
    """)

    # 38 - INSPECCIÓN FISCAL: Flork con corbata azul y gafas requisando el regalo más lujoso
    svgs["38_regalo_hacienda"] = wrap_svg(f"""
      {flork(86, 124, 0.9, eyes="shades", arm_l=(-8, 22, 58, 4),
             extra_head=f'<polygon points="22,4 16,34 23,44 30,34" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.2"/>')}
      {blue_gift(182, 124, 48, 42, -4, solid=True)}
      {sparkle_blue(212, 84, 8)}
    """)

    # 39 - DRAMA QUEEN: Flork llorando dos chorros gigantes de lágrimas azules con brazos \o/ por un regalo
    svgs["39_drama_queen"] = wrap_svg(f"""
      {flork(88, 124, 0.88, tilt=-8, eyes="cry", mouth="scream", arm_l="up", arm_r=(-4, 18, 56, 4))}
      {blue_gift(188, 134, 44, 38, 4, solid=True)}
      <ellipse cx="94" cy="174" rx="54" ry="6" fill="{BLUE}" opacity="0.25"/>
    """)

    # 40 - REGALO BÁSCULA: Flork sujetando una caja enorme ligera arriba y un mini regalo de 100KG abajo
    svgs["40_regalo_bascula"] = wrap_svg(f"""
      {flork(124, 124, 0.86, tilt=8, eyes="panic", arm_l=(-18, 18, -64, -28), arm_r=(30, 8, 70, 44))}
      {blue_gift(58, 74, 42, 36, -10)}
      {blue_gift(192, 158, 22, 20, 6, solid=True)}
      <text x="192" y="184" text-anchor="middle" fill="{BLUE}" font-family="Rubik, sans-serif" font-size="10" font-weight="900">100 KG</text>
    """)

    # 41 - REGALO MATCH: Flork con ojos de corazón haciendo swipe a un móvil gigante con un regalo
    svgs["41_regalo_tinder"] = wrap_svg(f"""
      {flork(76, 126, 0.86, eyes="love", arm_l=(-8, 22, 58, 2))}
      <rect x="144" y="48" width="68" height="114" rx="10" fill="{WHITE}" stroke="{BLACK}" stroke-width="3.2"/>
      {blue_gift(178, 96, 34, 30, 6, solid=True)}
      <path d="M 178 144 C 168 134 172 124 178 131 C 184 124 188 134 178 144 Z" fill="{BLUE}"/>
    """)

    # 42 - REGALO KARMA: Tres Florks en fila robándose el regalo unos a otros en cadena
    svgs["42_regalo_karma"] = wrap_svg(f"""
      <path d="M 62 56 Q 130 24 198 56" stroke="{BLUE}" stroke-width="2.8" stroke-dasharray="6 5"/>
      <path d="M 188 46 L 200 57 L 184 61" stroke="{BLUE}" stroke-width="2.8"/>
      {flork(52, 138, 0.58, eyes="evil", arm_l=(-8, 18, 48, 4))}
      {blue_gift(92, 140, 22, 19, -8, solid=True)}
      {flork(128, 138, 0.58, eyes="classic", arm_l=(-8, 18, 48, 4))}
      {blue_gift(168, 140, 22, 19, -8, solid=True)}
      {flork(206, 138, 0.58, eyes="panic")}
    """)

    # 43 - GUARDAESPALDAS: Flork con gafas de sol y corbata desviando el robo hacia otro Flork
    svgs["43_guardaespaldas"] = wrap_svg(f"""
      {blue_gift(44, 148, 30, 26, 0, solid=True)}
      {flork(112, 126, 0.84, eyes="shades", arm_l=(-18, 22, -52, 12), arm_r=(32, 4, 72, -8),
             extra_head=f'<polygon points="22,4 17,30 23,38 29,30" fill="{BLUE}"/>')}
      {flork(214, 134, 0.66, flip=True, eyes="panic", arm_l="up")}
    """)

    # 44 - SUBASTA DE PIROPOS: Flork con corona abrazando su regalo mientras le lanzan flores y corazones
    svgs["44_subasta_peloteo"] = wrap_svg(f"""
      {flork(122, 124, 0.9, eyes="classic", hat="crown", arm_l=(-8, 24, 42, 12))}
      {blue_gift(168, 134, 36, 30, 6, solid=True)}
      <path d="M 56 76 C 44 64 50 50 56 60 C 62 50 68 64 56 76 Z" fill="{BLUE}"/>
      <path d="M 204 76 C 192 64 198 50 204 60 C 210 50 216 64 204 76 Z" fill="{BLUE}"/>
      <path d="M 54 130 C 42 118 48 104 54 114 C 60 104 66 118 54 130 Z" fill="{BLUE}"/>
    """)

    # 45 - PIEDRA, PAPEL O ROBO: Dos Florks enfrentados morro con morro jugando a Piedra Papel o Tijera
    svgs["45_piedra_papel_robo"] = wrap_svg(f"""
      {flork(58, 126, 0.78, eyes="evil", arm_l=(-6, 20, 58, -8))}
      {flork(202, 126, 0.78, flip=True, eyes="evil", arm_l=(-6, 20, 58, -8))}
      {sparkle_blue(130, 96, 9)}
      {blue_gift(130, 154, 34, 28, 0, solid=True)}
    """)

    # 46 - REGALO SIESTA: Flork tumbado súper reclinado en silla de oficina durmiendo con su regalo
    svgs["46_regalo_siesta"] = wrap_svg(f"""
      <path d="M 64 58 L 88 128 L 166 128" stroke="{BLUE}" stroke-width="4" fill="none"/>
      <line x1="118" y1="128" x2="118" y2="164" stroke="{BLUE}" stroke-width="3.6"/>
      <path d="M 94 174 L 118 164 L 142 174" stroke="{BLUE}" stroke-width="3.6"/>
      {flork(118, 102, 0.84, tilt=-32, eyes="sleep", arm_l=(-8, 22, 38, 6))}
      {blue_gift(158, 104, 28, 24, 14, solid=True)}
      <text x="150" y="54" fill="{BLUE}" font-family="Shantell Sans, sans-serif" font-size="16" font-weight="800">z z z</text>
    """)

    # 47 - ROBIN HOOD: Flork con gorro de Robin Hood disparando arco y flecha a un regalo azul
    svgs["47_robin_hood"] = wrap_svg(f"""
      {flork(72, 126, 0.86, eyes="squint", hat="robin", arm_l=(-6, 20, 52, -4))}
      <path d="M 118 68 C 142 90, 142 128, 118 150" stroke="{BLUE}" stroke-width="3.6"/>
      <line x1="118" y1="68" x2="118" y2="150" stroke="{BLACK}" stroke-width="1.8"/>
      {blue_gift(196, 108, 40, 34, 8, solid=True)}
      <line x1="132" y1="108" x2="178" y2="108" stroke="{BLACK}" stroke-width="3.2"/>
    """)

    # 48 - REGALO MIMO: Flork con boina azul encerrado haciendo mímica contra una caja invisible punteada
    svgs["48_regalo_mimo"] = wrap_svg(f"""
      <rect x="64" y="30" width="132" height="146" rx="4" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7 6"/>
      {flork(124, 122, 0.86, eyes="classic", hat="beret", arm_l=(-18, 22, -62, -6), arm_r=(32, 6, 76, -12))}
    """)

    # 49 - VER EL FUTURO: Flork místico pasando sus manitas en V sobre una bola de cristal azul con 3 cartas
    svgs["49_ver_el_futuro"] = wrap_svg(f"""
      {flork(82, 124, 0.86, eyes="evil", arm_l=(-8, 22, 54, -14), arm_r=(28, 6, 78, -20))}
      <polygon points="150,168 202,168 192,150 160,150" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.8"/>
      <circle cx="176" cy="120" r="34" fill="{WHITE}" stroke="{BLUE}" stroke-width="3.6"/>
      <rect x="160" y="108" width="13" height="20" rx="2" fill="{BLUE}" transform="rotate(-10 166 118)"/>
      <rect x="174" y="106" width="13" height="20" rx="2" fill="{WHITE}" stroke="{BLUE}" stroke-width="2" transform="rotate(10 180 116)"/>
      {rays_blue(176, 120, 38, 47, 7, 15)}
    """)

    # 50 - REGALO KAMIKAZE: Flork travieso escondiendo dos regalos detrás de la espalda (? / ?)
    svgs["50_regalo_kamikaze"] = wrap_svg(f"""
      {blue_gift(58, 134, 34, 28, -16, solid=True)}
      {blue_gift(196, 134, 34, 28, 16, solid=True)}
      {flork(124, 124, 0.92, eyes="evil", arm_l=(-18, 22, -56, 16), arm_r=(28, 16, 62, 14))}
      <text x="48" y="98" fill="{BLUE}" font-family="Shantell Sans, sans-serif" font-size="24" font-weight="800">?</text>
      <text x="196" y="98" fill="{BLUE}" font-family="Shantell Sans, sans-serif" font-size="24" font-weight="800">?</text>
    """)

    # 51 - PÁNICO EN EL TITANIC: Dos Florks haciendo la pose de proa del Titanic \o/ con un regalo en olas azules
    svgs["51_panico_titanic"] = wrap_svg(f"""
      {flork(104, 114, 0.7, eyes="classic", arm_l=(-14, 18, -46, 0))}
      {flork(148, 108, 0.74, eyes="panic", mouth="scream", arm_l="up", arm_r="up")}
      {blue_gift(196, 126, 28, 24, 8, solid=True)}
      <line x1="52" y1="146" x2="214" y2="140" stroke="{BLACK}" stroke-width="4.2"/>
      <path d="M 32 160 Q 54 146 76 160 Q 98 174 120 160 Q 142 146 164 160 Q 186 174 208 160 Q 222 150 232 158"
            stroke="{BLUE}" stroke-width="3.4"/>
    """)

    # 52 - MODO ESTATUA: Flork totalmente congelado sobre un pedestal azul mientras una mosca vuela ante su morro
    svgs["52_regalo_estatua"] = wrap_svg(f"""
      {flork(118, 106, 0.82, eyes="classic", arm_l="up", arm_r="up")}
      <rect x="74" y="156" width="104" height="20" rx="3" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>
      <path d="M 186 78 C 202 68 206 94 188 90" stroke="{BLUE}" stroke-width="2" stroke-dasharray="3 3"/>
      <circle cx="182" cy="90" r="3.5" fill="{BLACK}"/>
    """)

    # 53 - EL ARBITRAJE: Flork árbitro con silbato en el morro levantando tarjeta azul de cambio obligatorio
    svgs["53_regalo_impostor"] = wrap_svg(f"""
      {flork(108, 126, 0.9, eyes="evil", arm_l=(-10, 24, 58, -32),
             extra_head=f'<circle cx="66" cy="-4" r="6" fill="{BLUE}" stroke="{BLACK}" stroke-width="2.4"/>')}
      <g transform="translate(174,72) rotate(10)">
        <rect x="-15" y="-22" width="30" height="42" rx="3" fill="{BLUE}" stroke="{BLACK}" stroke-width="3"/>
      </g>
      {rays_blue(174, 72, 26, 35, 6, 0)}
    """)

    # 54 - CARTA EN BLANCO: Guía limpia en Azul FB2 para dibujar tu propio Flork a mano
    svgs["54_carta_en_blanco"] = wrap_svg(f"""
      <path d="M 32 42 V 26 H 48 M 212 26 H 228 V 42 M 32 158 V 174 H 48 M 212 174 H 228 V 158"
            stroke="{BLUE}" stroke-width="1.8" opacity="0.38"/>
    """, wobble=False)

    return svgs


def main():
    ILUS_DIR.mkdir(exist_ok=True)
    svgs = build_all_flork_svgs()
    for cid, content in svgs.items():
        (ILUS_DIR / f"{cid}.svg").write_text(content, encoding="utf-8")
    print(f"54 ilustraciones con el personaje Flork auténtico generadas en {ILUS_DIR}")


if __name__ == "__main__":
    main()
