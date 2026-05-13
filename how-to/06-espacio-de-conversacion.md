# How-to — Diseñar 30 minutos de espacio de conversación en tu clase

> **Requerimiento operacional (no negociable):** cada clase formal debe incluir al menos **30 minutos contiguos** donde los estudiantes generen conversación abierta, intercambien experiencias, hagan preguntas fuera del guión y comenten sin que el instructor avance el contenido.

Este documento explica por qué y cómo. La justificación viene de la tutoría de José Alanya del martes 12 de mayo 2026.

---

## Por qué este requerimiento

### El dato

La tutoría del martes 12 de mayo (101 minutos, 15 estudiantes hablaron, facilitada por Danny + José Alanya) generó el feedback más alto de la cohorte hasta la fecha. Pero **no es replicable** una tutoría entera dentro de una clase formal — la clase tiene estructura, la tutoría no.

Lo que sí es replicable: **el dinamismo conversacional**. Y ese dinamismo necesita tiempo protegido para que aparezca.

### La evidencia (cita verbatim de estudiantes en esa tutoría)

> **Sebastián Jaramillo (01:17:15):** "Muchas gracias. Me sirvió mucho porque mientras los estaba escuchando, fui mejorando mucho el Product Vision Board. Entonces me pareció muy interesante todo el feedback de todos."

> **Diego Gomez (01:17:39):** "Lo bueno de poder no tener respuesta a las preguntas específicas que uno tiene... tema de personalización al grupo y al curso, que es valioso, pues no es algo masivo, pregrabado, sino que también uno puntualmente detecta eso."

> **Francisco Murcia (37:13):** "Es tal vez uno como quitarse el velo de uno, porque uno a veces dice como que oiga, estoy haciendo trampa por utilizar la IA... es un gran velo que tenemos todos."

> **Fabián Heredia (01:19:55, reportando el ejercicio en vivo):** "Y yo dije mierda, pues tienen toda la razón. Y ahora qué hago, porque todo lo que dijeron es cierto."

> **Óscar R (01:36:21):** "Estas sesiones o estas tutorías son muy importantes en estas primeras fases, porque ahora con este tema de las ideas y los agentes trae más relevancia la definición de especificación."

Sebastián mejoró su entregable **mientras escuchaba a otros**. Diego nombró la personalización como el valor diferencial. Francisco se atrevió a verbalizar una vulnerabilidad ("estoy haciendo trampa con AI"). Esos momentos no aparecen en bloques de teoría — aparecen en espacio abierto.

### El mecanismo: cross-pollination

En la tutoría hubo cinco momentos documentados de estudiantes ayudando a estudiantes sin intervención del facilitador:

1. **Sebastián escribió en chat el prompt completo de los "3 expertos mundiales"** cuando Diego preguntó por él. Diego reaccionó con 👍.
2. **Darío Arteaga extendió la respuesta de Danny a Jairo** sobre cambio de mindset: "creo que hay para agregar a tu respuesta..."
3. **Isaac volvió 30 min después** con una pregunta refinada, conectando explícitamente con el hilo de Diego.
4. **José Alanya complementó la respuesta de Danny a Sandra** con un caso paralelo de ASP que vivió el año pasado en cliente.
5. **Maritza hizo una pregunta de "curiosidad técnica"** que mostró seguimiento activo, no demanda.

Estos cinco momentos solo aparecen cuando el espacio está abierto. En un bloque de teoría con clock running, no surgen.

---

## Qué SÍ funciona y qué NO en una clase formal

| Patrón de la tutoría | ¿Funciona en clase formal? |
|----------------------|----------------------------|
| Cambio de tema cada 3-5 min siguiendo manos levantadas | ❌ No |
| Demo improvisada que termina destruyendo la idea original | ⚠️ Solo si está pre-cargada |
| Tangentes históricas (IBM 11%, COBOL, Claude Code Security) | ❌ No |
| Espacio para vulnerabilidad ("estoy un poco perdido") | ✅ Con tiempo protegido |
| "Déjame contarte mi caso" | ✅ Como bloque deliberado |
| Cross-pollination entre estudiantes | ✅ Inducible explícitamente |
| Preguntas de vuelta para confirmar entendimiento | ✅ Transversal |
| Generalización individual → grupal | ✅ Práctica habitual |

---

## Cómo diseñar tus 30 minutos

Cuatro movimientos tácticos. Los puedes combinar, pero al menos dos deben aparecer.

### Movimiento 1 — "Déjame contarte mi caso" (10-12 min)

**Mecánica:** 3-4 estudiantes pre-seleccionados (los avisas el día previo por WhatsApp) comparten su contexto en **2 minutos cada uno**. No es pitch — es: "este es mi producto, este es el problema en el que estoy atascado". Tú respondes corto (60 segundos) y siempre cierras generalizando al grupo:

> "A la mitad de ustedes les va a pasar esto mismo." (Danny a Francisco, 02:04)

**Por qué funciona:** convierte una duda individual en aprendizaje colectivo. Y le da espacio a la vulnerabilidad sin presión de que "todos hablen" (que paraliza).

**Trampa común:** dejar que el primer caso se extienda 10 min. Pon timer visible.

