# Austin office fit-out machine

Office floors in the City of Austin being fitted out, from the city's Issued Construction Permits file. Every lead carries the general contractor's company, contact name and phone straight from the city record.

**Buyers:** office furniture dealers, cabling/AV installers, commercial movers, signage, cleaning, interior subs.

## Source
- `3syk-w9eu` on datahub.austintexas.gov: Issued Construction Permits (free, keyless, updated daily)

## Steps
1. Pull commercial building permits (remodel, addition and remodel) issued in the last 120 days.
2. Keep office fit-out work of 3,000 sq ft or more; drop roofs, signs, telecom, parking, warehouse/manufacturing/retail/restaurant, public owners and finished permits.
3. Read the floor from the address or description.
4. Flag buildings with several floors under way at once.
5. Grade A/B/C on size, status, freshness, floor known, multi-floor building and GC phone.
6. Write `out/austin_office_fitout_<date>.csv` and `out/summary_<date>.json`.

## Run
    python3 machine.py
    python3 machine.py --days 60 --min-sqft 10000

## Limits
- Austin records remodel valuations as placeholders, so leads are ranked by square feet, not dollars.
- Issued permits only: later than plan review, but the GC is named.
- No tenant or architect field; the GC is the contact. Emails come from enrichment.
- Move-in date is an estimate (90 days after issue).
