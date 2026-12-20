from pathlib import Path

file_path = Path(__file__).parent / "servers.txt"

with open(file_path) as f:
    for line in f:
        name = line.strip()
        if name:
            print(name.upper())