# The Retainer Floor — free calculator

A single static page. Three calculators for agencies and freelancers, in the order that matters:

1. **The floor** — annual cost ÷ billable hours ÷ (1 − margin): what an hour has to earn.
2. **An account** — revenue ÷ hours delivered, against the floor: what it actually earned, and the annual gap.
3. **A discount** — the discount ÷ the margin: what a discount really removes from profit.

No signup, no tracking, no network calls. Everything is computed in the browser and nothing is sent anywhere.

**Live:** https://rh9ak9dnj-svg.github.io/retainer-floor/

## What is inside

- `index.html` — the whole site: markup, styles and the calculator script in one file. No build step.
- Worked numbers are reproduced from the sample agency in **Agency Retainer Profit OS** (Northlane Studio,
  ten people, 2026): $1,096,200 of cost, 10,476 billable hours, a 25% target margin, a floor of $139.52 an hour,
  an effective rate of $132.55, and $93,669 of annual gap across seven of twelve accounts.

## The free companion

A 14-page guide on the same four numbers, with the account table, the discount table, the change-order email,
the contract terms, the hiring trigger and a twelve-point audit, plus two CSV templates:

https://kingsearch.gumroad.com/l/retainer-floor-kit

## The paid file

The workbook that recalculates twelve accounts — client P&L, rate builder by role, capacity plan, a 46-page
manual and a Notion pack:

https://kingsearch.gumroad.com/l/agency-retainer-profit-os ($24, code `FLOOR25` for 25% off while it lasts)

## Run it locally

Open `index.html` in a browser, or:

    python3 -m http.server 8000

## Licence

Free to use and share, with attribution to KingSearch. Not for resale.
