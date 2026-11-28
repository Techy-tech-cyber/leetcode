class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        n=len(nums)
        m={}
        for i in range(0,n):
            rem=target-nums[i]
            if rem in m:
                return [m[rem],i]
            m[nums[i]]=i    
