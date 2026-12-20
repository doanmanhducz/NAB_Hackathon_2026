#!/bin/bash
# Rebuild demo/scenario_01/atlas-artifact from the code-built kit and the chosen /atlas proposals. Deterministic, no model.
# usage: build_artifact.sh SRC_ROOT LANDSCAPE_PROPOSAL.json
set -eu
cd "$(dirname "$0")/.."
SRC=$1; PROP=$2; A=atlas-artifact
rm -rf $A && mkdir -p $A/.atlas/revisions $A/.atlas/proposals/atlas $A/knowledge
cp -R landscape/kit/knowledge/static $A/knowledge/
for r in boa-f86183a-c0 boa-f86183a-c1; do
  mkdir -p $A/.atlas/revisions/$r && cp -R landscape/kit/.atlas/revisions/$r/graph $A/.atlas/revisions/$r/
  python3 -I -c "import json;m=json.load(open('landscape/kit/.atlas/revisions/$r/manifest.json'));[m.pop(k,None) for k in ('revision_files','graph_sha256')];json.dump(m,open('$A/.atlas/revisions/$r/manifest.json','w'),indent=1)"
done
python3 -I tools/atlas_writer.py snapshot $A/knowledge history-export-h0.1
python3 -I tools/atlas_writer.py seal $A/.atlas boa-f86183a-c0 $SRC landscape/events/c0.json
python3 -I tools/atlas_writer.py seal $A/.atlas boa-f86183a-c1 $SRC landscape/events/c1.json
cp $PROP $A/.atlas/proposals/atlas/boa-threat-landscape-p1.json
python3 -I tools/atlas_writer.py promote $A/.atlas $A/.atlas/proposals/atlas/boa-threat-landscape-p1.json boa-f86183a-c2 $SRC landscape/events/c2.json
