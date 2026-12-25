#include <bits/stdc++.h>
using namespace std;

inline void solve() {
    int t; cin >> t;

    while (t--) {
        int a, b, c, d; cin >> a >> b >> c >> d;

        cout << (!(a == b && a == c && a == d) ? "NO\n" : "YES\n");
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    solve();
    return 0;
}