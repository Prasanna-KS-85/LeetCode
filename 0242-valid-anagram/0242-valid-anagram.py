class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 

        frequency_count = {}

        for character in s:
            if character in frequency_count:
                frequency_count[character]+=1
            else:
                frequency_count[character] = 1

        for character in t:
            if character not in frequency_count:
                return False 
            else:
                frequency_count[character] -= 1

            if frequency_count[character]<0:
                return False 
            
        return True
        