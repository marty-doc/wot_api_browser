# FairplayVehicleBattleStatsComponent runtime API

- Module: FairplayVehicleBattleStatsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:42Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### FairplayVehicleBattleStatsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "FairplayVehicleBattleStatsComponent", 
    "absolute_import"
  ]
}

### FairplayVehicleBattleStatsComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### FairplayVehicleBattleStatsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FairplayVehicleBattleStatsComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FairplayVehicleBattleStatsComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FairplayVehicleBattleStatsComponent.DynamicScriptComponent"
}

### FairplayVehicleBattleStatsComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FairplayVehicleBattleStatsComponent.DynamicScriptComponent"
}

### FairplayVehicleBattleStatsComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FairplayVehicleBattleStatsComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FairplayVehicleBattleStatsComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FairplayVehicleBattleStatsComponent.DynamicScriptComponent"
}

### FairplayVehicleBattleStatsComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FairplayVehicleBattleStatsComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FairplayVehicleBattleStatsComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FairplayVehicleBattleStatsComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FairplayVehicleBattleStatsComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FairplayVehicleBattleStatsComponent.DynamicScriptComponent"
}

### FairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- FairplayVehicleBattleStatsComponent.DynamicScriptComponent — DECLARES_METHOD → FairplayVehicleBattleStatsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- FairplayVehicleBattleStatsComponent.DynamicScriptComponent — DECLARES_METHOD → FairplayVehicleBattleStatsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- FairplayVehicleBattleStatsComponent.DynamicScriptComponent — DECLARES_METHOD → FairplayVehicleBattleStatsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- FairplayVehicleBattleStatsComponent.DynamicScriptComponent — DECLARES_METHOD → FairplayVehicleBattleStatsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- FairplayVehicleBattleStatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → FairplayVehicleBattleStatsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- FairplayVehicleBattleStatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → FairplayVehicleBattleStatsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- FairplayVehicleBattleStatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → FairplayVehicleBattleStatsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- FairplayVehicleBattleStatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → FairplayVehicleBattleStatsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- FairplayVehicleBattleStatsComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- FairplayVehicleBattleStatsComponent.FairplayVehicleBattleStatsComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:42Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
