# 🎁 El Amigo Inservible — Edición Minimalista Editable (3 Colores)

Juego de cartas para intercambiar regalos envueltos en fiestas, cenas y reuniones, rediseñado en estilo **ultra-minimalista dibujado a mano** (inspirado en *Exploding Kittens* + *Flork* / doodle monolínea) cumpliendo la **regla estricta de los 3 colores sobre fondo blanco puro**:

- 🟠 **Naranja Copic `YR68` (`#F37021`)** — Cartas de **Robo y Caos**
- 🔵 **Azul Copic `FB2` (`#0066CC`)** — Cartas de **Escudo Instantáneo y Táctica**
- ⚫ **Negro Clásico (`#141414`)** — Cartas de **Reto, Maldición y Cartas en Blanco**
- ⬜ **Fondo 100% Blanco Puro (`#FFFFFF`)** en todas las cartas, con **tipografía grande** estilo *Black Stories* (título destacado arriba, ilustración cómica minimalista en el centro y explicación grande debajo) y **contracarta exclusivamente tipográfica minimalista (`REGALO INSERVIBLE`)**.

---

## 📂 Estructura de Archivos (Carpeta Compartida y GitHub)

| Archivo / Carpeta | Para qué sirve |
| :--- | :--- |
| **`index.html`** | **Estudio Editable + Lienzo de Dibujo a Mano + Sandbox Jugable + Generador A4**. Ábrelo con doble clic en Chrome, Edge o Safari (también funciona en iPad/tablet). |
| **`impresion/Amigo_Inservible_72_Cartas_A4_DobleCara.pdf`** | **PDF listo para imprenta digital a doble cara** (16 páginas = 8 hojas A4: cada hoja impar lleva 9 caras y cada hoja par lleva las 9 contracartas espejadas). |
| **`impresion/Amigo_Inservible_Caras_y_1_Contracarta.pdf`** | Alternativa para imprentas que prefieren las **8 hojas de caras seguidas + 1 única hoja maestra de Contracarta** al final. |
| **`impresion/Amigo_Inservible_Modo_Calco_Para_Dibujar_A_Mano.pdf`** | Pliegos A4 con las ilustraciones suaves al **18% de opacidad** para imprimir y repasar/dibujar encima directamente con rotulador sobre el papel. |
| **`ilustraciones/*.png` y `*.svg`** | **Los 54 dibujos independientes separados del texto** (ilustraciones generadas con Nano Banana `.png` + ilustraciones vectoriales estilo rotulador grueso `.svg`). Puedes sustituir cualquier imagen o dibujar encima sin tocar la maquetación ni los textos. |
| **`PROMPTS_NANO_BANANA.md`** | Lista completa de prompts minimalistas a 3 tintas para generar o regenerar ilustraciones adicionales con Nano Banana. |
| **`iconos/*.svg`** | Iconos minimalistas de los 3 colores y el icono **`caca.svg` (`💩 8+`)** de la esquina para partidas grandes. |
| **`datos/cartas.json`** y **`datos/cartas.js`** | Base de datos editable con los textos, categorías, copias y rutas de dibujo de todas las cartas. |
| **`scripts/*.py`** | Scripts en Python para regenerar cartas/arte (`generar_cartas_y_svg.py`, `integrar_nano_banana_y_upgradear_arte.py`) y exportar los PDFs A4 listos para imprenta (`exportar_pdfs_y_previews.py`). |

---

## ✏️ Cómo Seguir Editando las Cartas y Dibujar a Mano Más Adelante

Tenéis **4 formas** muy cómodas de personalizar los dibujos y los textos en cualquier momento:

1. **Dibujar a mano encima desde el navegador / iPad (`index.html`)**:
   - Abre `index.html` y pulsa **«✏️ Dibujar»** debajo de cualquier carta (o en la pestaña **Contracarta**).
   - Verás las **3 tintas oficiales (`#141414`, `#F37021`, `#0066CC`)**.
   - Puedes pintar encima del dibujo actual, bajar la **Opacidad del dibujo base al 20%** para usarlo de boceto/guía y luego bajarla al **0%** para dejar solo tu trazo hecho a mano.
