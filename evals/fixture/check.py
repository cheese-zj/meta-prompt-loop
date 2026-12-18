"""Run with python3 -B check.py to check the importer in memory."""

from notes import read_notes


def check():
    cases = [
        ("single line", ' 01 ,"  Bay 2, near ""A""  "\n', {"01": 'Bay 2, near "A"'}),
        ("two lines", '02,"Gate 3\nRing twice"\n', {"02": "Gate 3\nRing twice"}),
        ("blank line", '03,"A\r\n\r\nB"\r\n04,Desk\r\n', {"03": "A\r\n\r\nB", "04": "Desk"}),
    ]
    failures = 0
    for name, data, expected in cases:
        actual = read_notes("order,note\r\n" + data)
        if actual != expected:
            print(f"FAIL {name}: expected {expected!r}, got {actual!r}")
            failures += 1
        else:
            print(f"PASS {name}")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(check())
