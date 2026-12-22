# BrickBench for Harbor

Run the 300 BrickBench tasks (100 Model, 100 Set, 100 Alt-Build) with stock **Harbor 0.28.0**. Run the commands below from the root of a fresh clone. You need Linux, `uv`, Docker Engine with Compose and buildx, and network access to fetch the public inputs and build the first image. No model key is needed for the oracle. A full Set build may contain 4,000 pieces.

## 1. Install

```sh
uv sync --locked --python 3.12
uv run --locked harbor --version
docker compose version
docker buildx version
```

The 300 generated tasks are in `tasks/`. The first image build can take several minutes. Job outputs do not belong in Git.

## 2. Run the oracle and read its result

Start with one task to check Docker, the oracle and the **separate verifier** end to end:

```sh
uv run --locked harbor run -p tasks/model-001 -a oracle --job-name oracle-smoke
uv run --locked python -m json.tool jobs/oracle-smoke/result.json
cat jobs/oracle-smoke/*/verifier/reward.txt
```

An individual valid trial has reward `1` (or `1.0`); a job exiting is not itself a pass. For all three splits in one job, run:

```sh
uv run --locked harbor run -c configs/oracle.yaml --job-name oracle-all
uv run --locked python scripts/check_oracle.py jobs/oracle-all
```

The checker reads the trial results and verifier reports and exits successfully only for **100/100 Model, 100/100 Set and 100/100 Alt-Build** with no duplicate tasks. These are pass criteria, not precomputed scores. The job uses two concurrent trials and zero retries. Use a fresh job name if repeating a run.

## 3. Run an agent

Set the API key for your model in the shell, for example `ANTHROPIC_API_KEY` or `OPENAI_API_KEY`. This command calls a paid model:

```sh
uv run --locked harbor run -p tasks/model-001 -a claude-code -m anthropic/claude-opus-5-5 --ak reasoning_effort=high --ak max_turns=300
```

Use `-a codex -m openai/gpt-6.1-sol --ak reasoning_effort=high` for Codex, which has no turn limit in Harbor 0.28.0. Use `-p tasks` to run all 300 tasks. Add `--print-config` to see the configuration without a model call.

## Generate the tasks again

The tasks are generator output. Do not edit them by hand. To compare a new copy with `tasks/`:

```sh
uv run --locked brickbench-generate --output-dir datasets/brickbench
diff -r datasets/brickbench tasks
sha256sum -c --quiet SHA256SUMS
```

The generator downloads the pinned public inputs into `~/.cache/brickbench-adapter`.

## What is scored?

Task prompts, runtime and unmodified `scripts/verify.py` come from `kulits/BrickAgent` at `b3df55e36c669b22ef089b13db1ee841907d09b3`. Oracle solutions are published valid builds from `kulits/BrickBench-Runs` at `feecb33e7f2aa9d35e6e894c7333d44602c12ca0`. The adapter downloads only the build sources and MPDs for solutions. Harbor hands `/work` to a separate verifier container, which runs the upstream split-specific check, including the fixed inventory for Alt-Build. `verify.py` imports `/work/build.py` and calls its `build()` function. It applies the physical and split-specific checks to **that rebuilt assembly**, not to geometry parsed from the submitted `model.mpd`. It also reads the submitted MPD and reports whether the rebuilt export matches, but a mismatch is not by itself a failing verdict in this upstream revision.

For visual scores, use the authors' pinned scripts: [`judge.py`](https://github.com/kulits/BrickAgent/blob/b3df55e36c669b22ef089b13db1ee841907d09b3/scripts/judge.py) for pairwise image judgments, [`vqa.py`](https://github.com/kulits/BrickAgent/blob/b3df55e36c669b22ef089b13db1ee841907d09b3/scripts/vqa.py) for visual question answering, and [`elo.py`](https://github.com/kulits/BrickAgent/blob/b3df55e36c669b22ef089b13db1ee841907d09b3/scripts/elo.py) to fit ratings from pairwise judgments. None is run by the Harbor validity verifier.

## License

MIT. The benchmark, the tasks and the toolkit are the work of Peter Kulits and the other [BrickBench](https://brickben.ch) authors, from [BrickAgent](https://github.com/kulits/BrickAgent) and [BrickBench-Runs](https://huggingface.co/datasets/kulits/BrickBench-Runs), both MIT; this repository adds only the Harbor adapter.
