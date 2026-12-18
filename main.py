"""One-line out-of-office auto-reply from a cat."""

ENTRY = (
    "Out of office: my human's on vacation, so I'm napping in the sink, "
    "screaming at 3 a.m., and knocking your email off the counter unanswered."
)


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
