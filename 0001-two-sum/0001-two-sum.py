from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_numbers = {}
        for index, current_number in enumerate(nums):

            needed_number = target - current_number
            if needed_number in seen_numbers:
                partner_index = seen_numbers[needed_number]
                result_list = [partner_index, index]
                return result_list
            seen_numbers[current_number] = index
            
        return []