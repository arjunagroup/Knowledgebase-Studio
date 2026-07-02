"""
KnowledgeBase Studio

Configuration Engine

Version : 0.1.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from typing import Any

import yaml

from engine.project import Project


class ConfigLoader:
    """
    Loads and validates a project's configuration.
    """

    def __init__(self, project: Project):

        self.project = project

    def load(self) -> dict[str, Any]:

        config_file = self.project.site_config

        if not config_file.exists():
            raise FileNotFoundError(
                f"Configuration file not found:\n{config_file}"
            )

        with open(config_file, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)