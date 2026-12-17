# LSLootVehicleWatcherComponent runtime API

- Module: LSLootVehicleWatcherComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:18Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSLootVehicleWatcherComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSLootVehicleWatcherComponent", 
    "absolute_import"
  ]
}

### LSLootVehicleWatcherComponent.DynamicScriptComponent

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

### LSLootVehicleWatcherComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVehicleWatcherComponent.DynamicScriptComponent", 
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

### LSLootVehicleWatcherComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSLootVehicleWatcherComponent.DynamicScriptComponent"
}

### LSLootVehicleWatcherComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSLootVehicleWatcherComponent.DynamicScriptComponent"
}

### LSLootVehicleWatcherComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVehicleWatcherComponent.DynamicScriptComponent", 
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

### LSLootVehicleWatcherComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSLootVehicleWatcherComponent.DynamicScriptComponent"
}

### LSLootVehicleWatcherComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVehicleWatcherComponent.DynamicScriptComponent", 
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

### LSLootVehicleWatcherComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSLootVehicleWatcherComponent.DynamicScriptComponent", 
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

### LSLootVehicleWatcherComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSLootVehicleWatcherComponent.DynamicScriptComponent"
}

### LSLootVehicleWatcherComponent.LSLootVehicleWatcherComponent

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

- LSLootVehicleWatcherComponent.DynamicScriptComponent — DECLARES_METHOD → LSLootVehicleWatcherComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSLootVehicleWatcherComponent.DynamicScriptComponent — DECLARES_METHOD → LSLootVehicleWatcherComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSLootVehicleWatcherComponent.DynamicScriptComponent — DECLARES_METHOD → LSLootVehicleWatcherComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSLootVehicleWatcherComponent.DynamicScriptComponent — DECLARES_METHOD → LSLootVehicleWatcherComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSLootVehicleWatcherComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSLootVehicleWatcherComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSLootVehicleWatcherComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSLootVehicleWatcherComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSLootVehicleWatcherComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSLootVehicleWatcherComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSLootVehicleWatcherComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSLootVehicleWatcherComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSLootVehicleWatcherComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSLootVehicleWatcherComponent.LSLootVehicleWatcherComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:18Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
