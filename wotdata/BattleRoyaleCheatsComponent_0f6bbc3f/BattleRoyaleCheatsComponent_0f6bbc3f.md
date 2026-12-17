# BattleRoyaleCheatsComponent runtime API

- Module: BattleRoyaleCheatsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:47Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### BattleRoyaleCheatsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BattleRoyaleCheatsComponent", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### BattleRoyaleCheatsComponent.BattleRoyaleCheatsComponent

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

### BattleRoyaleCheatsComponent.DynamicScriptComponent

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

### BattleRoyaleCheatsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleRoyaleCheatsComponent.DynamicScriptComponent", 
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

### BattleRoyaleCheatsComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleCheatsComponent.DynamicScriptComponent"
}

### BattleRoyaleCheatsComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleCheatsComponent.DynamicScriptComponent"
}

### BattleRoyaleCheatsComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleRoyaleCheatsComponent.DynamicScriptComponent", 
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

### BattleRoyaleCheatsComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleCheatsComponent.DynamicScriptComponent"
}

### BattleRoyaleCheatsComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleRoyaleCheatsComponent.DynamicScriptComponent", 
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

### BattleRoyaleCheatsComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleRoyaleCheatsComponent.DynamicScriptComponent", 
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

### BattleRoyaleCheatsComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleCheatsComponent.DynamicScriptComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BattleRoyaleCheatsComponent.BattleRoyaleCheatsComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- BattleRoyaleCheatsComponent.DynamicScriptComponent — DECLARES_METHOD → BattleRoyaleCheatsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- BattleRoyaleCheatsComponent.DynamicScriptComponent — DECLARES_METHOD → BattleRoyaleCheatsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- BattleRoyaleCheatsComponent.DynamicScriptComponent — DECLARES_METHOD → BattleRoyaleCheatsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- BattleRoyaleCheatsComponent.DynamicScriptComponent — DECLARES_METHOD → BattleRoyaleCheatsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- BattleRoyaleCheatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → BattleRoyaleCheatsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- BattleRoyaleCheatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → BattleRoyaleCheatsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- BattleRoyaleCheatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → BattleRoyaleCheatsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- BattleRoyaleCheatsComponent.DynamicScriptComponent — DECLARES_PROPERTY → BattleRoyaleCheatsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- BattleRoyaleCheatsComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:47Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
