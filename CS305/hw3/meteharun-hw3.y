%{
#include <stdio.h>
#include <string.h>
#include "meteharun-hw3.h"

void yyerror (const char *s) 
{
}

int error = 0;

TreeNode *VarRootNode = NULL;
TreeNode *VarTailNode = NULL;

TreeNode *SendRoot = NULL;
TreeNode *SendTail = NULL;

TreeNode *ScheduleRoot = NULL;

TreeNode *BigStatList = NULL;
TreeNode *BigStatListTail = NULL;

TreeNode *BigSchStatList = NULL;
TreeNode *BigSchStatListTail = NULL;

%}
 
%union {     
    MyStruct myStruct;
    char *str;
    TreeNode *treePtr;
}

%token <myStruct> tIDENT
%token <myStruct> tDATE
%token <myStruct> tTIME

%token <str> tADDRESS
%token <str> tSTRING




%type <treePtr> setStatement
%type <treePtr> scheduleStatement

%type <treePtr> sendStatements
%type <treePtr> sendStatement

%type <treePtr> recipient
%type <treePtr> recipientList

%token tMAIL tENDMAIL tSCHEDULE tENDSCH tSEND tTO tFROM tSET tCOMMA tCOLON tLPR tRPR tLBR tRBR tAT  
%start program

%%

program : statements 
;

statements : 
            | setStatement statements
            | mailBlock statements
;

mailBlock : tMAIL tFROM tADDRESS tCOLON statementList tENDMAIL  
{
    TreeNode *ptr = BigStatList;
    while (ptr != NULL){
        ptr->NodePtr->send.sender = $3;
        ptr = ptr->NodePtr->send.next;
    }

    if (SendRoot != NULL){
        SendTail->NodePtr->send.next = BigStatList;
        // printf(SendTail->NodePtr->send.next);
        SendTail = BigStatListTail;
        
    }
    else{
        SendRoot = BigStatList;
        SendTail = BigStatListTail;
    }
    

    TreeNode *ptr2 = BigSchStatList;
    while (ptr2 != NULL){
        ptr2->NodePtr->sch.sender = $3;
        ptr2 = ptr2->NodePtr->sch.next;
    }
    
    TreeNode *schListPtr = ScheduleRoot;
    
    if (ScheduleRoot == NULL) {
        ScheduleRoot = BigSchStatList;
        schListPtr = ScheduleRoot;
    }
   
    TreeNode *newPtr = ScheduleRoot;
    while (newPtr != NULL) {
        newPtr = newPtr->NodePtr->sch.next;  
    }

    BigStatList = NULL;
    BigStatListTail = NULL;
    BigSchStatList = NULL;
    BigSchStatListTail = NULL;
}
;

statementList : 
                | statementList setStatement
                | statementList sendStatement {
                    if (BigStatList == NULL) {
                        BigStatList = $2;
                        TreeNode *ptr = BigStatList;
                        while (ptr->NodePtr->send.next != NULL){
                            ptr = ptr->NodePtr->send.next;
                        }   
                        BigStatListTail = ptr;
                    }
                    else {
                        BigStatListTail->NodePtr->send.next = $2;    
                        BigStatListTail = $2;
                    }
                }


                | statementList scheduleStatement   {   
                    if (BigSchStatList == NULL) {
                        BigSchStatList = $2;
                        TreeNode *ptr = BigSchStatList;
                        while (ptr->NodePtr->sch.next != NULL){
                            ptr = ptr->NodePtr->sch.next;
                        }   
                        BigSchStatListTail = ptr;
                    }
                    else{
                        BigSchStatListTail->NodePtr->sch.next = $2;    
                        BigSchStatListTail = $2;
                    }
                }
;

sendStatements : sendStatement  {   $$ = $1;    }
                | sendStatement sendStatements {
                    TreeNode *temp = $1;
                    while (temp->NodePtr->send.next != NULL){
                        temp = temp->NodePtr->send.next;
                    }
                    temp->NodePtr->send.next = $2;
                    $$ = $1;

                    temp = $1;
                    while (temp !=  NULL){
                        temp = temp->NodePtr->send.next;
                    }
                }


