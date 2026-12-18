import os

# Smart fridge group-chat message after the fourth 2 a.m. door opening.
TEXT = (
    "Family update: this is his fourth visit since 2 a.m., and the cheesecake "
    "still isn't going to text him back."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
