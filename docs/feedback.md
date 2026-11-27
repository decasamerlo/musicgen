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

## Round 2 (generated 2026-11-27)

Every clip kept round 1's v2 settings (planner on, caption kept, 70 BPM, seed 42), added section tags in `lyrics`, and ended with `[Outro - fade out]`.

| Clip | Settings | Feedback |
|---|---|---|
| a | 60 s: intro, sax solo, violin solo, outro | Feels so good, but looped it would always sound the same and get boring after a few minutes. The sax wasn't distinguishable (that's okay). It went silent for the last few seconds. |
| b | 60 s: intro, flute solo, violin solo, outro | Very good, and it didn't feel like always the same. The flute wasn't distinguishable (okay). |
| c | 60 s: wordless chant (`[Chant - deep male choir]`, lines like `Ohh... ohh... ohh...`), slide guitar solo | Felt really good, but the chants couldn't be heard. Why not v4's voice, mumbling instead of saying words? |
| d | 90 s: chant, sax solo, chant, violin solo | Really, really good. The chants couldn't be heard, but it was very good to listen to. Some variations could use more plates (cymbals). Definitely keep the violin. Some variations could use a banjo-like or high-tuned guitar instead of the plates. |

The silence: all four clips end with 1 to 6 seconds of near-silence (a: about 6 s). The model seems to finish the song before the requested duration and pad the rest; assembly will trim it.

What changes for round 3 (all 90 s, built on d):

- Vocals: back to v4's voice description ("deep, weathered male vocal"), now humming and moaning in full lines of 8 to 9 syllables (`Mmm hmm mmm, mmm hmm mmm`) under `[Verse - hummed]` and `[Verse - moaning]`.
- Keep the violin solo in every clip.
- One clip with more cymbals and sax, one with banjo and flute in place of the cymbals, one with a high-strung acoustic guitar in place of the cymbals.
- The cymbals-and-sax request again with other seeds, to hear how much two tracks from one request differ.
- Both seeds set: `seed` for the generator and `lm_seed` for the planner. The engine reads `lm_seed` although its docs say the planner's seed is always random; whether that makes a clip repeatable is still to be checked.
