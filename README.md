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

It clones acestep.cpp at a pinned commit into `engine/`, builds it for CPU, and downloads its four models (about 4.4 GB, pinned to one revision and checked against their SHA-256) into `models/`. It needs git, curl, a C++ compiler and cmake; `uv tool install cmake` installs cmake without sudo. Rerunning it skips what is already done.
