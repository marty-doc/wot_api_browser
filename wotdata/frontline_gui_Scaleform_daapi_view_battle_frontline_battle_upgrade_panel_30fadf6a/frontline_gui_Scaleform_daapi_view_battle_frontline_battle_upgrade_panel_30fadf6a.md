# frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:44Z
- Symbols: 182
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "FL_BATTLE_UPGRADE_PANEL_SOUND_EVENTS", 
    "FrontlineBattleUpgradePanel", 
    "FrontlineBattleUpgradePanelMeta", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IEpicBattleMetaGameController", 
    "R", 
    "UpgradeProhibitionReason", 
    "WWISE", 
    "_AttentionEffectPlayer", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getHotKeyInfoListByIndex", 
    "getReserveIconPath", 
    "i18n", 
    "isPlayerAvatar", 
    "randomReservesEvents", 
    "vehicles"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.CTRL_MODE_NAME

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FL_BATTLE_UPGRADE_PANEL_SOUND_EVENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ON_SELECT", 
    "ON_SELECT_STACK_RESERVE", 
    "UPGRADE_PANEL_HIDE", 
    "UPGRADE_PANEL_SHOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_FrontlineBattleUpgradePanel__FIRST_OFFER_INDEX", 
    "_FrontlineBattleUpgradePanel__PROHIBITED_CAMERA_MODE", 
    "_FrontlineBattleUpgradePanel__SECOND_OFFER_INDEX", 
    "_FrontlineBattleUpgradePanel__TIME_WAITING_MESSAGE", 
    "_FrontlineBattleUpgradePanel__attentionEffect", 
    "_FrontlineBattleUpgradePanel__canSelect", 
    "_FrontlineBattleUpgradePanel__canShowNextTime", 
    "_FrontlineBattleUpgradePanel__cooldownID", 
    "_FrontlineBattleUpgradePanel__disablePanel", 
    "_FrontlineBattleUpgradePanel__enablePanel", 
    "_FrontlineBattleUpgradePanel__epicController", 
    "_FrontlineBattleUpgradePanel__getDescription", 
    "_FrontlineBattleUpgradePanel__getEquipmentByIntCD", 
    "_FrontlineBattleUpgradePanel__getInstalledEquipments", 
    "_FrontlineBattleUpgradePanel__getNumberName", 
    "_FrontlineBattleUpgradePanel__getR", 
    "_FrontlineBattleUpgradePanel__getReserveInfo", 
    "_FrontlineBattleUpgradePanel__getShortDescription", 
    "_FrontlineBattleUpgradePanel__hasInstalledStackReserve", 
    "_FrontlineBattleUpgradePanel__hasOffer", 
    "_FrontlineBattleUpgradePanel__hidePanel", 
    "_FrontlineBattleUpgradePanel__isInGameMessage", 
    "_FrontlineBattleUpgradePanel__isQueueEmpty", 
    "_FrontlineBattleUpgradePanel__isReserveInstalled", 
    "_FrontlineBattleUpgradePanel__lastStatus", 
    "_FrontlineBattleUpgradePanel__offer", 
    "_FrontlineBattleUpgradePanel__onCameraChanged", 
    "_FrontlineBattleUpgradePanel__onShowReservePanel", 
    "_FrontlineBattleUpgradePanel__onTimeWarpStart", 
    "_FrontlineBattleUpgradePanel__onUpdateReservePanel", 
    "_FrontlineBattleUpgradePanel__selectedReserve", 
    "_FrontlineBattleUpgradePanel__sessionProvider", 
    "_FrontlineBattleUpgradePanel__setCooldown", 
    "_FrontlineBattleUpgradePanel__show", 
    "_FrontlineBattleUpgradePanel__showCooldownID", 
    "_FrontlineBattleUpgradePanel__showPanel", 
    "_FrontlineBattleUpgradePanel__stopPreviousShowTimer", 
    "_FrontlineBattleUpgradePanel__stopPreviousTimer", 
    "_dispose", 
    "_populate", 
    "onSelectItem", 
    "setVisible"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleUpgradePanelMeta.FrontlineBattleUpgradePanelMeta", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__disablePanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__enablePanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getDescription

