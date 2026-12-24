class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diffMap = dict()
        diff = target - nums[0]
        diffMap[diff]= 0

        for i in range(1, len(nums)):
            if nums[i] in diffMap:
                return [diffMap.get(nums[i]), i]
            diff = target - nums[i]
            diffMap[diff] = i
        