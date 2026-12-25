import logging
from pathlib import Path

logging.basicConfig(
    filename=Path(__file__).parent / "safe_read.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def read_servers(filename):
    try:
        with open(filename) as f:
            servers = [line.strip() for line in f if line.strip()]
        logging.info("Loaded %d servers from %s", len(servers), filename)
        return servers
    except FileNotFoundError:
        logging.error("File not found: %s", filename)
        return []
    except PermissionError:
        logging.error("No permission to read: %s", filename)
        return []


good = Path(__file__).parent.parent / "week1" / "servers.txt"
read_servers(good)
read_servers("does_not_exist.txt")
print("Done. Check safe_read.log")