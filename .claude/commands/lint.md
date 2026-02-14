# コード品質チェック

Lint、型チェック、フォーマットを実行してコード品質を確保します。

## 使用ツール

- **Ruff**: 高速なPython Linter & Formatter
- **mypy**: 静的型チェック
- **pytest**: テスト実行

## 実行コマンド

### 全チェック実行

```bash
# Lint + 型チェック + テスト
ruff check src tests && ruff format --check src tests && mypy src && pytest
```

### 個別チェック

```bash
# Lintのみ
ruff check src tests

# フォーマットチェック
ruff format --check src tests

# 自動修正
ruff check --fix src tests
ruff format src tests

# 型チェック
mypy src

# テスト
pytest -v

# カバレッジ付きテスト
pytest --cov=src --cov-report=term-missing
```

## チェック内容

### Ruff（Lint）
- 未使用のimport/変数
- コードスタイル違反（PEP 8）
- 潜在的なバグ
- 複雑すぎるコード
- セキュリティ問題

### mypy（型チェック）
- 型アノテーションの整合性
- None安全性
- ジェネリクスの正確性

## エラー対応フロー

1. `ruff check` でエラー → `ruff check --fix` で自動修正
2. `ruff format` で差分 → `ruff format src tests` で自動フォーマット
3. `mypy` でエラー → 型アノテーションを追加/修正
4. `pytest` でエラー → テストまたは実装を修正