sendStatement : tSEND tLBR tIDENT tRBR tTO tLBR recipientList tRBR  { $$ = getSendNodeList($3.str, $7, 1, $3.lineNum);    }
                | tSEND tLBR tSTRING tRBR tTO tLBR recipientList tRBR   {   $$ = getSendNodeList($3, $7, 0, 1);    }
;

recipientList : recipient   {$$ = $1;}
            | recipient tCOMMA recipientList    {   $$ = getRecipientList($1, $3);    }
;

recipient : tLPR tADDRESS tRPR {    $$ = getRecipientNode($2);    }
            | tLPR tSTRING tCOMMA tADDRESS tRPR {   $$ = getRecipientNode2($4, $2, 0, 1);    }
            | tLPR tIDENT tCOMMA tADDRESS tRPR  {   $$ = getRecipientNode2($4, $2.str, 1, $2.lineNum);    }
;

scheduleStatement : tSCHEDULE tAT tLBR tDATE tCOMMA tTIME tRBR tCOLON sendStatements tENDSCH {  $$ = getScheduleNodeList ($9, $4.str, $6.str, $4.lineNum, $6.lineNum);    }
;

setStatement : tSET tIDENT tLPR tSTRING tRPR {  getVarNode($2.str, $4);  }
;

%%

void getVarNode (char *ident, char *ident_val){
    TreeNode *p    = (TreeNode *)malloc (sizeof(TreeNode));
    p->thisNodeType = VAR;
    p->NodePtr = (Node *)malloc(sizeof(Node));
    p->NodePtr->var.ident = strdup(ident);
    p->NodePtr->var.ident_val = strdup(ident_val);
    p->NodePtr->var.next = NULL;

    if (VarRootNode == NULL){
        VarRootNode = p;
        VarTailNode = p;
    }
    else{
        TreeNode *tmp;
        tmp = VarRootNode;


        while (tmp != NULL){  
            if (strcmp(tmp->NodePtr->var.ident, ident) == 0){
                tmp->NodePtr->var.ident_val = strdup(ident_val);
                return ;
            }

            tmp = tmp->NodePtr->var.next;
        }
        VarTailNode->NodePtr->var.next = p;
    }
    VarTailNode = p;
}

TreeNode *getSendNodeList (char *str, TreeNode *recipientList, int type, int numLine){
    
    TreeNode *ptr = recipientList;
    TreeNode *root = getSendNode(ptr, str, type, numLine);
    TreeNode *ptr2 = root;
    
    ptr = ptr->NodePtr->recipient.next;
    
    while(ptr != NULL){
        ptr2->NodePtr->send.next = getSendNode(ptr, str, type, numLine);

        ptr2 = ptr2->NodePtr->send.next;
        ptr = ptr->NodePtr->recipient.next;
    }

    ptr2 = root;
     while(ptr2 != NULL){
        ptr2 = ptr2->NodePtr->send.next;
    }
    return root;
}

TreeNode *getSendNode (TreeNode *receiver, char *str, int type, int numLine){
    char *msg;
    char *rec;

    if (type == 1 && checkVar(str) == "nope!!!"){
        error = 1;
        printf("ERROR at line %d: %s is undefined\n", numLine, str);
    }
    else if (type == 1 && checkVar(str) != "nope!!!"){
        msg = strdup(checkVar(str));
    }
    else if (type == 0){
        msg = strdup(str);
    }

    if (receiver->NodePtr->recipient.check) {rec = receiver->NodePtr->recipient.name;}
    else {rec = receiver->NodePtr->recipient.address;}

    TreeNode *p = (TreeNode *)malloc (sizeof(TreeNode));
    p->thisNodeType = SEND;
    p->NodePtr = (Node *)malloc(sizeof(Node));
    p->NodePtr->send.msg = msg;
    p->NodePtr->send.receiver = rec;
    p->NodePtr->send.next = NULL;

    return p;
}

