//Mete Harun Akcay, 27979

#include <iostream>
#include <string>
#include <fstream>
#include <vector>
#include <list>
#include <deque>
#include <sstream>
using namespace std;



bool isIn(string w, vector<string>v){
	for(int i = 0; i < v.size(); i++){
		if(v[i] == w){
			return true;
		}
	}
	return false;

}

bool deleteReach(string word1, string word2){
	if(word1.length() == word2.length()+1){
		for(int i = 0; i < word1.length(); i++){
			string new_word = word1;
			string n_word = new_word.replace(i,1,"");
			
			if (n_word == word2){
				return true;
			}
		}
	}
	return false;
}

bool insertReach(string word1, string word2){
	if(word1.length() == word2.length()-1){
		for(int i = 0; i < word2.length(); i++){
			string new_word = word2;
			string n_word = new_word.replace(i,1,"");
			
			if (n_word == word1){
				return true;
			}
		}
	}
	return false;
}

bool changeReach(string word1, string word2){
	if(word1.length() == word2.length()){
		for(int i = 0; i < word1.length();i++){
			string new_word = word1;
			string n_word = new_word.replace(i,1,word2.substr(i,1));

			if(n_word == word2){
				return true;
			}
		}
	}
	return false;

}
vector<string> createVec(string sentence){
	vector<string> v;
	stringstream ss(sentence);
	string word;
	while(ss >> word){
		v.push_back(word);
	}
	return v;
}


struct Element{
	string name;
	int index;
};


struct Vertex{
	Element element;
	string path;
	int distance;
};

string shortestDistance(vector<vector<Element>> v,Element start, Element end){
	deque<Vertex> queue;
	vector<bool> visited(v.size(),false);
	Vertex vtx;
	vtx.element = start;
	vtx.distance = 0; 
	vtx.path = start.name; 

	queue.push_front(vtx);
	bool found = false;

	while(queue.size() > 0 || found == false){
		if(queue.size() == 0){
			return "no";
		}
		Vertex current_v = queue.back();
		int current = current_v.element.index;
		int dist = current_v.distance;
		string path = current_v.path;
		queue.pop_back();
		visited[current] = true;

		for(int i = 0; i < v[current].size(); i++){
			if(visited[v[current][i].index] == false){
				if(v[current][i].name == end.name){
					found = true;
					
					path = path + " " + v[current][i].name;
					return path;
				}
				else{
					Vertex new_v;
					new_v.distance = dist +1;
					new_v.element = v[current][i];
					new_v.path = path + " " + v[current][i].name;
					queue.push_front(new_v);
				}
			}
		}
	}
	return "NO";
}

int shortestDistances(vector<vector<Element>> v,Element start, Element end){
	deque<Vertex> queue;
	vector<bool> visited(v.size(),false);
	Vertex vtx;
	vtx.element = start;
	vtx.distance = 0; //
	vtx.path = start.name; //
	queue.push_front(vtx);
	bool found = false;
	

	while(queue.size() > 0 || found == false){
		Vertex current_v = queue.back();
		int current = current_v.element.index;
		int dist = current_v.distance;
		string path = current_v.path;
		queue.pop_back();
		visited[current] = true;

		for(int i = 0; i < v[current].size(); i++){
			if(visited[v[current][i].index] == false){
				if(v[current][i].name == end.name){
					found = true;
					
					path = path + " " + v[current][i].name;
					return dist +1;
				}
				else{
					Vertex new_v;
					new_v.distance = dist +1;
					new_v.element = v[current][i];
					new_v.path = path + " " + v[current][i].name;
					path = path + " " + v[current][i].name ;
					queue.push_front(new_v);
				}
			}
		}
	}
	return -1;
}


int findIdx(vector<vector<string>> v, string w){
	for(int i = 0; i < v.size();i++){
		if(v[i][0] == w){
			return i;
		}
	}
	return -1;
}

