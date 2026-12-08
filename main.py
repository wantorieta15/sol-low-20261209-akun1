import os

ENTRY = (
    "SOL's lowest price in the next 24 hours will be $56.80: "
    "it broke below $60 with strong downward momentum, already "
    "tested its $58.70 low, and the next support is $57."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
path = os.path.join(out_dir, "entry.txt")
os.makedirs(out_dir, exist_ok=True)
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
os.chmod(path, 0o644)
