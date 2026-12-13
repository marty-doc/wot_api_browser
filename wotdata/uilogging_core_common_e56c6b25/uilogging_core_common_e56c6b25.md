# uilogging.core.common runtime API

- Module: uilogging.core.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:07Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### uilogging.core.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Enum", 
    "absolute_import", 
    "convertEnum", 
    "getClientBuildVersion", 
    "getClientVersion", 
    "grouper", 
    "typing", 
    "zip_longest"
  ]
}

### uilogging.core.common.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.common.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.common.Enum"
}

### uilogging.core.common.convertEnum

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.core.common.getClientBuildVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.core.common.getClientVersion

- Kind: function
- Signature: (force=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.core.common.grouper

- Kind: function
- Signature: (iterable, batch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.core.common.zip_longest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.


Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.core.common.Enum — DECLARES_METHOD → uilogging.core.common.Enum._convert (Runtime class dictionary)
- uilogging.core.common.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.common.zip_longest — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:07Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 4 relationships.
