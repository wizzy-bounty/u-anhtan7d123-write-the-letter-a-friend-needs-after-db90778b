import os

LETTER = (
    "Hey. I know that sick, quiet feeling after you hit send and watched it go "
    "to the wrong network. I did the same with rent money I could not spare, "
    "then refreshed the explorer like staring would call it back. It will not "
    "come back, and that is not the part that decides who you become here. The "
    "lesson I kept is smaller than the loss: test with an amount that cannot "
    "hurt you, every single time, even when you are sure. Especially when you "
    "are sure. You are not careless, you are new, and new people who learn this "
    "once tend to outlast the loud ones. Eat something. Sleep. Tomorrow we "
    "will set up your wallet properly, together, slowly."
)


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
