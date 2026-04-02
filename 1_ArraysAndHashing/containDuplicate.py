from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sett = set()

        for num in range(len(nums)):
          if nums[num] in sett:
              return True
          sett.add(nums[num])

        return False
    
    def hasDuplicateOptimized(self, nums: List[int]) -> bool:
        return True if len(set(nums)) < len(nums) else False
    
if __name__ == "__main__":
    nums = [1,2,3,3]

    obj = Solution()
    result = obj.hasDuplicate(nums)
    print(result)

    result2 = obj.hasDuplicateOptimized(nums)
    print("2nd " + str(result2))