class Solution(object):
    def isScramble(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        if len(s1) != len(s2):
            return False

        memo = {}

        def solve(a, b):
            if (a, b) in memo:
                return memo[(a, b)]

            if a == b:
                return True

            if sorted(a) != sorted(b):
                memo[(a, b)] = False
                return False

            n = len(a)

            for i in range(1, n):

                if solve(a[:i], b[:i]) and solve(a[i:], b[i:]):
                    memo[(a, b)] = True
                    return True

                if solve(a[:i], b[n-i:]) and solve(a[i:], b[:n-i]):
                    memo[(a, b)] = True
                    return True

            memo[(a, b)] = False
            return False

        return solve(s1, s2)