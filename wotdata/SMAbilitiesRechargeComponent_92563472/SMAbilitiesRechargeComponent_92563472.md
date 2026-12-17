# SMAbilitiesRechargeComponent runtime API

- Module: SMAbilitiesRechargeComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:35Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### SMAbilitiesRechargeComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMAbilitiesRechargeComponent", 
    "absolute_import"
  ]
}

### SMAbilitiesRechargeComponent.DynamicScriptComponent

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

### SMAbilitiesRechargeComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent", 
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

### SMAbilitiesRechargeComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

### SMAbilitiesRechargeComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

### SMAbilitiesRechargeComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent", 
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

### SMAbilitiesRechargeComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

### SMAbilitiesRechargeComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent", 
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

### SMAbilitiesRechargeComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent", 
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

### SMAbilitiesRechargeComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesRechargeComponent.DynamicScriptComponent"
}

### SMAbilitiesRechargeComponent.SMAbilitiesRechargeComponent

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

- SMAbilitiesRechargeComponent.DynamicScriptComponent — DECLARES_METHOD → SMAbilitiesRechargeComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMAbilitiesRechargeComponent.DynamicScriptComponent — DECLARES_METHOD → SMAbilitiesRechargeComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMAbilitiesRechargeComponent.DynamicScriptComponent — DECLARES_METHOD → SMAbilitiesRechargeComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMAbilitiesRechargeComponent.DynamicScriptComponent — DECLARES_METHOD → SMAbilitiesRechargeComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMAbilitiesRechargeComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMAbilitiesRechargeComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMAbilitiesRechargeComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMAbilitiesRechargeComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMAbilitiesRechargeComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMAbilitiesRechargeComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMAbilitiesRechargeComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMAbilitiesRechargeComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMAbilitiesRechargeComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMAbilitiesRechargeComponent.SMAbilitiesRechargeComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:35Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
