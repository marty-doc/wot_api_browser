# items.perks runtime API

- Module: items.perks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:25Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### items.perks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Cache", 
    "ITEM_DEFS_PATH", 
    "PerksCashe", 
    "_PERK_XML_PATH", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "readPerksCacheFromXML"
  ]
}

### items.perks.Cache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Cache__perks", 
    "initPerks", 
    "perks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.perks.Cache.initPerks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.perks.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/perks.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.perks.Cache.perks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.perks.Cache"
}

### items.perks.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.perks.PerksCashe

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validatePerk"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### items.perks.PerksCashe.validatePerk

- Kind: method
- Signature: (self, perkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.perks.PerksCashe", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "perkID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/perks_components.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.perks._PERK_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.perks.init

- Kind: function
- Signature: (preloadEverything)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "preloadEverything"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/perks.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.perks.readPerksCacheFromXML

- Kind: function
- Signature: (cache, folder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cache", 
      "folder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/perks_readers.py", 
    "first_line": 57, 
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

- items.perks.Cache — DECLARES_METHOD → items.perks.Cache.initPerks (Runtime class dictionary)
- items.perks.Cache — DECLARES_PROPERTY → items.perks.Cache.perks (Runtime property descriptor)
- items.perks.Cache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.perks.PerksCashe — DECLARES_METHOD → items.perks.PerksCashe.validatePerk (Runtime class dictionary)
- items.perks.PerksCashe — INHERITS → __builtin__.dict (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:25Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 5 relationships.
