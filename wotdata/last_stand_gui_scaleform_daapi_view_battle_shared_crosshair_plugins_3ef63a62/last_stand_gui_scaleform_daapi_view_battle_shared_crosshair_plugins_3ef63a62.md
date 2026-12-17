# last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:05Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LSVehicleStatePlugin", 
    "VEHICLE_VIEW_STATE", 
    "VehicleStatePlugin", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.VEHICLE_VIEW_STATE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleStatePlugin__healthPercent", 
    "_VehicleStatePlugin__isPlayerVehicle", 
    "_VehicleStatePlugin__maxHealth", 
    "_VehicleStatePlugin__onGunReloadBoost", 
    "_VehicleStatePlugin__onPostMortemSwitched", 
    "_VehicleStatePlugin__onVehicleControlling", 
    "_VehicleStatePlugin__onVehicleFeedbackReceived", 
    "_VehicleStatePlugin__playerInfo", 
    "_VehicleStatePlugin__setHealth", 
    "_VehicleStatePlugin__setPlayerInfo", 
    "_VehicleStatePlugin__updateVehicleInfo", 
    "_onVehicleStateUpdated", 
    "_setMaxHealth", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onGunReloadBoost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "_", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setHealth

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "health"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setPlayerInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__updateVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._setMaxHealth

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/plugins.py", 
    "first_line": 1012, 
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

- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.LSVehicleStatePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_VIEW_STATE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VEHICLE_VIEW_STATE — INHERITS → gui.battle_control.battle_constants.VEHICLE_VIEW_STATE (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onGunReloadBoost (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__setPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._VehicleStatePlugin__updateVehicleInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin._setMaxHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins.VehicleStatePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:05Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
