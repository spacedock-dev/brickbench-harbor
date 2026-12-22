#!/bin/bash
# Oracle: a published BrickBench build (kulits/BrickBench-Runs, MIT) copied into /work.
set -e
mkdir -p /work
cp -r /solution/oracle/. /work/
echo "oracle build in place"
