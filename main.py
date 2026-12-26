import os

ENTRY = 'Butter both outer sides of sourdough, layer sharp cheddar and mozzarella inside, cook low in a dry pan 3 minutes per side pressing gently until deeply golden and the cheese pulls in long strings.'


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
