# Reference — Brand Spec

La paleta y tipografía del programa. **No se modifican.** Si tu estación necesita un color nuevo (warning, success, etc.), pregunta a Danny.

---

## Colores

| Token | Hex | Uso |
|-------|-----|-----|
| **BLACK** | `#000000` | Fondo principal de todos los slides y del manual |
| **WHITE** | `#FFFFFF` | Texto principal sobre fondo negro |
| **LIME** | `#E4F063` | Acento de marca · títulos · highlights · checkmarks |
| **DARK_GRAY** | `#1A1A1A` | Cards, cajas secundarias dentro de slides |
| **MID_GRAY** | `#555555` | Page numbers, footers, texto secundario |
| **LIGHT_GRAY** | `#CCCCCC` | Subtexto, captions, valores en tablas |

### Color de warning (uso restringido)

| Token | Hex | Uso |
|-------|-----|-----|
| RED | `#FF5A5A` | Solo para indicar "muere" / "fracaso" — usado en slide del test de durabilidad |

---

## Tipografía

| Familia | Fallback | Uso |
|---------|----------|-----|
| **Helvetica Neue** | Arial | Slides + manual del estudiante |
| Monospace (system) | Courier | Bloques de código en manual |

> En el deck PPTX, `python-pptx` usa el nombre de la familia. Si Helvetica Neue no está instalado, cae a Arial automáticamente.

---

## Dimensiones

### Slides (deck PPTX)

- **Aspect ratio:** 16:9
- **Dimensiones:** 13.333" × 7.5" (estándar widescreen)
- **Margen seguro:** 0.6" desde cada borde para texto crítico
- **Page numbers:** esquina inferior derecha, formato `N / Total` en 10pt MID_GRAY

### Manual del Estudiante (PDF)

- **Tamaño:** Letter (8.5" × 11")
- **Márgenes:** 0.75" todos los lados
- **Tipografía body:** 11pt
- **Headers:** 24pt H1 / 18pt H2 / 14pt H3, todos con LIME accent bar a la izquierda
- **Bloques de código:** fondo DARK_GRAY, texto LIME claro, monospace

### Imágenes (generadas con Gemini)

- **Aspect ratio:** 16:9
- **Resolución:** 2K (2752 × 1536)
- **Estilo:** cinematográfico, paleta negro + acentos lima, sin texto en la imagen

---

## Layouts de slides disponibles

Los layouts viven en `templates/deck_primitives.py`. Para usarlos:

| Layout | Cuándo usarlo |
|--------|---------------|
| `FULL_BLEED` | Portada, section dividers, mensaje final, cierre |
| `SPLIT_RIGHT` | Imagen a la derecha + texto a la izquierda (uso más común) |
| `SPLIT_LEFT` | Imagen a la izquierda + texto a la derecha (alternar para variedad) |
| `TOP_BANNER` | Imagen como banner superior + contenido estructurado abajo |
| `SECTION_DIVIDER` | Image full con título de sección centrado + número grande |
| `NO_IMAGE` | Diagramas nativos (como el slide AI-DLC) |

---

## Lo que NO se modifica

- Paleta de colores (los 6 tokens arriba)
- Tipografía (Helvetica Neue / Arial fallback)
- Aspect ratio 16:9
- Posición del page number (esquina inferior derecha)
- Ancho del lime accent bar (`Inches(0.4)`)
- Convención `Hardcore AI by 30X — Estación N` en el footer

## Lo que SÍ es libre

- Cantidad de slides (rango sugerido: 25-30)
- Estructura del manual (rango: 30-45 páginas)
- Selección de imágenes específicas
- Diagramas nativos custom (si python-pptx los soporta)
