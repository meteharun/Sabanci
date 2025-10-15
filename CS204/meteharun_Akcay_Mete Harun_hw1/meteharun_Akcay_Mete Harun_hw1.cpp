//Mete Harun Akçay, 27979, 06.03.2021

#include <iostream>
#include <string>
#include <fstream>
#include <sstream>
#include <vector>
using namespace std;

string findTheError(int row_num, int col_num, int row,int col, string direction,string orientation){
	//finding if there is an error and return the display message.


	string sentence = "None";

	if (row < 0 || row >= row_num){
		sentence = "Starting point is out of range! Point: " + to_string(row) + "," + to_string(col);
	}
	else if (col < 0 || col >= col_num){
		sentence = "Starting point is out of range! Point: " + to_string(row) + "," + to_string(col);
	}
	else if (direction != "r" && direction != "l" && direction != "u" && direction != "d"){
		sentence = "Invalid input for direction! Direction: " + direction;
	}
	else if (orientation != "CW" && orientation != "CCW"){
		sentence = "Invalid input for orientation! Orientation: " + orientation;
	}


	return sentence;
}


int main(){
	string filename, first_line;
	ifstream myfile;
	int row_num,col_num;

	cout << "Please enter the name of the file: ";
	cin >> filename;
	myfile.open(filename.c_str());

	while(myfile.fail()){
		cout << "File name is incorrect, please enter again: ";
		cin >> filename;
		myfile.open(filename.c_str());
	}

	getline(myfile,first_line);
	istringstream flineStream(first_line);
	flineStream >> row_num >> col_num;
	
	if (row_num < 1 || col_num < 1){            //checking the validity of inputs
		cout << "Invalid number for row and/or column!" << endl;
		return 0;
	}

	vector < vector <char>> matrix(row_num, vector <char> (col_num));  //creating the matrix

	for (int k = 0 ; k < row_num ; k++){      //filling spaces with "-"
		for (int j = 0 ; j < col_num ; j++){
			matrix[k][j] = '-';	
		}
	}

	string line;

	while(getline(myfile,line)){
		istringstream lineStream(line);
		string word, direction, orientation, extraword;
		int row,col;

		if(!(lineStream >> word >> row >> col >> direction >> orientation)){     //checking if elements are less than 5
			cout << "Invalid line! Number of values is different than 5.";
			
		}else{
			if((lineStream >> extraword)){   //checking if elements are more than 5
				cout << "Invalid line! Number of values is different than 5.";
				
			}else{
				string error_sentence = findTheError(row_num,col_num,row,col,direction,orientation); //go to the function
				bool isValid = true;
				if (error_sentence != "None"){
					cout << error_sentence;
				}
				else{ //no input error
					vector<vector<char>> original_matrix(row_num, vector <char>(col_num));


					for(int i = 0; i < row_num; i++){
						for(int j = 0; j < col_num ; j++){
							original_matrix[i][j] = matrix[i][j]; //if filling cannot be done, this matrix will be returned
						}
					}
					if(matrix[row][col] == '-'){ //first letter
						matrix[row][col] = word[0];
					}else{
						isValid = false;
					}
					
					int my_row = row;
					int my_col = col;

					if(orientation == "CW"){ //operations for clockwise
						
						for(int i = 1; i < word.length() ; i++){
							if(direction == "r"){
								if(col < col_num-1 && matrix[row][col+1] == '-'){ //right
									col++;
									matrix[row][col] = word[i];
								}
								else if(row < row_num-1 && matrix[row+1][col] == '-'){ //down
									row++;
									matrix[row][col] = word[i];
								}
								else if(col > 0 && matrix[row][col-1] == '-'){ //left
									col--;
									matrix[row][col] = word[i];
								}
								else if(row > 0 && matrix[row-1][col] == '-'){ //up
									row--;
									matrix[row][col] = word[i];
								}
								else{
									isValid = false;
								}			
							}
							else if(direction == "l"){
								if(col > 0 && matrix[row][col-1] == '-'){ //left
									col--;
									matrix[row][col] = word[i];
								}
								else if(row > 0 && matrix[row-1][col] == '-'){ //up
									row--;
									matrix[row][col] = word[i];
								}
								else if(col < col_num-1 && matrix[row][col+1] == '-'){ //right
									col++;
									matrix[row][col] = word[i];
								}
								else if(row < row_num-1 && matrix[row+1][col] == '-'){ //down
									row++;
									matrix[row][col] = word[i];
								}
								else{
									isValid = false;
								}			
							}
							else if(direction == "u"){
								if(row > 0 && matrix[row-1][col] == '-'){ //up
									row--;
									matrix[row][col] = word[i];
								}
								else if(col < col_num-1 && matrix[row][col+1] == '-'){ //right
									col++;
									matrix[row][col] = word[i];
								}
								else if(row < row_num-1 && matrix[row+1][col] == '-'){ //down
									row++;
									matrix[row][col] = word[i];
								}
								else if(col > 0 && matrix[row][col-1] == '-'){ //left
									col--;
									matrix[row][col] = word[i];
								}
								else{
									isValid = false;
								}

							}
							else if(direction == "d"){
								if(row < row_num-1 && matrix[row+1][col] == '-'){ //down
									row++;
									matrix[row][col] = word[i];
								}
								else if(col > 0 && matrix[row][col-1] == '-'){ //left
									col--;
									matrix[row][col] = word[i];
								}
								else if(row > 0 && matrix[row-1][col] == '-'){ //up
									row--;
									matrix[row][col] = word[i];
								}
								else if(col < col_num-1 && matrix[row][col+1] == '-'){ //right
									col++;
									matrix[row][col] = word[i];
								}
								else{
									isValid = false;
								}
							}
						}
					}

					else{ //CCW
						for(int i = 1; i < word.length() ; i++){
							if(direction == "r"){
								if(col < col_num-1 && matrix[row][col+1] == '-'){ //right
									col++;
									matrix[row][col] = word[i];
								}
								else if(row > 0 && matrix[row-1][col] == '-'){ //up
									row--;
									matrix[row][col] = word[i];
								}	
								else if(col > 0 && matrix[row][col-1] == '-'){ //left
									col--;
									matrix[row][col] = word[i];
								}
								else if(row < row_num-1 && matrix[row+1][col] == '-'){ //down
									row++;
									matrix[row][col] = word[i];
								}
								else{
									isValid = false;
								}			
							}

							else if(direction == "l"){
								if(col > 0 && matrix[row][col-1] == '-'){ //left
									col--;
									matrix[row][col] = word[i];
								}
								else if(row < row_num-1 && matrix[row+1][col] == '-'){ //down
									row++;
									matrix[row][col] = word[i];
								}
								else if(col < col_num-1 && matrix[row][col+1] == '-'){ //right
									col++;
									matrix[row][col] = word[i];
								}
								else if(row > 0 && matrix[row-1][col] == '-'){ //up
									row--;
									matrix[row][col] = word[i];
								}
								else{
									isValid = false;
								}

							}
							else if(direction == "u"){
								if(row > 0 && matrix[row-1][col] == '-'){ //up
									row--;
									matrix[row][col] = word[i];
								}
								else if(col > 0 && matrix[row][col-1] == '-'){ //left
									col--;
									matrix[row][col] = word[i];
								}
								else if(row < row_num-1 && matrix[row+1][col] == '-'){ //down
									row++;
									matrix[row][col] = word[i];
								}
								else if(col < col_num-1 && matrix[row][col+1] == '-'){ //right
									col++;
									matrix[row][col] = word[i];
								}
								else{
									isValid = false;
								}

							}
							else if(direction == "d"){
								if(row < row_num-1 && matrix[row+1][col] == '-'){ //down
									row++;
									matrix[row][col] = word[i];
								}
								else if(col < col_num-1 && matrix[row][col+1] == '-'){ //right
									col++;
									matrix[row][col] = word[i];
								}
								else if(row > 0 && matrix[row-1][col] == '-'){ //up
									row--;
									matrix[row][col] = word[i];
								}
								else if(col > 0 && matrix[row][col-1] == '-'){ //left
									col--;
									matrix[row][col] = word[i];
								}
								else{
									isValid = false;
								}
							}
						}
					}

					if(isValid){
						cout << "\"" << word << "\" was put into the matrix with given starting point: "<<  my_row << "," << my_col << " direction: " << direction << " orientation: " << orientation  << endl;
						for(int i = 0; i < row_num; i++){
							for(int j = 0; j < col_num; j++){
								cout << matrix[i][j] << "  ";
							}
							cout << endl;
						}
					}else{
						for(int i = 0; i < row_num; i++){
							for(int j = 0; j < col_num ; j++){
								matrix[i][j] = original_matrix[i][j]; //back to original matrix since the operation is failed
							}
						}
						cout << "\"" << word << "\"  could not be put into the matrix with given starting point: "<< my_row << "," << my_col << " direction: " << direction << " orientation: " << orientation  << endl;
						for(int i = 0; i < row_num; i++){
							for(int j = 0; j < col_num; j++){
								cout << original_matrix[i][j] << "  ";
							}
							cout << endl;
						}
					}
				}
			}
		}
		cout << endl;
	}

	myfile.close();
	return 0;
}