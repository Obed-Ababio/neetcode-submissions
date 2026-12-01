class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False
        
        char_bits = [0] * 26

        for i in range(len(s)):
            char_bits[ord(s[i]) - ord('a')] += 1
            char_bits[(ord(t[i]) - ord('a'))] -= 1
        
        return all(bit == 0 for bit in char_bits)


        
        