# GrinchTargetLockingComponent runtime API

- Module: GrinchTargetLockingComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:35Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### GrinchTargetLockingComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "DynamicScriptComponent", 
    "Event", 
    "GrinchTargetLockingComponent", 
    "NULL_ENTITY_ID", 
    "Union", 
    "VEHICLE_MARKER_UPDATE_TIME", 
    "absolute_import"
  ]
}

### GrinchTargetLockingComponent.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### GrinchTargetLockingComponent.DynamicScriptComponent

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

### GrinchTargetLockingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent", 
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

### GrinchTargetLockingComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

### GrinchTargetLockingComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

### GrinchTargetLockingComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent", 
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

### GrinchTargetLockingComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

### GrinchTargetLockingComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent", 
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

### GrinchTargetLockingComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent", 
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

### GrinchTargetLockingComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

### GrinchTargetLockingComponent.Event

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

### GrinchTargetLockingComponent.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.Event", 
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

### GrinchTargetLockingComponent.GrinchTargetLockingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_CHECK_STATUS_TICK", 
    "_GrinchTargetLockingComponent__initDelayer", 
    "_GrinchTargetLockingComponent__isVehicleVisible", 
    "_checkDelayStatus", 
    "_enableCanShoot", 
    "_onAvatarReady", 
    "_updateHUDInfo", 
    "canShoot", 
    "onDestroy", 
    "setTargetVehicleID", 
    "updateDelayStatus"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._GrinchTargetLockingComponent__initDelayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchTargetLockingComponent.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._GrinchTargetLockingComponent__isVehicleVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchTargetLockingComponent.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._checkDelayStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchTargetLockingComponent.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._enableCanShoot

- Kind: method
- Signature: (self, vehicleIDToLock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIDToLock"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchTargetLockingComponent.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchTargetLockingComponent.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._updateHUDInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "time", 
      "currentVehicleID", 
      "previousVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0", 
      "0", 
      "0"
    ], 
    "filename": "grinch/scripts/client/GrinchTargetLockingComponent.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchTargetLockingComponent.GrinchTargetLockingComponent.canShoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchTargetLockingComponent.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchTargetLockingComponent.GrinchTargetLockingComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchTargetLockingComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchTargetLockingComponent.GrinchTargetLockingComponent.setTargetVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetVehicleID", 
      "forceUpdate", 
      "skipUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "grinch/scripts/client/GrinchTargetLockingComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchTargetLockingComponent.GrinchTargetLockingComponent.updateDelayStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchTargetLockingComponent.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### GrinchTargetLockingComponent.NULL_ENTITY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### GrinchTargetLockingComponent.VEHICLE_MARKER_UPDATE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GrinchTargetLockingComponent.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchTargetLockingComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchTargetLockingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchTargetLockingComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchTargetLockingComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchTargetLockingComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchTargetLockingComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchTargetLockingComponent.DynamicScriptComponent — DECLARES_METHOD → GrinchTargetLockingComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchTargetLockingComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchTargetLockingComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchTargetLockingComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchTargetLockingComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchTargetLockingComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchTargetLockingComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchTargetLockingComponent.DynamicScriptComponent — DECLARES_PROPERTY → GrinchTargetLockingComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchTargetLockingComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchTargetLockingComponent.Event — DECLARES_METHOD → GrinchTargetLockingComponent.Event.clear (Runtime class dictionary)
- GrinchTargetLockingComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — DECLARES_METHOD → GrinchTargetLockingComponent.GrinchTargetLockingComponent._GrinchTargetLockingComponent__initDelayer (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — DECLARES_METHOD → GrinchTargetLockingComponent.GrinchTargetLockingComponent._GrinchTargetLockingComponent__isVehicleVisible (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — DECLARES_METHOD → GrinchTargetLockingComponent.GrinchTargetLockingComponent._checkDelayStatus (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — DECLARES_METHOD → GrinchTargetLockingComponent.GrinchTargetLockingComponent._enableCanShoot (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — DECLARES_METHOD → GrinchTargetLockingComponent.GrinchTargetLockingComponent._onAvatarReady (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — DECLARES_METHOD → GrinchTargetLockingComponent.GrinchTargetLockingComponent._updateHUDInfo (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — DECLARES_METHOD → GrinchTargetLockingComponent.GrinchTargetLockingComponent.canShoot (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — DECLARES_METHOD → GrinchTargetLockingComponent.GrinchTargetLockingComponent.onDestroy (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — DECLARES_METHOD → GrinchTargetLockingComponent.GrinchTargetLockingComponent.setTargetVehicleID (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — DECLARES_METHOD → GrinchTargetLockingComponent.GrinchTargetLockingComponent.updateDelayStatus (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchTargetLockingComponent — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:35Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 24 relationships.
