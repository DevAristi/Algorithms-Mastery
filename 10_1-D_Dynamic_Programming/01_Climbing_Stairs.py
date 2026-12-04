class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        steps_1 = 1
        steps_2 = 2
        for _ in range(3, n+1):
            act = steps_1 + steps_2
            steps_1 = steps_2
            steps_2 = act
        return steps_2