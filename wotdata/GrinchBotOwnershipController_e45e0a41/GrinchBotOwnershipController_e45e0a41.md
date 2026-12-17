# GrinchBotOwnershipController runtime API

- Module: GrinchBotOwnershipController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:26Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### GrinchBotOwnershipController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchBotOwnershipController", 
    "absolute_import"
  ]
}

### GrinchBotOwnershipController.DynamicScriptComponent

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

### GrinchBotOwnershipController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent", 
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

### GrinchBotOwnershipController.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

### GrinchBotOwnershipController.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

### GrinchBotOwnershipController.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent", 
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

### GrinchBotOwnershipController.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

### GrinchBotOwnershipController.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent", 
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

### GrinchBotOwnershipController.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent", 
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

### GrinchBotOwnershipController.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBotOwnershipController.DynamicScriptComponent"
}

### GrinchBotOwnershipController.GrinchBotOwnershipController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onAvatarReady", 
    "_sendOwnershipStateChangedEvent", 
    "set_slaves", 
    "set_slavesLimit", 
    "slavesCount"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### GrinchBotOwnershipController.GrinchBotOwnershipController._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBotOwnershipController.GrinchBotOwnershipController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchBotOwnershipController.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchBotOwnershipController.GrinchBotOwnershipController._sendOwnershipStateChangedEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBotOwnershipController.GrinchBotOwnershipController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchBotOwnershipController.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchBotOwnershipController.GrinchBotOwnershipController.set_slaves

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBotOwnershipController.GrinchBotOwnershipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchBotOwnershipController.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchBotOwnershipController.GrinchBotOwnershipController.set_slavesLimit

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchBotOwnershipController.GrinchBotOwnershipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchBotOwnershipController.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchBotOwnershipController.GrinchBotOwnershipController.slavesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBotOwnershipController.GrinchBotOwnershipController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GrinchBotOwnershipController.DynamicScriptComponent — DECLARES_METHOD → GrinchBotOwnershipController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchBotOwnershipController.DynamicScriptComponent — DECLARES_METHOD → GrinchBotOwnershipController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchBotOwnershipController.DynamicScriptComponent — DECLARES_METHOD → GrinchBotOwnershipController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchBotOwnershipController.DynamicScriptComponent — DECLARES_METHOD → GrinchBotOwnershipController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchBotOwnershipController.DynamicScriptComponent — DECLARES_PROPERTY → GrinchBotOwnershipController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchBotOwnershipController.DynamicScriptComponent — DECLARES_PROPERTY → GrinchBotOwnershipController.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchBotOwnershipController.DynamicScriptComponent — DECLARES_PROPERTY → GrinchBotOwnershipController.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchBotOwnershipController.DynamicScriptComponent — DECLARES_PROPERTY → GrinchBotOwnershipController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchBotOwnershipController.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchBotOwnershipController.GrinchBotOwnershipController — DECLARES_METHOD → GrinchBotOwnershipController.GrinchBotOwnershipController._onAvatarReady (Runtime class dictionary)
- GrinchBotOwnershipController.GrinchBotOwnershipController — DECLARES_METHOD → GrinchBotOwnershipController.GrinchBotOwnershipController._sendOwnershipStateChangedEvent (Runtime class dictionary)
- GrinchBotOwnershipController.GrinchBotOwnershipController — DECLARES_METHOD → GrinchBotOwnershipController.GrinchBotOwnershipController.set_slaves (Runtime class dictionary)
- GrinchBotOwnershipController.GrinchBotOwnershipController — DECLARES_METHOD → GrinchBotOwnershipController.GrinchBotOwnershipController.set_slavesLimit (Runtime class dictionary)
- GrinchBotOwnershipController.GrinchBotOwnershipController — DECLARES_PROPERTY → GrinchBotOwnershipController.GrinchBotOwnershipController.slavesCount (Runtime property descriptor)
- GrinchBotOwnershipController.GrinchBotOwnershipController — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:26Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
