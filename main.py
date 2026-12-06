# Bitcoin Price Tomorrow (make.fun)
# Gate: /output/entry.txt is UTF-8 text of at most 280 characters.
# The call is the program's whole text; main.py writes it.

import os

ENTRY = '$44,600 - the $40,787 capitulation wick was bought back the same day, liquidations have halved from $2B to $1B, funding is neutral and Fear & Greed sits at 8: forced selling is thinning, so the week closes back above $44,000.'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
