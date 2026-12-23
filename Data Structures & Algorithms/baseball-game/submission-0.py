class Solution:
    def calPoints(self, operations: List[str]) -> int:
        total = 0
        res = []
        for op in operations:
            if op == "+":
                res.append(res[-1]+res[-2])
                total += res[-1]
            elif op == "D":
                res.append(res[-1]*2)
                total += res[-1]
            elif op == "C":
                score = res.pop()
                total -= score
            else:
                res.append(int(op))
                total += int(op)
        return total