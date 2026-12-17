# GrinchEquipmentLocker runtime API

- Module: GrinchEquipmentLocker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:29Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchEquipmentLocker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchEquipmentLocker", 
    "absolute_import"
  ]
}

### GrinchEquipmentLocker.DynamicScriptComponent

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

### GrinchEquipmentLocker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent", 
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

### GrinchEquipmentLocker.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

### GrinchEquipmentLocker.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

### GrinchEquipmentLocker.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent", 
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

### GrinchEquipmentLocker.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

### GrinchEquipmentLocker.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent", 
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

### GrinchEquipmentLocker.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent", 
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

### GrinchEquipmentLocker.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

### GrinchEquipmentLocker.GrinchEquipmentLocker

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

- GrinchEquipmentLocker.DynamicScriptComponent — DECLARES_METHOD → GrinchEquipmentLocker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchEquipmentLocker.DynamicScriptComponent — DECLARES_METHOD → GrinchEquipmentLocker.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchEquipmentLocker.DynamicScriptComponent — DECLARES_METHOD → GrinchEquipmentLocker.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchEquipmentLocker.DynamicScriptComponent — DECLARES_METHOD → GrinchEquipmentLocker.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchEquipmentLocker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchEquipmentLocker.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchEquipmentLocker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchEquipmentLocker.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchEquipmentLocker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchEquipmentLocker.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchEquipmentLocker.DynamicScriptComponent — DECLARES_PROPERTY → GrinchEquipmentLocker.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchEquipmentLocker.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchEquipmentLocker.GrinchEquipmentLocker — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:29Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
