class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
       rows={}
       for i in range(len(grid)):
        row=tuple(grid[i])
        rows[row]=rows.get(row,0)+1
       count=0
       for i in range(len(grid)):
        column=[]
        for j in range(len(grid)):
            column.append(grid[j][i])
        column=tuple(column)
        if column in rows:
            count+=rows[column]
       return count
