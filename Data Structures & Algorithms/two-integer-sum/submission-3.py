class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        comp_map = {}

        for i, n in enumerate(nums):
            n_comp = target - n

            if n_comp in comp_map:
                return [comp_map[n_comp], i]
            comp_map[n] = i

        