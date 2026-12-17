# expressions runtime API

- Module: expressions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:40Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### expressions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ExpressionParser", 
    "FastStringIO", 
    "ParserException", 
    "SoftException", 
    "_Tokenizer", 
    "absolute_import", 
    "parseExpression", 
    "token", 
    "tokenize"
  ]
}

### expressions.ExpressionParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CMP_OPERATORS", 
    "_SUM_OPERATORS", 
    "_parseAndExpression", 
    "_parseCondition", 
    "_parseExpression", 
    "_parseOperator", 
    "_parseOrExpression", 
    "_parseSum", 
    "_parseTerm", 
    "parseExpression"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### expressions.ExpressionParser._parseAndExpression

- Kind: method
- Signature: (self, tokenizer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions.ExpressionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenizer"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions.ExpressionParser._parseCondition

- Kind: method
- Signature: (self, tokenizer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions.ExpressionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenizer"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions.ExpressionParser._parseExpression

- Kind: method
- Signature: (self, tokenizer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions.ExpressionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenizer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions.ExpressionParser._parseOperator

- Kind: method
- Signature: (self, tokenizer, operators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions.ExpressionParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenizer", 
      "operators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions.ExpressionParser._parseOrExpression

- Kind: method
- Signature: (self, tokenizer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions.ExpressionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenizer"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions.ExpressionParser._parseSum

- Kind: method
- Signature: (self, tokenizer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions.ExpressionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenizer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions.ExpressionParser._parseTerm

- Kind: method
- Signature: (self, tokenizer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions.ExpressionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenizer"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions.ExpressionParser.parseExpression

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions.ExpressionParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions.FastStringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "StringIO([s]) -- Return a StringIO-like stream for reading or writing", 
    "kind": "native_callable"
  }
}

### expressions.ParserException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### expressions.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### expressions._Tokenizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Tokenizer__next", 
    "match", 
    "peek"
  ], 
  "bases": []
}

### expressions._Tokenizer._Tokenizer__next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions._Tokenizer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions._Tokenizer.match

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions._Tokenizer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "toknum", 
      "tokval"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions._Tokenizer.peek

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "expressions._Tokenizer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### expressions.parseExpression

- Kind: function
- Signature: (condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/expressions.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- expressions.ExpressionParser — DECLARES_METHOD → expressions.ExpressionParser._parseAndExpression (Runtime class dictionary)
- expressions.ExpressionParser — DECLARES_METHOD → expressions.ExpressionParser._parseCondition (Runtime class dictionary)
- expressions.ExpressionParser — DECLARES_METHOD → expressions.ExpressionParser._parseExpression (Runtime class dictionary)
- expressions.ExpressionParser — DECLARES_METHOD → expressions.ExpressionParser._parseOperator (Runtime class dictionary)
- expressions.ExpressionParser — DECLARES_METHOD → expressions.ExpressionParser._parseOrExpression (Runtime class dictionary)
- expressions.ExpressionParser — DECLARES_METHOD → expressions.ExpressionParser._parseSum (Runtime class dictionary)
- expressions.ExpressionParser — DECLARES_METHOD → expressions.ExpressionParser._parseTerm (Runtime class dictionary)
- expressions.ExpressionParser — DECLARES_METHOD → expressions.ExpressionParser.parseExpression (Runtime class dictionary)
- expressions.ExpressionParser — INHERITS → __builtin__.object (Runtime class __bases__)
- expressions.ParserException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- expressions.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- expressions._Tokenizer — DECLARES_METHOD → expressions._Tokenizer._Tokenizer__next (Runtime class dictionary)
- expressions._Tokenizer — DECLARES_METHOD → expressions._Tokenizer.match (Runtime class dictionary)
- expressions._Tokenizer — DECLARES_METHOD → expressions._Tokenizer.peek (Runtime class dictionary)
- expressions — IMPORTS → token (Runtime module namespace reference)
- expressions — IMPORTS → tokenize (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:40Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 16 relationships.
