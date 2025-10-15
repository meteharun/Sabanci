//Mete Harun Akcay, 27979, 03.04.2021
//this header file is very similar to Queenstack.h which was used in lab. I made little changes and modified it to PositionStack

#define _CRT_SECURE_NO_WARNINGS
#ifndef _POSSTACK
#define _POSSTACK
#include <iostream>
using namespace std;

struct Position 
{
	int row, col; //Identifies position of a specific cell, Position(0,0) -> top left corner of the board
	Position(int x_ = 0, int y_ = 0) : row(x_), col(y_) {};
};

struct StackNode
{
	Position position;
	StackNode *next;
	StackNode(Position myposition = Position(), StackNode* n = NULL) :position(myposition), next(n) {};
};

class PosStack{
private:
	StackNode *top;

public:
	PosStack();
	~PosStack();
	void push(int&,int&);
	void pop(int&, int&);
	bool isEmpty(void);
};



#endif
