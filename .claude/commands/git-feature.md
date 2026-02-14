# Feature ブランチワークフロー

GitHub Flow に基づいた feature ブランチの作成・作業・PR作成を行います。

**引数:** $ARGUMENTS - 機能の説明（例: "ログイン機能を追加"）

## ワークフロー

### 1. 準備（main から最新を取得）

```bash
git fetch origin
git checkout main
git pull origin main
```

### 2. Feature ブランチを作成

`$ARGUMENTS` の内容から適切なブランチ名を生成してください。

**命名規則:** `feature/<short-description>`
- 英語の短い説明をケバブケースで
- 例: `feature/add-login`, `feature/fix-validation`

```bash
git checkout -b feature/<short-description>
```

### 3. 実装

ユーザーの指示に従って機能を実装します。

### 4. コミット・プッシュ

```bash
git add .
git commit -m "feat: <変更内容の説明>"
git push -u origin feature/<short-description>
```

### 5. PR作成

```bash
gh pr create --base main --title "feat: <機能の説明>" --body "## 概要
<変更内容>

## 変更点
- <変更1>
- <変更2>
"
```

## コミットメッセージ規約

- `feat:` - 新機能
- `fix:` - バグ修正
- `refactor:` - リファクタリング
- `docs:` - ドキュメント
- `test:` - テスト追加・修正
- `chore:` - その他

## 注意事項

- main ブランチへの直接コミットは禁止
- PR作成前に必ず lint/test を実行
