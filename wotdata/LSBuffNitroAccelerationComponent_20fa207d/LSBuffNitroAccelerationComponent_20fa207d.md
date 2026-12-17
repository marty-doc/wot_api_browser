# LSBuffNitroAccelerationComponent runtime API

- Module: LSBuffNitroAccelerationComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:02Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffNitroAccelerationComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffNitroAccelerationComponent", 
    "absolute_import"
  ]
}

### LSBuffNitroAccelerationComponent.DynamicScriptComponent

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

### LSBuffNitroAccelerationComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroAccelerationComponent.DynamicScriptComponent", 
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

### LSBuffNitroAccelerationComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroAccelerationComponent.DynamicScriptComponent"
}

### LSBuffNitroAccelerationComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroAccelerationComponent.DynamicScriptComponent"
}

### LSBuffNitroAccelerationComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroAccelerationComponent.DynamicScriptComponent", 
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

### LSBuffNitroAccelerationComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroAccelerationComponent.DynamicScriptComponent"
}

### LSBuffNitroAccelerationComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroAccelerationComponent.DynamicScriptComponent", 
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

### LSBuffNitroAccelerationComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNitroAccelerationComponent.DynamicScriptComponent", 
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

### LSBuffNitroAccelerationComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNitroAccelerationComponent.DynamicScriptComponent"
}

### LSBuffNitroAccelerationComponent.LSBuffNitroAccelerationComponent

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

- LSBuffNitroAccelerationComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNitroAccelerationComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffNitroAccelerationComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNitroAccelerationComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffNitroAccelerationComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNitroAccelerationComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffNitroAccelerationComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNitroAccelerationComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffNitroAccelerationComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNitroAccelerationComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffNitroAccelerationComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNitroAccelerationComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffNitroAccelerationComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNitroAccelerationComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffNitroAccelerationComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNitroAccelerationComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffNitroAccelerationComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffNitroAccelerationComponent.LSBuffNitroAccelerationComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:02Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
