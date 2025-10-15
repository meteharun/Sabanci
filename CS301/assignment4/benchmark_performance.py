import time
import random
import matplotlib.pyplot as plt
from main import assignValue
from main import initializeAnswerMatrix
from main import printOptimalPathRecursive

def createRandomMatrices(n,m,c):

    """Creates c random nXm matrices, returns a matrix storing the random matrices"""

    randomMatrices = []
    for count in range(c):
        randomMatrix = []
        for i in range(n):
            tempMatrix = []
            for j in range(m):
                tempMatrix.append(random.randint(0,1))
            randomMatrix.append(tempMatrix)
        randomMatrices.append(randomMatrix)
    return randomMatrices

def MatricesOfMatrices(n,m,i):
    """Takes row number n, column number m and matrix number i,
       Returns i different pairs of nxm matrices and their corresponding AnswerMatrix's"""

    newmatrices = createRandomMatrices(n,m,i)
    biglist = []
    for mat in newmatrices:
        temp = []
        ans = initializeAnswerMatrix(n, m)
        answ = assignValue(mat, ans, n-1, m-1)
        temp.append(mat)
        temp.append(answ)
        biglist.append(temp)
    return biglist

def measureTime(matrices):
    """Takes multiple matrices and returns the average execution time to find the optimal path"""

    c = len(matrices)
    total = 0
    for m in matrices:
        start_time = time.time()
        print(printOptimalPathRecursive(m))
        print((time.time() - start_time))
        total+= (time.time() - start_time)
    avg = total/c
    print("\nAverage execution time:",avg, "seconds")
    return avg

def plotResults(option,j):
    """Inputs: option = 'linear' or 'quadratic', j = initial value of the number of rows
       If linear is selected, the results will show the linear relationship between n*m and execution time
       If quadratic is selected, the results will show the quadratic relationship between n and execution time"""
    complexities = []
    seconds = []

    if option == "linear":
        for i in range(5):
            matrices = MatricesOfMatrices(j,50,10)
            complexity = j*50
            complexities.append(complexity)
            time = measureTime(matrices)
            seconds.append(time)
            j *=2
        plt.xlabel('Input size (m*n)')
        plt.title('m*n - time')

    if option == "quadratic":
        for i in range(5):
            matrices = MatricesOfMatrices(j,j,10)
            complexity = j
            complexities.append(complexity)
            time = measureTime(matrices)
            seconds.append(time)
            j *=2
        plt.xlabel('Input size (n)')
        plt.title('n - time (when m = n)')

    plt.plot(complexities, seconds)
    plt.ylabel('Execution Time (s)')
    plt.show()


plotResults("linear",50) #Plots a graph comparing the average execution times of the matrices: 50x50, 100x50, 200x50, 400x50, 800x50
plotResults("quadratic",30) #Plots a graph comparing the average execution times of the matrices: 30x30, 60x60, 120x120, 240x240, 480x480
