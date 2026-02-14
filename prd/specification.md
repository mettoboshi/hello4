# プロジェクト仕様書

## 概要

<!-- プロジェクトの概要を記述 -->

## 背景・目的

<!-- なぜこのプロジェクトが必要か -->

## 機能要件

### 1. 機能名

<!-- 機能の説明 -->

## 非機能要件

### セキュリティ

<!-- セキュリティ要件 -->

### パフォーマンス

<!-- パフォーマンス要件 -->

## 技術スタック

- **言語**: Python 3.11+
- **パッケージ管理**: uv
- **Linter/Formatter**: Ruff
- **型チェック**: mypy
- **テスト**: pytest

## ディレクトリ構成

```
project/
├── src/
│   └── package_name/
│       ├── __init__.py
│       ├── domain/
│       ├── usecase/
│       ├── adapter/
│       └── infrastructure/
├── tests/
├── prd/
│   └── specification.md
├── pyproject.toml
└── README.md
```

## 環境変数

| 変数名 | 説明 |
|--------|------|
| `EXAMPLE_VAR` | 説明 |

## 今後の検討事項

- [ ] 検討事項1
- [ ] 検討事項2
