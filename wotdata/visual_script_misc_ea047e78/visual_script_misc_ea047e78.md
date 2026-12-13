# visual_script.misc runtime API

- Module: visual_script.misc
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:57Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### visual_script.misc

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ASPECT", 
    "BLOCK_MODE", 
    "DeferredQueue", 
    "EDITOR_CUSTOM_ICON", 
    "EDITOR_TYPE", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "VisualScriptTag", 
    "_readVisualScriptAspect", 
    "absolute_import", 
    "errorVScript", 
    "makePlanPath", 
    "readVisualScriptPlan", 
    "readVisualScriptPlanParams", 
    "readVisualScriptPlans", 
    "readVisualScriptSection", 
    "typing", 
    "warningVScript"
  ]
}

### visual_script.misc.ASPECT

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

### visual_script.misc.BLOCK_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CAN_BE_CONST_EXPR", 
    "DEPRECATED", 
    "DEV", 
    "HIDE_FROM_LIB", 
    "NONE", 
    "UNIQUE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.misc.DeferredQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMON", 
    "SINGLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.misc.EDITOR_CUSTOM_ICON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EVENT_DELAYED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.misc.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.misc.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.misc.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.misc.VisualScriptTag

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### visual_script.misc._readVisualScriptAspect

- Kind: function
- Signature: (section, aspect, commonParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.misc.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.misc.makePlanPath

- Kind: function
- Signature: (planName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.misc.readVisualScriptPlan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.misc.readVisualScriptPlanParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.misc.readVisualScriptPlans

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.misc.readVisualScriptSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.misc.warningVScript

- Kind: function
- Signature: (owner, msg)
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

- visual_script.misc.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.misc.BLOCK_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.misc.DeferredQueue — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.misc.EDITOR_CUSTOM_ICON — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.misc.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.misc — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:57Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 6 relationships.
