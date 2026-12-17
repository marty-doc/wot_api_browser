# web.web_client_api.ui.battle_royale runtime API

- Module: web.web_client_api.ui.battle_royale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:45Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.battle_royale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IBattleRoyaleController", 
    "OpenBattleRoyaleHangarMixin", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "g_prbLoader", 
    "showHangar", 
    "w2c"
  ]
}

### web.web_client_api.ui.battle_royale.IBattleRoyaleController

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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController"
}

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.IBattleRoyaleController", 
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

### web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "battleRoyaleController", 
    "selectBRMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin.selectBRMode

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ui.battle_royale.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.battle_royale.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.battle_royale.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### web.web_client_api.ui.battle_royale.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.ui.battle_royale.showHangar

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.battle_royale.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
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

- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.fightClick (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getModeState (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getQuests (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStats (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.isActive (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_METHOD → web.web_client_api.ui.battle_royale.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — DECLARES_PROPERTY → web.web_client_api.ui.battle_royale.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.battle_royale.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin — DECLARES_METHOD → web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin.selectBRMode (Runtime class dictionary)
- web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.battle_royale.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.battle_royale.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.battle_royale.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.battle_royale — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:45Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 44 relationships.
