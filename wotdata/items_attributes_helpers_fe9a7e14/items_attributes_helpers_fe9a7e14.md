# items.attributes_helpers runtime API

- Module: items.attributes_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:40Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### items.attributes_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ALLOWED_ATTRS", 
    "ALLOWED_ATTR_PREFIXES", 
    "ALLOWED_DYNAMIC_ATTRS", 
    "ALLOWED_STATIC_ATTRS", 
    "AUTOSHOOT_ATTR_PREFIX", 
    "AUTOSHOOT_DYNAMIC_ATTRS", 
    "AggregatedCollectorHelper", 
    "DESCR_MODIFY_ATTR_PREFIX", 
    "DYNAMIC_ATTR_PREFIX", 
    "DescrModifyAttrsCheker", 
    "Dict", 
    "Iterable", 
    "List", 
    "MODIFIER_FILTER_TYPE", 
    "MODIFIER_TYPE", 
    "STATIC_ATTR_PREFIX", 
    "SingleCollectorHelper", 
    "TYPE_CHECKING", 
    "Tuple", 
    "_parseAttrName", 
    "_xml", 
    "absolute_import", 
    "intern", 
    "isclose", 
    "iteritems", 
    "onCollectAttributes", 
    "readModifiers"
  ]
}

### items.attributes_helpers.AUTOSHOOT_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.attributes_helpers.AggregatedCollectorHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_APPLIERS", 
    "_EMPTY_CHECKER", 
    "_MERGERS", 
    "collect", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.attributes_helpers.AggregatedCollectorHelper.collect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.attributes_helpers.AggregatedCollectorHelper"
}

### items.attributes_helpers.AggregatedCollectorHelper.isEmpty

- Kind: method
- Signature: (opType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.attributes_helpers.AggregatedCollectorHelper"
}

### items.attributes_helpers.DESCR_MODIFY_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.attributes_helpers.DYNAMIC_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.attributes_helpers.DescrModifyAttrsCheker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.attributes_helpers.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### items.attributes_helpers.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### items.attributes_helpers.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### items.attributes_helpers.MODIFIER_FILTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMMON", 
    "DEFAULT", 
    "SIEGE"
  ], 
  "bases": []
}

### items.attributes_helpers.MODIFIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ADD", 
    "MUL", 
    "SET"
  ], 
  "bases": []
}

### items.attributes_helpers.STATIC_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.attributes_helpers.SingleCollectorHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_APPLIERS", 
    "_EMPTY_CHECKER", 
    "collect", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.attributes_helpers.SingleCollectorHelper.collect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.attributes_helpers.SingleCollectorHelper"
}

### items.attributes_helpers.SingleCollectorHelper.isEmpty

- Kind: method
- Signature: (opType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.attributes_helpers.SingleCollectorHelper"
}

### items.attributes_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.attributes_helpers.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.attributes_helpers._parseAttrName

- Kind: function
- Signature: (complexName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.attributes_helpers.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true
}

### items.attributes_helpers.isclose

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.attributes_helpers.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.attributes_helpers.onCollectAttributes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.attributes_helpers.readModifiers

- Kind: function
- Signature: (xmlCtx, section)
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

- items.attributes_helpers.AggregatedCollectorHelper — DECLARES_METHOD → items.attributes_helpers.AggregatedCollectorHelper.collect (Runtime class dictionary)
- items.attributes_helpers.AggregatedCollectorHelper — DECLARES_METHOD → items.attributes_helpers.AggregatedCollectorHelper.isEmpty (Runtime class dictionary)
- items.attributes_helpers.AggregatedCollectorHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- items.attributes_helpers.DescrModifyAttrsCheker — INHERITS → __builtin__.object (Runtime class __bases__)
- items.attributes_helpers.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.attributes_helpers.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.attributes_helpers.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- items.attributes_helpers.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- items.attributes_helpers.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.attributes_helpers.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.attributes_helpers.SingleCollectorHelper — DECLARES_METHOD → items.attributes_helpers.SingleCollectorHelper.collect (Runtime class dictionary)
- items.attributes_helpers.SingleCollectorHelper — DECLARES_METHOD → items.attributes_helpers.SingleCollectorHelper.isEmpty (Runtime class dictionary)
- items.attributes_helpers.SingleCollectorHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- items.attributes_helpers.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.attributes_helpers — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:40Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 15 relationships.
