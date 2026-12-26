def get_input(path: str) -> list[int]:
    with open(path, "r") as f:
        lines = [int(line.rstrip("\n")) for line in f]

    return lines
