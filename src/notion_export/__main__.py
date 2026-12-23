"""通过 python -m src.notion_export 启动 Notion 导入工具。"""

from .cli import run


if __name__ == "__main__":
    raise SystemExit(run())
