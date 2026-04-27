class Solution:
    def majorityElement(self, nums) -> int:
         dict = {}
         for ind, num in nums:
             if num not in dict:
                 dict[ind] = num
         return dict
print(Solution.majorityElement([1,2,3,4]))
