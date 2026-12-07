"""BrickBench → Harbor adapter.

Source: github.com/kulits/BrickAgent at commit b3df55e (pinned). Everything a task contains comes from that
commit or from the published runs dataset (kulits/BrickBench-Runs, MIT), fetched once at generation time:

- instruction.md  = BrickAgent scripts/prompt.md rendered for the split (scripts/prompt.py), verbatim
- environment/    = BrickAgent's own Dockerfile plus its `src/brickagent` package (BrickAgent toolkit, bricknet,
                    LDraw parts, meshes, node viewer). Alt-Build tasks also get the inventory as BRICKAGENT_SET.
- tests/          = BrickAgent scripts/verify.py (Valid iff the rebuilt assembly passes collisions, stability and,
                    for Alt-Build, the stock); reward 1 or 0. VQA and ELO are external judges, not part of a task.
- solution/       = a published build from kulits/BrickBench-Runs for the same task (build.py, its modules, model.mpd).
"""
from __future__ import annotations

import json, os, shutil, subprocess, sys, tarfile, tempfile, urllib.request
from pathlib import Path

UPSTREAM = "https://github.com/kulits/BrickAgent"
UPSTREAM_COMMIT = "b3df55e36c669b22ef089b13db1ee841907d09b3"
RUNS_REV = "feecb33e7f2aa9d35e6e894c7333d44602c12ca0"
RUNS = f"https://huggingface.co/datasets/kulits/BrickBench-Runs/resolve/{RUNS_REV}"
SPLITS = ("model", "set", "alt-build")
DATASET_SPLIT = {"alt-build": "alt"}   # BrickBench split name → folder name in kulits/BrickBench-Runs
# Preference order for published oracle builds; the first system with a `valid` verdict for the task is used.
ORACLE_SYSTEMS = ["sol61", "opus55", "astra", "opus5", "glm", "deepseek", "gemini", "qwen", "luna", "muse"]
# Certified pins: (dataset split, task id) -> public build that passed the unchanged full verifier under stock Harbor
# after the first-preference build failed it. Provenance is written into each task.toml.
PINNED_ORACLE: dict[tuple[str, str], dict] = {
    # 2026-12-07: the first-preference (sol61) builds reproduced byte-for-byte but failed the unchanged verifier
    # (alt-046: 12 connected components, one unstable; set-015: 2, one unstable). The opus55 builds passed it
    # (alt-046 mpd 8eb2d12d..., set-015 mpd cb355bf4..., both byte-for-byte). Both replacements passed under stock Harbor 0.28.0.
    ("alt", "alt-046"): {"system": "opus55", "certified": "2026-12-07", "reason": "sol61 build unstable under verifier"},
    ("set", "set-015"): {"system": "opus55", "certified": "2026-12-07", "reason": "sol61 build unstable under verifier"},
}
ORG = "brickbench"   # no single owning organization: the benchmark name is the organization (naming rules)
# Reproducibility pins for what BrickAgent's Dockerfile leaves open (>= bricknet, unpinned numpy/scipy). Versions as
# resolved for the upstream image (python 3.14.7-slim-trixie, pybullet==3.2.7) on 2026-12-04.
PINS = {"bricknet": "bricknet==0.1.1", "numpy": "numpy==2.5.5", "scipy": "scipy==1.18.1"}

def fetch_upstream(cache_dir: Path) -> Path:
    """Return a checkout of BrickAgent at UPSTREAM_COMMIT (downloaded once into cache_dir)."""
    dest = cache_dir / f"BrickAgent-{UPSTREAM_COMMIT[:7]}"
    if (dest / "scripts" / "prompt.py").is_file():
        return dest
    cache_dir.mkdir(parents=True, exist_ok=True)
    archive = cache_dir / f"{UPSTREAM_COMMIT}.tar.gz"
    if not archive.is_file():
        urllib.request.urlretrieve(f"https://codeload.github.com/kulits/BrickAgent/tar.gz/{UPSTREAM_COMMIT}", archive)
    with tarfile.open(archive) as tf:
        root = tf.getmembers()[0].name.split("/")[0]
        tf.extractall(cache_dir, filter="data")
    (cache_dir / root).rename(dest)
    return dest

