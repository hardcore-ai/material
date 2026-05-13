#!/usr/bin/env python3
"""Generate all 27 slide images for E2 C2 in parallel batches."""

import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from google import genai
from google.genai import types

# Load API key from .env
env_path = Path("/Users/dannybravo/proyectos/hcai/.env")
if env_path.exists():
    for line in env_path.read_text().splitlines():
        if line.startswith("GEMINI_API_KEY="):
            os.environ["GEMINI_API_KEY"] = line.split("=", 1)[1].strip()
            break

OUTPUT_DIR = Path("/Users/dannybravo/proyectos/hcai/c2/Estación 2/images")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

STYLE_SUFFIX = ", cinematic high-quality professional, black background #000000, lime yellow #E4F063 accents, brand-coherent aesthetic, no text in image, 16:9 aspect ratio"

SLIDES = [
    (1, "portada", "Abstract topographical map with glowing lime green discovery path winding through dark mountainous terrain, exploration and mapping metaphor, minimalist futuristic, satellite view aesthetic, ethereal data overlays"),
    (2, "pares", "Two minimalist abstract human figures facing each other in deep conversation, energy lines and lime green particles connecting them, dialogue and exchange concept, mutual reflection aesthetic, ethereal floating silhouettes"),
    (3, "chegg", "Dramatic dark visualization of a stock market chart falling off a cliff edge, jagged red downward line breaking through floor, financial collapse aesthetic, cinematic dark lighting with subtle lime green grid lines in the background, photorealistic 3D rendering"),
    (4, "jasper", "Elaborate sand castle being washed away by a powerful ocean wave in slow motion, dramatic destruction moment, fragility metaphor for fragile business, stormy dark atmosphere with hints of lime green bioluminescence in the water spray, cinematic photography"),
    (5, "duolingo", "Cold metallic robotic hand displacing a warm glowing human hand, stark emotional contrast, conceptual art about technological replacement and broken trust, dramatic chiaroscuro lighting, lime green warmth emanating from the human hand fading"),
    (6, "patron", "Three dark dominoes falling in sequence on the left side, one single domino remaining standing tall with lime green energy glow on the right side, minimalist geometric composition, dramatic side lighting, conceptual photography of survival vs collapse"),
    (7, "dos-caminos", "Two divergent paths in a futuristic landscape, both equally illuminated with lime green light, the left path leading to an open market plaza with neon glow, the right path leading to a corporate fortress with glowing windows, dual journey concept, aerial perspective"),
    (8, "fde-numeros", "Massive glowing lime green bridge spanning a deep dark canyon, on the left side a derelict 'demo' fortress with broken lights, on the right side a thriving 'production' city with bright lime lights, bridge representing the last mile of AI deployment, dramatic engineering visualization, aerial dusk view"),
    (9, "seccion-01", "Massive number 01 carved in ancient weathered stone, erosion patterns visible on the edges with some particles being washed away into mist, while the core remains solid and unchanging, durability concept, lime green light highlighting the unchanging core, dramatic lighting"),
    (10, "test-durabilidad", "Industrial vertical filter or sieve separating golden nuggets from gray sand particles, the gold workflows pass through and stack solidly while output dust dissolves into the air, metaphor for durability testing, lime green light highlighting the gold, dark dramatic industrial aesthetic"),
    (11, "seccion-02", "Massive number 02 being examined under a giant magnifying glass, detective investigation aesthetic, lime green spotlight beam through the lens illuminating details, dark moody noir background, dramatic depth of field"),
    (12, "preguntas-5", "Five glowing diagnostic checkpoints arranged vertically in a futuristic dashboard, each checkpoint with a pulsing lime green light, medical and engineering inspection metaphor, holographic interface aesthetic, dark control room atmosphere"),
    (13, "seccion-03", "Massive number 03 surrounded by warning hazard symbols and caution patterns, danger zone aesthetic, lime green caution tape wrapping the number, dramatic warning composition, industrial safety meets futuristic design"),
    (14, "trampas-3", "Three distinct danger zones in triptych composition: leftmost red ocean with shark silhouettes, center crumbling demo stage with broken spotlight, rightmost quicksand pit with sinking platform, warning aesthetic, dark and ominous with lime green hazard accents on each zone"),
    (15, "seccion-04", "Massive number 04 constructed from medieval fortress walls and defensive moats, castle architecture meets futuristic design, lime green protective energy barriers, dramatic upward perspective showing impregnability"),
    (16, "moats-3", "Three massive stone pillars labeled by their structural design as DATA DISTRIBUTION TRUST holding up a glowing platform above, Greek temple meets futuristic architecture, dramatic upward perspective, monumental scale, lime green light emanating from the platform"),
    (17, "perplexity", "Glowing answer cloud floating in space with multiple verified source citations connecting like organic roots beneath it, trust verification visualization, but small fracture cracks appearing in some of the roots showing vulnerability, lime green primary with dark blue secondary tones"),
    (18, "clay", "Silhouette of a professional figure with a glowing crown-like title GTM ENGINEER appearing above their head like a category emerging from the void, spotlight moment of category creation, lime green energy forming the crown of title, inspirational hero composition"),
    (19, "elegir-moat", "Three glowing crystal shards floating in space, each crystal distinctly shaped to represent a different concept, a hand reaching to choose only one of them, decision making moment, dramatic spotlight on the choice being made, lime green energy emanating from all three with one more intense"),
    (20, "seccion-05", "Massive number 05 made of intersecting glowing question marks, uncomfortable inquiry aesthetic, dramatic confrontational lighting from below, lime green pulses traveling through the question mark structures"),
    (21, "preguntas-incomodas", "Five challenging gates or barriers arranged in a path receding into the distance, each gate numbered and glowing with increasing intensity, validation gauntlet aesthetic, hero's journey through hard questions, lime green energy crackling on each gate"),
    (22, "transicion-practica", "Two parallel work stations glowing in sequence: leftmost station for strategic thinking with floating holographic documents and lime green annotations, rightmost station for AI collaboration with holographic interface and data streams, hands-on building moment, dark workspace aesthetic"),
    (23, "refinar-pvb", "Clean strategic canvas template floating in 3D space with green checkmarks appearing one by one on different sections, blueprint aesthetic, sections being validated and refined, planning tool visualization, lime green confirmation marks with subtle particle effects"),
    (24, "crear-prd", "Developer hands collaborating with a holographic AI interface, a PRD document being co-created in real-time with text streaming, partnership between human strategy and AI execution, lime green data flowing between human and machine, futuristic workspace with dark ambient lighting"),
    (25, "tarea", "Futuristic calendar interface with three milestones glowing on Tuesday Thursday and Saturday markers, week ahead visualization, productive planning aesthetic, lime green progress indicators and energy lines connecting the days"),
    (26, "mensaje-final", "Dramatic window of opportunity opening with golden lime green light streaming through, an hourglass on the side with sand flowing slowly, urgency meets opportunity, now or never moment, cinematic emotional composition"),
    (27, "cierre", "Clean closing composition with subtle achievement celebration, lime green particles dispersing into the dark space, professional ending aesthetic, sense of momentum moving forward, ethereal lighting with depth"),
]


