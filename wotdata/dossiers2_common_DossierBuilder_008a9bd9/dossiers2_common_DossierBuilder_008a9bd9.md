# dossiers2.common.DossierBuilder runtime API

- Module: dossiers2.common.DossierBuilder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:12Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### dossiers2.common.DossierBuilder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 3, 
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
  "attribute_count": 1, 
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
  "owner_class": "dossiers2.common.DossierBuilder.DossierBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBuilder.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierBuilder.DossierDescr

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

### dossiers2.common.DossierBuilder.DossierDescr.addLogRecord

- Kind: method
- Signature: (self, block, record, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierDescr.addPopUp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierDescr.checkPlatformAchievements

- Kind: method
- Signature: (self, disabledAchievements, oldDossierDescr, revertAchievements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierDescr.expand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierDescr.getChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierDescr.isBlockInLayout

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierDescr.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierDescr.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierDescr.popLogRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierDescr.popPopUps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierDescr.removeBlock

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr", 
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

### dossiers2.common.DossierBuilder.DossierVersionUpdaterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "dossiers2.common.DossierBuilder.DossierVersionUpdaterBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentVersion", 
      "compDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/updaters.py", 
    "first_line": 7583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.common.DossierBuilder.Tuple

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

- 2026-12-17T12:00:12Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 20 relationships.
