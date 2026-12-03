class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        c = 0
        for i in nums:
            d[i]=c
            c+=1

        for i,val in enumerate(nums):
            if target-val in d.keys() and d[target-val]!=i:
                return [i,d[target-val]]

        