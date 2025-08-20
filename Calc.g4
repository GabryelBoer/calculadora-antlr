grammar Calc;

program: stat+ ;

stat: assign
    | print
    | read
    | expr
    ;

assign: ID '=' expr ;
print: 'print' expr ;
read: 'read' ID ;

expr: term exprRest ;
exprRest: ('+' term exprRest
         | '-' term exprRest
         )?
         ;

term: factor termRest ;
termRest: ('*' factor termRest
         | '/' factor termRest
         )?
         ;

factor: base factorRest ;
factorRest: ('^' base factorRest)? ;

base: '(' expr ')'
    | NUMBER
    | ID
    ;

ID: [a-zA-Z_][a-zA-Z_0-9]* ;
NUMBER: [0-9]+ ('.' [0-9]+)? ;
WS: [ \t\r\n]+ -> skip ;
