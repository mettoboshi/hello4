# Project Guidelines

## 作業ルール

- **mainブランチに直接 push/commit しない**
- 全ての変更はPR経由でマージする

## 作業開始時

1. `git branch` で現在のブランチを確認
2. mainブランチにいる場合 → `/git-feature` でブランチを作成
3. feature/hotfix ブランチにいる場合 → PRの状態を確認して継続

## 作業フロー

1. `/git-feature` または `/git-hotfix` でブランチを作成
2. 実装を行う
3. `/lint` でコード品質をチェック
4. 実装完了後はPRを作成

## コマンド

- `/setup` - 開発環境のセットアップ
- `/lint` - コード品質チェック
- `/tdd <機能>` - TDDで機能を実装
- `/git-feature <機能>` - featureブランチを作成
- `/git-hotfix <修正>` - hotfixブランチを作成
- `/git-cleanup` - マージ済みブランチを削除
- `/git-status` - Git状況を確認
