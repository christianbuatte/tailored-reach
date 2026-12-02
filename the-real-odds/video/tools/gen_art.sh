#!/bin/bash
# Generates every image in tools/art_prompts.json that doesn't exist yet (4 at a time).
cd "$(dirname "$0")/.."
REF=/home/user/ext/stickman-video-director/skills/directing-stickman-videos/assets/b6/reference/approved-character-v21b.png
STYLE="Style: a deliberately imperfect painted meme cartoon for layered 2D animation, matching the attached reference character's drawing style exactly: asymmetric slightly flattened white heads, heavy short eyelids and uneven brows, off-center expressive mouths, sparse slightly crooked bodies with simple single-stroke ink stick limbs, loose pressure-varying ink, broad matte paint, rich saturated colors, pale violet soft shadows, warm diffuse light. Scrappy and funny, readable at small size. No polished vector look, no 3D. Absolutely no text, letters, words, numbers or signage anywhere in the image. Do not copy the reference character's identity or clothes; only the drawing style. Wide 16:9 composition."
python3 -c "import json;[print(k+'\t'+v) for k,v in json.load(open('tools/art_prompts.json')).items()]" | while IFS=$'\t' read -r name prompt; do
  [ -f "public/art/$name.png" ] && continue
  while [ "$(jobs -rp | wc -l)" -ge 4 ]; do sleep 1; done
  python3 tools/gemini_img.py "public/art/$name.png" "$prompt $STYLE" "$REF" > /dev/null 2>&1 &
done
wait
ls public/art | wc -l
