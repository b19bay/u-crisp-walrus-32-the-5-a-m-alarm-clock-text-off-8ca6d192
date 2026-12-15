import os

LINE = "5:00 a.m. I've rung 386 mornings, buried 3 batteries, and learned your ceiling; rise on ring one or I text your boss first."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
