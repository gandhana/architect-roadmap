import logging
from pathlib import Path

log_file = Path(__file__).parent / "basics.log"

logging.basicConfig(
    filename=log_file,
    level=logging.WARNING,
    format="%(asctime)s %(levelname)s %(message)s",
)

logging.debug("This will NOT appear, because the level is INFO")
logging.info("Script started")
logging.warning("Disk space is getting low")
logging.error("Could not reach server db01")
logging.info("Script finished")

print(f"Log written to {log_file}")