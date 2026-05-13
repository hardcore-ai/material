# Reference — Timeline backwards desde T-0

T-0 = el momento en que arranca tu clase (lunes/miércoles/viernes 7pm Bogotá).

---

## La vista de 360 grados

```
T-7      T-5     T-72h    T-48h    T-24h   T-3h    T-0
 │        │        │        │        │       │       │
 ▼        ▼        ▼        ▼        ▼       ▼       ▼
Outline  Draft   Review   Andrea   Repo   Circle  Clase
                          paquete   live   live
```

---

## Detalle por hito

### T-7 días — Outline aprobado

**Qué hacer:**
- Sesión de revisión con Danny y Andrés Caicedo (Director de Tribu iA Engineering)
- Define junto a ellos los objetivos de aprendizaje específicos
- Acuerden los 5-7 bloques principales del contenido
- Define el ejercicio práctico (si aplica) y su entregable
- Identifica el lugar de tu estación en el journey de 12 estaciones

**Entregable previo a la sesión** (lo llevas tú): documento corto (1-2 páginas) con:
- Nombre oficial de la estación
- Audiencia y prerequisitos
- 3-5 objetivos de aprendizaje propuestos
- Agenda minuto-a-minuto preliminar
- Tarea de la estación (lo que entregan para la siguiente)
- Conexiones con estaciones previas y siguientes

**Quién participa:** instructor + Danny + Andrés Caicedo
**Quién agenda la sesión:** **Andrea** (le escribes con tu disponibilidad y ella coordina los calendarios)

---

### T-5 días — Draft de contenido

**Qué hacer:**
- Slides en orden con bullets y notas de presentador
- Manual del Estudiante en MD redactado (puede estar feo, lo importante es completo)
- Imágenes generadas (o pendientes, lista la lista de prompts)

**Entregable:** estructura completa, todavía sin formato final

---

### T-72h — Review de contenido / Lock

**Qué hacer:**
- Sesión 60-90 min con Danny y Andrés Caicedo revisando slides y manual
- Lock del contenido: después de este punto solo cambios cosméticos

**Quién participa:** instructor + Danny + Andrés Caicedo
**Quién agenda la sesión:** Andrea (la coordina con anticipación junto a la sesión T-7)

**Por qué importa:** si haces cambios estructurales después de T-72h, no llegas a T-48h.

---

### T-48h — Entrega a Andrea ⚠️

**El deadline más importante.**

**Qué entregas:**
1. `hcai-c2-eN-deck.pdf`
2. `hcai-c2-eN-manual-estudiante.pdf`
3. Texto de descripción Circle (3-5 líneas)
4. Texto de la tarea con deadline
5. Texto de anuncio para WhatsApp (1-2 frases)
6. URL del repo público (puede estar todavía en PR, lo mergeas en T-24h)

**Cómo:** Slack o email a Andrea con todo en un paquete.

**Por qué T-48h y no T-24h:** Andrea necesita margen para:
- Validar que los PDFs se ven bien
- Preparar el post de Circle con formato
- Cargar el material en la plataforma sin presión
- Resolver cualquier issue contigo si algo falta

Si entregas tarde, Andrea queda apretada o el material no sale a tiempo.

---

### T-24h — Repo público mergeado a main

**Qué hacer:**
- Tu PR en `hardcore-ai/c2` debe estar mergeado a `main`
- La carpeta `Estación N/` debe ser visible en https://github.com/hardcore-ai/c2/

**Por qué a esta hora:** los estudiantes empiezan a leer el material previo a la clase. Si el link del repo está roto, perdés credibilidad antes de empezar.

---

### T-3h — Material publicado en Circle

**Qué pasa:** Andrea publica el post con todo el material.

**Tu rol:** confirmar a Andrea que el repo está en main. Nada más.

---

### T-0 — Clase

Estás en zoom, prendes cámara, abres el deck. El material lleva 3 horas disponible para los estudiantes que lo quisieron revisar.

**Estructura de agenda obligatoria (clase de 2 horas):**

```
00:00 - 00:10   Apertura + dinámica de pares
00:10 - 01:10   Teoría / contenido principal (60 min)
01:10 - 01:15   Break corto
01:15 - 01:45   Práctica + 30 min de espacio de conversación ←  no negociable
01:45 - 01:55   Cierre con tarea + meta-pregunta
01:55 - 02:00   Anuncios / próximos pasos
```

El bloque de **30 min de espacio de conversación** es un requerimiento del programa, no opcional. Ver [`../how-to/06-espacio-de-conversacion.md`](../how-to/06-espacio-de-conversacion.md) para tácticas concretas y justificación basada en data de tutorías previas.

---

## Variante: estaciones bonus (jueves)

Mismo timeline pero con menor exigencia de manual del estudiante. Mínimo viable:
- Deck PDF
- Tarea o reflexión (opcional)
- No requiere repo público

Si haces una estación bonus, valida con Danny qué subset del paquete aplica.
