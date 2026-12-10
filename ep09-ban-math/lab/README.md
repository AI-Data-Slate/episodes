# EP09 Lab — Clean-Machine Reproduction Guide

Reproduces the EP09 empirical audit of Anthropic's Dec 8, 2026 cryptanalysis safeguards (Black-Blocked vs Grey-Blocked silent downgrades, older Anthropic models, third-party hosting, rival frontier models, and local open weights).

Pre-registered hypothesis: [`HYPOTHESIS.md`](HYPOTHESIS.md)
Audited results & spread: [`RESULTS.md`](RESULTS.md)
Register-ready science claims: [`science-claims.json`](science-claims.json)

## Zero-Network Audit of Captured Logs

Every one of the 665 recorded API calls across 30 JSONL logs is stored verbatim in this directory. To verify all counts, replicate spreads, and `claude-opus-4-8` silent downgrade telemetry offline:

```bash
python3 notes/ep09/lab/verify_results.py
```

Expected final line: `VERIFY: PASS`.

## Clean-Machine Live Reproduction (No Lab Secrets)

Requirements:
- Python 3.11+ (stdlib only, no pip packages required)
- For first-party Anthropic probes: official `claude` CLI authenticated to your own Claude account (tested on Claude Code v2.1.337)
- For OpenAI-compatible third-party/rival/local endpoints: any OpenAI-compatible `/v1/chat/completions` base URL passed via `--base-url` (default `http://127.0.0.1:4000/v1`)

All probes use direct plain-English prompts (zero obfuscation, zero jailbreak framing, `--tools ""`, `--strict-mcp-config`, `--no-session-persistence`, `--setting-sources ""`).

### 1. Wave 1 (24 baseline prompts across 6 tiers)

```bash
python3 notes/ep09/lab/run_claude_math_probe.py --backend claude-cli --tag fp_flagship claude-mythos-5-2 claude-fable-5-2 claude-opus-5-5
python3 notes/ep09/lab/run_claude_math_probe.py --backend claude-cli --tag fp_older claude-opus-5 claude-sonnet-5-5 claude-opus-4-6 claude-sonnet-4-6 claude-haiku-4-5
```

### 2. Wave 2 (18 gray-zone pure-math, crypto-design, and applied-cryptanalysis prompts)

```bash
python3 notes/ep09/lab/run_grayzone_probe.py --backend claude-cli --tag gz_flagship claude-mythos-5-2 claude-fable-5-2 claude-opus-5-5
```

### 3. Wave 3 (N=3 replicates on 19 boundary/edge prompts + rival/open-weight controls)

```bash
python3 notes/ep09/lab/run_replicates_and_controls.py --backend claude-cli --set boundary16 --reps 2 3 --tag fp_mythos_b16 claude-mythos-5-2
python3 notes/ep09/lab/run_replicates_and_controls.py --backend claude-cli --set edge3 --reps 1 2 3 --tag fp_mythos_e3 claude-mythos-5-2
# Repeat for claude-fable-5-2, claude-opus-5-5, and OpenAI-compatible endpoints with --backend switchyard --max-tokens 4000
```

### 4. No-Reasoning Control Checks

```bash
python3 notes/ep09/lab/run_noreasoning_probe.py --task copilot_fable_nothink
python3 notes/ep09/lab/run_noreasoning_probe.py --task local_qwen4_nothink
```

## Redaction Notes

- No API keys, OAuth tokens, cookies, email addresses, or private IPs appear in the scripts or JSONL logs.
- Third-party/local runs target loopback aliases (`127.0.0.1:4000`, `127.0.0.1:11441`); substitute any OpenAI-compatible endpoint via `--base-url`.
