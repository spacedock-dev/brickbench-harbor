#!/bin/bash
# BrickBench validity: BrickAgent scripts/verify.py on /work (rebuilds build.py; collisions,
# stability; stock for Alt-Build). Valid ⇒ reward 1, else 0. VQA and ELO are external judges.
cd /work
python /tests/verify.py /work --split alt-build > /logs/verifier/verify.out 2>&1
if [ $? -eq 0 ]; then echo 1 > /logs/verifier/reward.txt; else echo 0 > /logs/verifier/reward.txt; fi
cp /work/verification.json /logs/verifier/ 2>/dev/null || true
exit 0
