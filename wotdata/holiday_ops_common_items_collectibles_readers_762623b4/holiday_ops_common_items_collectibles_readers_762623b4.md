# holiday_ops_common.items.collectibles_readers runtime API

- Module: holiday_ops_common.items.collectibles_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:32Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### holiday_ops_common.items.collectibles_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "HOSoftException", 
    "ToyDropSources", 
    "YEARS_INFO", 
    "_readCollection", 
    "_readCollections", 
    "_readToy", 
    "_readToys", 
    "absolute_import", 
    "intern"
  ]
}

### holiday_ops_common.items.collectibles_readers.HOSoftException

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

### holiday_ops_common.items.collectibles_readers.ToyDropSources

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADVENT_CALENDAR", 
    "ALL", 
    "BIG_BOXES", 
    "CUSTOMIZATION_OBJECTS", 
    "GUEST", 
    "SACK_OWNER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO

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

### holiday_ops_common.items.collectibles_readers.YEARS_INFO._checkCorrectYearNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO._initToyCollectionOffsets

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.allYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.archiveYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.convertYearToNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.getCollectionKeyForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionBytesForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionMaxToyID

- Kind: method
- Signature: (cls, year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionOffsetForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers._readCollection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.collectibles_readers._readCollections

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.collectibles_readers._readToy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.collectibles_readers._readToys

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.items.collectibles_readers.intern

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops_common.items.collectibles_readers.HOSoftException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- holiday_ops_common.items.collectibles_readers.ToyDropSources — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles_readers.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles_readers.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles_readers.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles_readers.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles_readers.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles_readers.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles_readers — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:32Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 13 relationships.
