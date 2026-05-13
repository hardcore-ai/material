# Playbook — Producir el material de una estación

> **El proceso, en una página.**

---

## 1. El producto que tienes que entregar

Cada estación produce **dos PDFs y una carpeta en GitHub**:

1. **Deck PDF** — 25-30 slides, paleta negro + lima `#E4F063`, 16:9. Lo presenta el instructor en clase.
2. **Manual del Estudiante PDF** — 30-40 páginas, sirve como referencia ampliada de los slides + paso-a-paso para la tarea.
3. **Carpeta del repo público** — `hardcore-ai/c2/Estación N/` con el template técnico del ejercicio (sin IP).

---

## 2. Los tres destinos

| Destino | Qué subes | Cuándo | Quién |
|---------|-----------|--------|-------|
| `hardcore-ai/c2/Estación N/` | README + docs/ ejemplo + specs/ placeholder + prompts si aplica | T-24h | Tú |
| **Circle** | Deck PDF + Manual PDF + descripción + tarea + link al repo | T-3h | Andrea |
| **Paquete a Andrea** | 2 PDFs + texto descripción + texto anuncio + URL repo | **T-48h** | Tú → Andrea |

> **Crítico:** lo que entregas a Andrea T-48h antes es lo que ella publica en Circle. Si fallas ese deadline, la clase arranca sin material.

Detalle: [`reference/deliverables-checklist.md`](reference/deliverables-checklist.md)

---

## 3. Cómo se produce

Tres scripts en `templates/`:

| Script | Para qué |
|--------|----------|
| `build_deck_estacion2.py` | Genera el deck PPTX → conviertes a PDF con `soffice` o Keynote |
| `build_manual_pdf.py <input.md>` | Convierte tu manual MD a PDF con la tipografía y branding |
| `generate_images.py` | Genera imágenes de slides con Gemini (Nano Banana Pro) |

Tu trabajo:

1. **Copia** `build_deck_estacion2.py` y renómbralo (`build_deck_estacionN.py`).
2. **Modifica** las funciones `build_slide_NN()` con tu contenido. La paleta, fuentes y layouts no se tocan — vienen de `deck_primitives.py`.
3. **Escribe** tu manual en un `.md` siguiendo el skeleton (`templates/skeletons/manual-skeleton.md`).
4. **Genera** PPTX, PDF, imágenes.
5. **Sube** la versión limpia del template al repo público (sin PDFs).

How-to detallado: [`how-to/`](how-to/)

---

## 4. Backwards planning desde tu clase

```
T-7   Outline aprobado en sesión con Danny + Andrés Caicedo
T-5   Draft de contenido (deck en orden, manual MD redactado)
T-72h Review de contenido con Danny + Andrés Caicedo — lock
T-48h ✉️  Entrega a Andrea: 2 PDFs + texto Circle + texto anuncio
T-24h 🟢  Repo público mergeado a main
T-3h  📚  Material publicado en Circle (lo hace Andrea)
T-0   🎤  Clase
```

**Sesiones de revisión (T-7 y T-72h):** las agenda **Andrea**. No tienes que coordinar tú con los calendarios de Danny y Andrés — escríbele a Andrea con tu disponibilidad apenas confirmes la fecha de tu clase, y ella encaja las dos sesiones (outline + lock de contenido) en los slots que funcionen para los tres.

Detalle: [`reference/timeline.md`](reference/timeline.md)

---

## 5. Si es tu primera vez

Lee [`quickstart.md`](quickstart.md) — es un walk-through de 30 min usando Estación 2 como referencia. Te ahorra horas.

---

## 6. Si algo se rompe

- **Pregunta antes de improvisar.** El sistema existe para que todos los estudiantes reciban la misma experiencia visual y operativa.
- Si tienes que romper convención (por ejemplo, una estación práctica sin manual del estudiante), valídalo con Danny **antes** de empezar a producir.
- Los issues del repo `hardcore-ai/material` son para reportar fricción del sistema. Si algo te tomó más tiempo del que debería, eso es un issue.

---

*Última actualización: mayo 2026. Este playbook va a evolucionar — tu feedback es el input.*
