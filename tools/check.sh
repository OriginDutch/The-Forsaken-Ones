#!/bin/bash
# One command: build the game, make the test copy, run every test. Usage: tools/check.sh [quick]
# quick skips the slow regression run (s6). Needs node with playwright (NODE_PATH) and python3 with Pillow and OpenCV.
set -u
cd "$(dirname "$0")/.."
python3 tools/build.py || exit 1
python3 tools/preview.py
cd tests
T="s7_windows s8_systems s9_inventory s10_skills s11_skills2 s12_pad s13_body"
[ "${1:-}" != quick ] && T="s6 $T"
fail=0
for t in $T; do
  out=$(timeout 590 node $t.js 2>&1); n_ok=$(grep -c '^ok' <<<"$out"); n_fail=$(grep -c '^FAIL\|Error' <<<"$out")
  [ "$t" = s6 ] && { tail -1 <<<"$out" | grep -q 'errors 0' && n_fail=0 || n_fail=1; }
  printf '%-14s %3s ok  %s\n' "$t" "$n_ok" "$([ "$n_fail" = 0 ] && echo green || echo "$n_fail FAILED")"
  [ "$n_fail" = 0 ] || { fail=1; grep '^FAIL' <<<"$out" | head -5; }
done
exit $fail