- Kind: method
- Signature: (self, firstEquipment, secondEquipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstEquipment", 
      "secondEquipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getEquipmentByIntCD

- Kind: method
- Signature: (intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getInstalledEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getNumberName

- Kind: method
- Signature: (self, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getR

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getReserveInfo

- Kind: method
- Signature: (self, equipment, level, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "equipment", 
      "level", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getShortDescription

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hasInstalledStackReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hasOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hidePanel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInGameMessage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__isQueueEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__isReserveInstalled

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraName", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onShowReservePanel

- Kind: method
- Signature: (self, offer, level, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "offer", 
      "level", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onTimeWarpStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onUpdateReservePanel

- Kind: method
- Signature: (self, cooldownTime, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cooldownTime", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__selectedReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__setCooldown

- Kind: method
- Signature: (self, cooldownTime, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cooldownTime", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__showPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__stopPreviousShowTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__stopPreviousTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel.onSelectItem

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel.setVisible

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_hideNotificationAnimS", 
    "as_setDataS", 
    "as_setVisibleS", 
    "as_showNotificationAnimS", 
    "as_showSelectAnimS", 
    "as_toggleAlertStateS", 
    "onSelectItem"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_hideNotificationAnimS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleUpgradePanelMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleUpgradePanelMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_setVisibleS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleUpgradePanelMeta.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_showNotificationAnimS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleUpgradePanelMeta.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_showSelectAnimS

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleUpgradePanelMeta.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_toggleAlertStateS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "alertText"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleUpgradePanelMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.onSelectItem

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleUpgradePanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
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
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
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
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "chatCommand", 
      "durationMS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chatCommands", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.UpgradeProhibitionReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMBATING", 
    "DROWNING", 
    "NOT_DROWN", 
    "OVERTURNED", 
    "SETTLING", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_AttentionEffectPlayer__UPGRADE_ATTENTION_TIME", 
    "_AttentionEffectPlayer__callbackID", 
    "_AttentionEffectPlayer__delayTime", 
    "_AttentionEffectPlayer__disposeTimer", 
    "_AttentionEffectPlayer__isPlaying", 
    "_AttentionEffectPlayer__onDelayFinished", 
    "_AttentionEffectPlayer__startTimer", 
    "_AttentionEffectPlayer__stopAnimation", 
    "_AttentionEffectPlayer__stopEffect", 
    "_AttentionEffectPlayer__viewRef", 
    "destroy", 
    "playSound", 
    "setVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__disposeTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__onDelayFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__startTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__stopAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__stopEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.playSound

- Kind: method
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.setVisible

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_upgrade_panel.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.getHotKeyInfoListByIndex

- Kind: function
- Signature: (index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.getReserveIconPath

- Kind: function
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.randomReservesEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FL_BATTLE_UPGRADE_PANEL_SOUND_EVENTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_hideNotificationAnimS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_setDataS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_setVisibleS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_showNotificationAnimS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_showSelectAnimS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.as_toggleAlertStateS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta.onSelectItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__disablePanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__enablePanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getEquipmentByIntCD (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getInstalledEquipments (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getNumberName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getR (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getReserveInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__getShortDescription (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hasInstalledStackReserve (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hasOffer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__hidePanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__isQueueEmpty (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__isReserveInstalled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onCameraChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onShowReservePanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onTimeWarpStart (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__onUpdateReservePanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__selectedReserve (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__setCooldown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__show (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__showPanel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__stopPreviousShowTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._FrontlineBattleUpgradePanel__stopPreviousTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel.onSelectItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel.setVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleUpgradePanelMeta.FrontlineBattleUpgradePanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.FrontlineBattleUpgradePanel — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel.UpgradeProhibitionReason — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__disposeTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__onDelayFinished (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__startTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__stopAnimation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer._AttentionEffectPlayer__stopEffect (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.destroy (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.playSound (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer.setVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel._AttentionEffectPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel — EXPOSES_RUNTIME_INSTANCE → ReservesEvents.ReservesEvents (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel — IMPORTS → BattleReplay (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel — IMPORTS → WWISE (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel — IMPORTS → helpers.i18n (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_upgrade_panel — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:44Z | runtime_introspection | Read-only REPL inventory: 182 symbols and 188 relationships.
