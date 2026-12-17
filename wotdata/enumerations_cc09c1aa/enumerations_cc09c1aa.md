# enumerations runtime API

- Module: enumerations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:31Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### enumerations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AttributeEnumItem", 
    "CallabbleEnumItem", 
    "EnumException", 
    "EnumItem", 
    "Enumeration", 
    "SoftException", 
    "absolute_import", 
    "basestring", 
    "iteritems", 
    "listvalues"
  ]
}

### enumerations.AttributeEnumItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_AttributeEnumItem__data", 
    "get"
  ], 
  "bases": [
    "enumerations.EnumItem"
  ]
}

### enumerations.AttributeEnumItem.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.AttributeEnumItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attr", 
      "defval"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enumerations.CallabbleEnumItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_CallabbleEnumItem__function"
  ], 
  "bases": [
    "enumerations.EnumItem"
  ]
}

### enumerations.EnumException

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

### enumerations.EnumItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EnumItem__index", 
    "_EnumItem__name", 
    "index", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### enumerations.EnumItem.index

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.EnumItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enumerations.EnumItem.name

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.EnumItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### enumerations.Enumeration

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

### enumerations.Enumeration._Enumeration__appendEnumItem

- Kind: method
- Signature: (self, idx, enumItem, instance, uniqueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration", 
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

### enumerations.Enumeration._Enumeration__appendEnumItems

- Kind: method
- Signature: (self, enumList, instance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration", 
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

### enumerations.Enumeration.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration", 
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

### enumerations.Enumeration.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration", 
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

### enumerations.Enumeration.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration", 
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

### enumerations.Enumeration.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration", 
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

### enumerations.Enumeration.of

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration", 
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

### enumerations.SoftException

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

### enumerations.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### enumerations.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### enumerations.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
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

- enumerations.AttributeEnumItem — DECLARES_METHOD → enumerations.AttributeEnumItem.get (Runtime class dictionary)
- enumerations.AttributeEnumItem — INHERITS → enumerations.EnumItem (Runtime class __bases__)
- enumerations.CallabbleEnumItem — INHERITS → enumerations.EnumItem (Runtime class __bases__)
- enumerations.EnumException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- enumerations.EnumItem — DECLARES_METHOD → enumerations.EnumItem.index (Runtime class dictionary)
- enumerations.EnumItem — DECLARES_METHOD → enumerations.EnumItem.name (Runtime class dictionary)
- enumerations.EnumItem — INHERITS → __builtin__.object (Runtime class __bases__)
- enumerations.Enumeration — DECLARES_METHOD → enumerations.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- enumerations.Enumeration — DECLARES_METHOD → enumerations.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- enumerations.Enumeration — DECLARES_METHOD → enumerations.Enumeration.all (Runtime class dictionary)
- enumerations.Enumeration — DECLARES_METHOD → enumerations.Enumeration.inject (Runtime class dictionary)
- enumerations.Enumeration — DECLARES_METHOD → enumerations.Enumeration.keys (Runtime class dictionary)
- enumerations.Enumeration — DECLARES_METHOD → enumerations.Enumeration.lookup (Runtime class dictionary)
- enumerations.Enumeration — DECLARES_METHOD → enumerations.Enumeration.of (Runtime class dictionary)
- enumerations.Enumeration — INHERITS → __builtin__.object (Runtime class __bases__)
- enumerations.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- enumerations.basestring — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:31Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 17 relationships.
