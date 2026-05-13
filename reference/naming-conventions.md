# Reference — Naming Conventions

Convenciones para nombres de archivos, carpetas, branches y commits.

---

## Archivos del material

### Patrón base

```
hcai-cN-eM-<tipo>.<extensión>
```

- `cN` = cohorte (c1, c2, c3...)
- `eM` = estación (e1, e2, e3... hasta e12)
- `<tipo>` = qué es el archivo

### Tipos válidos

| Sufijo | Qué es |
|--------|--------|
| `.md` (sin sufijo extra) | Documento maestro de la estación (working notes) |
| `-deck.pptx` | Deck source editable |
| `-deck.pdf` | Deck exportado |
| `-script-presentacion.md` | Script verbatim del instructor |
| `-slides-estructura.md` | Brief de cada slide |
| `-manual-estudiante.md` | Manual del estudiante MD |
| `-manual-estudiante.pdf` | Manual del estudiante PDF |

### Ejemplos

```
hcai-c2-e2.md
hcai-c2-e2-deck.pptx
hcai-c2-e2-deck.pdf
hcai-c2-e2-manual-estudiante.md
hcai-c2-e2-manual-estudiante.pdf
hcai-c2-e2-script-presentacion.md
hcai-c2-e2-slides-estructura.md
```

---

## Carpetas del repo público

`hardcore-ai/c2/` usa carpetas con nombre legible (acento + espacio):

```
Estación 1/
Estación 2/
Estación 3/
...
Estación 12/
```

**No usar:** `estacion-1`, `e1`, `E1`, `Estacion 1` (sin acento).

---

## Branches

```
feat/estacion-N         # nueva estación
docs/estacion-N-fix     # corrección
refactor/estacion-N-X   # refactor específico
```

---

## Commits

Formato: [Conventional Commits](https://www.conventionalcommits.org/) en español.

```
<tipo>(estación-N): <descripción imperativa corta>

<cuerpo opcional con bullets de cambios>

Co-Authored-By: Claude <noreply@anthropic.com>
```

Tipos comunes:
- `feat` — funcionalidad nueva (sube material nuevo)
- `docs` — corrección de docs / texto
- `fix` — corrección de bug en script o template
- `refactor` — cambio de estructura sin cambiar contenido
- `chore` — limpieza, renombres, ajustes menores

Ejemplo real:

```
feat(estación-2): materiales completos de la Estación 2

Estructura del template para co-creación de PRD con AI, con AgentVault
como ejemplo trabajado.
```

---

## Imágenes de slides

```
slide-NN-<slug>.png       # NN con leading zero (01, 02... 29)
```

Ejemplos:
- `slide-01-portada.png`
- `slide-08-fde-numeros.png`
- `slide-26-aidlc.png`

Si regeneras una imagen, hacé backup con sufijo `.vN.png`:
- `slide-04-jasper.v1.png` (versión original)
- `slide-04-jasper.png` (versión actual)
