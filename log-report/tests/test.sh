#!/bin/bash
# Harbor runs this inside the container to grade the trial.
#
# It must report the result to Harbor's verifier directory:
#   - /logs/verifier/reward.txt : "1" on pass, "0" on fail (what Harbor reads)
#   - /logs/verifier/ctrf.json  : structured test report (CTRF)
# (The old version wrote /app/reward.txt, which Harbor never reads.)

set -uo pipefail

mkdir -p /logs/verifier

# pytest and pytest-json-ctrf are baked into the environment image.
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
_EXIT_CODE=$?

if [ "$_EXIT_CODE" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit "$_EXIT_CODE"
