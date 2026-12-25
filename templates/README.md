# Templates

| File | Use for |
|:-----|:--------|
| [`codeforces.cpp`](codeforces.cpp) | Every Codeforces problem. Fast I/O, aliases, multi-test loop, debug macro. |
| [`hackerrank.cpp`](hackerrank.cpp) | HackerRank, which hands you a function signature rather than stdin. |
| [`leetcode.cpp`](leetcode.cpp) | LeetCode, which links a class against its own driver. |
| [`leetcode-prelude.h`](leetcode-prelude.h) | Compiling a LeetCode solution on your own machine. |

Copy the file into the problem, delete what you do not need.

## What actually matters

1. `ios_base::sync_with_stdio(false); cin.tie(nullptr);` fixes most timeouts on
   Codeforces and HackerRank. The only rule after it is not to mix `cin` with
   `scanf`.
2. Never `endl` in a loop. It flushes; `'\n'` does not.
3. If it still times out, the complexity is wrong. Nothing below fixes that.

Everything past this point is a smaller effect than any of those three.

## Codeforces judge

```
g++ -Wall -Wextra -Wconversion -static -DONLINE_JUDGE
    -Wl,--stack=268435456 -O2 -std=c++23 program.cpp -lstdc++exp
```

`-O2` and no `-march`, so `#pragma GCC optimize("O3,unroll-loops")` above the
includes is the only way to get more. That one works. 256 MB of stack means deep
recursion is safe and the old "run main on a manual thread" workaround is dead
weight.

The rest of the usual pragma folklore does not survive contact with this judge:

- **`target("avx2")` does not compile.** On GCC 13 and 14 it fails against any
  libstdc++ container with `inlining failed in call to always_inline ... target
  specific option mismatch` out of `allocator.h`. Codeforces runs 14.2, so a
  template carrying that line gets a Compilation Error rather than a speedup.
  Moving it above the includes or before `optimize` does not help; only the
  `-mavx2` command-line flag does, and you cannot pass flags to a judge. Fixed
  in GCC 15.
- **`Ofast` is not a better `O3`.** It implies `-ffast-math`, which contracts
  `sqrt` into `fma` and changes results, so it surfaces as a wrong answer
  rather than a crash.
- **`optimization` is not the pragma.** It is `optimize`. The misspelling is
  silently ignored, which is why it has survived in copied templates for years
  doing nothing.

Checked against g++ 14.2.0 with the judge's own flags, not from memory.

## Anti-hack hashing

`std::hash` on integers is the identity function, so `unordered_map<int,int>`
is trivially hackable: an opponent submits keys that all collide and lookups go
linear. A hash that mixes the key with a seed from the clock fixes it, because
the seed is not knowable when the hack is written.

Worth it on Codeforces. Pointless on LeetCode and HackerRank, which have no
hacking phase.

## LeetCode percentiles

The static initialiser that disables stream sync before `main` is legitimate,
and close to meaningless. It speeds up LeetCode's harness, not your algorithm,
and identical resubmissions already vary by tens of percent:

```cpp
static const int _ = []{ ios_base::sync_with_stdio(false); cin.tie(nullptr); return 0; }();
```

What helps for real: `reserve` before filling, an array instead of a hash map
when the key range is small and known, and `const&` in your own helpers.

The snippet that redirects `cout` to `user.out`, parses the raw test file and
calls `exit(0)` is deliberately absent. `exit(0)` means `Solution` is never
constructed, so the grader reads correct answers for a problem your code did
not run.

## Elsewhere

On HackerRank, input past a few million integers is the one case for a
`getchar_unlocked` reader. It is POSIX, fine on their Linux judge, absent on
Windows toolchains. Old templates write `register int c`; `register` was
removed as a storage class in C++17.

## Sources

- [Codeforces command lines](https://codeforces.com/blog/entry/121114),
  [GCC 14.2 announcement](https://codeforces.com/blog/entry/133046)
- [Caveats of `optimize("Ofast")` with `target("avx2")`](https://codeforces.com/blog/entry/149099)
- [Blowing up `unordered_map`](https://codeforces.com/blog/entry/62393)
