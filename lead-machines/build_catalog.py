"""Collect every machine's product.json into catalog.json for the website.
Each machine folder holds product.json (+ video/ and poster). Run after a machine's daily run."""
import json, glob, os
here = os.path.dirname(os.path.abspath(__file__))
items = []
for p in sorted(glob.glob(os.path.join(here, "*", "product.json"))):
    d = json.load(open(p)); folder = os.path.basename(os.path.dirname(p))
    for k in ("video", "poster"):
        if d.get(k): d[k] = f"lead-machines/{folder}/{d[k]}"
    items.append(d)
json.dump({"machines": items}, open(os.path.join(here, "catalog.json"), "w"), indent=2)
print(len(items), "machines")
