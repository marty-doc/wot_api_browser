# last_stand.gui.scaleform.daapi.view.battle.damage_log_panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.damage_log_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:40Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ATTACK_REASON", 
    "DamageLogPanel", 
    "IBattleSessionProvider", 
    "LSDamageLogPanel", 
    "LSExtendedDamageActionVOBuilder", 
    "LSExtendedReceivedDamageActionVOBuilder", 
    "LSReceivedHitVehicleVOBuilder", 
    "LSVehicleVOBuilder", 
    "R", 
    "_ActionImgVOBuilder", 
    "_AssistActionImgVOBuilder", 
    "_CriticalHitValueVOBuilder", 
    "_CritsShellVOBuilder", 
    "_DAMAGE_VALUE_VO_BUILDER", 
    "_DamageActionImgVOBuilder", 
    "_DamageShellVOBuilder", 
    "_EMPTY_SHELL_VO_BUILDER", 
    "_ETYPE", 
    "_IMAGES", 
    "_LSLogViewComponent", 
    "_LS_ETYPE_TO_RECORD_VO_BUILDER", 
    "_LS_IMAGES", 
    "_LS_VEHICLE_CLASS_TAGS_ICONS", 
    "_LogRecordVOBuilder", 
    "_LogViewComponent", 
    "_ReceivedHitVehicleVOBuilder", 
    "_ShellModeImgVOBuilder", 
    "_ShellVOBuilder", 
    "_VehicleVOBuilder", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getVehicleRole", 
    "viewvalues"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_DamageLogPanel__handleShowFullStats", 
    "_DamageLogPanel__isDamageSettingEnabled", 
    "_DamageLogPanel__onWinnerScreen", 
    "_addToBottomLog", 
    "_addToTopLog", 
    "_dispose", 
    "_handleHideCursor", 
    "_handleShowCursor", 
    "_handleShowExtendedInfo", 
    "_invalidateContent", 
    "_invalidateLogs", 
    "_invalidatePanelVisibility", 
    "_invalidateTotalDamages", 
    "_onEfficiencyReceived", 
    "_onPersonalEfficiencyLogSynced", 
    "_onPostMortemSwitched", 
    "_onSettingsChanged", 
    "_onTotalEfficiencyUpdated", 
    "_onVehicleControlling", 
    "_populate", 
    "_setSettings", 
    "_setTotalValue", 
    "_updateBottomLog", 
    "_updateTopLog", 
    "_updateTotalAssistValue", 
    "_updateTotalBlockedDamageValue", 
    "_updateTotalDamageValue", 
    "_updateTotalStunValue", 
    "isSwitchToVehicle", 
    "lobbyContext", 
    "sessionProvider", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleDamageLogPanelMeta.BattleDamageLogPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__handleShowFullStats

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__isDamageSettingEnabled

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__onWinnerScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._addToBottomLog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "value", 
      "actionTypeImg", 
      "vehicleTypeImg", 
      "vehicleName", 
      "shellTypeStr", 
      "shellTypeBG", 
      "shellModeImg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._addToTopLog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "value", 
      "actionTypeImg", 
      "vehicleTypeImg", 
      "vehicleName", 
      "shellTypeStr", 
      "shellTypeBG", 
      "shellModeImg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleHideCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleShowCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleShowExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateLogs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 975, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidatePanelVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateTotalDamages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onEfficiencyReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onPersonalEfficiencyLogSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onTotalEfficiencyUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._setSettings

