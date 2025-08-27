import logging
from datetime import datetime

from dotenv import load_dotenv


# Load environment.
load_dotenv()

# Configure logging.
logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s: %(message)s",
)
log = logging.getLogger(__name__)


def main() -> None:
    log.info("Hello, World!")
    log.info(f"The system time is {datetime.now()}")


if __name__ == "__main__":
    main()
