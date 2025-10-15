#include <iostream>

using namespace std;



bool inputCheck(int value, string service) {
	if (value < 0) {
		cout << "Number of " + service + " cannot be smaller than 0." << endl;
		return false;
	}
	return true;
}

bool getInputs(string type, int& minutes, int& sms, int& internet, int& add_minutes, int& add_sms, int& add_internet) {

	cout << "Please enter how many minutes you used this month " + type + ": ";
	cin >> minutes;
	if (!inputCheck(minutes, "minutes")) {

		return false;
	}


	cout << "Please enter how many SMSs you sent this month " + type + ": ";
	cin >> sms;
	if (!inputCheck(sms, "SMSs")) {

		return false;
	}


	cout << "Please enter how many MBs you used this month " + type + ": ";
	cin >> internet;
	if (!inputCheck(internet, "internet")) {

		return false;
	}

	cout << "Please specify how many additional packages you bought for calls, SMS and internet in this order: ";
	cin >> add_minutes >> add_sms >> add_internet;

	if (!inputCheck(add_minutes, "additional minutes packages") || !inputCheck(add_sms, "additional SMS packages") || !inputCheck(add_internet, "additional internet packages")) {
		return false;
	}

	return true;
}

double costCalculate(int minutes_used, int sms_used, int internet_used, int add_minutes_bought, int add_sms_bought, int add_internet_bought, 
					 int package_price, int package_minutes, int package_sms, int package_internet, 
	                 int add_package_price, int add_package_minutes, int add_package_sms, int add_package_internet, 
	                 int st_call_price, int st_sms_price, int st_internet_price) {

	double call_cost, sms_cost, internet_cost;
	double st_call_cost = 0, st_sms_cost = 0, st_internet_cost = 0;
	double total_cost = package_price;
	

	if (minutes_used > package_minutes + (add_minutes_bought * add_package_minutes)) {
		st_call_cost = (minutes_used - package_minutes - (add_minutes_bought * add_package_minutes)) * st_call_price;	
	}
	call_cost = add_minutes_bought * add_package_price + st_call_cost;



	if (sms_used > package_sms + (add_sms_bought * add_package_sms)) {
		st_sms_cost = (sms_used - package_sms - (add_sms_bought * add_package_sms)) * st_sms_price;
	}
	sms_cost = add_sms_bought * add_package_price + st_sms_cost;

	if (internet_used > package_internet*1024 + (add_internet_bought * add_package_internet)*1024) {
		st_internet_cost = (internet_used - package_internet * 1024 - (add_internet_bought * add_package_internet * 1024));
		st_internet_cost = st_internet_cost * st_internet_price*10.24;
	
	}
	internet_cost = add_internet_bought * add_package_price + st_internet_cost;

	total_cost += call_cost + sms_cost + internet_cost;
	
	return total_cost;


}

void displayResults(double package_price, string type, double total_cost) {

	cout << "Total cost of your phone usage " << type << " is " << total_cost << " TL. ";

	if (package_price >= total_cost) {
		cout << "You did not exceed your package." << endl;
	}
	else if (total_cost <= package_price * 2) {
		cout << "You exceeded your package." << endl;
	}
	else {
		cout << "You exceeded your package too much. We suggest you to change your package." << endl;
	}

}

int main() {

	string type;
	int minutes, minutes2;
	int sms, sms2;
	int internet, internet2;
	int add_minutes, add_minutes2;
	int add_sms, add_sms2;
	int add_internet, add_internet2;
	double cost, cost2;

	if (getInputs("in Turkey", minutes, sms, internet, add_minutes, add_sms, add_internet)) {
		cost = costCalculate(minutes, sms, internet, add_minutes, add_sms, add_internet, 120, 250, 1000, 5, 30, 250, 250, 1, 2, 1, 2);
		displayResults(120, "in Turkey", cost);

		if (getInputs("Internationally", minutes2, sms2, internet2, add_minutes2, add_sms2, add_internet2)) {
			cost2 = costCalculate(minutes2, sms2, internet2, add_minutes2, add_sms2, add_internet2, 300, 100, 200, 2, 100, 50, 100, 1, 15, 3, 5);
			displayResults(300, "Internationally", cost2);
		}
	}

	return 0;
}