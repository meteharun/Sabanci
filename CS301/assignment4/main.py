"""     CS301 - Assignment #4
      Mete Harun Akcay - 27979
            11.12.2022            """

def getMatrices(matrix):
    """Takes the given matrix, creates the AnswerMatrix and returns list including both of the matrix and the AnswerMatrix
           Input: Given matrix = [[0,1,0]                       Output = [[0,1,1]
                                  [0,1,0]           -->                   [0,2,2]
                                  [1,0,1]],                               [1,2,3],"""

    rows = len(matrix)
    cols = len(matrix[0])
    check = True
    if rows == 0:
        check = False

    if cols == 0:
        check = False

    for row in range(rows):
        if len(matrix[row]) != cols:
            check = False
    matrices = []
    if check:
        answerMatrix = assignValue(matrix,initializeAnswerMatrix(rows,cols),rows-1,cols-1)
    else:
        answerMatrix = []
    matrices.append(matrix)
    matrices.append(answerMatrix)
    return matrices

def initializeAnswerMatrix(rows,cols):
    """Takes row and column numbers and returns a rowXcolumn matrix called AnswerMatrix that its each block is assigned -1.
       Example:
           Input: rows = 3, cols = 3
           Output: [[-1,-1,-1]
                    [-1,-1,-1]
                    [-1,-1,-1]]"""
    a_m = []
    for i in range(rows):
        temp = []
        for j in range(cols):
            temp.append(-1)
        a_m.append(temp)
    return a_m

def assignValue(mymatrix,answermatrix,i,j):
    """Takes the given matrix, initial AnswerMatrix (each block is filled with -1's), row number and column number.
       Assigns each block in AnswerMatrix as either 0 or 1 and returns the final AnswerMatrix
       Example:
          Input: Given matrix = [[0,1,0]       AnswerMatrix = [[-1,-1,-1]       i = 3, j = 3
                                 [0,1,0]                       [-1,-1,-1]
                                 [1,0,1]],                     [-1,-1,-1],

          Output: AnswerMatrix = [[0,1,1],
                                  [0,2,2],
                                  [1,2,3]]"""
    if i == 0 and j == 0:
        answermatrix[i][j] = mymatrix[i][j]
    elif i == 0:
        if answermatrix[i][j-1] == -1:
            assignValue(mymatrix,answermatrix,i,j-1)
        answermatrix[i][j] = answermatrix[i][j - 1] + mymatrix[i][j]
    elif j == 0:
        if answermatrix[i-1][j] == -1:
            assignValue(mymatrix,answermatrix,i-1,j)
        answermatrix[i][j] = answermatrix[i - 1][j] + mymatrix[i][j]
    else:
        if answermatrix[i - 1][j] == -1:
            assignValue(mymatrix,answermatrix,i-1,j)
        if answermatrix[i][j - 1] == -1:
            assignValue(mymatrix, answermatrix, i, j-1)
        answermatrix[i][j] = mymatrix[i][j] + max(answermatrix[i - 1][j], answermatrix[i][j - 1])
    return answermatrix

def getOptimalPathRecursive(matrices,row,col):
    """Takes the given matrix, assigned AnswerMatrix, row index and column index
       Returns the path from (1,1) to (n,m) that can clear the maximum number of blocks
       Example:
           Input: Given matrix = [[0,1,0]       AnswerMatrix = [[0,1,1]       row = 3, col = 3
                                  [0,1,0]                       [0,2,2]
                                  [1,0,1]],                     [1,2,3],
           Output: Optimal path is: (1,1)->(1,2)->(2,2)->(2,3)->(3,3) """
    mymatrix = matrices[0]
    answermatrix = matrices[1]
    if row == 0 and col == 0:
        return "Optimal path is: "

    if mymatrix[row][col] == 1:
        if answermatrix[row - 1][col] == answermatrix[row][col] - 1:
            row -= 1
        else:
            col -= 1
    else:
        if row != 0:
            if answermatrix[row - 1][col] == answermatrix[row][col]:
                row -= 1
            else:
                col -= 1
        else:
            col-=1

    return getOptimalPathRecursive(matrices,row,col) + "(" + str(row+1) + "," + str(col+1) + ")" + "->"


def printOptimalPathRecursive(matrices):
    """Takes the given matrix and corresponding AnswerMatrix, returns the optimal path.
       Example:
       Input: Given matrix = [[0,1,0]       AnswerMatrix = [[0,1,1]
                              [0,1,0]                       [0,2,2]
                              [1,0,1]],                     [1,2,3],

       Output: --Optimal Path Finder--
                -----Your matrix-----
                [0, 1, 0]
                [0, 1, 0]
                [1, 0, 1]
                Optimal path is: (1,1)->(1,2)->(2,2)->(2,3)->(3,3)
    """
    matrix = matrices[0]
    print("\n--Optimal Path Finder--")
    row_num = len(matrix)
    if row_num == 0:
        return "Empty Matrix"

    col_num = len(matrix[0])
    if col_num == 0:
        return "Empty Matrix"

    for row in range(row_num):
        if len(matrix[row]) != col_num:
            return "Invalid Matrix"

    print("-----Your matrix-----")
    for line in matrix:
        print(line)



    return getOptimalPathRecursive(matrices,row_num-1,col_num -1) + \
           "(" + str(len(matrix)) + "," + str(len(matrix[0])) + ")"

def run(matrix):
    matrices = getMatrices(matrix)
    print(printOptimalPathRecursive(matrices))


matrix_example = [[1,0,1,0,0,0],
                  [0,1,0,1,0,0],
                  [0,1,1,0,0,0],
                  [0,0,0,0,1,0],
                  [1,0,1,0,0,1]]


matrix2 = [[1,1,0,0,0,0],
           [0,0,1,0,1,0],
           [1,0,1,0,1,1],
           [0,1,0,0,0,0],
           [0,0,0,0,1,0]]

run(matrix_example)
run(matrix2)































