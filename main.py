# Name a Tiny Holiday for Today
# A holiday for the drafts folder: one honest sentence, hero status.
# The celebration is deliberately finishable in under a minute.
import os

ENTRY = "National Unfinished Draft Day: open the note you abandoned in March, add one honest sentence, then close it like a hero."

def main():
    # One line out, exactly as judged; no trailing explanation.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
