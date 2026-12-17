# gui.impl.lobby.dog_tags.ranked_efficiency_tooltip runtime API

- Module: gui.impl.lobby.dog_tags.ranked_efficiency_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:40Z
- Symbols: 132
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "ComponentViewType", 
    "EFFICIENCY_DIGITS", 
    "IItemsCache", 
    "IRankedBattlesController", 
    "R", 
    "RankedDossierKeys", 
    "RankedEfficiencyTooltip", 
    "RankedEfficiencyTooltipModel", 
    "RankedSeasonEfficiencyModel", 
    "SeasonResultTokenPatterns", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dog_tags_common/config/common.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.EFFICIENCY_DIGITS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache"
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache"
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache"
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedDossierKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ARCHIVE", 
    "SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RankedEfficiencyTooltip__addCurrentSeason", 
    "_RankedEfficiencyTooltip__addFutureSeasons", 
    "_RankedEfficiencyTooltip__addPassedSeasons", 
    "_RankedEfficiencyTooltip__checkInLeague", 
    "_RankedEfficiencyTooltip__getPassedSeasonEfficiency", 
    "_RankedEfficiencyTooltip__getSeasonModel", 
    "_RankedEfficiencyTooltip__itemsCache", 
    "_RankedEfficiencyTooltip__rankedController", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addCurrentSeason

- Kind: method
- Signature: (self, itemsArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemsArr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addFutureSeasons

- Kind: method
- Signature: (self, itemsArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemsArr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addPassedSeasons

- Kind: method
- Signature: (self, itemsArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemsArr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__checkInLeague

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getPassedSeasonEfficiency

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getSeasonModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "efficiency", 
      "state", 
      "efficiencyState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "2"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip"
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "setItems"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_efficiency_tooltip_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_efficiency_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_efficiency_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_efficiency_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EFFICIENCY_BEST", 
    "EFFICIENCY_DEFAULT", 
    "EFFICIENCY_OUT_OF_LEAGUE", 
    "PERIOD_CURRENT", 
    "PERIOD_FUTURE", 
    "PERIOD_PAST", 
    "WAITING_AWARDS", 
    "_initialize", 
    "getEfficiencyState", 
    "getPeriodState", 
    "getValue", 
    "setEfficiencyState", 
    "setPeriodState", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_season_efficiency_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getEfficiencyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_season_efficiency_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getPeriodState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_season_efficiency_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_season_efficiency_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setEfficiencyState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_season_efficiency_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setPeriodState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_season_efficiency_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/ranked_season_efficiency_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.SeasonResultTokenPatterns

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "RANKED_OFF_BANNED", 
    "RANKED_OFF_BRONZE_LEAGUE_TOKEN", 
    "RANKED_OFF_GOLD_LEAGUE_TOKEN", 
    "RANKED_OFF_ROLLED", 
    "RANKED_OFF_SILVER_LEAGUE_TOKEN", 
    "RANKED_OFF_SPRINTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl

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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings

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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings", 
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

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedDossierKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.getItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.getItemsType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.setItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addCurrentSeason (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addFutureSeasons (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addPassedSeasons (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__checkInLeague (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getPassedSeasonEfficiency (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getSeasonModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getEfficiencyState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getPeriodState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setEfficiencyState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setPeriodState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.SeasonResultTokenPatterns — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:40Z | runtime_introspection | Read-only REPL inventory: 132 symbols and 136 relationships.
