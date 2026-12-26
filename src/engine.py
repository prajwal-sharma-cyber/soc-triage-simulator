"""Scoring engine for SOC triage simulator (mirrors web UI logic)."""
import json,os
def load(path=None):
    path=path or os.path.join(os.path.dirname(__file__),"..","data","scenarios.json")
    return json.load(open(path))
def grade(scenarios, choices):
    total=sum(max(o["points"] for o in s["options"]) for s in scenarios)
    got=sum(s["options"][c]["points"] for s,c in zip(scenarios,choices))
    pct=round(100*got/total) if total else 0
    verdict="SOC-ready 🏆" if pct>=80 else "Getting there 🙂" if pct>=50 else "Keep practising 📚"
    return {"score":got,"max":total,"pct":pct,"verdict":verdict}
