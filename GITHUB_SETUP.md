# GitHubアップロード手順

## 1. Gitリポジトリの初期化

プロジェクトフォルダで以下のコマンドを実行してください：

```bash
# Gitリポジトリを初期化
git init

# すべてのファイルをステージング
git add .

# 初回コミット
git commit -m "Initial commit: PDF to JPG converter application"
```

## 2. GitHubリポジトリの作成

1. GitHub.comにログイン
2. 右上の「+」ボタンから「New repository」を選択
3. リポジトリ名を入力（例：`pdf-to-jpg-converter`）
4. 説明を入力（例：`A GUI application to convert PDF files to JPG images`）
5. 「Public」または「Private」を選択
6. 「Create repository」をクリック

## 3. ローカルリポジトリとGitHubを接続

GitHubで作成したリポジトリのURLを使用して以下のコマンドを実行：

```bash
# リモートリポジトリを追加（URLは実際のリポジトリURLに置き換えてください）
git remote add origin https://github.com/yourusername/pdf-to-jpg-converter.git

# メインブランチを設定
git branch -M main

# GitHubにプッシュ
git push -u origin main
```

## 4. 今後の更新手順

コードを変更した後は以下のコマンドで更新：

```bash
# 変更をステージング
git add .

# コミット
git commit -m "Update: 変更内容の説明"

# GitHubにプッシュ
git push
```

## 5. リリースの作成（オプション）

1. GitHubリポジトリページで「Releases」をクリック
2. 「Create a new release」をクリック
3. タグバージョンを入力（例：v1.0.0）
4. リリースタイトルを入力
5. リリースノートを記入
6. 「Publish release」をクリック

## 注意事項

- `setup.py`の`url`と`project_urls`のURLを実際のリポジトリURLに変更してください
- 初回プッシュ時はGitHubの認証が必要な場合があります
- プライベートリポジトリの場合は、適切なアクセス権限を設定してください
