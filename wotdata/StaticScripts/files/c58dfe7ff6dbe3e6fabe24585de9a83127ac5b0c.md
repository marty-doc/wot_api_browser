# Static script analysis

- Source: scripts/common/Lib/lib2to3/pgen2/token.pyc
- Source type: loose
- Package: 
- SHA-1: 6f2cbf087dec176de6a9ca568b7b644627ed95c6
- Status: **BYTECODE_DECOMPILED**
- Module: token

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ENDMARKER — assignment (line 2)
- NAME — assignment (line 3)
- NUMBER — assignment (line 4)
- STRING — assignment (line 5)
- NEWLINE — assignment (line 6)
- INDENT — assignment (line 7)
- DEDENT — assignment (line 8)
- LPAR — assignment (line 9)
- RPAR — assignment (line 10)
- LSQB — assignment (line 11)
- RSQB — assignment (line 12)
- COLON — assignment (line 13)
- COMMA — assignment (line 14)
- SEMI — assignment (line 15)
- PLUS — assignment (line 16)
- MINUS — assignment (line 17)
- STAR — assignment (line 18)
- SLASH — assignment (line 19)
- VBAR — assignment (line 20)
- AMPER — assignment (line 21)
- LESS — assignment (line 22)
- GREATER — assignment (line 23)
- EQUAL — assignment (line 24)
- DOT — assignment (line 25)
- PERCENT — assignment (line 26)
- BACKQUOTE — assignment (line 27)
- LBRACE — assignment (line 28)
- RBRACE — assignment (line 29)
- EQEQUAL — assignment (line 30)
- NOTEQUAL — assignment (line 31)
- LESSEQUAL — assignment (line 32)
- GREATEREQUAL — assignment (line 33)
- TILDE — assignment (line 34)
- CIRCUMFLEX — assignment (line 35)
- LEFTSHIFT — assignment (line 36)
- RIGHTSHIFT — assignment (line 37)
- DOUBLESTAR — assignment (line 38)
- PLUSEQUAL — assignment (line 39)
- MINEQUAL — assignment (line 40)
- STAREQUAL — assignment (line 41)
- SLASHEQUAL — assignment (line 42)
- PERCENTEQUAL — assignment (line 43)
- AMPEREQUAL — assignment (line 44)
- VBAREQUAL — assignment (line 45)
- CIRCUMFLEXEQUAL — assignment (line 46)
- LEFTSHIFTEQUAL — assignment (line 47)
- RIGHTSHIFTEQUAL — assignment (line 48)
- DOUBLESTAREQUAL — assignment (line 49)
- DOUBLESLASH — assignment (line 50)
- DOUBLESLASHEQUAL — assignment (line 51)
- AT — assignment (line 52)
- ATEQUAL — assignment (line 53)
- OP — assignment (line 54)
- COMMENT — assignment (line 55)
- NL — assignment (line 56)
- RARROW — assignment (line 57)
- ERRORTOKEN — assignment (line 58)
- N_TOKENS — assignment (line 59)
- NT_OFFSET — assignment (line 60)
- tok_name — assignment (line 61)
- ISTERMINAL — function (line 66)
  - Arguments: x
- ISNONTERMINAL — function (line 70)
  - Arguments: x
- ISEOF — function (line 74)
  - Arguments: x

## Imports and inheritance


## Function and method calls

- token -> globals().items (line 62)
- token -> globals (line 62)
- token -> type (line 63)
- token -> type (line 63)

## Attribute access

- globals().items [LOAD] (line 62)

## Control flow and exception handling

- FOR in token (line 62)
- IF in token (line 63)
- RETURN in ISTERMINAL (line 67)
- RETURN in ISNONTERMINAL (line 71)
- RETURN in ISEOF (line 75)

## Name references

- globals in token (line 62)
- type in token (line 63)
- _value in token (line 63)
- type in token (line 63)
- tok_name in token (line 64)
- _value in token (line 64)
- _name in token (line 64)
- x in ISTERMINAL (line 67)
- NT_OFFSET in ISTERMINAL (line 67)
- x in ISNONTERMINAL (line 71)
- NT_OFFSET in ISNONTERMINAL (line 71)
- x in ISEOF (line 75)
- ENDMARKER in ISEOF (line 75)
