#!/bin/bash
# Export feature /atlas run that starts from the published threat-landscape revision (atlas-artifact). $1 cap.
# usage: run-feature.sh RUNID      (env: SRC = read-only Bank of Anthos copy, W = scratch workspace)
set -u
H="$(cd "$(dirname "$0")" && pwd)"
SRC="${SRC:-$(cd "$(dirname "$0")/.." && pwd)/bank-of-anthos}"   # submodule pinned at f86183a; override with SRC=...
W="${W:-${TMPDIR:-/tmp}/atlas-landscape}"
RUNID=$1; D=$W/runs/$RUNID; rm -rf $D; mkdir -p $D $W/streams
cp $H/../hybrid/requirement-T1.md $D/requirement.md
cp -R $H/../atlas-artifact/.atlas $D/.atlas; cp -R $H/../atlas-artifact/knowledge $D/knowledge
PROMPT=$(python3 -I -c "t=open('$H/../hybrid/prompt-C.txt').read().replace('SRC_DIR','$SRC').replace('COMMAND_TEXT',open('$H/feature-command.txt').read());print(t)")
cd $D
claude -p "$PROMPT" --model sonnet --effort medium \
  --tools "Read,Grep,Glob,Write" --allowedTools "Read,Grep,Glob,Edit(./.atlas/proposals/atlas/**)" \
  --strict-mcp-config --setting-sources "" --no-session-persistence \
  --max-budget-usd 1.0 --add-dir $SRC \
  --output-format stream-json --verbose --append-system-prompt "$(cat $H/system-append-C.md)" \
  > $W/streams/$RUNID.jsonl 2> $W/streams/$RUNID.err
echo "exit=$? run=$RUNID" >> $W/streams/$RUNID.err
