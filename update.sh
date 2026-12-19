#!/usr/bin/env bash
# Mistral docs mirror — refresh exports, re-split pages, prune stale, report coverage.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 update.py "$@"
