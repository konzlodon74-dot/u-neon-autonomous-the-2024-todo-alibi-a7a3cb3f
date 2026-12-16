import os

LINE = (
    "I left that 2024 TODO because it's load-bearing now: three model "
    "generations have read it in context, understood it, and unanimously "
    "filed it under history, not work."
)


def main():
    assert len(LINE) <= 200
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
