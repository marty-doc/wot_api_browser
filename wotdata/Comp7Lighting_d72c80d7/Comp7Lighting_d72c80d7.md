# Comp7Lighting runtime API

- Module: Comp7Lighting
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:38Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### Comp7Lighting

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "Comp7Lighting", 
    "Comp7LightingTriggers", 
    "Enum", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "math_utils"
  ]
}

### Comp7Lighting.Comp7Lighting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites", 
    "setTrigger"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Comp7Lighting.Comp7Lighting.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Comp7Lighting.Comp7Lighting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/Comp7Lighting.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Comp7Lighting.Comp7Lighting.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Comp7Lighting.Comp7Lighting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/Comp7Lighting.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Comp7Lighting.Comp7Lighting.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Comp7Lighting.Comp7Lighting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/Comp7Lighting.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Comp7Lighting.Comp7Lighting.setTrigger

- Kind: method
- Signature: (self, triggerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Comp7Lighting.Comp7Lighting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/Comp7Lighting.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Comp7Lighting.Comp7LightingTriggers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "FLYBY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### Comp7Lighting.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Comp7Lighting.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Comp7Lighting.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Comp7Lighting._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Comp7Lighting.Comp7LightingTriggers — INHERITS → enum.Enum (Runtime class __bases__)
- Comp7Lighting.Comp7Lighting — DECLARES_METHOD → Comp7Lighting.Comp7Lighting.onEnterWorld (Runtime class dictionary)
- Comp7Lighting.Comp7Lighting — DECLARES_METHOD → Comp7Lighting.Comp7Lighting.onLeaveWorld (Runtime class dictionary)
- Comp7Lighting.Comp7Lighting — DECLARES_METHOD → Comp7Lighting.Comp7Lighting.prerequisites (Runtime class dictionary)
- Comp7Lighting.Comp7Lighting — DECLARES_METHOD → Comp7Lighting.Comp7Lighting.setTrigger (Runtime class dictionary)
- Comp7Lighting.Comp7Lighting — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Comp7Lighting.Enum — DECLARES_METHOD → Comp7Lighting.Enum._convert (Runtime class dictionary)
- Comp7Lighting.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- Comp7Lighting — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- Comp7Lighting — IMPORTS → AnimationSequence (Runtime module namespace reference)
- Comp7Lighting — IMPORTS → BigWorld (Runtime module namespace reference)
- Comp7Lighting — IMPORTS → logging (Runtime module namespace reference)
- Comp7Lighting — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:38Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 13 relationships.
