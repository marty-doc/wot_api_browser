# LSKafkaVehicleLoggingComponent runtime API

- Module: LSKafkaVehicleLoggingComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:17Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSKafkaVehicleLoggingComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSKafkaVehicleLoggingComponent", 
    "absolute_import"
  ]
}

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent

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

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent", 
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

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent", 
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

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent", 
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

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent", 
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

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

### LSKafkaVehicleLoggingComponent.LSKafkaVehicleLoggingComponent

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

- LSKafkaVehicleLoggingComponent.DynamicScriptComponent — DECLARES_METHOD → LSKafkaVehicleLoggingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent — DECLARES_METHOD → LSKafkaVehicleLoggingComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent — DECLARES_METHOD → LSKafkaVehicleLoggingComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent — DECLARES_METHOD → LSKafkaVehicleLoggingComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSKafkaVehicleLoggingComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSKafkaVehicleLoggingComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSKafkaVehicleLoggingComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSKafkaVehicleLoggingComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSKafkaVehicleLoggingComponent.LSKafkaVehicleLoggingComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:17Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
