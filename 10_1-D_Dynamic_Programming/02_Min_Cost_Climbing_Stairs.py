class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        one_back = 0
        two_back = 0
        for i in range(2,len(cost)+ 1):
            act = min(one_back + cost[i-1], two_back+cost[i-2])
            two_back = one_back
            one_back = act
        return act