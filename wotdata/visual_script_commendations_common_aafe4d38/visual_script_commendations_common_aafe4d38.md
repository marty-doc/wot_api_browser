# visual_script.commendations_common runtime API

- Module: visual_script.commendations_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:54Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### visual_script.commendations_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LIVE_TAG_TYPES", 
    "LiveTagTypes", 
    "VScriptEnum", 
    "absolute_import", 
    "typing"
  ]
}

### visual_script.commendations_common.LIVE_TAG_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "NAMES", 
    "TOP_ASSIST", 
    "TOP_BLOCK", 
    "TOP_DAMAGE"
  ], 
  "bases": []
}

### visual_script.commendations_common.LiveTagTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script.commendations_common.LiveTagTypes.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.commendations_common.LiveTagTypes"
}

### visual_script.commendations_common.LiveTagTypes.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.commendations_common.LiveTagTypes"
}

### visual_script.commendations_common.VScriptEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.commendations_common.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.commendations_common.VScriptEnum"
}

### visual_script.commendations_common.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.commendations_common.VScriptEnum"
}

### visual_script.commendations_common.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.commendations_common.VScriptEnum"
}

### visual_script.commendations_common.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.commendations_common.VScriptEnum"
}

### visual_script.commendations_common.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.commendations_common.VScriptEnum"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.commendations_common.LiveTagTypes — DECLARES_METHOD → visual_script.commendations_common.LiveTagTypes.vs_enum (Runtime class dictionary)
- visual_script.commendations_common.LiveTagTypes — DECLARES_METHOD → visual_script.commendations_common.LiveTagTypes.vs_name (Runtime class dictionary)
- visual_script.commendations_common.LiveTagTypes — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.commendations_common.VScriptEnum — DECLARES_METHOD → visual_script.commendations_common.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.commendations_common.VScriptEnum — DECLARES_METHOD → visual_script.commendations_common.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.commendations_common.VScriptEnum — DECLARES_METHOD → visual_script.commendations_common.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.commendations_common.VScriptEnum — DECLARES_METHOD → visual_script.commendations_common.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.commendations_common.VScriptEnum — DECLARES_METHOD → visual_script.commendations_common.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.commendations_common.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.commendations_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:54Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
