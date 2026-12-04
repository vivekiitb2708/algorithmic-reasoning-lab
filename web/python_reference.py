"""Cross-language reference fixture runner for browser trace tests."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from algorithms import core

def evaluate(case):
    name, p = case["id"], case["input"]
    try:
        if name == "grid_distance":
            result = core.grid_distance(p["grid"], tuple(p["start"]), tuple(p["end"]))
        else:
            result = getattr(core, name)(**p)
        return {"result": result}
    except ValueError:
        return {"error": True}

if __name__ == "__main__":
    print(json.dumps([evaluate(c) for c in json.load(sys.stdin)]))
