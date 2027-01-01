#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export B_CAPTION_FONT="$PWD/vendor/assets/fonts/NotoSans.ttf"
./netke doctor --style "$1"
case "$1" in
 B6) cd projects/clean
     ../../env/b6/bin/python render.py a b c d e f
     bash finish ;;
 B11) for n in 1 2 3 4 5 6;do
         d=production/b11-envelope/film/part$n
         for verb in check render verify;do
           node vendor/scripts/autopilot.mjs "$verb" --project "$d" --style B11 --trusted-code
         done
       done
       bash production/b11-envelope/complete.sh ;;
 B13) cd projects/emu
      for n in a b c d e f;do python3 render.py "$n";done
      ffmpeg -v error -y -f concat -safe 0 -i join.txt -c copy picture.mp4
      ffmpeg -v error -y -i picture.mp4 -vf "ass=film.ass:fontsdir=../../vendor/assets/fonts" -threads 6 -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -an subbed.mp4
      bash finish ;;
 *) echo "Use bash replay.sh B6, B11 or B13";exit 2;;
esac
