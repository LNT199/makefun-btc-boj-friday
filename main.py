import os
from pathlib import Path

ENTRY = "BTC closes Friday Dec 18 at $45,850: the Bank of Japan hikes to 1.50% that morning, the yen jumps, and yen carry trades dump Bitcoin into thin liquidity."


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if target.endswith(".txt"):
        return Path(target)
    return Path(target) / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
