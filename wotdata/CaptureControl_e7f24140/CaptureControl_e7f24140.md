# CaptureControl runtime API

- Module: CaptureControl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:13Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### CaptureControl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CaptureControl", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### CaptureControl.CaptureControl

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

### CaptureControl.DynamicScriptComponent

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

### CaptureControl.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CaptureControl.DynamicScriptComponent", 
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

### CaptureControl.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

### CaptureControl.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

### CaptureControl.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CaptureControl.DynamicScriptComponent", 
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

### CaptureControl.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

### CaptureControl.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CaptureControl.DynamicScriptComponent", 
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

### CaptureControl.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CaptureControl.DynamicScriptComponent", 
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

### CaptureControl.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- CaptureControl.CaptureControl — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- CaptureControl.DynamicScriptComponent — DECLARES_METHOD → CaptureControl.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- CaptureControl.DynamicScriptComponent — DECLARES_METHOD → CaptureControl.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- CaptureControl.DynamicScriptComponent — DECLARES_METHOD → CaptureControl.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- CaptureControl.DynamicScriptComponent — DECLARES_METHOD → CaptureControl.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- CaptureControl.DynamicScriptComponent — DECLARES_PROPERTY → CaptureControl.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- CaptureControl.DynamicScriptComponent — DECLARES_PROPERTY → CaptureControl.DynamicScriptComponent._isValid (Runtime property descriptor)
- CaptureControl.DynamicScriptComponent — DECLARES_PROPERTY → CaptureControl.DynamicScriptComponent.keyName (Runtime property descriptor)
- CaptureControl.DynamicScriptComponent — DECLARES_PROPERTY → CaptureControl.DynamicScriptComponent.spaceID (Runtime property descriptor)
- CaptureControl.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:13Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
