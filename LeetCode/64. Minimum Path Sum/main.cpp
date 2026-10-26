#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int N, M;
int mem[201][201];

int phi(vector<vector<int>>& grid, int n, int m) {
    int ans;
    if(mem[n][m] != -1) {
        ans = mem[n][m];
    } else {
        int num = grid[n - 1][m - 1];

        if(n == N && m == M) {
            ans = num;
        } else if(n == N) {
            ans = num + phi(grid, n, m + 1);
        } else if(m == M) {
            ans = num + phi(grid, n + 1, m);
        } else {
            ans = num + min(phi(grid, n, m + 1), phi(grid, n + 1, m));
        }

        mem[n][m] = ans;
    }

    return ans;
}

int minPathSum(vector<vector<int>>& grid) {
    N = grid.size();
    M = grid[0].size();
    for(int i = 0; i <= N; i++) {
        for(int j = 0; j <= M; j++) {
            mem[i][j] = -1;
        }
    }

    return phi(grid, 1, 1);
}

int main() {
    vector<vector<int>> t = {{1,3,1},{1,5,1},{4,2,1}};
    cout << minPathSum(t); 
    return 0;
}