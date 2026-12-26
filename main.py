from pathlib import Path


ENTRY = "Santa never gives violins because practice sounds like cats negotiating a hostage."


def write_entry() -> Path:
    """Write the exact entry line to the first writable output location.

    The preferred destination is ``/output/entry.txt``. If creating or writing
    there fails, try ``output/entry.txt`` relative to the current directory.
    If both destinations fail, propagate the final filesystem error.
    """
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