string findDiff(string word1, string word2){
	string sentence;
	if(insertReach(word1,word2)){
		for(int i = 0; i < word2.length(); i++){
			string new_word = word2;
			string n_word = new_word.replace(i,1,"");
			
			if (n_word == word1){
				sentence = word2 +" (insert " + word2.at(i) + " after position " + to_string(i) + ")";
				return sentence;
			}
		}
	}
	else if(deleteReach(word1,word2)){
		for(int i = 0; i < word1.length(); i++){
			string new_word = word1;
			string n_word = new_word.replace(i,1,"");
			
			if (n_word == word2){
				sentence = word2 + " (delete " + word1.at(i) + " at position " + to_string(i+1) + ")";
				return sentence;
			}
		}
	}
	else{
		for(int i = 0; i < word1.length();i++){
			string new_word = word1;
			string n_word = new_word.replace(i,1,word2.substr(i,1));

			if(n_word == word2){
				sentence = word2 + " (change " + word1.at(i) + " at position " +to_string(i+1) + " to " + word2.at(i) + ")";
				return sentence;
			}
		}
	}
	return "-";
}

vector<string> updatedVector(vector<string> & v, int dist){
	vector<string> sentence_v;
	sentence_v.push_back(v[0]);
	int size = v.size();
	for(int i = 0; i < size-1;i++){
		if(!deleteReach(v[i],v[i+1]) && !changeReach(v[i],v[i+1]) && !insertReach(v[i],v[i+1])){
			v.erase(v.begin() + i);
			size--;
			i--;
		}
	}
	
	for(int i = 0; i < size-2; i++){
		if(deleteReach(v[i],v[i+2]) || changeReach(v[i],v[i+2]) || insertReach(v[i],v[i+2])){
			v.erase(v.begin() + i+1);
			size--;
			i--;
		}
	}
	
	for(int i = 1; i < v.size(); i++){
		string difference = findDiff(v[i-1],v[i]);
		sentence_v.push_back(difference);
	}

	return sentence_v;
}


int main(){

	ifstream file;
	string filename = "words.txt";
	string  word;
	vector <string> v;

	file.open(filename.c_str());

	while(file >> word){
		v.push_back(word);
	}

	file.close();

	vector<vector<string>> adj_lists;
	for(int i = 0; i < v.size() ; i++){
		vector<string> adj_list;
		adj_list.push_back(v[i]);
		for(int j= 0; j < v.size(); j++){
			if(j != i){
				if(deleteReach(v[i],v[j]) || insertReach(v[i],v[j]) || changeReach(v[i],v[j])){
					adj_list.push_back(v[j]);
				}
			}
		}adj_lists.push_back(adj_list);
	}
	vector<vector<Element>> all_elements;
	for(int i = 0; i < adj_lists.size(); i++){
		vector<Element> elements;

		for(int j = 0; j< adj_lists[i].size();j++){
			Element element;
			element.name = adj_lists[i][j];
			int idx = findIdx(adj_lists,adj_lists[i][j]);
			element.index = idx;
			elements.push_back(element);
		}
		all_elements.push_back(elements);
	}

	string word1,word2;
	cout << "Enter the words: ";
	cin >> word1 >> word2;

	

	while(word1.substr(0,1) != "*"){

		if(!isIn(word1,v) && !isIn(word2,v)){
			cout << "Both of the words \"" << word1 << "\" and \"" << word2 << "\" are not in the list!" << endl;
		}
		else if(!isIn(word1,v)){
			cout << "The word \"" << word1 << "\" is not in the list!" << endl;
		}
		else if(!isIn(word2,v)){
			cout << "The word \"" << word2 << "\" is not in the list!" << endl;
		}
		else{
			Element e1, e2;
			e1.name = word1;
			e1.index = findIdx(adj_lists,word1);
			e2.name = word2;
			e2.index = findIdx(adj_lists,word2);
			
			if(shortestDistance(all_elements,e1,e2) == "no"){
				cout << "There is no way from " << e1.name << " to " << e2.name << endl;


			}
			else{
				string sentence = shortestDistance(all_elements,e1,e2);
				vector<string> my_vec = createVec(sentence);

				int dist = shortestDistances(all_elements,e1,e2);
			
				my_vec = updatedVector(my_vec, dist);
				for(int i = 0; i < my_vec.size(); i++){
					cout << my_vec[i] << endl;
				}
				
				
			}
			
		}
				
		//cout << endl;
		cout << "Enter the words: ";
		cin >> word1 >> word2;

		
	}

	return 0;
}