%{
#include <stdio.h>
void yyerror (const char *msg){
    return;
}

%}

%token tMAIL tENDMAIL tSCHEDULE tENDSCHEDULE tSEND tSET tTO tFROM tAT tCOMMA tCOLON tLPR tRPR tLBR tRBR tIDENT tSTRING tDATE tTIME tADDRESS
%start mail
%%

mail : 
    | mailblock mail
    | setStatement mail

;

mailblock : tMAIL tFROM tADDRESS tCOLON insidemail tENDMAIL
;

insidemail :
            | setStatement insidemail
            | sendStatement insidemail
            | scheduleStatement insidemail

;

setStatement : tSET tIDENT tLPR tSTRING tRPR
;

sendStatement : tSEND tLBR tIDENT tRBR tTO recipientlist
                | tSEND tLBR tSTRING tRBR tTO recipientlist
;

scheduleStatement : tSCHEDULE tAT tLBR tDATE tCOMMA tTIME tRBR tCOLON insideschedule tENDSCHEDULE
;

insideschedule : sendStatement
                | sendStatement insideschedule
;



recipientlist : tLBR recipients tRBR
;

recipients : recipient
            | recipient tCOMMA recipients
;
recipient : tLPR tADDRESS tRPR
            | tLPR tSTRING tCOMMA tADDRESS tRPR
            | tLPR tIDENT tCOMMA tADDRESS tRPR
;

%%

int main()
{
    if (yyparse()){
        printf("ERROR\n");
        return 1;
    }
    else{
        printf("OK\n");
        return 0;
    }




}