# items._xml runtime API

- Module: items._xml
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:38Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### items._xml

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 100, 
  "attribute_names": [
    "Any", 
    "Callable", 
    "Generator", 
    "IS_EDITOR", 
    "LOG_ERROR", 
    "ListRewriter", 
    "Optional", 
    "RentType", 
    "ResMgr", 
    "SEASON_TYPE_BY_NAME", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_cacheValue", 
    "_g_floatTuples", 
    "_g_floats", 
    "_g_intTuples", 
    "absolute_import", 
    "cacheFloat", 
    "cacheFloatTuples", 
    "cacheIntTuples", 
    "cacheTuple", 
    "cachedFloat", 
    "clearCaches", 
    "collections", 
    "constants", 
    "deleteAndCleanup", 
    "getChildren", 
    "getChildrenWithContext", 
    "getItemsWithContext", 
    "getSubSectionWithContext", 
    "getSubsection", 
    "intern", 
    "iteritems", 
    "keyExists", 
    "keyMatches", 
    "listChildren", 
    "matchChild", 
    "matchChildren", 
    "partial", 
    "raiseWrongSeasonCycleID", 
    "raiseWrongSeasonID", 
    "raiseWrongSection", 
    "raiseWrongXml", 
    "readBool", 
    "readFloat", 
    "readFloatOrNone", 
    "readFraction", 
    "readIcon", 
    "readIconWithDefaultParams", 
    "readInt", 
    "readIntOrNone", 
    "readMatrix", 
    "readNonEmptyString", 
    "readNonNegativeFloat", 
    "readNonNegativeInt", 
    "readPositiveFloat", 
    "readPositiveInt", 
    "readPositiveVector2", 
    "readPostProgressionPrice", 
    "readPrice", 
    "readRentDays", 
    "readRentPrice", 
    "readRentSeason", 
    "readRentSeasonCycles", 
    "readString", 
    "readStringOrEmpty", 
    "readStringOrNone", 
    "readStringWithDefaultValue", 
    "readTupleOfBools", 
    "readTupleOfFloats", 
    "readTupleOfInts", 
    "readTupleOfNonNegativeFloats", 
    "readTupleOfNonNegativeInts", 
    "readTupleOfPositiveFloats", 
    "readTupleOfPositiveInts", 
    "readTupleOfStrings", 
    "readVector2", 
    "readVector3", 
    "readVector3OrNone", 
    "removeSameSection", 
    "rewriteBool", 
    "rewriteData", 
    "rewriteFloat", 
    "rewriteInt", 
    "rewriteMatrix", 
    "rewriteString", 
    "rewriteTupleOfFloats", 
    "rewriteTupleOfInts", 
    "rewriteVector2", 
    "rewriteVector3", 
    "rewriteVector4", 
    "tupleToString", 
    "type_traits", 
    "wraps"
  ]
}

### items._xml.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### items._xml.Generator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Iterator"
  ]
}

### items._xml.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items._xml.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.ListRewriter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_ListRewriter__changed", 
    "_ListRewriter__path", 
    "_ListRewriter__section", 
    "_ListRewriter__sections", 
    "changed", 
    "flush", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items._xml.ListRewriter.changed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items._xml.ListRewriter"
}

### items._xml.ListRewriter.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items._xml.ListRewriter"
}

### items._xml.ListRewriter.next

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items._xml.ListRewriter"
}

### items._xml.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items._xml.SoftException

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

### items._xml.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items._xml._cacheValue

- Kind: function
- Signature: (f, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.cacheFloat

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "functools.partial"
}

### items._xml.cacheFloatTuples

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "functools.partial"
}

### items._xml.cacheIntTuples

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "functools.partial"
}

### items._xml.cacheTuple

- Kind: function
- Signature: (f, valueStorage, tupleStorage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.cachedFloat

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.clearCaches

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.deleteAndCleanup

- Kind: function
- Signature: (section, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.getChildren

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.getChildrenWithContext

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.getItemsWithContext

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.getSubSectionWithContext

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.getSubsection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.intern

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

### items._xml.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.keyExists

- Kind: function
- Signature: (section, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.keyMatches

- Kind: function
- Signature: (section, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.listChildren

- Kind: function
- Signature: (section, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.matchChild

- Kind: function
- Signature: (section, path, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.matchChildren

- Kind: function
- Signature: (section, path, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.partial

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

### items._xml.raiseWrongSeasonCycleID

- Kind: function
- Signature: (xmlCtx, rentPackageName, subsectionName, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.raiseWrongSeasonID

- Kind: function
- Signature: (xmlCtx, rentPackageName, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.raiseWrongSection

- Kind: function
- Signature: (xmlContext, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.raiseWrongXml

- Kind: function
- Signature: (xmlContext, subsectionName, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readBool

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readFloat

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readFloatOrNone

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readFraction

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readIcon

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readIconWithDefaultParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readInt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readIntOrNone

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readMatrix

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readNonEmptyString

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readNonNegativeFloat

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readNonNegativeInt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readPositiveFloat

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readPositiveInt

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readPositiveVector2

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readPostProgressionPrice

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readPrice

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readRentDays

- Kind: function
- Signature: (xmlCtx, rentPrices, previousRentDays, section, subsectionName, rentPackageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readRentPrice

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readRentSeason

- Kind: function
- Signature: (xmlCtx, rentPrices, previousSeasonIDs, section, subsectionName, rentPackageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readRentSeasonCycles

- Kind: function
- Signature: (xmlCtx, section, subsectionName, defaultPrice, defaultCompensation, seasonType, packageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readString

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readStringOrEmpty

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readStringOrNone

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readStringWithDefaultValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readTupleOfBools

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readTupleOfFloats

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readTupleOfInts

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readTupleOfNonNegativeFloats

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readTupleOfNonNegativeInts

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readTupleOfPositiveFloats

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readTupleOfPositiveInts

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readTupleOfStrings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readVector2

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readVector3

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.readVector3OrNone

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.removeSameSection

- Kind: function
- Signature: (sectionA, sectionB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteBool

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteFloat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteInt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteMatrix

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteTupleOfFloats

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteTupleOfInts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteVector2

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteVector3

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.rewriteVector4

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.tupleToString

- Kind: function
- Signature: (values, writeFunSuffix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items._xml.wraps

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

- items._xml.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- items._xml.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- items._xml.Generator — INHERITS → typing.Iterator (Runtime class __bases__)
- items._xml.ListRewriter — DECLARES_METHOD → items._xml.ListRewriter.flush (Runtime class dictionary)
- items._xml.ListRewriter — DECLARES_METHOD → items._xml.ListRewriter.next (Runtime class dictionary)
- items._xml.ListRewriter — DECLARES_PROPERTY → items._xml.ListRewriter.changed (Runtime property descriptor)
- items._xml.ListRewriter — INHERITS → __builtin__.object (Runtime class __bases__)
- items._xml.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- items._xml.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items._xml.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- items._xml — EXPOSES_RUNTIME_INSTANCE → functools.partial (Instance found in module global namespace)
- items._xml — IMPORTS → ResMgr (Runtime module namespace reference)
- items._xml — IMPORTS → collections (Runtime module namespace reference)
- items._xml — IMPORTS → constants (Runtime module namespace reference)
- items._xml — IMPORTS → items.type_traits (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:38Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 17 relationships.
