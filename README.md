# meal-plan-publisher

A Claude Agent SDK skill that builds a printable multi week meal plan from a dietary preset. Weekly grids, aggregated grocery list, prep checklist, KDP and Etsy compliant trim.

## What it does

You pick a diet (`high_protein`, `mediterranean`, `glp1_friendly`, `vegetarian`, `low_carb`, `family_friendly`) and a week count. The skill builds a 7 day grid for each week with breakfast, lunch, and dinner from a curated recipe pool. It aggregates ingredients across the week into a grocery list scaled to the household size, and emits a Sunday plus midweek prep checklist.

## Why it exists

Meal plan PDFs are a high evergreen demand niche on Etsy and KDP. Manually composing a 4 week plan with a deduped grocery list and prep checklist takes hours. This skill makes it a one shot CLI run with deterministic recipe pools and ingredient math, leaving the Claude side free for niche flavored cover copy and SEO.

## Quick start

```bash
pip install -e .
build-meal-plan --diet glp1_friendly --weeks 4 --serves 2
```

Output:

```
output/glp1_friendly_4wk_meal_plan.json
output/glp1_friendly_listing.json
```

## Inputs

| Flag | Default | Notes |
|---|---|---|
| `--diet` | required | One of `high_protein`, `mediterranean`, `glp1_friendly`, `vegetarian`, `low_carb`, `family_friendly`. |
| `--weeks` | 4 | Number of weeks to plan. |
| `--serves` | 2 | Household size. Scales the grocery list. |
| `--seed` | 0 | Deterministic recipe selection. |

## Adding a new diet

Add a new tuple of `Recipe` entries to `scripts/diets.py` and register it in the `DIETS` mapping. Tests will pick it up automatically through the `DIETS` parameterization.

## How it fits the Claude Agent SDK skill pattern

`SKILL.md` declares the conversational entries. The recipe pool, ingredient aggregation, and prep checklist are deterministic Python so the LLM never has to invent recipes or sum quantities. Claude is reserved for cover copy and SEO variations.

## Developing

```bash
pip install -e ".[dev]"
pytest -v
```

## License

MIT.

## Author

Kerry Dean Jr. github.com/whodeanie