---

### Movimiento 2 — Cross-pollination inducida (5-8 min)

**Mecánica:** después de una pregunta de un estudiante, ANTES de responder tú, abres al grupo:

> "¿Alguien más ha enfrentado algo parecido? ¿Alguien que ya pasó por esto?"

**Patrón observado:** cuando Danny pasó la palabra a José Alanya (01:09:28), apareció una historia de cliente real (migración Figma → arneses de manufactura) que ningún PowerPoint podría reproducir. **El valor del par no se replica con material pre-grabado.**

**Trampa común:** silencio incómodo. Si pasan 5 segundos sin que alguien hable, tira un anzuelo específico:

> "[Nombre], ¿tú no estabas haciendo algo parecido con [contexto que recuerdas]?"

---

### Movimiento 3 — Demo en vivo con falla deliberada (8-10 min)

**Mecánica:** ejecutas la herramienta de la clase (Claude Code, Lovable, Cursor, lo que aplique) con un caso real frente a la cohorte. **Idealmente el caso falla o produce algo inesperado.**

**Por qué funciona:** Danny ejecutó Claude Code en vivo durante la tutoría con su sistema de Scrow (41:00 → 47:00) y un segundo Deep Research **mató la idea** ("AIsa no ganó el hackathon, Coinbase Commerce ya hace esto gratis"). Fabián comentó después (01:19:55): "yo dije mierda, pues tienen toda la razón."

Si la demo siempre sale bien, los estudiantes asumen que en producción también. Si la demo falla controladamente, aprenden a anticipar.

**Trampa común:** confundir "demo en vivo" con "demo en vivo del happy path". El valor está en que **vean cómo manejas la falla**.

---

### Movimiento 4 — Cierre con meta-pregunta (5 min)

**Mecánica:** últimos 5 minutos antes del cierre formal:

> "¿Qué se llevan? Denme el feedback así de una vez."

**Lo que pasa:** los estudiantes que están listos lo dicen sin filtro. Sebastián y Diego en esta tutoría dieron frases que ahora son testimonio reutilizable. Sirve para tres cosas:

1. **Diagnóstico en tiempo real** — sabes si el contenido aterrizó.
2. **Material para marketing** — esas frases son oro para anunciar la próxima cohorte.
3. **Reflexión forzada para el estudiante** — verbalizar lo aprendido lo fija.

**Trampa común:** convertirlo en una ronda "obligatoria" donde todos opinan. Mejor abierto, 2-3 voces, 90 segundos cada una.

---

## Ubicación en la agenda

El bloque de 30 minutos **no va al final** como "Q&A si queda tiempo". Va **integrado**, idealmente envolviendo o intercalando la práctica.

Estructura recomendada para una clase de 2 horas (7pm-9pm):

```
00:00 - 00:10   Apertura + dinámica de pares (apertura conversacional ya empieza acá)
00:10 - 01:10   Teoría / contenido principal (60 min)
01:10 - 01:15   Break corto
01:15 - 01:45   PRÁCTICA + ESPACIO DE CONVERSACIÓN (30 min)
                ← acá vives los 4 movimientos
                ← Danny y tutores circulan, pero también detienen para
                  cross-pollination cuando aparece la oportunidad
01:45 - 01:55   Cierre con tarea + meta-pregunta
01:55 - 02:00   Anuncios / próximos pasos
```

> **Nota:** los 30 minutos pueden distribuirse (10 + 10 + 10) o concentrarse, pero **deben ser identificables como bloque**. No es "voy interactuando todo el tiempo" — es un bloque diseñado donde el contenido para de avanzar y la conversación toma protagonismo.

---

## Cómo medir si funcionó

Indicadores que viste en la tutoría que querés replicar:

- [ ] **Al menos 5 estudiantes hablaron espontáneamente** (no respondieron preguntas dirigidas — hablaron porque quisieron)
- [ ] **Al menos un caso de cross-pollination** (estudiante a estudiante, sin que tú intermediaras)
- [ ] **Al menos una intervención de vulnerabilidad** ("no entendí X", "estoy atascado", "siento que estoy haciendo trampa")
- [ ] **Al menos un comentario verbatim** que sirva como testimonio futuro
- [ ] **Tu meta-pregunta de cierre tuvo más de una respuesta**

Si lograste 3 de 5 en una clase de 60 estudiantes virtual, lo hiciste bien. Si lograste 4-5, replícalo como tu estilo permanente.

---

## Por qué esto es especialmente importante AHORA

Cita literal de Óscar R al cierre de la tutoría (01:36:21):

> "Estas sesiones son muy importantes en estas primeras fases, porque ahora con este tema de las ideas y los agentes trae más relevancia la definición de especificación."

Las primeras estaciones del journey son cuando el estudiante todavía está formando su mental model de "qué es producir un producto AI". Si esas primeras horas son solo escuchar al instructor, **no se internaliza**. La conversación es lo que fija el modelo mental.

---

*Fuente: análisis del transcript completo de la tutoría del 12 de mayo 2026, conducida por Danny Bravo y José Alanya. Material original disponible en el sistema interno (no público).*
