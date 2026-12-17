# skeletons.gui.storage_novelty runtime API

- Module: skeletons.gui.storage_novelty
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:33Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### skeletons.gui.storage_novelty

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "INovelty", 
    "IStorageNovelty", 
    "absolute_import"
  ]
}

### skeletons.gui.storage_novelty.INovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init", 
    "noveltyCount", 
    "onUpdated", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.storage_novelty.INovelty.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.storage_novelty.INovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/__init__.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.storage_novelty.INovelty.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.storage_novelty.INovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.storage_novelty.INovelty.noveltyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.storage_novelty.INovelty"
}

### skeletons.gui.storage_novelty.INovelty.setAsSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.storage_novelty.INovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/__init__.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.storage_novelty.INovelty.showNovelty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.storage_novelty.INovelty"
}

### skeletons.gui.storage_novelty.IStorageNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.storage_novelty.INovelty — DECLARES_METHOD → skeletons.gui.storage_novelty.INovelty.fini (Runtime class dictionary)
- skeletons.gui.storage_novelty.INovelty — DECLARES_METHOD → skeletons.gui.storage_novelty.INovelty.init (Runtime class dictionary)
- skeletons.gui.storage_novelty.INovelty — DECLARES_METHOD → skeletons.gui.storage_novelty.INovelty.setAsSeen (Runtime class dictionary)
- skeletons.gui.storage_novelty.INovelty — DECLARES_PROPERTY → skeletons.gui.storage_novelty.INovelty.noveltyCount (Runtime property descriptor)
- skeletons.gui.storage_novelty.INovelty — DECLARES_PROPERTY → skeletons.gui.storage_novelty.INovelty.showNovelty (Runtime property descriptor)
- skeletons.gui.storage_novelty.INovelty — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.storage_novelty.IStorageNovelty — INHERITS → skeletons.gui.INovelty (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:33Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
