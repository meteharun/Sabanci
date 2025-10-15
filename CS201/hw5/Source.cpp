#include <iostream>
#include <string>
#include <vector>

using namespace std;

struct Book {
	string title;
	string author;
	int year;
};

string lowerize(string word) {
	string new_word = "";

	for (int i = 0; i < word.length(); i++) {
		new_word += tolower(word[i]);
	}
	return new_word;
}

void printMenu() {
	cout << "Library System Menu:" << endl;
	cout << "1. Add books" << endl;
	cout << "2. Search for an author" << endl;
	cout << "3. Search for by book title" << endl;
	cout << "4. Display books" << endl;
	cout << "5. Quit" << endl;
	cout << "Enter your choice: ";
}

void addBook(vector<Book>& books) {
	Book book;

	cout << "Enter the new book details:" << endl;
	cout << "Enter book's title: ";
	getline(cin, book.title);
	cin.clear();

	cout << "Enter book's author: ";
	getline(cin, book.author);
	cout << "Enter book's publication year: ";
	cin >> book.year;
	books.push_back(book);
}

int bsearch(const vector<string>& list, const string& key) {
	// pre: list.size() == # elements in list
	// post: returns index of key in list, -1 if key not found
	int low = 0;                   // leftmost possible entry
	int high = list.size() - 1;      // rightmost possible entry
	int mid;                       // middle of current range

	while (low <= high) {
		mid = (low + high) / 2;
		if (list[mid] == key)       // found key, exit search
			return mid;
		else if (list[mid] < key)   // key in upper half
			low = mid + 1;
		else                        // key in lower half
			high = mid - 1;
	}
	return -1;                      // not in list
}

void searchAuthor(vector<Book> books) {
	string author, last_name, last_name2;
	int book_num = 0;
	cin.clear();
	cout << "Enter the author of the book you want to search for: ";
	getline(cin, author);
	last_name = author.substr(author.rfind(" ") + 1);
	cin.clear();
	int low = 0;                   // leftmost possible entry
	int high = books.size() - 1;      // rightmost possible entry
	int mid;                       // middle of current range

	while (low <= high) {
		mid = (low + high) / 2;
		if (lowerize(books[mid].author.substr(books[mid].author.rfind(" ") + 1)) == lowerize(last_name)) {
			cout << "Books by " << last_name << ":" << endl;
			book_num++;
			while (mid > 0 && lowerize(books[mid-1].author.substr(books[mid-1].author.rfind(" ") + 1)) == lowerize(last_name)) {
				
				mid--;
			}
			while (mid<books.size()-1 && lowerize(books[mid + 1].author.substr(books[mid + 1].author.rfind(" ") + 1)) == lowerize(last_name)) {
				cout << "Title: " << books[mid].title << ", Publication Year: " << books[mid].year << ", Position: " << mid + 1 << endl;
				mid++;
			}
			if (lowerize(books[mid].author.substr(books[mid].author.rfind(" ") + 1)) == lowerize(last_name)) {
				cout << "Title: " << books[mid].title << ", Publication Year: " << books[mid].year << ", Position: " << mid + 1 << endl;
			}
	
			
			break;
		}       
			
		else if (lowerize(books[mid].author.substr(books[mid].author.rfind(" ") + 1)) < lowerize(last_name))   // key in upper half
			low = mid + 1;
		else                        // key in lower half
			high = mid - 1;
	}
	
	if (!book_num) {
		cout << "No books were found." << endl;
	}
}

void searchTitle(vector<Book> books) {
	string title, title2;
	int book_num = 0;
	cin.clear();
	cout << "Enter the title of the book you want to search for: ";
	getline(cin, title);
	cout << "Books matching the title \"" << title << "\": " << endl;
	for (int i = 0; i < books.size(); i++) {
		title2 = books[i].title;

		if (lowerize(title) == lowerize(title2)) {
			book_num++;	
			cout << "Title: " << title2 << ", Author: " << books[i].author << ", Publication Year: " << books[i].year << ", Position: " << i + 1 << endl;
		}
	}

	if (book_num == 0) {
		cout << "No books were found." << endl;
	}
}

void insertionSort(vector<Book>& books) {
	for (int i = 1; i < books.size(); i++) {
		Book key = books[i];
		int j = i - 1;
		while (j >= 0 && lowerize(books[j].title) > lowerize(key.title)) {
			books[j + 1] = books[j];
			j--;
		}
		books[j + 1] = key;
	}
	for (int i = 1; i < books.size(); i++) {
		Book key = books[i];
		int j = i - 1;
		while (j >= 0 && lowerize(books[j].author.substr(books[j].author.rfind(" ") + 1)) > lowerize(key.author.substr(key.author.rfind(" ") + 1))) {
			books[j + 1] = books[j];
			j--;
		}
		books[j + 1] = key;
	}
}

void displayBooks(vector<Book> books) {
	cout << "Sorted books by author's last name: " << endl;
	for (int i = 0; i < books.size(); i++) {
		cout << i + 1 << ". " << books[i].title << ", " << books[i].author << ", " << books[i].year << endl;
	}
}

int main() {

	vector<Book> books = { {"The Great Gatsby", "F Scott Fitzgerald", 1925},
							{"Moby Dick", "Herman Melville", 1851},
							{"To Kill a Mockingbird", "Harper Lee", 1960},
							{"Pride and Prejudice", "Jane Austen", 1813},
							{"Burmese Days", "George Orwell", 1934},
							{"Brave New World", "Aldous Huxley", 1932},
							{"Animal Farm", "George Orwell", 1945} };


	insertionSort(books);

	int choice;
	printMenu();
	cin >> choice;
	cin.clear();
	cin.ignore();

	while (choice != 5) {

		if (choice == 1) {
			addBook(books);
			insertionSort(books);
		}
		else if (choice == 2) {
			searchAuthor(books);
			
		}
		else if (choice == 3) {
			searchTitle(books);
		
		}
		else if (choice == 4) {
			displayBooks(books);
			cout << endl;
		}
		else {
			cout << "Invalid choice, please try again." << endl;
		}
		printMenu();
		cin >> choice;
		cin.clear();
		cin.ignore();
	}
	cout << "Goodbye!";
	return 0;
}