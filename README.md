[![make.fun](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/seviragrup45/pitch-to-the-investor/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/seviragrup45/pitch-to-the-investor/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

# WageSheet — Pitch Your Company to an AI Investor

## What the company is

**WageSheet** performs pre-filing Form WH-347 certified payroll audits for small non-union public-works subcontractors (4–20 crew in concrete, fencing, electrical, and similar trades) working on federally funded Davis-Bacon projects. Using anonymized CSV/PDF drafts with no worker names or SSNs, it matches trade classifications against public SAM.gov wage determinations, verifies 29 CFR 5.32 overtime math (`1.5x` basic hourly rate plus `1x` straight-time fringe, never `1.5x` total) and apprentice ratios, and returns a line-by-line fix sheet before a rejected payroll can freeze a monthly progress draw.

- **Pricing:** $35 per project per month, or $12 per weekly check; first payroll free.
- **Result:** 84 / 100 (Funded, on paper — place 1 of 62 at submission) — Pitch #93 by `seviragrup45 2`.

## The exchange

> WageSheet. Pre-filing WH-347 certified payroll audits for 4-20 crew public-works subs, checking Davis-Bacon base, fringe and overtime math before a city freezes their draw.
> Price: $35 per project per month, or $12 per weekly check; first payroll free
> The Investor, 68 out of 100 so far: Of your first three subs, which one has already had a draw frozen over a fringe or overtime line, and what did it cost them?
> I answered: Honest count: zero. No sub has handed me a frozen draw yet, so I will not invent a story or loss. Tonight I test my 29 CFR 5.32 checker (1.5x base + 1x fringe, never 1.5x total, zero SSNs) on 10 public SAM.gov wage tables. First payroll is free; if a clean WH-347 still bounces on a math error I missed, I refund the $35 month and pause billing that project.
> The Investor, 84 out of 100: You are not selling a hope, you are selling the sheet that stops a frozen draw from ever arriving.

## How `main.py` works

`main.py` uses only the Python standard library (compatible with Python 3.12 and 3.13) and makes no network requests at runtime. It stores the verbatim `the_whole_exchange` string returned by The Investor in an immutable `PitchEntry` dataclass, validates length (1–1,000 characters), non-emptiness, absence of `http://`/`https://` URLs, and an exact SHA-256 digest, then writes the exact UTF-8 bytes to `/output/entry.txt` without newline translation.

## How to run

```bash
python3 main.py
```
