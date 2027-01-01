#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for x in node npm ffmpeg ffprobe python3 uv curl; do command -v "$x" >/dev/null || { echo "Missing $x"; exit 1; }; done
./netke doctor --style B11
./netke doctor --style B13
( cd vendor
  npm ci --no-audit --no-fund
  for s in B11 B13; do node scripts/autopilot.mjs setup --style "$s" --install; done )
UV_CACHE_DIR="$PWD/.uv-cache" python3 studio/setup_voice.py
UV_CACHE_DIR="$PWD/.uv-cache" uv pip install --python env/voice/bin/python faster-whisper==1.2.1
mkdir -p voice/asr-small
for f in config.json model.bin tokenizer.json vocabulary.txt; do
  test -s "voice/asr-small/$f" || curl --proto '=https' -fsSL --retry 1 "https://huggingface.co/Systran/faster-whisper-small/resolve/main/$f" -o "voice/asr-small/$f"
done
python3 - <<'PYCHECK'
from pathlib import Path
import hashlib,json
for name,sha in json.loads(Path('studio/asr-model-sha256.json').read_text()).items():
    p=Path('voice/asr-small')/name
    if hashlib.sha256(p.read_bytes()).hexdigest()!=sha:
        raise SystemExit('ASR model checksum mismatch: '+name)
print('ASR model checksum: all matched')
PYCHECK
mkdir -p .agents/skills/net-ke "$HOME/.local/bin"
test -e .agents/skills/net-ke/SKILL.md || ln -s "$PWD/SKILL.md" .agents/skills/net-ke/SKILL.md
test -e "$HOME/.local/bin/netke" || ln -s "$PWD/netke" "$HOME/.local/bin/netke"
if [[ -n "${SVD_SOURCE:-}" ]]; then python3 restore.py; fi
test -x env/b6/bin/python || uv venv --python 3.12 env/b6
uv pip install --python env/b6/bin/python -r requirements-b6-tested.txt
make doctor
make test
