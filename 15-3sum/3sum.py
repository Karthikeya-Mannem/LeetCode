class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            left = i+1
            right = len(nums)-1

            while left < right:
                totalsum = nums[i]+nums[left]+nums[right]

                if totalsum < 0:
                    left = left+1
                elif totalsum > 0:
                    right = right-1
                else:
                    res.append([nums[i],nums[left],nums[right]])

                    left = left+1
                    right = right-1

                    while left < right and nums[left] == nums[left-1]:
                        left = left+1
                    
                    while left < right and nums[right] == nums[right+1]:
                        right = right-1
        return res