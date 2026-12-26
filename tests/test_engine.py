import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from engine import load,grade
def test_scenarios_load(): assert len(load())>=4
def test_perfect_score():
    s=load(); best=[max(range(len(x["options"])),key=lambda i:x["options"][i]["points"]) for x in s]
    assert grade(s,best)["pct"]==100
def test_worst_below_half():
    s=load(); worst=[min(range(len(x["options"])),key=lambda i:x["options"][i]["points"]) for x in s]
    assert grade(s,worst)["pct"]<50
