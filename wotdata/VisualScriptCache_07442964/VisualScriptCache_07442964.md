# VisualScriptCache runtime API

- Module: VisualScriptCache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:04Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### VisualScriptCache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "MultiPlanCache", 
    "VisualScriptCache", 
    "absolute_import"
  ]
}

### VisualScriptCache.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VisualScriptCache.MultiPlanCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "destroy", 
    "getPlan"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VisualScriptCache.MultiPlanCache.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptCache.MultiPlanCache"
}

### VisualScriptCache.MultiPlanCache.getPlan

- Kind: method
- Signature: (self, componentName, planNamesAndParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptCache.MultiPlanCache"
}

### VisualScriptCache.VisualScriptCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_destroy", 
    "getPlan", 
    "onDestroy", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VisualScriptCache.VisualScriptCache._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptCache.VisualScriptCache"
}

### VisualScriptCache.VisualScriptCache.getPlan

- Kind: method
- Signature: (self, componentName, planNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptCache.VisualScriptCache"
}

### VisualScriptCache.VisualScriptCache.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptCache.VisualScriptCache"
}

### VisualScriptCache.VisualScriptCache.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptCache.VisualScriptCache"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VisualScriptCache.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- VisualScriptCache.MultiPlanCache — DECLARES_METHOD → VisualScriptCache.MultiPlanCache.destroy (Runtime class dictionary)
- VisualScriptCache.MultiPlanCache — DECLARES_METHOD → VisualScriptCache.MultiPlanCache.getPlan (Runtime class dictionary)
- VisualScriptCache.MultiPlanCache — INHERITS → __builtin__.object (Runtime class __bases__)
- VisualScriptCache.VisualScriptCache — DECLARES_METHOD → VisualScriptCache.VisualScriptCache._destroy (Runtime class dictionary)
- VisualScriptCache.VisualScriptCache — DECLARES_METHOD → VisualScriptCache.VisualScriptCache.getPlan (Runtime class dictionary)
- VisualScriptCache.VisualScriptCache — DECLARES_METHOD → VisualScriptCache.VisualScriptCache.onDestroy (Runtime class dictionary)
- VisualScriptCache.VisualScriptCache — DECLARES_METHOD → VisualScriptCache.VisualScriptCache.onLeaveWorld (Runtime class dictionary)
- VisualScriptCache.VisualScriptCache — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VisualScriptCache — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:04Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
