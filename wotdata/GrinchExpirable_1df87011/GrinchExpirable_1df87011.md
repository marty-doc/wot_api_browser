# GrinchExpirable runtime API

- Module: GrinchExpirable
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:29Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchExpirable

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CGF", 
    "DynamicScriptComponent", 
    "GrinchExpirable", 
    "absolute_import"
  ]
}

### GrinchExpirable.DynamicScriptComponent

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

### GrinchExpirable.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchExpirable.DynamicScriptComponent", 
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

### GrinchExpirable.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

### GrinchExpirable.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

### GrinchExpirable.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchExpirable.DynamicScriptComponent", 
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

### GrinchExpirable.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

### GrinchExpirable.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchExpirable.DynamicScriptComponent", 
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

### GrinchExpirable.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchExpirable.DynamicScriptComponent", 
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

### GrinchExpirable.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

### GrinchExpirable.GrinchExpirable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GrinchExpirable.DynamicScriptComponent — DECLARES_METHOD → GrinchExpirable.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchExpirable.DynamicScriptComponent — DECLARES_METHOD → GrinchExpirable.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchExpirable.DynamicScriptComponent — DECLARES_METHOD → GrinchExpirable.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchExpirable.DynamicScriptComponent — DECLARES_METHOD → GrinchExpirable.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchExpirable.DynamicScriptComponent — DECLARES_PROPERTY → GrinchExpirable.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchExpirable.DynamicScriptComponent — DECLARES_PROPERTY → GrinchExpirable.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchExpirable.DynamicScriptComponent — DECLARES_PROPERTY → GrinchExpirable.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchExpirable.DynamicScriptComponent — DECLARES_PROPERTY → GrinchExpirable.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchExpirable.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchExpirable.GrinchExpirable — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchExpirable — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:29Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
