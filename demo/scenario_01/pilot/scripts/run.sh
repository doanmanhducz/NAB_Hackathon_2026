#!/bin/bash
# usage: run.sh RUNID ARM(A|B|C) TASK(T1|T2|T3)
set -u
P=/private/tmp/claude-501/s/057895357315/scratchpad/pilot
RUNID=$1; ARM=$2; TASK=$3
D=$P/runs/$RUNID; mkdir -p $D
cp $P/inputs/common/requirement-$TASK.md $D/requirement.md
EXTRA=()
if [ "$ARM" = B ] || [ "$ARM" = C ]; then EXTRA=(--append-system-prompt "$(cat $P/inputs/armB/system-append.md)"); fi
if [ "$ARM" = C ]; then cp $P/inputs/armC/* $D/; fi
PROMPT=$(sed "s#SRC_DIR#$P/src#" $P/inputs/prompt.txt)
cd $D
claude -p "$PROMPT" --model sonnet --effort medium \
  --tools "Read,Grep,Glob" --allowedTools "Read,Grep,Glob" \
  --strict-mcp-config --setting-sources "" --no-session-persistence \
  --max-budget-usd 1.0 --add-dir $P/src \
  --output-format stream-json --verbose ${EXTRA[@]+"${EXTRA[@]}"} \
  > $P/streams/$RUNID.jsonl 2> $P/streams/$RUNID.err
echo "exit=$? run=$RUNID arm=$ARM task=$TASK" >> $P/streams/$RUNID.err
