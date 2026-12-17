# battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter runtime API

- Module: battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:51Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BattleRoyalePlatoonPresenter", 
    "IBattleRoyaleController", 
    "PlatoonPresenter", 
    "absolute_import", 
    "dependency"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleRoyalePlatoonPresenter__battleRoyaleController", 
    "_BattleRoyalePlatoonPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents"
  ], 
  "bases": [
    "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter._BattleRoyalePlatoonPresenter__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_royale_platoon_presenter.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_royale_platoon_presenter.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PlatoonPresenter__appLoader", 
    "_PlatoonPresenter__getPlayerIndex", 
    "_PlatoonPresenter__getTooltip", 
    "_PlatoonPresenter__hangarGuiCtrl", 
    "_PlatoonPresenter__isNotAllowedQueueType", 
    "_PlatoonPresenter__onUpdatePrbControls", 
    "_PlatoonPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onInPlatoonAction", 
    "_onLoading", 
    "_onUpdatePlatoon", 
    "createPopOver", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "onUnitSizeChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip

- Kind: method
- Signature: (self, extendedSquadInfoVo, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extendedSquadInfoVo", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onInPlatoonAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onUpdatePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onArenaJoinFailure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onEnqueueError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onEnqueued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onKickedFromArena

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onKickedFromQueue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/page/platoon_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter._BattleRoyalePlatoonPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter — INHERITS → gui.impl.lobby.page.platoon_presenter.PlatoonPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._getListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onInPlatoonAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onUpdatePlatoon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onArenaJoinFailure (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onDequeued (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onEnqueueError (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onEnqueued (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onKickedFromArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onKickedFromQueue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onUnitSizeChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:51Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 65 relationships.
