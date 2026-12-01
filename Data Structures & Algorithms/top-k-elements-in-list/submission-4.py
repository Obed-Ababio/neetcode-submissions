class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        n = len(nums)
        count = Counter(nums)
        freq = [[] for i in range(n + 1)]

        for num, f in count.items():
            freq[f].append(num)
        
        result = []

        for bucket in reversed(freq):
            for b in bucket:
                if len(result) < k:
                    result.append(b)
                else:
                    break
        
        return result
