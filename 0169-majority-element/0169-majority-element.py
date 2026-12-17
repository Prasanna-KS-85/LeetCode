class Solution:
    def majorityElement(self, nums: list[int]) -> int:

        half_length = len(nums)//2

        frequency_count = {}

        for current_number in nums:
            if current_number not in frequency_count:
                frequency_count[current_number] = 0

            frequency_count[current_number] += 1

            if frequency_count[current_number] > half_length:
                return current_number


        