# dossiers2.common.DossierBuilder runtime API

- Module: dossiers2.common.DossierBuilder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:14Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### dossiers2.common.DossierBuilder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Callable", 
    "DossierBuilder", 
    "DossierDescr", 
    "DossierVersionUpdaterBase", 
    "TYPE_BLOCK_BUILDER", 
    "Tuple", 
    "absolute_import", 
    "struct"
  ]
}

### dossiers2.common.DossierBuilder.Callable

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

### dossiers2.common.DossierBuilder.DossierBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBuilder.DossierBuilder.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierBuilder"
}

### dossiers2.common.DossierBuilder.DossierDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### dossiers2.common.DossierBuilder.DossierDescr.addLogRecord

- Kind: method
- Signature: (self, block, record, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.addPopUp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.checkPlatformAchievements

- Kind: method
- Signature: (self, disabledAchievements, oldDossierDescr, revertAchievements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.expand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.isBlockInLayout

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.popLogRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.popPopUps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.removeBlock

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierVersionUpdaterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "updateVersion"
  ], 
  "bases": [
    "VersionUpdater.VersionUpdaterBase"
  ]
}

### dossiers2.common.DossierBuilder.DossierVersionUpdaterBase.updateVersion

- Kind: method
- Signature: (self, currentVersion, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierVersionUpdaterBase"
}

### dossiers2.common.DossierBuilder.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dossiers2.common.DossierBuilder.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBuilder.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- dossiers2.common.DossierBuilder.DossierBuilder — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.addLogRecord (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.addPopUp (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.checkPlatformAchievements (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.isBlockInLayout (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.isEmpty (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.makeCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.popLogRecords (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.popPopUps (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierDescr.removeBlock (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBuilder.DossierVersionUpdaterBase — DECLARES_METHOD → dossiers2.common.DossierBuilder.DossierVersionUpdaterBase.updateVersion (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierVersionUpdaterBase — INHERITS → VersionUpdater.VersionUpdaterBase (Runtime class __bases__)
- dossiers2.common.DossierBuilder.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- dossiers2.common.DossierBuilder — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:14Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 20 relationships.
