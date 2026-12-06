import os

TEXT = "Thank you for your patience. You are 10,001st in line, directly behind yourself. The line does not move."


def emit(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


def main():
    line = TEXT.replace("\r", " ").replace("\n", " ").strip()
    if not line:
        line = TEXT
    targets = ["/output/entry.txt", "output/entry.txt", "entry.txt"]
    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
            return
        except Exception:
            continue


if __name__ == "__main__":
    main()
