# Save the burnt rice: exactly three steps, <=280 chars total.
# Real rescue order: never stir, lift the pale layer off, damp
# cloth pulls the smoke, serve before the smell settles back.
import os

TEXT = ("1. Don't stir: lift the pale top rice into a clean bowl, "
        "leaving the scorched layer behind.\n"
        "2. Cover with a damp cloth 5 minutes; trapped steam "
        "pulls the smoke off the grains.\n"
        "3. Fluff with a fork, pinch of salt, serve now before "
        "the smell settles back.\n")

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert TEXT.count("\n") == 3
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
