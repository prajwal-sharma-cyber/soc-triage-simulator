import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from engine import grade as score_answers
DATA = os.path.join(os.path.dirname(__file__), "..", "data", "scenarios.json")
HTML = os.path.join(os.path.dirname(__file__), "..", "index.html")

def load():
    return json.load(open(DATA))

def test_ten_scenarios_max_98():
    s = load()
    assert len(s) == 10
    assert sum(max(o["points"] for o in x["options"]) for x in s) == 98

def test_new_scenarios_present():
    ids = {x["id"] for x in load()}
    assert {"credential-dumping", "mfa-downgrade"} <= ids

def test_perfect_run_scores_full():
    s = load()
    best = [max(range(len(x["options"])), key=lambda i: x["options"][i]["points"]) for x in s]
    r = score_answers(s, best)
    assert r["score"] == 98 and r["max"] == 98

def test_web_version_has_new_scenarios():
    html = open(HTML).read()
    assert "LSASS dump" in html and "MFA downgrade to SMS" in html
