class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        mapping = { ")":"(", "]":"[", "}":"{"}

        for char in s:
            if char in mapping:
                topped_element = stack.pop() if stack else '#'
                if mapping[char] != topped_element:
                    return False
            else:
                stack.append(char)
        return not stack


        
    