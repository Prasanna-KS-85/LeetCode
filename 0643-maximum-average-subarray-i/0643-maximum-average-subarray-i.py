class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        current_sum = 0
        for i in range(k):
            current_sum += nums[i]

        largest_sum = current_sum 

        for right in range(k, len(nums)):
            left = right - k
            current_sum = current_sum - nums[left] + nums[right]

            largest_sum = max(largest_sum, current_sum)

        return largest_sum / k
        