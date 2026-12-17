# IncomingDamageModifier runtime API

- Module: IncomingDamageModifier
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:35Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### IncomingDamageModifier

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "IncomingDamageModifier", 
    "absolute_import"
  ]
}

### IncomingDamageModifier.DynamicScriptComponent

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

### IncomingDamageModifier.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent", 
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

### IncomingDamageModifier.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

### IncomingDamageModifier.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

### IncomingDamageModifier.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent", 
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

### IncomingDamageModifier.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

### IncomingDamageModifier.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent", 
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

### IncomingDamageModifier.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent", 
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

### IncomingDamageModifier.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

### IncomingDamageModifier.IncomingDamageModifier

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

- IncomingDamageModifier.DynamicScriptComponent — DECLARES_METHOD → IncomingDamageModifier.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- IncomingDamageModifier.DynamicScriptComponent — DECLARES_METHOD → IncomingDamageModifier.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- IncomingDamageModifier.DynamicScriptComponent — DECLARES_METHOD → IncomingDamageModifier.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- IncomingDamageModifier.DynamicScriptComponent — DECLARES_METHOD → IncomingDamageModifier.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- IncomingDamageModifier.DynamicScriptComponent — DECLARES_PROPERTY → IncomingDamageModifier.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- IncomingDamageModifier.DynamicScriptComponent — DECLARES_PROPERTY → IncomingDamageModifier.DynamicScriptComponent._isValid (Runtime property descriptor)
- IncomingDamageModifier.DynamicScriptComponent — DECLARES_PROPERTY → IncomingDamageModifier.DynamicScriptComponent.keyName (Runtime property descriptor)
- IncomingDamageModifier.DynamicScriptComponent — DECLARES_PROPERTY → IncomingDamageModifier.DynamicScriptComponent.spaceID (Runtime property descriptor)
- IncomingDamageModifier.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- IncomingDamageModifier.IncomingDamageModifier — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:35Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
