# iFinD 后端适配器

该目录把同花顺 iFinD 行情接口封装成只读 HTTP 服务，前端不保存账号密码。

## 启动

```bash
python -m venv .venv
.venv\\Scripts\\activate       # Windows
pip install -r backend/requirements.txt
set IFIND_USERNAME=你的接口账号
set IFIND_PASSWORD=你的接口密码
uvicorn backend.ifind_api:app --host 127.0.0.1 --port 8765
```

Linux 或 macOS 使用 `export IFIND_USERNAME=...` 和 `export IFIND_PASSWORD=...`。

## 接口

- `GET /api/health`
- `GET /api/realtime?codes=000001.SZ,600000.SH`
- `GET /api/minute?code=000001.SZ&start=2026-01-01%2009:30:00&end=2026-01-01%2015:00:00&interval=1`
- `GET /api/daily?code=000001.SZ&start=2026-01-01&end=2026-12-29`

实际账号需在同花顺 iFinD 数据接口产品中开通。网页端只读调用此服务，不直接暴露凭证。
