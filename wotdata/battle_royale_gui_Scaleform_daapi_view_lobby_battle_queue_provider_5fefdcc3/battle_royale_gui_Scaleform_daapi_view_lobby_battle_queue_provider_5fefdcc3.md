# battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider runtime API

- Module: battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:13Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleRoyaleQueueProvider", 
    "BattleRoyaleSubMode", 
    "BattleType", 
    "IBattleRoyaleController", 
    "R", 
    "RandomQueueProvider", 
    "_SUBMODE_ID_TO_BATTLE_TYPE", 
    "absolute_import", 
    "backport", 
    "constants", 
    "dependency", 
    "prb_getters"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleRoyaleQueueProvider__battleRoyaleController", 
    "getAdditionalParams", 
    "getIconPath", 
    "getLayoutStr", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getAdditionalParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/battle_queue_provider.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getIconPath

- Kind: method
- Signature: (self, iconlabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iconlabel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/battle_queue_provider.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getLayoutStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/battle_queue_provider.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.processQueueInfo

- Kind: method
- Signature: (self, qInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/battle_queue_provider.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleSubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PLATOON", 
    "RANDOMPLATOON", 
    "SOLO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createCommonPlayerString", 
    "_isStartButtonDisplayed", 
    "additionalInfo", 
    "needAdditionalInfo", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider._createCommonPlayerString

- Kind: method
- Signature: (self, playerCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider._isStartButtonDisplayed

- Kind: method
- Signature: (vClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vClasses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.additionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.needAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.processQueueInfo

- Kind: method
- Signature: (self, qInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 158, 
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

- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getAdditionalParams (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getIconPath (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.getLayoutStr (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider.processQueueInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleQueueProvider — INHERITS → gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.RandomQueueProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleRoyaleSubMode — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.BattleType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider._createCommonPlayerString (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider._isStartButtonDisplayed (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.additionalInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.needAdditionalInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider.processQueueInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider.RandomQueueProvider — INHERITS → gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider — IMPORTS → constants (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:13Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 55 relationships.
