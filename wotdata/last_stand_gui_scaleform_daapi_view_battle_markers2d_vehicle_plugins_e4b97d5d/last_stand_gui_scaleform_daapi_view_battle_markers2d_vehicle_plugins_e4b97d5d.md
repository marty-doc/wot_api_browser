# last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:50Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "FEEDBACK_EVENT_ID", 
    "LSTeamInfoStatsComponent", 
    "LSVehicleMarkerPlugin", 
    "LS_OBELISK_ACTIVE_TIME", 
    "LS_OBELISK_VEH_MARKER", 
    "LS_ROLE_PREFIX", 
    "MARKER_HIT_EVENTS", 
    "PLAYERS_TEAM", 
    "R", 
    "RespawnableVehicleMarkerPlugin", 
    "VEHICLE_MARKER", 
    "absolute_import", 
    "backport", 
    "getVehicleRole"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.FEEDBACK_EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.FEEDBACK_EVENT_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_getValue", 
    "getAssist", 
    "getBlocked", 
    "getDamage", 
    "getInstance", 
    "getTeamHealth", 
    "getTeamSouls", 
    "onDestroy", 
    "set_assist", 
    "set_blocked", 
    "set_damage", 
    "set_teamHealth"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "data", 
      "vehicleID", 
      "default"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "0"
    ], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getAssist

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getBlocked

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getDamage

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getTeamHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getTeamSouls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_assist

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_blocked

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_damage

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_teamHealth

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoStatsComponent.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ICON_HIT_BLOCKED", 
    "IGNORE_FEEDBACKS", 
    "_LSVehicleMarkerPlugin__onVehicleBuffIconAdded", 
    "_LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged", 
    "_getActiveCommandTime", 
    "_getMarkerSymbol", 
    "_getVehicleClassTag", 
    "_getVehicleName", 
    "_hideVehicleMarker", 
    "_onClearObeliskMarker", 
    "_onVehicleFeedbackReceived", 
    "_restoreMarker", 
    "_setMarkerInitialState", 
    "fini", 
    "init", 
    "invalidateVehicleStatus", 
    "lsBattleGuiCtrl", 
    "vehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleBuffIconAdded

- Kind: method
- Signature: (self, vehicleId, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged

- Kind: method
- Signature: (self, vehicleID, isInvulnerable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isInvulnerable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getActiveCommandTime

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getMarkerSymbol

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getVehicleClassTag

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getVehicleName

- Kind: method
- Signature: (self, nameParts, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nameParts", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._hideVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._onClearObeliskMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._restoreMarker

- Kind: method
- Signature: (self, marker, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "marker", 
      "vProxy", 
      "vInfo", 
      "guiProps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._setMarkerInitialState

- Kind: method
- Signature: (self, marker, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.vehicleStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LS_OBELISK_ACTIVE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LS_OBELISK_VEH_MARKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LS_ROLE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.PLAYERS_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_restoreMarker", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin._restoreMarker

- Kind: method
- Signature: (self, marker, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "marker", 
      "vProxy", 
      "vInfo", 
      "guiProps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.VEHICLE_MARKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.getVehicleRole

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_vehicle_role_helper.py", 
    "first_line": 9, 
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

- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.FEEDBACK_EVENT_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.FEEDBACK_EVENT_ID — INHERITS → gui.battle_control.battle_constants.FEEDBACK_EVENT_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent._getValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getAssist (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getBlocked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getDamage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getTeamHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.getTeamSouls (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_assist (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_blocked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_damage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent.set_teamHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSTeamInfoStatsComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleBuffIconAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getActiveCommandTime (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getVehicleClassTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._getVehicleName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._onClearObeliskMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin._setMarkerInitialState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin.vehicleStats (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.LSVehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.vehicle_plugins — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:50Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 39 relationships.
