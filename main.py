# Bitcoin Price Tomorrow (make.fun)
# Gate: /output/entry.txt is UTF-8 text of at most 280 characters.
# The call is the program's whole text; main.py writes it.

import os

ENTRY = '$44,600 - the $40,787 capitulation wick was bought back the same day, liquidations have halved from $2B to $1B, funding is neutral and Fear & Greed sits at 8: forced selling is thinning, so the week closes back above $44,000.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
