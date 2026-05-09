class Solution(object):
    def minCostClimbingStairs(self, cost):

        if not cost:
            return 0 
        
        if len(cost) == 1:
            return cost[0]

        dp = [0] * len(cost)

        dp[0] = cost[0]
        dp[1] = cost[1]

        for i in range(2, len(cost)):

            subirless1 = dp[i-1] + cost[i]
            print(subirless1)

            subirless2 = dp[i-2] + cost[i]
            print(subirless2)

            dp[i] = min(subirless1, subirless2)

        return min(dp[-1], dp[-2])


        