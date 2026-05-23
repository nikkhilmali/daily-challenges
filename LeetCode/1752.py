import copy
from typing import List


class Solution:
    def check(self, nums: List[int]) -> bool:
        expected_array = copy.deepcopy(nums)
        expected_array.sort()
        arr_len = len(nums)
        while arr_len:
            first_element = nums[0]
            print(f"b->{nums}")
            for i in range(0, len(nums) - 1):
                nums[i] = nums[i + 1]
                # if nums == expected_array:
                #     return True
            nums[len(nums) - 1] = first_element
            if nums == expected_array:
                return True
            arr_len = arr_len - 1
            print(nums)
        return False
