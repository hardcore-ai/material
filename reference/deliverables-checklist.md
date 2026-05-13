# Reference — Deliverables Checklist

Los tres destinos donde va el material, en orden de criticidad.

---

## 1. Paquete a Andrea (T-48h) — **el más importante**

**El rol de Andrea en el proceso:**

- **Antes de tu clase:** Andrea agenda las dos sesiones de revisión (T-7 outline y T-72h lock de contenido) con Danny y Andrés Caicedo. Apenas confirmes la fecha de tu estación, escríbele a Andrea con tu disponibilidad.
- **En T-48h:** Andrea recibe tu paquete final y lo sube a Circle.

Si no tiene tu paquete completo 48 horas antes, la clase arranca sin material publicado.

**Entrega vía Slack o email a Andrea:**

- [ ] **`hcai-c2-eN-deck.pdf`** — deck en PDF, 16:9, formato final
- [ ] **`hcai-c2-eN-manual-estudiante.pdf`** — manual del estudiante en PDF
- [ ] **Texto de descripción de la clase** (3-5 líneas para el post de Circle)
- [ ] **Texto de la tarea** (con deadline explícito)
- [ ] **Texto de anuncio** (1-2 frases para el grupo de WhatsApp)
- [ ] **URL del repo público** ya mergeado: `https://github.com/hardcore-ai/c2/tree/main/Estación%20N`

Ejemplo de descripción Circle (Estación 2):

> **Estación 2 — Descubrimiento y Definición del Problema**
>
> Pasamos de idea a especificación: refinamos el PVB y aprendemos a co-crear un PRD con AI siguiendo la metodología oficial de Hardcore AI.
>
> 📑 Slides de la clase + 📘 Manual del Estudiante (paso a paso + plantillas)
>
> **Para hacer la tarea:** clona el repo y reemplaza `docs/` con los tuyos: https://github.com/hardcore-ai/c2/tree/main/Estación%202
>
> **Entregable Estación 3 (viernes 15):** PRD v1 en `specs/prd.md`

---

## 2. Repo público `hardcore-ai/c2/Estación N/` (T-24h)

Solo la plantilla técnica del ejercicio. **Cero IP protegido en este repo.**

**Estructura obligatoria:**

```
Estación N/
├── README.md                       # Workflow: clonar → reemplazar → ejecutar → guardar
├── prompts-especificacion.md       # (si la estación lo requiere)
├── docs/                           # Inputs — ejemplo trabajado
│   ├── pvb.md / overview.md / etc.
└── specs/                          # Outputs placeholder
    └── README.md
```

**Checklist:**

- [ ] README en convención de Estación 1 y Estación 2 (mira esas dos como referencia)
- [ ] `docs/` con un ejemplo concreto y profundo (mínimo: el equivalente del PVB del ejercicio)
- [ ] `specs/README.md` que explique qué va ahí cuando el estudiante ejecute el prompt
- [ ] **NO subir:** decks PDF, manuales PDF, scripts de generación, contenido teórico, plantillas del programa, recordings, fotos de instructores

Cómo publicarlo: [`../how-to/04-publicar-repo-publico.md`](../how-to/04-publicar-repo-publico.md)

---

## 3. Circle (T-3h, lo sube Andrea)

Tú no subes a Circle directamente. Andrea lo hace usando el paquete que le entregaste. Pero conviene que sepas qué va ahí:

- [ ] Grabación de la clase (post-clase, Andrea la sube cuando esté lista)
- [ ] Deck PDF
- [ ] Manual del Estudiante PDF
- [ ] Descripción de la clase
- [ ] Tarea con deadline
- [ ] Link al repo público
- [ ] Recursos extra de la semana (bonus, tutorías, otras estaciones próximas)

---

## Lo que NUNCA va a ningún destino externo

| Asset | Razón |
|-------|-------|
| Documento maestro de la estación (working doc) | Notas internas |
| Script verbatim de la presentación | Solo para el instructor |
| `.pptx` editable del deck | Source code del deck |
| Estructura de slides (working notes) | Internas |
| Scripts `.py` de generación | Pueden estar en `hardcore-ai/material` (privado) pero no en repos públicos |
| `ai-product-base.md` o cualquier framework de referencia interno | IP del programa |
| Imágenes RAW generadas con Gemini | Pueden quedar en local, no se publican |

Si tienes duda → pregunta antes de subir.