- Kind: method
- Signature: (self, isVisible, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "isColorBlind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._setTotalValue

- Kind: method
- Signature: (self, etype, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "etype", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateBottomLog

- Kind: method
- Signature: (self, isVisible, isShortMode, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isVisible", 
      "isShortMode", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTopLog

- Kind: method
- Signature: (self, isVisible, isShortMode, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isVisible", 
      "isShortMode", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalAssistValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalBlockedDamageValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalDamageValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalStunValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel.isSwitchToVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onVehicleControlling"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel._onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_log_panel.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT_DAMAGE_ICON", 
    "LS_ATTACK_REASON_TO_ICON", 
    "_getIcon", 
    "_getImage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder._getIcon

- Kind: method
- Signature: (cls, reasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "reasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_log_panel.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder._getImage

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_log_panel.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedReceivedDamageActionVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DEFAULT_DAMAGE_ICON", 
    "LS_ATTACK_REASON_TO_ICON"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_populateVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder._populateVO

- Kind: method
- Signature: (self, vehicleVO, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleVO", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_log_panel.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_populateVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder._populateVO

- Kind: method
- Signature: (self, vehicleVO, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleVO", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_log_panel.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getImage", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder._getImage

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getImage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder._getImage

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder._getValue

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DAMAGE_VALUE_VO_BUILDER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_DamageActionImgVOBuilder__airstrikeIcon", 
    "_DamageActionImgVOBuilder__airstrikeZoneIcon", 
    "_DamageActionImgVOBuilder__artilleryIcon", 
    "_DamageActionImgVOBuilder__battleshipIcon", 
    "_DamageActionImgVOBuilder__berserkerIcon", 
    "_DamageActionImgVOBuilder__clingBranderDmgIcon", 
    "_DamageActionImgVOBuilder__corrodingShotDmgIcon", 
    "_DamageActionImgVOBuilder__deathZoneIcon", 
    "_DamageActionImgVOBuilder__destroyerIcon", 
    "_DamageActionImgVOBuilder__fireCircleDmgIcon", 
    "_DamageActionImgVOBuilder__fireIcon", 
    "_DamageActionImgVOBuilder__heRocketIcon", 
    "_DamageActionImgVOBuilder__mineFieldIcon", 
    "_DamageActionImgVOBuilder__ramIcon", 
    "_DamageActionImgVOBuilder__shotIcon", 
    "_DamageActionImgVOBuilder__smokeDmgIcon", 
    "_DamageActionImgVOBuilder__spawnBotDmgIcon", 
    "_DamageActionImgVOBuilder__thunderStrikeIcon", 
    "_DamageActionImgVOBuilder__wcIcon", 
    "_getImage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder._getImage

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._EMPTY_SHELL_VO_BUILDER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder"
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ETYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "BLOCKED_DAMAGE", 
    "DAMAGE", 
    "RECEIVED_CRITICAL_HITS", 
    "RECEIVED_DAMAGE", 
    "STUN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._IMAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "DAMAGELOG_AIRSTRIKE_ENEMY_16X16", 
    "DAMAGELOG_AIRSTRIKE_EQ_16X16", 
    "DAMAGELOG_AIRSTRIKE_EQ_ENEMY_16X16", 
    "DAMAGELOG_ARTILLERY_16X16", 
    "DAMAGELOG_ARTILLERY_ENEMY_16X16", 
    "DAMAGELOG_ARTILLERY_EQ_16X16", 
    "DAMAGELOG_ARTILLERY_EQ_ENEMY_16X16", 
    "DAMAGELOG_ASSIST_16X16", 
    "DAMAGELOG_BERSERKER_16X16", 
    "DAMAGELOG_BURN_ENEMY_16X16", 
    "DAMAGELOG_BUSTLE_FEED_16X16", 
    "DAMAGELOG_BY_MINE_FIELD_16X16", 
    "DAMAGELOG_CLING_BRANDER_16X16", 
    "DAMAGELOG_CLING_BRANDER_ENEMY_16X16", 
    "DAMAGELOG_COORDINATE_16X16", 
    "DAMAGELOG_CORRODING_SHOT_16X16", 
    "DAMAGELOG_CORRODING_SHOT_ENEMY_16X16", 
    "DAMAGELOG_CORROSION_16X16", 
    "DAMAGELOG_CRITICAL_16X16", 
    "DAMAGELOG_CRITICAL_ENEMY_16X16", 
    "DAMAGELOG_DAMAGE_16X16", 
    "DAMAGELOG_DAMAGE_DETAIL", 
    "DAMAGELOG_DAMAGE_ENEMY_16X16", 
    "DAMAGELOG_DAMAGE_TOTAL", 
    "DAMAGELOG_DISCOVER_16X16", 
    "DAMAGELOG_DMG_BY_SMOKE_16X16", 
    "DAMAGELOG_DMG_BY_SPAWNED_BOT_16X16", 
    "DAMAGELOG_FIRE_16X16", 
    "DAMAGELOG_FIRE_CIRCLE_16X16", 
    "DAMAGELOG_FIRE_CIRCLE_ENEMY_16X16", 
    "DAMAGELOG_FORT_ARTILLERY_16X16", 
    "DAMAGELOG_HE_ROCKET_16X16", 
    "DAMAGELOG_HE_ROCKET_ENEMY_16X16", 
    "DAMAGELOG_ICON_WORLD_COLLISION", 
    "DAMAGELOG_IMMOBILIZED_16X16", 
    "DAMAGELOG_KILL_16X16", 
    "DAMAGELOG_MINE_FIELD_16X16", 
    "DAMAGELOG_RAM_16X16", 
    "DAMAGELOG_RAM_ENEMY_16X16", 
    "DAMAGELOG_REFLECT_16X16", 
    "DAMAGELOG_SHELL_SWITCHER_ALT_16X16", 
    "DAMAGELOG_SHELL_SWITCHER_DEF_16X16", 
    "DAMAGELOG_STATIC_DEATH_ZONE_16X16", 
    "DAMAGELOG_STUN_16X16", 
    "DAMAGELOG_THUNDER_STRIKE_16X16", 
    "DAMAGELOG_THUNDER_STRIKE_ENEMY_16X16", 
    "DAMAGELOG_YOUR_SPAWNED_BOT_DMG_16X16", 
    "DAMAGE_LOG_DETAIL_NO_BORDER", 
    "DAMAGE_LOG_DETAIL_TOP", 
    "WHITE_ICON_AT_SPG_16X16", 
    "WHITE_ICON_AT_SPG_ELITE_16X16", 
    "WHITE_ICON_BOSS_16X16", 
    "WHITE_ICON_BUNKER_16X16", 
    "WHITE_ICON_HEAVYTANK_16X16", 
    "WHITE_ICON_HEAVYTANK_ELITE_16X16", 
    "WHITE_ICON_LIGHTTANK_16X16", 
    "WHITE_ICON_LIGHTTANK_ELITE_16X16", 
    "WHITE_ICON_MEDIUM_TANK_16X16", 
    "WHITE_ICON_MEDIUM_TANK_ELITE_16X16", 
    "WHITE_ICON_SPG_16X16", 
    "WHITE_ICON_SPG_ELITE_16X16"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildLogMessageVO", 
    "sessionProvider", 
    "updateViewMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent._buildLogMessageVO

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_log_panel.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent.updateViewMode

- Kind: method
- Signature: (self, viewMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/damage_log_panel.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LS_IMAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "LS_DAMAGELOG_ALPHA_16X16", 
    "LS_DAMAGELOG_ARCHER_16X16", 
    "LS_DAMAGELOG_BASTION_16X16", 
    "LS_DAMAGELOG_BOMBER_16X16", 
    "LS_DAMAGELOG_BOMBER_ALPHA_16X16", 
    "LS_DAMAGELOG_BOSS_16X16", 
    "LS_DAMAGELOG_CATCHER_16X16", 
    "LS_DAMAGELOG_CHARGER_16X16", 
    "LS_DAMAGELOG_DETONATOR_16X16", 
    "LS_DAMAGELOG_HUNTER_16X16", 
    "LS_DAMAGELOG_OBELISK_16X16", 
    "LS_DAMAGELOG_RIPPER_16X16", 
    "LS_DAMAGELOG_RUNNER_16X16", 
    "LS_DAMAGELOG_SENTRY_16X16", 
    "LS_DAMAGELOG_TURRET_16X16"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_buildLogMessageVO", 
    "_getLogMessages", 
    "addToLog", 
    "clear", 
    "dispose", 
    "initialize", 
    "invalidate", 
    "updateLog"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent._buildLogMessageVO

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent._getLogMessages

- Kind: method
- Signature: (self, contentMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contentMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.addToLog

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.initialize

- Kind: method
- Signature: (self, setListProxyMethod, addToListProxyMethod, efficiencyCtrl, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "setListProxyMethod", 
      "addToListProxyMethod", 
      "efficiencyCtrl", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.updateLog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "contentMask", 
      "viewMode", 
      "recordStyle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_populateVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder._populateVO

- Kind: method
- Signature: (self, vehicleVO, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleVO", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getShellModeImg", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder._getShellModeImg

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder._getShellTypeBg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder._getShellTypeStr

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_populateVO", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder._populateVO

- Kind: method
- Signature: (self, vehicleVO, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleVO", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.getVehicleRole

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

### last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.ATTACK_REASON — INHERITS → constants.ATTACK_REASON (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.ATTACK_REASON — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__handleShowFullStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__isDamageSettingEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._DamageLogPanel__onWinnerScreen (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._addToBottomLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._addToTopLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleHideCursor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleShowCursor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._handleShowExtendedInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateContent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateLogs (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidatePanelVisibility (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._invalidateTotalDamages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onEfficiencyReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onPersonalEfficiencyLogSynced (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onTotalEfficiencyUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._setSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._setTotalValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateBottomLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTopLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalAssistValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalBlockedDamageValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalDamageValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel._updateTotalStunValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel.isSwitchToVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.DamageLogPanel — INHERITS → gui.Scaleform.daapi.view.meta.BattleDamageLogPanelMeta.BattleDamageLogPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel._onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSDamageLogPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder._getIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder._getImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedReceivedDamageActionVOBuilder — INHERITS → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSExtendedDamageActionVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder._populateVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSReceivedHitVehicleVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder._populateVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel.LSVehicleVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder._getImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ActionImgVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder._getImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._AssistActionImgVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder._getValue (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CriticalHitValueVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._CritsShellVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder._getImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageActionImgVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._DamageShellVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ETYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._IMAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent._buildLogMessageVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent.updateViewMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LSLogViewComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LS_IMAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogRecordVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent._buildLogMessageVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent._getLogMessages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.addToLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.initialize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.invalidate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent.updateLog (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._LogViewComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder._populateVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ReceivedHitVehicleVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder._getShellModeImg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellModeImgVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder._getShellTypeBg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder._getShellTypeStr (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._ShellVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder._populateVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder.buildVO (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel._VehicleVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.damage_log_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:40Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 124 relationships.