def generate_one(slide_num, slug, prompt):
    """Generate a single slide image."""
    full_prompt = prompt + STYLE_SUFFIX
    output_path = OUTPUT_DIR / f"slide-{slide_num:02d}-{slug}.png"

    if output_path.exists() and output_path.stat().st_size > 1000:
        return (slide_num, slug, "SKIP (exists)", None)

    try:
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        response = client.models.generate_content(
            model="gemini-3-pro-image-preview",
            contents=[full_prompt],
            config=types.GenerateContentConfig(
                response_modalities=['TEXT', 'IMAGE'],
                image_config=types.ImageConfig(
                    aspect_ratio="16:9",
                    image_size="2K",
                ),
            ),
        )

        for part in response.parts:
            if part.inline_data:
                image = part.as_image()
                image.save(str(output_path))
                return (slide_num, slug, "OK", str(output_path))

        return (slide_num, slug, "NO_IMAGE_RETURNED", None)
    except Exception as e:
        return (slide_num, slug, f"ERROR: {str(e)[:200]}", None)


def main():
    print(f"Generating {len(SLIDES)} images to {OUTPUT_DIR}")
    print(f"Parallelism: 4 concurrent\n")

    start = time.time()
    results = []

    # Use 4 concurrent threads to avoid hitting rate limits
    with ThreadPoolExecutor(max_workers=4) as executor:
        future_to_slide = {
            executor.submit(generate_one, num, slug, prompt): (num, slug)
            for num, slug, prompt in SLIDES
        }
        for future in as_completed(future_to_slide):
            num, slug = future_to_slide[future]
            result = future.result()
            results.append(result)
            elapsed = time.time() - start
            status = result[2]
            mark = "✓" if status == "OK" else ("•" if "SKIP" in status else "✗")
            print(f"[{elapsed:6.1f}s] {mark} Slide {result[0]:02d} {result[1]:<25} {status}")
            sys.stdout.flush()

    elapsed = time.time() - start
    ok = sum(1 for r in results if r[2] == "OK")
    skipped = sum(1 for r in results if "SKIP" in r[2])
    failed = sum(1 for r in results if r[2] not in ("OK",) and "SKIP" not in r[2])
    print(f"\nDone in {elapsed:.1f}s — {ok} generated, {skipped} skipped, {failed} failed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
