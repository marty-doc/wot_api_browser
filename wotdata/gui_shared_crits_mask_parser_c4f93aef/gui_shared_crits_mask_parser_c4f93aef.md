# gui.shared.crits_mask_parser runtime API

- Module: gui.shared.crits_mask_parser
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:59Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.shared.crits_mask_parser

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BitmaskHelper", 
    "CONST_CONTAINER", 
    "CRIT_MASK_SUB_TYPES", 
    "VEHICLE_DEVICE_TYPE_NAMES", 
    "VEHICLE_TANKMAN_TYPE_NAMES", 
    "absolute_import", 
    "critsParserGenerator", 
    "viewitems"
  ]
}

### gui.shared.crits_mask_parser.BitmaskHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.crits_mask_parser.BitmaskHelper.add

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.BitmaskHelper.addIfNot

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.BitmaskHelper.getSetBitIndexes

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.BitmaskHelper.getSetBitsCount

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.BitmaskHelper.hasAllBitsSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.BitmaskHelper.hasAnyBitSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.BitmaskHelper.isBitSet

- Kind: method
- Signature: (cls, number, bitIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.BitmaskHelper.iterateInt64SetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.BitmaskHelper.iterateSetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.BitmaskHelper.remove

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.BitmaskHelper.removeIfHas

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

### gui.shared.crits_mask_parser.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.crits_mask_parser.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

### gui.shared.crits_mask_parser.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

### gui.shared.crits_mask_parser.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

### gui.shared.crits_mask_parser.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

### gui.shared.crits_mask_parser.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

### gui.shared.crits_mask_parser.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

### gui.shared.crits_mask_parser.CRIT_MASK_SUB_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CRITICAL_DEVICES", 
    "DESTROYED_DEVICES", 
    "DESTROYED_TANKMENS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.crits_mask_parser.critsParserGenerator

- Kind: function
- Signature: (mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.crits_mask_parser.viewitems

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

- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.add (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.remove (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — DECLARES_METHOD → gui.shared.crits_mask_parser.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.crits_mask_parser.CONST_CONTAINER — DECLARES_METHOD → gui.shared.crits_mask_parser.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER — DECLARES_METHOD → gui.shared.crits_mask_parser.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER — DECLARES_METHOD → gui.shared.crits_mask_parser.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER — DECLARES_METHOD → gui.shared.crits_mask_parser.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER — DECLARES_METHOD → gui.shared.crits_mask_parser.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER — DECLARES_METHOD → gui.shared.crits_mask_parser.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.crits_mask_parser.CRIT_MASK_SUB_TYPES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:59Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 20 relationships.
