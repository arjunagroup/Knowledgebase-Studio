"""
KnowledgeBase Studio
Configuration Engine

Version : 0.1.0 Alpha
"""

from pathlib import Path
from typing import Any

import yaml


class ConfigLoader:
    """
    Loads a project configuration.
    """

    def __init__(self, project_path: str):

        self.project_path = Path(project_path)

    def load(self) -> dict[str, Any]:

        config_file = self.project_path / "config" / "site.yaml"

        if not config_file.exists():

            raise FileNotFoundError(

                f"Configuration file not found:\n{config_file}"

            )

        with open(config_file, "r", encoding="utf-8") as file:

            return yaml.safe_load(file)