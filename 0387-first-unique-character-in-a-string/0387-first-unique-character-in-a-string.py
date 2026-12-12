class Solution:
    def firstUniqChar(self, s: str) -> int:

        frequency_count = {}

        for character in s:
            if character in frequency_count:
                frequency_count[character] += 1

            else:
                frequency_count[character] = 1


        for i in range(len(s)): #iterate over the string itself
            current_character = s[i]

            if frequency_count[current_character] == 1:
                return i 
            
        return -1
        