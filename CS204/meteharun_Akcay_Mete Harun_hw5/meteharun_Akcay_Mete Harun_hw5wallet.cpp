//Mete Harun Akcay, 27979

#include "meteharun_Akcay_Mete Harun_hw5wallet.h"

using namespace std;

Wallet::Wallet(){
	size = 0;
	arr = new Money [size];
	
}
Wallet::~Wallet(){
	delete [] arr;
}
Wallet::Wallet(const Wallet &rhs){
	*this = rhs;
	
}
int Wallet::getsize() const{
	return size;
}
Money Wallet::getIndex(int num) const{
	return arr[num];
}

const Wallet &Wallet::operator=(const Wallet & rhs){ //make the lhs equal to rhs with the loop that takes each element in rhs and assign it to lhs
	int new_size = rhs.size;
	if(&rhs != this) {
        this->arr = new Money[new_size];

        for(int i = 0; i < rhs.size; i++) {
            this->arr[i].amount = rhs.arr[i].amount;
            this->arr[i].currency = rhs.arr[i].currency;
        }

        this->size = rhs.size;
    }
    return *this;

}


Wallet Wallet::operator+(const Money &rhs) const{
	bool isNew = true; //will be false if the rhs.currency is in wallet

	Wallet new_wal(*this);
	int size = this->size;

	for(int i = 0; i < size; i++){
		if(new_wal.arr[i].currency == rhs.currency){
			new_wal.arr[i].amount += rhs.amount;
			isNew = false;
		}
	}

	if(isNew){
		int new_size = size + 1; //increment size since there is a new element
		Money *temp = new Money[new_size];
		for(int j = 0; j < size; j++){
			temp[j].currency = new_wal.arr[j].currency;
			temp[j].amount = new_wal.arr[j].amount;
		}

		temp[size].currency = rhs.currency; //since size = new_size-1, this will be the last element of new wallet 
		temp[size].amount = rhs.amount;

		delete [] new_wal.arr;
		new_wal.arr = temp;
		new_wal.size++;
	}
	return new_wal;
}

Wallet Wallet::operator-(const Money &rhs) const {
	bool isRemoved = false; //will be true when rhs.amount is equal to amount of the currency in wallet
    Wallet new_wal(*this);
    int size = this->size;
    for(int i = 0; i < size; i++) {
        if(new_wal.arr[i].currency == rhs.currency) {
			if(rhs.amount < new_wal.arr[i].amount){
				new_wal.arr[i].amount -= rhs.amount;
			}else if (rhs.amount == new_wal.arr[i].amount){
				new_wal.arr[i].amount -= rhs.amount;
				isRemoved = true;
			}         
        }
    }
    if(isRemoved) {
        Money *temp = new Money[size - 1];
        for(int i = 0; i < size; i++) {
			if(new_wal.arr[i].amount  != 0) {
                temp[i].amount = new_wal.arr[i].amount;
                temp[i].currency = new_wal.arr[i].currency;
            }
        }
        delete[] new_wal.arr;
        new_wal.arr = temp;
        new_wal.size--;
    }
    return new_wal;
}

Wallet Wallet::operator+(const Wallet &rhs) const{
	int same_currencies = 0;
	Wallet new_wal(*this);
	int size = this->size;


	for(int i = 0; i < size; i++){
		for(int j = 0; j < rhs.getsize(); j++){
			if (this->arr[i].currency == rhs.arr[j].currency){
				same_currencies++;
				new_wal.arr[i].amount += rhs.arr[j].amount;
			}
		}
	}

	int new_size = this->size + rhs.getsize() - same_currencies;
	Money *temp = new Money [new_size];
	for(int i = 0; i < size; i++) {
		if(new_wal.arr[i].amount  != 0) {
			temp[i].amount = new_wal.arr[i].amount;
            temp[i].currency = new_wal.arr[i].currency;
         }
      }
	
	int idx = size;
	for(int j = 0; j < rhs.getsize(); j++){
		bool doesExist = false;
		for(int k = 0; k < size; k++){
			if(new_wal.arr[k].currency == rhs.arr[j].currency){
				doesExist = true;
			}
		}
		if(!doesExist){
			temp[idx].amount = rhs.arr[j].amount;
			temp[idx].currency = rhs.arr[j].currency;
			idx++;
		}
	}
	delete[] new_wal.arr;
	new_wal.arr = temp;
	new_wal.size = new_size;
	return new_wal;
	
}

const Wallet &Wallet::operator+=(const Wallet &rhs){
	/*Wallet new_wal = *this;
	new_wal = new_wal + rhs;
	return new_wal;*/

	for(int k = 0; k < rhs.getsize(); k++){
		*this = *this + rhs.arr[k];
	}
	return *this;
	//i got help from a friend in this overload after hundreds of trials.
}

ostream &operator<<(ostream &os, const Wallet &rhs){
	for (int i = 0; i < rhs.getsize(); i++ ){
		if(i != rhs.getsize() -1){
			os << rhs.getIndex(i).currency << " " << rhs.getIndex(i).amount << " - ";
		}else{
			os << rhs.getIndex(i).currency << " " << rhs.getIndex(i).amount;
		}
		 
	}

	return os;
}

bool operator==(Wallet lhs, Wallet rhs){
	int checks = 0;
	for(int i = 0; i < lhs.getsize(); i++){
		for(int j = 0; j < rhs.getsize(); j++){
			if(rhs.getIndex(j).currency == lhs.getIndex(i).currency && rhs.getIndex(j).amount == lhs.getIndex(i).amount){
				checks++;
			}

		}
	}
	return (checks == lhs.getsize());
}
bool operator>=(Wallet lhs, Money rhs){
	
	for(int i = 0; i < lhs.getsize(); i++){
		if(lhs.getIndex(i).currency == rhs.currency && lhs.getIndex(i).amount >= rhs.amount){
			return true;
		}
	}

	return false;

}

bool operator<=(Money lhs, Wallet rhs){
	return rhs >= lhs;
}
