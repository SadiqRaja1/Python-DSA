from typing import List
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        if len(nums) > len(set(nums)) :
            return True
        else :
            return False
            
if __name__ == "__main__" : 
    obj = Solution()
    nums = [1,2,3,3]
    print(obj.containsDuplicate(nums))