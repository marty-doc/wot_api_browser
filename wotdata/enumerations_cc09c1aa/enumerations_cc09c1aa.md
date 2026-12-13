# enumerations runtime API

- Module: enumerations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:09Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### enumerations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "attribute_count": 7, 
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
  "owner_class": "enumerations.AttributeEnumItem"
}

### enumerations.CallabbleEnumItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 2, 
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
  "attribute_count": 11, 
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
  "owner_class": "enumerations.EnumItem"
}

### enumerations.EnumItem.name

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.EnumItem"
}

### enumerations.Enumeration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<member '__doc__' of 'Enumeration' objects>

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration._Enumeration__appendEnumItems

- Kind: method
- Signature: (self, enumList, instance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration.of

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 2, 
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
  "callable": true
}

### enumerations.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:40:23Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 17 relationships.
