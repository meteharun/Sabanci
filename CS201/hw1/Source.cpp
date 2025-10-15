#include <iostream>

using namespace std;

int main() {

	int water, soda, fries, hamburger;
	int cheese = 0;
	int student;
	double vat, subtotal, fee, total, discount;
	int cheese_add = 0;
	int answer;

	cout << "Enter the quantity of each product you have ordered:\n";
	cout << "Water: ";
	cin >> water;
	cout << "Soda: ";
	cin >> soda;
	cout << "Fries: ";
	cin >> fries;
	cout << "Hamburger: ";
	cin >> hamburger;

	if (hamburger > 0) {
		cout << "Add cheese to your hamburger(s)? (1 for yes, 0 for no): ";
		cin >> answer;
		if (answer) {
			cheese = 1;
		}
	}

	subtotal = water * 10 + soda * 30 + fries * 59.5;
	vat = soda * 30 * 0.5 + fries * 59.5 * 0.1;

	if (cheese) {
		cheese_add = 11;
		subtotal += hamburger * 111;
		vat += hamburger * 111 * 0.1;
	}
	else {
		subtotal += hamburger * 100;
		vat += hamburger * 100 * 0.1;
	}

	total = subtotal + vat;

	cout << "Are you a student? (1 for yes, 0 for no): ";
	cin >> student;

	if (student) {
		discount = total * 0.25;
		total -= discount;
		cout << "Student discount applied!";
	}

	if (total < 175) {
		fee = total * 0.1;
	}
	else if (total < 375) {
		fee = total * 0.08;
	}
	else {
		fee = total * 0.06;
	}

	total += fee;
	
	cout << endl << "===================================" << endl;
	cout << "         Restaurant Invoice" << endl;
	cout << "===================================" << endl;
	if (!water & !soda & !fries & !hamburger) {
		cout << "The customer has not made a purchase or placed an order!" << endl;
	}
	else {
		if (water > 0) {
			cout << "Water (" << water << "): " << water * 10 << " TL" << endl;
		}
		if (soda > 0) {
			cout << "Soda (" << soda << "): " << soda * 30 << " TL" << endl;
		}
		if (fries > 0) {
			cout << "Fries (" << fries << "): " << fries * 59.5 << " TL" << endl;
		}
		if (hamburger > 0) {
			cout << "Hamburgers (" << hamburger << "): " << hamburger * (100 + cheese_add) << " TL" << endl;
		}
		
		cout << "Subtotal: " << subtotal << " TL" << endl << endl;
		cout << "VAT: " << vat << " TL" << endl;

		if (student) {
			cout << "Student discount: -" << discount << " TL" << endl;
		}

		cout << "Service fee: " << fee << " TL" << endl;
		cout << "Total price: " << total << " TL" << endl;

	}
	return 0;
}