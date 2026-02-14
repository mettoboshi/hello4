# Hotfix ブランチワークフロー

緊急修正のための hotfix ブランチの作成・修正・PR作成を行います。

**引数:** $ARGUMENTS - 修正内容の説明（例: "認証バグを修正"）

## ワークフロー

### 1. 準備（main から最新を取得）

```bash
git fetch origin
git checkout main
git pull origin main
```

### 2. Hotfix ブランチを作成

`$ARGUMENTS` の内容から適切なブランチ名を生成してください。

**命名規則:** `hotfix/<short-description>`
- 英語の短い説明をケバブケースで
- 例: `hotfix/fix-critical-bug`, `hotfix/security-patch`

```bash
git checkout -b hotfix/<short-description>
```

### 3. 修正

緊急性を考慮し、最小限の変更で問題を解決します。

### 4. コミット・プッシュ

```bash
git add .
git commit -m "hotfix: <修正内容の説明>"
git push -u origin hotfix/<short-description>
```

### 5. PR作成（緊急フラグ付き）

```bash
gh pr create --base main --title "hotfix: <修正の説明>" --body "## 緊急修正

**重要度:** 緊急

## 問題
<発生していた問題>

## 修正内容
<修正したこと>

## 影響範囲
<影響を受ける機能>
"
```

## 注意事項

- 修正前に必ず問題を再現・確認
- 修正後は必ず lint/test を実行
- hotfix は緊急時のみ使用、通常は `/git-feature` を使用
