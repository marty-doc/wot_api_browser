# shared_utils runtime API

- Module: shared_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:54Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### shared_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "AlwaysValidObject", 
    "BigWorld", 
    "BitmaskHelper", 
    "BoundMethodWeakref", 
    "CONST_CONTAINER", 
    "IS_EDITOR", 
    "IntegralTypes", 
    "LOG_CURRENT_EXCEPTION", 
    "ScalarTypes", 
    "_INT64_SET_BITS_INDEXES_MAP", 
    "_getBitIndexesMap", 
    "_logger", 
    "absolute_import", 
    "account_helpers", 
    "adisp_async", 
    "allEqual", 
    "avatar_helpers", 
    "awaitNextFrame", 
    "basestring", 
    "collapseIntervals", 
    "decimal_round", 
    "filter", 
    "findFirst", 
    "first", 
    "forEach", 
    "getSafeFromCollection", 
    "inPercents", 
    "isDefaultDict", 
    "isEmpty", 
    "itertools", 
    "logging", 
    "long", 
    "makeTupleByDict", 
    "nextTick", 
    "notImplementedCall", 
    "partial", 
    "prettyPrint", 
    "safeCall", 
    "safeCancelCallback", 
    "safeExecute", 
    "safeForEach", 
    "safeIndexOf", 
    "skipInEditor", 
    "time", 
    "timeit", 
    "typing", 
    "updateDict", 
    "vehicle_utils", 
    "viewitems", 
    "weakref", 
    "wraps"
  ]
}

### shared_utils.AlwaysValidObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_makeName", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.AlwaysValidObject._makeName

- Kind: method
- Signature: (cls, parentName, nodeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.AlwaysValidObject"
}

### shared_utils.AlwaysValidObject.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.AlwaysValidObject"
}

### shared_utils.BitmaskHelper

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

### shared_utils.BitmaskHelper.add

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.addIfNot

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.getSetBitIndexes

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.getSetBitsCount

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.hasAllBitsSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.hasAnyBitSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.isBitSet

- Kind: method
- Signature: (cls, number, bitIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.iterateInt64SetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.iterateSetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.remove

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.removeIfHas

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BoundMethodWeakref

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.CONST_CONTAINER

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

### shared_utils.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### shared_utils.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils._getBitIndexesMap

- Kind: function
- Signature: (capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils._logger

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

### shared_utils.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.allEqual

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.awaitNextFrame

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.basestring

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

### shared_utils.collapseIntervals

- Kind: function
- Signature: (sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.filter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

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

### shared_utils.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.forEach

- Kind: function
- Signature: (function, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.getSafeFromCollection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.inPercents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.isDefaultDict

- Kind: function
- Signature: (sourceDict, defaultDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.isEmpty

- Kind: function
- Signature: (sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.notImplementedCall

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.prettyPrint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.safeCall

- Kind: function
- Signature: (function, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.safeCancelCallback

- Kind: function
- Signature: (callbackID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.safeExecute

- Kind: function
- Signature: (function)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.safeForEach

- Kind: function
- Signature: (function, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.safeIndexOf

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.skipInEditor

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.timeit

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.updateDict

- Kind: function
- Signature: (sourceDict, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### shared_utils.wraps

- Kind: function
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

- shared_utils.AlwaysValidObject — DECLARES_METHOD → shared_utils.AlwaysValidObject._makeName (Runtime class dictionary)
- shared_utils.AlwaysValidObject — DECLARES_METHOD → shared_utils.AlwaysValidObject.getName (Runtime class dictionary)
- shared_utils.AlwaysValidObject — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.add (Runtime class dictionary)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.addIfNot (Runtime class dictionary)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.isBitSet (Runtime class dictionary)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.remove (Runtime class dictionary)
- shared_utils.BitmaskHelper — DECLARES_METHOD → shared_utils.BitmaskHelper.removeIfHas (Runtime class dictionary)
- shared_utils.BitmaskHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.BoundMethodWeakref — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.CONST_CONTAINER — DECLARES_METHOD → shared_utils.CONST_CONTAINER.ALL (Runtime class dictionary)
- shared_utils.CONST_CONTAINER — DECLARES_METHOD → shared_utils.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- shared_utils.CONST_CONTAINER — DECLARES_METHOD → shared_utils.CONST_CONTAINER.getIterator (Runtime class dictionary)
- shared_utils.CONST_CONTAINER — DECLARES_METHOD → shared_utils.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- shared_utils.CONST_CONTAINER — DECLARES_METHOD → shared_utils.CONST_CONTAINER.hasKey (Runtime class dictionary)
- shared_utils.CONST_CONTAINER — DECLARES_METHOD → shared_utils.CONST_CONTAINER.hasValue (Runtime class dictionary)
- shared_utils.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.filter — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.long — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- shared_utils — IMPORTS → BigWorld (Runtime module namespace reference)
- shared_utils — IMPORTS → itertools (Runtime module namespace reference)
- shared_utils — IMPORTS → logging (Runtime module namespace reference)
- shared_utils — IMPORTS → shared_utils.account_helpers (Runtime module namespace reference)
- shared_utils — IMPORTS → shared_utils.avatar_helpers (Runtime module namespace reference)
- shared_utils — IMPORTS → shared_utils.vehicle_utils (Runtime module namespace reference)
- shared_utils — IMPORTS → time (Runtime module namespace reference)
- shared_utils — IMPORTS → typing (Runtime module namespace reference)
- shared_utils — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:54Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 37 relationships.
