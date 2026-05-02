"""CLI entry: build a multi week meal plan with grocery aggregator and prep checklist."""
from __future__ import annotations

import argparse
import json
import os
import random
import sys
from collections import defaultdict
from dataclasses import dataclass

from .diets import DIETS, Recipe, by_course

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


@dataclass
class WeekPlan:
    week: int
    grid: list[dict[str, Recipe | None]]


def build_week(diet: str, week_index: int, seed: int = 0, courses: tuple[str, ...] = ("breakfast", "lunch", "dinner")) -> WeekPlan:
    by_c = by_course(diet)
    rng = random.Random(seed + week_index)
    grid: list[dict[str, Recipe | None]] = []
    used_per_course: dict[str, set[str]] = {c: set() for c in courses}
    for _ in DAYS:
        day: dict[str, Recipe | None] = {}
        for course in courses:
            options = [r for r in by_c.get(course, []) if r.name not in used_per_course[course]]
            if not options:
                used_per_course[course].clear()
                options = list(by_c.get(course, []))
            choice = rng.choice(options) if options else None
            day[course] = choice
            if choice:
                used_per_course[course].add(choice.name)
        grid.append(day)
    return WeekPlan(week=week_index + 1, grid=grid)


def aggregate_grocery_list(weeks: list[WeekPlan], serves: int = 2) -> dict[str, dict[str, float]]:
    """Returns ingredient -> unit -> total quantity, scaled by serves."""
    out: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    scale = serves / 2.0
    for wp in weeks:
        for day in wp.grid:
            for recipe in day.values():
                if recipe is None:
                    continue
                for name, qty, unit in recipe.ingredients:
                    out[name][unit] += qty * scale
    return {k: dict(v) for k, v in out.items()}


def prep_checklist(weeks: list[WeekPlan]) -> list[str]:
    items: list[str] = []
    for wp in weeks:
        items.append(f"Week {wp.week} Sunday: portion proteins for the week and pre wash all greens")
        items.append(f"Week {wp.week} Wednesday: midweek check, restock any perishables that ran out")
    return items


def render_plan_json(diet: str, weeks: list[WeekPlan], serves: int) -> dict:
    return {
        "diet": diet,
        "weeks": [
            {
                "week": wp.week,
                "days": [
                    {"day": DAYS[i], **{c: (r.name if r else None) for c, r in day.items()}}
                    for i, day in enumerate(wp.grid)
                ],
            }
            for wp in weeks
        ],
        "grocery_list": aggregate_grocery_list(weeks, serves),
        "prep_checklist": prep_checklist(weeks),
        "serves": serves,
    }


def build(diet: str, weeks: int = 4, serves: int = 2, seed: int = 0, out_dir: str = "output") -> dict:
    if diet not in DIETS:
        return {"status": "error", "errors": [f"unknown diet {diet!r}, supported: {sorted(DIETS)}"]}

    week_plans = [build_week(diet, i, seed) for i in range(weeks)]
    plan = render_plan_json(diet, week_plans, serves)

    os.makedirs(out_dir, exist_ok=True)
    json_path = os.path.join(out_dir, f"{diet}_{weeks}wk_meal_plan.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(plan, f, indent=2)

    listing = {
        "title": f"{_pretty(diet)} {weeks} Week Printable Meal Plan",
        "subtitle": f"Weekly grids, grocery list, prep checklist, serves {serves}",
        "description": (
            f"A {weeks} week printable meal plan for {_pretty(diet).lower()} eaters. "
            f"Each week is one page with breakfast, lunch, dinner. Grocery lists aggregate by week. "
            f"A simple Sunday and midweek prep checklist keeps the rotation realistic."
        ),
        "tags": [_pretty(diet), "meal plan", "meal prep", "printable", f"{weeks} week"],
        "trim": "8.5x11",
        "page_count": weeks * 2 + 2,
    }
    listing_path = os.path.join(out_dir, f"{diet}_listing.json")
    with open(listing_path, "w", encoding="utf-8") as f:
        json.dump(listing, f, indent=2)

    return {"status": "ready", "plan": json_path, "listing": listing_path, "weeks": weeks}


def _pretty(diet: str) -> str:
    return diet.replace("_", " ").title()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--diet", required=True, choices=sorted(DIETS))
    ap.add_argument("--weeks", type=int, default=4)
    ap.add_argument("--serves", type=int, default=2)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out-dir", default="output")
    args = ap.parse_args()
    result = build(args.diet, args.weeks, args.serves, args.seed, args.out_dir)
    print(json.dumps(result, indent=2))
    return 0 if result.get("status") == "ready" else 1


if __name__ == "__main__":
    sys.exit(main())
