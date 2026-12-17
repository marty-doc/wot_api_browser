# dossiers2.common.DossierDescr runtime API

- Module: dossiers2.common.DossierDescr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:12Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### dossiers2.common.DossierDescr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Dict", 
    "DossierDescr", 
    "Iterable", 
    "PLATFORM_ACHIEVEMENTS", 
    "TYPE_BLOCK_BUILDER", 
    "absolute_import", 
    "array", 
    "struct", 
    "viewitems"
  ]
}

### dossiers2.common.DossierDescr.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### dossiers2.common.DossierDescr.DossierDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "addLogRecord", 
    "addPopUp", 
    "checkPlatformAchievements", 
    "expand", 
    "getChanges", 
    "isBlockInLayout", 
    "isEmpty", 
    "makeCompDescr", 
    "popLogRecords", 
    "popPopUps", 
    "removeBlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierDescr.DossierDescr.addLogRecord

- Kind: method
- Signature: (self, block, record, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "block", 
      "record", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.DossierDescr.addPopUp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "block", 
      "record", 
      "value", 
      "addLogRecord"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.DossierDescr.checkPlatformAchievements

- Kind: method
- Signature: (self, disabledAchievements, oldDossierDescr, revertAchievements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "disabledAchievements", 
      "oldDossierDescr", 
      "revertAchievements"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.DossierDescr.expand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.DossierDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.DossierDescr.isBlockInLayout

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.DossierDescr.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.DossierDescr.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.DossierDescr.popLogRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.DossierDescr.popPopUps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.DossierDescr.removeBlock

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierDescr.DossierDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/common/DossierDescr.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierDescr.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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

### dossiers2.common.DossierDescr.array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

array(typecode [, initializer]) -> array

Return a new array whose items are restricted by typecode, and
initialized from the optional initializer value, which must be a list,
string or iterable over elements of the appropriate type.

Arrays represent basic values and behave very much like lists, except
the type of objects stored in them is constrained.

Methods:

append() -- append a new item to the end of the array
buffer_info() -- return information giving the current memory info
byteswap() -- byteswap all the items of the array
count() -- return number of occurrences of an object
extend() -- extend array by appending multiple elements from an iterable
fromfile() -- read items from a file object
fromlist() -- append items from the list
fromstring() -- append items from the string
index() -- return index of first occurrence of an object
insert() -- insert a new item into the array at a provided position
pop() -- remove and return item (default last)
read() -- DEPRECATED, use fromfile()
remove() -- remove first occurrence of an object
reverse() -- reverse the order of the items in the array
tofile() -- write all items to a file object
tolist() -- return the array converted to an ordinary list
tostring() -- return the array converted to a string
write() -- DEPRECATED, use tofile()

Attributes:

typecode -- the typecode character used to create the array
itemsize -- the length in bytes of one array item


Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "append", 
    "buffer_info", 
    "byteswap", 
    "count", 
    "extend", 
    "fromfile", 
    "fromlist", 
    "fromstring", 
    "fromunicode", 
    "index", 
    "insert", 
    "itemsize", 
    "pop", 
    "read", 
    "remove", 
    "reverse", 
    "tofile", 
    "tolist", 
    "tostring", 
    "tounicode", 
    "typecode", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierDescr.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dossiers2.common.DossierDescr.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- dossiers2.common.DossierDescr.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.addLogRecord (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.addPopUp (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.checkPlatformAchievements (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.isBlockInLayout (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.isEmpty (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.makeCompDescr (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.popLogRecords (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.popPopUps (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierDescr.DossierDescr.removeBlock (Runtime class dictionary)
- dossiers2.common.DossierDescr.DossierDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierDescr.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- dossiers2.common.DossierDescr.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- dossiers2.common.DossierDescr.array — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierDescr — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:12Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 18 relationships.
