class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        cols = []
        rows = []
        sqrs = []

        for i in range(9):
            cols.append(set())
            rows.append(set())
            sqrs.append(set())
        
        for i in range(9):
            for j in range(9):
                c = board[i][j]
                if not c.isnumeric():
                    continue
                sqr = int((i // 3) * 3 + (j // 3))
                if c not in rows[i]:
                    rows[i].add(c)
                else:
                    return False
                if c not in cols[j]:
                    cols[j].add(c)
                else:
                    return False
                if c not in sqrs[sqr]:
                    sqrs[sqr].add(c)
                else:
                    return False
        return True


