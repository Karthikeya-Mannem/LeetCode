class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        left = 0
        right = len(nums)-1
        while left < right:
            if nums[left]+nums[right] == target:
                return [left+1,right+1]
            elif nums[left]+nums[right] < target:
                left = left+1
            else:
                right = right-1