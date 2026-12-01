class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        sig_map = defaultdict(list)
        
        for s in strs:
            str_sig = [0] * 26
            for char in s:
                str_sig[ord(char) - ord('a')] += 1
            sig_map[tuple(str_sig)].append(s)
        
        return [v for v in sig_map.values()]
            
