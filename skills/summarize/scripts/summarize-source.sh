#!/usr/bin/env bash
set -euo pipefail

if [[ $# -eq 0 ]]; then
  printf '%s\n' 'Usage: summarize-source.sh <source> [installed summarize CLI options]' >&2
  exit 2
fi
if [[ ${1:-} == --wrapper-help ]]; then
  printf '%s\n' 'Delegates to an installed summarize CLI using inherited environment only.'
  exit 0
fi
summary_bin=${SUMMARIZE_BIN:-}
if [[ -z "$summary_bin" ]]; then
  summary_bin=$(command -v summarize || true)
fi
if [[ -z "$summary_bin" || ! -x "$summary_bin" ]]; then
  printf '%s\n' 'An installed summarize executable is required. No credentials or files were loaded.' >&2
  exit 127
fi
if "$summary_bin" "$@"; then
  exit 0
else
  summary_exit=$?
  printf 'Summarize failed (exit %s).\n' "$summary_exit" >&2
  exit "$summary_exit"
fi
