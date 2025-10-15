#include "meteharun_Akcay_Mete Harun_hw6_board.h"

template<class itemType>
Board<itemType>::Board(int row, int col){
	Row = row;
	Column = col;
	
	matrix = new cellStruct<itemType> *[row];
	for(int rownum = 0; rownum < Row; rownum++){
		matrix[rownum] = new cellStruct<itemType>[col];
	}

}

template<class itemType>
Board<itemType>::~Board(){

	for(int i = 0; i < Row; i++){
		delete matrix[i];
	}
	delete matrix;
}

template<class itemType>
void Board<itemType>::readBoardFromFile(ifstream &inputfile){
	itemType value;
	string line;

	for(int i = 0; i < Row; i++){
		getline(inputfile,line);
		istringstream myStr(line);

		for(int j = 0; j < Column; j++){
			myStr >> value;
			matrix[i][j].flag = false;
			matrix[i][j].val = value;
		}
	}

}

template<class itemType>
void Board<itemType>::displayBoard() const{
	for(int i = 0; i < Row; i++){
		for(int j= 0; j < Column; j++){
			if(matrix[i][j].flag == true){
				cout << matrix[i][j].val << " ";
			}else{
				cout << "X ";
			}
		}
		cout << endl;
	}
}

template <class itemType>
void Board<itemType>::closeCard(int rownum, int colnum){
	matrix[rownum][colnum].flag = false;
}

template <class itemType>
void Board<itemType>::opencard(int rownum, int colnum){
	matrix[rownum][colnum].flag = true;
}

template <class itemType>
int Board<itemType>::getRow(){
	return Row;
}

template <class itemType>
int Board<itemType>::getColumn(){
	return Column;
}

template <class itemType>
bool Board<itemType>::isClosed(int rownum, int colnum){
	return !(matrix[rownum][colnum].flag);
}

template <class itemType>
itemType &Board<itemType>::getValue(int rownum, int colnum){
	return matrix[rownum][colnum].val;
}