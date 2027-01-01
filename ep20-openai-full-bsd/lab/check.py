"""Shared by the three programs: stop on a wrong number, and compare a result with the saved one."""
import json
import math
import re
import sys
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
DECIMAL = re.compile(r"-?\d+\.\d+")


def need(ok, why):
    """An assert that python -O cannot switch off."""
    if not ok:
        raise ValueError(why)


def differences(saved, new, at):
    """Every place where two results differ. The last printed digit may be one off, because another machine can round it the other way."""
    if isinstance(saved, dict) and isinstance(new, dict) and saved.keys() == new.keys():
        return [d for k in saved for d in differences(saved[k], new[k], f"{at} {k}")]
    if isinstance(saved, list) and isinstance(new, list) and len(saved) == len(new):
        return [d for i, (a, b) in enumerate(zip(saved, new)) for d in differences(a, b, f"{at}[{i}]")]
    if isinstance(saved, float) and isinstance(new, float):
        ok = math.isclose(saved, new, rel_tol=1e-12, abs_tol=1.1e-9)                       # the curves are saved to nine decimals
    elif isinstance(saved, str) and isinstance(new, str) and DECIMAL.fullmatch(saved) and DECIMAL.fullmatch(new):
        ok = abs(Decimal(saved) - Decimal(new)) <= Decimal(1).scaleb(Decimal(saved).as_tuple().exponent)
    else:
        ok = type(saved) is type(new) and saved == new
    return [] if ok else [f"{at} is {new}, saved is {saved}"]


def settle(name, out, **layout):
    """Compare a result with the saved file, which holds the numbers in the pictures. With --write, save it instead."""
    file, text = HERE / name, json.dumps(out, **layout) + "\n"
    if "--write" in sys.argv[1:]:
        file.write_text(text)
        print(f"{name}: saved")
        return
    wrong = differences(json.loads(file.read_text()), json.loads(text), name)
    need(not wrong, "; ".join(wrong[:3]) + (f" and {len(wrong) - 3} more" if len(wrong) > 3 else ""))
    print(f"{name}: every number matches")
