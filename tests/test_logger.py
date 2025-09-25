"""
Test script for logging functionality.
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from scraper.logger import setup_logger, get_logger


def test_logging():
    """Test logging functionality."""
    print("Testing logging configuration...")

    # Test default logger
    logger = setup_logger("test_logger")

    # Test different log levels
    logger.debug("This is a debug message")
    logger.info("This is an info message")
    logger.warning("This is a warning message")
    logger.error("This is an error message")

    # Test getting existing logger
    same_logger = get_logger("test_logger")
    same_logger.info("Retrieved existing logger successfully")

    # Check if log file was created
    log_file = Path("logs") / "test_logger.log"
    if log_file.exists():
        print(f"[OK] Log file created: {log_file}")
        with open(log_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
            print(f"[OK] Log file contains {len(lines)} lines")
    else:
        print("[ERROR] Log file not created")

    print("Logging test completed!")


if __name__ == "__main__":
    test_logging()
