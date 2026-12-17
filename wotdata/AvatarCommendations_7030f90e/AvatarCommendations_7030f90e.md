# AvatarCommendations runtime API

- Module: AvatarCommendations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:48Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### AvatarCommendations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AccountCommands", 
    "AvatarCommendations", 
    "CommendationsState", 
    "DynamicScriptComponent", 
    "Event", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### AvatarCommendations.AvatarCommendations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clearMessageState", 
    "getMessageStateForVehID", 
    "onDestroy", 
    "sendCommendation", 
    "setNested_commendationsState", 
    "set_commendationsState", 
    "updateMessageStateMap"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### AvatarCommendations.AvatarCommendations.clearMessageState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.AvatarCommendations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarCommendations.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.AvatarCommendations.getMessageStateForVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.AvatarCommendations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarCommendations.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.AvatarCommendations.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.AvatarCommendations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarCommendations.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.AvatarCommendations.sendCommendation

- Kind: method
- Signature: (self, recipientID, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.AvatarCommendations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recipientID", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarCommendations.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.AvatarCommendations.setNested_commendationsState

- Kind: method
- Signature: (self, path, oldState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.AvatarCommendations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "oldState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarCommendations.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.AvatarCommendations.set_commendationsState

- Kind: method
- Signature: (self, oldState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.AvatarCommendations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarCommendations.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.AvatarCommendations.updateMessageStateMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.AvatarCommendations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarCommendations.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.CommendationsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MUTUAL", 
    "RECEIVED", 
    "SENT", 
    "UNSENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_transitionStateOnReceive", 
    "_transitionStateOnSend", 
    "_value2member_map_", 
    "canSend", 
    "isReceived", 
    "isSent", 
    "transition"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### AvatarCommendations.CommendationsState._transitionStateOnReceive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.CommendationsState._transitionStateOnSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.CommendationsState.canSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.CommendationsState.isReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.CommendationsState"
}

### AvatarCommendations.CommendationsState.isSent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.CommendationsState"
}

### AvatarCommendations.CommendationsState.transition

- Kind: method
- Signature: (self, isSender)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.CommendationsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSender"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.DynamicScriptComponent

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

### AvatarCommendations.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.DynamicScriptComponent", 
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

### AvatarCommendations.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

### AvatarCommendations.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

### AvatarCommendations.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.DynamicScriptComponent", 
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

### AvatarCommendations.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

### AvatarCommendations.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.DynamicScriptComponent", 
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

### AvatarCommendations.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.DynamicScriptComponent", 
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

### AvatarCommendations.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarCommendations.DynamicScriptComponent"
}

### AvatarCommendations.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### AvatarCommendations.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarCommendations.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarCommendations.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AvatarCommendations._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarCommendations.AvatarCommendations — DECLARES_METHOD → AvatarCommendations.AvatarCommendations.clearMessageState (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations — DECLARES_METHOD → AvatarCommendations.AvatarCommendations.getMessageStateForVehID (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations — DECLARES_METHOD → AvatarCommendations.AvatarCommendations.onDestroy (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations — DECLARES_METHOD → AvatarCommendations.AvatarCommendations.sendCommendation (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations — DECLARES_METHOD → AvatarCommendations.AvatarCommendations.setNested_commendationsState (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations — DECLARES_METHOD → AvatarCommendations.AvatarCommendations.set_commendationsState (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations — DECLARES_METHOD → AvatarCommendations.AvatarCommendations.updateMessageStateMap (Runtime class dictionary)
- AvatarCommendations.AvatarCommendations — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- AvatarCommendations.CommendationsState — DECLARES_METHOD → AvatarCommendations.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- AvatarCommendations.CommendationsState — DECLARES_METHOD → AvatarCommendations.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- AvatarCommendations.CommendationsState — DECLARES_METHOD → AvatarCommendations.CommendationsState.canSend (Runtime class dictionary)
- AvatarCommendations.CommendationsState — DECLARES_METHOD → AvatarCommendations.CommendationsState.transition (Runtime class dictionary)
- AvatarCommendations.CommendationsState — DECLARES_PROPERTY → AvatarCommendations.CommendationsState.isReceived (Runtime property descriptor)
- AvatarCommendations.CommendationsState — DECLARES_PROPERTY → AvatarCommendations.CommendationsState.isSent (Runtime property descriptor)
- AvatarCommendations.CommendationsState — INHERITS → enum.IntEnum (Runtime class __bases__)
- AvatarCommendations.DynamicScriptComponent — DECLARES_METHOD → AvatarCommendations.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- AvatarCommendations.DynamicScriptComponent — DECLARES_METHOD → AvatarCommendations.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- AvatarCommendations.DynamicScriptComponent — DECLARES_METHOD → AvatarCommendations.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- AvatarCommendations.DynamicScriptComponent — DECLARES_METHOD → AvatarCommendations.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- AvatarCommendations.DynamicScriptComponent — DECLARES_PROPERTY → AvatarCommendations.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- AvatarCommendations.DynamicScriptComponent — DECLARES_PROPERTY → AvatarCommendations.DynamicScriptComponent._isValid (Runtime property descriptor)
- AvatarCommendations.DynamicScriptComponent — DECLARES_PROPERTY → AvatarCommendations.DynamicScriptComponent.keyName (Runtime property descriptor)
- AvatarCommendations.DynamicScriptComponent — DECLARES_PROPERTY → AvatarCommendations.DynamicScriptComponent.spaceID (Runtime property descriptor)
- AvatarCommendations.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarCommendations.Event — DECLARES_METHOD → AvatarCommendations.Event.clear (Runtime class dictionary)
- AvatarCommendations.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- AvatarCommendations — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarCommendations — IMPORTS → AccountCommands (Runtime module namespace reference)
- AvatarCommendations — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:48Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 29 relationships.
