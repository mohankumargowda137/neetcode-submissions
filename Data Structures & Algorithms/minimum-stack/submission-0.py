class MinStack:

    def __init__(self):
        self.stack = []
        

    def push(self, val: int) -> None:
        if not self.stack:
            min_val = val
        else:
            min_val = (val if self.stack[-1][1] > val else self.stack[-1][1])
        self.stack.append((val, min_val))
        

    def pop(self) -> None:
        return self.stack.pop()[0]

    def top(self) -> int:
        return self.stack[-1][0]
        

    def getMin(self) -> int:
        return self.stack[-1][1]
        
