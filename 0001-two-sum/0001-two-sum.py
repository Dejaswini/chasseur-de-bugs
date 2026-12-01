class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
       
        for i in range(len(nums)):
            j=i+1
            while i<len(nums) and j<len(nums):
                if nums[i]+nums[j]==target:
                    return i,j
                else:
                    
                    j+=1

        