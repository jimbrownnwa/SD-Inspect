#!/usr/bin/env python3
"""
Development script to clear test data and reset the environment.
This script helps clean up test files, logs, and temporary data.
"""

import sys
import shutil
from pathlib import Path

# Add src to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / "src"))

from scraper.logger import setup_logger


def clear_directory(directory: Path, description: str, logger) -> int:
    """
    Clear all files in a directory.

    Args:
        directory: Path to directory to clear
        description: Human-readable description of the directory
        logger: Logger instance

    Returns:
        Number of files removed
    """
    if not directory.exists():
        logger.info(f"{description} directory does not exist: {directory}")
        return 0

    files_removed = 0
    for file_path in directory.glob("*"):
        if file_path.is_file():
            try:
                file_path.unlink()
                files_removed += 1
                logger.debug(f"Removed file: {file_path}")
            except Exception as e:
                logger.error(f"Failed to remove {file_path}: {e}")
        elif file_path.is_dir():
            try:
                shutil.rmtree(file_path)
                files_removed += 1
                logger.debug(f"Removed directory: {file_path}")
            except Exception as e:
                logger.error(f"Failed to remove directory {file_path}: {e}")

    logger.info(f"Cleared {files_removed} items from {description}")
    return files_removed


def main():
    """Main function to clear test data."""
    logger = setup_logger("clear_data")

    logger.info("=" * 50)
    logger.info("SD Inspect - Clear Test Data")
    logger.info("=" * 50)

    project_root = Path(__file__).parent.parent
    total_removed = 0

    # Clear data directory (scraped data)
    data_dir = project_root / "data"
    total_removed += clear_directory(data_dir, "Data", logger)

    # Clear logs directory (but keep the current session log)
    logs_dir = project_root / "logs"
    if logs_dir.exists():
        current_log = "clear_data.log"
        for file_path in logs_dir.glob("*.log"):
            if file_path.name != current_log:
                try:
                    file_path.unlink()
                    total_removed += 1
                    logger.debug(f"Removed log file: {file_path}")
                except Exception as e:
                    logger.error(f"Failed to remove log file {file_path}: {e}")
        logger.info(f"Cleared old log files (kept {current_log})")

    # Clear any temporary files
    temp_patterns = ["*.tmp", "*.temp", "*.cache", "*.pid"]
    for pattern in temp_patterns:
        for file_path in project_root.glob(f"**/{pattern}"):
            if file_path.is_file():
                try:
                    file_path.unlink()
                    total_removed += 1
                    logger.debug(f"Removed temporary file: {file_path}")
                except Exception as e:
                    logger.error(f"Failed to remove temporary file {file_path}: {e}")

    # Clear pytest cache
    pytest_cache = project_root / ".pytest_cache"
    if pytest_cache.exists():
        try:
            shutil.rmtree(pytest_cache)
            total_removed += 1
            logger.info("Removed pytest cache directory")
        except Exception as e:
            logger.error(f"Failed to remove pytest cache: {e}")

    logger.info("=" * 50)
    logger.info(f"Cleanup completed! Removed {total_removed} items total")
    logger.info("=" * 50)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nCleanup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"Cleanup failed with error: {e}")
        sys.exit(1)
