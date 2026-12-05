class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left=[1]*len(nums)
        right=[1]*len(nums)
        ans=[]
        if nums.count(0)==len(nums):
            return [0]*len(nums)
        for i in range(1,len(nums)):
            left[i]=left[i-1]*nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            right[i]=right[i+1]*nums[i+1]
        for i in range(len(nums)):
            ans.append(left[i]*right[i])
        return ans