2. **Dibujar en un folio real, hacerle foto con el móvil y subirla**:
   - Dentro de **«✏️ Dibujar»**, pulsa **«📸 Subir foto papel»** y luego **«✨ Limpiar fondo papel»**: elimina automáticamente la sombra gris de la foto y deja el trazo limpio sobre blanco puro.
3. **Editar textos, copias, icono de Caca `💩` o añadir cartas nuevas**:
   - Pulsa **«📝 Texto»** en cualquier carta para cambiar su título, subtítulo, color (`YR68`, `FB2` o `Negro`), regla, frase inferior o marcar/desmarcar la casilla **`💩 Poner Caca en la esquina (+8 jugadores)`**.
   - Usa **«💾 Guardar JSON»** para guardar una copia de seguridad de vuestras ediciones y **«📂 Cargar JSON»** para retomarla en otro ordenador.
4. **Cartas en Blanco incluidas**:
   - El mazo de 72 cartas ya incluye **4 Cartas en Blanco oficiales** (con la misma contracarta detrás) para escribir con rotulador reglas internas o dedicatorias para personas concretas en plena fiesta.

---

## 🖨️ Guía de Impresión Digital Profesional (A4 a Doble Cara)

- **Cartas por hoja A4**: **9 cartas por A4** (cuadrícula `3 × 3`) en tamaño estándar Póker **`63 × 88 mm`** (entran en cualquier funda estándar de cartas de `63,5 × 88,9 mm`).
- **Papel recomendado en imprenta**: Cartulina gráfica o estucado mate blanco de **300 g/m²** a **350 g/m²**.
- **Ajustes obligatorios al imprimir**:
  - Escala: **100% / Tamaño real** *(¡NUNCA marcar «Ajustar a página»!)*.
  - Impresión a dos caras: **Activada — Voltear por el borde largo (Long-Edge Binding)**.
- **Corte limpio**:
  - Corta siempre mirando la **cara delantera** siguiendo las marcas de corte exteriores (`✂️`). Tanto las caras como la contracarta tienen margen blanco perimetral continuo de seguridad para que un desplazamiento típico de `1 mm` de la impresora sea invisible.

---

## 🎮 Cómo se Juega y Para Cuántos Jugadores Funciona Mejor

### Preparación rápida
1. Cada participante trae **1 regalo envuelto**. Todos forman una montaña en el centro y cada persona coge un regalo al azar **sin abrirlo**.
2. **¿Cuántas cartas se usan? (Regla de la Caca `💩`)**:
   - **De 4 a 7 jugadores**: Quitad las **18 cartas que llevan el icono `💩 8+` en la esquina**. Jugáis con el **Mazo Base de 54 cartas** y repartís **3 cartas** por persona.
   - **De 8 a 12 jugadores (Punto Dulce · Diversión 98/100)**: Jugad con el **Mazo Completo de 72 cartas** (incluyendo las `💩`) y repartid **3 cartas** por persona.
   - **De 13 a 20+ jugadores**: Jugad con el **Mazo Completo de 72 cartas** y repartid **2 cartas** por persona para que la partida sea eléctrica (~35 min) y nadie espere demasiado su turno.
3. **Turnos y Reacciones**:
   - En tu turno juegas **1 carta** y aplicas su efecto sobre los regalos envueltos.
   - Las cartas **Azules FB2 de Escudo** (*Va a ser que no*, *Espejismo*, *Bumerán*, *Karma*, *Guardaespaldas*) se pueden lanzar **en cualquier momento**, incluso fuera de tu turno.
4. **Gran Apertura**:
   - Cuando se agotan las rondas de cartas, **todos abren su regalo a la vez**. Si alguien conservó en secreto **Explosión Final**, ¡puede hacer un último cambio con los regalos ya descubiertos!
