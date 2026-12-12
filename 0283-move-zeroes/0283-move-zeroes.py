class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        write_index = 0

        for current_index in range(len(nums)):
            if nums[current_index] != 0:
                nums[write_index]= nums[current_index]
                write_index += 1

        while write_index < len(nums):
            nums[write_index] = 0
            write_index += 1
