#!/bin/sh
# POSIX entry point: callable directly, with sh/bash/zsh, or from an AI skill.
set -eu
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
ROOT=$(dirname -- "$SCRIPT_DIR")
if ! command -v node >/dev/null 2>&1; then
    printf '%s\n' 'webpdf: Node.js >=22 is required.' >&2
    exit 1
fi
if [ "${1-}" = "--setup" ]; then
    shift
    if [ "$#" -ne 0 ]; then
        printf '%s\n' 'Usage: webpdf.sh --setup' >&2
        exit 2
    fi
    npm --prefix "$ROOT" install --no-audit --no-fund
    exec node "$ROOT/node_modules/playwright/cli.js" install chromium
fi
exec node "$SCRIPT_DIR/webpdf.mjs" "$@"
