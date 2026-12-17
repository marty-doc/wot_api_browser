# AccountPBHComponent runtime API

- Module: AccountPBHComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:37Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### AccountPBHComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AccountPBHComponent", 
    "ScriptComponent", 
    "absolute_import"
  ]
}

### AccountPBHComponent.AccountPBHComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "script_component.ScriptComponent.ScriptComponent"
  ]
}

### AccountPBHComponent.ScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "REQUIRED_BONUS_CAP", 
    "_ScriptComponent__checkBonusCaps", 
    "_ScriptComponent__onAvatarReady", 
    "_ScriptComponent__sessionProvider", 
    "_isAvatarReady", 
    "_onAvatarReady", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

### AccountPBHComponent.ScriptComponent._ScriptComponent__checkBonusCaps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountPBHComponent.ScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/ScriptComponent.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountPBHComponent.ScriptComponent._ScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountPBHComponent.ScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/ScriptComponent.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountPBHComponent.ScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccountPBHComponent.ScriptComponent"
}

### AccountPBHComponent.ScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountPBHComponent.ScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/ScriptComponent.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountPBHComponent.ScriptComponent.onEnterWorld

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountPBHComponent.ScriptComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/ScriptComponent.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountPBHComponent.ScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountPBHComponent.ScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/ScriptComponent.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AccountPBHComponent.AccountPBHComponent — INHERITS → script_component.ScriptComponent.ScriptComponent (Runtime class __bases__)
- AccountPBHComponent.ScriptComponent — DECLARES_METHOD → AccountPBHComponent.ScriptComponent._ScriptComponent__checkBonusCaps (Runtime class dictionary)
- AccountPBHComponent.ScriptComponent — DECLARES_METHOD → AccountPBHComponent.ScriptComponent._ScriptComponent__onAvatarReady (Runtime class dictionary)
- AccountPBHComponent.ScriptComponent — DECLARES_METHOD → AccountPBHComponent.ScriptComponent._onAvatarReady (Runtime class dictionary)
- AccountPBHComponent.ScriptComponent — DECLARES_METHOD → AccountPBHComponent.ScriptComponent.onEnterWorld (Runtime class dictionary)
- AccountPBHComponent.ScriptComponent — DECLARES_METHOD → AccountPBHComponent.ScriptComponent.onLeaveWorld (Runtime class dictionary)
- AccountPBHComponent.ScriptComponent — DECLARES_PROPERTY → AccountPBHComponent.ScriptComponent._isAvatarReady (Runtime property descriptor)
- AccountPBHComponent.ScriptComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:37Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
