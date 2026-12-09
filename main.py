import os

# One sentence, 155 chars: direction up toward $1,550, catalyst today's
# Fed rate decision, exact invalidation on a close below $1,400.
# ETH was ~$1,429 on 9 Dec 2026 after bouncing 20% off the $1,243 low.
ENTRY = "ETH pushes toward $1,550 tomorrow as today's Fed rate decision revives risk appetite after its 20% bounce off $1,243; the call dies if ETH closes below $1,400."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
