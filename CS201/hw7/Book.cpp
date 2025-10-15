#include "Book.h"
#include <iostream>

//start of class function definitons --------------------------------------------

Book::Book() {
	title = "";
	author = "";
	publicationYear = 0;
}
Book::Book(const string& title, const string& author, int publicationYear) {
	setTitle(title);
	setAuthor(author);
	setPublicationYear(publicationYear);
}
string Book::getTitle() const {
	return title;
}
string Book::getAuthor() const {
	return author;
}
int Book::getPublicationYear() const {
	return publicationYear;
}
void Book::setTitle(const string& book_title) {
	title = book_title;
}
void Book::setAuthor(const string& book_author) {
	author = book_author;
}
void Book::setPublicationYear(int book_publicationYear) {
	publicationYear = book_publicationYear;
}
string Book::getAuthorLastName() const {
	int word_len = author.length();
	int i = word_len - 1;
	while (i >= 0 && author[i] != ' ')
	{
		i--;
	}
	string last_word;
	for (int j = i + 1; j < word_len; j++)
	{
		last_word += author[j];
	}
	return last_word;
}
void Book::display() const {
	cout << title << ", " << author << ", " << publicationYear;
}

//end of class function definitions  -----------------------------------------------