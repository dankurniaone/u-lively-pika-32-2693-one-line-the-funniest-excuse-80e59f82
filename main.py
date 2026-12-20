"""Write the sick-day excuse entry for the make.fun one-liner bounty."""

import os

EXCUSE = (
    "Calling in sick: I coughed into a voice note in the team chat "
    "and my boss approved my sick day before I could finish typing 'sorry.'"
)


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", os.path.join(os.getcwd(), "output")])

    written = 0
    for target in targets:
        try:
            write_entry(target)
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
