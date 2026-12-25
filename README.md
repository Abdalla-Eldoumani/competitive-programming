# Competitive programming

Problems I've solved on Codeforces, LeetCode and HackerRank, mostly in C++. Each
folder has the solution and a screenshot of the statement, so you can read it
without opening the site.

The line everybody pastes for speed, `#pragma GCC target("avx2")`, doesn't
compile on Codeforces. [Here's why](templates/README.md#codeforces-judge).

## Twelve to read

If you only open a few, start here.

1. [Boredom](CodeForces/problems/Boredom), Codeforces 455A, rated 1500. If you take the number x, every x-1 and x+1 is gone, so all the copies of x go together. That turns it into one choice per value, take it or skip it, going up.
2. [Vacations](CodeForces/problems/Vacations), Codeforces 698A, rated 1400. Each day you rest, do a contest or go to the gym, and never the same activity two days running. I keep the fewest rest days so far for each of the three endings, so one pass is enough.
3. [Two Buttons](CodeForces/problems/Two%20Buttons), Codeforces 520B, rated 1400. Going forwards, doubling and subtracting branch at every step. Going backwards from the target there's one sensible move, halve it when it's even and add one when it's odd.
4. [Books](CodeForces/problems/Books), Codeforces 279B, rated 1400. The books have to be next to each other, so I slide a window along the shelf. When it goes over the time limit I drop books from the left, and each book enters and leaves once.
5. [Same Differences](CodeForces/problems/Same%20Differences), Codeforces 1520D, rated 1200. a[j] - a[i] = j - i is the same as a[j] - j = a[i] - i. So I count how often each value of a[i] - i has come up before.
6. [T-primes](CodeForces/problems/T-primes), Codeforces 230B, rated 1300. A number with exactly three divisors is the square of a prime. So I take the square root and look it up in a sieve up to a million.
7. [Longest Consecutive Sequence](LeetCode/problems/Longest%20Consecutive%20Sequence), LeetCode 128. Everything goes in a hash set, and I only start counting at a number whose left neighbour isn't there. Each number gets visited at most twice, so it's O(n) without sorting.
8. [Count Complete Tree Nodes](LeetCode/problems/Count%20Complete%20Tree%20Nodes), LeetCode 222. Under any node of a complete tree, one side is a perfect tree, and its size follows from its height. So I walk down one path measuring heights, which is O(log² n).
9. [Separate Black and White Balls](LeetCode/problems/Separate%20Black%20and%20White%20Balls), LeetCode 2938. Every swap of neighbours fixes exactly one pair that's the wrong way round. So the answer is the number of 1s before each 0, added up in one pass.
10. [Yet Another Minimax Problem](HackerRank/problems/Yet%20Another%20Minimax%20Problem), HackerRank. Two neighbours have to cross between the numbers that have the top differing bit and the ones that don't, and the cheapest crossing decides the score. It's the largest edge of the minimum spanning tree over the XORs, so I ran Prim's algorithm.
11. [Password Cracker](HackerRank/problems/Password%20Cracker), HackerRank. I walk along the login attempt and mark every position whole passwords can reach. I also keep which password got me there, so I can read the answer back from the end.
12. [Minimum Loss](HackerRank/problems/Minimum%20Loss), HackerRank. You have to sell after you buy, at a lower price. I sort the prices but remember the years, and the smallest loss is always between two neighbours in the sorted list.

## All of them

<!-- BEGIN GENERATED: STATS -->
| Platform | Solved | Index |
|:---------|-------:|:------|
| CodeForces | 238 | [browse](CodeForces/README.md) |
| HackerRank | 77 | [browse](HackerRank/README.md) |
| LeetCode | 88 | [browse](LeetCode/README.md) |
| **Total** | **403** | |

Languages: C++ (397), C (5), SQL (3), TypeScript (2), Bash (1)
<!-- END GENERATED: STATS -->

The Codeforces index has the id and the rating of each problem. The dates are the
day a folder was added here, and 144 of them went up in the first three days.

## Running one

```
g++ -std=c++17 -O2 -o solution "CodeForces/problems/Bit++/forces.cpp"
echo "1 ++X" | ./solution
```

It prints `1`. LeetCode only takes a class, so those files have no `main`.
[`templates/leetcode-prelude.h`](templates/leetcode-prelude.h) has what the site
puts in front of them, and this compiles everything here that has a compiler:

```
bash tools/compile.sh
```

## What's in a folder

The solution is `code.cpp`, or `forces.cpp` on Codeforces, from when this held
nothing else. A few are in C, SQL, TypeScript or Bash. Where the first version
passed but I rewrote it, both are there as `forcesv1.cpp` and `forcesv2.cpp`. Two
problems are missing their screenshot. The folders are flat because a problem
often fits two topics.

[`templates/`](templates/README.md) has the file I start from on each site.

## Adding one

```
python tools/check_repo.py      check the folder
python tools/build_index.py     rewrite the tables
```

A Codeforces problem also needs a line in `tools/codeforces.json`. Without one the
index shows a dash for its id and rating. Every push runs both of these and the
compile check.

## Attribution

Statement screenshots belong to Codeforces, HackerRank and LeetCode, and are
stored for reference.
