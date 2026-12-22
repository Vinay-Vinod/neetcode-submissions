class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        lettermap1 = {}
        lettermap2 = {}

        for i in range(len(s)):
            lettermap1[s[i]] = lettermap1.get(s[i], 0) + 1
            
        for i in range(len(t)):
            lettermap2[t[i]] = lettermap2.get(t[i], 0) + 1     

        return lettermap1 == lettermap2     