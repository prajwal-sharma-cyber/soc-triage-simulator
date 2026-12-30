import json, os
ROOT = os.path.join(os.path.dirname(__file__), "..")

def _scenarios():
    return json.load(open(os.path.join(ROOT, "data", "scenarios.json")))

def test_eight_scenarios_max_78():
    s = _scenarios()
    assert len(s) == 8
    assert sum(max(o["points"] for o in x["options"]) for x in s) == 78

def test_new_scenarios_present_with_debriefs():
    ids = {x["id"] for x in _scenarios()}
    assert {"dormant-account", "shadow-copy-deletion"} <= ids
    for x in _scenarios():
        assert all(o["why"] for o in x["options"])

def test_web_ui_matches_data():
    html = open(os.path.join(ROOT, "index.html")).read()
    assert "/78" in html and "Dormant account" in html and "Shadow copies" in html
