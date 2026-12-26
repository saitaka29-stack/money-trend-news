rm -f frames/s_*; node render.js still "$@" && ffmpeg -v error -y -pattern_type glob -i 'frames/s_*.jpg' -vf "scale=400:-1,tile=6x3:padding=6" -frames:v 1 frames/sheet.jpg
