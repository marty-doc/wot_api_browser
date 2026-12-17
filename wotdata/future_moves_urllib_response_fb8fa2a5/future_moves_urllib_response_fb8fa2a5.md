# future.moves.urllib.response runtime API

- Module: future.moves.urllib.response
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:36Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### future.moves.urllib.response

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PY3", 
    "addbase", 
    "addclosehook", 
    "addinfo", 
    "addinfourl", 
    "standard_library"
  ]
}

### future.moves.urllib.response.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.moves.urllib.response.addbase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "close"
  ], 
  "bases": []
}

### future.moves.urllib.response.addbase.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addbase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 984, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.response.addclosehook

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "close"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### future.moves.urllib.response.addclosehook.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addclosehook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.response.addinfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### future.moves.urllib.response.addinfo.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addinfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.response.addinfourl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getcode", 
    "geturl", 
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### future.moves.urllib.response.addinfourl.getcode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addinfourl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.response.addinfourl.geturl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addinfourl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.response.addinfourl.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.response.addinfourl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1031, 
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

- future.moves.urllib.response.addbase — DECLARES_METHOD → future.moves.urllib.response.addbase.close (Runtime class dictionary)
- future.moves.urllib.response.addclosehook — DECLARES_METHOD → future.moves.urllib.response.addclosehook.close (Runtime class dictionary)
- future.moves.urllib.response.addclosehook — INHERITS → urllib.addbase (Runtime class __bases__)
- future.moves.urllib.response.addinfourl — DECLARES_METHOD → future.moves.urllib.response.addinfourl.getcode (Runtime class dictionary)
- future.moves.urllib.response.addinfourl — DECLARES_METHOD → future.moves.urllib.response.addinfourl.geturl (Runtime class dictionary)
- future.moves.urllib.response.addinfourl — DECLARES_METHOD → future.moves.urllib.response.addinfourl.info (Runtime class dictionary)
- future.moves.urllib.response.addinfourl — INHERITS → urllib.addbase (Runtime class __bases__)
- future.moves.urllib.response.addinfo — DECLARES_METHOD → future.moves.urllib.response.addinfo.info (Runtime class dictionary)
- future.moves.urllib.response.addinfo — INHERITS → urllib.addbase (Runtime class __bases__)
- future.moves.urllib.response — IMPORTS → future.standard_library (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:36Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 10 relationships.
