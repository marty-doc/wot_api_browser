# gui.prb_control.entities.ranked.pre_queue.actions_validator runtime API

- Module: gui.prb_control.entities.ranked.pre_queue.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:36Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.ranked.pre_queue.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "IRankedBattlesController", 
    "PreQueueActionsValidator", 
    "PrimeTimeValidator", 
    "RankedActionsValidator", 
    "RankedPrimeTimeValidator", 
    "RankedVehicleValidator", 
    "dependency", 
    "g_currentVehicle"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreEnable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController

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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController", 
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

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/actions_validator.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/periodic_battles/prb_control/actions_validator.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/actions_validator.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/actions_validator.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_RankedPrimeTimeValidator__rankedController", 
    "_getController"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator._getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/actions_validator.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_RankedVehicleValidator__rankedController", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/ranked/pre_queue/actions_validator.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.ranked.pre_queue.actions_validator.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator._getController (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.PrimeTimeValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator._getController (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedPrimeTimeValidator — INHERITS → gui.periodic_battles.prb_control.actions_validator.PrimeTimeValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator — DECLARES_METHOD → gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.actions_validator.RankedVehicleValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.ranked.pre_queue.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:36Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 102 relationships.
