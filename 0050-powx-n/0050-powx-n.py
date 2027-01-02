
class Solution:
    def myPow(self, x, n):
        N = abs(n)
        result = 1.0

        while N > 0:
            if N % 2 == 1:
                result *= x

            x *= x
            N //= 2

        if n < 0:
            return 1 / result

        return result
