class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a=[]
        for i in nums:
            if i not in a:
                a.append(i)
        if a==nums:
            return False
        else:
            return True
    #another approach:
        if len(nums)!=len(set(nums)):
            return True
        else:
            Return False
