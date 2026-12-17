# grinch.cgf.missiles runtime API

- Module: grinch.cgf.missiles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:58Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### grinch.cgf.missiles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "CallbackDelayer", 
    "Dict", 
    "GrinchMissileLauncherComponent", 
    "LAUNCHER_CONTROLLER_COMPONENT_NAME", 
    "LOG_DEBUG", 
    "MissileLauncherStatuses", 
    "MissileLauncherSystem", 
    "Optional", 
    "absolute_import", 
    "getVehicleFromGO"
  ]
}

### grinch.cgf.missiles.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### grinch.cgf.missiles.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.missiles.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.missiles.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### grinch.cgf.missiles.GrinchMissileLauncherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "currentState", 
    "domain", 
    "editorTitle", 
    "setState", 
    "updateVisual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.missiles.GrinchMissileLauncherComponent.setState

- Kind: method
- Signature: (self, go, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.GrinchMissileLauncherComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/missiles.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.GrinchMissileLauncherComponent.updateVisual

- Kind: method
- Signature: (self, go, targetingComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.GrinchMissileLauncherComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "targetingComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/missiles.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.LAUNCHER_CONTROLLER_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.cgf.missiles.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.missiles.MissileLauncherStatuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CANCEL_PREPARING", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "SHOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.cgf.missiles.MissileLauncherSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Created", 
    "LauncherAccess", 
    "Reactions", 
    "Removed", 
    "_UPDATE_PERIOD", 
    "_getMissileLauncherCache", 
    "_onStateChanged", 
    "_processVehicleGOs", 
    "_removeFromMap", 
    "_unsubscribe", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.missiles.MissileLauncherSystem._getMissileLauncherCache

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/missiles.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.MissileLauncherSystem._onStateChanged

- Kind: method
- Signature: (self, vehicleID, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/missiles.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.MissileLauncherSystem._processVehicleGOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/missiles.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.MissileLauncherSystem._removeFromMap

- Kind: method
- Signature: (self, vehicleGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/missiles.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.MissileLauncherSystem._unsubscribe

- Kind: method
- Signature: (self, vehicleGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/missiles.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.MissileLauncherSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.missiles.MissileLauncherSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/missiles.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.missiles.getVehicleFromGO

- Kind: function
- Signature: (spaceID, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "spaceID", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/utils.py", 
    "first_line": 25, 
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

- grinch.cgf.missiles.CallbackDelayer — DECLARES_METHOD → grinch.cgf.missiles.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer — DECLARES_METHOD → grinch.cgf.missiles.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer — DECLARES_METHOD → grinch.cgf.missiles.CallbackDelayer.delayCallback (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer — DECLARES_METHOD → grinch.cgf.missiles.CallbackDelayer.destroy (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer — DECLARES_METHOD → grinch.cgf.missiles.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer — DECLARES_METHOD → grinch.cgf.missiles.CallbackDelayer.stopCallback (Runtime class dictionary)
- grinch.cgf.missiles.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- grinch.cgf.missiles.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- grinch.cgf.missiles.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- grinch.cgf.missiles.GrinchMissileLauncherComponent — DECLARES_METHOD → grinch.cgf.missiles.GrinchMissileLauncherComponent.setState (Runtime class dictionary)
- grinch.cgf.missiles.GrinchMissileLauncherComponent — DECLARES_METHOD → grinch.cgf.missiles.GrinchMissileLauncherComponent.updateVisual (Runtime class dictionary)
- grinch.cgf.missiles.GrinchMissileLauncherComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.missiles.MissileLauncherStatuses — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch.cgf.missiles.MissileLauncherSystem — DECLARES_METHOD → grinch.cgf.missiles.MissileLauncherSystem._getMissileLauncherCache (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem — DECLARES_METHOD → grinch.cgf.missiles.MissileLauncherSystem._onStateChanged (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem — DECLARES_METHOD → grinch.cgf.missiles.MissileLauncherSystem._processVehicleGOs (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem — DECLARES_METHOD → grinch.cgf.missiles.MissileLauncherSystem._removeFromMap (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem — DECLARES_METHOD → grinch.cgf.missiles.MissileLauncherSystem._unsubscribe (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem — DECLARES_METHOD → grinch.cgf.missiles.MissileLauncherSystem.update (Runtime class dictionary)
- grinch.cgf.missiles.MissileLauncherSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.missiles — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:58Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 21 relationships.
