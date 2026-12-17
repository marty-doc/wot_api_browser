# battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view runtime API

- Module: battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:42Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CoinType", 
    "IBattleRoyaleController", 
    "InventoryContext", 
    "R", 
    "StatusBlockConstructor", 
    "VehicleTooltipView", 
    "VehicleTooltipViewModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "br_helpers", 
    "dependency", 
    "getVehicleProperties", 
    "setEventInfo", 
    "typing"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.CoinType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BRCOIN", 
    "STPCOIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.buildItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_StatusBlockConstructor__getTechTreeVehicleStatus", 
    "_StatusBlockConstructor__getVehicleStatus", 
    "_StatusBlockConstructor__lobbyContext", 
    "_getHeaderFormatter", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._StatusBlockConstructor__getTechTreeVehicleStatus

- Kind: method
- Signature: (self, config, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._StatusBlockConstructor__getVehicleStatus

- Kind: method
- Signature: (self, showCustomStates, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "showCustomStates", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._getHeaderFormatter

- Kind: method
- Signature: (cls, statusLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "statusLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/vehicle.py", 
    "first_line": 1490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleTooltipView__brController", 
    "_VehicleTooltipView__fillModel", 
    "_VehicleTooltipView__fillStats", 
    "_VehicleTooltipView__fillStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/vehicle_tooltip_view.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillStats

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/vehicle_tooltip_view.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillStatus

- Kind: method
- Signature: (self, vehicle, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/vehicle_tooltip_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/vehicle_tooltip_view.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "dailyBonus", 
    "eventInfo", 
    "getDailyBonusType", 
    "getEventInfoType", 
    "getStatusLevel", 
    "getStatusText", 
    "getTechType", 
    "getVehicleName", 
    "getVehicleNation", 
    "getVehicleType", 
    "setStatusLevel", 
    "setStatusText", 
    "setVehicleName", 
    "setVehicleNation", 
    "setVehicleType", 
    "tech"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.dailyBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.eventInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getDailyBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getEventInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getStatusLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getStatusText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getTechType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setStatusLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setStatusText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/tooltips/vehicle_tooltip_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.tech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.getVehicleProperties

- Kind: function
- Signature: (nationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.setEventInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.CoinType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.buildItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.getParamsConfiguration (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.getStatsConfiguration (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._StatusBlockConstructor__getTechTreeVehicleStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._StatusBlockConstructor__getVehicleStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._getHeaderFormatter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor.construct (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor — INHERITS → gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getDailyBonusType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getStatusLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getStatusText (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getTechType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleNation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setStatusLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setStatusText (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleNation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.dailyBonus (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.tech (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view — IMPORTS → gui.Scaleform.daapi.view.common.battle_royale.br_helpers (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:42Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 99 relationships.
