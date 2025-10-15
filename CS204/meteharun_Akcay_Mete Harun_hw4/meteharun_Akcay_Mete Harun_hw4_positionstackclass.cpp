//Mete Harun Akcay, 27979, 03.04.2021
//this cpp file is very similar to Queenstack.cpp which was used in lab. I made little changes and modified it to PositionStack

#include <iostream>
#include "positionstack.h"
using namespace std;

//************************************************
// Constructor to generate an empty stack.       *
//************************************************
PosStack::PosStack()
{
	top = NULL; 
}

PosStack::~PosStack(){
	StackNode *node;
	while(top!=NULL){
		node = top;
		top = top->next;
		delete node;
	}
}

//************************************************
// Member function push pushes the argument onto *
// the stack.                                    *
//************************************************
void PosStack::push(int &row, int &col)
{
	StackNode *newNode;

	// Allocate a new node & store Num
	newNode = new StackNode(Position(row,col));
	

	// If there are no nodes in the list
	// make newNode the first node
	if (isEmpty())
	{
		top = newNode;
		newNode->next = NULL;
	}
	else	// Otherwise, insert NewNode before top
	{
		newNode->next = top;
		top = newNode;
	}
}

//****************************************************
// Member function pop pops the value at the top     *
// of the stack off, and copies it into the variable *
// passed as an argument.                            *
//****************************************************
void PosStack::pop(int &row, int &col)
{
	StackNode *temp;

	if (!isEmpty())
	// pop value off top of stack
	{
		row = top->position.row;
		col = top->position.col;

		temp = top->next;
		delete top;
		top = temp;
	}
}

//****************************************************
// Member funciton isEmpty returns true if the stack *
// is empty, or false otherwise.                     *
//****************************************************
bool PosStack::isEmpty(void)
{
	bool status;

	if (top == NULL)
		status = true;
	else
		status = false;

	return status;
}

