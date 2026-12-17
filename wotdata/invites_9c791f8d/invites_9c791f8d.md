# invites runtime API

- Module: invites
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:39Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### invites

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Enumeration", 
    "INVITE_STATUS", 
    "INVITE_TYPES", 
    "_g_defaultInviteConfig", 
    "_g_invitesConfig", 
    "absolute_import", 
    "getInviteConfig"
  ]
}

### invites.Enumeration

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

### invites.Enumeration._Enumeration__appendEnumItem

- Kind: method
- Signature: (self, idx, enumItem, instance, uniqueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "invites.Enumeration", 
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

### invites.Enumeration._Enumeration__appendEnumItems

- Kind: method
- Signature: (self, enumList, instance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "invites.Enumeration", 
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

### invites.Enumeration.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "invites.Enumeration", 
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

### invites.Enumeration.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "invites.Enumeration", 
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

### invites.Enumeration.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "invites.Enumeration", 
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

### invites.Enumeration.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "invites.Enumeration", 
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

### invites.Enumeration.of

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "invites.Enumeration", 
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

### invites.getInviteConfig

- Kind: function
- Signature: (inviteTypeIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "inviteTypeIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/invites.py", 
    "first_line": 33, 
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

- invites.Enumeration — DECLARES_METHOD → invites.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- invites.Enumeration — DECLARES_METHOD → invites.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- invites.Enumeration — DECLARES_METHOD → invites.Enumeration.all (Runtime class dictionary)
- invites.Enumeration — DECLARES_METHOD → invites.Enumeration.inject (Runtime class dictionary)
- invites.Enumeration — DECLARES_METHOD → invites.Enumeration.keys (Runtime class dictionary)
- invites.Enumeration — DECLARES_METHOD → invites.Enumeration.lookup (Runtime class dictionary)
- invites.Enumeration — DECLARES_METHOD → invites.Enumeration.of (Runtime class dictionary)
- invites.Enumeration — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:39Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
