# GrinchDamageAmp runtime API

- Module: GrinchDamageAmp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:27Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchDamageAmp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchDamageAmp", 
    "absolute_import"
  ]
}

### GrinchDamageAmp.DynamicScriptComponent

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

### GrinchDamageAmp.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent", 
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

### GrinchDamageAmp.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

### GrinchDamageAmp.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

### GrinchDamageAmp.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent", 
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

### GrinchDamageAmp.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

### GrinchDamageAmp.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent", 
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

### GrinchDamageAmp.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent", 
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

### GrinchDamageAmp.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

### GrinchDamageAmp.GrinchDamageAmp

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

- GrinchDamageAmp.DynamicScriptComponent — DECLARES_METHOD → GrinchDamageAmp.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchDamageAmp.DynamicScriptComponent — DECLARES_METHOD → GrinchDamageAmp.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchDamageAmp.DynamicScriptComponent — DECLARES_METHOD → GrinchDamageAmp.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchDamageAmp.DynamicScriptComponent — DECLARES_METHOD → GrinchDamageAmp.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchDamageAmp.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDamageAmp.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchDamageAmp.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDamageAmp.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchDamageAmp.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDamageAmp.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchDamageAmp.DynamicScriptComponent — DECLARES_PROPERTY → GrinchDamageAmp.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchDamageAmp.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchDamageAmp.GrinchDamageAmp — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:27Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
