"""Offline checks for Exiled Noble. Run with python tests/test_corsair.py."""
import ast
from pathlib import Path
import re
from xml.etree import ElementTree as ET

mod = Path(__file__).resolve().parents[1] / "renab_exiled_noble"
for path in mod.rglob("*.xml"):
    ET.parse(path)

patch = ET.parse(mod / "md/notifications.xml")
intro = patch.find("add")
def exact(key):
    return intro.find(f"set_value[@name='${key}']").get("exact")

# Evaluate only the boolean subset used to select the trait.
def check(expr, values):
    keys = sorted(values, key=len, reverse=True)
    expr = re.sub("|".join(map(re.escape, keys)), lambda m: repr(values[m[0]]), expr)
    tree = ast.parse(expr, mode="eval")
    allowed = (ast.Expression, ast.Compare, ast.BoolOp, ast.UnaryOp, ast.Constant,
               ast.And, ast.Or, ast.Not, ast.Eq, ast.NotEq)
    assert all(isinstance(n, allowed) for n in ast.walk(tree)), expr
    return eval(compile(tree, "<trait>", "eval"), {"__builtins__": {}})

fleet = intro.find("do_if")
def qualifies(**overrides):
    v = {"player.module":"renab_exiled_noble", "$attacker":"KMA-940",
         "player.controlled":"other", "player.occupiedship":"other",
         "$attacker.isclass.ship":True, "$attacker.isclass.spacesuit":False,
         "$target.isplayerowned":False, "$testcheat?":False,
         "$attacker.isplayerowned":True, "$attacker.isunit":False,
         "$attacker.islasertower":False, "@$attacker.commander.isclass.ship":True,
         "$attacker.commander.isplayerowned":True, "@$attacker.defaultorder.id":"Escort",
         "@$renabWing.isoperational":False, "$renabWing.isplayerowned":True,
         "$renabWing.isclass.ship":True, "$renabWing.isunit":False,
         "$renabWing.islasertower":False, **overrides}
    v["$renabEligible"] = check(exact("renabEligible"),v)
    v["$renabHelm"] = check(exact("renabHelm"),v)
    v["$renabFleet"] = False
    if check(fleet.get("value"), v):
        v["$renabFleet"] = check(fleet.find("set_value").get("exact"),v)
        if check(fleet.find("do_if").get("value"),v):
            v["$renabFleet"] = check(fleet.find(".//do_for_each/do_if").get("value"),v)
    return check(exact("renabCorsair"),v)

assert qualifies()
for key, val in [("player.module","other"), ("$attacker.isplayerowned",False),
                 ("$attacker.commander.isplayerowned",False), ("$target.isplayerowned",True),
                 ("$attacker.isclass.spacesuit",True), ("$attacker.isunit",True),
                 ("$attacker.islasertower",True), ("$testcheat?",True)]:
    assert not qualifies(**{key:val}), key
solo = {"@$attacker.commander.isclass.ship":False}
assert not qualifies(**solo)
assert qualifies(**solo, **{"@$attacker.defaultorder.id":"KaelithPrivateer"})
assert qualifies(**solo, **{"@$renabWing.isoperational":True})
assert not qualifies(**solo, **{"@$renabWing.isoperational":True,"$renabWing.isunit":True})
assert qualifies(**solo, **{"player.controlled":"KMA-940","player.occupiedship":"KMA-940"})
boost, = patch.findall(".//set_value[@name='$ejectchance']")
match = re.fullmatch(r"\[\$ejectchance \* (\d+), (\d+)\]\.min", boost.get("exact"))
assert match
multiplier, cap = map(int, match.groups())
for base, expected in [(1, 4), (2.5, 10), (12.5, 50), (20, 50)]:
    assert min(base * multiplier, cap) == expected
after = patch.find("add[@pos='after']/do_if")
assert after.get("value") == "$renabCorsair and event.name != 'event_cue_signalled'"
assert after.find("do_if[@value='not $eject?']/set_value").get("exact") == "[$renabPressure + 1, 12].min"
assert after.find("set_value[@name='$target.pilot.$renabCorsairUntil']").get("exact") == "player.age + 60s"
assert not patch.findall(".//set_value[@name='$target.pilot.$nextcapturechance']")
print("PASS: start isolation, helm, commanders, escorts, exclusions and pressure rules")
