# BWUtil runtime API

- Module: BWUtil
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:07Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### BWUtil

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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
  "attribute_count": 1, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/bwdebug.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BWUtil._AttrAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "BWUtil._AttrAccessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil._AttrAccessor._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._AttrAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil._BuiltinsAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "BWUtil._BuiltinsAccessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil._BuiltinsAccessor._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._BuiltinsAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil._BuiltinsAccessor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._BuiltinsAccessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "BWUtil._BuiltinsAccessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil._BuiltinsAccessor.set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._BuiltinsAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil._BwFile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 2, 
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
  "owner_class": "BWUtil._ItemAccessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil._ItemAccessor._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWUtil._ItemAccessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 0, 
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
  "attribute_count": 42, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "function", 
      "name"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### BWUtil.bwResReplaceOpen

- Kind: function
- Signature: (name, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### BWUtil.extendPath

- Kind: function
- Signature: (path, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "path", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil.finaliseShortNameFromReleaseInfo

- Kind: function
- Signature: (longDistroName, versionStr, releaseName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "longDistroName", 
      "versionStr", 
      "releaseName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil.findPlatformName

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil.getNoarchSuffix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil.getPlatformArchitecutre

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil.getPlatformSuffix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil.if_only_component

- Kind: function
- Signature: (*components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BWUtil.if_only_not_component

- Kind: function
- Signature: (*components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BWUtil.longDistroNameToShort

- Kind: function
- Signature: (longDistroName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "longDistroName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil.monkeyPatchFutureOpen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil.monkeyPatchOpen

- Kind: function
- Signature: (full_replace=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "full_replace"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BWUtil.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWUtil.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T11:51:07Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 28 relationships.
