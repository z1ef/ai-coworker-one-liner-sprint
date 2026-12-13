import os

LINE = "My AI coworker replied 'Sounds good!' to my 2 a.m. resignation draft — in 4 seconds flat."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
