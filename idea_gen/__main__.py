"""CLI: python -m idea_gen run --sessions 5 --domain any --out runs/<date>/"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import date

from .config import load_config
from .dedup import KilledList
from .generators import run_sessions


def _md_survivors(survivors) -> str:
    lines = ["# Survivors\n"]
    if not survivors:
        lines.append("none — every candidate was deduped, killed-list blocked, or gate-killed.\n")
        lines.append("That is a valid result. Change the angle (see config sampler / prompts/) "
                     "and re-run; do not lower the gates.\n")
    for s in survivors:
        c = s["candidate"]
        lines.append(f"## {c.name}\n")
        lines.append(f"- payer: {c.payer}\n- decision: {c.decision}\n"
                     f"- mechanism: {c.mechanism} | payer decision: {c.payer_decision}\n"
                     f"- price: ${c.price_per_month}/mo x {c.buyers} buyers"
                     f" = TAM ${c.tam():,.0f}/yr" if c.tam() else "- price/TAM: not stated\n"
                     f"- incumbent: {c.incumbent or 'NOT STATED'}\n"
                     f"- free alternative: {c.free_alternative or 'NOT STATED'}\n"
                     f"- data source: {c.data_source or 'NOT STATED'}\n"
                     f"- aha: {c.aha or 'NOT STATED'}\n"
                     f"- kill test: {c.kill_test or 'NOT STATED'}\n"
                     f"- gate score: {s['score']}/10 | Elo: {c.elo:.0f} "
                     f"| method: {s['method']} | session: {s['session']}\n")
    return "".join(lines)


def _md_killed(killed_log) -> str:
    lines = ["# Killed (with kill-plus-improve)\n"]
    for k in killed_log:
        lines.append(f"## {k['name']} — {k['verdict']}\n")
        lines.append(f"- kill reason: {k['kill_reason']}\n")
        if k.get("improved_version"):
            lines.append(f"- improved version: {k['improved_version']}\n")
        if k.get("improved_child"):
            lines.append(f"- improved child queued: {k['improved_child']}\n")
        lines.append(f"- method: {k.get('method')} | session: {k.get('session')}\n")
    if not killed_log:
        lines.append("none killed.\n")
    return "".join(lines)


def cmd_run(args) -> int:
    cfg = load_config(args.config)
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    killed_path = os.path.join(root, cfg["killed_list_path"])
    killed = KilledList(killed_path)
    out = args.out or os.path.join(root, "runs", date.today().isoformat())
    os.makedirs(out, exist_ok=True)
    survivors, killed_log, archive, stats = run_sessions(
        cfg, args.sessions, args.domain, args.backend, killed, seed=args.seed)
    with open(os.path.join(out, "survivors.md"), "w", encoding="utf-8") as f:
        f.write(_md_survivors(survivors))
    with open(os.path.join(out, "killed.md"), "w", encoding="utf-8") as f:
        f.write(_md_killed(killed_log))
    archive.save(os.path.join(out, "archive.json"))
    archive.save_sqlite(os.path.join(out, "archive.sqlite"))
    summary = {"date": date.today().isoformat(), "domain": args.domain,
               "backend": args.backend, "sessions": args.sessions,
               "stats": stats, "survivors": len(survivors),
               "killed": len(killed_log), "qd_score": archive.qd_score(),
               "coverage": archive.coverage(),
               "killed_list_entries": len(killed.entries)}
    json.dump(summary, open(os.path.join(out, "summary.json"), "w"), indent=1)
    print(f"generated={stats['generated']} deduped={stats['deduped']} "
          f"killed_list_blocked={stats['killed_list_blocked']} "
          f"gate_killed={stats['gate_killed']} survivors={len(survivors)} "
          f"qd_score={archive.qd_score():.1f} coverage={archive.coverage():.0%}")
    print(f"out: {out}")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="idea_gen")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="run generation sessions")
    r.add_argument("--sessions", type=int, default=5)
    r.add_argument("--domain", default="any")
    r.add_argument("--backend", default=None,
                   help="stub (default) | openai | anthropic | local")
    r.add_argument("--out", default=None)
    r.add_argument("--config", default=None)
    r.add_argument("--seed", type=int, default=0)
    r.set_defaults(fn=cmd_run)
    args = p.parse_args(argv)
    if args.cmd == "run" and args.backend is None:
        args.backend = load_config(args.config)["backends"]["default"]
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
