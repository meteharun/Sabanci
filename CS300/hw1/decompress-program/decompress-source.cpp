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

	HashTable<string> newtable("-1",4096);

	for(int i = 1; i < 256; i++){
	string stoc2 = "";
	stoc2 += (unsigned char)i;
	newtable.insert(stoc2);
	}
	
	v_decompress.push_back(newtable.get(code_v[0]));
	
	
	for(int i = 1; i < code_v.size(); i++){
		if(newtable.get(code_v[i]) == "-1"){
			string decomp = v_decompress[v_decompress.size()-1] + v_decompress[v_decompress.size()-1][0];
			newtable.insert(decomp);
			v_decompress.push_back(decomp);
		}
		else{
			v_decompress.push_back(newtable.get(code_v[i]));
			string decomp = v_decompress[v_decompress.size()-2] + v_decompress[v_decompress.size()-1][0];
			newtable.insert(decomp);

		}
	}

	ofstream newo_file("decompout.txt");
	for(int i = 0; i < v_decompress.size(); i ++){
		newo_file << v_decompress[i];
	}



	return 0;
}