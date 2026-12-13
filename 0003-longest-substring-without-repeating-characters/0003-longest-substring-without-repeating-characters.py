class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen_character_set = set()
        left = 0
        right = 0
        max_length = 0

        for right in range(len(s)):
            current = s[right]

            while current in seen_character_set:
                seen_character_set.remove(s[left])
                left+=1
            seen_character_set.add(s[right])

            current_length = right - left + 1

            max_length = max(current_length, max_length)

        return max_length
        