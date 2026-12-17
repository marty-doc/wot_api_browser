# GrinchVehicleStatsCollector runtime API

- Module: GrinchVehicleStatsCollector
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:36Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchVehicleStatsCollector

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchVehicleStatsCollector", 
    "absolute_import"
  ]
}

### GrinchVehicleStatsCollector.DynamicScriptComponent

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

### GrinchVehicleStatsCollector.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent", 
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

### GrinchVehicleStatsCollector.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

### GrinchVehicleStatsCollector.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

### GrinchVehicleStatsCollector.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent", 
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

### GrinchVehicleStatsCollector.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

### GrinchVehicleStatsCollector.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent", 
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

### GrinchVehicleStatsCollector.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent", 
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

### GrinchVehicleStatsCollector.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

### GrinchVehicleStatsCollector.GrinchVehicleStatsCollector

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

- GrinchVehicleStatsCollector.DynamicScriptComponent — DECLARES_METHOD → GrinchVehicleStatsCollector.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchVehicleStatsCollector.DynamicScriptComponent — DECLARES_METHOD → GrinchVehicleStatsCollector.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchVehicleStatsCollector.DynamicScriptComponent — DECLARES_METHOD → GrinchVehicleStatsCollector.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchVehicleStatsCollector.DynamicScriptComponent — DECLARES_METHOD → GrinchVehicleStatsCollector.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchVehicleStatsCollector.DynamicScriptComponent — DECLARES_PROPERTY → GrinchVehicleStatsCollector.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchVehicleStatsCollector.DynamicScriptComponent — DECLARES_PROPERTY → GrinchVehicleStatsCollector.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchVehicleStatsCollector.DynamicScriptComponent — DECLARES_PROPERTY → GrinchVehicleStatsCollector.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchVehicleStatsCollector.DynamicScriptComponent — DECLARES_PROPERTY → GrinchVehicleStatsCollector.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchVehicleStatsCollector.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchVehicleStatsCollector.GrinchVehicleStatsCollector — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:36Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
