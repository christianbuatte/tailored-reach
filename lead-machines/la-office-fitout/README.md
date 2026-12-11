# LA office fit-out machine

Office floors in the City of Los Angeles being fitted out (tenant improvements), found from LADBS permit filings while most are still in plan check, before furniture, cabling, AV and movers are chosen.

**Buyers:** office furniture dealers, cabling/AV installers, commercial movers, signage, cleaning, interior subs.

## Sources (free, City of LA open data)
- `gwh9-jnip`: LADBS building permits submitted, 2020 to present (refreshed weekly)
- `6rrh-rzua`: Listing of Active Businesses (tenant guess by address and suite)

## Steps
1. Pull commercial office alteration/addition permits submitted in the last 120 days.
2. Keep fit-out work at $250k+; drop supplementals, equipment, parking, telecom, finished jobs, national and public tenants.
3. Read floor, suite and square footage from the permit text.
4. Flag towers with several floors fitting out at once.
5. Guess the tenant from the business register (suite match is stronger than same-floor).
6. Grade A/B/C on value, stage (plan check scores higher), size, floor known, tenant known, multi-floor tower.
7. Write `out/la_office_fitout_<date>.csv` and `out/summary_<date>.json`.

## Run
    python3 machine.py               # defaults: 120 days, $250k floor
    python3 machine.py --days 90 --min-value 500000

## Limits
- City of LA only (not Santa Monica, Culver City, Beverly Hills, Burbank or unincorporated county).
- LA's permit file has no contractor or applicant names; contacts come from enrichment (Clay/Anymail).
- Tenant match is a guess and says how sure it is.
- Move-in date is an estimate: 150 days after filing in plan check, 90 after issue.
