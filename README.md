# musicgen

A command-line pipeline, in its early stages, to generate atmospheric dark blues with AI and assemble the tracks into long videos.

The plan:

- **Music:** [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5), run locally on CPU through [acestep.cpp](https://github.com/ServeurpersoCom/acestep.cpp), its C++/GGML port.
- **Assembly:** FFmpeg joins the tracks, crossfades and normalizes them, and renders the video.

Only free tools are used. Scripts, configs and metadata live in this repository; the engine, the model weights and the generated audio and video stay out of it (see `.gitignore`).

## Setup

```bash
scripts/setup-engine.sh
```

It clones acestep.cpp at a pinned commit into `engine/`, builds it for CPU, and downloads its four models (about 4.4 GB, pinned to one revision and checked against their SHA-256) into `models/`. It needs git, curl, a C++ compiler and cmake; `uv tool install cmake` installs cmake without sudo. Rerunning it skips what is already done. `scripts/setup-engine.sh --large` also fetches a larger planner (1.7B) and the XL generator, 7.3 GB more, which round 5 preferred (below). `--extra` fetches the 4B planner and the XL SFT generator, 9.8 GB more, which round 7 tests; the flags combine.

## What works so far

From test clips of 30 seconds to 3 minutes, on a laptop with a Ryzen 5 7535U and no dedicated GPU:

- **Speed:** with the default models, generating takes about 4 to 6.5 times the track's length; a 3-minute track took 13.5 minutes. The ratio didn't grow with length: the 3-minute track ran at the same pace per second of audio as a 30-second one. A 1-hour volume should then take 4.5 to 6.5 hours, an overnight run (an estimate: no track longer than 3 minutes has been measured).
- **The larger models sound better, at about twice the time.** In round 5, the 1.7B planner composed the most complete clip yet, and the XL generator's render of a plan was judged worth its time over the usual generator's on both plans tried. Together they took 25 minutes for a 3-minute track, which held up without sounding like a loop; a 1-hour volume would take about 8.4 hours. A round picks them per clip with `lm_model` and `synth_model` (see `rounds/05/round.toml`).
- **Give each track sections.** Clips built from section tags in `lyrics` (`[Intro - drone and slide guitar]`, `[Sax Solo - breathy]`, `[Violin Solo - expressive]`, `[Outro - fade out]`) were liked far more than a 3-minute track from a caption alone, which lacked spark. The model treats them as suggestions, though: it doesn't always keep their order, and in round 3 a violin solo took the place of the sax, flute and slide guitar solos asked for.
- **Expect silence at the end, and sometimes in the middle.** The model can finish the song before the requested duration and pad the rest: round 2's clips ended with 1 to 6 seconds of near-silence. Assembly has to trim it before crossfading. A clip that stops abruptly into that silence cuts off its last note, which trimming can't fix; one that fades out sounds fine. One round 3 clip also went silent for 4 seconds mid-track and then came back.
- **Keep the planner on.** Without `ace-lm` (DiT only), the audio sounded unpolished.
- **Set `use_cot_caption: false`.** By default the planner rewrites the caption, and it turned a dark, slow description into upbeat blues-rock at 115 BPM.
- **Set the tempo** (about 70 BPM) instead of leaving it to the planner.
- **Write the vocals ourselves.** The 0.6B planner's lyrics came out unintelligible, so vocals are wordless, written into the request. Short lines like `Ohh... ohh... ohh...` under a `[Chant]` tag couldn't be heard at all; full lines of 8 to 9 syllables (`Mmm hmm mmm, mmm hmm mmm`) under `[Verse 1 - hummed]`, with a "deep, weathered male vocal humming and moaning without words" in the caption, came through clearly.
- **Set both seeds**: `seed` for the generator and `lm_seed` for the planner. The engine's docs say the planner's seed is always random, but it reads `lm_seed`: rerunning a planner with the same seeds gave identical output (whether the generator repeats too is untested). One run so far broke this: in round 7, the 4B planner composed a different track for a request that three reruns all planned the same way, for no known reason. Changing only the seeds gives a clearly different track.
- **Name models with their `.gguf` suffix** in a request (`acestep-5Hz-lm-0.6B-Q8_0.gguf`). The engine's docs say to leave it out, which fails with "not found in registry".

## Running a round

A round is a few short test clips, generated to hear what a change in the prompts does. Each lives in a folder in `rounds/`, with a `round.toml` that lists the clips and what each one tests:

```bash
scripts/round.py generate rounds/04
```

It runs the planner and the generator for each clip in turn, 6 to 8 minutes per 90-second clip with the default models and about 12 with the XL generator. The audio goes to `out/rounds/04/`, and the requests, logs and timings to `out/rounds/04/work/`. As each clip finishes, a section for it is added to `rounds/04/notes.md`, ready for listening notes. The section lists the points where the sound changes, so the listener can write what plays in each stretch, and flags a quiet start, a silent gap, or an ending that cuts into silence. A rerun skips the clips already generated. The script runs through [uv](https://docs.astral.sh/uv/), which provides the Python 3.11 or later and the numpy it needs.

`scripts/round.py analyse <clip.wav>` prints the same for any clip.

Rounds 1 to 3 came before the script: [docs/feedback.md](docs/feedback.md) keeps their feedback and what each round taught.
