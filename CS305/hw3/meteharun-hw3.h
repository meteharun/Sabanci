#ifndef __METEHARUNHW3_H
#define __METEHARUNHW3_H

typedef enum { VAR, SEND, SCH, RECIP } NodeType;

typedef struct MyStruct {

        char * str;
        int lineNum;

} MyStruct;

typedef struct SendNode {
        char *msg;
        char *sender;
        char *receiver;
        
        struct TreeNode *next;
} SendNode;

typedef struct SchNode {

        char *schMsg;
        char *sender;
        char *receiver;
        char *date;
        char *time;
        
        struct TreeNode *next;
} SchNode;

typedef struct VarNode {

        char *ident;
        char *ident_val;

        struct TreeNode *next;
} VarNode;

typedef struct RecipNode{

        //bool check;
        int check;
        char *name;
        char *address;

        struct TreeNode *next;
} RecipNode;

typedef union {
        VarNode var;
        SendNode send;
        SchNode sch;
        RecipNode recipient;
} Node;

typedef struct TreeNode{
        NodeType thisNodeType;
        Node * NodePtr;
} TreeNode;

void getVarNode (char *, char *);

TreeNode * getScheduleNode (char *, char *, char *, char *, int, int);
TreeNode * getScheduleNodeList(TreeNode *, char *, char *, int, int);

TreeNode * getSendNode (TreeNode *, char *, int, int);
TreeNode * getSendNodeList (char *, TreeNode *, int, int);

TreeNode * getRecipientNode (char *);
TreeNode * getRecipientNode2 (char *, char *, int, int);
TreeNode * getRecipientList (TreeNode *, TreeNode *);

void addSchedule(TreeNode *);
char * checkVar (char *);

void substr(char *, char *, int, int);
void printSendTree();
void printScheduleTree();
int isValidDate(char *);
int isValidTime(char *);
char *getMonth(char *);

#endif