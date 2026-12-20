#!/bin/bash
# usage: run.sh RUNID ARM(A|D|C) TASK(T1|T3)
set -u
REPO="${REPO:-$(cd "$(dirname "$0")/../../../.." && pwd)}"   # repository root; override with REPO=...
P2="${P2:-/private/tmp/claude-501/s/057895357315/scratchpad/pilot2}"   # scratch workspace; override with P2=...
SRC="${SRC:-/private/tmp/claude-501/s/057895357315/scratchpad/pilot/src}"   # read-only Bank of Anthos copy; override with SRC=...
RUNID=$1; ARM=$2; TASK=$3
D=$P2/runs/$RUNID; mkdir -p $D
cp $P2/inputs/requirement-$TASK.md $D/requirement.md
TOOLS="Read,Grep,Glob"; ALLOWED="Read,Grep,Glob"; EXTRA=()
if [ "$ARM" = D ] || [ "$ARM" = C ]; then cp $P2/inputs/domain-pack.md $D/; fi
if [ "$ARM" = C ]; then
  cp -R $REPO/demo/scenario_01/target-repo-kit/.atlas $D/.atlas
  rm -f $D/.atlas/proposals/atlas/*.json $D/.atlas/proposals/atlas/*.md
  mkdir -p $D/knowledge/static/history-export-h0.1 && cp $P2/inputs/domain-pack.md $D/knowledge/static/history-export-h0.1/domain-pack.md && rm -f $D/domain-pack.md
  TOOLS="Read,Grep,Glob,Write"; ALLOWED="Read,Grep,Glob,Edit(./.atlas/proposals/atlas/**)"   # the CLI applies Edit(...) rules to the Write tool; Write(...) rules did not match (smoke run q00, denied)
  EXTRA=(--append-system-prompt "$(cat $P2/inputs/system-append-C.md)")
  PROMPT=$(python3 -I -c "import sys;t=open('$P2/inputs/prompt-C.txt').read().replace('SRC_DIR','$SRC').replace('COMMAND_TEXT',open('$P2/inputs/command-body.txt').read());print(t)")
else
  PROMPT=$(sed "s#SRC_DIR#$SRC#" $P2/inputs/prompt-AD.txt)
fi
cd $D
claude -p "$PROMPT" --model sonnet --effort medium \
  --tools "$TOOLS" --allowedTools "$ALLOWED" \
  --strict-mcp-config --setting-sources "" --no-session-persistence \
  --max-budget-usd 1.0 --add-dir $SRC \
  --output-format stream-json --verbose ${EXTRA[@]+"${EXTRA[@]}"} \
  > $P2/streams/$RUNID.jsonl 2> $P2/streams/$RUNID.err
echo "exit=$? run=$RUNID arm=$ARM task=$TASK" >> $P2/streams/$RUNID.err
