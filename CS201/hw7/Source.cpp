#include <iostream>
#include <vector>
#include <string>
#include "Book.h"
using namespace std;

//start of class function definitons --------------------------------------------



//end of class function definitions  -----------------------------------------------

string last_word_of(const string& str)
{
	int word_len = str.length();
	int i = word_len - 1;
	while (i >= 0 && str[i] != ' ')
	{
		i--;
	}
	string last_word;
	for (int j = i + 1; j < word_len; j++)
	{
		last_word += str[j];
	}
	return last_word;
}

void addBooks(vector<Book>& books) {
	string title;
	string author;
	int publicationYear;

	cout << "Enter the new book details:" << endl;

	cout << "Enter book's title: ";
	getline(cin >> ws, title);

	cout << "Enter book's author: ";
	getline(cin, author);

	cout << "Enter book's publication year: ";
	cin >> publicationYear;

	Book newBook(title, author, publicationYear);
	books.push_back(newBook);
}

int displayBooks(vector<Book> books) {
	cout << "Sorted books by author's last name:" << endl;
	for (int n = 0; n < books.size(); n++) {
		cout << n + 1 << ". ";
		books[n].display();
		cout << endl;
	}
	return 0;
}

void insertionSort(vector<Book>& books) {
	//int key = tolower(books[j].author_name[0]);
	for (int x = 0; x < books.size(); x++)
	{
		for (int i = 1; i < books.size(); i++)
		{
			string temp_name;
			string temp_author;
			int temp_publish;

			temp_name = books[i].getTitle();
			temp_author = books[i].getAuthor();
			temp_publish = books[i].getPublicationYear();
			Book temp_book(temp_name, temp_author, temp_publish);
			// soyad krlimr1.substr(baþl,length)
			int j = i - 1;

			string compare1 = books[j].getAuthorLastName() + books[j].getAuthor().substr(0, books[j].getAuthor().length() - books[j].getAuthorLastName().length()) + books[j].getTitle();
			string compare2 = books[i].getAuthorLastName() + books[i].getAuthor().substr(0, books[i].getAuthor().length() - books[i].getAuthorLastName().length()) + books[i].getTitle();

			for (int i = 0; i < compare1.length(); i++) {
				compare1[i] = toupper(compare1[i]);
			}
			for (int i = 0; i < compare2.length(); i++) {
				compare2[i] = toupper(compare2[i]);
			}

			while (j >= 0 && compare1 > compare2)
			{
				books[j + 1] = books[j];
				j = j - 1;
			}

			books[j + 1] = temp_book;
		}
	}

}

string wordPrepare(vector<Book> books, int mid) {
	string compare1 = books[mid].getAuthorLastName() + books[mid].getAuthor().substr(0, books[mid].getAuthor().length() - books[mid].getAuthorLastName().length());

	for (int i = 0; i < compare1.length(); i++) {
		compare1[i] = toupper(compare1[i]);
	}
	return compare1;
}

void binarySearch(vector<Book>& books) {
	bool isFound = false;
	cout << "Enter the author of the book you want to search for: ";
	string target;
	getline(cin >> ws, target);



	int low = 0;
	int high = books.size() - 1;

	while (low <= high) {
		int mid = low + (high - low) / 2;

		string compare1 = books[mid].getAuthorLastName() + books[mid].getAuthor().substr(0, books[mid].getAuthor().length() - books[mid].getAuthorLastName().length());
		string compare2 = last_word_of(target) + target.substr(0, target.length() - last_word_of(target).length());

		for (int i = 0; i < compare1.length(); i++) {
			compare1[i] = toupper(compare1[i]);
		}
		for (int i = 0; i < compare2.length(); i++) {
			compare2[i] = toupper(compare2[i]);
		}

		if (compare1 == compare2) {
			cout << "Books by " << last_word_of(target) << ":" << endl;
			while (wordPrepare(books, mid) == compare2 && mid > 0) {
				mid--;
			}
			if (wordPrepare(books, mid) != compare2 && mid < books.size()) {
				mid++;
			}
			do {
				if (mid < books.size()) {
					isFound = true;
					cout << "Title: " << books[mid].getTitle() << ", Publication Year: " << books[mid].getPublicationYear() << ", Position: " << mid + 1 << endl;

					if (mid < books.size() - 1) {
						mid++;
					}
					else {
						break;
					}
				}
			} while (wordPrepare(books, mid) == compare2 && mid < books.size());
			break;
		}
		else if (compare1 < compare2) {
			low = mid + 1;
		}
		else {
			high = mid - 1;
		}
	}
	if (isFound == false) {
		cout << "No books were found." << endl;
	}
}

int linearSearch(vector<Book>& books, string target) {
	bool isFound = false;
	for (int i = 0; i < books.size(); i++) {
		string compare = books[i].getTitle();
		for (int i = 0; i < compare.length(); i++) {
			compare[i] = toupper(compare[i]);
		}

		string compare2 = target;
		for (int i = 0; i < compare2.length(); i++) {
			compare2[i] = toupper(compare2[i]);
		}

		if (compare == compare2) {
			isFound = true;
			cout << "Books matching the title \"" << target << "\":" << endl;
			cout << "Title: " << books[i].getTitle() << ", Author: " << books[i].getAuthor() << ", Publication Year: " << books[i].getPublicationYear() << ", Position: " << i + 1 << endl;
		}
	}
	if (isFound == false) {
		cout << "Books matching the title \"" << target << "\":" << endl;
		cout << "No books were found." << endl;
	}
	return 0;
}

// int main ---------------------------------------------------------------
int main()
{
	vector<Book> books;

	Book newBook1("The Great Gatsby", "F Scott Fitzgerald", 1925);
	books.push_back(newBook1);
	Book newBook2("Moby Dick", "Herman Melville", 1851);
	books.push_back(newBook2);
	Book newBook3("To Kill a Mockingbird", "Harper Lee", 1960);
	books.push_back(newBook3);
	Book newBook4("Pride and Prejudice", "Jane Austen", 1813);
	books.push_back(newBook4);
	Book newBook5("Burmese Days", "George Orwell", 1934);
	books.push_back(newBook5);
	Book newBook6("Brave New World", "Aldous Huxley", 1932);
	books.push_back(newBook6);
	Book newBook7("Animal Farm", "George Orwell", 1945);
	books.push_back(newBook7);


	//addBooks(books);
	//cout << books.size();
	//cout << books[1].getAuthorLastName() << endl;

	//books[1].display();

	int choice;

	do {
		cout << "Library System Menu:" << endl;
		cout << "1. Add books" << endl;
		cout << "2. Search for an author" << endl;
		cout << "3. Search for by book title" << endl;
		cout << "4. Display books" << endl;
		cout << "5. Quit" << endl;
		cout << "Enter your choice: ";
		cin >> choice;

		if (choice != 1 && choice != 2 && choice != 3 && choice != 4 && choice != 5) {
			cout << "Invalid choice, please try again." << endl;
		}
		else if (choice == 5) {
			cout << "Goodbye!";
			break;
		}
		else if (choice == 4) {
			insertionSort(books);
			displayBooks(books);
			cout << endl;
		}
		else if (choice == 1) {
			addBooks(books);
		}
		else if (choice == 3) {
			insertionSort(books);
			cout << "Enter the title of the book you want to search for: ";
			string target;
			getline(cin >> ws, target);
			linearSearch(books, target);
		}
		else if (choice == 2) {
			insertionSort(books);
			binarySearch(books);
		}
	} while (true);
	return 0;
};