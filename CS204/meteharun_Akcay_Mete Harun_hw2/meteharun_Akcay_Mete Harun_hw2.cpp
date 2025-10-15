//Mete Harun Akcay, 27979, 14.03.2021
#include <iostream>
#include <string>
#include <sstream>
using namespace std;

struct node {
	int info;
	node *next; 

	node::node ()
	{}

	node::node (const int & s, node * link)
		: info(s), next (link)
	{}
};

bool SearchList(node *head, int searchValue)
{
	while (head != NULL)
	{
		if(head->info == searchValue) //If the node with the given ID is found
			return true;			
		head = head->next;
	}
	//If the code proceeds from here, it means that the whole list is traversed 
	//and a node with ID == searchValue could not be found. 
	return false;
}

void nextNumber(int num){
	cout << "Next number: " << num << endl;
}

void DisplayList (node * head) //displays the list
{
	
	node * ptr = head;
    while (ptr != NULL) 
	{
		cout << ptr ->info << " ";
		ptr = ptr->next;
	}
	cout << endl;
}

bool OrderValidity(node *head, char order,int num){
	//checks whether a pointer is suitable for the list i.e max when ascending, min when descending
	node *ptr = head;

	if(order == 'A'){
		while(ptr != NULL){
			if(num < ptr->info){
				return false;
			}
			ptr = ptr->next;
		}
	}else if (order == 'D'){
		while(ptr != NULL){
			if(num > ptr->info){
				return false;
			}
			ptr = ptr->next;
		}
	}
	return true;
}
node * AddInOrder(node * head, int newkey)
// pre: list is sorted
// post: add newkey to list, keep list sorted, return head of new list with newkey in it
{
    node *  ptr = head;   // loop variable

    // if new node should be first, handle this case and return  
    // in this case, we return the address of new node since it is new head  
    if (head == NULL || newkey < head->info)        
    {   
		node * temp = new node;  //node to be inserted 
		temp->info = newkey;
		temp->next = head; //connect the rest
		return temp;
		//return new node(newkey, head);    //alternative to prev. 4 lines
    }

    // check node one ahead so we don't pass!
    while (ptr->next != NULL && ptr->next->info < newkey)
    {   
		ptr = ptr->next;
    } // postcondition: new node to be inserted just after the node that ptr points
    ptr->next = new node(newkey,ptr->next);  

    return head;
}

node * AddInReverseOrder(node * head, int newkey){
	//Just the reverse version of AddInOrder function
    node *  ptr = head;   // loop variable

    if (head == NULL || newkey > head->info)        
    {   
		node * temp = new node;  //node to be inserted 
		temp->info = newkey;
		temp->next = head; //connect the rest
		return temp;

    }
    while (ptr->next != NULL && ptr->next->info > newkey)
    {   
		ptr = ptr->next;
    } // postcondition: new node to be inserted just after the node that ptr points

    ptr->next = new node(newkey,ptr->next);   //alternative to prev. 4 lines

    return head;
}

void DeleteOneNode (node * toBeDeleted, node * & head)
/* pre: toBeDeleted points to the node to be deleted from the list
   post: deletes the node pointed by toBeDeleted, updates head if changes */
{
	node * ptr;
		
	if (toBeDeleted == head)  //if the node to be deleted is the first node
	{
		head = head->next;
		delete toBeDeleted;
	}
	else  //if the node to be deleted is in the middle or at the end
	{
		ptr = head;
		while (ptr->next != toBeDeleted)
			ptr = ptr->next;
		ptr->next = toBeDeleted->next;
		delete toBeDeleted;
	}
}

void Add2End(node * &tail, int id)
{
   node *nn = new node(id,NULL);
   tail->next = nn;	
   tail = tail->next;
}

int main(){
	string myinput;
	char myorder;
	bool check = true;
	cout << "Please enter the order mode (A/D): ";

	while(check){

		getline(cin,myinput);
		myorder = myinput[0];

		if(myorder != 'A' && myorder != 'D'){
			cout << "Please enter the order mode again (A/D): ";
				
		}else if (myinput.length() >1 && myinput[1] != ' '){
			cout << "Please enter the order mode again (A/D): ";
		}
		else{
			check = false; //correct input
		}
	}
	string mynumbers;
	cout << "Please enter the numbers in a line: ";
	getline(cin,mynumbers);

	if(mynumbers.empty()){
		cout << "The list is empty at the end of the program and nothing is deleted." << endl;
	}else{
		istringstream myStream(mynumbers);
		int num;
		myStream >> num; 
		
		node *p = new node(num,NULL); //first num will be the head no matter what
		node *head = new node;
		head = p;
		cout << endl;
		nextNumber(num); //func for printing the "next number" line
		cout << "Deleted nodes: None" << endl;
		cout << "Appended: " << num << endl;
		cout << "List content: ";
		DisplayList(head); //func for "list content" line
		cout << endl;
		
		while(myStream >> num){
			nextNumber(num);
			if(SearchList(head,num)){ //func for checking whether given num is in the list
				cout << num << " is already in the list!" << endl;
				cout << "List content: ";
				DisplayList(head);
				cout << endl;
			}
			else{
				if(OrderValidity(head,myorder,num)){ //true when num is greater than list's elements if order is A or num is smaller than list's elements if order is D
					p->next = new node(num,NULL);
					p = p->next;
					node *myptr = head;

					while(myptr->next != NULL){ 
						myptr = myptr->next;
					}
					if(!(SearchList(head,num))){
						myptr->next = new node(num,NULL); //new node will be the last element of the list 
					}
					cout << "Deleted nodes: None" << endl; 
				}
				else{
					if(myorder == 'A'){
						AddInOrder(head,num);
						node *n ;
						node *nhead;
						if(head->info > num){
							n = new node(num,NULL);
							nhead = n;
							n->next = head;
						}else{
							n = head;
							nhead = head;
						}
						
						while(n->info < num){	//elements smaller than num will remain in the node, others will go to deletednodes
							n = n->next;
						}
						node *deleted = n;
						node *head_deleted = deleted->next;;
						while(deleted->next != NULL){			
							deleted = deleted->next;
						}
						cout << "Deleted nodes: ";
						DisplayList(head_deleted);
						Add2End(n,num);
						DeleteOneNode(n,nhead);
						head = nhead;
					}
					else{ // Descending order
						AddInReverseOrder(head,num);
						node *n;
						node *nhead;
						if(head->info < num){
							n = new node(num,NULL);
							nhead = n;
							n->next = head;
						}else{
							n = head;
							nhead = head;
						}
						while(n->info > num){ //elements greater than num will remain in the node, others will go to deletednodes
							n = n->next;
						}
						node *deleted = n;
						node *head_deleted = deleted->next;;
						while(deleted->next != NULL){			
							deleted = deleted->next;
						}
						cout << "Deleted nodes: ";
						DisplayList(head_deleted);
						Add2End(n,num);
						DeleteOneNode(n,nhead);
						head = nhead;
					}	

				}
			cout << "Appended: " << num << endl;
			cout << "List content: ";
			DisplayList(head);
			cout << endl;
			}
		}
		cout << "All the nodes are deleted at the end of the program:  ";
		DisplayList(head);
		cout << endl;
	}
	return 0;
}