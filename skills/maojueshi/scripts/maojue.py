#!/usr/bin/env python3
"""猫爵士 · MCP 命令行兜底客户端。

用途：当客户端还没配 MCP、或 MCP 调不通时，直接发 JSON-RPC 拿结果。
只用标准库，不装任何依赖。

    python3 maojue.py --tool credits
    python3 maojue.py --tool zhenduan --question "她最近突然冷淡，我该怎么办"   # 免费，不用钥匙
    python3 maojue.py --tool dingwei --question "……"                          # 付费，要钥匙

工具名就是技能子指令名（拼音）：zhenduan / dingwei / kuaisufenxiren / fenxishuren /
celue / liaotian / shuli / credits。

钥匙优先级：--key > 环境变量 EQA_API_KEY > ~/.maojueshi/key
zhenduan 不用钥匙也能用（与网站免费初步判断共用额度）。
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_BASE = "https://fsdyj.cc/emotion-qa/api/v1/mcp"
TOOLS = (
    "dingwei",           # 关系定位 30 分/条
    "kuaisufenxiren",    # 快速识人 30 分/条
    "fenxishuren",       # 分析熟人 30 分/条
    "celue",             # 给我一套打法 30 分/条
    "liaotian",          # 如何回话 30 分/条
    "shuli",             # 思路澄清 30 分/条
    "zhenduan",          # 免费初步判断
    "credits",           # 查积分与单价
    "zhushi",            # 看说明（菜单），免费
)

# 需要 question 的工具（查积分不要）
NEEDS_QUESTION = (
    "dingwei",
    "kuaisufenxiren",
    "fenxishuren",
    "celue",
    "liaotian",
    "shuli",
    "zhenduan",
)

# 完全免鉴权的工具：没配钥匙也能用（免费入口）。
# zhenduan 没钥匙时脚本照样发匿名请求，服务端按来源做游客额度限流。
NO_KEY_NEEDED = ("zhenduan",)

# 支持 relationship_id 的工具（带站内已建档关系的历史一起分析）
SUPPORTS_RELATIONSHIP = (
    "dingwei",
    "fenxishuren",
    "celue",
    "liaotian",
)
KEY_FILE = Path.home() / ".maojueshi" / "key"

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_AUTH = 2
EXIT_CREDIT = 3
EXIT_QUOTA = 4


def _resolve_key(cli_key: str | None) -> str | None:
    if cli_key:
        return cli_key.strip()
    env = os.environ.get("EQA_API_KEY")
    if env:
        return env.strip()
    try:
        if KEY_FILE.is_file():
            return KEY_FILE.read_text(encoding="utf-8").strip() or None
    except OSError:
        pass
    return None


def _post(base: str, payload: dict, key: str | None, timeout: float) -> tuple[int, dict]:
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    if key:
        headers["Authorization"] = f"Bearer {key}"
    req = urllib.request.Request(base, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            return exc.code, json.loads(raw)
        except json.JSONDecodeError:
            return exc.code, {"raw": raw}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="猫爵士 MCP 客户端（六个付费分析 + 免费初步判断 + 查余额/查价目）"
    )
    parser.add_argument("--tool", required=True, choices=TOOLS, help="要调用的工具")
    parser.add_argument("--question", "-q", default="", help="情境描述，越具体越准（≤2000 字）")
    parser.add_argument("--clarify-history", default="", help="zhenduan 的澄清问答 JSON 数组")
    parser.add_argument("--relationship-id", default="", help="站内已建档的关系 ID（可选）")
    parser.add_argument("--key", default="", help="API Key（eqa_xxx）")
    parser.add_argument("--base", default=DEFAULT_BASE, help=f"服务地址，默认 {DEFAULT_BASE}")
    parser.add_argument("--timeout", type=float, default=180.0, help="超时秒数，默认 180")
    parser.add_argument("--json", action="store_true", help="打印原始 JSON，不做美化")
    args = parser.parse_args()

    # Windows 控制台默认 GBK，中文会乱码
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except (AttributeError, ValueError):
            pass

    call_args: dict = {}
    if args.tool in NEEDS_QUESTION:
        question = args.question.strip()
        if not question:
            print("错误：这个工具必须给 --question", file=sys.stderr)
            return EXIT_FAIL
        if len(question) > 2000:
            print("提示：question 超过 2000 字，服务端会静默截断。", file=sys.stderr)
        call_args["question"] = question
    if args.clarify_history:
        try:
            history = json.loads(args.clarify_history)
            if args.tool != "zhenduan" or not isinstance(history, list):
                raise ValueError
        except ValueError:
            print("错误：--clarify-history 只给 zhenduan 用，格式为 JSON 数组。", file=sys.stderr)
            return EXIT_FAIL
        call_args["clarify_history"] = history
    if args.tool in SUPPORTS_RELATIONSHIP and args.relationship_id:
        call_args["relationship_id"] = args.relationship_id.strip()

    key = _resolve_key(args.key)
    status, data = _post(
        args.base,
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {"name": args.tool, "arguments": call_args},
        },
        key,
        args.timeout,
    )

    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))

    if status == 401:
        print(
            "钥匙无效或已吊销。去 https://fsdyj.cc/emotion-qa/#/connect 重新生成一条。",
            file=sys.stderr,
        )
        return EXIT_AUTH

    if "error" in data:
        err = data["error"]
        print(f"服务返回错误：{err.get('message')}", file=sys.stderr)
        if args.json is False:
            print(json.dumps(err, ensure_ascii=False, indent=2), file=sys.stderr)
        return EXIT_FAIL

    result = data.get("result") or {}
    text = ""
    for block in result.get("content") or []:
        if isinstance(block, dict) and block.get("type") == "text":
            text = block.get("text") or ""
            break
    structured = result.get("structuredContent") or {}
    code = structured.get("code")
    is_error = bool(result.get("isError"))

    if not args.json:
        print(text or "(没有返回内容)")

    if is_error:
        if code == "AUTH_REQUIRED":
            if not args.json:
                print(f"\n需要绑定账号：{structured.get('apply_url', '')}", file=sys.stderr)
            return EXIT_AUTH
        if code == "CREDIT_INSUFFICIENT":
            if not args.json:
                print(
                    f"\n积分不足：需要 {structured.get('required')}，"
                    f"现有 {structured.get('balance')}。本次没有扣分。",
                    file=sys.stderr,
                )
            return EXIT_CREDIT
        if code == "FREE_DIAGNOSIS_LIMIT":
            return EXIT_QUOTA
        if code == "DAILY_LIMIT_EXCEEDED":
            if not args.json:
                print(
                    f"\n今日次数已用完（{structured.get('used')}/{structured.get('limit')}），明天恢复。",
                    file=sys.stderr,
                )
            return EXIT_QUOTA
        return EXIT_FAIL

    if code == "CLARIFY_REQUIRED":
        return EXIT_OK

    if not args.json and structured:
        charged = structured.get("credits_charged")
        if structured.get("free") or structured.get("quota_type") == "free":
            print("\n— 免费初步判断，未扣积分")
        elif structured.get("quota_type") == "daily":
            print("\n— 走会员日额度，未扣积分")
        elif charged is not None:
            tail = f"，剩余 {structured['balance_after']}" if "balance_after" in structured else ""
            print(f"\n— 扣 {charged} 分{tail}")

    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
