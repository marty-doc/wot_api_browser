# gui.prb_control.entities.ranked.pre_queue.scheduler runtime API

- Module: gui.prb_control.entities.ranked.pre_queue.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:38Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.ranked.pre_queue.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IRankedBattlesController", 
    "PeriodicScheduler", 
    "R", 
    "RankedScheduler", 
    "dependency"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController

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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_PeriodicScheduler__show", 
    "_checkControllerLeave", 
    "_checkEventEnding", 
    "_checkLeave", 
    "_doLeave", 
    "_getController", 
    "_getMessageParams", 
    "_getPrimeTimeStatus", 
    "_getResRoot", 
    "_hasConfiguredNotification", 
    "_initScheduler", 
    "_isEventEnded", 
    "_startListening", 
    "_stopListening", 
    "_updateScheduler", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._PeriodicScheduler__show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkControllerLeave

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkEventEnding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkLeave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "controller", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getMessageParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._hasConfiguredNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._initScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._isEventEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._updateScheduler

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/scheduler.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_RankedScheduler__rankedController", 
    "_getController", 
    "_getResRoot"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/scheduler.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler._getResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/scheduler.py", 
    "first_line": 13, 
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

- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._PeriodicScheduler__show (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkControllerLeave (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkEventEnding (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkLeave (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._doLeave (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getController (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getMessageParams (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getPrimeTimeStatus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getResRoot (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._hasConfiguredNotification (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._initScheduler (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._isEventEnded (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._startListening (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._stopListening (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._updateScheduler (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler._getController (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler._getResRoot (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler — INHERITS → gui.periodic_battles.prb_control.scheduler.PeriodicScheduler (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.scheduler — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:38Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 97 relationships.
