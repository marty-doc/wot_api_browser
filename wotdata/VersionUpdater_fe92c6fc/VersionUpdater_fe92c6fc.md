# VersionUpdater runtime API

- Module: VersionUpdater
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:53Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### VersionUpdater

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "callable": true
}

### VersionUpdater.VersionUpdaterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "VersionUpdater.VersionUpdaterBase"
}

### VersionUpdater.VersionUpdaterBase._VersionUpdaterBase__getUpdaters

- Kind: method
- Signature: (self, startVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VersionUpdater.VersionUpdaterBase"
}

### VersionUpdater.VersionUpdaterBase._updateToLatestVersion

- Kind: method
- Signature: (self, versionOrGetter, checkerForCallback, logID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VersionUpdater.VersionUpdaterBase"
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
  "attribute_count": 9, 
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

- 2026-12-13T12:37:53Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