TreeNode *getScheduleNode (char *date, char *time, char *rec, char *msg, int date_lineNum, int time_lineNum){
    if(isValidDate(date) == 0){
        printf("ERROR at line %d: date object is not correct (%s)\n", date_lineNum, date);
        error = 1;
    }
    if(isValidTime(time) == 0){
        error = 1;
        printf("ERROR at line %d: time object is not correct (%s)\n", time_lineNum, time);
    }

    TreeNode *p    = (TreeNode *)malloc (sizeof(TreeNode));
    p->thisNodeType = SCH;
    p->NodePtr = (Node *)malloc(sizeof(Node));

    p->NodePtr->sch.schMsg = msg;
    p->NodePtr->sch.receiver = rec;
    p->NodePtr->sch.date = date;
    p->NodePtr->sch.time = time;

    p->NodePtr->sch.next = NULL;

    return p;
}

int isValidTime(char *time) {
    char hour[1000], minute[1000];
    substr(time, hour, 0, 2);
    substr(time, minute, 3, 2);

    int hour_int = atoi(hour);
    int minute_int = atoi(minute);

    if(hour_int >= 0 && hour_int <= 23 && minute_int >= 0 && minute_int <= 59){
        return 1;
    }
    return 0;
}

int isValidDate(char *date){
    char day[1000], month[1000], year[1000];
    substr(date, day, 0, 2);
    substr(date, month, 3, 2);
    substr(date, year, 6, 4);

    int maxdays = 31;
    int day_int = atoi(day);
    int year_int = atoi(year);

    if (strcmp(month, "04") == 0 || strcmp(month, "06") == 0 ||
               strcmp(month, "09") == 0 || strcmp(month, "11") == 0) {
        maxdays = 30;
    }
    else if (strcmp(month, "02") == 0){
        maxdays = 28;
        if(year_int %4 == 0){
            maxdays = 29;
        }
    }
    if(day_int > 0 && day_int <= maxdays){
        return 1;
    }
    
    return 0;
}

TreeNode *getScheduleNodeList (TreeNode *sendStatements, char *date, char *time, int date_lineNum, int time_lineNum){
    TreeNode *root    = (TreeNode *)malloc (sizeof(TreeNode));
    char *rec = sendStatements->NodePtr->send.receiver;
    char *msg = sendStatements->NodePtr->send.msg;
    root = getScheduleNode(date, time, rec, msg, date_lineNum, time_lineNum);

    TreeNode *ptr2 = root;
    TreeNode *ptr = sendStatements->NodePtr->send.next;
    
    while (ptr != NULL){
        rec = ptr->NodePtr->send.receiver;
        msg = ptr->NodePtr->send.msg;

        TreeNode *temp = getScheduleNode(date, time, rec, msg, date_lineNum, time_lineNum);
        ptr2->NodePtr->sch.next = temp;
        ptr = ptr->NodePtr->send.next;
        ptr2 = ptr2->NodePtr->sch.next;
    }
    return root;
}

TreeNode *getRecipientNode (char *address){
    TreeNode *p    = (TreeNode *)malloc (sizeof(TreeNode));
    p->thisNodeType = RECIP;
    p->NodePtr = (Node *)malloc(sizeof(Node));
    p->NodePtr->recipient.check = 0;
    p->NodePtr->recipient.address = strdup(address);
    p->NodePtr->recipient.next = NULL;

    return p;
}

TreeNode *getRecipientNode2 (char *address, char *ident, int type, int numLine){
    
    //printf("......");
    TreeNode *p    = (TreeNode *)malloc (sizeof(TreeNode));
    p->thisNodeType = RECIP;
    p->NodePtr = (Node *)malloc(sizeof(Node));

    if (type == 1 && checkVar(ident) == "nope!!!"){
        error = 1;
        printf("ERROR at line %d: %s is undefined\n", numLine, ident);
    }

    else if (type == 1 && checkVar(ident) != "nope!!!"){
        char sub[100];
        substr(strdup(checkVar(ident)), sub, 1, strlen(strdup(checkVar(ident)))-2);
        
        p->NodePtr->recipient.name = sub;
    }

    else if (type == 0){
        char sub[100];
        substr(strdup(ident), sub, 1, strlen(ident)-2);
        p->NodePtr->recipient.name = strdup(sub);
    }
    p->NodePtr->recipient.check = 1;
    p->NodePtr->recipient.address = strdup(address);
    p->NodePtr->recipient.next = NULL;
    //printf(p->NodePtr->recipient.name);
    return p;
}




