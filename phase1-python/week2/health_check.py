import logging
import shutil
import subprocess
from pathlib import Path

LOG_FILE = Path(__file__).parent / "health_check.log"
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def ping_server(host):
    try:
        result = subprocess.run(
            ["ping", "-4", "-n", "1", "-w", "1000", host],
            capture_output=True,
            text=True,
            timeout=5,
        )
        return "TTL=" in result.stdout
    except subprocess.TimeoutExpired:
        logging.error("Ping timed out for %s", host)
        return False


def check_disk(path="C:\\", threshold=20):
    try:
        total, used, free = shutil.disk_usage(path)
    except FileNotFoundError:
        logging.error("Path not found: %s", path)
        return None
    free_percent = free / total * 100
    if free_percent < threshold:
        logging.warning("Low disk space on %s: %.1f%% free", path, free_percent)
    else:
        logging.info("Disk OK on %s: %.1f%% free", path, free_percent)
    return free_percent


def main():
    logging.info("Health check started")
    servers = ["8.8.8.8", "1.1.1.1", "google.com", "10.255.255.1"]
    up_count = 0

    for server in servers:
        if ping_server(server):
            print(f"{server} is UP")
            logging.info("%s is UP", server)
            up_count += 1
        else:
            print(f"{server} is DOWN")
            logging.warning("%s is DOWN", server)

    free = check_disk()
    if free is not None:
        print(f"Local disk free: {free:.1f}%")

    print(f"{up_count} of {len(servers)} servers are UP")
    logging.info("Health check finished: %d of %d up", up_count, len(servers))


if __name__ == "__main__":
    main()