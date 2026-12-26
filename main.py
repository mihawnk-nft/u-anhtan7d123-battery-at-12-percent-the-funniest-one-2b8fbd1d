# Entry for make.fun: "Battery at 12 Percent: The Funniest One-Line
# Excuse".
#
# Pure Python standard library, deterministic: the same bytes on every
# run, no randomness, no network, no input. Writes one line (92 of the
# allowed 140 characters) to /output/entry.txt.
import os

LINE = (
    "I quit at 12%: you ignored 20%, mocked 15%, then used my "
    "flashlight to hunt for the charger."
)


def main():
    targets = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir and env_dir not in targets:
        targets.append(env_dir)
    written = False
    for out in targets:
        try:
            os.makedirs(out, exist_ok=True)
            with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
            written = True
        except OSError:
            continue
    if not written:
        # Last resort for local runs where /output is not writable.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
