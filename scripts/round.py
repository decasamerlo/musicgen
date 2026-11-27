#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Generate a round of test clips, and the sheet to write listening notes on.

    scripts/round.py generate rounds/04   generate the round's clips that don't exist yet
    scripts/round.py analyse <clip.wav>   print where a clip's sound changes and how it ends

A round is a folder in rounds/ with a round.toml: the request fields every clip shares
under [defaults], then one [[clips]] entry per clip, whose fields override the defaults.
A clip's audio goes to out/rounds/<round>/<name>.wav, and its request, the planner's
output, the engine logs and the timings to out/rounds/<round>/work/<name>/.

As each clip finishes, a section for it is added to the round's notes.md, for the
listener to fill in. Sections already there are never rewritten. A clip whose audio
exists is skipped, so a rerun picks up where the last run stopped; to regenerate a
clip, delete its .wav.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time
import tomllib
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
ENGINE = ROOT / "engine" / "acestep.cpp"
MODELS = ROOT / "models"

# Settings that worked in rounds 1 to 3 (see the README); round.toml can override them.
BASE = {
    "lm_model": "acestep-5Hz-lm-0.6B-Q8_0.gguf",
    "synth_model": "acestep-v15-turbo-Q8_0.gguf",
    "use_cot_caption": False,
    "inference_steps": 8,
    "guidance_scale": 1.0,
    "shift": 3.0,
}
NOT_SENT = {"name", "tests"}  # clip fields for the notes, not for the engine

SILENCE_DB = -45.0  # below this, a stretch counts as silence
LEVEL_HOP = 0.25  # seconds per loudness frame
SECTION_HOP = 0.5  # seconds per timbre frame
MIN_SECTION = 4.0  # seconds


# --- Analysis --------------------------------------------------------------------


