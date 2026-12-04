import json
import time


def read_lines(path):
    """List of stripped, non-blank lines. A missing file raises FileNotFoundError (don't catch it)"""
    lines = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f.readlines():
            if line.strip():
                lines.append(line.strip())
    return lines


def save_json(path, data):
    """Write data as indented JSON, UTF-8"""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def load_json(path, default=None):
    """Parse JSON, or default if the file doesn't exist."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default


class Timer:
    """Context manager, After the block, .elapsed holds the seconds spent, even if the block raised."""

    def __enter__(self):
        self.start = time.perf_counter()
        print(self.start)
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = time.perf_counter() - self.start
        print(self.elapsed)
        return None


if __name__ == "__main__":
    # TODO : elapsed is about 0.02 after a sleep(0.02)
    obj = Timer()
    with obj as name:
        print(name)
