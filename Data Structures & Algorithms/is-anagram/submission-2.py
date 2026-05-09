class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        n = sorted(s)
        u = sorted(t)

        if n == u:
            return True
        else:
            return False
        