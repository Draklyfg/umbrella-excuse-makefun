import os

ENTRY = "I didn't abandon you in the rain; I saw your 'waterproof' jacket, assumed this was a trust exercise, and chose the bus stop."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
