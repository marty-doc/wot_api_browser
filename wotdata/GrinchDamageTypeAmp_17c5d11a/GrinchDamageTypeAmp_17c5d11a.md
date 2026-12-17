# GrinchDamageTypeAmp runtime API

- Module: GrinchDamageTypeAmp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:28Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchDamageTypeAmp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchDamageTypeAmp", 
    "absolute_import"
  ]
}

### GrinchDamageTypeAmp.DynamicScriptComponent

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

### GrinchDamageTypeAmp.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent", 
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

### GrinchDamageTypeAmp.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

### GrinchDamageTypeAmp.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

### GrinchDamageTypeAmp.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent", 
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

### GrinchDamageTypeAmp.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

### GrinchDamageTypeAmp.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent", 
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

### GrinchDamageTypeAmp.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent", 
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

### GrinchDamageTypeAmp.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

### GrinchDamageTypeAmp.GrinchDamageTypeAmp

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

- GrinchDamageTypeAmp.DynamicScriptComponent — DECLARES_METHOD → GrinchDamageTypeAmp.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchDamageTypeAmp.DynamicScriptComponent — DECLARES_METHOD → GrinchDamageTypeAmp.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchDamageTypeAmp.DynamicScriptComponent — DECLARES_METHOD → GrinchDamageTypeAmp.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchDamageTypeAmp.DynamicScriptComponent — DECLARES_METHOD → GrinchDamageTypeAmp.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchDamageTypeAmp.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDamageTypeAmp.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchDamageTypeAmp.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDamageTypeAmp.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchDamageTypeAmp.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDamageTypeAmp.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchDamageTypeAmp.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDamageTypeAmp.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchDamageTypeAmp.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchDamageTypeAmp.GrinchDamageTypeAmp — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:28Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
