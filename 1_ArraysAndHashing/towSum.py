from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        answer = []

        dictnaory = {}

        for num in range(len(nums)) :
            dictnaory[nums[num]] = num

        for num in range(len(nums)):
            helper = target - nums[num]
            if dictnaory.__contains__(helper) and dictnaory.get(helper) != num :
                answer.append(dictnaory.get(helper))
                answer.append(num)

                return answer

        return answer

if __name__ == "__main__":
    nums = [3,3,4,5,6]
    target = 7

    obj = Solution()
    print(obj.twoSum(nums, target))