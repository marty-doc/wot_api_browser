# comp7.gui.battle_results.components.comp7_components runtime API

- Module: comp7.gui.battle_results.components.comp7_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:40Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### comp7.gui.battle_results.components.comp7_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BattleState", 
    "COMP7_CONSTS", 
    "COMP7_TOOLTIPS", 
    "Comp7RankBlock", 
    "EXTRA_RANK_TAG", 
    "FairplayViolations", 
    "IComp7Controller", 
    "IsDeserterFlag", 
    "PLAYER_TEAM_RESULT", 
    "PrestigePointsBlock", 
    "R", 
    "SeasonName", 
    "TournamentRatingPointsBlock", 
    "TrainingRatingPointsBlock", 
    "absolute_import", 
    "backport", 
    "base", 
    "checkIfDeserter", 
    "comp7_core_model_helpers", 
    "comp7_i18n_helpers", 
    "comp7_shared", 
    "dependency", 
    "getFormattedRating", 
    "isQualificationBattle", 
    "text_styles"
  ]
}

### comp7.gui.battle_results.components.comp7_components.BattleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "INPROGRESS", 
    "NOTPLAYED", 
    "VICTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.battle_results.components.comp7_components.COMP7_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "COMP7_QUALIFICATION_SUB_TASK_UI", 
    "COMP7_RANK_SUB_TASK_UI", 
    "COMP7_SHOP_ID", 
    "ILLUMINATION_FLARE", 
    "RECON_FLIGHT", 
    "ROLE_SKILL_AGGRESSIVE_DETECTION", 
    "ROLE_SKILL_ALLY_SUPPORT", 
    "ROLE_SKILL_AOE_HEAL", 
    "ROLE_SKILL_AOE_INSPIRE", 
    "ROLE_SKILL_ARTYLLERY_SUPPORT", 
    "ROLE_SKILL_BERSERK", 
    "ROLE_SKILL_CONCENTRATION", 
    "ROLE_SKILL_FAST_RECHARGE", 
    "ROLE_SKILL_HUNTER", 
    "ROLE_SKILL_JUGGERNAUT", 
    "ROLE_SKILL_MARCH", 
    "ROLE_SKILL_POINT_RECON", 
    "ROLE_SKILL_RISKY_ATTACK", 
    "ROLE_SKILL_RISKY_ATTACK_HEAL", 
    "ROLE_SKILL_SLOT_ANIM_NEXT_LEVEL", 
    "ROLE_SKILL_SLOT_ANIM_NONE", 
    "ROLE_SKILL_SLOT_ANIM_PROGRESS", 
    "ROLE_SKILL_SNIPER", 
    "ROLE_SKILL_SURE_SHOT", 
    "STATUS_MARKER_CONFIRMED_STATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.battle_results.components.comp7_components.COMP7_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_Comp7RankBlock__comp7Controller", 
    "_Comp7RankBlock__getDescription", 
    "_Comp7RankBlock__getQualificationDescription", 
    "_Comp7RankBlock__getQualificationIcon", 
    "_Comp7RankBlock__getQualificationTitle", 
    "_Comp7RankBlock__getRatingDiff", 
    "_Comp7RankBlock__getTitle", 
    "_Comp7RankBlock__setProgressionData", 
    "_Comp7RankBlock__setQualificationData", 
    "descr", 
    "hasProgressBar", 
    "icon", 
    "linkage", 
    "progressBegin", 
    "progressCurrent", 
    "progressTotal", 
    "ratingDiff", 
    "ratingTotal", 
    "setRecord", 
    "title"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getDescription

- Kind: method
- Signature: (cls, achievedRating, division)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "achievedRating", 
      "division"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationDescription

- Kind: method
- Signature: (teamResult, isDeserter, battleNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "teamResult", 
      "isDeserter", 
      "battleNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationIcon

- Kind: method
- Signature: (teamResult, isDeserter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "teamResult", 
      "isDeserter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationTitle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getRatingDiff

- Kind: method
- Signature: (achievedRating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achievedRating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getTitle

- Kind: method
- Signature: (division, prevDivision)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "division", 
      "prevDivision"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__setProgressionData

- Kind: method
- Signature: (self, avatarResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__setQualificationData

- Kind: method
- Signature: (self, avatarResults, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "avatarResults", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.descr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.hasProgressBar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.linkage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressBegin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressCurrent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressTotal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.ratingDiff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.ratingTotal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.Comp7RankBlock"
}

### comp7.gui.battle_results.components.comp7_components.EXTRA_RANK_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.battle_results.components.comp7_components.FairplayViolations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.battle_results.components.comp7_components.FairplayViolations.getViolationType

- Kind: method
- Signature: (cls, violationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.FairplayViolations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "violationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.FairplayViolations.getViolationsByType

- Kind: method
- Signature: (cls, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.FairplayViolations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "violationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.FairplayViolations.setViolationType

- Kind: method
- Signature: (cls, violationName, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.FairplayViolations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "violationName", 
      "violationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller"
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.IsDeserterFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### comp7.gui.battle_results.components.comp7_components.IsDeserterFlag._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.IsDeserterFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.PLAYER_TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isVisible", 
    "label", 
    "setRecord", 
    "tooltip", 
    "value"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
}

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
}

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.setRecord

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "result", 
      "reusable", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "comp7BattleResultsRatingPoints"
    ], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
}

### comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
}

### comp7.gui.battle_results.components.comp7_components.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
  ]
}

### comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock"
  ]
}

### comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.checkIfDeserter

- Kind: function
- Signature: (reusable, fairplayViolation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "reusable", 
      "fairplayViolation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/comp7_core_components.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.getFormattedRating

- Kind: function
- Signature: (rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.battle_results.components.comp7_components.isQualificationBattle

- Kind: function
- Signature: (avatarResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatarResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/battle_results/components/comp7_components.py", 
    "first_line": 21, 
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

- comp7.gui.battle_results.components.comp7_components.BattleState — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.COMP7_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.COMP7_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getDescription (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationDescription (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationIcon (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getQualificationTitle (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getRatingDiff (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__getTitle (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__setProgressionData (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock._Comp7RankBlock__setQualificationData (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.setRecord (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.descr (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.hasProgressBar (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.icon (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.linkage (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressBegin (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressCurrent (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.progressTotal (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.ratingDiff (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.ratingTotal (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.Comp7RankBlock.title (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.Comp7RankBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.FairplayViolations — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.FairplayViolations.getViolationType (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.FairplayViolations — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.FairplayViolations — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.FairplayViolations — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.IsDeserterFlag — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.IsDeserterFlag._convert (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.IsDeserterFlag — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.PLAYER_TEAM_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.setRecord (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.isVisible (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.label (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.tooltip (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock — DECLARES_PROPERTY → comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock.value (Runtime property descriptor)
- comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock.setRecord (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.TournamentRatingPointsBlock — INHERITS → comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock — DECLARES_METHOD → comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock.setRecord (Runtime class dictionary)
- comp7.gui.battle_results.components.comp7_components.TrainingRatingPointsBlock — INHERITS → comp7.gui.battle_results.components.comp7_components.PrestigePointsBlock (Runtime class __bases__)
- comp7.gui.battle_results.components.comp7_components — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_i18n_helpers (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components — IMPORTS → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- comp7.gui.battle_results.components.comp7_components — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:40Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 109 relationships.
