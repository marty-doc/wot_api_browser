# ContactInfo runtime API

- Module: ContactInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:45Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### ContactInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ContactInfo", 
    "Settings", 
    "absolute_import"
  ]
}

### ContactInfo.ContactInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "KEY_EMAIL", 
    "KEY_HOST", 
    "KEY_PASSWORD", 
    "KEY_REMEMBER", 
    "KEY_USER", 
    "_ContactInfo__checkLoginDataSection", 
    "getLoginDataSection", 
    "readLocalLoginData", 
    "writeLocalLoginData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ContactInfo.ContactInfo._ContactInfo__checkLoginDataSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ContactInfo.ContactInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ContactInfo.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ContactInfo.ContactInfo.getLoginDataSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ContactInfo.ContactInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ContactInfo.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ContactInfo.ContactInfo.readLocalLoginData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ContactInfo.ContactInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ContactInfo.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ContactInfo.ContactInfo.writeLocalLoginData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ContactInfo.ContactInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ContactInfo.py", 
    "first_line": 34, 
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

- ContactInfo.ContactInfo — DECLARES_METHOD → ContactInfo.ContactInfo._ContactInfo__checkLoginDataSection (Runtime class dictionary)
- ContactInfo.ContactInfo — DECLARES_METHOD → ContactInfo.ContactInfo.getLoginDataSection (Runtime class dictionary)
- ContactInfo.ContactInfo — DECLARES_METHOD → ContactInfo.ContactInfo.readLocalLoginData (Runtime class dictionary)
- ContactInfo.ContactInfo — DECLARES_METHOD → ContactInfo.ContactInfo.writeLocalLoginData (Runtime class dictionary)
- ContactInfo.ContactInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- ContactInfo — IMPORTS → Settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:45Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
