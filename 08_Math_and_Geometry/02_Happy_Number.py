class Solution:
    # Approach 1: HashSet | Time: O(log n), Space: O(log n)
    def isHappyHashSet(self, n: int) -> bool:
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            total = 0
            for digit in str(n):
                total += int(digit) ** 2
            n = total
        return n == 1

    # Approach 2: Floyd's Cycle-Finding Algorithm | Time: O(log n), Space: O(1)
    def isHappy(self, n: int) -> bool:
        def get_next(num: int) -> int:
            total = 0
            while num > 0:
                num, digit = divmod(num, 10)
                total += digit ** 2
            return total

        slow = n
        fast = get_next(n)

        while fast != 1 and slow != fast:
            slow = get_next(slow)
            fast = get_next(get_next(fast))

        return fast == 1