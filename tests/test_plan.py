from scripts.diets import DIETS, by_course
from scripts.build_plan import (
    DAYS,
    aggregate_grocery_list,
    build_week,
    prep_checklist,
    render_plan_json,
)


def test_each_diet_has_at_least_three_courses():
    for name in DIETS:
        bc = by_course(name)
        assert "breakfast" in bc and len(bc["breakfast"]) >= 3
        assert "lunch" in bc and len(bc["lunch"]) >= 3
        assert "dinner" in bc and len(bc["dinner"]) >= 3


def test_build_week_has_seven_days():
    wp = build_week("vegetarian", 0, seed=1)
    assert len(wp.grid) == len(DAYS)


def test_build_week_no_repeats_within_a_course():
    wp = build_week("high_protein", 0, seed=2)
    for course in ("breakfast", "lunch", "dinner"):
        names = [day[course].name for day in wp.grid if day[course] is not None]
        assert len(names) == len(set(names)) or len(names) > len(by_course("high_protein").get(course, []))


def test_grocery_aggregation_sums_units():
    wp = build_week("vegetarian", 0, seed=3)
    g = aggregate_grocery_list([wp], serves=2)
    assert g
    for ingredient, units in g.items():
        for unit, qty in units.items():
            assert qty > 0


def test_grocery_aggregation_scales_with_serves():
    wp = build_week("vegetarian", 0, seed=3)
    g_small = aggregate_grocery_list([wp], serves=1)
    g_big = aggregate_grocery_list([wp], serves=4)
    pick = next(iter(g_small))
    unit = next(iter(g_small[pick]))
    assert g_big[pick][unit] > g_small[pick][unit]


def test_prep_checklist_two_items_per_week():
    plans = [build_week("low_carb", i, seed=4) for i in range(3)]
    items = prep_checklist(plans)
    assert len(items) == 6


def test_render_plan_json_structure():
    plans = [build_week("mediterranean", 0, seed=5)]
    out = render_plan_json("mediterranean", plans, serves=2)
    assert out["diet"] == "mediterranean"
    assert len(out["weeks"]) == 1
    assert len(out["weeks"][0]["days"]) == 7
    assert "grocery_list" in out
    assert "prep_checklist" in out
