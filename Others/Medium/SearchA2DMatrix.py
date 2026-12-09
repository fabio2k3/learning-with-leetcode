class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        n = len(matrix)
        m = len(matrix[0])

        l = 0
        r = m + n - 1

        while l <= m:
            mid = l + (r - l) // 2
            fila = mid // n
            col = mid % m

            value = matrix[fila][col]

            if value == target:
                return True
            elif value < target:
                l = m + 1
            else:
                r = m - 1

        return False