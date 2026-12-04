"""Print name<TAB>prompt for every image in art_prompts.json not yet on disk."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for name, prompt in json.load(open(os.path.join(ROOT, os.environ.get('PROMPTS', 'tools/art_prompts.json')))).items():
    if not os.path.exists(os.path.join(ROOT, 'public/art', name + '.png')):
        print(name + '\t' + prompt)
