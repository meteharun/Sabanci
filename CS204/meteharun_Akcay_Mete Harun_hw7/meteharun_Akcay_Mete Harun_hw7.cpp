//Mete Harun Akcay, 27979


#define _CRT_SECURE_NO_WARNINGS
#include <iostream>
#include <thread>
#include <mutex>
#include <chrono>
#include <iomanip>
#include <ctime>
#include <random>
#include <time.h>
#include "meteharun_Akcay_Mete Harun_hw7_DynIntClass.h"
using namespace std;


mutex filler_mutex; //mutex for filling operations
mutex packager_mutex; //mutex for packaging operations
mutex coutmutex; //mutex for displaying messages/time


HW7DynIntQueue fillingQ;
HW7DynIntQueue packagingQ;


//Copied from homework file
int random_range(const int & min, const int & max){
	static mt19937 generator(time(0));
	uniform_int_distribution<int> distribution(min, max);
	return distribution(generator);
}
//Copied from homework file


//Copied from lecture notes
void WhatTimeIsIt(){
	time_t tt = chrono::system_clock::to_time_t (chrono::system_clock::now());    
	struct tm *ptm = new struct tm;  
	localtime_s(ptm, &tt);
	cout << put_time(ptm,"%X") << endl;
}
//Copied from lecture notes


void Produce(int box_count, int min, int max){
	// for each box, determines a production time and enqueues the fillingQueue 
	for(int i = 1; i <= box_count; i++){
		int random = random_range(min,max);
		this_thread::sleep_for(chrono::seconds(random));

		filler_mutex.lock();
		fillingQ.enqueue(i);
		filler_mutex.unlock();

		coutmutex.lock();
		cout << "Producer has enqueued a new box " << i << " to filling queue (filling queue size is " << fillingQ.getCurrentSize() << "): ";
		WhatTimeIsIt();
		coutmutex.unlock();
	}
}


int counterf = 0;
void Fill(int worker, int arr[], int total){
	// for each box, determines a filling time and dequeues fillingQueue, then immedietaly enqueues the packagingQueue
	while(counterf < total){
		filler_mutex.lock();
		if(!(fillingQ.isEmpty())){
			int id;
			fillingQ.dequeue(id);
			counterf++;
			filler_mutex.unlock();

			coutmutex.lock();
			cout << "Filler " << worker << " started filling the box " << id << "(filling queue size is " << fillingQ.getCurrentSize() << "): ";
			WhatTimeIsIt();
			coutmutex.unlock();

			int random = random_range(arr[0],arr[1]);
			this_thread::sleep_for(chrono::seconds(random));

			coutmutex.lock();
			cout << "Filler " << worker << " finished filling the box " << id << ": ";
			WhatTimeIsIt();
			coutmutex.unlock();

			packager_mutex.lock();
			packagingQ.enqueue(id);
			packager_mutex.unlock();

			coutmutex.lock();
			cout << "Filler " << worker << " put box " << id << " into packaging queue (packaging queue size is " << packagingQ.getCurrentSize() << "): ";
			WhatTimeIsIt();
			coutmutex.unlock();
		}
		else{
			filler_mutex.unlock();		
		}
	}
}


int counterp = 0;
void Package(int worker, int min, int max, int total_box){
	// for each box, determines a packaging time and dequeues PackagingQueue
	while(counterp < total_box){
		packager_mutex.lock();
		if(!(packagingQ.isEmpty())){
			counterp++;
			int id;
			packagingQ.dequeue(id);
			packager_mutex.unlock();

			coutmutex.lock();
			cout << "Packager " << worker << " started packaging the box "<< id << " (packaging queue size is " << packagingQ.getCurrentSize() << "): ";
			WhatTimeIsIt();
			coutmutex.unlock();

			int random = random_range(min,max);
			this_thread::sleep_for(chrono::seconds(random));
			
			coutmutex.lock();
			cout << "Packager " << worker << " finished packaging the box " << id << ": ";
			WhatTimeIsIt();	
			coutmutex.unlock();
		}
		else{
			packager_mutex.unlock();
		}
	}
}


int main(){
	int total_box_count;
	int min_production, max_production;
	int min_filling_time, max_filling_time;
	int min_packaging_time, max_packaging_time;

	cout << "Please enter the total number of items:";
	cin >> total_box_count;
	cout << "Please enter the min-max waiting time range of producer:" << endl;
	cout << "Min: ";
	cin >> min_production;
	cout << "Max: ";
	cin >> max_production;
	cout << "Please enter the min-max waiting time range of filler workers:" << endl;
	cout << "Min: ";
	cin >> min_filling_time;
	cout << "Max: ";
	cin >> max_filling_time;
	cout << "Please enter the min-max waiting time range of packager workers:" << endl;
	cout << "Min: ";
	cin >> min_packaging_time;
	cout << "Max: ";
	cin >> max_packaging_time;
	cout << "Simulation starts ";
	WhatTimeIsIt();

	int filler_array[2]; 
	filler_array[0] = min_filling_time;
	filler_array[1] = max_filling_time;

	thread producer, filler1, filler2, packager1, packager2;

	producer = thread(&Produce, total_box_count, min_production, max_production);

	filler1 = thread(&Fill, 1, filler_array, total_box_count);
	filler2 = thread(&Fill, 2, filler_array, total_box_count);

	packager1 = thread(&Package, 1, min_packaging_time, max_packaging_time, total_box_count);
	packager2 = thread(&Package, 2, min_packaging_time, max_packaging_time, total_box_count);

	producer.join();
	filler1.join();
	filler2.join();
	packager1.join();
	packager2.join();
	
	cout << "End of the simulation ends: ";
	WhatTimeIsIt();
	
	return 0;
}