class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            middle_index = (left + right)//2
            left_value = nums[left]
            right_value = nums[right]
            middle_value = nums[middle_index]

            if middle_value == target:
                return middle_index

            if left_value <= middle_value: #sorted left half
                if left_value <= target and target < middle_value:
                    right = middle_index - 1

                else:
                    left = middle_index + 1
            else: 
                if middle_value < target and target <= right_value:
                    left = middle_index + 1
                else:
                    right = middle_index - 1

        return -1


        