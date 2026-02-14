# プロジェクト初期セットアップ

このプロジェクトの開発環境をセットアップします。

## 前提条件

- Python 3.11以上
- uv（パッケージマネージャー）推奨

## セットアップ手順

1. **仮想環境の作成と依存関係のインストール**
   ```bash
   uv venv
   source .venv/bin/activate
   uv pip install -e ".[dev]"
   ```

2. **pre-commitフックの設定**
   ```bash
   pre-commit install
   ```

3. **初期テストの実行確認**
   ```bash
   pytest
   ```

## ディレクトリ構造

クリーンアーキテクチャに基づいた構造:

```
project/
├── src/
│   └── package_name/
│       ├── __init__.py
│       ├── domain/           # エンティティ、値オブジェクト
│       ├── usecase/          # ユースケース
│       ├── adapter/          # 外部サービスとの接続
│       └── infrastructure/   # 設定、エントリーポイント
├── tests/
├── pyproject.toml
└── README.md
```

## 設計原則

1. **Humble Object Pattern**: 外部依存を持つコードは薄く、テスト可能なドメインロジックを厚く
2. **事実とロジックの分離**: データと計算結果を明確に分ける
3. **段階的なリファクタリング**: 動くコードを維持しながら改善
