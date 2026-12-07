# REM — 体・心・脳を整える習慣化アプリ (Python / Flask)

**REM**（Relax / Enjoy / Mindset）をテーマに、思考アシスト機能「Re_Positive」と日々の記録・ポイント交換・各種コンテンツ＆バナー広告を組み込んだPython（Flask）Webアプリです。

## フォルダ構成
```
rem-app-python/
├── app.py                 # Flask アプリ本体
├── render.yaml            # Render 一括デプロイ設定
├── requirements.txt       # 必要ライブラリ（Flask, Gunicorn）
├── README.md              # 説明書
├── templates/
│   └── index.html         # 画面HTML
└── static/
    ├── css/
    │   └── style.css      # デザインCSS
    ├── js/
    │   └── app.js         # 画面切り替え・API通信JS
    └── images/            # 画像フォルダ（下記の4ファイルを入れてください）
        ├── re-positive-title-button.webp   # 2枚目のRe_Positiveボタン画像
        ├── protein.jpg                     # レシピ欄のプロテイン広告バナー
        ├── serum-banner.webp               # イベント欄のPrism franc cosme広告バナー
        └── mansion.jpg                     # イベント欄のPRISM TOWER広告バナー
```

## 画像の入れ方（4枚）
解凍した `rem-app-python/static/images/` フォルダの中に、お手元の画像4枚をそのままのファイル名で入れてください。
- `re-positive-title-button.webp`（余白の自動トリミングCSSを適用済みのため、そのまま配置するだけで綺麗に切り抜かれて表示されます）
- `protein.jpg`
- `serum-banner.webp`
- `mansion.jpg`

## ローカル起動方法
- **Windows（PowerShell）**:
  ```powershell
  py -m venv venv
  .\venv\Scripts\Activate
  pip install -r requirements.txt
  python app.py
  ```
- **MacBook（ターミナル）**:
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt
  python3 app.py
  ```
