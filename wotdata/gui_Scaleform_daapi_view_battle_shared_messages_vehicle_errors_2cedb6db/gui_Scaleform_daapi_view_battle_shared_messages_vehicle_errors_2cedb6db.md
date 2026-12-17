# gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:11Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LOG_DEBUG", 
    "VehicleErrorMessages", 
    "absolute_import", 
    "fading_messages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.LOG_DEBUG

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

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehicleErrorMessages__onCrosshairLayoutChanged", 
    "_VehicleErrorMessages__onShowVehicleErrorByKey", 
    "_addGameListeners", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_errors.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_errors.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_errors.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_errors.py", 
    "first_line": 31, 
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

- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors — IMPORTS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:11Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
