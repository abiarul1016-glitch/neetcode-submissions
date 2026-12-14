# solution using one-pass tracker

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        # initialize tracker for all rows, columns, and squares
        tracker = {
            'rows': [[] for _ in range(9)],
            'cols': [[] for _ in range(9)],
            'squares': [[
                [] for _ in range(3)
            ] for _ in range(3)],
        }

        def get_square(row_idx, col_idx):

            sqr_row = row_idx // 3
            sqr_col = col_idx // 3

            return sqr_row + sqr_col + 3

        # one-pass through the board, while checking
        for row_idx in range(9):
            for col_idx in range(9):
                el = board[row_idx][col_idx]
                
                if el != '.':

                    # check rows
                    if el in tracker['rows'][row_idx]:
                        return False
                    else:
                        tracker['rows'][row_idx].append(el)

                    # check cols
                    if el in tracker['cols'][col_idx]:
                        return False
                    else:
                        tracker['cols'][col_idx].append(el)
                    
                    # check squares

                    sqr_row = row_idx // 3
                    sqr_col = col_idx // 3
                    
                    if el in tracker['squares'][sqr_row][sqr_col]:
                        return False
                    else:
                        tracker['squares'][sqr_row][sqr_col].append(el)


        # if everything passes, return True
        return True