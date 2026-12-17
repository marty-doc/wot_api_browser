# items.passports runtime API

- Module: items.passports
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:24Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### items.passports

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PassportCache", 
    "absolute_import", 
    "acceptOn", 
    "distinctFrom", 
    "invalidFemalePassportProducer", 
    "invalidMalePassportProducer", 
    "maxAttempts", 
    "passport_generator", 
    "typing", 
    "uniformIds"
  ]
}

### items.passports.PassportCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.list"
  ]
}

### items.passports.acceptOn

- Kind: function
- Signature: (key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "value"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.passports.distinctFrom

- Kind: function
- Signature: (old=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "old"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.passports.invalidFemalePassportProducer

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.passports.invalidMalePassportProducer

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.passports.maxAttempts

- Kind: function
- Signature: (count=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "count"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.passports.passport_generator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "isPremium", 
      "method"
    ], 
    "code_flags": 16487, 
    "defaults": [
      "False", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.passports.uniformIds

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 103, 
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

- items.passports.PassportCache — INHERITS → __builtin__.list (Runtime class __bases__)
- items.passports — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:24Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 2 relationships.
