def get_input(path: str) -> list[str]:
    with open(path, "r") as f:
        lines = [line.rstrip("\n") for line in f]

    return lines
