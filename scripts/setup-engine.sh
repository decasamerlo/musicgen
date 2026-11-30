#!/usr/bin/env bash
# Sets up the music engine: acestep.cpp (a C++/GGML port of ACE-Step 1.5), built for CPU in
# engine/, and the four GGUF models it needs in models/. Both are pinned to the versions the
# first tests ran on, since a newer engine or model can make the same seed sound different.
#
# Safe to rerun: each step skips what is already done. With --large it also fetches a larger
# planner (1.7B) and the XL generator, 7.3 GB more, which round 5 preferred. With --extra it
# fetches the 4B planner and the XL SFT generator, 9.8 GB more, which round 7 tests.
#
# Needs git, curl, sha256sum, a C++ compiler and cmake (`uv tool install cmake` installs cmake
# without sudo).
# JOBS sets the parallel build jobs (default 6): all 12 threads at once can exhaust this
# laptop's memory.
set -euo pipefail

ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
ENGINE_DIR=$ROOT/engine/acestep.cpp
MODELS_DIR=$ROOT/models
JOBS=${JOBS:-6}

ENGINE_REPO=https://github.com/ServeurpersoCom/acestep.cpp.git
ENGINE_COMMIT=973517be024ff8b6bbd50e0adc9e308ab2ed71b3 # 2026-11-17

MODELS_REPO=Serveurperso/ACE-Step-1.5-GGUF
MODELS_REVISION=666ac70204440867d8c01ba4b119cc79c95b370a
# sha256, size in bytes, file
MODELS=(
	"0599862ac5d15cd308e1d2e368373aea6c02e25ebd1737ad4a4562a0901b0ef8 337420928 vae-BF16.gguf"
	"972f23255e46adfe744a0eb9a0039f3c63988f65753b0968d776e8b27168c321 784144960 Qwen3-Embedding-0.6B-Q8_0.gguf"
	"bdaf9e292d4470f31c19cafeaca1b74936a114667e3a85e5d33b65247e9908ec 709846656 acestep-5Hz-lm-0.6B-Q8_0.gguf"
	"288f708a61cfc241013a98a62f98ba331f83fe34d0d3559acdd9b0f6a2f7cd6b 2549528000 acestep-v15-turbo-Q8_0.gguf"
)
LARGE_MODELS=(
	"726f99a82f050b32ebc5c5e36acaa9d7acd06bfe5e579a62b00e0d0d6d0b7ec6 1975837568 acestep-5Hz-lm-1.7B-Q8_0.gguf"
	"4f1044fb646374fb5730e10f64325766883eb2fc02a643c1b403f2d61f39dc19 5305828736 acestep-v15-xl-turbo-Q8_0.gguf"
)
EXTRA_MODELS=(
	"972f91147a167f0c041f1b158d67985a82c0f6a852e68cdf70e46030cf08b1bc 4457323648 acestep-5Hz-lm-4B-Q8_0.gguf"
	"d7b06fadab214375ef5ebcfa44bf4a10489ea364b119f5b9ecbcd870408bdab9 5305828704 acestep-v15-xl-sft-Q8_0.gguf"
)

for arg in "$@"; do
	case "$arg" in
	--large) MODELS+=("${LARGE_MODELS[@]}") ;;
	--extra) MODELS+=("${EXTRA_MODELS[@]}") ;;
	*)
		echo "usage: $0 [--large] [--extra]" >&2
		exit 2
		;;
	esac
done

for tool in git curl sha256sum c++ cmake; do
	if ! command -v "$tool" >/dev/null; then
		echo "missing: $tool" >&2
		if [ "$tool" = cmake ]; then echo "  install it with: uv tool install cmake" >&2; fi
		exit 1
	fi
done

# 1. Engine source at the pinned commit
if [ ! -d "$ENGINE_DIR/.git" ]; then
	git clone "$ENGINE_REPO" "$ENGINE_DIR"
fi
if [ "$(git -C "$ENGINE_DIR" rev-parse HEAD)" != "$ENGINE_COMMIT" ]; then
	git -C "$ENGINE_DIR" fetch origin
	git -C "$ENGINE_DIR" checkout --detach "$ENGINE_COMMIT"
fi
git -C "$ENGINE_DIR" submodule update --init --recursive

# 2. CPU build, redone only when the pinned commit changes. Upstream's buildcpu.sh turns on BLAS,
# which needs libopenblas-dev from apt (sudo); this build leaves it off.
STAMP=$ENGINE_DIR/build/.built-commit
if [ "$(cat "$STAMP" 2>/dev/null)" = "$ENGINE_COMMIT" ]; then
	echo "[ok] engine built at ${ENGINE_COMMIT:0:7}"
else
	cmake -S "$ENGINE_DIR" -B "$ENGINE_DIR/build" -DCMAKE_BUILD_TYPE=Release
	cmake --build "$ENGINE_DIR/build" --config Release -j "$JOBS"
	echo "$ENGINE_COMMIT" >"$STAMP"
fi

# 3. Models at the pinned revision, each checked against its SHA-256
mkdir -p "$MODELS_DIR"
for entry in "${MODELS[@]}"; do
	read -r sum size file <<<"$entry"
	path=$MODELS_DIR/$file
	have=$(stat -L -c %s "$path" 2>/dev/null || echo 0)
	if [ "$have" -gt "$size" ]; then
		echo "$path is larger than expected ($have > $size bytes): remove it and rerun" >&2
		exit 1
	fi
	if [ "$have" -lt "$size" ]; then
		echo "[download] $file"
		curl -fL --retry 3 -C - -o "$path" \
			"https://huggingface.co/$MODELS_REPO/resolve/$MODELS_REVISION/$file"
	fi
	if echo "$sum  $path" | sha256sum --check --status; then
		echo "[ok] $file"
	else
		echo "$path does not match its SHA-256: remove it and rerun" >&2
		exit 1
	fi
done

echo "Engine binaries: $ENGINE_DIR/build (ace-lm, ace-synth, ace-server)"
echo "Models: $MODELS_DIR"
