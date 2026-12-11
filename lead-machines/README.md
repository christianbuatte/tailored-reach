# Lead machines

Each folder is one machine: `machine.py` (the daily pull), `product.json` (the card the website shows), and `video/` (demo video + poster).

`python3 build_catalog.py` writes `catalog.json`, the list the website reads to show one clickable product per machine with its demo video.

To add a machine: copy a folder, change the source and filters, run it, make its video, write its `product.json`, rebuild the catalog.
