import unittest
from main import printOptimalPathRecursive
from main import getMatrices
class BlackBox(unittest.TestCase):
    def testEmpty(self):
        matrixEmpty = [[]]
        matrices = getMatrices(matrixEmpty)
        self.assertEqual("Empty Matrix",printOptimalPathRecursive(matrices))

    def test1x1(self):
        matrix1x1 = [[0]]
        matrices = getMatrices(matrix1x1)
        self.assertEqual("Optimal path is: (1,1)", printOptimalPathRecursive(matrices))

    def testInvalid(self):
        matrixNo = [[1, 0],
                 [0, 0, 1]]
        matrices = getMatrices(matrixNo)
        self.assertEqual("Invalid Matrix", printOptimalPathRecursive(matrices))

    def testOs(self):
        matrix0s = [
            [0,0,0,0],
            [0,0,0,0],
            [0,0,0,0],
            [0,0,0,0],
        ]
        matrices = getMatrices(matrix0s)
        self.assertEqual("Optimal path is: (1,1)->(1,2)->(1,3)->(1,4)->(2,4)->(3,4)->(4,4)",printOptimalPathRecursive(matrices))

    def test1s(self):
        matrix1s =[
            [1,1,1,1],
            [1,1,1,1],
            [1,1,1,1]
        ]
        matrices = getMatrices(matrix1s)
        self.assertEqual("Optimal path is: (1,1)->(1,2)->(1,3)->(1,4)->(2,4)->(3,4)", printOptimalPathRecursive(matrices))

    def testDiagonal(self):
        matrixDiagonal = [
            [1, 0, 0, 0, 0],
            [0, 1, 0, 0, 0],
            [0, 0, 1, 0, 0],
            [0, 0, 0, 1, 0],
            [0, 0, 0, 0, 1]
        ]
        matrices = getMatrices(matrixDiagonal)

        self.assertEqual("Optimal path is: (1,1)->(1,2)->(2,2)->(2,3)->(3,3)->(3,4)->(4,4)->(4,5)->(5,5)",printOptimalPathRecursive(matrices))


class WhiteBox(unittest.TestCase):

    def testpathCoverage(self):
        path1 = [[1,0,1],
                 [0,0,1],
                 [0,1,0]]
        matrices = getMatrices(path1)
        self.assertEqual("Optimal path is: (1,1)->(1,2)->(1,3)->(2,3)->(3,3)",printOptimalPathRecursive(matrices))

        path2 = [[1, 0, 0],
                 [0, 1, 1],
                 [0, 1, 0]]
        matrices = getMatrices(path2)
        self.assertEqual("Optimal path is: (1,1)->(1,2)->(2,2)->(2,3)->(3,3)", printOptimalPathRecursive(matrices))

        path3 = [[0,1,0],
                 [0,1,0],
                 [1,1,0]]
        matrices = getMatrices(path3)
        self.assertEqual("Optimal path is: (1,1)->(1,2)->(2,2)->(3,2)->(3,3)", printOptimalPathRecursive(matrices))

        path4 = [[1,0,0],
                 [1,0,0],
                 [1,1,0]]
        matrices = getMatrices(path4)
        self.assertEqual("Optimal path is: (1,1)->(2,1)->(3,1)->(3,2)->(3,3)", printOptimalPathRecursive(matrices))

        path5 = [[1,0,0],
                 [1,1,1],
                 [1,0,0]]
        matrices = getMatrices(path5)
        self.assertEqual("Optimal path is: (1,1)->(2,1)->(2,2)->(2,3)->(3,3)", printOptimalPathRecursive(matrices))

        path6 = [[1,0,0],
                 [1,1,0],
                 [0,1,0]]
        matrices = getMatrices(path6)
        self.assertEqual("Optimal path is: (1,1)->(2,1)->(2,2)->(3,2)->(3,3)", printOptimalPathRecursive(matrices))


