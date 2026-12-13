# copy_reg runtime API

- Module: copy_reg
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:50Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### copy_reg

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ClassType", 
    "_HEAPTYPE", 
    "_extension_cache", 
    "_extension_registry", 
    "_inverted_registry", 
    "_reconstructor", 
    "_reduce_ex", 
    "_slotnames", 
    "add_extension", 
    "clear_extension_cache", 
    "constructor", 
    "dispatch_table", 
    "pickle", 
    "pickle_complex", 
    "remove_extension"
  ]
}

### copy_reg._ClassType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

classobj(name, bases, dict)

Create a class object.  The name must be a string; the second argument
a tuple of classes, and the third a dictionary.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### copy_reg._HEAPTYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### copy_reg._reconstructor

- Kind: function
- Signature: (cls, base, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### copy_reg._reduce_ex

- Kind: function
- Signature: (self, proto)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### copy_reg._slotnames

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### copy_reg.add_extension

- Kind: function
- Signature: (module, name, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### copy_reg.clear_extension_cache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### copy_reg.constructor

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### copy_reg.pickle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### copy_reg.pickle_complex

- Kind: function
- Signature: (c)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### copy_reg.remove_extension

- Kind: function
- Signature: (module, name, code)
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

- copy_reg._ClassType — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:57Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 1 relationships.
