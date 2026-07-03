"""
KnowledgeBase Studio

Build Entry Point

Version : 0.4.0 Alpha
Author  : ArjunaGroup
License : MIT
"""

from __future__ import annotations

import sys

from engine import __version__
from engine.builder import BuildEngine
from engine.project import Project


def main() -> int:
    """
    Build a KnowledgeBase Studio project.
    """

    project_name = "ipwarmup"

    if len(sys.argv) > 1:
        project_name = sys.argv[1]

    print()
    print("KnowledgeBase Studio")
    print(f"Version : {__version__}")
    print()

    project = Project(project_name)

    print(f"Project : {project.name}")
    print(f"Content : {project.content}")
    print(f"Output  : {project.output}")
    print()

    engine = BuildEngine(project)

    result = engine.build()

    print("-------------------------------------")
    print(f"Pages Processed : {result.pages_processed}")
    print(f"Pages Generated : {result.pages_generated}")
    print(f"Pages Failed    : {result.pages_failed}")
    print(f"Assets Copied   : {result.assets_copied}")
    print(f"Duration        : {result.duration:.3f}s")
    print("-------------------------------------")

    if result.errors:
        print()
        print("Errors")
        print("------")

        for error in result.errors:
            print(error)

    print()

    if result.pages_failed:
        print("BUILD FAILED")
        return 1

    print("BUILD SUCCESSFUL")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())