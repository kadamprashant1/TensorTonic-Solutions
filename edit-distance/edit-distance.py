def edit_distance(s1: str, s2: str) -> int:
    """
    Returns the minimum number of edits between the strings.
    """
    n = len(s1)
    m = len(s2)
    dp = [[0 for _ in range(m+1)] for _ in range(n+1)]
    for i in range(n+1):
        dp[i][0] = i
    for i in range(m+1):
        dp[0][i] = i
    for i in range(1,n+1):
        for j in range(1,m+1):
            same = float('inf')
            cost = float('inf')
            if(s1[i-1] == s2[j-1]):
                same = dp[i-1][j-1]
            if(s1[i-1] != s2[j-1]):
                #insert update delete cost
                cost = 1 + min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1])
            dp[i][j] = min(same, cost)
    return dp[n][m]
    
    