class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_string = ""
        for character in s:
            if character.isalnum():
                cleaned_string += character.lower()

        left = 0
        right = len(cleaned_string) - 1

        while left < right:
            if cleaned_string[left] != cleaned_string[right]:
                return False
            left+=1
            right-=1

        return True
        