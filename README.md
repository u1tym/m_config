# m_config — FastAPI ユーザ設定 API

PostgreSQL の `config.value` を参照し、共通ユーザ（`id = 0`）の設定を取得・更新する API です。

## 前提

- Python 3.11 以上を想定（型ヒント `list[str]` 等）。
- PostgreSQL に `db/db.sql` と同等のスキーマ・初期データが存在すること。

## セットアップ

プロジェクトルート（本 README と同じ階層）で実行します。

```bash
python -m venv .venv
```

Windows（PowerShell）:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

接続情報はルートの `.env` で指定します（初回は仕様どおりの値が入っています）。

## FastAPI の起動

**必ずプロジェクトルートをカレントにした状態**でモジュールパスが通るように起動します。

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- API ドキュメント（Swagger UI）: `http://localhost:8000/docs`
- 代替ドキュメント（ReDoc）: `http://localhost:8000/redoc`
- ヘルスチェック: `GET http://localhost:8000/health`

## FastAPI の使い方（要点）

1. **アプリケーション**  
   `app/main.py` の `app` が `FastAPI` インスタンスです。`include_router` でルータを登録しています。

2. **ルータ**  
   `app/routers/settings.py` に `GET/PUT /settings` を定義しています。

3. **依存性注入**  
   DB セッションは `Depends(get_db_session)` で各リクエストに注入されます（`app/database.py`）。

4. **設定**  
   `pydantic-settings` の `Settings`（`app/settings.py`）が `.env` と環境変数から接続先を読み込みます。

5. **非同期**  
   SQLAlchemy 2.x の `AsyncSession` と `asyncpg` で非同期クエリを実行しています。

DB テーブル定義とエンドポイントの入出力仕様は **API_CONFIG.md** を参照してください。
