# frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject runtime API

- Module: frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:09Z
- Symbols: 231
- Resources: 0

## Runtime symbols

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleAbility", 
    "BigWorld", 
    "FrontlineRespawnAmmunitionPanelInject", 
    "IBattleSessionProvider", 
    "IEpicBattleMetaGameController", 
    "IFrontlineRespawnView", 
    "IGuiItemsFactory", 
    "IRespawnView", 
    "InjectComponentAdaptor", 
    "RespawnAmmunitionPanelInject", 
    "RespawnAmmunitionPanelView", 
    "Sounds", 
    "VehicleBuilder", 
    "absolute_import", 
    "dependency", 
    "hasAliveInject", 
    "playSound"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_BattleAbility__epicMetaGameCtrl", 
    "_getAltPrice", 
    "_level", 
    "_unlocked", 
    "fullDescription", 
    "getInstalledVehicles", 
    "getSubTypeName", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "itemTypeName", 
    "level", 
    "mayInstall", 
    "mayPurchase", 
    "setLevel", 
    "shortDescription", 
    "shortFilterAlert", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.Equipment"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buyPrice", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.getSubTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIndex", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.shortFilterAlert

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.FrontlineRespawnAmmunitionPanelInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FrontlineRespawnAmmunitionPanelInject__epicController", 
    "_updateGuiVehicle"
  ], 
  "bases": [
    "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
    "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.FrontlineRespawnAmmunitionPanelInject._updateGuiVehicle

- Kind: method
- Signature: (self, vehicleInfo, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.FrontlineRespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleInfo", 
      "setupIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_inject.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider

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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController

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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "setLaneState", 
    "setRespawnInfo", 
    "setSelectedLane", 
    "setSelectedPoint"
  ], 
  "bases": [
    "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView.setLaneState

- Kind: method
- Signature: (self, laneID, enabled, blockedText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "laneID", 
      "enabled", 
      "blockedText"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView.setRespawnInfo

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView.setSelectedLane

- Kind: method
- Signature: (self, laneId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "laneId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView.setSelectedPoint

- Kind: method
- Signature: (self, pointId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "hide", 
    "setBattleCtx", 
    "setLimits", 
    "setRespawnInfoExt", 
    "show", 
    "start", 
    "updateTimer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.setBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.setLimits

- Kind: method
- Signature: (self, respawnLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.setRespawnInfoExt

- Kind: method
- Signature: (self, vehInfo, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInfo", 
      "setupIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "selectedID", 
      "vehs", 
      "cooldowns", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.start

- Kind: method
- Signature: (self, vehs, isLimited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehs", 
      "isLimited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.updateTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "vehs", 
      "cooldowns", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/base_respawn_ctrl.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RespawnAmmunitionPanelInject__itemsFactory", 
    "_RespawnAmmunitionPanelInject__needVehicleInvalidation", 
    "_RespawnAmmunitionPanelInject__onSwitchLayout", 
    "_RespawnAmmunitionPanelInject__sessionProvider", 
    "_addInjectContentListeners", 
    "_makeInjectView", 
    "_onPopulate", 
    "_removeInjectContentListeners", 
    "_updateGuiVehicle", 
    "_vehicle", 
    "hide", 
    "setRespawnInfoExt", 
    "show"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._RespawnAmmunitionPanelInject__needVehicleInvalidation

- Kind: method
- Signature: (self, vehicleInfo, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleInfo", 
      "setupIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_inject.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._RespawnAmmunitionPanelInject__onSwitchLayout

- Kind: method
- Signature: (self, vehCD, groupID, layoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehCD", 
      "groupID", 
      "layoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_inject.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_inject.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._makeInjectView

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_inject.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_inject.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_inject.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._updateGuiVehicle

- Kind: method
- Signature: (self, vehicleInfo, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleInfo", 
      "setupIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_inject.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_inject.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject.setRespawnInfoExt

- Kind: method
- Signature: (injectAdapor, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "injectAdapor"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "selectedID", 
      "vehs", 
      "cooldowns", 
      "limits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_inject.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_RespawnAmmunitionPanelView__addListeners", 
    "_RespawnAmmunitionPanelView__ammunitionPanel", 
    "_RespawnAmmunitionPanelView__changeSetup", 
    "_RespawnAmmunitionPanelView__eventManager", 
    "_RespawnAmmunitionPanelView__onChangeSetupByButton", 
    "_RespawnAmmunitionPanelView__onEscKeyDown", 
    "_RespawnAmmunitionPanelView__removeListeners", 
    "_RespawnAmmunitionPanelView__setVehicleData", 
    "_RespawnAmmunitionPanelView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "createContextMenu", 
    "createToolTip", 
    "onSwitchLayout", 
    "updateViewVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__changeSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hudGroupID", 
      "newLayoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onChangeSetupByButton

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onEscKeyDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__setVehicleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView.updateViewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "fullUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/impl/battle/battle_page/respawn_ammunition_panel_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView"
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "ENTER", 
    "ENTER_ELITE_VIEW", 
    "GAMEPLAY_SETUP_SWITCH", 
    "MODIFICATION_DESTROY", 
    "MODIFICATION_MOUNT", 
    "SETUP_SWITCH", 
    "STATE_PLACE", 
    "STATE_PLACE_PP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleBuilder__assertNotSet", 
    "_VehicleBuilder__getUnpackedPostProgressionActionCDs", 
    "_VehicleBuilder__itemsFactory", 
    "_VehicleBuilder__setExtData", 
    "_VehicleBuilder__setInvData", 
    "_VehicleBuilder__updateInvData", 
    "getResult", 
    "setAmmunitionSetups", 
    "setCrew", 
    "setModifiers", 
    "setPostProgressionState", 
    "setRoleSlot", 
    "setSettings", 
    "setShells", 
    "setStrCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder._VehicleBuilder__assertNotSet

- Kind: method
- Signature: (target, keys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "target", 
      "keys"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs

- Kind: method
- Signature: (self, packedCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder._VehicleBuilder__setExtData

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder._VehicleBuilder__setInvData

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder._VehicleBuilder__updateInvData

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.getResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setAmmunitionSetups

- Kind: method
- Signature: (self, vehSetups, setupIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehSetups", 
      "setupIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setCrew

- Kind: method
- Signature: (self, crewCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crewCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setModifiers

- Kind: method
- Signature: (self, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifiers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setPostProgressionState

- Kind: method
- Signature: (self, vehPostProgression, disabledSwitchGroupIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehPostProgression", 
      "disabledSwitchGroupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setRoleSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setShells

- Kind: method
- Signature: (self, strCD, vehSetups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "strCD", 
      "vehSetups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setStrCD

- Kind: method
- Signature: (self, strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "strCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/gui_vehicle_builder.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.hasAliveInject

- Kind: function
- Signature: (deadUnexpected=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "deadUnexpected"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/sounds.py", 
    "first_line": 7, 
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

- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility._getAltPrice (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.getInstalledVehicles (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.getSubTypeName (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.isInOtherLayout (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.isInSetup (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.isInstalled (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.mayInstall (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.mayPurchase (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.setLevel (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.fullDescription (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.itemTypeName (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.level (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.shortDescription (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.shortFilterAlert (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility.userType (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.BattleAbility — INHERITS → gui.shared.gui_items.artefacts.Equipment (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.FrontlineRespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.FrontlineRespawnAmmunitionPanelInject._updateGuiVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.FrontlineRespawnAmmunitionPanelInject — INHERITS → frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.FrontlineRespawnAmmunitionPanelInject — INHERITS → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView.setLaneState (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView.setRespawnInfo (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView.setSelectedLane (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView.setSelectedPoint (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IFrontlineRespawnView — INHERITS → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.clear (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createBadge (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createShell (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createTankman (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.hide (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.setBattleCtx (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.setLimits (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.setRespawnInfoExt (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.show (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.start (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView.updateTimer (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.IRespawnView — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._dispose (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._populate (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor._injectView (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._RespawnAmmunitionPanelInject__needVehicleInvalidation (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._RespawnAmmunitionPanelInject__onSwitchLayout (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._addInjectContentListeners (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._makeInjectView (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._onPopulate (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._removeInjectContentListeners (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject._updateGuiVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject.hide (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject.setRespawnInfoExt (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject.show (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — INHERITS → frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelInject — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__addListeners (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__changeSetup (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onChangeSetupByButton (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__onEscKeyDown (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__removeListeners (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._RespawnAmmunitionPanelView__setVehicleData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._finalize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._initialize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._onLoaded (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView._onLoading (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView.createToolTip (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView.updateViewVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — DECLARES_PROPERTY → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView.viewModel (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.RespawnAmmunitionPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.Sounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder._VehicleBuilder__assertNotSet (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder._VehicleBuilder__getUnpackedPostProgressionActionCDs (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder._VehicleBuilder__setExtData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder._VehicleBuilder__setInvData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder._VehicleBuilder__updateInvData (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.getResult (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setAmmunitionSetups (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setCrew (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setModifiers (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setPostProgressionState (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setRoleSlot (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setSettings (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setShells (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — DECLARES_METHOD → frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder.setStrCD (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject.VehicleBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.impl.battle.battle_page.respawn_ammunition_panel_inject — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:09Z | runtime_introspection | Read-only REPL inventory: 231 symbols and 233 relationships.
