"""Write the one-line entry to entry.txt in OUTPUT_DIR (default /output)."""

import os

ENTRY_LINE = "My brain filed your birthday under 'future stuff' and the folder has been password protected since 2019."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_LINE + "\n")

if __name__ == "__main__":
    main()
