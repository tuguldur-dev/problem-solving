class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = {}
        start = 0
        longest = 0
        mostK = 0
        for end in range(len(s)):
            freq[s[end]]=freq.get(s[end],0)+1
            mostK = max(mostK, freq.get(s[end]))
            while (end-start+1)-mostK > k:
                freq[s[start]]=freq.get(s[start], 0) -1
                start += 1
            longest=max(longest, end-start+1)
        return longest