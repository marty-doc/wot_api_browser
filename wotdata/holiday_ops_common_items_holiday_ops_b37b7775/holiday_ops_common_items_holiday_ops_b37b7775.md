# holiday_ops_common.items.holiday_ops runtime API

- Module: holiday_ops_common.items.holiday_ops
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:32Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### holiday_ops_common.items.holiday_ops

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "COLLECTION_SLOTS_XML_PATH", 
    "Dict", 
    "HOSoftException", 
    "IS_BASEAPP", 
    "LEVEL_REWARD_ID_TEMPLATE", 
    "LOG_CURRENT_EXCEPTION", 
    "List", 
    "MAX_ATMOSPHERE_LVL", 
    "MIN_ATMOSPHERE_LVL", 
    "Optional", 
    "SACK_OWNER_TOY_TYPES", 
    "TOY_OBJECTS_IDS_BY_NAME", 
    "TOY_TYPES_BY_OBJECT", 
    "TOY_TYPE_IDS_BY_NAME", 
    "TOY_USUAL_TYPES", 
    "TYPE_CHECKING", 
    "VARIADIC_DISCOUNTS_XML_PATH", 
    "YEARS_INFO", 
    "_buildToyGroups", 
    "_calculateExpectedCount", 
    "_findMissingToys", 
    "absolute_import", 
    "buildVariadicDiscountsCache", 
    "collectibles", 
    "dictlike", 
    "g_cache", 
    "getObjectByToyType", 
    "getToyGroupID", 
    "getToyMask", 
    "getToyObjectID", 
    "init", 
    "readSlots", 
    "singleton", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops_common.items.holiday_ops.COLLECTION_SLOTS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.items.holiday_ops.Dict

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

### holiday_ops_common.items.holiday_ops.HOSoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### holiday_ops_common.items.holiday_ops.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops_common.items.holiday_ops.LEVEL_REWARD_ID_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.items.holiday_ops.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.List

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

### holiday_ops_common.items.holiday_ops.MAX_ATMOSPHERE_LVL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.items.holiday_ops.MIN_ATMOSPHERE_LVL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.items.holiday_ops.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops_common.items.holiday_ops.VARIADIC_DISCOUNTS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO._checkCorrectYearNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO._initToyCollectionOffsets

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.allYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.archiveYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.convertYearToNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.getCollectionKeyForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionBytesForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionMaxToyID

- Kind: method
- Signature: (cls, year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionOffsetForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops._buildToyGroups

- Kind: function
- Signature: (toysDescriptors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops._calculateExpectedCount

- Kind: function
- Signature: (toysInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops._findMissingToys

- Kind: function
- Signature: (toysInfos, obtainedGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.buildVariadicDiscountsCache

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.dictlike

- Kind: function
- Signature: (f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.g_cache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_g_cache__cfg", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "holiday_ops_common.items.holiday_ops.g_cache"
}

### holiday_ops_common.items.holiday_ops.getObjectByToyType

- Kind: function
- Signature: (toyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.getToyGroupID

- Kind: function
- Signature: (typeID=, toyDescr=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.getToyMask

- Kind: function
- Signature: (toyID, year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.getToyObjectID

- Kind: function
- Signature: (toyID=, toyDescr=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.init

- Kind: function
- Signature: (nofail=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.readSlots

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.singleton

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.viewvalues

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

- holiday_ops_common.items.holiday_ops.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops.HOSoftException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops.List — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.holiday_ops.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.holiday_ops.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.holiday_ops.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.holiday_ops.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.holiday_ops.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.holiday_ops.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops — EXPOSES_RUNTIME_INSTANCE → holiday_ops_common.items.holiday_ops.g_cache (Instance found in module global namespace)
- holiday_ops_common.items.holiday_ops — IMPORTS → holiday_ops_common.items.collectibles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:32Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 17 relationships.
