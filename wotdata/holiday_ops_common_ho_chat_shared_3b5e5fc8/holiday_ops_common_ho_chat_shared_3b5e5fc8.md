# holiday_ops_common.ho_chat_shared runtime API

- Module: holiday_ops_common.ho_chat_shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:08Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### holiday_ops_common.ho_chat_shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Enumeration", 
    "HO_ERROR_TYPE", 
    "SM_TYPES", 
    "SM_TYPE_HO_ERROR_NOTIFICATION", 
    "absolute_import"
  ]
}

### holiday_ops_common.ho_chat_shared.Enumeration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<member '__doc__' of 'Enumeration' objects>

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_chat_shared.Enumeration._Enumeration__appendEnumItem

- Kind: method
- Signature: (self, idx, enumItem, instance, uniqueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "enumItem", 
      "instance", 
      "uniqueNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_chat_shared.Enumeration._Enumeration__appendEnumItems

- Kind: method
- Signature: (self, enumList, instance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_chat_shared.Enumeration.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_chat_shared.Enumeration.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_chat_shared.Enumeration.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_chat_shared.Enumeration.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_chat_shared.Enumeration.of

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_chat_shared.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.ho_chat_shared.SM_TYPE_HO_ERROR_NOTIFICATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops_common.ho_chat_shared.Enumeration — DECLARES_METHOD → holiday_ops_common.ho_chat_shared.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- holiday_ops_common.ho_chat_shared.Enumeration — DECLARES_METHOD → holiday_ops_common.ho_chat_shared.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- holiday_ops_common.ho_chat_shared.Enumeration — DECLARES_METHOD → holiday_ops_common.ho_chat_shared.Enumeration.all (Runtime class dictionary)
- holiday_ops_common.ho_chat_shared.Enumeration — DECLARES_METHOD → holiday_ops_common.ho_chat_shared.Enumeration.inject (Runtime class dictionary)
- holiday_ops_common.ho_chat_shared.Enumeration — DECLARES_METHOD → holiday_ops_common.ho_chat_shared.Enumeration.keys (Runtime class dictionary)
- holiday_ops_common.ho_chat_shared.Enumeration — DECLARES_METHOD → holiday_ops_common.ho_chat_shared.Enumeration.lookup (Runtime class dictionary)
- holiday_ops_common.ho_chat_shared.Enumeration — DECLARES_METHOD → holiday_ops_common.ho_chat_shared.Enumeration.of (Runtime class dictionary)
- holiday_ops_common.ho_chat_shared.Enumeration — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:08Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
