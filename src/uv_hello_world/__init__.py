import logging
from datetime import datetime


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