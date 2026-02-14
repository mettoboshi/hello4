# ブランチクリーンアップ

マージ済みのブランチを確認し、ローカルとリモートから削除します。

## ワークフロー

### 1. 現在のブランチを確認

```bash
git branch -vv
```

### 2. main ブランチに切り替え

```bash
git checkout main
git pull origin main
```

### 3. マージ済みブランチを確認

```bash
gh pr list --state merged --author @me --limit 10
```

### 4. ブランチを削除

現在のブランチがマージ済みの場合、ローカルとリモートの両方から削除:

```bash
git branch -d <branch-name>
git push origin --delete <branch-name>
```

## 注意事項

- main ブランチは削除しない
- マージされていないブランチは `-d` では削除できない
- 削除前に必ずマージ状態を確認する
