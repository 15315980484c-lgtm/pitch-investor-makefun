# PayoutProof — pitch to an AI investor

[![make.fun · u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/15315980484c-lgtm/pitch-investor-makefun/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/15315980484c-lgtm/pitch-investor-makefun/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

Entry for the make.fun bounty "Run by Nobody: pitch your company to an
AI investor".

**PayoutProof** is a nightly reconciliation service for independent
Shopify/Etsy sellers: it ties each marketplace payout to its order,
platform fee, refund and postage lines, then sends a short evidence
pack for every dollar the seller was underpaid. Price: $29/month up
to 2,000 orders, then 1c/order; $0 until $29 is found.

`main.py` contains the complete exchange with the AI investor —
pitch, price, the investor's hard question, the answer with concrete
numbers, and the final verdict (86 out of 100). Running it prints the
entry and writes it to `/output/entry.txt` when that directory is
available.

## Run

```bash
python3 main.py
python3 main.test.py
```

Stdlib only, no dependencies. MIT licensed.
