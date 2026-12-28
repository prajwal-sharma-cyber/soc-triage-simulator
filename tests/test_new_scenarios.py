import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from engine import load,grade

def test_six_scenarios_with_unique_ids():
    s=load(); assert len(s)==6
    assert len({x["id"] for x in s})==6

def test_new_scenarios_present_and_well_formed():
    s={x["id"]:x for x in load()}
    for sid in ("mailbox-forwarding-rule","ransomware-note"):
        opts=s[sid]["options"]
        assert len(opts)==3 and max(o["points"] for o in opts)==10
        assert all(o["action"] and o["why"] for o in opts)

def test_max_score_is_fifty_eight():
    s=load(); best=[max(range(len(x["options"])),key=lambda i:x["options"][i]["points"]) for x in s]
    g=grade(s,best); assert g["max"]==58 and g["score"]==58 and g["pct"]==100
