# iFinD 后端适配器

该目录把同花顺 iFinD 行情接口封装成只读 HTTP 服务，前端不保存账号密码，也不连接券商下单。

## 需要的授权

1. 在同花顺 iFinD 数据接口产品中开通接口账号。
2. 从同花顺 iFinD 官方下载中心下载并安装本机 Python SDK。iFinDPy 不放进 requirements.txt，避免误把官方 SDK 当成公共 PyPI 包。
3. 账号密码只在本机环境变量中设置，不提交到 GitHub。

## Windows 启动

先在本机按官方 SDK 说明完成 iFinDPy 安装，然后在仓库根目录运行：

```bat
py -m venv .venv
.venv\Scripts\activate
pip install -r backend\requirements.txt
set IFIND_USERNAME=你的接口账号
set IFIND_PASSWORD=你的接口密码
set CORS_ORIGINS=https://hajarasaleh1237-source.github.io
uvicorn backend.ifind_api:app --host 127.0.0.1 --port 8765
```

如果官方提供 whl 安装包，可在虚拟环境中使用 `pip install 你的 iFinDPy 安装包路径` 完成 SDK 安装。

Linux 或 macOS 使用 `export IFIND_USERNAME=...`、`export IFIND_PASSWORD=...` 和 `export CORS_ORIGINS=...`。

## 网页连接

打开在线面板，在“iFinD 后端地址”填入 `http://127.0.0.1:8765`，点击“连接 iFinD”。连接成功后，网页行情来源会显示为 iFinD。

## 接口

- `GET /api/health`
- `GET /api/realtime?codes=000001.SZ,600000.SH`
- `GET /api/minute?code=000001.SZ&start=2026-01-01%2009:30:00&end=2026-01-01%2015:00:00&interval=1`
- `GET /api/daily?code=000001.SZ&start=2026-01-01&end=2026-12-29`

## 授权失败排查

- `sdk_installed=false` 表示本机还没有正确安装 iFinDPy。
- `logged_in=false` 表示账号密码未设置、账号未开通接口权限或登录失败。
- 浏览器无法连接时，先确认 uvicorn 窗口仍在运行，再访问 `http://127.0.0.1:8765/api/health`。

网页端只读调用此服务，不直接暴露凭证。
