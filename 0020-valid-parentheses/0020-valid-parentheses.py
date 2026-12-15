class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracket_pair = {
            ")":"(",
            "]":"[",
            "}":"{"
        }

        for character in s:
            if character in bracket_pair:
                if len(stack)==0:
                    return False
                last_open_bracket = stack.pop()

                if last_open_bracket != bracket_pair[character]:
                    return False
            else:
                stack.append(character)

        if len(stack)!= 0:
            return False
        else:
            return True

                
        