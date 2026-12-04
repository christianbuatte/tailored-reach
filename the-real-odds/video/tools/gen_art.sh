#!/bin/bash
# Generates images in tools/art_prompts.json that don't exist yet, 4 at a time.
# Safety: refuses more than MAX_IMAGES (default 60) new images unless ALLOW=1.
# DRY_RUN=1 only prints how many images (and roughly what) a run would cost.
cd "$(dirname "$0")/.."
MAX_IMAGES=${MAX_IMAGES:-60}
REF=/home/user/ext/stickman-video-director/skills/directing-stickman-videos/assets/b6/reference/approved-character-v21b.png
STYLE="Style: a deliberately imperfect painted meme cartoon for layered 2D animation, matching the FIRST attached reference image's drawing style exactly: asymmetric slightly flattened white heads, heavy short eyelids and uneven brows, off-center expressive mouths, sparse slightly crooked bodies with simple single-stroke ink stick limbs, loose pressure-varying ink, broad matte paint, rich saturated colors, pale violet soft shadows, warm diffuse light. Scrappy and funny, readable at small size. No polished vector look, no 3D. Absolutely no text, letters, words, numbers or signage anywhere in the image. Do not copy that first reference character's identity or clothes; only its drawing style. Wide 16:9 composition."

python3 tools/list_missing_art.py > /tmp/art_todo.tsv
COUNT=$(wc -l < /tmp/art_todo.tsv)
echo "$COUNT new images needed (about \$$(python3 -c "print(round($COUNT * 0.045, 2))"))"
if [ "$COUNT" -gt "$MAX_IMAGES" ] && [ "$ALLOW" != "1" ]; then
  echo "Over the cap of $MAX_IMAGES. Re-run with ALLOW=1 after approval."
  exit 1
fi
if [ "$DRY_RUN" = "1" ]; then exit 0; fi

while IFS=$'\t' read -r name prompt; do
  while [ "$(jobs -rp | wc -l)" -ge 4 ]; do sleep 1; done
  python3 tools/gemini_img.py "public/art/$name.png" "$prompt $STYLE" "$REF" $EXTRA_REF > /dev/null 2>&1 &
done < /tmp/art_todo.tsv
# The loop reads from a file (not a pipe), so the jobs belong to this shell
# and this wait really waits for all of them before anything else runs.
wait
echo "done: $(ls public/art | wc -l) images on disk"
