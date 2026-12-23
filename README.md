# death-note

个人学习笔记与资料仓库。

## Notion 导入

将 Notion 导出的 Markdown ZIP 导入项目，清理文件名、转换 CSV 表格和图片语法，并修复内部链接。

在项目根目录运行：

```bash
python -m src.notion_export
python -m src.notion_export /path/to/notion-export.zip --dry-run
python -m src.notion_export /path/to/notion-export.zip
```

省略 ZIP 参数时，自动选择项目根目录中唯一的 ZIP。`--dry-run` 只解压、转换和校验，不修改项目内容。完整说明见 [Notion 导入工具](src/notion_export/README.md)。
