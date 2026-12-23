class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        present_largest = -1
        size = len(arr) - 1
        while size >= 0:
            present_element = arr[size]
            arr[size] = present_largest
            if present_element > present_largest:
                present_largest = present_element
            size = size - 1
        return arr