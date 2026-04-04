from typing import List
class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        start = 0
        end = n-1

        while start < end :
            mid = int(start + (end-start)/2)
            if nums[mid] > nums[mid+1] :
                return nums[mid+1]
            elif nums[mid] > nums[end] :
                start = mid+1
            else :
                end = mid

        
        return nums[0]

if __name__ == "__main__" :
    nums =[3,5,6,1,2]

    obj = Solution()
    print(obj.findMin(nums))