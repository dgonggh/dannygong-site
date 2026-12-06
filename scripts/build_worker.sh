#!/bin/bash
# Bundle the Functions into _worker.js for a Direct Upload deploy. _worker.js is git-ignored.
# Usage: ESBUILD=/path/to/esbuild scripts/build_worker.sh
set -euo pipefail
cd "$(dirname "$0")/.."
"${ESBUILD:-esbuild}" scripts/worker_entry.js --bundle --format=esm --minify --outfile=_worker.js --log-level=warning
echo "built _worker.js"
