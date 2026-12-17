# LSBuffAddDynGroupOnEventComponent runtime API

- Module: LSBuffAddDynGroupOnEventComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:52Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSBuffAddDynGroupOnEventComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffAddDynGroupOnEventComponent", 
    "absolute_import"
  ]
}

### LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent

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

### LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent", 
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

### LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent"
}

### LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent"
}

### LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent", 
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

### LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent"
}

### LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent", 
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

### LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent", 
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

### LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent"
}

### LSBuffAddDynGroupOnEventComponent.LSBuffAddDynGroupOnEventComponent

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

- LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffAddDynGroupOnEventComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffAddDynGroupOnEventComponent.LSBuffAddDynGroupOnEventComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:52Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
