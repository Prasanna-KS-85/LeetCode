class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        first_word = strs[0]

        common_prefix = ""

        for i in range(len(first_word)):
            current_character = first_word[i]

            for word in strs:

                if i >= len(word):
                    return common_prefix
                
                if word[i]!=current_character:
                    return common_prefix

            common_prefix += current_character 

        return common_prefix

        