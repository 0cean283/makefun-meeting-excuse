import os

# Funniest excuse for missing a meeting: one sentence, at most 20 words.
LINE = "Sorry, my calendar reminded me so aggressively I assumed it was a scam and blocked it."
assert len(LINE.split()) <= 20, len(LINE.split())

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
