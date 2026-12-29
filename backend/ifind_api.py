"""同花顺 iFinD 数据适配器。

账号信息只从环境变量读取，不写入前端和 GitHub Pages。
启动前设置 IFIND_USERNAME、IFIND_PASSWORD。
"""
from __future__ import annotations

import os
from datetime import datetime
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

try:
    from iFinDPy import (
        THS_HighFrequenceSequence,
        THS_HistoryQuotes,
        THS_RealtimeQuotes,
        THS_iFinDLogin,
    )
except ImportError as exc:  # pragma: no cover
    THS_HighFrequenceSequence = None
    THS_HistoryQuotes = None
    THS_RealtimeQuotes = None
    THS_iFinDLogin = None
    _IMPORT_ERROR = exc
else:
    _IMPORT_ERROR = None

app = FastAPI(title="A Stock Date iFinD Adapter", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[x.strip() for x in os.getenv("CORS_ORIGINS", "*").split(",") if x.strip()],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

_logged_in = False


def _require_sdk() -> None:
    if _IMPORT_ERROR is not None:
        raise HTTPException(
            status_code=503,
            detail="未安装 iFinDPy。请在同花顺 iFinD 官方下载中心安装对应 Python SDK。",
        )


def _login() -> None:
    global _logged_in
    _require_sdk()
    if _logged_in:
        return
    username = os.getenv("IFIND_USERNAME")
    password = os.getenv("IFIND_PASSWORD")
    if not username or not password:
        raise HTTPException(status_code=503, detail="缺少 IFIND_USERNAME 或 IFIND_PASSWORD 环境变量。")
    result = THS_iFinDLogin(username, password)
    if result not in (0, -201):
        raise HTTPException(status_code=401, detail=f"iFinD 登录失败，返回码 {result}。")
    _logged_in = True


def _frame_records(result: Any) -> list[dict[str, Any]]:
    """兼容 iFinDPy 返回的 dict、DataFrame 和错误对象。"""
    if result is None:
        return []
    if isinstance(result, dict):
        code = result.get("errorcode", 0)
        if code not in (0, None):
            raise HTTPException(status_code=502, detail=str(result.get("errmsg", result)))
        data = result.get("tables", result.get("data", result))
        if hasattr(data, "to_dict"):
            return data.to_dict(orient="records")
        if isinstance(data, list):
            return data
        return [data] if isinstance(data, dict) else []
    if hasattr(result, "to_dict"):
        return result.to_dict(orient="records")
    return []


def _normalise_codes(codes: str) -> str:
    return ",".join(x.strip().upper() for x in codes.split(",") if x.strip())


@app.get("/api/health")
def health() -> dict[str, Any]:
    return {
        "ok": True,
        "provider": "同花顺 iFinD",
        "sdk_installed": _IMPORT_ERROR is None,
        "logged_in": _logged_in,
    }


@app.get("/api/realtime")
def realtime(codes: str = Query(..., description="逗号分隔的代码，例如 000001.SZ,600000.SH")) -> dict[str, Any]:
    _login()
    code_list = _normalise_codes(codes)
    if not code_list:
        raise HTTPException(status_code=400, detail="codes 不能为空。")
    fields = os.getenv(
        "IFIND_REALTIME_FIELDS",
        "latest;preclose;change;changeRatio;volume;amount;bid1;bid1Vol;ask1;ask1Vol",
    )
    result = THS_RealtimeQuotes(code_list, fields, "pricetype:1")
    return {"provider": "iFinD", "codes": code_list.split(","), "data": _frame_records(result)}


@app.get("/api/minute")
def minute(
    code: str,
    start: str,
    end: str,
    interval: int = Query(1, ge=1, le=60),
) -> dict[str, Any]:
    _login()
    code = _normalise_codes(code)
    if "," in code:
        raise HTTPException(status_code=400, detail="minute 接口一次只接收一个股票代码。")
    # start/end 采用 YYYY-MM-DD HH:MM:SS，字段名使用 iFinD 高频序列接口格式。
    fields = "open;high;low;close;volume;amount"
    options = f"CPS:0,MaxPoints:50000,Fill:Previous,Interval:{interval}"
    result = THS_HighFrequenceSequence(code, fields, options, start, end)
    return {"provider": "iFinD", "code": code, "interval": interval, "data": _frame_records(result)}


@app.get("/api/daily")
def daily(code: str, start: str, end: str) -> dict[str, Any]:
    _login()
    code = _normalise_codes(code)
    if "," in code:
        raise HTTPException(status_code=400, detail="daily 接口一次只接收一个股票代码。")
    options = "period:D,pricetype:1,rptcategory:0,hb:YSHB,fill:Previous"
    result = THS_HistoryQuotes(code, "open,high,low,close,volume,amount", options, start, end)
    return {"provider": "iFinD", "code": code, "data": _frame_records(result)}
