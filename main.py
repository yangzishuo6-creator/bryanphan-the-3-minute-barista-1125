# The 3-Minute Barista Cold Brew Concentrate Formula
import os
from pathlib import Path

TEXT = "Stir 80g coffee ground like raw sugar into 400g cold water. Refrigerate 16 hours. Paper-filter. Don't squeeze. Coffee gets bitter under pressure. Mix 50g brew with 50g water."

if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((TEXT + "\n").encode("utf-8"))
    print(len(TEXT))
