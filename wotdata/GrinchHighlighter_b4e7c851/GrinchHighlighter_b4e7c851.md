# GrinchHighlighter runtime API

- Module: GrinchHighlighter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:31Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### GrinchHighlighter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchHighlighter", 
    "absolute_import"
  ]
}

### GrinchHighlighter.DynamicScriptComponent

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

### GrinchHighlighter.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchHighlighter.DynamicScriptComponent", 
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

### GrinchHighlighter.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

### GrinchHighlighter.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

### GrinchHighlighter.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchHighlighter.DynamicScriptComponent", 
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

### GrinchHighlighter.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

### GrinchHighlighter.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchHighlighter.DynamicScriptComponent", 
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

### GrinchHighlighter.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchHighlighter.DynamicScriptComponent", 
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

### GrinchHighlighter.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

### GrinchHighlighter.GrinchHighlighter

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

- GrinchHighlighter.DynamicScriptComponent — DECLARES_METHOD → GrinchHighlighter.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchHighlighter.DynamicScriptComponent — DECLARES_METHOD → GrinchHighlighter.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchHighlighter.DynamicScriptComponent — DECLARES_METHOD → GrinchHighlighter.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchHighlighter.DynamicScriptComponent — DECLARES_METHOD → GrinchHighlighter.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchHighlighter.DynamicScriptComponent — DECLARES_PROPERTY → GrinchHighlighter.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchHighlighter.DynamicScriptComponent — DECLARES_PROPERTY → GrinchHighlighter.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchHighlighter.DynamicScriptComponent — DECLARES_PROPERTY → GrinchHighlighter.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchHighlighter.DynamicScriptComponent — DECLARES_PROPERTY → GrinchHighlighter.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchHighlighter.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchHighlighter.GrinchHighlighter — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:31Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