def published_builds(cache_dir: Path) -> dict[str, list[tuple[str, str, str, list[str]]]]:
    """task id → ordered list of (system, split, task, files) with a valid published verdict, best system first."""
    cache_dir = cache_dir / RUNS_REV
    parquet = cache_dir / "samples.parquet"
    if not parquet.is_file():
        cache_dir.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(f"{RUNS}/samples.parquet", parquet)
    import pyarrow.parquet as pq
    rows = pq.read_table(parquet).to_pylist()
    valid = [r for r in rows if r["verdict"] == "valid"]
    out: dict[str, list[tuple[str, str, str, list[str]]]] = {}
    for sysname in ORACLE_SYSTEMS:
        for r in valid:
            if r["model"] == sysname:
                out.setdefault(r["task"], []).append((sysname, r["split"], r["task"], list(r["files"] or [])))
    return out

def render_prompt(upstream: Path, prompt: str, split: str) -> str:
    """BrickBench's own rendering: `python scripts/prompt.py "$prompt" --split <split>`."""
    return subprocess.run([sys.executable, str(upstream / "scripts" / "prompt.py"), prompt, "--split", split],
                          capture_output=True, text=True, check=True).stdout

def download_oracle(cache_dir: Path, system: str, split: str, task: str, files: list[str]) -> list[Path]:
    """Fetch the published build's artifacts (*.py and model.mpd; `files` are dataset paths) into the cache."""
    d = cache_dir / RUNS_REV / "oracle" / system / split / task
    got = []
    for name in files:
        if not (name.endswith(".py") or name.endswith(".mpd")):
            continue
        f = d / Path(name).name
        if not f.is_file():
            d.mkdir(parents=True, exist_ok=True)
            urllib.request.urlretrieve(f"{RUNS}/{name}", f)
        got.append(f)
    return got

