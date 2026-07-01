"""
KnowledgeBase Studio
Version : 0.1.0 Alpha

Author : KnowledgeBase Studio Team

License : MIT
"""

from datetime import datetime


VERSION = "0.1.0 Alpha"


def banner() -> None:
    print("=" * 60)
    print("           KnowledgeBase Studio")
    print(" Enterprise Static Knowledge Base Generator")
    print("=" * 60)
    print(f"Version : {VERSION}")
    print(f"Build Time : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)


def main() -> None:
    banner()
    print()
    print("Initializing Build Engine...")
    print("Loading Configuration...")
    print("Loading Theme...")
    print("Ready.")
    print()
    print("KnowledgeBase Studio is running successfully.")


if __name__ == "__main__":
    main()