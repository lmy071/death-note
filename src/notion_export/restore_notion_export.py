#!/usr/bin/env python3
"""导入 Notion ZIP：python -m src.notion_export [ZIP] [--dry-run]。"""

if __package__:
    from .cli import run
else:
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from notion_export.cli import run


if __name__ == "__main__":
    raise SystemExit(run())
