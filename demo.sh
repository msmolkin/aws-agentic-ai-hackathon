#!/usr/bin/env bash
set -euo pipefail

# Stage demo for AegisGraph: run review and a checkpoint-grounded ask as separate processes.
# Assumes memory has already been loaded (uv run python aegis.py load).
# Optional: ENV_FILE=.env.novita ./demo.sh to run against a Novita-configured environment.

if [ -n "${ENV_FILE:-}" ]; then
  export COGNEE_ENV_FILE="$ENV_FILE"
fi

echo "=== AegisGraph demo: review (memory-backed) ==="
uv run python aegis.py review data/pr_1042_payment_retry.diff

echo
echo "=== AegisGraph demo: ask (checkpoint memory) ==="
uv run python aegis.py ask --datasets checkpoints "Why did AegisGraph switch from one flat dataset to separate datasets, and which Entire checkpoint shows that decision?"
