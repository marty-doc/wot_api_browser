# gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:03Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "TimeInterval", 
    "VEHICLE_SIEGE_STATE", 
    "_ActionScriptUpdater", 
    "_ComponentUpdater", 
    "_DefaultSiegeComponent", 
    "_PythonUpdater", 
    "_ReplaySiegeComponent", 
    "_SiegeComponent", 
    "absolute_import", 
    "createSiegeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval._TimeInterval__invoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_startTick", 
    "_stopTick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_deviceState", 
    "_isSmooth", 
    "_parentObj", 
    "_siegeState", 
    "_startTick", 
    "_staticMode", 
    "_stopTick", 
    "_timeLeft", 
    "_totalTime", 
    "clear", 
    "set_staticMode", 
    "show", 
    "staticMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.set_staticMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.staticMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._DefaultSiegeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_finishTime", 
    "_startTick", 
    "_startTime", 
    "_stopTick", 
    "_tick", 
    "_timeInterval", 
    "_updateSnapshot", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._startTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._updateSnapshot

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ReplaySiegeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_clazz", 
    "_clearUpdater", 
    "_componentUpdater", 
    "_parentObj", 
    "_staticMode", 
    "clear", 
    "invalidate", 
    "set_staticMode", 
    "staticMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent._clearUpdater

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.invalidate

- Kind: method
- Signature: (self, totalTime, timeLeft, siegeState, deviceState, isSmooth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "totalTime", 
      "timeLeft", 
      "siegeState", 
      "deviceState", 
      "isSmooth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.set_staticMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.staticMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent"
}

### gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.createSiegeComponent

- Kind: function
- Signature: (siegeModeIndicator, isReplayPlaying)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "siegeModeIndicator", 
      "isReplayPlaying"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/legacy_mechanics/siege_component.py", 
    "first_line": 194, 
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

- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.isStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.TimeInterval — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ActionScriptUpdater — INHERITS → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.set_staticMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater.staticMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._DefaultSiegeComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._startTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._stopTick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater._updateSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._PythonUpdater — INHERITS → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ComponentUpdater (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._ReplaySiegeComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent._clearUpdater (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.set_staticMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent.staticMode (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component._SiegeComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:03Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 34 relationships.
