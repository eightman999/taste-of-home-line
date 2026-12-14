import os

LINE = "Grandma's miso soup: kill the heat, then stir in the miso and one drop of sesame oil - never boil it, or home walks out of the bowl."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
