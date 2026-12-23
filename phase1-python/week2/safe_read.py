from pathlib import Path


def read_servers(filename):
    try:
        with open(filename) as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return []
    except PermissionError:
        print(f"No permission to read: {filename}")
        return []


good = Path(__file__).parent.parent / "week1" / "servers.txt"
print(read_servers(good))
print(read_servers("does_not_exist.txt"))