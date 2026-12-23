class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        pointer = len(arr) - 1
        greatest = -1
        for j in range(len(arr)-1, -1, -1):
            present = arr[j]
            arr[j] = greatest
            if present > greatest:
                greatest = present
        return arr