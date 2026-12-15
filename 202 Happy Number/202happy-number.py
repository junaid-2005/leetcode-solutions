class Solution:
    def isHappy(self, n: int) -> bool:
        def nxt(x):
            total = 0
            while x:
                x,d = divmod(x,10)
                total += d * d
            return total
        slow, fast = n, nxt(n)
        while fast != 1 and slow != fast:
            slow = nxt(slow)
            fast = nxt(nxt(fast))
        return fast == 1