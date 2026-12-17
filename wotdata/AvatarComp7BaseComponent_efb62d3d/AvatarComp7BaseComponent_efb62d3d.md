# AvatarComp7BaseComponent runtime API

- Module: AvatarComp7BaseComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:49Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### AvatarComp7BaseComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AvatarComp7BaseComponent", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### AvatarComp7BaseComponent.AvatarComp7BaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "chooseVehicleForBan", 
    "confirmBanVehicle"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### AvatarComp7BaseComponent.AvatarComp7BaseComponent.chooseVehicleForBan

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarComp7BaseComponent.AvatarComp7BaseComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/AvatarComp7BaseComponent.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarComp7BaseComponent.AvatarComp7BaseComponent.confirmBanVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarComp7BaseComponent.AvatarComp7BaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/AvatarComp7BaseComponent.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarComp7BaseComponent.DynamicScriptComponent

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

### AvatarComp7BaseComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent", 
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

### AvatarComp7BaseComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

### AvatarComp7BaseComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

### AvatarComp7BaseComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent", 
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

### AvatarComp7BaseComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

### AvatarComp7BaseComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent", 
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

### AvatarComp7BaseComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent", 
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

### AvatarComp7BaseComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarComp7BaseComponent.AvatarComp7BaseComponent — DECLARES_METHOD → AvatarComp7BaseComponent.AvatarComp7BaseComponent.chooseVehicleForBan (Runtime class dictionary)
- AvatarComp7BaseComponent.AvatarComp7BaseComponent — DECLARES_METHOD → AvatarComp7BaseComponent.AvatarComp7BaseComponent.confirmBanVehicle (Runtime class dictionary)
- AvatarComp7BaseComponent.AvatarComp7BaseComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- AvatarComp7BaseComponent.DynamicScriptComponent — DECLARES_METHOD → AvatarComp7BaseComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- AvatarComp7BaseComponent.DynamicScriptComponent — DECLARES_METHOD → AvatarComp7BaseComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- AvatarComp7BaseComponent.DynamicScriptComponent — DECLARES_METHOD → AvatarComp7BaseComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- AvatarComp7BaseComponent.DynamicScriptComponent — DECLARES_METHOD → AvatarComp7BaseComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- AvatarComp7BaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → AvatarComp7BaseComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- AvatarComp7BaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → AvatarComp7BaseComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- AvatarComp7BaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → AvatarComp7BaseComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- AvatarComp7BaseComponent.DynamicScriptComponent — DECLARES_PROPERTY → AvatarComp7BaseComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- AvatarComp7BaseComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:49Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
