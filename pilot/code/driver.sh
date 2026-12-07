#!/bin/bash
# Unattended driver: finish run1, then run2 (same model/prompts), then commit+push. Idempotent: safe to restart any time.
P=/mnt/project-files/pilot; R=/home/user/japan-epidemics-climate
export PILOT_BUDGET_USD=12
n_done() { [ -f $1/records.jsonl ] && wc -l < $1/records.jsonl || echo 0; }
for run in run1 run2; do
  for attempt in 1 2 3; do
    [ "$(n_done $P/$run)" -ge 1206 ] && break
    python3 -I $P/code/run_pipeline.py $P/$run anthropic/claude-haiku-5.5 10 >> /tmp/$run.log 2>&1
    grep -q "USD reached" /tmp/$run.log && { echo "budget stop" >> /tmp/driver.log; exit 1; }
  done
  echo "$(date -u) $run entries $(n_done $P/$run)" >> /tmp/driver.log
  cd $R && python3 -I sync.py && git add -A && git commit -q -m "Pilot $run finished: $(n_done $P/$run) entries processed (Haiku 5.5, C/C-CTL + D)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01G56kdF1sW5btdNk8JndVW1" && git -c push.negotiate=true push -q >> /tmp/driver.log 2>&1
done
echo "$(date -u) ALL DONE" >> /tmp/driver.log
