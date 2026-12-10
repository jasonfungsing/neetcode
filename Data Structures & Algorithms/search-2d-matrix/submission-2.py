class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        l, r = 0, len(matrix)-1
        while l <= r:
            mid = (l+r)//2
            if matrix[mid][0] < target:
                l = mid + 1
            elif matrix[mid][0] > target:
                r = mid - 1
            else:
                return True
        row = matrix[r]

        l,r = 0, len(row) -1
        while l <= r:
            mid = (l+r)//2
            if row[mid] < target:
                l = mid + 1
            elif row[mid] > target:
                r = mid -1
            else:
                return True
        return False