#!/usr/bin/env bash
# Compiles every solution without linking it, and names the files nothing here
# can check. Needs g++ 11 or newer.
set -u
cd "$(dirname "$0")/.." || exit 1
export PCH
PCH=$(mktemp -d)
trap 'rm -rf "$PCH"' EXIT

# Almost every solution includes <bits/stdc++.h>, and reading it is most of the
# work, so it is compiled once and shared.
mkdir "$PCH/bits"
echo '#include_next <bits/stdc++.h>' > "$PCH/bits/stdc++.h"
g++ -std=c++17 -w -x c++-header "$PCH/bits/stdc++.h" -o "$PCH/bits/stdc++.h.gch" || exit 1
cp templates/leetcode-prelude.h "$PCH/leetcode.h"
g++ -std=c++20 -x c++-header "$PCH/leetcode.h" -o "$PCH/leetcode.h.gch" || exit 1

check() {
  local out
  case "$1" in
    # LeetCode takes a class with no includes and no main.
    LeetCode/*.cpp) out=$(g++ -std=c++20 -include "$PCH/leetcode.h" -fsyntax-only "$1" 2>&1) ;;
    *.cpp) out=$(g++ -std=c++17 -I "$PCH" -fsyntax-only "$1" 2>&1) ;;
    *.c) out=$(gcc -std=c11 -fsyntax-only "$1" 2>&1) ;;
    *.sh) out=$(bash -n "$1" 2>&1) ;;
    *) echo "no compiler for $1"; return 0 ;;
  esac || { printf 'FAIL %s\n%s\n' "$1" "$out"; return 1; }
  echo "ok $1"
}
export -f check

find CodeForces HackerRank LeetCode templates -type f \
    ! -name '*.png' ! -name '*.md' ! -name 'leetcode-prelude.h' -print0 |
  xargs -0 -P "$(nproc)" -I{} bash -c 'check "$1"' _ {} > "$PCH/log"
result=$?

grep -v '^ok ' "$PCH/log"
echo "$(grep -c '^ok ' "$PCH/log") files compile"
[ "$result" -eq 0 ]
