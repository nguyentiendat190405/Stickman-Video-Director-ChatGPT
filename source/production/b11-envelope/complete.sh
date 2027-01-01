#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/../.."
export HOME="$PWD/local-home" B_CAPTION_FONT="$PWD/vendor/assets/fonts/NotoSans.ttf"
film=production/b11-envelope/film
for s in 1 2 3 4 5 6; do test -s "$film/part$s/final.mp4"; node vendor/scripts/autopilot.mjs verify --style B11 --project "$film/part$s" > "$film/part$s/verify.json"; done
for s in 1 2 3 4 5 6; do echo "file 'part$s/final.mp4'"; done > "$film/concat.txt"
ffmpeg -nostdin -v error -y -f concat -safe 0 -i "$film/concat.txt" -map 0:v -c:v copy "$film/combined.mp4"
env/voice/bin/python - <<'PYPCM'
from pathlib import Path
import json,subprocess as sp,numpy as np,soundfile as sf
p=Path("production/b11-envelope/film");timeline=json.loads((p/"timeline.json").read_text());ys=[]
for i,(o,d) in enumerate(timeline["parts"],1):
 y=np.frombuffer(sp.check_output(["ffmpeg","-v","error","-i",str(p/f"part{i}"/"final.mp4"),"-vn","-ar","48000","-ac","2","-f","f32le","-"]),np.float32).reshape(-1,2)
 n=round(d*48000);ys.append(np.pad(y[:n],((0,max(0,n-len(y))),(0,0))))
sf.write(p/"native-mix.wav",np.concatenate(ys),48000,subtype="FLOAT")
PYPCM
env/voice/bin/python production/b11-envelope/score.py
# Original mix: keep native narration, subtitles and effects. Add quiet ambience and original score.
ffmpeg -nostdin -v error -y -i "$film/combined.mp4" -i "$film/native-mix.wav" -i "$film/original-ambience.wav" -filter_complex "[1:a][2:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.86:level=false:latency=true[a]" -map 0:v -map '[a]' -c:v copy -c:a aac -b:a 224k -ar 48000 -movflags +faststart "Chiec-phong-bi-trong-NET-KE-B11.mp4"
ffmpeg -nostdin -v error -xerror -i "Chiec-phong-bi-trong-NET-KE-B11.mp4" -f null -
ffprobe -v error -show_streams -show_format -of json "Chiec-phong-bi-trong-NET-KE-B11.mp4" > "$film/final-probe.json"
