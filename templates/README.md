# Templates — Scripts y skeletons reusables

Todo lo que necesitas para producir el deck PDF, el manual PDF y las imágenes con el branding del programa.

---

## Scripts disponibles

### `build_manual_pdf.py` — parametrizado, listo para usar

Convierte un MD del manual del estudiante en PDF con la tipografía y branding del programa.

**Uso:**

```bash
python build_manual_pdf.py /ruta/a/hcai-cN-eM-manual-estudiante.md
```

El script detecta la cohorte/estación del nombre del archivo (`hcai-c2-e4-...` → cohorte 2, estación 4). Si tu archivo tiene otro nombre, pasa los argumentos explícitos:

```bash
python build_manual_pdf.py manual.md --cohort 2 --station 4
```

**Requisitos:** Chrome instalado, `pip install markdown`.

---

### `build_deck_estacion2.py` — referencia (Estación 2)

El script que produce el deck de Estación 2. **No lo ejecutes tal cual — cópialo y renómbralo para tu estación.**

**Cómo adaptarlo:**

1. Copia: `cp build_deck_estacion2.py build_deck_estacionN.py`
2. Ajusta los paths al top del archivo:
   ```python
   IMAGES_DIR = Path("/Users/.../hcai/c2/Estación N/images")
   OUTPUT_PATH = Path("/Users/.../hcai/c2/Estación N/hcai-c2-eN-deck.pptx")
   ```
3. Las funciones `add_text`, `add_rect`, `add_image_*`, `page_number`, etc. son los **layout primitives**. **No los modifiques.** Garantizan el branding consistente.
4. Las funciones `build_slide_NN(prs)` son las que sí adaptas. Cada una construye un slide. Mira ejemplos en el archivo:
   - **Portada / Cierre / Sections** → usa `_section_divider()` o full-bleed con overlay
   - **Casos de estudio** → usa `_case_slide()`
   - **Tablas / Datos** → usa el patrón de `build_slide_07()` o `build_slide_19()`
   - **Diagramas nativos** → mira `build_slide_26()` (AI-DLC) — todo con shapes, sin imagen

5. Actualiza la lista `builders` al final del archivo con el orden de tus slides.
6. Actualiza el `total` en `page_number()` si tu deck tiene más/menos slides.

**Generar PPTX:**

```bash
python build_deck_estacionN.py
```

**Convertir a PDF:**

```bash
soffice --headless --convert-to pdf hcai-cN-eM-deck.pptx
```

---

### `generate_images.py` — generación de imágenes con Gemini

Genera las imágenes de los slides con Gemini 3 Pro Image (Nano Banana Pro).

**Uso:**

1. Edita la constante `SLIDES` con tu lista de (número, slug, prompt).
2. Asegura que `GEMINI_API_KEY` esté en `/Users/dannybravo/proyectos/hcai/.env` o exportada.
3. Ajusta `OUTPUT_DIR` al directorio `images/` de tu estación.
4. Ejecuta:
   ```bash
   python generate_images.py
   ```

**Estilo enforced:**
- Aspect ratio 16:9
- Resolución 2K
- Paleta negro + lima
- Cinemático, profesional
- Sin texto en la imagen

El `STYLE_SUFFIX` se concatena automáticamente a cada prompt. **No lo modifiques.**

---

## Skeletons

### `skeletons/manual-skeleton.md`

Estructura recomendada del manual del estudiante (índice de partes, headings, secciones obligatorias).

### `skeletons/docs-skeleton/`

Archivos vacíos que copias al `docs/` del repo público cuando tu estación lo requiere. **Solo aplica para estaciones que producen PRD/spec con la metodología de co-creación.**

### `skeletons/readme-skeleton.md`

README de muestra para tu `hardcore-ai/c2/Estación N/` del repo público.

---

## Flujo end-to-end

```
1. Outline aprobado por Danny (T-7)
        ↓
2. Editar `build_deck_estacionN.py` con tus slides
   Editar `manual.md` siguiendo el skeleton
        ↓
3. Definir lista de imágenes y editar `generate_images.py`
        ↓
4. Generar imágenes:
        python generate_images.py
        ↓
5. Generar deck:
        python build_deck_estacionN.py
        soffice --headless --convert-to pdf deck.pptx
        ↓
6. Generar manual:
        python build_manual_pdf.py manual.md
        ↓
7. Subir template a `hardcore-ai/c2/Estación N/`
   Entregar PDFs a Andrea
```

---

## Si algo no funciona

- **Las imágenes salen recortadas:** revisa el prompt — pide explícitamente "ultra-wide cinematic, fills entire 16:9 frame edge to edge". Mira ejemplos de regeneración en el commit history de Estación 2.
- **El PDF del manual sale roto:** verifica que Chrome esté instalado. El script usa Chrome headless porque maneja Unicode y emojis mejor que `weasyprint` o `wkhtmltopdf`.
- **El deck PPTX no abre en PowerPoint:** verifica que `python-pptx` esté actualizado (`pip install -U python-pptx`).

Si nada de esto resuelve, abre un issue en este repo con el error + el script que intentaste correr.
