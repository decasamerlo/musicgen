# Listening feedback

What the listener thought of each round of generated clips, and what it changed in the next round's prompts.

## Round 1 (generated 2026-11-26)

Every clip used the turbo DiT, generator seed 42 and the same base caption: dark, slow instrumental blues with raw resonator slide guitar over a low atmospheric drone, sparse brushed drums, upright bass and a smoky late-night mood.

| Clip | Settings | Feedback |
|---|---|---|
| v1 | 30 s, the planner rewrote the caption (115 BPM) | Way too upbeat. Disliked. |
| v2 | 30 s, caption kept (`use_cot_caption: false`), 70 BPM | Pretty good: slower, good bending sounds, quiet drums and plate-like cymbals. Could use a breath instrument (sax or flute). Violin is welcome as a "cherry on the cake", only in special moments. |
| v3 | v2 without the planner (DiT only) | No good: sounds unpolished. |
| v4 | v2 with vocals, lyrics written by the 0.6B planner | Very good, but no word was understandable. Use wordless vocals instead, like Viking-style music. |
| v5 | v2 at 3 minutes | Missing something, "no spark". |

What changes for round 2:

- Keep the planner on, with `use_cot_caption: false`, at about 70 BPM.
- Add sax or flute, and give the violin a single solo section.
- Vocals: a wordless deep male chant ("Ohh… Ahh…") instead of lyrics.
- Give each track a structure through section tags in `lyrics` (intro, solos, outro), to address v5's lack of spark.
