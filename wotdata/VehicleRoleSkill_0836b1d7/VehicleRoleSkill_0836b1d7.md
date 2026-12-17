# VehicleRoleSkill runtime API

- Module: VehicleRoleSkill
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:33Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### VehicleRoleSkill

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleRoleSkill", 
    "absolute_import", 
    "fixed_dict"
  ]
}

### VehicleRoleSkill.DynamicScriptComponent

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

### VehicleRoleSkill.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent", 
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

### VehicleRoleSkill.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

### VehicleRoleSkill.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

### VehicleRoleSkill.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent", 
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

### VehicleRoleSkill.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

### VehicleRoleSkill.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent", 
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

### VehicleRoleSkill.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent", 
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

### VehicleRoleSkill.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

### VehicleRoleSkill.VehicleRoleSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_VehicleRoleSkill__updateRoleEquipmentState", 
    "_onAvatarReady", 
    "set_roleEquipmentState"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VehicleRoleSkill.VehicleRoleSkill._VehicleRoleSkill__updateRoleEquipmentState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRoleSkill.VehicleRoleSkill", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "previousState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7_core/scripts/client/VehicleRoleSkill.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleRoleSkill.VehicleRoleSkill._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRoleSkill.VehicleRoleSkill", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/VehicleRoleSkill.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleRoleSkill.VehicleRoleSkill.set_roleEquipmentState

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleRoleSkill.VehicleRoleSkill", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/VehicleRoleSkill.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleRoleSkill.DynamicScriptComponent — DECLARES_METHOD → VehicleRoleSkill.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleRoleSkill.DynamicScriptComponent — DECLARES_METHOD → VehicleRoleSkill.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleRoleSkill.DynamicScriptComponent — DECLARES_METHOD → VehicleRoleSkill.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleRoleSkill.DynamicScriptComponent — DECLARES_METHOD → VehicleRoleSkill.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleRoleSkill.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRoleSkill.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleRoleSkill.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRoleSkill.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleRoleSkill.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRoleSkill.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleRoleSkill.DynamicScriptComponent — DECLARES_PROPERTY → VehicleRoleSkill.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleRoleSkill.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleRoleSkill.VehicleRoleSkill — DECLARES_METHOD → VehicleRoleSkill.VehicleRoleSkill._VehicleRoleSkill__updateRoleEquipmentState (Runtime class dictionary)
- VehicleRoleSkill.VehicleRoleSkill — DECLARES_METHOD → VehicleRoleSkill.VehicleRoleSkill._onAvatarReady (Runtime class dictionary)
- VehicleRoleSkill.VehicleRoleSkill — DECLARES_METHOD → VehicleRoleSkill.VehicleRoleSkill.set_roleEquipmentState (Runtime class dictionary)
- VehicleRoleSkill.VehicleRoleSkill — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleRoleSkill — IMPORTS → helpers.fixed_dict (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:33Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
