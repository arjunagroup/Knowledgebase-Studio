"""
KnowledgeBase Studio

Build Engine

Version : 0.1.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from datetime import datetime

from engine.config import ConfigLoader
from engine.logger import get_logger
from engine.project import Project

VERSION = "0.1.0 Alpha"

logger = get_logger("builder")


def banner() -> None:
    """
    Displays the application banner.
    """

    print("=" * 60)
    print("KnowledgeBase Studio")
    print("Enterprise Static Knowledge Base Generator")
    print("=" * 60)
    print(f"Version : {VERSION}")
    print(f"Time    : {datetime.now():%Y-%m-%d %H:%M:%S}")
    print("=" * 60)


def main() -> None:

    banner()

    logger.info("Build started.")

    project = Project("ipwarmup")

    config = ConfigLoader(project).load()

    logger.info("Configuration loaded successfully.")

    print()
    print("Project Information")
    print("-" * 60)
    print(f"Project Name : {config['site']['name']}")
    print(f"Theme        : {config['site']['theme']}")
    print(f"Website      : {config['site']['url']}")
    print(f"Language     : {config['site']['language']}")
    print("-" * 60)

    logger.info("Build completed successfully.")


if __name__ == "__main__":
    main()