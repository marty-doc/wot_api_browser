# gui.doc_loaders.prebattle_tips_loader runtime API

- Module: gui.doc_loaders.prebattle_tips_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:52Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.doc_loaders.prebattle_tips_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT_GROUP", 
    "DEFAULT_STATUS", 
    "MECHANIC_KEY_BY_NAME", 
    "_OPTIONAL_FILTER_FLAGS", 
    "_PREBATTLE_TIPS_XML_PATH", 
    "_PRECEDING_DEFAULT_SHOW_TIMES", 
    "_preBattleTipsConfig", 
    "_readMechanicsData", 
    "_readPossibleValues", 
    "_readPreBattleTips", 
    "_readPrecedingData", 
    "absolute_import", 
    "getPreBattleTipsConfig", 
    "resource_helper"
  ]
}

### gui.doc_loaders.prebattle_tips_loader.DEFAULT_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.prebattle_tips_loader.DEFAULT_STATUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.prebattle_tips_loader._PREBATTLE_TIPS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.doc_loaders.prebattle_tips_loader._PRECEDING_DEFAULT_SHOW_TIMES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.doc_loaders.prebattle_tips_loader._readMechanicsData

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.prebattle_tips_loader._readPossibleValues

- Kind: function
- Signature: (filterSection, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.prebattle_tips_loader._readPreBattleTips

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.prebattle_tips_loader._readPrecedingData

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.prebattle_tips_loader.getPreBattleTipsConfig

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

- gui.doc_loaders.prebattle_tips_loader — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:18Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 1 relationships.
