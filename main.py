import os

LINE = (
    "Can't come in: at 7:04 my 4-year-old changed the door code to "
    "her own birthday, forgot it, and is charging me $1 per guess "
    "through the mail slot."
)


def write_to(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join(".", "output", "entry.txt"))

    for target in targets:
        try:
            write_to(target)
        except Exception:
            pass


if __name__ == "__main__":
    main()
