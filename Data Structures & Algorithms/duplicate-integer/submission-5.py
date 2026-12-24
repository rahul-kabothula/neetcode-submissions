class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = set()
        for num in nums:
            hashset.add(num)
        
        if len(hashset) == len(nums): return False
        return True

        