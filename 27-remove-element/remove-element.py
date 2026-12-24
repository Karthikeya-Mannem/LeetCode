class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        position = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[i],nums[position] = nums[position],nums[i]
                position = position+1
        
        return position