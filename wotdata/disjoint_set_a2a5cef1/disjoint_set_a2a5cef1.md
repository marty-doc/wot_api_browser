# disjoint_set runtime API

- Module: disjoint_set
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:59Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### disjoint_set

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DisjointSet", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing", 
    "viewvalues"
  ]
}

### disjoint_set.DisjointSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "add", 
    "clear", 
    "fromIterables", 
    "getRoot", 
    "getSubset", 
    "inSameSubset", 
    "nsubsets", 
    "subsets", 
    "union"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### disjoint_set.DisjointSet.add

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.fromIterables

- Kind: method
- Signature: (cls, iterables)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.getRoot

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.getSubset

- Kind: method
- Signature: (self, element)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.inSameSubset

- Kind: method
- Signature: (self, elementA, elementB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.nsubsets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.subsets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.union

- Kind: method
- Signature: (self, elementA, elementB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### disjoint_set.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.add (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.clear (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.fromIterables (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.getRoot (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.getSubset (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.inSameSubset (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_METHOD → disjoint_set.DisjointSet.union (Runtime class dictionary)
- disjoint_set.DisjointSet — DECLARES_PROPERTY → disjoint_set.DisjointSet.nsubsets (Runtime property descriptor)
- disjoint_set.DisjointSet — DECLARES_PROPERTY → disjoint_set.DisjointSet.subsets (Runtime property descriptor)
- disjoint_set.DisjointSet — INHERITS → __builtin__.object (Runtime class __bases__)
- disjoint_set — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- disjoint_set — IMPORTS → logging (Runtime module namespace reference)
- disjoint_set — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:12Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
