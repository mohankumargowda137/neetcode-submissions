class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for bracket in s:
            if bracket in '[({':
                stack.append(bracket)
            else:
                if len(stack) > 0:
                    if bracket == "}" and stack[-1] == "{":
                        stack.pop()
                    elif bracket == ")" and stack[-1] == "(":
                        stack.pop()
                    elif bracket == "]" and stack[-1] == "[":
                        stack.pop()
                    else:
                        return False
                else:
                    return False

        return len(stack) == 0