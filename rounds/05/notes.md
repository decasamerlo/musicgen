# Round 5: listening notes

One section per clip, generated from [round.toml](round.toml). For each clip, write what you
hear in each stretch, a rating from 1 to 5, and any notes.

## a-xl-generator

**Tests:** Round 3's a with the same plan, rendered by the XL generator. Next to round 3's a: is it more polished?

[a-xl-generator.wav](../../out/rounds/05/a-xl-generator.wav) · 90 s · generated in 11 min 56 s · seeds 42 (generator), 42 (planner)

Asked for, in this order: Intro - drone and slide guitar → Verse 1 - hummed → Sax Solo - breathy → Verse 2 - moaning → Violin Solo - expressive → Outro - fade out

Where the sound changes (estimated; the model doesn't always play the sections in the order asked,
so write what you hear):

| Time | Level | What you hear |
|---|---|---|
| 0:00–0:20 | normal | No intro: straight into the voice |
| 0:20–0:26 | normal | |
| 0:26–0:51 | normal | |
| 0:51–1:02 | normal | |
| 1:02–1:21 | normal | |
| 1:21–1:28 | normal | |
| 1:28–1:30 | silence | |

- Fades out over 2 s, then 2 s of silence from 1:28.

Rating (1–5): not given

Notes: Very good. The only thing missing is an intro, probably because of its plan (round 3's a, the same plan, had none either). All the other parts are great, and probably worth the wait.

## b-1-7b-planner

**Tests:** Round 3 a's request composed by the 1.7B planner and rendered by the usual generator: a new track. Are the voices and the arrangement better than round 3's?

[b-1-7b-planner.wav](../../out/rounds/05/b-1-7b-planner.wav) · 90 s · generated in 7 min 03 s · seeds 42 (generator), 42 (planner)

Asked for, in this order: Intro - drone and slide guitar → Verse 1 - hummed → Sax Solo - breathy → Verse 2 - moaning → Violin Solo - expressive → Outro - fade out

Where the sound changes (estimated; the model doesn't always play the sections in the order asked,
so write what you hear):

| Time | Level | What you hear |
|---|---|---|
| 0:00–0:04 | quiet | |
| 0:04–0:26 | normal | |
| 0:26–0:30 | loud | |
| 0:30–1:07 | normal | |
| 1:07–1:11 | quiet | |
| 1:11–1:24 | normal | |
| 1:25–1:30 | silence | |

- Starts quiet: the first 4 s are well below the clip's usual level.
- Stops abruptly at 1:25, cutting into 5 s of silence.

Rating (1–5): not given

Notes: Way more complete than any clip before, and it felt very good. Still, the XL generator seems worth it: next to c, the same plan rendered by XL, the difference seems worth the time.

## c-1-7b-planner-xl-generator

**Tests:** b's plan rendered by the XL generator. Next to b, it shows what the generator alone changes.

[c-1-7b-planner-xl-generator.wav](../../out/rounds/05/c-1-7b-planner-xl-generator.wav) · 90 s · generated in 12 min 23 s · seeds 42 (generator), 42 (planner)

Asked for, in this order: Intro - drone and slide guitar → Verse 1 - hummed → Sax Solo - breathy → Verse 2 - moaning → Violin Solo - expressive → Outro - fade out

Where the sound changes (estimated; the model doesn't always play the sections in the order asked,
so write what you hear):

| Time | Level | What you hear |
|---|---|---|
| 0:00–0:04 | normal | |
| 0:04–0:25 | normal | |
| 0:25–0:32 | loud | |
| 0:32–1:06 | normal | |
| 1:06–1:24 | loud | |
| 1:24–1:28 | normal | |
| 1:28–1:30 | silence | |

- Stops abruptly at 1:28, cutting into 2 s of silence.

Rating (1–5): not given

Notes: Great too, as good as this round's a.

## d-3min

**Tests:** A 3-minute track, the real length, with both larger models: does it hold up for 3 minutes, and does it end like round 4's d (fast guitar notes, fading out)?

[d-3min.wav](../../out/rounds/05/d-3min.wav) · 180 s · generated in 25 min 10 s · seeds 42 (generator), 42 (planner)

Asked for, in this order: Intro - instrumental, slide guitar → Verse 1 - hummed → Instrumental - slide guitar and drone → Verse 2 - moaning → Violin Solo - expressive → Verse 3 - hummed, softer → Outro - fast guitar notes, fading out

Where the sound changes (estimated; the model doesn't always play the sections in the order asked,
so write what you hear):

| Time | Level | What you hear |
|---|---|---|
| 0:00–0:04 | very quiet | More a fade-in than an intro: okay |
| 0:04–0:16 | quiet | |
| 0:16–1:39 | normal | |
| 1:39–2:06 | normal | |
| 2:06–2:34 | normal | |
| 2:34–2:50 | normal | |
| 2:50–2:54 | quiet | |
| 2:55–3:00 | silence | |

- Starts quiet: the first 14 s are well below the clip's usual level.
- Fades out over 5 s, then 5 s of silence from 2:55.

Rating (1–5): not given

Notes: The intro felt more like a fade-in. That's okay: it can go into the mix alongside tracks that have a real intro. The rest is very good: the violin great, the voice okay. The 3 minutes don't feel like a boring loop; tiny differences stand out. It felt really good: "I'd hear that for an hour if needed".

## What the round showed

- The XL generator was worth its time on both plans it rendered: a, round 3 a's plan, came out "very good… probably worth the wait", and on the 1.7B planner's plan the listener would keep XL over the usual generator (b next to c). It takes about 1.9 times as long: 11 min against 5 min 46 s for the generating step of a 90 s clip.
- The 1.7B planner's plan, even with the usual generator, was "way more complete" than any clip before (b). The planner takes 1 min 14 s to 1 min 17 s per 90 s clip, against 38 to 49 s for the 0.6B.
- With both larger models, a 3-minute track held up (d): no boring loop, with small differences standing out. It took 25 min, so a 1-hour volume would take about 8.4 hours before discarding any track.
- The plan depends only on the planner and its request and seed, not on the generator: a's audio codes were identical to round 3 a's, and b's to c's. So a's missing intro came with round 3 a's plan.
- d's 14 s quiet opening came out as a fade-in rather than an intro, which is fine next to tracks with a real intro.
- Endings weren't commented on. The detector found fades in a and d, and abrupt stops into silence in b (1:25) and c (1:28): the XL generator didn't change how b's plan ends.

