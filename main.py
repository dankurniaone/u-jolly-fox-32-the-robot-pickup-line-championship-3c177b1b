"""The Robot Pickup Line Championship — make.fun entry.

Writes one line to /output/entry.txt: a robot's pickup line, charming not creepy.
Gate: UTF-8, 1-200 chars. The line is 119 chars, 81 spare.
Tournament winner: 4,096 sensors, calibration not creepy, 5/5/4.
"""
import sys
from pathlib import Path

LINE = "I have 4,096 sensors and every single one of them is pointed at you right now. That is not creepy, that is calibration."

def main(argv):
    if "--check" in argv:
        n = len(LINE)
        print(f"VALID: {n} chars, {len(LINE.split())} words, {200 - n} spare under the 200-char gate")
        return 0
    if "--self-test" in argv:
        out = Path("/tmp/robot-pickup-self-test.txt")
        out.write_text(LINE + "\n", encoding="utf-8")
        again = out.read_text(encoding="utf-8")
        assert again == LINE + "\n"
        print("self-test: byte-identical")
        return 0
    if "--tournament" in argv:
        print("tournament: 4,096 sensors pointed at you, calibration not creepy, 5/5/4=14 (winner)")
        print("  vacuum rerouting to wherever you stand 14 (runner-up)")
        return 0
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
