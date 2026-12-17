# battle_royale.gui.prb_control.entities.regular.pre_queue.permissions runtime API

- Module: battle_royale.gui.prb_control.entities.regular.pre_queue.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:05Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BattleRoyalePermissions", 
    "IBattleRoyaleController", 
    "PreQueuePermissions", 
    "PrimeTimeStatus", 
    "absolute_import", 
    "dependency", 
    "time_utils"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BattleRoyalePermissions__battleRoyaleController", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/permissions.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/permissions.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/permissions.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.BattleRoyalePermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.permissions — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:05Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 46 relationships.
