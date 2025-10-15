#include "meteharun_Akcay_Mete Harun_hw6_player.h"

template <class itemType>
Player<itemType>::Player(Board<itemType> &myboard)
: board(myboard)
{
	success = 0;
}

template <class itemType>
itemType Player<itemType>::openCard(int rownum, int colnum){
	board.opencard(rownum,colnum);
	return board.getValue(rownum, colnum);
}

template <class itemType>
bool Player<itemType>::validMove(int rownum, int colnum) const{
	if (rownum > board.getRow() || rownum < 0 || colnum > board.getColumn() || colnum < 0){
		return false;
	}
	if (!(board.isClosed(rownum,colnum))){
		return false;
	}
	return true;
}

template <class itemType>
void Player<itemType>::increaseNumberOfSuccess(){
	success++;
}

template <class itemType>
int Player<itemType>::getNumberOfSuccess() const{
	return success;
}