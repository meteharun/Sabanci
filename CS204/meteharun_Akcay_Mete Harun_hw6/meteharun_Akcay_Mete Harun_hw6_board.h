#ifndef BOARD_H
#define BOARD_H

#include <iostream>
#include <fstream>
#include <string>
#include <sstream>

using namespace std;

template<class itemType>
struct cellStruct{
	itemType val;
	bool flag;
};

template<class itemType>
class Board{
public:
	Board(int,int);
	~Board();

	void readBoardFromFile(ifstream &);
	void displayBoard() const;
	void opencard(int, int);
	void closeCard(int,int);
	int getRow();
	int getColumn();
	bool isClosed(int, int);
	itemType &getValue(int, int); 
	
private:
	cellStruct<itemType> **matrix;
	int Row, Column;


};



#include "meteharun_Akcay_Mete Harun_hw6_board.cpp"
#endif