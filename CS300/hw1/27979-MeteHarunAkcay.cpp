//Mete Harun Akcay, 27979
//30.10.2021


#include <iostream>
#include <string>
#include <vector>
#include <fstream>
#include <queue>

using namespace std;

struct Process{
	string name;
	vector<string> proc;
};

bool isFinished(vector <queue<Process>> V){
	for (int i = 0; i < V.size(); i++){
		if(!V[i].empty()){
			return false;
		}
	}
	return true;
}

int main(){
	string folder, config, output;
	int n_queue, n_process, size;
	cout << "Please enter the process folder name: ";
	cin >> folder;
	config = folder + "/configuration.txt";

	ifstream input;
	input.open(config.c_str());
	input >> n_queue;
	input >> n_process;
	input >> size;
	input.close();

	vector <string> processname_vector;
	vector <vector<string>> process_vector;
	vector <Process> p_vector;

	for (int i = 1; i <= n_process; i++){
		string proc = "PC" + to_string(i);
		ifstream p_file;
		string p_name = folder + "/p" + to_string(i) + ".txt";
		p_file.open(p_name.c_str());
		vector <string> process;
		string word;
		while(p_file >> word){
			process.push_back(word);
		}
		processname_vector.push_back(proc);
		process_vector.push_back(process);
		p_file.close();
	}

	for(int i = 0; i < process_vector.size(); i++){
		Process p;
		p.name = processname_vector[i];
		for(int j = 0; j < process_vector[i].size(); j++){
			p.proc.push_back(process_vector[i][j]);
		}
		p_vector.push_back(p);
	}

	vector<queue<Process>> q_vector(n_queue);

	for(int k = 0; k < p_vector.size(); k++){
		q_vector[0].push(p_vector[k]);
	}
	
	int counter = 0;
	ofstream o_file(folder + "/output.txt");

	while(!isFinished(q_vector)){

		if(counter == size){
			counter = 0;
			for(int n = 1; n < q_vector.size(); n++){
				while(!(q_vector[n].empty())){
					q_vector[0].push(q_vector[n].front());
					o_file << "B, " <<  q_vector[n].front().name << ", Q" << q_vector.size()  << endl;
					q_vector[n].pop();
				}
			}
		}
		else{
			int idx = 0;
			Process new_p;
			counter++;
			for(int i = 0; i < q_vector.size(); i++){
				if(!q_vector[i].empty()){
					new_p = q_vector[i].front();
					q_vector[i].pop();
					idx = i;
					break;
				}
			}
			if(new_p.proc[0] == "1" && idx != q_vector.size() -1 ){
				if(new_p.proc[1] == "-"){
					new_p.proc.erase(new_p.proc.begin());
					o_file << "E, " << new_p.name << ", QX"   << endl;
				}else{
					new_p.proc.erase(new_p.proc.begin());
					q_vector[idx+1].push(new_p);
					o_file << "1, " << new_p.name << ", Q" << q_vector.size() - idx -1  << endl;
				}
			}
			else if(new_p.proc[0] == "1" && idx == q_vector.size() -1 ){
				if(new_p.proc[1] == "-"){
					new_p.proc.erase(new_p.proc.begin());
					o_file << "E, " << new_p.name << ", QX"   << endl;
				}else{
					new_p.proc.erase(new_p.proc.begin());
					q_vector[idx].push(new_p);
					o_file << "1, " << new_p.name << ", Q" << q_vector.size() - idx   << endl;
				}	
			}
			else if(new_p.proc[0] == "0"){
				if(new_p.proc[1] == "-"){
					new_p.proc.erase(new_p.proc.begin());
					o_file << "E, " << new_p.name << ", QX"   << endl;
				}else{
					new_p.proc.erase(new_p.proc.begin());
					q_vector[idx].push(new_p);
					o_file << "0, " << new_p.name << ", Q" << q_vector.size() - idx   << endl;
				}
			}

	}
	}
	
	output = folder + "/output.txt";
	cout << "When all processes are completed, you can find execution sequence in \"" << output << "\"." << endl;
	return 0;
}