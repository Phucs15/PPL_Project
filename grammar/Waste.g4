grammar Waste;

program
    : statement* EOF
    ;

statement
    : ruleStmt
    | itemStmt
    ;

ruleStmt
    : RULE IDENT COLON expression
    ;

itemStmt
    : ITEM STRING MATERIAL STRING (CONFIDENCE NUMBER)?
    ;

expression
    : orExpr
    ;

orExpr
    : andExpr (OR andExpr)*
    ;

andExpr
    : comparison (AND comparison)*
    ;

comparison
    : field comparator value
    ;

field
    : MATERIAL
    | CONFIDENCE
    | IDENT
    ;

comparator
    : EQ
    | GT
    | GE
    | LT
    | LE
    ;

value
    : STRING
    | NUMBER
    ;

RULE: 'rule';
ITEM: 'item';
MATERIAL: 'material';
CONFIDENCE: 'confidence';
AND: 'AND';
OR: 'OR';
EQ: '==';
GT: '>';
GE: '>=';
LT: '<';
LE: '<=';
COLON: ':';

IDENT: [a-zA-Z_][a-zA-Z0-9_]*;
NUMBER: [0-9]+ ('.' [0-9]+)?;
STRING: '"' ( '\\"' | ~["\r\n] )* '"';

COMMENT: '#' ~[\r\n]* -> skip;
WS: [ \t\r\n]+ -> skip;
