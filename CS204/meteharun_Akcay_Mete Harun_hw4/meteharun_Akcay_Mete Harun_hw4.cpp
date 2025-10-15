//Mete Harun Akcay, 27979, 03.04.2021

#include <iostream>
#include <string>
#include <fstream>
#include <sstream>
#include "positionstack.h"
using namespace std;

struct cellStruct{
	char ch;
	bool flag;
};

bool isCandidate(cellStruct **mymatrix, int row, int col, char mych){
	//Decides whether the current element is valid for string

	if (mymatrix[row][col].flag == false && mymatrix[row][col].ch == mych){
		return true;
	}
	return false;
}

void SetAllFalse(cellStruct **&mymatrix, int rows, int cols){	
	//Resets all flags at the end of the loop

	for(int row = 0; row < rows; row++){
		for(int col = 0; col < cols ; col++){
			mymatrix[row][col].flag = false;
		}
	}
}

int main(){
	ifstream inputfile;
	string filename;
	int rows, cols;
	
	cout << "Please enter the number of rows: ";
	cin >> rows;
	cout << "Please enter the number of columns: ";
	cin >> cols;
	cout << "Please enter the name of the input file that contains the matrix: ";
	cin >> filename;
	inputfile.open(filename.c_str());

	while(inputfile.fail()){
		cout << "File cannot be opened." << endl;
		cout << "Please enter the name of the input file again:  ";
		cin >> filename;
		inputfile.open(filename.c_str());
	}

	cellStruct **matrix;   //creating dynamic 2D matrix
	matrix = new cellStruct *[rows];  
	for(int row = 0; row < rows; row++){
		matrix[row] = new cellStruct[cols];
	}
	
	string line;
	int rownum = 0;
	while(getline(inputfile,line)){  //filling matrix according to txt file and setting all flags as false
		int colnum = 0;
		for(int i = 0; i < line.length(); i++){
			matrix[rownum][colnum].ch = line[i];
			matrix[rownum][colnum].flag = false;
			colnum++;
		}
		rownum++;
	}

	string mystring;
	cout << "Please enter a string of bits to search (CTRL+Z to quit): ";

	while(cin >> mystring){
		SetAllFalse(matrix, rows, cols);
		PosStack mystack;
		if(mystring[0] != matrix[0][0].ch){ //true when first index of the string is not equal to first element of the matrix
			cout << "The bit string "<< mystring <<" could not be found." << endl;
			
		}
		else{ //first index is valid
			int current_row = 0;
			int current_col = 0;
			int idx = 0;
			
			while(matrix[0][0].flag == false && idx < mystring.length()-1){ 
				if(isCandidate(matrix,current_row,current_col,mystring[idx])){
					mystack.push(current_row,current_col);
					
					if(current_col < cols && isCandidate(matrix,current_row,current_col +1, mystring[idx +1])){ //first tries east
						current_col++;
						idx++;
					}
					else if(current_row < rows && isCandidate(matrix,current_row +1,current_col, mystring[idx +1])){ //then tries south
						current_row++;
						idx++;
					}
					else{
						matrix[current_row][current_col].flag = true;	
						mystack.pop(current_row,current_col);
						mystack.pop(current_row,current_col); //pops this element for now, but it will be added again in line89.
						
						if(idx > 0){
							idx--;
						}			
					}
				}
			}
			
			if(matrix[0][0].flag == false){
				cout << "The bit string " << mystring << " is found following these cells: " << endl;
				mystack.push(current_row,current_col); //this element was popped in line102, but unlike the others, it couldn't be pushed again. So it is now pushed. 
				PosStack reversed_stack;
				int lastrow,lastcol;

				while(!mystack.isEmpty()){ //reverses the order of the stack
					mystack.pop(lastrow,lastcol);
					reversed_stack.push(lastrow,lastcol);
				}

				while(!reversed_stack.isEmpty()){ //prints the elements of reversed stack
					reversed_stack.pop(lastrow,lastcol);
					cout << "(" << lastrow << "," << lastcol << ") "; 
				}
				cout << endl;
			}
			else{
				cout << "The bit string " << mystring << " could not be found." << endl;
			}
			
		}	
		cout << "---------------------------------------------------------" << endl;
		cout << "Please enter a string of bits to search (CTRL+Z to quit): ";
	}
	for (int row = 0 ; row < rows; row++){ //deleting the matrix at the end of the program.
		delete[] matrix[row];
	}
	delete[] matrix;

	cout << "Program ended successfully!" << endl << endl;
	return 0;
}