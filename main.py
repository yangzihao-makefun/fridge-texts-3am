import os

# The Fridge Texts at 3AM entry.
# Dry, slightly needy, observant after midnight: the
# fridge and the leftover noodles have held a meeting
# about the owner, and the verdict is relationship
# advice nobody asked an appliance for.
# Revision: the noodles get a vote, not just a cameo,
# which makes the ultimatum feel like a household.
LINE = (
    "It is 3am. The leftover noodles and I have talked, "
    "and we both think you should commit or let us go."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
