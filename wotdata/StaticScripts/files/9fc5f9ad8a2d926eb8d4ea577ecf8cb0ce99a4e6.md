# Static script analysis

- Source: scripts/common/py2to3/backport/inspect.py
- Source type: loose
- Package: 
- SHA-1: 3ac2148175e58a3582ff2a61e670edc21709fdd5
- Status: **SOURCE_PARSED**
- Module: inspect

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _joinseq — function (line 7)
  - Arguments: seq
- _strseq — function (line 13)
  - Arguments: obj; convert; join
  - Defaults: Name(id='_joinseq', ctx=Load())
- getargspec — function (line 19)
  - Arguments: func
- formatargspec — function (line 25)
  - Arguments: args; varargs; varkw; defaults; kwonlyargs; kwonlydefaults; annotations; formatarg; formatvarargs; formatvarkw; formatvalue; join
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load()); Name(id='None', ctx=Load()); Name(id='None', ctx=Load()); Name(id='None', ctx=Load()); Name(id='None', ctx=Load()); Name(id='str', ctx=Load()); Lambda(args=arguments(args=[Name(id='name', ctx=Param())], vararg=None, kwarg=None, defaults=[]), body=BinOp(left=Str(s='*'), op=Add(), right=Name(id='name', ctx=Load()))); Lambda(args=arguments(args=[Name(id='name', ctx=Param())], vararg=None, kwarg=None, defaults=[]), body=BinOp(left=Str(s='**'), op=Add(), right=Name(id='name', ctx=Load()))); Lambda(args=arguments(args=[Name(id='value', ctx=Param())], vararg=None, kwarg=None, defaults=[]), body=BinOp(left=Str(s='='), op=Add(), right=Call(func=Name(id='repr', ctx=Load()), args=[Name(id='value', ctx=Load())], keywords=[], starargs=None, kwargs=None))); Name(id='_joinseq', ctx=Load())
- formatargspec.specs — assignment (line 26)
- formatargspec.firstdefault — assignment (line 28)
- formatargspec.spec — assignment (line 30)
- formatargspec.spec — assignment (line 32)

## Imports and inheritance

- inspect -> __future__ (IMPORTS, line 2)
- inspect -> inspect (IMPORTS, line 3)
- inspect -> future.utils (IMPORTS, line 4)
- inspect -> py2to3.utils (IMPORTS, line 5)

## Function and method calls

- _joinseq -> len (line 8)
- _joinseq -> join (line 10)
- _strseq -> isinstance (line 14)
- _strseq -> join (line 15)
- _strseq -> lmap (line 15)
- _strseq -> _strseq (line 15)
- _strseq -> convert (line 16)
- getargspec -> inspect.getfullargspec (line 21)
- getargspec -> inspect.getargspec (line 22)
- formatargspec -> len (line 28)
- formatargspec -> len (line 28)
- formatargspec -> enumerate (line 29)
- formatargspec -> _strseq (line 30)
- formatargspec -> formatvalue (line 32)
- formatargspec -> specs.append (line 33)
- formatargspec -> specs.append (line 36)
- formatargspec -> formatvarargs (line 36)
- formatargspec -> specs.append (line 38)
- formatargspec -> formatvarkw (line 38)
- formatargspec -> join (line 39)

## Attribute access

- join [LOAD] (line 10)
- inspect.getfullargspec [LOAD] (line 21)
- inspect.getargspec [LOAD] (line 22)
- specs.append [LOAD] (line 33)
- specs.append [LOAD] (line 36)
- specs.append [LOAD] (line 38)
- join [LOAD] (line 39)

## Control flow and exception handling

- IF in _joinseq (line 8)
- RETURN in _joinseq (line 9)
- RETURN in _joinseq (line 10)
- IF in _strseq (line 14)
- RETURN in _strseq (line 15)
- RETURN in _strseq (line 16)
- IF in getargspec (line 20)
- RETURN in getargspec (line 21)
- RETURN in getargspec (line 22)
- IF in formatargspec (line 27)
- FOR in formatargspec (line 29)
- IF in formatargspec (line 31)
- IF in formatargspec (line 35)
- IF in formatargspec (line 37)
- RETURN in formatargspec (line 39)

## Name references

- len in _joinseq (line 8)
- seq in _joinseq (line 8)
- seq in _joinseq (line 9)
- seq in _joinseq (line 10)
- isinstance in _strseq (line 14)
- obj in _strseq (line 14)
- list in _strseq (line 14)
- tuple in _strseq (line 14)
- join in _strseq (line 15)
- lmap in _strseq (line 15)
- convert in _strseq (line 15)
- join in _strseq (line 15)
- _strseq in _strseq (line 15)
- o in _strseq (line 15)
- c in _strseq (line 15)
- j in _strseq (line 15)
- obj in _strseq (line 15)
- convert in _strseq (line 16)
- obj in _strseq (line 16)
- PY3 in getargspec (line 20)
- inspect in getargspec (line 21)
- func in getargspec (line 21)
- inspect in getargspec (line 22)
- func in getargspec (line 22)
- defaults in formatargspec (line 27)
- len in formatargspec (line 28)
- args in formatargspec (line 28)
- len in formatargspec (line 28)
- defaults in formatargspec (line 28)
- enumerate in formatargspec (line 29)
- args in formatargspec (line 29)
- _strseq in formatargspec (line 30)
- arg in formatargspec (line 30)
- formatarg in formatargspec (line 30)
- join in formatargspec (line 30)
- defaults in formatargspec (line 31)
- i in formatargspec (line 31)
- firstdefault in formatargspec (line 31)
- spec in formatargspec (line 32)
- formatvalue in formatargspec (line 32)
- defaults in formatargspec (line 32)
- i in formatargspec (line 32)
- firstdefault in formatargspec (line 32)
- specs in formatargspec (line 33)
- spec in formatargspec (line 33)
- varargs in formatargspec (line 35)
- None in formatargspec (line 35)
- specs in formatargspec (line 36)
- formatvarargs in formatargspec (line 36)
- varargs in formatargspec (line 36)
- varkw in formatargspec (line 37)
- None in formatargspec (line 37)
- specs in formatargspec (line 38)
- formatvarkw in formatargspec (line 38)
- varkw in formatargspec (line 38)
- specs in formatargspec (line 39)
