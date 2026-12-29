class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = defaultdict(list)

        for s in strs:
            freq = [0]*26
            for ch in s:
                idx = ord(ch)-ord("a")
                freq[idx] += 1
            map[tuple(freq)].append(s)

        return list(map.values())