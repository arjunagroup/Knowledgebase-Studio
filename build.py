"""
KnowledgeBase Studio

Build Engine

Version : 0.1.0 Alpha
"""

from datetime import datetime

from engine.config import ConfigLoader
from engine.logger import get_logger

VERSION = "0.1.0 Alpha"

logger = get_logger("builder")


def banner():

    print("=" * 60)
    print("KnowledgeBase Studio")
    print("=" * 60)
    print("Version :", VERSION)
    print("Time    :", datetime.now())
    print("=" * 60)


def main():

    banner()

    logger.info("Build started.")

    config = ConfigLoader("projects/ipwarmup").load()

    logger.info("Configuration loaded.")

    print()
    print("Project")
    print("-" * 30)
    print("Name :", config["site"]["name"])
    print("Theme:", config["site"]["theme"])
    print("URL  :", config["site"]["url"])
    print()

    logger.info("Build completed successfully.")


if __name__ == "__main__":
    main()