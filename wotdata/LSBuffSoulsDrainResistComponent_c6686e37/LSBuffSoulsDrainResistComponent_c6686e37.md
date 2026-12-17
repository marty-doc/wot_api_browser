# LSBuffSoulsDrainResistComponent runtime API

- Module: LSBuffSoulsDrainResistComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:11Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffSoulsDrainResistComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffSoulsDrainResistComponent", 
    "absolute_import"
  ]
}

### LSBuffSoulsDrainResistComponent.DynamicScriptComponent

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

### LSBuffSoulsDrainResistComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoulsDrainResistComponent.DynamicScriptComponent", 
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

### LSBuffSoulsDrainResistComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSoulsDrainResistComponent.DynamicScriptComponent"
}

### LSBuffSoulsDrainResistComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSoulsDrainResistComponent.DynamicScriptComponent"
}

### LSBuffSoulsDrainResistComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoulsDrainResistComponent.DynamicScriptComponent", 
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

### LSBuffSoulsDrainResistComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSoulsDrainResistComponent.DynamicScriptComponent"
}

### LSBuffSoulsDrainResistComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoulsDrainResistComponent.DynamicScriptComponent", 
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

### LSBuffSoulsDrainResistComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffSoulsDrainResistComponent.DynamicScriptComponent", 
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

### LSBuffSoulsDrainResistComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffSoulsDrainResistComponent.DynamicScriptComponent"
}

### LSBuffSoulsDrainResistComponent.LSBuffSoulsDrainResistComponent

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

- LSBuffSoulsDrainResistComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffSoulsDrainResistComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffSoulsDrainResistComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffSoulsDrainResistComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffSoulsDrainResistComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffSoulsDrainResistComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffSoulsDrainResistComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffSoulsDrainResistComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffSoulsDrainResistComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffSoulsDrainResistComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffSoulsDrainResistComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffSoulsDrainResistComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffSoulsDrainResistComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffSoulsDrainResistComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffSoulsDrainResistComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffSoulsDrainResistComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffSoulsDrainResistComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffSoulsDrainResistComponent.LSBuffSoulsDrainResistComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:11Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
