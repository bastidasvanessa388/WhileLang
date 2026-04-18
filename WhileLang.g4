grammar WhileLang;

program : stat* EOF ;

stat
    : type ID '=' expr ';'                             # DeclStat
    | ID '=' expr ';'                                  # AssignStat
    | 'if' '(' expr ')' block ('else' block)?          # IfStat
    | 'while' '(' expr ')' block                       # WhileStat
    | 'break' ';'                                      # BreakStat
    | 'continue' ';'                                   # ContinueStat
    ;

block : '{' stat* '}' ;

expr
    : expr op=('*' | '/') expr                         # MulDiv
    | expr op=('+' | '-') expr                         # AddSub
    | expr op=('<' | '>' | '<=' | '>=' | '==' | '!=') expr  # Comparison
    | INT                                              # IntLit
    | STRING                                           # StringLit
    | ID                                               # IdExpr
    | '(' expr ')'                                     # Parens
    ;

type : 'int' | 'string' ;

INT    : [0-9]+ ;
STRING : '"' (~["\r\n])* '"' ;
ID     : [a-zA-Z_][a-zA-Z_0-9]* ;
WS     : [ \t\r\n]+ -> skip ;
COMMENT: '//' ~[\r\n]* -> skip ;
