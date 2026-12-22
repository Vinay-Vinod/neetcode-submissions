class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict

        if not strs:
            return [[""]]

        d = defaultdict(list)

        for word in strs:
            letter_freq = [0] * 26

            for i in range(len(word)):
                letter_freq[ord(word[i]) - ord("a")] += 1

            d[tuple(letter_freq)].append(word)
        
        return list(d.values())
            



        