def load(path):
    with wave.open(str(path)) as f:
        if f.getsampwidth() != 2:
            sys.exit(f"{path}: expected 16-bit WAV (output_format wav16)")
        sr, ch, n = f.getframerate(), f.getnchannels(), f.getnframes()
        x = np.frombuffer(f.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    return x.reshape(-1, ch).mean(axis=1), sr


def levels(x, sr, hop_s):
    """Loudness in dBFS of each hop_s-long frame."""
    hop = int(sr * hop_s)
    frames = x[: len(x) // hop * hop].reshape(-1, hop)
    return 20 * np.log10(np.sqrt((frames**2).mean(axis=1)) + 1e-9)


def band_energies(x, sr, hop_s):
    """Log energy in 24 frequency bands, 60 Hz to 16 kHz, of each hop_s-long frame."""
    hop = int(sr * hop_s)
    frames = x[: len(x) // hop * hop].reshape(-1, hop) * np.hanning(hop)
    spec = np.abs(np.fft.rfft(frames, axis=1)) ** 2
    freqs = np.fft.rfftfreq(hop, 1 / sr)
    edges = np.geomspace(60, 16000, 25)
    return np.stack(
        [np.log10(spec[:, (freqs >= lo) & (freqs < hi)].sum(axis=1) + 1e-12) for lo, hi in zip(edges[:-1], edges[1:])],
        axis=1,
    )


def partition(feat, k, min_len):
    """Cut feat (frames x dims) into k contiguous stretches with the least variance within each."""
    n = len(feat)
    cs = np.vstack([np.zeros(feat.shape[1]), np.cumsum(feat, axis=0)])
    cs2 = np.concatenate([[0], np.cumsum((feat**2).sum(axis=1))])
    best = np.full((k + 1, n + 1), np.inf)
    back = np.zeros((k + 1, n + 1), dtype=int)
    best[0, 0] = 0
    for m in range(1, k + 1):
        for j in range(m * min_len, n + 1):
            i = np.arange((m - 1) * min_len, j - min_len + 1)
            s = cs[j] - cs[i]
            cost = best[m - 1, i] + cs2[j] - cs2[i] - (s * s).sum(axis=1) / (j - i)
            best[m, j], back[m, j] = cost.min(), i[cost.argmin()]
    cuts, j = [], n
    for m in range(k, 0, -1):
        cuts.append(j)
        j = back[m, j]
    return [0] + cuts[::-1]


def runs(mask):
    """(start, end) frame indices of each run of True in mask."""
    edges = np.diff(np.concatenate([[0], mask.astype(int), [0]]))
    return list(zip(np.flatnonzero(edges == 1), np.flatnonzero(edges == -1)))


def analyse(wav_path, sections):
    """Where the sound changes, and the quiet stretches a listener would trip on.

    The clip is cut into `sections` stretches where its timbre changes most. Times are
    estimates, and say nothing about what plays in each stretch.
    """
    x, sr = load(wav_path)
    db = levels(x, sr, LEVEL_HOP)
    per_s = int(1 / LEVEL_HOP)
    length = len(db) * LEVEL_HOP

    end = len(db)  # first frame of the trailing silence
    while end > 0 and db[end - 1] < SILENCE_DB:
        end -= 1
    if end == 0:
        return {"length": length, "silent": True}
    typical = float(np.median(db[:end][db[:end] >= SILENCE_DB]))
    # Loudness over a sliding second, to see through the gaps between notes.
    power = np.convolve(10 ** (db / 10), np.ones(per_s) / per_s, mode="same")
    smooth = 10 * np.log10(power + 1e-12)

    lead_in = 0
    while lead_in < end and smooth[lead_in] < typical - 8:
        lead_in += 1

    # How the music ends: a fade, or a cut into silence.
    last_second = 10 * np.log10(np.mean(10 ** (db[max(0, end - per_s):end] / 10)))
    cut = end < len(db) and last_second > typical - 12
    fade_start = end
    while fade_start > lead_in and smooth[fade_start - 1] < typical - 6:
        fade_start -= 1

    gaps = [(a, b) for a, b in runs(db[:end] < SILENCE_DB) if a > lead_in and b - a >= per_s]
    dips = [
        (a, b)
        for a, b in runs(smooth[:end] < typical - 15)
        if a > lead_in and b < fade_start and b - a >= 2 * per_s
        and not any(a < gb and ga < b for ga, gb in gaps)
    ]

    feat = band_energies(x, sr, SECTION_HOP)
    stop = int(end * LEVEL_HOP / SECTION_HOP)
    feat = feat[:stop]
    feat = (feat - feat.mean(axis=0)) / (feat.std(axis=0) + 1e-9)
    min_len = int(MIN_SECTION / SECTION_HOP)
    k = max(1, min(sections, stop // min_len))
    cuts = [c * SECTION_HOP for c in partition(feat, k, min_len)]
    stretches = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        level = 10 * np.log10(np.mean(10 ** (db[int(a / LEVEL_HOP):int(b / LEVEL_HOP)] / 10)))
        stretches.append((a, b, level - typical))

    return {
        "length": length,
        "silent": False,
        "stretches": stretches,
        "lead_in": lead_in * LEVEL_HOP,
        "gaps": [(a * LEVEL_HOP, b * LEVEL_HOP) for a, b in gaps],
        "dips": [(a * LEVEL_HOP, b * LEVEL_HOP) for a, b in dips],
        "music_end": end * LEVEL_HOP,
        "cut": cut,
        "fade": (end - fade_start) * LEVEL_HOP,
    }


def mmss(seconds):
    s = round(seconds)
    return f"{s // 60}:{s % 60:02d}"


def loudness_word(rel):
    if rel < -15:
        return "very quiet"
    if rel < -6:
        return "quiet"
    if rel > 3:
        return "loud"
    return "normal"


def checks(a):
    """The things a listener would trip on, one line each."""
    if a["silent"]:
        return ["The whole clip is silent."]
    out = []
    if a["lead_in"] >= 2:
        out.append(f"Starts quiet: the first {a['lead_in']:.0f} s are well below the clip's usual level.")
    out += [f"Silent gap at {mmss(s)}–{mmss(e)} ({e - s:.0f} s), then the music comes back." for s, e in a["gaps"]]
    out += [f"Drops well below its usual level at {mmss(s)}–{mmss(e)}." for s, e in a["dips"]]
    tail = a["length"] - a["music_end"]
    if a["cut"]:
        out.append(f"Stops abruptly at {mmss(a['music_end'])}, cutting into {tail:.0f} s of silence.")
    elif tail >= 1:
        out.append(f"Fades out over {max(a['fade'], 1):.0f} s, then {tail:.0f} s of silence from {mmss(a['music_end'])}.")
    else:
        out.append(f"Fades out over {max(a['fade'], 1):.0f} s to the end.")
    return out


def section_tags(lyrics):
    return re.findall(r"^\[([^\]]+)\]", lyrics or "", flags=re.M)


def stretch_table(a):
    rows = ["| Time | Level | What you hear |", "|---|---|---|"]
    rows += [f"| {mmss(s)}–{mmss(e)} | {loudness_word(rel)} | |" for s, e, rel in a["stretches"]]
    if a["length"] - a["music_end"] >= 1:
        rows.append(f"| {mmss(a['music_end'])}–{mmss(a['length'])} | silence | |")
    return rows


# --- Generation ------------------------------------------------------------------


def load_round(round_dir):
    path = round_dir / "round.toml"
    if not path.exists():
        sys.exit(f"{path} not found")
    with open(path, "rb") as f:
        cfg = tomllib.load(f)
    defaults = cfg.get("defaults", {})
    clips = cfg.get("clips", [])
    if not clips:
        sys.exit(f"{path}: no [[clips]]")
    names = set()
    requests = []
    for clip in clips:
        name = clip.get("name", "")
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
            sys.exit(f"{path}: clip name {name!r} must be lowercase letters, digits and dashes")
        if name in names:
            sys.exit(f"{path}: two clips named {name}")
        names.add(name)
        request = {**BASE, **{k: v for k, v in defaults.items()}, **{k: v for k, v in clip.items() if k not in NOT_SENT}}
        request["output_format"] = "wav16"  # the analysis reads 16-bit WAV
        if not request.get("caption"):
            sys.exit(f"{path}: clip {name} has no caption")
        if not 10 <= request.get("duration", 0) <= 600:
            sys.exit(f"{path}: clip {name} needs a duration from 10 to 600 seconds")
        requests.append((clip, request))
    return cfg, requests


def run_engine(tool, request_path, log_path):
    binary = ENGINE / "build" / tool
    start = time.monotonic()
    with open(log_path, "w") as log:
        done = subprocess.run(
            [str(binary), "--models", str(MODELS), "--request", str(request_path)],
            stdout=log, stderr=subprocess.STDOUT,
        )
    if done.returncode != 0:
        tail = log_path.read_text().splitlines()[-15:]
        sys.exit(f"{tool} failed (exit {done.returncode}); end of {log_path}:\n" + "\n".join(tail))
    return time.monotonic() - start


def duration_words(seconds):
    m, s = divmod(round(seconds), 60)
    return f"{m} min {s:02d} s" if m else f"{s} s"


def notes_section(clip, request, wav, notes_path, run):
    a = analyse(wav, max(1, len(section_tags(request.get("lyrics")))))
    link = os.path.relpath(wav, notes_path.parent)
    lines = [f"## {clip['name']}", ""]
    if clip.get("tests"):
        lines += [f"**Tests:** {clip['tests']}", ""]
    took = ""
    if "lm_seconds" in run and "synth_seconds" in run:
        took = f" · generated in {duration_words(run['lm_seconds'] + run['synth_seconds'])}"
    lines += [
        f"[{wav.name}]({link}) · {a['length']:.0f} s{took}"
        f" · seeds {request.get('seed', 'random')} (generator), {request.get('lm_seed', 'random')} (planner)",
        "",
    ]
    tags = section_tags(request.get("lyrics"))
    if tags:
        lines += ["Asked for, in this order: " + " → ".join(tags), ""]
    if a["silent"]:
        lines += ["The whole clip is silent.", ""]
    else:
        lines += [
            "Where the sound changes (estimated; the model doesn't always play the sections in the order asked,",
            "so write what you hear):",
            "",
            *stretch_table(a),
            "",
            *[f"- {c}" for c in checks(a)],
            "",
        ]
    lines += ["Rating (1–5):", "", "Notes:", "", ""]
    return "\n".join(lines)


def generate(round_dir):
    round_dir = round_dir.resolve()
    if not (ENGINE / "build" / "ace-synth").exists():
        sys.exit("The engine isn't built: run scripts/setup-engine.sh first")
    cfg, requests = load_round(round_dir)
    out = ROOT / "out" / "rounds" / round_dir.name
    notes_path = round_dir / "notes.md"
    if not notes_path.exists():
        title = cfg.get("title", f"Round {round_dir.name}")
        notes_path.write_text(
            f"# {title}: listening notes\n\n"
            "One section per clip, generated from [round.toml](round.toml). For each clip, write what you\n"
            "hear in each stretch, a rating from 1 to 5, and any notes.\n\n"
        )
    engine_commit = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"], cwd=ENGINE, capture_output=True, text=True
    ).stdout.strip()

    for n, (clip, request) in enumerate(requests, 1):
        name = clip["name"]
        work = out / "work" / name
        wav = out / f"{name}.wav"
        request_path = work / "request.json"
        planned = work / "request0.json"
        run_path = work / "run.json"
        prefix = f"[{n}/{len(requests)}] {name}:"

        same_request = request_path.exists() and json.loads(request_path.read_text()) == request
        if wav.exists():
            if not same_request:
                print(f"{prefix} round.toml changed since it was generated; delete {wav.relative_to(ROOT)} to regenerate")
            else:
                print(f"{prefix} done already")
        else:
            work.mkdir(parents=True, exist_ok=True)
            if not same_request:
                request_path.write_text(json.dumps(request, indent=4) + "\n")
                planned.unlink(missing_ok=True)
            run = json.loads(run_path.read_text()) if run_path.exists() and same_request else {}
            if not planned.exists():
                print(f"{prefix} planning...", end=" ", flush=True)
                run["lm_seconds"] = run_engine("ace-lm", request_path, work / "lm.log")
                run_path.write_text(json.dumps(run, indent=4) + "\n")
                print(duration_words(run["lm_seconds"]))
            print(f"{prefix} generating {request['duration']} s of audio...", end=" ", flush=True)
            run["synth_seconds"] = run_engine("ace-synth", planned, work / "synth.log")
            print(duration_words(run["synth_seconds"]))
            run.update(engine_commit=engine_commit, finished=time.strftime("%Y-%m-%d %H:%M"))
            run_path.write_text(json.dumps(run, indent=4) + "\n")
            (work / "request00.wav").rename(wav)

        notes = notes_path.read_text()
        if wav.exists() and not re.search(rf"^## {re.escape(name)}$", notes, flags=re.M):
            run = json.loads(run_path.read_text()) if run_path.exists() else {}
            notes_path.write_text(notes.rstrip("\n") + "\n\n" + notes_section(clip, request, wav, notes_path, run))
            print(f"{prefix} added to {notes_path.relative_to(ROOT)}")


def main():
    parser = argparse.ArgumentParser(description="Generate a round of test clips, and the sheet to write listening notes on.")
    sub = parser.add_subparsers(dest="command", required=True)
    g = sub.add_parser("generate", help="generate the round's clips that don't exist yet")
    g.add_argument("round_dir", type=Path)
    a = sub.add_parser("analyse", help="print where a clip's sound changes and how it ends")
    a.add_argument("wav", type=Path)
    a.add_argument("--sections", type=int, default=6, help="how many stretches to cut it into (default 6)")
    args = parser.parse_args()

    if args.command == "generate":
        generate(args.round_dir)
    else:
        result = analyse(args.wav, args.sections)
        if result["silent"]:
            print("The whole clip is silent.")
            return
        print("\n".join(stretch_table(result)))
        print("\n".join(f"- {c}" for c in checks(result)))


if __name__ == "__main__":
    main()
