# EntityPolygonalTriggerComponent runtime API

- Module: EntityPolygonalTriggerComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:30Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### EntityPolygonalTriggerComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "EntityPolygonalTriggerComponent", 
    "absolute_import"
  ]
}

### EntityPolygonalTriggerComponent.DynamicScriptComponent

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

### EntityPolygonalTriggerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityPolygonalTriggerComponent.DynamicScriptComponent", 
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

### EntityPolygonalTriggerComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityPolygonalTriggerComponent.DynamicScriptComponent"
}

### EntityPolygonalTriggerComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityPolygonalTriggerComponent.DynamicScriptComponent"
}

### EntityPolygonalTriggerComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityPolygonalTriggerComponent.DynamicScriptComponent", 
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

### EntityPolygonalTriggerComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityPolygonalTriggerComponent.DynamicScriptComponent"
}

### EntityPolygonalTriggerComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityPolygonalTriggerComponent.DynamicScriptComponent", 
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

### EntityPolygonalTriggerComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "EntityPolygonalTriggerComponent.DynamicScriptComponent", 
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

### EntityPolygonalTriggerComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityPolygonalTriggerComponent.DynamicScriptComponent"
}

### EntityPolygonalTriggerComponent.EntityPolygonalTriggerComponent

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

- EntityPolygonalTriggerComponent.DynamicScriptComponent — DECLARES_METHOD → EntityPolygonalTriggerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- EntityPolygonalTriggerComponent.DynamicScriptComponent — DECLARES_METHOD → EntityPolygonalTriggerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- EntityPolygonalTriggerComponent.DynamicScriptComponent — DECLARES_METHOD → EntityPolygonalTriggerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- EntityPolygonalTriggerComponent.DynamicScriptComponent — DECLARES_METHOD → EntityPolygonalTriggerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- EntityPolygonalTriggerComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityPolygonalTriggerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- EntityPolygonalTriggerComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityPolygonalTriggerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- EntityPolygonalTriggerComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityPolygonalTriggerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- EntityPolygonalTriggerComponent.DynamicScriptComponent — DECLARES_PROPERTY → EntityPolygonalTriggerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- EntityPolygonalTriggerComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- EntityPolygonalTriggerComponent.EntityPolygonalTriggerComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:30Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
