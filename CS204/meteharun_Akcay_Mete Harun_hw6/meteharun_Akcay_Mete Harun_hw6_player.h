#ifndef PLAYER_H
#define PLAYER_H

#include "meteharun_Akcay_Mete Harun_hw6_board.h"

using namespace std;

template <class itemType>
class Player{
public:
	Player(Board<itemType> &);

	itemType openCard(int, int);
	bool validMove(int, int) const;

	void increaseNumberOfSuccess();
	int getNumberOfSuccess() const;

private:
	Board<itemType> & board;
	int success;


};

#include "meteharun_Akcay_Mete Harun_hw6_player.cpp"
#endif