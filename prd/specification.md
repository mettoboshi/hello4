# PRD: pythnn MCPサーバー

## 概要

`pythnn` は最低限のMCP（Model Context Protocol）サーバーである。
Python MCP SDKを使用し、stdioトランスポートで動作するサーバーを実装する。

## 背景・目的

- MCPサーバーの基本的な構造と動作を理解するための学習用プロジェクト
- Claude DesktopやClaude Codeなど、MCPクライアントから利用できるツールを提供する
- 最低限の実装に留め、MCP仕様の本質的な部分のみをカバーする

## 機能要件

### 1. greetツール

シンプルな挨拶ツール。MCPの基本的なツール実装パターンを示す。

| 項目 | 内容 |
|------|------|
| ツール名 | `greet` |
| 説明 | 名前を受け取り、挨拶メッセージを返す |
| 入力 | `name` (string, 必須) |
| 出力 | `"Hello, {name}!"` (TextContent) |
| エラー | 不明なツール呼び出し時に `ValueError` を送出 |

### 2. MCPサーバー基盤

| 項目 | 内容 |
|------|------|
| サーバー名 | `"pythnn"` |
| トランスポート | stdio（標準入出力） |
| プロトコル | MCP (Model Context Protocol) |
| エントリポイント | `pythnn.server:main` |

## 非機能要件

### パフォーマンス

- asyncioベースの非同期処理
- 起動時間: 即座（外部リソースへの接続なし）

### テスト

- pytest + pytest-asyncioによるユニットテスト
- テストケース:
  - ツール一覧の取得 (`list_tools`)
  - greetツールの正常実行
  - 不明なツール呼び出し時のエラーハンドリング

### コード品質

- Ruff によるリント・フォーマット
- mypy (strict) による型チェック

## 技術スタック

| カテゴリ | 技術 |
|----------|------|
| 言語 | Python 3.11+ |
| MCP SDK | `mcp>=1.0.0` |
| パッケージ管理 | uv / pip |
| ビルドシステム | hatchling |
| Linter/Formatter | Ruff |
| 型チェック | mypy (strict) |
| テスト | pytest, pytest-asyncio |

## ディレクトリ構成

```
hello4/
├── src/
│   └── pythnn/
│       ├── __init__.py
│       └── server.py       # MCPサーバー本体
├── tests/
│   ├── __init__.py
│   └── test_server.py      # ユニットテスト
├── prd/
│   └── specification.md    # 本ドキュメント
├── pyproject.toml           # プロジェクト設定・依存関係
└── CLAUDE.md
```

## 実装計画

### Step 1: pyproject.toml の更新

- `mcp>=1.0.0` を dependencies に追加
- `project.scripts` にエントリポイント `pythnn = "pythnn.server:main"` を追加
- `build-system` に hatchling を設定
- dev dependencies に `pytest`, `pytest-asyncio`, `ruff`, `mypy` を追加

### Step 2: src/pythnn/server.py の作成

- `Server("pythnn")` インスタンスの作成
- `@server.list_tools()` で greet ツールを定義
- `@server.call_tool()` で greet ツールの実行ロジックを実装
- `main()` 関数で stdio_server を起動
- `asyncio.run(main())` によるエントリポイント

### Step 3: tests/test_server.py の作成

- ツール一覧の取得テスト
- greet ツールの正常系テスト
- 不明なツール呼び出しのエラーテスト

### Step 4: 依存関係のインストール・動作確認

- `uv sync` または `pip install -e ".[dev]"` で依存関係をインストール
- `pytest` でテスト実行
- `ruff check` / `mypy` でコード品質チェック

## Claude Desktop 連携設定（参考）

```json
{
  "mcpServers": {
    "pythnn": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/hello4",
        "run",
        "pythnn"
      ]
    }
  }
}
```

## スコープ外

- リソース (`list_resources` / `read_resource`) の実装
- プロンプト (`list_prompts` / `get_prompt`) の実装
- SSE (HTTP) トランスポート
- 認証・認可
- ロギング基盤
- CI/CD
