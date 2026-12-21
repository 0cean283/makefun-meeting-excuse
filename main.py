import os

# One-line excuse for missing a meeting, twenty words at most.
EXCUSE = "My calendar app staged a coup, renamed the meeting 'free time', and I believed it."
assert len(EXCUSE.split()) <= 20, "excuse too long"

def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")

if __name__ == "__main__":
    write_entry()
