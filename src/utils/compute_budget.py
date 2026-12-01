"""Token, cost and time estimate for the synthetic chats, from the usage field of the generation log.

Every log record holds the API usage of one request (accepted or rejected), so
"tokens per accepted chat" below already includes the cost of retries.

Usage:
    python -X utf8 -m src.utils.compute_budget
    python -X utf8 -m src.utils.compute_budget --run-id 20261201T132244Z --targets 6000 7500 8000
"""

from __future__ import annotations

import argparse
from datetime import datetime

from src.utils.log import read_log

LOG_PATH = "results/experiment_logs/generation_log.jsonl"


def run_stats(records: list[dict]) -> list[dict]:
    """One row per run_id: requests, accepted chats, tokens, requests per minute."""
    runs: dict[str, list[dict]] = {}
    for r in records:
        runs.setdefault(r.get("run_id", "unknown"), []).append(r)
    rows = []
    for run_id, rs in runs.items():
        usage = [r.get("usage") or {} for r in rs]
        times = [datetime.fromisoformat(r["ts"]) for r in rs]
        minutes = (max(times) - min(times)).total_seconds() / 60
        rows.append({
            "run_id": run_id,
            "configs": len({r["config_id"] for r in rs}),
            "requests": len(rs),
            "accepted": sum(1 for r in rs if not r.get("reject_reasons")),
            "input": sum(u.get("input_tokens", 0) for u in usage),
            "output": sum(u.get("output_tokens", 0) for u in usage),
            "reasoning": sum((u.get("details") or {}).get("reasoning_tokens", 0) for u in usage),
            "req_per_min": len(rs) / minutes if minutes > 0 else float("nan"),
        })
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--log", default=LOG_PATH)
    ap.add_argument("--run-id", default=None, help="run to project from (default: last run in the log)")
    ap.add_argument("--targets", type=int, nargs="+", default=[6000, 7500, 8000],
                    help="numbers of accepted chats to estimate")
    ap.add_argument("--price-in", type=float, default=0.25, help="USD per 1M input tokens")
    ap.add_argument("--price-out", type=float, default=2.00, help="USD per 1M output tokens")
    ap.add_argument("--rpm", type=float, default=20, help="requests per minute (MAX_REQUESTS_PER_MINUTE)")
    args = ap.parse_args()

    rows = run_stats(read_log(args.log))
    cost = lambda i, o: i / 1e6 * args.price_in + o / 1e6 * args.price_out

    print("| run_id | configs | requests | accepted | input | output | reasoning | in/acc | out/acc | req/min |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        acc = max(r["accepted"], 1)
        print(f"| {r['run_id']} | {r['configs']} | {r['requests']} | {r['accepted']} | {r['input']:,} | "
              f"{r['output']:,} | {r['reasoning']:,} | {r['input'] / acc:,.0f} | {r['output'] / acc:,.0f} | "
              f"{r['req_per_min']:.1f} |")
    tot_in, tot_out = sum(r["input"] for r in rows), sum(r["output"] for r in rows)
    print(f"\nAll runs so far: {sum(r['requests'] for r in rows)} requests, input {tot_in:,}, "
          f"output {tot_out:,} -> ${cost(tot_in, tot_out):.2f}")

    base = next((r for r in rows if r["run_id"] == args.run_id), rows[-1])
    acc = base["accepted"]
    per_in, per_out, per_req = base["input"] / acc, base["output"] / acc, base["requests"] / acc
    print(f"\nProjection from run {base['run_id']}: per accepted chat {per_in:,.0f} in / {per_out:,.0f} out, "
          f"{per_req:.3f} requests; prices ${args.price_in}/1M in, ${args.price_out}/1M out, {args.rpm:g} req/min")
    print("| accepted chats | requests | input tokens | output tokens | cost (USD) | API time (h) |")
    print("|---|---|---|---|---|---|")
    for n in args.targets:
        i, o, q = n * per_in, n * per_out, n * per_req
        print(f"| {n:,} | {q:,.0f} | {i / 1e6:.2f}M | {o / 1e6:.2f}M | {cost(i, o):.2f} | {q / args.rpm / 60:.1f} |")


if __name__ == "__main__":
    main()
