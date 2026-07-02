"""
=========================================================
Project : SupplyChainDB-Pro
Module  : logger.py
Purpose : Central logging utility
=========================================================
"""

import logging
import sys


def get_logger(name: str = "SupplyChainDW"):
    """
    Returns a configured logger instance.
    """

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    return logger