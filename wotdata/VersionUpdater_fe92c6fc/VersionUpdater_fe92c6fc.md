# VersionUpdater runtime API

- Module: VersionUpdater
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:57Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### VersionUpdater

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LOG_DEBUG_DEV", 
    "VersionUpdaterBase", 
    "absolute_import", 
    "sys", 
    "xrange"
  ]
}

### VersionUpdater.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VersionUpdater.VersionUpdaterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VersionUpdaterBase__buildUpdaters", 
    "_VersionUpdaterBase__getUpdaters", 
    "_updateToLatestVersion", 
    "latestVersion"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VersionUpdater.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VersionUpdater.VersionUpdaterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/VersionUpdater.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VersionUpdater.VersionUpdaterBase._VersionUpdaterBase__getUpdaters

- Kind: method
- Signature: (self, startVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VersionUpdater.VersionUpdaterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/VersionUpdater.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VersionUpdater.VersionUpdaterBase._updateToLatestVersion

- Kind: method
- Signature: (self, versionOrGetter, checkerForCallback, logID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VersionUpdater.VersionUpdaterBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "versionOrGetter", 
      "checkerForCallback", 
      "logID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/VersionUpdater.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### VersionUpdater.VersionUpdaterBase.latestVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VersionUpdater.VersionUpdaterBase"
}

### VersionUpdater.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VersionUpdater.VersionUpdaterBase — DECLARES_METHOD → VersionUpdater.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters (Runtime class dictionary)
- VersionUpdater.VersionUpdaterBase — DECLARES_METHOD → VersionUpdater.VersionUpdaterBase._VersionUpdaterBase__getUpdaters (Runtime class dictionary)
- VersionUpdater.VersionUpdaterBase — DECLARES_METHOD → VersionUpdater.VersionUpdaterBase._updateToLatestVersion (Runtime class dictionary)
- VersionUpdater.VersionUpdaterBase — DECLARES_PROPERTY → VersionUpdater.VersionUpdaterBase.latestVersion (Runtime property descriptor)
- VersionUpdater.VersionUpdaterBase — INHERITS → __builtin__.object (Runtime class __bases__)
- VersionUpdater.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- VersionUpdater — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:57Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
