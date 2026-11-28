# Round 4: listening notes

One section per clip, generated from [round.toml](round.toml). For each clip, write what you
hear in each stretch, a rating from 1 to 5, and any notes.

## a-duet

**Tests:** A male and a female voice humming together in the second verse; acoustic guitar chords in the background; a slow fade-out.

[a-duet.wav](../../out/rounds/04/a-duet.wav) · 90 s · generated in 6 min 45 s · seeds 42 (generator), 42 (planner)

Asked for, in this order: Intro - instrumental, slide guitar → Verse 1 - male voice, hummed → Violin Solo - expressive → Verse 2 - male and female voices together, in harmony → Outro - slow fade out

Where the sound changes (estimated; the model doesn't always play the sections in the order asked,
so write what you hear):

| Time | Level | What you hear |
|---|---|---|
| 0:00–0:06 | normal | Intro: feels like an intro this time |
| 0:06–0:26 | normal | First voice (to 0:30) |
| 0:26–1:14 | normal | Violin to 1:00, then the second voice |
| 1:14–1:18 | normal | Second voice |
| 1:18–1:27 | loud | Second voice to 1:24, then the first voice again, 1:24–1:27 |
| 1:27–1:30 | silence | The last notes seem cut, then silence: no good |

- Stops abruptly at 1:27, cutting into 3 s of silence.

Rating (1–5): not given

Notes: The first and second voices are good, and the music overall was fine. It didn't feel like a duet, though: male, then female, not together.

## b-male-then-female

**Tests:** A male voice in the first verse and a female voice in the second; more cymbals; ending on a last chord left ringing.

[b-male-then-female.wav](../../out/rounds/04/b-male-then-female.wav) · 90 s · generated in 6 min 34 s · seeds 42 (generator), 42 (planner)

Asked for, in this order: Intro - instrumental, slide guitar → Verse 1 - male voice, hummed → Violin Solo - expressive → Verse 2 - female voice, moaning → Outro - last chord ringing out

Where the sound changes (estimated; the model doesn't always play the sections in the order asked,
so write what you hear):

| Time | Level | What you hear |
|---|---|---|
| 0:00–0:06 | quiet | |
| 0:06–0:34 | normal | |
| 0:34–0:51 | loud | |
| 0:51–1:15 | normal | |
| 1:15–1:26 | normal | |
| 1:26–1:30 | silence | |

- Stops abruptly at 1:26, cutting into 4 s of silence.

Rating (1–5): not given

Notes: Bad. The voice sounds unpolished, and there are many moments where the volume drops way down for a short time, scattered around, though the music never stops completely. (A count of short drops in loudness doesn't single b out: round 3's a, the favorite, has more of them, so the detector can't flag what was heard here.)

## c-wail

**Tests:** One voice in both verses, the second rising to a violin-like wail (uppercase asks for intensity); acoustic guitar chords; a fast guitar run into one last ringing note.

[c-wail.wav](../../out/rounds/04/c-wail.wav) · 90 s · generated in 6 min 29 s · seeds 42 (generator), 42 (planner)

Asked for, in this order: Intro - instrumental, slide guitar → Verse 1 - hummed → Violin Solo - expressive → Verse 2 - moaning, rising to a wail → Outro - fast slide guitar run, ending on one ringing note

Where the sound changes (estimated; the model doesn't always play the sections in the order asked,
so write what you hear):

| Time | Level | What you hear |
|---|---|---|
| 0:00–0:35 | normal | |
| 0:35–0:40 | loud | |
| 0:40–1:18 | normal | |
| 1:18–1:23 | loud | |
| 1:23–1:28 | quiet | Fade-out: felt good, but sounded like a violin, not a guitar |
| 1:28–1:30 | silence | |

- Fades out over 3 s, then 2 s of silence from 1:28.

Rating (1–5): not given

Notes: Sounds unpolished, and overall not that good: round 3's clips were better.

## d-round3a-new-generator-seed

**Tests:** Round 3's clip a with the same planner seed and another generator seed: does it come out as a variation of the same track, with the same melody and other details? If so, a loved track can get variations for a long video.

[d-round3a-new-generator-seed.wav](../../out/rounds/04/d-round3a-new-generator-seed.wav) · 90 s · generated in 6 min 22 s · seeds 7 (generator), 42 (planner)

Asked for, in this order: Intro - drone and slide guitar → Verse 1 - hummed → Sax Solo - breathy → Verse 2 - moaning → Violin Solo - expressive → Outro - fade out

Where the sound changes (estimated; the model doesn't always play the sections in the order asked,
so write what you hear):

| Time | Level | What you hear |
|---|---|---|
| 0:00–0:07 | normal | |
| 0:07–0:26 | normal | |
| 0:26–0:51 | normal | |
| 0:51–1:21 | normal | |
| 1:21–1:26 | normal | The ending, ~1:21–1:29: very good, keep this kind of ending everywhere |
| 1:26–1:30 | quiet | |

- Fades out over 4 s to the end.

Rating (1–5): not given

Notes: Very similar to round 3's a, but the violin is unpolished, as if it were trying to play two notes. Round 3's a felt better polished overall.

## What the round showed

- `[Intro - instrumental, slide guitar]` gave an intro that felt like one (a).
- Asking for two voices gave them in turn, not together (a). Male then female in turns, as asked in b, came out with an unpolished voice.
- Three clips of four sounded unpolished (b, c, d), and round 3's sounded better.
- Rendering round 3 a's plan with another generator seed (d) gave a very similar track, so a plan can be re-rendered as a variation. Its violin came out less polished, though: the generator seed affects polish.
- Endings: d's (fast guitar notes, fading out, ~1:21–1:29, the same plan as round 3's a) is the one to keep everywhere. The outro tags didn't control the ending: a's "slow fade out" and b's "last chord ringing out" still cut into silence, and c's fast guitar run came out as a violin fade.
- Where the listener named a change in a, the detected cuts were 4 to 6 s off (0:26 for 0:30, 1:18 for 1:24) or missing (1:00).
