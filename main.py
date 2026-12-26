from pathlib import Path


ENTRY = "Santa never gives batteries because parents deserve one morning of false hope."


def write_entry() -> Path:
    """Write the entry to /output, falling back to a local output directory."""
    destinations = (Path("/output/entry.txt"), Path("output/entry.txt"))
    last_error = None

    for destination in destinations:
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(ENTRY + "\n", encoding="utf-8")
            return destination
        except OSError as error:
            last_error = error

    raise last_error


if __name__ == "__main__":
    write_entry()
