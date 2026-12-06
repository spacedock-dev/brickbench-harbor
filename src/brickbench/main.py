"""CLI: uv run python -m brickbench.main --output-dir <path> [--splits ...] [--task-ids a,b] [--limit N] [--overwrite]"""
import argparse, os
from pathlib import Path
from brickbench.adapter import SPLITS, UPSTREAM_COMMIT, fetch_upstream, generate

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output-dir", required=True)
    ap.add_argument("--splits", default=",".join(SPLITS), help="comma-separated subset of model,set,alt-build")
    ap.add_argument("--task-ids", default=None, help="comma-separated upstream ids, e.g. model-001,alt-003")
    ap.add_argument("--limit", type=int, default=None, help="tasks per split")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--upstream-dir", default=None, help="checkout of kulits/BrickAgent (default: download the pinned commit)")
    ap.add_argument("--cache-dir", default=os.path.expanduser("~/.cache/brickbench-adapter"))
    ap.add_argument("--agent-timeout-sec", type=float, default=7200.0)
    ap.add_argument("--verifier-timeout-sec", type=float, default=900.0)
    a = ap.parse_args()
    cache = Path(a.cache_dir); template = Path(__file__).resolve().parent / "task-template"
    upstream = Path(a.upstream_dir) if a.upstream_dir else fetch_upstream(cache)
    made = generate(Path(a.output_dir), upstream=upstream, cache_dir=cache, splits=a.splits.split(","),
                    task_ids=set(a.task_ids.split(",")) if a.task_ids else None, limit=a.limit, overwrite=a.overwrite,
                    template=template, agent_timeout_sec=a.agent_timeout_sec, verifier_timeout_sec=a.verifier_timeout_sec)
    print(f"BrickAgent@{UPSTREAM_COMMIT[:7]}: wrote {len(made)} task dirs under {a.output_dir}")
    for d in made: print(" ", d)

if __name__ == "__main__":
    main()
