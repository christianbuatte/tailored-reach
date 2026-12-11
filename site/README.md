# Tailored Reach site

Static site. No build step except the machine pages.

- `index.html`, `styles.css`, `data.js`: homepage (data.js holds the Austin map points and sample rows)
- `machines/<slug>/`: one product page per machine, generated. Don't edit by hand.

## Add or update machines
Machines come from `lead-machines/catalog.json` (built by `lead-machines/build_catalog.py`).

    python3 lead-machines/build_catalog.py
    python3 site/build_machines.py            # or: python3 site/build_machines.py path/to/lead-machines

That copies each machine's video and poster, writes its page, and refreshes the machine cards on the homepage.

## Contact
All contact goes to christian@tailoredreach.com. The forms open a pre-filled email; `/?k=FLOOR#start` fills the keyword field.

## Preview locally
    cd site && python3 -m http.server 8000
