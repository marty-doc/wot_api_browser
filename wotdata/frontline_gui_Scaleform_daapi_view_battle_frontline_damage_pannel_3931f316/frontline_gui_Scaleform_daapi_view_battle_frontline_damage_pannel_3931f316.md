# frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:45Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BigWorld", 
    "DamagePanel", 
    "FrontlineDamagePanel", 
    "FrontlineDamagePanelMeta", 
    "absolute_import"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__changeVehicleSetting

- Kind: method
- Signature: (self, tag, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getControllingVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getStunDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onObserverVehicleChanged

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onReplayPaused

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleRemoved

- Kind: method
- Signature: (self, vId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupAnimationPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupDevicesStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateMaxHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunAnimations

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunSources

- Kind: method
- Signature: (self, stunID, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._changeSpeedoType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._getConcurrentStatusManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._setAutoRotation

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._switching

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAllySupport

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAoeInspire

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateBerserker

- Kind: method
- Signature: (self, berserkerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewBuff

- Kind: method
- Signature: (self, buffName, isActive, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewDeactivated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDebuff

- Kind: method
- Signature: (self, debuffInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDestroyed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDeviceState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealth

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealthFromServer

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateInspire

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updatePlayerInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairPoint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairTimesState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairingDevice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateStun

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateThunderStrike

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToDeviceIcon

- Kind: method
- Signature: (self, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToFireIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToStunTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToTankmanIcon

- Kind: method
- Signature: (self, entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.getTooltipData

- Kind: method
- Signature: (self, entityName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.hideStatusImmediate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.showAll

- Kind: method
- Signature: (self, isShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehicleParams

- Kind: method
- Signature: (self, vehicle, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_FrontlineDamagePanel__setGeneralBonus", 
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel", 
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._FrontlineDamagePanel__setGeneralBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newFactor", 
      "allyVehID", 
      "allyNewRank"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_damage_pannel.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_damage_pannel.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_damage_pannel.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setGeneralBonusS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta.as_setGeneralBonusS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineDamagePanelMeta.py", 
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

- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__changeVehicleSetting (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getControllingVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__getStunDuration (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onObserverVehicleChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onReplayPaused (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onSettingsChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleControlling (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__onVehicleRemoved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupAnimationPlayers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__setupDevicesStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateMaxHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunAnimations (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._DamagePanel__updateStunSources (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._changeSpeedoType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._getConcurrentStatusManager (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._onVehicleStateUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._setAutoRotation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._switching (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAllySupport (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateAoeInspire (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateBerserker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewBuff (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateCrewDeactivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDebuff (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDestroyed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateDeviceState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateHealthFromServer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateInspire (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updatePlayerInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairPoint (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairTimesState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateRepairingDevice (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateStun (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel._updateThunderStrike (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToDeviceIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToFireIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToStunTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.clickToTankmanIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.getTooltipData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.hideStatusImmediate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.showAll (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehicleParams (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — INHERITS → gui.Scaleform.daapi.view.meta.DamagePanelMeta.DamagePanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.DamagePanel — INHERITS → gui.battle_control.controllers.prebattle_setups_ctrl.IPrebattleSetupsListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta.as_setGeneralBonusS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._FrontlineDamagePanel__setGeneralBonus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineDamagePanelMeta.FrontlineDamagePanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel.FrontlineDamagePanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_panel.DamagePanel (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_damage_pannel — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:45Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 57 relationships.
