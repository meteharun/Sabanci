// 18.11.2021
// Mete Harun Akçay, 27979

#include <iostream>
#include "Hashtable.h"
#include <string>
#include <fstream>
#include <vector>
using namespace std;


int main(){
	

	ifstream new_file;
	string new_f = "compout.txt";
	string line;
	int num;
	vector<int> code_v;
	new_file.open(new_f.c_str());
	
	//getline(new_file,line);
	
	while(new_file >> num){
		code_v.push_back(num);
	}
	new_file.close();



	vector <string> v_decompress;
	string decompressed = "";

	Cell mycell;
	mycell.code = "-";
	mycell.key = -1;

	HashTable<Cell> newtable(mycell,4096);

	

	for(int i = 1; i < 256; i++){

		string stoc = "";
		stoc += (unsigned char)i;
		Cell newc;
		newc.code = stoc;
		newc.key = i;
		newtable.insert(newc);
	}
	
	v_decompress.push_back(newtable.get(code_v[0]).code);
	
	int keynum = 256;
	for(int i = 1; i < code_v.size(); i++){
		if(newtable.get(code_v[i]).code == "-"){
			string decomp = v_decompress[v_decompress.size()-1] + v_decompress[v_decompress.size()-1][0];
			Cell newcell;
			newcell.code = decomp;
			newcell.key = keynum;
			newtable.insert(newcell);
			v_decompress.push_back(decomp);
			keynum++;
		}
		else{
			v_decompress.push_back(newtable.get(code_v[i]).code);
			string decomp = v_decompress[v_decompress.size()-2] + v_decompress[v_decompress.size()-1][0];
			Cell lastcell;
			lastcell.code = decomp;
			lastcell.key = keynum;
			newtable.insert(lastcell);
			keynum++;

		}
	}

	ofstream newo_file("decompout.txt");
	for(int i = 0; i < v_decompress.size(); i ++){
		newo_file << v_decompress[i];
	}



	return 0;
}