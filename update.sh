#!/usr/bin/env bash
# Mistral docs mirror — refresh root exports, re-split pages, prune stale.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 update.py "$@"
