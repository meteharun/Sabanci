#include "Hashtable.h"



template <class HashedObj>
HashTable<HashedObj>::HashTable( const HashedObj & notFound, int size )
    : ITEM_NOT_FOUND( notFound ), array( nextPrime( size ) )
{
    makeEmpty( );
}


template <class HashedObj>
int HashTable<HashedObj>::findPos( const HashedObj & x ) const
{
	int i = 0;   // number of collusions
               
	int p = hashf( x, array.size( ) ); // current position

	while( array[ p ].info != EMPTY && array[ p ].element != x ) {

		p++;  // add the difference

			if( p >= array.size() )             // perform the mod
				p = 0;                // if necessary
	}

	return p;
};


template <class HashedObj>
bool HashTable<HashedObj>::isActive( int currentPos ) const
{
    return array[ currentPos ].info == ACTIVE;
};

template <class HashedObj>
        void HashTable<HashedObj>::remove( const HashedObj & x )
        {
            int currentPos = findPos( x );

            if( isActive( currentPos ) )
                array[ currentPos ].info = DELETED;
        };



template <class HashedObj>
void HashTable<HashedObj>::insert( const HashedObj & x )
{
            // Insert x as active
	int currentPos = findPos( x );

	if( isActive( currentPos ) )
		return;

    array[ currentPos ] = HashEntry( x, ACTIVE );

            // enlarge the hash table if necessary 
	if( ++currentSize >= array.size( ) / 2 )
		rehash( );
};

template <class HashedObj>
void HashTable<HashedObj>::rehash( )
{
    vector<HashEntry> oldArray = array;

    // Create new double-sized, empty table
    array.resize( nextPrime( 2 * oldArray.size( ) ));

    for( int j = 0; j < array.size( ); j++ )
        array[ j ].info = EMPTY;

    // Copy table over
    currentSize = 0;
    for( int i = 0; i < oldArray.size( ); i++ )
        if( oldArray[ i ].info == ACTIVE )
            insert( oldArray[ i ].element );
};


bool isPrime( int n )
{
    if( n == 2 || n == 3 )
        return true;

    if( n == 1 || n % 2 == 0 )
        return false;

    for( int i = 3; i * i <= n; i += 2 )
        if( n % i == 0 )
            return false;

    return true;
};


int nextPrime( int n )
{
    if( n % 2 == 0 )
        n++;

    for( ; !isPrime( n ); n += 2 )
        ;

    return n;
};

template <class HashedObj>
void HashTable<HashedObj>::makeEmpty( )
{
    vector<HashEntry> oldArray = array;

    // Create new double-sized, empty table
    array.resize( nextPrime( 2 * oldArray.size( ) ));

    for( int j = 0; j < array.size( ); j++ )
        array[ j ].info = EMPTY;

    // Copy table over
    currentSize = 0;
    for( int i = 0; i < oldArray.size( ); i++ )
        if( oldArray[ i ].info == ACTIVE )
            insert( oldArray[ i ].element );
};

template <class HashedObj>
int HashTable<HashedObj>::getIndex(const HashedObj & x) const {
	int curr_idx = findPos(x);
	if(isActive(curr_idx)){
		return curr_idx;
	}
	return -1;

};

template <class HashedObj>
const HashedObj HashTable<HashedObj>::get(int i) const {
	
	if(isActive(i)){
		return array[i].element;
	}

	return ITEM_NOT_FOUND;

};

template<class HashedObj>
const HashTable<HashedObj> & HashTable<HashedObj>::operator=(const HashTable<HashedObj> & rhs){
	makeEmpty();
	this.ITEM_NOT_FOUND = rhs.ITEM_NOT_FOUND;
	this.currentSize = rhs.currentSize();
	this.array = rhs.array;

	return this;
	
}

template<class HashedObj>
const bool HashTable<HashedObj>::operator==(const HashTable<HashedObj> & rhs){
	return (this.ITEM_NOT_FOUND == rhs.ITEM_NOT_FOUND && this.currentSize = rhs.currentSize() && this.array = rhs.array);
	
}

template<class HashedObj>
const bool HashTable<HashedObj>::operator!=(const HashTable<HashedObj> & rhs){
	return (!(this.ITEM_NOT_FOUND == rhs.ITEM_NOT_FOUND && this.currentSize = rhs.currentSize() && this.array = rhs.array));
	
}


int hashf(string a, int b){ 
  //  int total = 0;
  //  for (int x = 0; x < a.length();x++) {
  //      total += 1;
  // 
  //  }
	 //return total % b;

	return ((unsigned char)a[0] % b);
};

int hashf(int a, int b){ 
    return 0;

};

int hashf(Cell x, int tablesize){
	return ((unsigned char)x.code[0] % tablesize);
};


bool operator==(const Cell & lhs, const Cell & rhs){
	return (lhs.code == rhs.code);
};

bool operator!=(const Cell & lhs, const Cell & rhs){
	return (lhs.code != rhs.code);
};

bool operator!=(const Cell & lhs, const string & str){
	return (lhs.code != str);
};

bool operator==(const Cell & lhs, const string & str){
	return (lhs.code == str);
};

template <class HashedObj>
const HashedObj & HashTable<HashedObj>::find( const HashedObj & x ) const
{
    int currentPos = findPos( x );

    if (isActive( currentPos )) 
        return array[ currentPos ].element; 
 
    return   ITEM_NOT_FOUND;
}
