# gui.impl.lobby.tooltips.vehicle_role_descr_view runtime API

- Module: gui.impl.lobby.tooltips.vehicle_role_descr_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:01Z
- Symbols: 129
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tooltips.vehicle_role_descr_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTION_TYPE_TO_LABEL", 
    "IItemsCache", 
    "IPrbListener", 
    "IRankedBattlesController", 
    "R", 
    "ROLE_TYPE_TO_LABEL", 
    "RoleActionModel", 
    "RolesViewModel", 
    "VehicleRolesTooltipView", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "getActionsByRole"
  ]
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache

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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController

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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getImage", 
    "setDescription", 
    "setImage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/role_action_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/role_action_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/role_action_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/role_action_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.setImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/role_action_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsRoleActionsEnabled", 
    "getRoleActionsType", 
    "getRoleBgImage", 
    "getRoleType", 
    "roleActions", 
    "setIsRoleActionsEnabled", 
    "setRoleBgImage", 
    "setRoleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/roles_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getIsRoleActionsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/roles_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleActionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/roles_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleBgImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/roles_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/roles_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setIsRoleActionsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/roles_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setRoleBgImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/roles_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setRoleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/roles_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleRolesTooltipView__itemsCache", 
    "_VehicleRolesTooltipView__rankedController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView._onLoading

- Kind: method
- Signature: (self, vehicleCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/vehicle_role_descr_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl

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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings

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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings", 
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

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.getActionsByRole

- Kind: function
- Signature: (role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5420, 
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

- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.getImage (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.setImage (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getIsRoleActionsEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleActionsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleBgImage (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleType (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setIsRoleActionsEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setRoleBgImage (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setRoleType (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.roleActions (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:01Z | runtime_introspection | Read-only REPL inventory: 129 symbols and 132 relationships.
