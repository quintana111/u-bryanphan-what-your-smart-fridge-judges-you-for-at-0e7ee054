import os

SENTENCE = "Family, this is my fourth 2 AM wake-up call, and the shelf you're staring at has officially filed for some privacy."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
# Write exactly the sentence, nothing else: no trailing newline.
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(SENTENCE)
