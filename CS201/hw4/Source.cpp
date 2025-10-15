#include <iostream>
#include <vector>

using namespace std;

int getChoice() {
	int choice;

	cout << "Pick a choice from the list:" << endl;
	cout << "1- Addition Operation" << endl;
	cout << "2- Multiplication Operation" << endl;
	cout << "3- Power Operation" << endl;
	cout << "4- Transpose Operation" << endl;
	cout << "5- Exit" << endl;
	cout << "Choice: ";
	cin >> choice;
	return choice;
}

vector<vector<int>> createMatrix(int row, int col) {
	vector<vector<int>> the_vector;
	for (int i = 0; i < row; i++) {
		cout << "Enter the numbers for row #" << i+1 << ": ";
		vector<int> row;
		for (int j = 0; j < col; j++) {
			int element;
			cin >> element;
			row.push_back(element);
		}
		the_vector.push_back(row);
	}
	return the_vector;
}


void printMatrix(vector<vector<int>> matrix) {
	for (int i = 0; i < matrix.size(); i++) {
		for (int j = 0; j < matrix[i].size(); j++) {
			cout << matrix[i][j] << " ";
		}
		cout << endl;
	}
	cout << endl;
}

void sumOfMatrices (vector<vector<int>> matrix1, vector<vector<int>> matrix2) {
	cout << "Result of the Sum Operation:" << endl;
	for (int i = 0; i < matrix1.size(); i++) {
		for (int j = 0; j < matrix1[i].size(); j++) {
			cout << matrix1[i][j] + matrix2[i][j] << " ";
		}
		cout << endl;
	}
	cout << endl;
}

vector<vector<int>> multiplicationOfMatrices(vector<vector<int>> matrix1, vector<vector<int>> matrix2) {
	int n = matrix1.size(), m = matrix1[0].size(), p = matrix2[0].size();
	vector<vector<int>> M(n, vector<int>(p));

	for (int i = 0; i < n; i++) {
		for (int j = 0; j < p; j++) {
			for (int k = 0; k < m; k++) {
				M[i][j] += matrix1[i][k] * matrix2[k][j];
			}
		}
	}
	return M;
}

vector<vector<int>> getTranspose(vector<vector<int>> matrix) {
	int n = matrix.size(), m = matrix[0].size();
	vector<vector<int>> M(m, vector<int>(n));
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < m; j++) {
			M[j][i] = matrix[i][j];
		}
	}
	return M;
}

int main() {
	int choice = getChoice();
	while (choice != 5) {
		int row1, row2, col1, col2;
		cout << endl;
		if (choice == 1) {
			cout << "Please enter the dimensions of the first matrix: ";
			cin >> row1 >> col1;
			cout << "Please enter the dimensions of the second matrix: ";
			cin >> row2 >> col2;

			if (row1 == row2 && col1 == col2) {
				cout << "The two matrices have the same dimensions. Addition can be performed." << endl <<endl;
				cout << "Please enter the numbers for the first matrix." << endl;
				vector<vector<int>> matrix1 = createMatrix(row1, col1);
				cout << "The first matrix is:" << endl;
				printMatrix(matrix1);
			
				cout << "Please enter the numbers for the second matrix." << endl;
				vector<vector<int>> matrix2 = createMatrix(row2, col2);
				cout << "The second matrix is:" << endl;
				printMatrix(matrix2);
				sumOfMatrices(matrix1, matrix2);
			}
			else {
				cout << "The two matrices do not have the same dimensions. Addition cannot be performed." <<endl;
			}
		}
		if (choice == 2) {
			cout << "Please enter the dimensions of the first matrix: ";
			cin >> row1 >> col1;
			cout << "Please enter the dimensions of the second matrix: ";
			cin >> row2 >> col2;

			if (col1 == row2) {
				cout << "The number of columns in the first matrix is equal to the number of rows in the second matrix. Multiplication can be performed." << endl;
				cout << "Please enter the numbers for the first matrix." << endl;
				vector<vector<int>> matrix1 = createMatrix(row1, col1);
				cout << "The first matrix is:" << endl;
				printMatrix(matrix1);
				

				cout << "Please enter the numbers for the second matrix." << endl;
				vector<vector<int>> matrix2 = createMatrix(row2, col2);
				cout << "The second matrix is:" << endl;
				printMatrix(matrix2);
				
				cout << "Result of the Multiplication Operation:" << endl;
				vector<vector<int>> M = multiplicationOfMatrices(matrix1, matrix2);
				printMatrix(M);
			}
			else {
				cout << "The number of columns in the first matrix must be equal to the number of rows in the second matrix.\nMultiplication cannot be performed." <<endl;
			}
		}
		if (choice == 3) {
			cout << "Please enter the dimensions of the matrix: ";
			cin >> row1 >> col1;

			if (row1 == col1) {
				cout << "The matrix has the same number of rows as columns. Power can be performed." << endl <<endl;
				cout << "Please enter the numbers for the matrix." << endl;
				vector<vector<int>> matrix1 = createMatrix(row1, col1);
				cout << "The matrix is:" << endl;
				printMatrix(matrix1);

				int power;
				cout << "Please enter the power: ";
				cin >> power;
				cout << "Result of the Power Operation:" << endl;

				vector<vector<int>> matrix2 = matrix1;
				for (int i = 1; i < power; i++) {
					matrix2 = multiplicationOfMatrices(matrix2, matrix1);
				}
				printMatrix(matrix2);
			}
			else {
				cout << "The matrix does not have the same number of rows as columns. Power cannot be performed." << endl <<endl;
			}
		}
		if (choice == 4) {
			cout << "Please enter the dimensions of the matrix: ";
			cin >> row1 >> col1;
			cout << "Please enter the numbers for the matrix." << endl;
			vector<vector<int>> matrix1 = createMatrix(row1, col1);
			cout << "The matrix is:" << endl;
			printMatrix(matrix1);
			vector<vector<int>> transpose = getTranspose(matrix1);
			cout << "Result of the Transpose Operation:" << endl;
			printMatrix(transpose);
		}
		choice = getChoice();
	}
	return 0;
}


	