def write_task(task_dir: Path, *, split: str, task: dict, upstream: Path, oracle: list[Path], template: Path,
               agent_timeout_sec: float, verifier_timeout_sec: float, oracle_source: dict | None = None) -> None:
    task_id = task["id"]
    (task_dir / "environment").mkdir(parents=True)
    (task_dir / "solution").mkdir(); (task_dir / "tests").mkdir()
    # instruction: BrickBench's prompt, verbatim
    (task_dir / "instruction.md").write_text(render_prompt(upstream, task["prompt"], split))
    # environment: upstream Dockerfile + package; Alt-Build adds the inventory
    dockerfile = (upstream / "Dockerfile").read_text()
    dockerfile = dockerfile.replace('ARG BRICKNET="bricknet>=0.1.1"', f'ARG BRICKNET="{PINS["bricknet"]}"')
    dockerfile = dockerfile.replace('"${BRICKNET}" numpy scipy pybullet==3.2.7',
                                   f'"${{BRICKNET}}" {PINS["numpy"]} {PINS["scipy"]} pybullet==3.2.7')
    assert PINS["numpy"] in dockerfile and PINS["bricknet"] in dockerfile, "upstream Dockerfile changed"
    if split == "alt-build":
        shutil.copy(upstream / "benchmark" / "alt-build" / "inventory.json", task_dir / "environment" / "inventory.json")
        dockerfile += ("\n# BrickBench Alt-Build: the fixed set of parts (BRICKAGENT_SET), as in the BrickBench README.\n"
                       "COPY inventory.json /opt/brickagent/benchmark/alt-build/inventory.json\n"
                       "ENV BRICKAGENT_SET=/opt/brickagent/benchmark/alt-build/inventory.json\n")
    (task_dir / "environment" / "Dockerfile").write_text(dockerfile)
    shutil.copytree(upstream / "src" / "brickagent", task_dir / "environment" / "src" / "brickagent",
                    ignore=shutil.ignore_patterns("__pycache__"))
    # tests: upstream verify.py (and flatten.py, which it may import) → reward 1/0
    for name in ("verify.py", "flatten.py"):
        shutil.copy(upstream / "scripts" / name, task_dir / "tests" / name)
    # Stock Harbor starts a separate copy of the task image, restores /work,
    # and uploads tests/. Do not select a second, incomplete Docker build context.
    (task_dir / "tests" / "test.sh").write_text(
        "#!/bin/bash\n# BrickBench validity: BrickAgent scripts/verify.py on /work (rebuilds build.py; collisions,\n"
        "# stability; stock for Alt-Build). Valid ⇒ reward 1, else 0. VQA and ELO are external judges.\n"
        f"cd /work\npython /tests/verify.py /work --split {split} > /logs/verifier/verify.out 2>&1\n"
        "if [ $? -eq 0 ]; then echo 1 > /logs/verifier/reward.txt; else echo 0 > /logs/verifier/reward.txt; fi\n"
        "cp /work/verification.json /logs/verifier/ 2>/dev/null || true\nexit 0\n")
    # solution: the published build
    od = task_dir / "solution" / "oracle"
    for f in oracle:
        (od / f.name).parent.mkdir(parents=True, exist_ok=True); shutil.copy(f, od / f.name)
    (task_dir / "solution" / "solve.sh").write_text(
        "#!/bin/bash\n# Oracle: a published BrickBench build (kulits/BrickBench-Runs, MIT) copied into /work.\n"
        "set -e\nmkdir -p /work\ncp -r /solution/oracle/. /work/\necho \"oracle build in place\"\n")
    # task.toml from the template
    toml = (template / "task.toml").read_text()
    for key, val in (("{task_id}", task_id), ("{split}", split), ("{agent_timeout_sec}", str(agent_timeout_sec)),
                     ("{verifier_timeout_sec}", str(verifier_timeout_sec))):
        toml = toml.replace(key, val)
    if oracle_source:
        # provenance of the public build used as the oracle (never an edited MPD)
        toml = toml.rstrip("\n") + "\n\n[metadata.oracle_source]\n" + "".join(
            f'{k} = {json.dumps(v)}\n' for k, v in oracle_source.items())
    (task_dir / "task.toml").write_text(toml)

def generate(output_dir: Path, *, upstream: Path, cache_dir: Path, splits, task_ids, limit, overwrite, template: Path,
              agent_timeout_sec: float, verifier_timeout_sec: float) -> list[Path]:
    builds = published_builds(cache_dir)
    made = []
    for split in splits:
        tasks = json.loads((upstream / "benchmark" / split / "tasks.json").read_text())
        selected = [t for t in tasks if not task_ids or t["id"] in task_ids]
        selected = selected[:limit] if limit else selected
        for t in selected:
            task_dir = output_dir / t["id"]
            if task_dir.exists() and not overwrite:
                continue
            if task_dir.exists():
                shutil.rmtree(task_dir)
            ds_split = DATASET_SPLIT.get(split, split)
            cands = [c for c in (builds.get(t["id"]) or []) if c[1] == ds_split]
            if not cands:
                raise SystemExit(f"no published valid build for {t['id']} ({split}); cannot write an oracle")
            pin = PINNED_ORACLE.get((ds_split, t["id"]))
            chosen = next((c for c in cands if c[0] == pin["system"]), None) if pin else cands[0]
            if chosen is None:
                raise SystemExit(f"pinned oracle {pin['system']} for {t['id']} has no published valid build")
            oracle = download_oracle(cache_dir, *chosen)
            write_task(task_dir, split=split, task=t, upstream=upstream, oracle=oracle, template=template,
                       agent_timeout_sec=agent_timeout_sec, verifier_timeout_sec=verifier_timeout_sec,
                       oracle_source={"system": chosen[0], "runs_rev": RUNS_REV, "files": chosen[3], "pinned": bool(pin)})
            made.append(task_dir)
    return made
