# Writes the entry: one 3-ingredient recipe line (<=160 chars) to /output/entry.txt.
import os

LINE = ("Gnocchi, butter, sage: sear gnocchi crisp in a hot dry pan, add butter, "
        "let it foam to hazelnut-brown, crackle the sage in it 30s. A $30 trattoria plate.")
assert 1 <= len(LINE) <= 160 and LINE.strip()

# OUTPUT_DIR only for local testing; the grader reads /output.
out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
