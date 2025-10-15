#include <iostream>
#include <string>
#include <fstream>
#include <sstream>
#include <vector>
using namespace std;

bool timeCheck(string time) {
	if (time.length() != 5) 
		return false;	

	if (!isdigit(time[0]) || !isdigit(time[1]) || !isdigit(time[3]) || !isdigit(time[4]) || time[2] != ':')
		return false;

	if (time[0] - '0' > 2) 
		return false;	

	if (time[0] == '2' && time[1] - '0' > 3) 
		return false;	

	if (time[3] - '0' > 5) 
		return false;

	return true;
}

vector<vector<string>> getRoutesFromFile(ifstream& file, string location) {
	vector<vector<string>> routes;
	string line, id, dep, dest;
	while (getline(file, line)) {
		istringstream ss(line);
		ss >> id >> dep >> dest;

		if (location == dep) {
			vector<string> tmp;
			tmp.push_back(id);
			tmp.push_back(dest);
			routes.push_back(tmp);
		}
	}
	file.clear();
	file.seekg(0);
	return routes;
}

bool isAvailable(string user_time, string trip_time) {
	return (user_time <= trip_time);
}

void displayAvailableRoutes(ifstream& file, vector<vector<string>> routes, string location, string time) {
	string id, start, line;

	for (int i = 0; i < routes.size(); i++) {
		while (getline(file, line)) {
			istringstream ss(line);
			ss >> id >> start;

			if (id == routes[i][0] && isAvailable(time, start)) {
				cout << location << " " << routes[i][1] << " " << start << endl;
			}
		}
		file.clear();
		file.seekg(0);
	}
}

int main() {
	string route_filename, times_filename, location, start;
	ifstream route_file, times_file;

	cout << "Please enter a filename for route database: ";
	cin >> route_filename;

	route_file.open(route_filename.c_str());
	while (route_file.fail()) {
		cout << "cannot open routes database file" << endl;
		route_file.clear();
		cout << "Please enter a filename for route database: ";
		cin >> route_filename;
		route_file.open(route_filename.c_str());
	}

	cout << "Please enter a filename for time database: ";
	cin >> times_filename;

	times_file.open(times_filename.c_str());
	while (times_file.fail()) {
		cout << "cannot open times database file" << endl;
		times_file.clear();
		cout << "Please enter a filename for time database: ";
		cin >> times_filename;
		times_file.open(times_filename.c_str());
	}

	cout << "Please enter departure location: ";
	cin >> location;

	while (location != "EXIT") {
		cout << "Please enter start time of travel: ";
		cin >> start;
		while (!timeCheck(start)) {
			cout << "Time is not in correct format" << endl;
			cout << "Please enter start time of travel: ";
			cin >> start;
		}
		vector<vector<string>> routes = getRoutesFromFile(route_file, location);
		cout << "The search results are:" << endl;
		displayAvailableRoutes(times_file, routes, location, start);
		cout << "Please enter departure location: ";
		cin >> location;
	}
	return 0;
}