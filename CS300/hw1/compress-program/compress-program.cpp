// 18.11.2021
// Mete Harun Akçay, 27979

#include <iostream>
#include "Hashtable.h"
#include <string>
#include <fstream>
#include <vector>
using namespace std;


int main(){
	Cell mycell;
	mycell.code = "-";
	mycell.key = -1;

	HashTable<Cell> mytable(mycell,4096);

	ifstream input;
	string fname = "compin.txt";
	char ch;
	string sentence = "";

	input.open(fname.c_str());

	while(!input.eof()){
		input.get(ch);
		sentence += ch;
	}
	sentence = sentence.substr(0,sentence.length()-1);
	input.close();

	for(int i = 1; i < 256; i++){

		string stoc = "";
		stoc += (unsigned char)i;
		Cell newc;
		newc.code = stoc;
		newc.key = i;
		mytable.insert(newc);
	}

	int pos = 0;
	int l = 1;
	
	string codes = "";
	int counter = 256;

	while(pos < sentence.length()){
		//string subsentence = sentence.substr(pos,l);
		
		Cell cell;
		cell.code = sentence.substr(pos,l);
		cell.key = counter;
		while(mytable.getIndex(cell) != -1 && pos + l <= sentence.length()){
			
			l++;
			cell.code = sentence.substr(pos,l);

		}

		mytable.insert(cell);
		counter++;

		Cell n_cell;
		n_cell.code = sentence.substr(pos,l-1);
		n_cell.key = 2500;

		//string mystr = to_string(mytable.findPos(n_cell));
		Cell lastcell;
		lastcell.code = n_cell.code;
		lastcell.key = 3000;
		
		string mystr = to_string(mytable.find(lastcell).key);
		codes += mystr + " ";
		
		pos = pos + l - 1;
		l = 1;
		
	}
	
	ofstream o_file("compout.txt");
	o_file << codes;
	

	return 0;
}