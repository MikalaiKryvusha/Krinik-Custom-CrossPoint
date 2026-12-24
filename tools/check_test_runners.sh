#!/bin/sh
# sh tools/check_test_runners.sh — exercise sim_run.sh only in a disposable tree.
# [TESTED: 2026-12-24 · testcases/reports/2026-12-24_windows_runners.md] Never pass the unsafe cases to a checkout containing real QA data.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$root/.tmp"
box=$(mktemp -d "$root/.tmp/runner-check.XXXXXXXX")
trap 'rm -rf -- "$box"' EXIT
mkdir -p "$box/tools" "$box/qa_runs/sd_template" "$box/qa_runs/evidence" "$box/firmware"
cp "$root/tools/sim_run.sh" "$root/tools/ucrt64.sh" "$root/tools/sim_pages.sh" "$box/tools/"
cd "$box"
touch qa_runs/sd_template/sentinel qa_runs/evidence/sentinel
export SIM_ENV=missing KEEP_BMP=1
unset FW_DIR SD_TEMPLATE SIM_PAGE_SPINE
expect_exit() {
  want=$1
  shift
  code=0
  "$@" || code=$?
  if [ "$code" != "$want" ]; then
    echo "expected $want, got $code from $*" >&2
    exit 1
  fi
}
expect_exit 2 sh tools/sim_run.sh
for name in '' '.' '..' '../outside' 'sub/run' 'sub\run' 'sd_template' 'evidence'; do
  expect_exit 2 sh tools/sim_run.sh "$name" '1:QUIT' ''
  test -f qa_runs/sd_template/sentinel
  test -f qa_runs/evidence/sentinel
done
expect_exit 2 sh tools/sim_run.sh timing '200:UP;100:QUIT' ''
test ! -e qa_runs/timing
expect_exit 127 sh tools/sim_run.sh run-01 '200:WAIT:Home;100:QUIT' ''
touch qa_runs/run-01/sd/stale
export SD_TEMPLATE=run-01/sd
expect_exit 2 sh tools/sim_run.sh run-01 '1:QUIT' ''
test -f qa_runs/run-01/sd/stale
mkdir qa_runs/run-01/sd/nested
touch qa_runs/run-01/sd/nested/sentinel
export SD_TEMPLATE=run-01/sd/nested
expect_exit 2 sh tools/sim_run.sh run-01 '1:QUIT' ''
test -f qa_runs/run-01/sd/nested/sentinel
unset SD_TEMPLATE
expect_exit 127 sh tools/sim_run.sh run-01 '1:QUIT' ''
test -f qa_runs/run-01/sd/sentinel
test ! -e qa_runs/run-01/sd/stale
mkdir -p card/.crosspoint/epub_1
echo original >card/geb.epub
echo backup >card/.geb.epub.keep
echo saved >card/.crosspoint/epub_1/progress.bin
echo substitute >other.epub
export CARD=card BOOK=other.epub
expect_exit 127 sh tools/sim_pages.sh pages 1 1
test "$(cat card/geb.epub)" = original
test "$(cat card/.geb.epub.keep)" = backup
test "$(cat card/.crosspoint/epub_1/progress.bin)" = saved
test "$(cat qa_runs/pages/sd/geb.epub)" = substitute
export CARD=qa_runs/pages/sd
expect_exit 2 sh tools/sim_pages.sh pages 1 1
test -f qa_runs/pages/sd/geb.epub
export CARD=card BOOK=qa_runs/pages/sd/geb.epub
expect_exit 2 sh tools/sim_pages.sh pages 1 1
test "$(cat "$BOOK")" = substitute
echo 'runner checks passed'
