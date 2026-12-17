# battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view runtime API

- Module: battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:13Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BattleRoyaleBrowserView", 
    "IBattleRoyaleController", 
    "WebView", 
    "absolute_import", 
    "createBattleRoyaleWebHanlders", 
    "dependency"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleRoyaleBrowserView__battleRoyaleController", 
    "_BattleRoyaleBrowserView__onSettingsChange", 
    "_dispose", 
    "_populate", 
    "webHandlers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView._BattleRoyaleBrowserView__onSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/battle_royale_browser_view.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/battle_royale_browser_view.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/battle_royale_browser_view.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView.webHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/battle_royale_browser_view.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController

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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController", 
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

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_WebView__browserCtrl", 
    "_WebView__handleBrowserClose", 
    "_WebView__loadBrowser", 
    "_WebView__loadBrowserAS", 
    "_WebView__showBrowser", 
    "_WebView__updateSkipEscape", 
    "_dispose", 
    "_getUrl", 
    "_onError", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_refresh", 
    "getBackUrl", 
    "getBrowser", 
    "onCloseBtnClick", 
    "onEscapePress", 
    "onFocusChange", 
    "viewSize", 
    "webHandlers", 
    "webHandlersReplacements"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._WebView__handleBrowserClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._WebView__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._WebView__loadBrowserAS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._WebView__showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._WebView__updateSkipEscape

- Kind: method
- Signature: (self, skipEscape)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skipEscape"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.getBackUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.getBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.onCloseBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.onFocusChange

- Kind: method
- Signature: (self, hasFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasFocus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.webHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.webHandlersReplacements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.createBattleRoyaleWebHanlders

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
    "filename": "scripts/client/web/web_client_api/battle_royale/__init__.py", 
    "first_line": 26, 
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

- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView._BattleRoyaleBrowserView__onSettingsChange (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView._dispose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView._populate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView.webHandlers (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.BattleRoyaleBrowserView — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._WebView__handleBrowserClose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._WebView__loadBrowser (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._WebView__loadBrowserAS (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._WebView__showBrowser (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._WebView__updateSkipEscape (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._dispose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._getUrl (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._onError (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._onRegisterFlashComponent (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._onUnregisterFlashComponent (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._populate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView._refresh (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.getBackUrl (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.getBrowser (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.onCloseBtnClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.onEscapePress (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.onFocusChange (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.viewSize (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.webHandlers (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView.webHandlersReplacements (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view.WebView — INHERITS → gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:13Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 65 relationships.
