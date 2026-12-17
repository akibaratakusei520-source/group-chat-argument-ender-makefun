"""One reply that ends any group-chat argument; writes /output/entry.txt."""

import os

LINE = (
    "Official ruling: whoever replies next volunteers to host, "
    "cook, and pay for everyone. Motion carries in silence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
