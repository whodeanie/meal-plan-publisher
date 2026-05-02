---
name: meal-plan-publisher
description: Generate a printable meal plan PDF from a dietary preset and a week count. Daily meal grid, grocery list aggregator, prep checklist, KDP and Etsy compliant trim. Use when the user asks for a meal plan, weekly menu, or printable meal prep workbook.
allowed_tools: [Read, Write, Bash]
---

# Meal Plan Publisher

A printable meal plan PDF on a dietary theme, with grocery aggregation and a per day prep checklist.

## When to use

- The user asks for a printable meal plan or weekly menu.
- The user wants a meal prep workbook in a specific dietary niche (high protein, mediterranean, GLP-1 friendly, vegetarian, low carb).
- The user is shipping printables on Etsy or KDP and wants this as a recurring catalog item.

## Inputs

- `diet`: preset like `high_protein`, `mediterranean`, `glp1_friendly`, `vegetarian`, `low_carb`, `family_friendly`.
- `weeks`: number of weeks (default 4).
- `meals_per_day`: 3 by default (breakfast, lunch, dinner). Snack adds a 4th column.
- `serves`: 1 (single), 2 (couple), 4 (family).

## Stages

1. Pick recipe pool from preset (curated lists in `scripts/diets.py`).
2. Build a weekly grid: 7 days, N meals per day, no recipe repeats within a week.
3. Aggregate ingredients across the week into a grocery list (deduped, summed quantities).
4. Generate prep checklist: what to do Sunday vs midweek.
5. Assemble PDF: cover, week grids, grocery list, prep checklist, recipe index.

## Outputs

- `output/{diet}_{weeks}wk_meal_plan.pdf`, KDP compliant 8.5x11.
- `output/{diet}_listing.json` for storefront upload.

## Conversational entry

When the user says any of:
- "Make a meal plan for X"
- "4 week vegetarian meal prep workbook"
- "GLP-1 friendly weekly menu PDF"

Run `python -m scripts.build_plan --diet glp1_friendly --weeks 4 --serves 2`.
