class Solution :
    def binarySearch (self, nums : list[int], target : int) -> int :

        start = 0
        end = len(nums)-1

        while start <= end :
            mid = int(start + (end - start)/2)

            if nums[mid] == target :
                return mid
            elif nums[mid] > target :
                end = mid-1
            else :
                start = mid+1 

        return -1
    
if __name__ == "__main__" :
    nums = [-1,0,2,4,6,8]

    obj = Solution()

    print(obj.binarySearch(nums, 4))