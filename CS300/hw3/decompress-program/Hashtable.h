#ifndef HASHTABLE_H
#define HASHTABLE_H

#include <iostream>
#include <vector>
#include <string>

using namespace std;

struct Cell{
	string code;
	int key;
	Cell() {
	}


};


template <class HashedObj>
class HashTable
{
public:
explicit HashTable( const HashedObj & notFound, int size = 101 );
HashTable( const HashTable & rhs )
    : ITEM_NOT_FOUND( rhs.ITEM_NOT_FOUND ),
    array( rhs.array ), currentSize( rhs.currentSize ) { }


    //const HashedObj & find( const HashedObj & x ) const;
	
	const bool gibtEs(const HashedObj & x) const;

    void makeEmpty( );
    void insert( const HashedObj & x );
    void remove( const HashedObj & x );

    const HashTable & operator=( const HashTable<HashedObj> & rhs );
	const bool operator==( const HashTable<HashedObj> & rhs );
	const bool operator!=( const HashTable<HashedObj> & rhs );

    enum EntryType { ACTIVE, EMPTY, DELETED };

	const HashedObj get(int idx) const;
	int getIndex( const HashedObj & x) const;
	int findPos( const HashedObj & x ) const;
	const HashedObj & HashTable<HashedObj>::find( const HashedObj & x ) const;
private:
	struct HashEntry
{
	HashedObj element;
	EntryType info;

    HashEntry( const HashedObj & e = HashedObj( ), EntryType i = EMPTY )
      : element( e ), info( i ) { };
};
            
	vector<HashEntry> array;
    int currentSize;
    const HashedObj ITEM_NOT_FOUND;
	
    bool isActive( int currentPos ) const;
    
    void rehash( );
	
};



#include "Hashtable.cpp"
#endif