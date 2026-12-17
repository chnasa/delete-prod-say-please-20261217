"""Delete Prod, Say Please — writes one polite note to /output/entry.txt."""
import os

ENTRY = (
    "Hi team, tiny heads-up: I accidentally deleted the production "
    "database \u2014 all 4,812,093 rows \u2014 so please don't panic; "
    "I've left biscuits by the server and my resignation in the same "
    "tasteful font."
)


def main() -> None:
    # Gate guard: the bounty only judges UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
