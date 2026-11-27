# Listening feedback

What the listener thought of rounds 1 to 3, and what it changed in the next round's prompts. Later rounds keep their notes in `rounds/NN/notes.md`.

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

## Round 3 (generated 2026-11-27)

Every clip was 90 s and built on round 2's d. A deep, weathered male voice hummed and moaned without words in two verses, in lines of 8 to 9 syllables, and both seeds were set. The sections asked for, in order: intro, hummed verse, a solo (sax, flute or slide guitar), moaning verse, violin solo, outro.

| Clip | Settings | What the listener heard | Feedback |
|---|---|---|---|
| a | More cymbals, sax solo | Male humming from the start, a violin solo to 0:51, a female voice humming to 1:21, a fast guitar run to the end | Feels very good, and the humming can be heard clearly now. Looped with small variations, it would work. The intro didn't feel like an intro: it went straight into the music. The guitar-run ending felt very nice. |
| b | Banjo in place of the cymbals, flute solo | Intro, male humming to 0:25, violin to 0:40, another male humming to 0:55, then a synthetic sound fading in and out over acoustic guitar chords to the end | The intro, the humming and the violin felt very nice. The synthetic sound is probably the flute: not what was imagined, but not entirely bad. The fading in and out mid-song is weird (undecided). The acoustic guitar chords in the back were great: keep them in some parts. |
| c | High-strung acoustic guitar in place of the cymbals, slide guitar solo | Intro to 0:20, humming to 0:47, violin solo to 1:02, another humming to 1:27, then silence | The quiet first 6 s took too long; 2 s would do. After that the intro felt very good, and the humming and the violin were great. The fast finish was a nice touch, worth using sometimes, but the silence right after it cut the last note in the middle. No guitar anywhere: only drums, cymbals, humming and violin. The same voice hummed both verses with small changes in the notes, which felt very good. Try some tracks with one voice throughout, some with a male and a female voice in turns, and one with both singing in the same section. |
| d | a's request with both seeds 7 | (no timeline) | Quite different from a. A bit unpolished, but a very good melody. The fade-out is way too fast and cut the last note. At 1:07–1:09 the voice rises to a scream ("aaaAAAaaahhh") that sounded like a violin: very cool, more of that. |

What the round showed:

- The model treats the sections as suggestions. In a, b and c the violin came right after the first verse, in the slot asked for the other solo, and the sax, flute and slide guitar solos didn't appear (unless b's synthetic sound was the flute). It also gave a's second verse a female voice unasked.
- The section times in round 3's report assumed the order asked, so their labels were wrong. Where the listener named a change, a cut detected in the audio fell within 2 s of it (a: 0:51, 1:21; b: 0:13, 0:23, 0:54; c: 0:20, 0:47, 1:02), except b's at 0:40, which it missed. It also cut at points the listener didn't name. From round 4 on, `scripts/round.py` lists those cuts without labels, for the listener to fill in.
- Changing only the seeds gives a clearly different track (a and d).
- `lm_seed` makes the planner repeatable: rerunning a's planner with the same seeds gave identical output.
- A cut into silence (c, d) clips the last note; a fade (a, b) doesn't. Silence can also fall mid-track: b went silent for 4 s at 1:07–1:11 and came back.

From round 4 on, each round lives in `rounds/NN/`: `round.toml` holds what was asked and why, and `notes.md` the listening notes, one section per clip.
