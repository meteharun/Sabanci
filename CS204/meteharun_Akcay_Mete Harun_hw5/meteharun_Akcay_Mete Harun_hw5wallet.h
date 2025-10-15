//Mete Harun Akcay, 27979

#ifndef _WALLET
#define _WALLET


#include <iostream>
#include <string>
#include <sstream>

using namespace std;

struct Money{
	string currency;
	double amount;
};

class Wallet{
public:
	Wallet();
	~Wallet();
	Wallet(const Wallet &);

	int getsize() const;
	Money getIndex(int) const;

	const Wallet & operator=(const Wallet&);
	const Wallet & operator+=(const Wallet &);
	Wallet operator+(const Money &) const;
	Wallet operator-(const Money &) const;
	Wallet operator+(const Wallet&) const;

	
private:
	int size;
	Money *arr;

};
ostream &operator<<(ostream &, const Wallet&);
bool operator==(Wallet,Wallet);
bool operator >=(Wallet,Money);
bool operator <=(Money,Wallet);


#endif