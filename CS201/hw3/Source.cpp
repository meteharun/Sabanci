#include <iostream>
#include <string>
using namespace std;

string lowerize(string word) {
	string new_word = "";

	for (int i = 0; i < word.length();i++) {
		new_word += tolower(word[i]);
	}
	return new_word;
}

bool inputCheck(string word) {
	for (int i = 0; i < word.length(); i++) {
		if (int(word[i]) >= 65 && int(word[i]) <= 90 || int(word[i]) >= 97 && int(word[i]) <= 122 || int(word[i]) == 32 || int(word[i]) >= 48 && int(word[i]) <= 57) {
			continue;
		}
		else {
			return false;
		}
	}
	return true;
}


string findWord(string sentence, int idx) {
	string word;
	int start;
	int end;

	if (sentence.find(" ") > idx || sentence.find(" ") == string::npos) {
		start = 0;
	}
	else {
		start = sentence.rfind(" ", idx)+1;
	}
	if (sentence.find(" ",start) == string::npos) {
		end = sentence.length();
		
	}
	else {
		end = sentence.find(" ", start);
		
	}
	word = sentence.substr(start, end-start);
	return word;
}


void searchWord(string sentence, string word) {

	if (word[word.length() - 1] == '+' || word[word.length() - 1] == '.' || word[word.length() - 1] == '*') {
		string ham = word.substr(0, word.length() - 1);
		bool double_star = false;
		if (ham[ham.length() - 1] == '*') {
			ham = ham.substr(0, ham.length() - 1);
			double_star = true;
		}
		int start = sentence.find(ham);
		int end = start + ham.length();

		while (start != string::npos) {
			string w = findWord(sentence, start);

			if (word[word.length() - 1] == '+') {
				if (w.substr(0, ham.length()) == ham && (start == 0 || sentence.substr(start - 1, 1) == " ")) {
					cout << "index: " << start << " word: " << w << endl;
				}
			}
			else if (word[word.length() - 1] == '.') {
				if (w.substr(w.length() - ham.length(), ham.length()) == ham && (start + ham.length() == sentence.length() || sentence.substr(start + ham.length(), 1) == " ")) {
					cout << "index: " << start << " word: " << w << endl;

				}
			}
			else if (word[word.length() - 1] == '*') {
				if (double_star) {
					cout << "index: " << start << " word: " << w << endl;
				}
				else {
					if (!(w.substr(0, ham.length()) == ham || w.substr(w.length() - ham.length(), ham.length()) == ham)) {
						cout << "index: " << start << " word: " << w << endl;
					}
				}
			}
			
			start = sentence.find(ham, end);
			end = start + ham.length();

		}
	}
}

int main() {

	string source, search;
	string sentence = "";
	
	cout << "Enter source string: ";

	while (cin >> source) {
		if (lowerize(source) == "end") {
			if (inputCheck(sentence)) {
				break;
			}
			cout << "Enter source string: ";
			sentence = "";	
		}
		else {
			sentence += source + " ";
		}
		
	
	}
	sentence = sentence.substr(0, sentence.length() - 1);
	

	cout << "Enter search string: ";

	while (cin >> search) {
		if (lowerize(search) == "quit") {
			break;
		}

		searchWord(sentence,search);

		cout << "Enter search string: ";
		search.clear();
	}

	return 0;
}