import logging
import colorlog
import os


def get_logger():

    logger = logging.getLogger("SEZ")

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    # Project Root
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Logs Folder
    log_dir = os.path.join(project_root, "logs")
    os.makedirs(log_dir, exist_ok=True)

    # Log File
    log_file = os.path.join(log_dir, "sez_automation.log")

    # Console Handler (Colored)
    console_handler = colorlog.StreamHandler()

    console_formatter = colorlog.ColoredFormatter(
        "%(log_color)s%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        log_colors={
            "DEBUG": "cyan",
            "INFO": "green",
            "WARNING": "yellow",
            "ERROR": "red",
            "CRITICAL": "red,bg_white",
        },
    )

    console_handler.setFormatter(console_formatter)

    # File Handler
    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")

    file_formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(message)s", datefmt="%Y-%m-%d %H:%M:%S"
    )

    file_handler.setFormatter(file_formatter)

    # Add handlers
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    # Avoid propagating to root logger
    logger.propagate = False

    return logger
