# last_stand.gui.scaleform.daapi.view.battle.damage_panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.damage_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:41Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.damage_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DamagePanel", 
    "INVALIDATE_OP", 
    "LSDamagePanel", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_DamagePanel__CREW_BUFF_PLAYER_ID", 
    "_DamagePanel__changeVehicleSetting", 
    "_DamagePanel__getControllingVehicle", 
    "_DamagePanel__getStunDuration", 
    "_DamagePanel__onObserverVehicleChanged", 
    "_DamagePanel__onReplayPaused", 
    "_DamagePanel__onSettingsChanged", 
    "_DamagePanel__onVehicleControlling", 
    "_DamagePanel__onVehicleRemoved", 
    "_DamagePanel__setupAnimationPlayers", 
    "_DamagePanel__setupDevicesStates", 
    "_DamagePanel__updateMaxHealth", 
    "_DamagePanel__updateStunAnimations", 
    "_DamagePanel__updateStunSources", 
    "_changeSpeedoType", 
    "_dispose", 
    "_getConcurrentStatusManager", 
    "_onVehicleStateUpdated", 
    "_populate", 
    "_setAutoRotation", 
    "_switching", 
    "_updateAllySupport", 
    "_updateAoeInspire", 
    "_updateBerserker", 
    "_updateCrewBuff", 
    "_updateCrewDeactivated", 
    "_updateDebuff", 
    "_updateDestroyed", 
    "_updateDeviceState", 
    "_updateHealth", 
    "_updateHealthFromServer", 
    "_updateInspire", 
    "_updatePlayerInfo", 
    "_updateRepairPoint", 
    "_updateRepairTimesState", 
    "_updateRepairingDevice", 
    "_updateStun", 
    "_updateThunderStrike", 
    "clickToDeviceIcon", 
    "clickToFireIcon", 
    "clickToStunTimer", 
    "clickToTankmanIcon", 
    "getTooltipData", 
    "hideStatusImmediate", 
    "sessionProvider", 
    "settingsCore", 
    "showAll", 
    "updateVehicleParams", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DamagePanelMeta.DamagePanelMeta", 
    "gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__changeVehicleSetting

- Kind: method
- Signature: (self, tag, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "entityName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getControllingVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getStunDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onObserverVehicleChanged

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onReplayPaused

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleRemoved

- Kind: method
- Signature: (self, vId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupAnimationPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupDevicesStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateMaxHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunAnimations

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stunInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunSources

- Kind: method
- Signature: (self, stunID, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stunID", 
      "stunInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._changeSpeedoType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._getConcurrentStatusManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._setAutoRotation

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._switching

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAllySupport

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAoeInspire

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateBerserker

- Kind: method
- Signature: (self, berserkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "berserkerData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewBuff

- Kind: method
- Signature: (self, buffName, isActive, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "buffName", 
      "isActive", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewDeactivated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDebuff

- Kind: method
- Signature: (self, debuffInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "debuffInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDestroyed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDeviceState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealth

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "health"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealthFromServer

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "health"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateInspire

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updatePlayerInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairPoint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairTimesState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairingDevice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateStun

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stunInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateThunderStrike

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToDeviceIcon

- Kind: method
- Signature: (self, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToFireIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToStunTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToTankmanIcon

- Kind: method
- Signature: (self, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.getTooltipData

- Kind: method
- Signature: (self, entityName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.hideStatusImmediate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.showAll

- Kind: method
- Signature: (self, isShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isShow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehicleParams

- Kind: method
- Signature: (self, vehicle, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_panel.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.INVALIDATE_OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_panel.py", 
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

- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__changeVehicleSetting (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getControllingVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__getStunDuration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onObserverVehicleChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onReplayPaused (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__onVehicleRemoved (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupAnimationPlayers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__setupDevicesStates (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateMaxHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunAnimations (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._DamagePanel__updateStunSources (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._changeSpeedoType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._getConcurrentStatusManager (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._setAutoRotation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._switching (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAllySupport (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateAoeInspire (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateBerserker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewBuff (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateCrewDeactivated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDebuff (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDestroyed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateDeviceState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateHealthFromServer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateInspire (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updatePlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairPoint (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairTimesState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateRepairingDevice (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateStun (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel._updateThunderStrike (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToDeviceIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToFireIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToStunTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.clickToTankmanIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.getTooltipData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.hideStatusImmediate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.showAll (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehicleParams (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — INHERITS → gui.Scaleform.daapi.view.meta.DamagePanelMeta.DamagePanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.DamagePanel — INHERITS → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.INVALIDATE_OP — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel.updateVehiclesInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_panel.LSDamagePanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:41Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 52 relationships.
