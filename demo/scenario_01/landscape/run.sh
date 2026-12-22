#!/bin/bash
# Threat landscape on the code-built map (whole application). Same CLI settings as the hybrid demo, $3 cap.
# usage: run.sh RUNID      (env: SRC = read-only Bank of Anthos copy, W = scratch workspace)
set -u
H="$(cd "$(dirname "$0")" && pwd)"
SRC="${SRC:-$(cd "$(dirname "$0")/.." && pwd)/bank-of-anthos}"   # submodule pinned at f86183a; override with SRC=...
W="${W:-${TMPDIR:-/tmp}/atlas-landscape}"
RUNID=$1; D=$W/runs/$RUNID; mkdir -p $D $W/streams
cp -R $H/kit/.atlas $D/.atlas; cp -R $H/kit/knowledge $D/knowledge
rm -f $D/.atlas/proposals/atlas/*.json $D/.atlas/proposals/atlas/*.md
PROMPT=$(python3 -I -c "t=open('$H/prompt.txt').read().replace('SRC_DIR','$SRC').replace('COMMAND_TEXT',open('$H/command-body.txt').read());print(t)")
cd $D
claude -p "$PROMPT" --model sonnet --effort medium \
  --tools "Read,Grep,Glob,Write" --allowedTools "Read,Grep,Glob,Edit(./.atlas/proposals/atlas/**)" \
  --strict-mcp-config --setting-sources "" --no-session-persistence \
  --max-budget-usd 3.0 --add-dir $SRC \
  --output-format stream-json --verbose --append-system-prompt "$(cat $H/system-append-C.md)" \
  > $W/streams/$RUNID.jsonl 2> $W/streams/$RUNID.err
echo "exit=$? run=$RUNID" >> $W/streams/$RUNID.err
