# Hardcore AI — Material de Instructores

Repositorio privado con todo lo que un instructor necesita para producir el material de su estación.

> **Para instructores nuevos:** empieza por [`playbook.md`](playbook.md). Tiempo de lectura: 5 min.

---

## Estructura

```
material/
├── playbook.md                 # 1 página: el proceso de extremo a extremo
├── quickstart.md               # Tutorial paso-a-paso para tu primera estación
│
├── how-to/                     # Guías para tareas específicas
│   ├── 01-producir-deck.md
│   ├── 02-producir-manual.md
│   ├── 03-producir-imagenes.md
│   ├── 04-publicar-repo-publico.md
│   └── 05-entregar-a-andrea.md
│
├── reference/                  # Información que se consulta cuando hace falta
│   ├── deliverables-checklist.md   ← qué entregar a cada destino
│   ├── timeline.md                  ← T-7 a T-0
│   ├── brand-spec.md                ← colores, fuentes, dimensiones
│   └── naming-conventions.md
│
├── explanation/                # Por qué el sistema es así
│   └── filosofia.md
│
└── templates/                  # Scripts y skeletons reusables
    ├── README.md
    ├── deck_primitives.py      ← helpers de layout (no tocar)
    ├── build_deck_estacion2.py ← deck Estación 2 como referencia
    ├── build_manual_pdf.py     ← parametrizado: acepta MD como input
    ├── generate_images.py
    └── skeletons/
        ├── manual-skeleton.md
        ├── docs-skeleton/      ← inputs vacíos del repo público
        └── readme-skeleton.md
```

---

## Tres destinos, tres entregables

Cada estación produce material para **tres lugares distintos**. No los confundas:

| Destino | Qué va | Acceso |
|---------|--------|--------|
| **`hardcore-ai/c2/Estación N/`** (repo público) | Solo plantilla técnica del ejercicio | Público |
| **Circle** | Deck PDF + Manual PDF + descripción + tarea | Estudiantes pagos |
| **Andrea (paquete operativo)** | Los 2 PDFs + texto Circle + texto anuncio | Privado |

Detalle completo: [`reference/deliverables-checklist.md`](reference/deliverables-checklist.md)

---

## Timeline backwards desde T-0

| Día | Hito | Quién participa |
|-----|------|-----------------|
| T-7 | Outline aprobado | Instructor + Danny + Andrés Caicedo |
| T-5 | Draft contenido | Instructor |
| T-72h | Review de contenido (lock) | Instructor + Danny + Andrés Caicedo |
| **T-48h** | **Entrega del paquete a Andrea** | **Instructor → Andrea** |
| T-24h | Repo público live | Instructor |
| T-3h | Material en Circle | Andrea |
| T-0 | Clase | Instructor (+ Danny si aplica) |

> **Andrea agenda las dos sesiones de revisión** (T-7 y T-72h). Tú no coordinas calendarios — le escribes con tu disponibilidad y ella encaja los slots.

Detalle: [`reference/timeline.md`](reference/timeline.md)

---

## Ejemplo canónico: Estación 2

Cualquier duda sobre qué se ve "bien", **mira Estación 2**:

- Repo público: https://github.com/hardcore-ai/c2/tree/main/Estación%202
- Deck PDF y Manual PDF: están en Circle, en la clase de Estación 2.
- Scripts que la produjeron: `templates/build_deck_estacion2.py`

Si la Estación 2 es tu referencia y `playbook.md` es tu mapa, no te puedes perder.
