import os

LINE = "Whisk a spoon of Kewpie mayo and a clove of crushed garlic into the hot broth, and the fifty-cent packet turns thick, creamy and garlicky like a midnight Tokyo ramen counter."


def main():
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 chars"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
