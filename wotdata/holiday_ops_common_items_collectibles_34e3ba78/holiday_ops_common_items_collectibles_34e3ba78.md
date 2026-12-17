# holiday_ops_common.items.collectibles runtime API

- Module: holiday_ops_common.items.collectibles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:11Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### holiday_ops_common.items.collectibles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CollectionDescriptor", 
    "EmptyCollection", 
    "IS_CLIENT", 
    "IS_WEB", 
    "LOG_CURRENT_EXCEPTION", 
    "ResMgr", 
    "ToyDescriptor", 
    "YEARS", 
    "YEARS_INFO", 
    "_CONFIG_FILE", 
    "_readCollections", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "singleton", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops_common.items.collectibles.CollectionDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_CollectionDescriptor__cfg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.items.collectibles.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops_common.items.collectibles.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops_common.items.collectibles.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.items.collectibles.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filepath", 
      "recursive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.ToyDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ToyDescriptor__cfg", 
    "hasPrefab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.items.collectibles.ToyDescriptor.hasPrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.ToyDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/items/collectibles.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCHIVE", 
    "YEAR27", 
    "getFullYearNumFromYearStr", 
    "getYearNumFromYearStr", 
    "getYearStrFromYearNum"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.items.collectibles.YEARS.getFullYearNumFromYearStr

- Kind: method
- Signature: (yearStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "yearStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS.getYearNumFromYearStr

- Kind: method
- Signature: (yearStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "yearStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS.getYearStrFromYearNum

- Kind: method
- Signature: (yearNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "yearNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS_INFO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### holiday_ops_common.items.collectibles.YEARS_INFO._checkCorrectYearNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS_INFO._initToyCollectionOffsets

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS_INFO.allYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS_INFO.archiveYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS_INFO.convertYearToNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS_INFO.getCollectionKeyForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionBytesForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionMaxToyID

- Kind: method
- Signature: (cls, year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionOffsetForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles._CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.items.collectibles._readCollections

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/items/collectibles_readers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.g_cache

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
  "class": "holiday_ops_common.items.collectibles.g_cache"
}

### holiday_ops_common.items.collectibles.init

- Kind: function
- Signature: (verbose=False, nofail=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "verbose", 
      "nofail"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/items/collectibles.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.singleton

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.items.collectibles.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops_common.items.collectibles.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops_common.items.collectibles.CollectionDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles.ResMgr — DECLARES_METHOD → holiday_ops_common.items.collectibles.ResMgr.openSection (Runtime class dictionary)
- holiday_ops_common.items.collectibles.ResMgr — DECLARES_METHOD → holiday_ops_common.items.collectibles.ResMgr.purge (Runtime class dictionary)
- holiday_ops_common.items.collectibles.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles.ToyDescriptor — DECLARES_METHOD → holiday_ops_common.items.collectibles.ToyDescriptor.hasPrefab (Runtime class dictionary)
- holiday_ops_common.items.collectibles.ToyDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles.YEARS — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS.getFullYearNumFromYearStr (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS.getYearNumFromYearStr (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS — DECLARES_METHOD → holiday_ops_common.items.collectibles.YEARS.getYearStrFromYearNum (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles — EXPOSES_RUNTIME_INSTANCE → holiday_ops_common.items.collectibles.g_cache (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:11Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 21 relationships.
