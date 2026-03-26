# 探究大図鑑 🔬

みんなの探究活動を探せるWebデータベースサイト

## ローカルで起動する

```bash
# 依存パッケージをインストール
pip install -r requirements.txt

# アプリを起動
streamlit run app.py
```

ブラウザで http://localhost:8501 が自動で開きます。

## 無料でネット公開する（Streamlit Cloud）

1. このフォルダを GitHub リポジトリにアップロード
2. https://share.streamlit.io にアクセス
3. GitHubアカウントでログイン
4. 「New app」→ リポジトリを選択 → `app.py` を指定
5. 「Deploy」をクリック

→ `https://あなたのユーザー名-tankyuu-daizukan-app-xxxx.streamlit.app` のようなURLが発行されます！

## 生徒データの追加方法

`data.py` の `STUDENTS` リストに以下の形式で追加してください：

```python
{
    "id": "006",           # 連番のID
    "nickname": "ニックネーム",
    "grade": "高校1年生",
    "created": "2026/03/01",
    "updated": "2026/03/01",
    "theme": "探究テーマ",
    "fields": ["分野1", "分野2"],
    "keywords": ["タグ1", "タグ2"],
    "orgs": [
        {"name": "協力機関名", "place": "国 / 都市"},
    ],
    "content": "探究内容...",
    "motivation": "動機...",
    "results": "成果...",
    "future": "今後の展望...",
    "advice": "アドバイス...",
    "message": "探究を考えている方へ...",
}
```
