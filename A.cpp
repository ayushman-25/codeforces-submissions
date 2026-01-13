#include <bits/stdc++.h>
using namespace std;
 
#define int long long
 
const int N = 5001;
 
int dp[N][N][2];
vector<int> a(N);
 
int fun(int l, int r, int f) {
    if (r < l) return 0;
    if (dp[l][r][f] != -1) 
        return dp[l][r][f];
    int ans;
    if (f == 0) {
        ans = fun(l + 1, r, f^1) + a[l];
        ans = max(ans, fun(l, r - 1, f^1) + a[r]);
    } else {
        ans = fun(l + 1, r, f^1);
        ans = min(ans, fun(l, r - 1, f^1));
    }
    return dp[l][r][f] = ans;
}
 
signed main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int n;
    cin >> n;
    for(int i = 0; i < n; i++) {
        cin >> a[i];
    }
    memset(dp, -1, sizeof(dp));
    cout << fun(0, n - 1, 0);
}