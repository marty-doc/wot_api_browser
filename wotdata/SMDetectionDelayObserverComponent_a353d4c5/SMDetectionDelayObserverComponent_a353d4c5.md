# SMDetectionDelayObserverComponent runtime API

- Module: SMDetectionDelayObserverComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:36Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### SMDetectionDelayObserverComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMDetectionDelayObserverComponent", 
    "absolute_import"
  ]
}

### SMDetectionDelayObserverComponent.DynamicScriptComponent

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

### SMDetectionDelayObserverComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent", 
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

### SMDetectionDelayObserverComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

### SMDetectionDelayObserverComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

### SMDetectionDelayObserverComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent", 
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

### SMDetectionDelayObserverComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

### SMDetectionDelayObserverComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent", 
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

### SMDetectionDelayObserverComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent", 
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

### SMDetectionDelayObserverComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

### SMDetectionDelayObserverComponent.SMDetectionDelayObserverComponent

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

- SMDetectionDelayObserverComponent.DynamicScriptComponent — DECLARES_METHOD → SMDetectionDelayObserverComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMDetectionDelayObserverComponent.DynamicScriptComponent — DECLARES_METHOD → SMDetectionDelayObserverComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMDetectionDelayObserverComponent.DynamicScriptComponent — DECLARES_METHOD → SMDetectionDelayObserverComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMDetectionDelayObserverComponent.DynamicScriptComponent — DECLARES_METHOD → SMDetectionDelayObserverComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMDetectionDelayObserverComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDetectionDelayObserverComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMDetectionDelayObserverComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDetectionDelayObserverComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMDetectionDelayObserverComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDetectionDelayObserverComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMDetectionDelayObserverComponent.DynamicScriptComponent — DECLARES_PROPERTY → SMDetectionDelayObserverComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMDetectionDelayObserverComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMDetectionDelayObserverComponent.SMDetectionDelayObserverComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:36Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
