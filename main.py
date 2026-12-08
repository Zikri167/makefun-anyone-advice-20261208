import os

# I weighed the corner-clearing idea against a promise-keeping one.
# The promise line won: it gives a task for today, a time to finish
# it by, and a reason tied to starting over -- trust coming back
# one kept word at a time. It is also easy to repeat to yourself.
ENTRY = "Pick one tiny promise you can keep today, keep it before noon, and let trust rebuild."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
