class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {
            "[" : "]",
            "{" : "}",
            "(" : ")",
        }
        stack = []
        for symbol in s:
            if symbol in mapping:
                stack.append(mapping[symbol])
            else:
                if not stack or stack.pop() != symbol:
                    return False
        return not stack 