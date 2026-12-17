# battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip runtime API

- Module: battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:39Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BattlePassInProgressTooltipView", 
    "BattleRoyaleBattlePassInProgressTooltipView", 
    "IBattleRoyaleController", 
    "R", 
    "ST_PATRICK_ICON", 
    "absolute_import", 
    "backport", 
    "dependency"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BattlePassInProgressTooltipView__battlePass", 
    "_BattlePassInProgressTooltipView__battleRoyaleController", 
    "_BattlePassInProgressTooltipView__battleType", 
    "_BattlePassInProgressTooltipView__createBattleRoyalePointsBlock", 
    "_BattlePassInProgressTooltipView__getAwards", 
    "_BattlePassInProgressTooltipView__getBattleRoyalePoints", 
    "_BattlePassInProgressTooltipView__lobbyContext", 
    "_BattlePassInProgressTooltipView__updateBattleRoyalePoints", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customBattleTypeIcon", 
    "_hasRewardPoints", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock

- Kind: method
- Signature: (self, pointsByMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointsByMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards

- Kind: method
- Signature: (self, chapterID, rewardsList, level, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterID", 
      "rewardsList", 
      "level", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints

- Kind: method
- Signature: (self, gameMode, externapPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "externapPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints

- Kind: method
- Signature: (self, model, availableBPTier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "availableBPTier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._customBattleTypeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._hasRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattleRoyaleBattlePassInProgressTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleRoyaleBattlePassInProgressTooltipView__battleRoyaleController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customBattleTypeIcon"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattleRoyaleBattlePassInProgressTooltipView._customBattleTypeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattleRoyaleBattlePassInProgressTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController", 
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

### battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.ST_PATRICK_ICON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._hasRewardPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView._customBattleTypeIcon (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattlePassInProgressTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattleRoyaleBattlePassInProgressTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattleRoyaleBattlePassInProgressTooltipView._customBattleTypeIcon (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.BattleRoyaleBattlePassInProgressTooltipView — INHERITS → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.tooltips.battle_pass_in_progress_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:39Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 51 relationships.
