# PveMinimapController runtime API

- Module: PveMinimapController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:31Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### PveMinimapController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "PVE_MINIMAP_DEFAULT_BORDERS", 
    "PVE_MINIMAP_DEFAULT_ZOOM", 
    "PveMinimapController", 
    "absolute_import", 
    "events", 
    "g_eventBus"
  ]
}

### PveMinimapController.DynamicScriptComponent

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

### PveMinimapController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveMinimapController.DynamicScriptComponent", 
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

### PveMinimapController.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

### PveMinimapController.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

### PveMinimapController.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveMinimapController.DynamicScriptComponent", 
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

### PveMinimapController.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

### PveMinimapController.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveMinimapController.DynamicScriptComponent", 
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

### PveMinimapController.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveMinimapController.DynamicScriptComponent", 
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

### PveMinimapController.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PveMinimapController.DynamicScriptComponent"
}

### PveMinimapController.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PveMinimapController.PVE_MINIMAP_DEFAULT_ZOOM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### PveMinimapController.PveMinimapController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onAvatarReady", 
    "_sendMinimapBorders", 
    "_sendZoomUpdated", 
    "set_minimapData"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### PveMinimapController.PveMinimapController._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveMinimapController.PveMinimapController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PveMinimapController.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PveMinimapController.PveMinimapController._sendMinimapBorders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveMinimapController.PveMinimapController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PveMinimapController.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PveMinimapController.PveMinimapController._sendZoomUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveMinimapController.PveMinimapController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PveMinimapController.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PveMinimapController.PveMinimapController.set_minimapData

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PveMinimapController.PveMinimapController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PveMinimapController.py", 
    "first_line": 11, 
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

- PveMinimapController.DynamicScriptComponent — DECLARES_METHOD → PveMinimapController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- PveMinimapController.DynamicScriptComponent — DECLARES_METHOD → PveMinimapController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- PveMinimapController.DynamicScriptComponent — DECLARES_METHOD → PveMinimapController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- PveMinimapController.DynamicScriptComponent — DECLARES_METHOD → PveMinimapController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- PveMinimapController.DynamicScriptComponent — DECLARES_PROPERTY → PveMinimapController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- PveMinimapController.DynamicScriptComponent — DECLARES_PROPERTY → PveMinimapController.DynamicScriptComponent._isValid (Runtime property descriptor)
- PveMinimapController.DynamicScriptComponent — DECLARES_PROPERTY → PveMinimapController.DynamicScriptComponent.keyName (Runtime property descriptor)
- PveMinimapController.DynamicScriptComponent — DECLARES_PROPERTY → PveMinimapController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- PveMinimapController.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PveMinimapController.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- PveMinimapController.PveMinimapController — DECLARES_METHOD → PveMinimapController.PveMinimapController._onAvatarReady (Runtime class dictionary)
- PveMinimapController.PveMinimapController — DECLARES_METHOD → PveMinimapController.PveMinimapController._sendMinimapBorders (Runtime class dictionary)
- PveMinimapController.PveMinimapController — DECLARES_METHOD → PveMinimapController.PveMinimapController._sendZoomUpdated (Runtime class dictionary)
- PveMinimapController.PveMinimapController — DECLARES_METHOD → PveMinimapController.PveMinimapController.set_minimapData (Runtime class dictionary)
- PveMinimapController.PveMinimapController — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PveMinimapController — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:31Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
