class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        half=(len(s)+1)//2
        for i in range(half):
            if s[i]==s[~i]: return i
        return -1