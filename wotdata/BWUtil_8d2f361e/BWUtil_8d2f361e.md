# BWUtil runtime API

- Module: BWUtil
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:08Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### BWUtil

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "ALLOWED_DISTROS", 
    "AsyncReturn", 
    "BigWorld", 
    "ENTERPRISE_LINUX_DISTROS", 
    "ResMgr", 
    "SHORT_NAME_ENTERPRISE_LINUX", 
    "TRACE_MSG", 
    "_AttrAccessor", 
    "_BuiltinsAccessor", 
    "_BwFile", 
    "_ItemAccessor", 
    "_PY2", 
    "_basestring", 
    "_open_accessor", 
    "_unicode", 
    "absolute_import", 
    "builtins", 
    "bwResRelativeIOOpen", 
    "bwResRelativeOpen", 
    "bwResRelativePatch", 
    "bwResReplaceOpen", 
    "extendPath", 
    "finaliseShortNameFromReleaseInfo", 
    "findPlatformName", 
    "getNoarchSuffix", 
    "getPlatformArchitecutre", 
    "getPlatformSuffix", 
    "if_only_component", 
    "if_only_not_component", 
    "io", 
    "longDistroNameToShort", 
    "monkeyPatchFutureOpen", 
    "monkeyPatchOpen", 
    "os", 
    "partial", 
    "platform", 
    "revertPatchedOpen", 
    "sys"
  ]
}

### BWUtil.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### BWUtil.SHORT_NAME_ENTERPRISE_LINUX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### BWUtil.TRACE_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil._AttrAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_get", 
    "_set"
  ], 
  "bases": [
    "BWUtil._BuiltinsAccessor"
  ]
}

### BWUtil._AttrAccessor._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._AttrAccessor"
}

### BWUtil._AttrAccessor._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._AttrAccessor"
}

### BWUtil._BuiltinsAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_get", 
    "_set", 
    "get", 
    "original", 
    "revert", 
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BWUtil._BuiltinsAccessor._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._BuiltinsAccessor"
}

### BWUtil._BuiltinsAccessor._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._BuiltinsAccessor"
}

### BWUtil._BuiltinsAccessor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._BuiltinsAccessor"
}

### BWUtil._BuiltinsAccessor.original

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BWUtil._BuiltinsAccessor"
}

### BWUtil._BuiltinsAccessor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._BuiltinsAccessor"
}

### BWUtil._BuiltinsAccessor.set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._BuiltinsAccessor"
}

### BWUtil._BwFile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### BWUtil._ItemAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_get", 
    "_set"
  ], 
  "bases": [
    "BWUtil._BuiltinsAccessor"
  ]
}

### BWUtil._ItemAccessor._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._ItemAccessor"
}

### BWUtil._ItemAccessor._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._ItemAccessor"
}

### BWUtil._PY2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### BWUtil._basestring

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

### BWUtil._open_accessor

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_field_name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_original", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "BWUtil._AttrAccessor"
}

### BWUtil._unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### BWUtil.bwResRelativeIOOpen

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "functools.partial"
}

### BWUtil.bwResRelativeOpen

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "functools.partial"
}

### BWUtil.bwResRelativePatch

- Kind: function
- Signature: (function, name, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.bwResReplaceOpen

- Kind: function
- Signature: (name, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.extendPath

- Kind: function
- Signature: (path, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.finaliseShortNameFromReleaseInfo

- Kind: function
- Signature: (longDistroName, versionStr, releaseName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.findPlatformName

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.getNoarchSuffix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.getPlatformArchitecutre

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.getPlatformSuffix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.if_only_component

- Kind: function
- Signature: (*components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.if_only_not_component

- Kind: function
- Signature: (*components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.longDistroNameToShort

- Kind: function
- Signature: (longDistroName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.monkeyPatchFutureOpen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.monkeyPatchOpen

- Kind: function
- Signature: (full_replace=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWUtil.partial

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

### BWUtil.revertPatchedOpen

- Kind: function
- Signature: ()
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

- BWUtil.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- BWUtil._AttrAccessor — DECLARES_METHOD → BWUtil._AttrAccessor._get (Runtime class dictionary)
- BWUtil._AttrAccessor — DECLARES_METHOD → BWUtil._AttrAccessor._set (Runtime class dictionary)
- BWUtil._AttrAccessor — INHERITS → BWUtil._BuiltinsAccessor (Runtime class __bases__)
- BWUtil._BuiltinsAccessor — DECLARES_METHOD → BWUtil._BuiltinsAccessor._get (Runtime class dictionary)
- BWUtil._BuiltinsAccessor — DECLARES_METHOD → BWUtil._BuiltinsAccessor._set (Runtime class dictionary)
- BWUtil._BuiltinsAccessor — DECLARES_METHOD → BWUtil._BuiltinsAccessor.get (Runtime class dictionary)
- BWUtil._BuiltinsAccessor — DECLARES_METHOD → BWUtil._BuiltinsAccessor.revert (Runtime class dictionary)
- BWUtil._BuiltinsAccessor — DECLARES_METHOD → BWUtil._BuiltinsAccessor.set (Runtime class dictionary)
- BWUtil._BuiltinsAccessor — DECLARES_PROPERTY → BWUtil._BuiltinsAccessor.original (Runtime property descriptor)
- BWUtil._BuiltinsAccessor — INHERITS → __builtin__.object (Runtime class __bases__)
- BWUtil._BwFile — INHERITS → __builtin__.object (Runtime class __bases__)
- BWUtil._ItemAccessor — DECLARES_METHOD → BWUtil._ItemAccessor._get (Runtime class dictionary)
- BWUtil._ItemAccessor — DECLARES_METHOD → BWUtil._ItemAccessor._set (Runtime class dictionary)
- BWUtil._ItemAccessor — INHERITS → BWUtil._BuiltinsAccessor (Runtime class __bases__)
- BWUtil._basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- BWUtil._unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- BWUtil.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- BWUtil — EXPOSES_RUNTIME_INSTANCE → BWUtil._AttrAccessor (Instance found in module global namespace)
- BWUtil — EXPOSES_RUNTIME_INSTANCE → functools.partial (Instance found in module global namespace)
- BWUtil — IMPORTS → BigWorld (Runtime module namespace reference)
- BWUtil — IMPORTS → ResMgr (Runtime module namespace reference)
- BWUtil — IMPORTS → __builtin__ (Runtime module namespace reference)
- BWUtil — IMPORTS → io (Runtime module namespace reference)
- BWUtil — IMPORTS → os (Runtime module namespace reference)
- BWUtil — IMPORTS → platform (Runtime module namespace reference)
- BWUtil — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:20Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 28 relationships.
