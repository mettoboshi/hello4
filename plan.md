# 実装計画: pythnn MCPサーバー（最低限の実装）

PRD: `prd/specification.md`

## 概要

Python MCP SDKを使い、stdioトランスポートで動作する最低限のMCPサーバーを実装する。
greetツール1つのみを持つシンプルな構成。

## 変更対象ファイル

| ファイル | 操作 | 内容 |
|----------|------|------|
| `pyproject.toml` | 編集 | MCP依存関係、エントリポイント、ビルドシステム、dev依存関係を追加 |
| `src/pythnn/server.py` | 新規作成 | MCPサーバー本体（greetツール） |
| `tests/test_server.py` | 新規作成 | ユニットテスト |

## 実装ステップ

### Step 1: pyproject.toml の更新

追加内容:
- `dependencies = ["mcp>=1.0.0"]`
- `[project.scripts]` セクション
- `[build-system]` セクション（hatchling）
- `[dependency-groups]` に dev ツール群

### Step 2: 依存関係インストール

```bash
uv sync
```

### Step 3: src/pythnn/server.py を作成

python-mcp.md スキルのテンプレートに従い:
- `Server("pythnn")` を生成
- `list_tools()`: greetツールの定義（name引数、string型、必須）
- `call_tool()`: `"Hello, {name}!"` を返す実装
- `main()`: stdio_server で起動

### Step 4: tests/test_server.py を作成

テストケース:
1. `test_list_tools` - ツール一覧に greet が含まれることを確認
2. `test_greet_tool` - 名前を渡して正しい挨拶が返ることを確認
3. `test_unknown_tool` - 不明なツール名で ValueError が発生することを確認

### Step 5: 品質チェック・動作確認

```bash
pytest
ruff check src/ tests/
mypy src/
```
