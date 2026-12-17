# gui.shared.utils.requesters.token runtime API

- Module: gui.shared.utils.requesters.token
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:44Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.token

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Token", 
    "absolute_import", 
    "namedtuple"
  ]
}

### gui.shared.utils.requesters.token.Token

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Token(expireTime, count)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "expireTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.token.Token._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.token.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.token.Token._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Token object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.token.Token", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.token.Token._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Token object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.token.Token", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.token.Token.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.token.Token"
}

### gui.shared.utils.requesters.token.Token.expireTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.token.Token"
}

### gui.shared.utils.requesters.token.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.token.Token — DECLARES_METHOD → gui.shared.utils.requesters.token.Token._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.token.Token — DECLARES_METHOD → gui.shared.utils.requesters.token.Token._make (Runtime class dictionary)
- gui.shared.utils.requesters.token.Token — DECLARES_METHOD → gui.shared.utils.requesters.token.Token._replace (Runtime class dictionary)
- gui.shared.utils.requesters.token.Token — DECLARES_PROPERTY → gui.shared.utils.requesters.token.Token.count (Runtime property descriptor)
- gui.shared.utils.requesters.token.Token — DECLARES_PROPERTY → gui.shared.utils.requesters.token.Token.expireTime (Runtime property descriptor)
- gui.shared.utils.requesters.token.Token — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:44Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 6 relationships.
