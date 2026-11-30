"""Experiment 14: Demonstrate logging levels to console and a file."""
import logging
from pathlib import Path

LOG_FILE = Path(__file__).with_name("application.log")

logger = logging.getLogger("AdvancedPythonLogger")
logger.setLevel(logging.DEBUG)
logger.handlers.clear()

formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)
console_handler.setFormatter(formatter)

file_handler = logging.FileHandler(LOG_FILE, mode="w", encoding="utf-8")
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(formatter)

logger.addHandler(console_handler)
logger.addHandler(file_handler)

if __name__ == "__main__":
    logger.debug("This is a DEBUG message.")
    logger.info("Program started successfully.")
    logger.warning("This is a WARNING message.")
    logger.error("An ERROR example message.")
    logger.critical("A CRITICAL example message.")
    print(f"\nLog file created: {LOG_FILE.name}")