TreeNode *getRecipientList (TreeNode *recipient, TreeNode *recipientList){
    recipient->NodePtr->recipient.next = recipientList;
    TreeNode *ptr = recipient;

    while (ptr->NodePtr->recipient.next != NULL){  
        TreeNode *ptr2 = ptr->NodePtr->recipient.next;
        if (strcmp(ptr2->NodePtr->recipient.address, recipient->NodePtr->recipient.address) == 0)
        {
            ptr->NodePtr->recipient.next = ptr2->NodePtr->recipient.next;
            return recipient;
        }
        ptr = ptr->NodePtr->recipient.next;
    }

    return recipient;
}
void addSchedule(TreeNode *new){
    TreeNode *schListPtr = ScheduleRoot;
    
    if (ScheduleRoot == NULL) {
        ScheduleRoot = new;
        schListPtr = ScheduleRoot;
    }
   
    TreeNode *newPtr = ScheduleRoot;
    while (newPtr != NULL) {
        newPtr = newPtr->NodePtr->sch.next;  
    }
    
}
char *checkVar (char *identifier){
    TreeNode *ptr = VarRootNode;

    while (ptr != NULL){  
        if (strcmp(ptr->NodePtr->var.ident, identifier) == 0)
        {
            return ptr->NodePtr->var.ident_val;
        }
        ptr = ptr->NodePtr->var.next;
    }
    char *nope = "nope!!!";
    return nope;
}


void substr(char *s, char *sub, int p, int l) {
   int c = 0;
   
   while (c < l) {
      sub[c] = s[p+c];
      c++;
   }
   sub[c] = '\0';
}



void printSendTree(){
    TreeNode *ptr = SendRoot;
    while (ptr != NULL){
        char *msg = ptr->NodePtr->send.msg;
        char *sender = ptr->NodePtr->send.sender;
        char *receiver = ptr->NodePtr->send.receiver;
        

        printf("E-mail sent from %s to %s: %s\n", sender, receiver, msg);
        ptr = ptr->NodePtr->send.next;
    }
}

void printScheduleTree(){
    TreeNode *ptr = ScheduleRoot;
    int b = 0;
    while (ptr != NULL)
    {
        b = b + 1;
        char *receiver = ptr->NodePtr->sch.receiver;
        char *msg = ptr->NodePtr->sch.schMsg;
        char *date = ptr->NodePtr->sch.date;
        char *time = ptr->NodePtr->sch.time;
        char *mySender = ptr->NodePtr->sch.sender;

        char day[1000], month[1000], year[1000];
        char rightHour[1000], rightMin[1000]; 
        substr(date, day, 0, 2);
        substr(date, month, 3, 2);
        substr(date, year, 6, 4);
        char *myMonth = getMonth(month);
        char myDayFirstIndex[1000];
        char *myDay;
        substr(day, myDayFirstIndex, 0, 1);
        if (strcmp(myDayFirstIndex, "0") == 0)
        {
            substr(day, myDay, 1, 1);
        }
        else
        {
            myDay = strdup(day);
        }
        
        printf("E-mail scheduled to be sent from %s on %s %s, %s, %s to %s: %s\n", mySender, myMonth, myDay, year, time, receiver, msg);
        
       
            
        
        ptr = ptr->NodePtr->sch.next;
    }
}


char *getMonth(char *month){
    if (strcmp(month, "01") == 0) {return "January";}
    if (strcmp(month, "02") == 0) {return "February";}
    if (strcmp(month, "03") == 0) {return "March";}
    if (strcmp(month, "04") == 0) {return "April";}
    if (strcmp(month, "05") == 0) {return "May";}
    if (strcmp(month, "06") == 0) {return "June";}
    if (strcmp(month, "07") == 0) {return "July";}
    if (strcmp(month, "08") == 0) {return "August";}
    if (strcmp(month, "09") == 0) {return "September";}
    if (strcmp(month, "10") == 0) {return "October";}
    if (strcmp(month, "11") == 0) {return "November";}
    else {return "December";}
}

int main ()
{
   if (yyparse()){

      printf("ERROR\n");
      return 1;
    } 
    else {   
        if (error == 0){
            printSendTree();
            printScheduleTree();
        }

        return 0;
    } 
}