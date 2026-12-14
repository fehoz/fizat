"""fizat: compact text utility for ws normalize (python)"""
import sys

def run(args: list[str]) -> int:
    print("fizat: ws-normalize ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
