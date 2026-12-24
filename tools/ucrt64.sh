# Source from the Git Bash runners to find CMake, Ninja and the simulator DLLs.
# [TESTED: 2026-12-24 · testcases/reports/2026-12-24_windows_runners.md] Keep an already configured PATH on other installations.
ucrt_bin=/f/_devtools/msys64/ucrt64/bin
if [ -d "$ucrt_bin" ]; then
  export PATH="$ucrt_bin:$PATH"
fi
