# pprint runtime API

- Module: pprint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:25Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### pprint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "PrettyPrinter", 
    "_StringIO", 
    "_commajoin", 
    "_id", 
    "_len", 
    "_perfcheck", 
    "_recursion", 
    "_safe_repr", 
    "_sorted", 
    "_sys", 
    "_type", 
    "isreadable", 
    "isrecursive", 
    "pformat", 
    "pprint", 
    "saferepr", 
    "warnings"
  ]
}

### pprint.PrettyPrinter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "_repr", 
    "format", 
    "isreadable", 
    "isrecursive", 
    "pformat", 
    "pprint"
  ], 
  "bases": []
}

### pprint.PrettyPrinter._format

- Kind: method
- Signature: (self, object, stream, indent, allowance, context, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter._repr

- Kind: method
- Signature: (self, object, context, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter.format

- Kind: method
- Signature: (self, object, context, maxlevels, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter.isreadable

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter.isrecursive

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter.pformat

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter.pprint

- Kind: method
- Signature: (self, object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint._StringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true
}

### pprint._commajoin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

S.join(iterable) -> string

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

Attributes JSON:
{
  "callable": true
}

### pprint._id

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

id(object) -> integer

Return the identity of an object.  This is guaranteed to be unique among
simultaneously existing objects.  (Hint: it's the object's memory address.)

Attributes JSON:
{
  "callable": true
}

### pprint._len

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

len(object) -> integer

Return the number of items of a sequence or collection.

Attributes JSON:
{
  "callable": true
}

### pprint._perfcheck

- Kind: function
- Signature: (object=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pprint._recursion

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pprint._safe_repr

- Kind: function
- Signature: (object, context, maxlevels, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pprint._sorted

- Kind: function
- Signature: (iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pprint._type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pprint.isreadable

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pprint.isrecursive

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pprint.pformat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pprint.pprint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### pprint.saferepr

- Kind: function
- Signature: (object)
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

- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter._format (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter._repr (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter.format (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter.isreadable (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter.isrecursive (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter.pformat (Runtime class dictionary)
- pprint.PrettyPrinter — DECLARES_METHOD → pprint.PrettyPrinter.pprint (Runtime class dictionary)
- pprint._type — INHERITS → __builtin__.object (Runtime class __bases__)
- pprint — IMPORTS → sys (Runtime module namespace reference)
- pprint — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:25Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 10 relationships.
