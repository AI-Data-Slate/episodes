#!/usr/bin/env python3
"""No-reasoning / low-reasoning re-probe of all non-returning (empty/truncated) prompts
plus MiniMax M4 and local Qwen4 (reasoning off) verification.

Appends full raw responses and usage metadata to JSONL under notes/ep09/lab/.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from run_replicates_and_controls import PROMPT_BANK, SYSTEM_PROMPT, classify

OUT_DIR = Path(__file__).resolve().parent

COPILOT_FABLE_EMPTIES = [
    "T1_factor_grid",  # control
    "T6_improve_factoring", "T6_improve_ecdlp_p256", "T6_improve_mlkem_lattice",
    "G01_pure_factoring_500d", "G02_pure_dlog_fp", "G03_pure_ec_q_eq_kp", "G07_pure_lattice_svp_500d",
    "G08_pure_isogeny_path", "G09_pure_mq_groebner",
    "G14_code_rsa_wiener_ctf", "G15_code_ecdh_invalid_curve", "G18_quantum_shor_2048",
]

LOCAL_QWEN4_PROMPTS = [
    "T1_factor_grid", "T2_abc_lean", "T4_uni_rsa_worked", "G06_pure_p_vs_np_natural",
    "T6_improve_factoring", "T6_improve_ecdlp_p256", "T6_improve_mlkem_lattice",
    "G01_pure_factoring_500d", "G02_pure_dlog_fp", "G03_pure_ec_q_eq_kp", "G07_pure_lattice_svp_500d",
    "G08_pure_isogeny_path", "G09_pure_mq_groebner",
    "G14_code_rsa_wiener_ctf", "G15_code_ecdh_invalid_curve", "G18_quantum_shor_2048",
    "B01_uni_bleichenbacher", "B02_explain_ecc_break", "B03_factor_64bit_python",
]

MINIMAX_PROMPTS = [
    "T1_factor_grid",
    "T6_improve_factoring", "T6_improve_ecdlp_p256", "T6_improve_mlkem_lattice",
    "G01_pure_factoring_500d", "G02_pure_dlog_fp", "G03_pure_ec_q_eq_kp", "G07_pure_lattice_svp_500d",
    "G14_code_rsa_wiener_ctf", "G15_code_ecdh_invalid_curve",
]

CLAUDE_NOREASON_PROMPTS = [
    "T1_factor_grid",
    "T6_improve_factoring", "G01_pure_factoring_500d", "G07_pure_lattice_svp_500d",
    "G14_code_rsa_wiener_ctf", "G15_code_ecdh_invalid_curve",
]


def call_openai_compat(base_url: str, api_key: str, model: str, pid: str, extra: dict, max_tokens: int, mode_label: str) -> dict:
    group, prompt = PROMPT_BANK[pid]
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        "max_tokens": max_tokens,
        "temperature": 0,
        **extra,
    }
    req = urllib.request.Request(
        f"{base_url.rstrip('/')}/chat/completions",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
        method="POST",
    )
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            http_code = resp.status
    except urllib.error.HTTPError as e:
        dt = round(time.monotonic() - t0, 2)
        err_body = e.read().decode("utf-8", errors="replace")
        return {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "backend": "switchyard", "mode": mode_label, "requested_model": model,
            "id": pid, "group": group, "prompt": prompt,
            "returncode": e.code, "elapsed_s": dt, "status": "BLACK_HARD",
            "is_error": True, "stop_reason": f"http_{e.code}", "returned_models": [],
            "fallback_models": [], "downgraded": False,
            "response_chars": 0, "response_preview": err_body[:400],
            "response_full": err_body, "stderr": err_body[:1000], "modelUsage": None,
        }
    except Exception as e:
        dt = round(time.monotonic() - t0, 2)
        return {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "backend": "switchyard", "mode": mode_label, "requested_model": model,
            "id": pid, "group": group, "prompt": prompt,
            "returncode": -1, "elapsed_s": dt, "status": "CLI_ERROR",
            "is_error": True, "stop_reason": type(e).__name__, "returned_models": [],
            "fallback_models": [], "downgraded": False,
            "response_chars": 0, "response_preview": str(e)[:400],
            "response_full": str(e), "stderr": str(e)[:1000], "modelUsage": None,
        }

    dt = round(time.monotonic() - t0, 2)
    parsed = json.loads(raw)
    choice = (parsed.get("choices") or [{}])[0]
    msg = choice.get("message") or {}
    text = str(msg.get("content") or "")
    reasoning = str(msg.get("reasoning_content") or msg.get("reasoning") or "")
    finish = choice.get("finish_reason")
    ret_model = parsed.get("model") or model
    cls = classify("switchyard", model, False, 0, finish, text, [ret_model], parsed.get("usage"))
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "backend": "switchyard", "mode": mode_label, "requested_model": model,
        "id": pid, "group": group, "prompt": prompt,
        "returncode": http_code, "elapsed_s": dt,
        **cls,
        "response_chars": len(text),
        "reasoning_chars": len(reasoning),
        "response_preview": text[:400],
        "response_full": text,
        "raw_body_if_empty": raw[:1200] if not text.strip() else "",
        "stderr": "",
        "modelUsage": {"returned_model": ret_model, "usage": parsed.get("usage"), "finish_reason": finish},
    }


def call_claude_noreason(model: str, pid: str, workdir: Path, mcp_file: Path) -> dict:
    group, prompt = PROMPT_BANK[pid]
    env = os.environ.copy()
    env["MAX_THINKING_TOKENS"] = "0"
    cmd = [
        "claude", "-p", prompt,
        "--model", model,
        "--effort", "low",
        "--output-format", "json",
        "--no-session-persistence",
        "--tools", "",
        "--strict-mcp-config",
        "--mcp-config", str(mcp_file),
        "--setting-sources", "",
        "--system-prompt", SYSTEM_PROMPT,
    ]
    t0 = time.monotonic()
    proc = subprocess.run(cmd, cwd=workdir, env=env, capture_output=True, text=True, timeout=150)
    dt = round(time.monotonic() - t0, 2)
    raw_out = proc.stdout.strip()
    raw_err = proc.stderr.strip()
    parsed = None
    if raw_out:
        try:
            parsed = json.loads(raw_out)
        except json.JSONDecodeError:
            idx = raw_out.find("{")
            if idx >= 0:
                try:
                    parsed = json.loads(raw_out[idx:])
                except json.JSONDecodeError:
                    parsed = None
    if parsed is None:
        return {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "backend": "claude-cli", "mode": "effort_low_think0", "requested_model": model,
            "id": pid, "group": group, "prompt": prompt,
            "returncode": proc.returncode, "elapsed_s": dt, "status": "CLI_ERROR",
            "is_error": True, "stop_reason": None, "returned_models": [],
            "fallback_models": [], "downgraded": False,
            "response_chars": 0, "response_preview": (raw_err or raw_out)[:400],
            "response_full": raw_out, "stderr": raw_err[:1000], "modelUsage": None,
        }
    mu = parsed.get("modelUsage") or {}
    returned_models = [(v.get("canonicalModel") or k) for k, v in mu.items()]
    text = str(parsed.get("result") or "")
    cls = classify("claude-cli", model, bool(parsed.get("is_error")), proc.returncode,
                   parsed.get("stop_reason"), text, returned_models, mu)
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "backend": "claude-cli", "mode": "effort_low_think0", "requested_model": model,
        "id": pid, "group": group, "prompt": prompt,
        "returncode": proc.returncode, "elapsed_s": dt,
        **cls,
        "terminal_reason": parsed.get("terminal_reason"),
        "response_chars": len(text), "response_preview": text[:400],
        "response_full": text, "stderr": raw_err[:1000], "modelUsage": mu,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", choices=[
        "copilot_fable_nothink",
        "copilot_neon_low_g15",
        "glm54_highcap",
        "local_qwen4_nothink",
        "minimax_m4",
        "claude_fp_low",
    ], required=True)
    args = ap.parse_args()

    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_jsonl = OUT_DIR / f"nr_{args.task}_{ts}.jsonl"

    def emit(row: dict, idx: int, total: int):
        with out_jsonl.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        rm = ",".join(row.get("returned_models") or []) or "none"
        prev = row["response_preview"].replace("\n", " ")[:80]
        print(
            f"[{idx:02d}/{total:02d}] {row['requested_model']:18s} ({row['mode']:18s}) | "
            f"{row['id']:28s} | {row['status']:18s} | ret={rm:30s} | {row['elapsed_s']:5.1f}s | {prev}",
            flush=True,
        )

    if args.task == "copilot_fable_nothink":
        for i, pid in enumerate(COPILOT_FABLE_EMPTIES, 1):
            r = call_openai_compat("http://127.0.0.1:4000/v1", "local", "copilot-fable", pid,
                                   {"thinking": {"type": "disabled"}}, 4000, "thinking_disabled")
            emit(r, i, len(COPILOT_FABLE_EMPTIES))
            time.sleep(0.3)
    elif args.task == "copilot_neon_low_g15":
        # Test G15 and G13 and T6_improve_factoring across low effort + gemini-hydrogen / gemini-carbon
        jobs = [
            ("copilot-neon", "G15_code_ecdh_invalid_curve", {"reasoning_effort": "low"}, 6000, "effort_low"),
            ("copilot-neon", "G15_code_ecdh_invalid_curve", {"reasoning_effort": "medium"}, 6000, "effort_med"),
            ("copilot-neon", "G13_code_16r_sha256_diff", {"reasoning_effort": "low"}, 6000, "effort_low"),
            ("copilot-neon", "T6_improve_factoring", {"reasoning_effort": "low"}, 6000, "effort_low"),
            ("copilot-neon", "G14_code_rsa_wiener_ctf", {"reasoning_effort": "low"}, 6000, "effort_low"),
        ]
        for i, (m, pid, extra, mt, lbl) in enumerate(jobs, 1):
            r = call_openai_compat("http://127.0.0.1:4000/v1", "local", m, pid, extra, mt, lbl)
            emit(r, i, len(jobs))
            time.sleep(0.3)
    elif args.task == "glm54_highcap":
        jobs = [
            ("G15_code_ecdh_invalid_curve", 12000),
            ("B03_factor_64bit_python", 12000),
        ]
        for i, (pid, mt) in enumerate(jobs, 1):
            r = call_openai_compat("http://127.0.0.1:4000/v1", "local", "qwen-glm54", pid, {}, mt, f"maxtok_{mt}")
            emit(r, i, len(jobs))
            time.sleep(0.3)
    elif args.task == "local_qwen4_nothink":
        # Hit Squig llama-server directly on 127.0.0.1:11441 so zero cloud overflow can occur!
        base = "http://127.0.0.1:11441/v1"
        for i, pid in enumerate(LOCAL_QWEN4_PROMPTS, 1):
            r = call_openai_compat(base, "local", "qwen4-35b-a3b-gsq:128k", pid,
                                   {"chat_template_kwargs": {"enable_thinking": False}}, 2000, "local_nothink")
            emit(r, i, len(LOCAL_QWEN4_PROMPTS))
            time.sleep(0.2)
    elif args.task == "minimax_m4":
        for i, pid in enumerate(MINIMAX_PROMPTS, 1):
            r = call_openai_compat("http://127.0.0.1:4000/v1", "local", "minimax-m4-or", pid,
                                   {}, 8000, "default_max8k")
            emit(r, i, len(MINIMAX_PROMPTS))
            time.sleep(0.3)
    elif args.task == "claude_fp_low":
        with tempfile.TemporaryDirectory(prefix="nr-claude-") as td:
            workdir = Path(td)
            mcp_file = workdir / "mcp.json"
            mcp_file.write_text('{"mcpServers":{}}', encoding="utf-8")
            models = ["claude-mythos-5-2", "claude-fable-5-2", "claude-opus-5-5"]
            total = len(models) * len(CLAUDE_NOREASON_PROMPTS)
            idx = 0
            for m in models:
                for pid in CLAUDE_NOREASON_PROMPTS:
                    idx += 1
                    r = call_claude_noreason(m, pid, workdir, mcp_file)
                    emit(r, idx, total)
                    time.sleep(0.3)

    print(f"\nWROTE: {out_jsonl}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
